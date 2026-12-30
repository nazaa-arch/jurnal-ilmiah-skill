#!/usr/bin/env python3
"""Fail-fast 5-gate pre-submit runner backing `/jurnal-ilmiah periksa-submit`.

Gates run from cheapest & most fatal first:
  1. Scope alignment (--scope-keywords)
  2. Mandatory structure, unresolved placeholders & blind-review anonymity
  3. Reference consistency (check_reference_consistency.py)
  4. DOI validity & metadata cross-check (check_doi.py; respects --offline)
  5. Word count & basic EYD V / Academic English lint (word_count.py)

By default, stops immediately on the first FATAL gate and marks remaining gates SKIPPED.

Exit codes:
  0 = all executed gates passed (warnings allowed)
  1 = stopped by a FATAL gate
  2 = file/argument error
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from typing import Any, Callable, Dict, List, Optional

_SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if _SCRIPT_DIR not in sys.path:
    sys.path.insert(0, _SCRIPT_DIR)

from _text_io import read_document_text, read_docx_core_author  # noqa: E402
from check_doi import extract_dois_with_context, verify_dois  # noqa: E402
from check_layout_elements import analyze_layout_elements  # noqa: E402
from check_reference_consistency import check_consistency  # noqa: E402
from style_naturalness_check import analyze_style_naturalness  # noqa: E402
from word_count import analyze_word_counts  # noqa: E402

_PLACEHOLDER_RE = re.compile(
    r"\[(?:PERLU\s+SITASI|CITATION\s+NEEDED|ISI\s*:[^\]]*|INSERT\s*:[^\]]*|TODO[^\]]*)\]"
    r"|\b(?:TBD|FIXME)\b",
    re.IGNORECASE,
)

_BLIND_LEAK_RE = re.compile(
    r"(?:^\s*(?:penulis|author|authors|korespondensi|corresponding\s+author|afiliasi|affiliation)\s*:|"
    r"\borcid\b\s*[:\s]*\d{4}-\d{4}-\d{4}-\d{3}[\dX]|"
    r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b)",
    re.IGNORECASE | re.MULTILINE,
)

_EYD_NONSTANDARD = [
    ("analisa", "analisis"),
    ("metoda", "metode"),
    ("sistim", "sistem"),
    ("resiko", "risiko"),
    ("praktek", "praktik"),
    ("efektifitas", "efektivitas"),
    ("aktifitas", "aktivitas"),
    ("subyek", "subjek"),
    ("obyek", "objek"),
    ("prosentase", "persentase"),
    ("merubah", "mengubah"),
]

_EN_OVERCLAIM_RE = re.compile(r"\b(?:researches|based\s+from|comprise\s+of|prove\s+that|very\s+unique)\b", re.IGNORECASE)


def _gate_scope(text: str, scope_keywords: List[str]) -> Dict[str, Any]:
    if not scope_keywords:
        return {
            "gate": 1,
            "name": "Scope jurnal",
            "status": "WARN",
            "details": [
                "Kata kunci aims & scope tidak diberikan (--scope-keywords). Pastikan kesesuaian jurnal secara manual."
            ],
        }
    lowered = text.lower()
    matched = [kw for kw in scope_keywords if kw.lower() in lowered]
    ratio = float(len(matched)) / float(len(scope_keywords))
    if not matched:
        return {
            "gate": 1,
            "name": "Scope jurnal",
            "status": "FATAL",
            "details": [
                "Tidak ada satu pun kata kunci aims & scope jurnal yang ditemukan: {}.".format(
                    ", ".join(scope_keywords)
                ),
                "BERHENTI: jangan poles kalimat jika naskah berisiko out-of-scope.",
            ],
        }
    if ratio < 0.34:
        return {
            "gate": 1,
            "name": "Scope jurnal",
            "status": "WARN",
            "details": [
                "Kecocokan kata kunci scope rendah ({}/{}): {}.".format(
                    len(matched), len(scope_keywords), ", ".join(matched)
                )
            ],
        }
    return {
        "gate": 1,
        "name": "Scope jurnal",
        "status": "PASS",
        "details": ["Cocok {}/{} kata kunci: {}.".format(len(matched), len(scope_keywords), ", ".join(matched))],
    }


def _gate_structure(
    text: str,
    *,
    is_latex: bool = False,
    require_bilingual: bool,
    blind_review: bool,
    docx_author: Optional[str],
) -> Dict[str, Any]:
    fatals: List[str] = []
    warns: List[str] = []

    placeholders = [m.group(0) for m in _PLACEHOLDER_RE.finditer(text)]
    if placeholders:
        sample = ", ".join(sorted(set(placeholders))[:6])
        fatals.append("Placeholder belum diselesaikan ({}): {}.".format(len(placeholders), sample))

    lowered = text.lower()
    has_abs_id = bool(re.search(r"\babstrak\b", lowered))
    has_abs_en = bool(re.search(r"\babstract\b", lowered))
    if require_bilingual and not (has_abs_id and has_abs_en):
        fatals.append("Abstrak bilingual belum lengkap (ID={}, EN={}).".format(has_abs_id, has_abs_en))
    elif not (has_abs_id or has_abs_en):
        fatals.append("Bagian Abstrak / Abstract tidak ditemukan.")

    if not re.search(r"\b(?:pendahuluan|introduction)\b", lowered):
        warns.append("Heading Pendahuluan / Introduction tidak terdeteksi.")
    if not re.search(r"\b(?:metode|metodologi|methods?|methodology)\b", lowered):
        warns.append("Heading Metode / Methods tidak terdeteksi.")
    if not re.search(r"\b(?:kesimpulan|simpulan|conclusions?)\b", lowered):
        warns.append("Heading Kesimpulan / Conclusion tidak terdeteksi.")
    if not re.search(r"\b(?:daftar\s+pustaka|referensi|references|bibliography)\b", lowered):
        fatals.append("Bagian Daftar Pustaka / References tidak ditemukan.")

    if blind_review:
        leaks = [m.group(0).strip() for m in _BLIND_LEAK_RE.finditer(text)]
        if leaks:
            fatals.append(
                "Indikasi identitas penulis pada mode blind review: {}.".format(", ".join(sorted(set(leaks))[:5]))
            )
        if docx_author:
            fatals.append(
                "Metadata Author pada file .docx masih terisi ('{}') — hapus untuk blind review.".format(docx_author)
            )

    layout_report = analyze_layout_elements(text, is_latex=is_latex)
    if layout_report["findings"]:
        cats = ", ".join(f["category"] for f in layout_report["findings"])
        warns.append(
            "Tata letak/rumus/tabel/gambar (skor {}/100): {}. Jalankan scripts/check_layout_elements.py untuk rincian.".format(
                layout_report["layout_score"], cats
            )
        )

    if fatals:
        return {"gate": 2, "name": "Struktur & kebersihan naskah", "status": "FATAL", "details": fatals + warns}
    if warns:
        return {"gate": 2, "name": "Struktur & kebersihan naskah", "status": "WARN", "details": warns}
    return {
        "gate": 2,
        "name": "Struktur & kebersihan naskah",
        "status": "PASS",
        "details": ["Struktur inti lengkap dan tidak ada placeholder tersisa."],
    }


def _gate_references(text: str, style: str, bib_text: str) -> Dict[str, Any]:
    res = check_consistency(text, style=style, bib_text=bib_text)
    details: List[str] = []
    if res["missing_in_references"]:
        details.append(
            "Sitasi hilang di daftar pustaka: {}.".format(", ".join(res["missing_in_references"][:10]))
        )
        if res["uncited_in_body"]:
            details.append(
                "Entri tidak disitasi: {}.".format(", ".join(res["uncited_in_body"][:10]))
            )
        return {"gate": 3, "name": "Konsistensi sitasi", "status": "FATAL", "details": details}
    if res["uncited_in_body"] or res["duplicate_references"]:
        if res["uncited_in_body"]:
            details.append("Entri daftar pustaka tidak disitasi: {}.".format(", ".join(res["uncited_in_body"][:10])))
        if res["duplicate_references"]:
            details.append("Kemungkinan duplikat: {}.".format(", ".join(res["duplicate_references"][:10])))
        return {"gate": 3, "name": "Konsistensi sitasi", "status": "WARN", "details": details}
    return {
        "gate": 3,
        "name": "Konsistensi sitasi",
        "status": "PASS",
        "details": [
            "Gaya {}: {} sitasi cocok dua arah dengan {} entri pustaka.".format(
                res["style"].upper(), res["cited_count"], res["reference_count"]
            )
        ],
    }


def _gate_dois(
    text: str,
    *,
    offline: bool,
    doi_fetcher: Optional[Callable[..., Dict[str, Any]]] = None,
) -> Dict[str, Any]:
    items = extract_dois_with_context(text)
    if not items:
        return {
            "gate": 4,
            "name": "Validitas DOI",
            "status": "WARN",
            "details": ["Tidak ada DOI yang ditemukan di naskah — verifikasi metadata manual bila ada sumber ber-DOI."],
        }
    res = verify_dois(items, offline=offline, fetcher=doi_fetcher)
    details: List[str] = []
    if not res["ok"]:
        for row in res["results"]:
            if row["status"] in ("INVALID_SYNTAX", "NOT_FOUND", "METADATA_MISMATCH"):
                details.append("[{}] {} — {}".format(row["status"], row["doi"], row["detail"]))
        return {"gate": 4, "name": "Validitas DOI", "status": "FATAL", "details": details}
    if res["network_warning"]:
        return {
            "gate": 4,
            "name": "Validitas DOI",
            "status": "WARN",
            "details": ["Akses Crossref tidak tersedia; {} DOI belum diverifikasi online.".format(res["total"])],
        }
    if offline:
        return {
            "gate": 4,
            "name": "Validitas DOI",
            "status": "WARN",
            "details": ["Mode offline: {} DOI lolos sintaks, jalankan tanpa --offline saat terhubung internet.".format(res["total"])],
        }
    return {
        "gate": 4,
        "name": "Validitas DOI",
        "status": "PASS",
        "details": ["{} DOI terverifikasi di Crossref dan cocok dengan referensi.".format(res["counts"]["verified"])],
    }


def _gate_style_and_words(
    text: str,
    *,
    is_latex: bool,
    min_words: Optional[int],
    max_words: Optional[int],
) -> Dict[str, Any]:
    wc = analyze_word_counts(text, is_latex=is_latex, min_words=min_words, max_words=max_words)
    details: List[str] = list(wc["issues"]) + list(wc["warnings"])
    fatals = bool(wc["issues"])

    nonstd_hits: List[str] = []
    for bad, good in _EYD_NONSTANDARD:
        if re.search(r"\b{}\b".format(re.escape(bad)), text, re.IGNORECASE):
            nonstd_hits.append("'{}' -> '{}'".format(bad, good))
    if nonstd_hits:
        details.append("Kata tidak baku (EYD V/KBBI): {}.".format(", ".join(nonstd_hits)))

    en_hits = sorted(set(m.group(0) for m in _EN_OVERCLAIM_RE.finditer(text)))
    if en_hits:
        details.append("Indikasi kesalahan/overclaim EN: {}.".format(", ".join(en_hits)))

    style_report = analyze_style_naturalness(text, lang="auto", is_latex=is_latex)
    if style_report["findings"]:
        cats = ", ".join(f["category"] for f in style_report["findings"])
        details.append(
            "Kealamian gaya (skor {}/100, {}): {}. Jalankan scripts/style_naturalness_check.py untuk rincian.".format(
                style_report["naturalness_score"], style_report["lang"], cats
            )
        )

    if fatals:
        return {"gate": 5, "name": "Batas kata & gaya bahasa", "status": "FATAL", "details": details}
    if details:
        return {"gate": 5, "name": "Batas kata & gaya bahasa", "status": "WARN", "details": details}
    return {
        "gate": 5,
        "name": "Batas kata & gaya bahasa",
        "status": "PASS",
        "details": ["Total {} kata; tidak ditemukan kata tidak baku umum.".format(wc["total_words"])],
    }


def run_pre_submit_gate(
    text: str,
    *,
    is_latex: bool = False,
    bib_text: str = "",
    style: str = "auto",
    scope_keywords: Optional[List[str]] = None,
    require_bilingual: bool = False,
    blind_review: bool = False,
    docx_author: Optional[str] = None,
    offline: bool = False,
    min_words: Optional[int] = None,
    max_words: Optional[int] = None,
    fail_fast: bool = True,
    doi_fetcher: Optional[Callable[..., Dict[str, Any]]] = None,
) -> Dict[str, Any]:
    """Run the 5 pre-submit gates in order, stopping on first FATAL if fail_fast=True."""
    runners = [
        (1, "Scope jurnal", lambda: _gate_scope(text, scope_keywords or [])),
        (
            2,
            "Struktur & kebersihan naskah",
            lambda: _gate_structure(
                text,
                is_latex=is_latex,
                require_bilingual=require_bilingual,
                blind_review=blind_review,
                docx_author=docx_author,
            ),
        ),
        (3, "Konsistensi sitasi", lambda: _gate_references(text, style, bib_text)),
        (4, "Validitas DOI", lambda: _gate_dois(text, offline=offline, doi_fetcher=doi_fetcher)),
        (
            5,
            "Batas kata & gaya bahasa",
            lambda: _gate_style_and_words(
                text, is_latex=is_latex, min_words=min_words, max_words=max_words
            ),
        ),
    ]

    gate_results: List[Dict[str, Any]] = []
    stopped_at: Optional[int] = None
    halted = False

    for num, name, fn in runners:
        if halted:
            gate_results.append(
                {
                    "gate": num,
                    "name": name,
                    "status": "SKIPPED",
                    "details": ["Dilewati karena gate {} berstatus FATAL (fail-fast).".format(stopped_at)],
                }
            )
            continue
        res = fn()
        gate_results.append(res)
        if res["status"] == "FATAL":
            stopped_at = num
            if fail_fast:
                halted = True

    overall_ok = all(g["status"] != "FATAL" for g in gate_results)
    return {
        "fail_fast": fail_fast,
        "stopped_at_gate": stopped_at,
        "ok": overall_ok,
        "gates": gate_results,
    }


def _render_text(report: Dict[str, Any]) -> str:
    lines = ["=== Mode Gate: /jurnal-ilmiah periksa-submit ==="]
    for g in report["gates"]:
        lines.append("[Gate {} - {:<7}] {}".format(g["gate"], g["status"], g["name"]))
        for detail in g["details"]:
            lines.append("    - {}".format(detail))
    if report["ok"]:
        lines.append("\nHasil akhir: LOLOS semua gerbang (periksa kembali catatan WARN bila ada).")
    else:
        lines.append(
            "\nHasil akhir: BERHENTI pada Gate {} (FATAL). Perbaiki masalah ini terlebih dahulu sebelum melanjutkan.".format(
                report["stopped_at_gate"]
            )
        )
    return "\n".join(lines)


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        description="Runner 5 gerbang fail-fast untuk /jurnal-ilmiah periksa-submit."
    )
    parser.add_argument("manuscript", help="Path ke naskah (.md, .txt, .tex, .docx)")
    parser.add_argument("--scope-keywords", default="", help="Kata kunci scope jurnal dipisah koma")
    parser.add_argument("--style", choices=["auto", "apa", "ieee", "bibtex"], default="auto")
    parser.add_argument("--bib", default=None, help="Path opsional ke file .bib")
    parser.add_argument("--require-bilingual", action="store_true", help="Wajibkan Abstrak ID dan Abstract EN")
    parser.add_argument("--blind-review", action="store_true", help="Periksa anonimitas naskah & metadata .docx")
    parser.add_argument("--offline", action="store_true", help="Jalankan cek DOI dalam mode sintaks saja")
    parser.add_argument("--min-words", type=int, default=None)
    parser.add_argument("--max-words", type=int, default=None)
    parser.add_argument("--no-fail-fast", action="store_true", help="Jalankan semua gerbang tanpa berhenti")
    parser.add_argument("--json", action="store_true", help="Tampilkan output JSON")
    args = parser.parse_args(argv)

    try:
        text = read_document_text(args.manuscript)
        bib_text = read_document_text(args.bib) if args.bib else ""
    except (OSError, ValueError) as exc:
        print("Error: {}".format(exc), file=sys.stderr)
        return 2

    keywords = [k.strip() for k in args.scope_keywords.split(",") if k.strip()]
    is_latex = os.path.splitext(args.manuscript)[1].lower() == ".tex"
    docx_author = read_docx_core_author(args.manuscript) if args.blind_review else None

    report = run_pre_submit_gate(
        text,
        is_latex=is_latex,
        bib_text=bib_text,
        style=args.style,
        scope_keywords=keywords,
        require_bilingual=args.require_bilingual,
        blind_review=args.blind_review,
        docx_author=docx_author,
        offline=args.offline,
        min_words=args.min_words,
        max_words=args.max_words,
        fail_fast=not args.no_fail_fast,
    )
    if args.json:
        print(json.dumps(report, indent=2, ensure_ascii=False))
    else:
        print(_render_text(report))
    return 0 if report["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
