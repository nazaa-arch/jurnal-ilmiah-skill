#!/usr/bin/env python3
"""Bidirectional citation <-> bibliography consistency checker (zero-dependency).

Supports:
- Author-year styles (APA 7, Harvard): "(Sari & Putra, 2023)", "(Wijaya et al., 2022)",
  "(Wijaya dkk., 2022)", multi-citation "(A, 2020; B, 2021)", narrative "Sari & Putra (2023)".
- Numeric styles (IEEE, Vancouver): "[1]", "[1, 2]", "[1-3]", "[1–5]".
- LaTeX/BibTeX: "\\cite{key1,key2}", "\\citep{}", "\\citet{}", "\\parencite{}", "\\textcite{}".

Exit codes:
  0 = consistent (no missing or uncited issues)
  1 = inconsistencies found
  2 = file/argument error
"""

from __future__ import annotations

import argparse
import datetime
import json
import os
import re
import sys
from typing import Any, Dict, List, Optional, Set, Tuple

_SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if _SCRIPT_DIR not in sys.path:
    sys.path.insert(0, _SCRIPT_DIR)

from _text_io import read_document_text, split_body_and_references  # noqa: E402

_LATEX_CITE_RE = re.compile(
    r"\\(?:cite|citep|citet|parencite|textcite|citealp|citealt)\*?(?:\[[^\]]*\])*\{([^}]+)\}"
)
_BIBTEX_ENTRY_RE = re.compile(r"@\w+\s*\{\s*([^,\s]+)\s*,", re.IGNORECASE)
_BIBTEX_YEAR_RE = re.compile(r"\byear\s*=\s*[\"{]?(\d{4})[\"}]?", re.IGNORECASE)
_BIBTEX_DOI_RE = re.compile(r"\bdoi\s*=\s*[\"{]?([^\",}\s]+)[\"}]?", re.IGNORECASE)

_IEEE_ENTRY_RE = re.compile(r"^\s*\[(\d+)\]\s+(.+)$")
_BIBITEM_RE = re.compile(r"\\bibitem(?:\[[^\]]*\])?\{([^}]+)\}")
_IEEE_CITE_RE = re.compile(r"\[(\d+(?:\s*(?:[-–,]|and)\s*\d+)*)\]")

_YEAR_RE = re.compile(r"\b((?:19|20)\d{2})[a-z]?\b")
_DOI_RE = re.compile(r"\b10\.\d{4,9}/[^\s,;)\]>\"']+", re.IGNORECASE)

_PAREN_GROUP_RE = re.compile(r"\(([^()]{4,240})\)")
_AUTHOR_YEAR_ITEM_RE = re.compile(
    r"([A-Z][A-Za-zÀ-ÿ'`-]+(?:\s+(?:van|von|de|del|la|al|bin|binti)\s+[A-Z][A-Za-zÀ-ÿ'`-]+)?)"
    r"(?:\s+(?:et\s+al\.?|dkk\.?|(?:&|and|dan)\s+[A-Z][A-Za-zÀ-ÿ'`-]+(?:,\s*[A-Z][A-Za-zÀ-ÿ'`-]+)*))?"
    r",?\s+((?:19|20)\d{2})[a-z]?",
    re.UNICODE,
)
_NARRATIVE_CITE_RE = re.compile(
    r"\b([A-Z][A-Za-zÀ-ÿ'`-]+)"
    r"(?:\s+(?:et\s+al\.?|dkk\.?|(?:&|and|dan)\s+[A-Z][A-Za-zÀ-ÿ'`-]+))?"
    r"\s*\(((?:19|20)\d{2})[a-z]?\)",
    re.UNICODE,
)

_NON_AUTHOR_WORDS = {
    "table",
    "tabel",
    "figure",
    "gambar",
    "section",
    "bagian",
    "chapter",
    "bab",
    "pasal",
    "no",
    "nomor",
    "tahun",
    "year",
    "page",
    "pages",
    "hlm",
    "vol",
    "pp",
    "see",
    "lihat",
    "misalnya",
    "contoh",
    "e.g",
    "i.e",
    "doi",
    "issn",
    "januari",
    "februari",
    "maret",
    "april",
    "mei",
    "juni",
    "juli",
    "agustus",
    "september",
    "oktober",
    "november",
    "desember",
    "january",
    "february",
    "march",
    "may",
    "june",
    "july",
    "august",
    "october",
    "december",
}


def _norm_surname(name: str) -> str:
    return re.sub(r"[^a-z0-9]", "", name.lower())


def _parse_numeric_group(group: str) -> List[int]:
    nums: List[int] = []
    normalized = group.replace("–", "-").replace("and", ",")
    for part in normalized.split(","):
        token = part.strip()
        if not token:
            continue
        if "-" in token:
            bounds = token.split("-", 1)
            try:
                lo, hi = int(bounds[0].strip()), int(bounds[1].strip())
            except ValueError:
                continue
            if 0 < lo <= hi and (hi - lo) <= 200:
                nums.extend(range(lo, hi + 1))
        else:
            try:
                nums.append(int(token))
            except ValueError:
                continue
    return nums


def _detect_style(body: str, refs: str, bib_text: str) -> str:
    if bib_text.strip() or _LATEX_CITE_RE.search(body):
        return "bibtex"
    if re.search(r"^\s*\[\d+\]\s+", refs, re.MULTILINE):
        return "ieee"
    return "apa"


def _split_apa_entries(refs_text: str) -> List[str]:
    entries: List[str] = []
    blocks = [b.strip() for b in re.split(r"\n\s*\n+", refs_text) if b.strip()]
    if len(blocks) > 1:
        for blk in blocks:
            # Handle single-newline separated entries inside one block too
            sub_lines = [ln.strip() for ln in blk.splitlines() if ln.strip()]
            if len(sub_lines) > 1 and all(_YEAR_RE.search(ln) for ln in sub_lines):
                entries.extend(sub_lines)
            else:
                entries.append(" ".join(sub_lines))
        return entries
    # Single block: each line containing a year is likely an entry
    for line in refs_text.splitlines():
        stripped = line.strip()
        if stripped and _YEAR_RE.search(stripped):
            entries.append(stripped)
    return entries


def _compute_ref_stats(entries: List[str], current_year: int) -> Dict[str, Any]:
    total = len(entries)
    if total == 0:
        return {
            "total_references": 0,
            "with_doi_count": 0,
            "with_doi_pct": 0.0,
            "recent_5yr_count": 0,
            "recent_5yr_pct": 0.0,
            "recent_10yr_count": 0,
            "recent_10yr_pct": 0.0,
            "note": "Daftar pustaka kosong atau heading referensi tidak terdeteksi.",
        }
    with_doi = sum(1 for e in entries if _DOI_RE.search(e))
    recent_5 = 0
    recent_10 = 0
    for entry in entries:
        ym = _YEAR_RE.search(entry)
        if not ym:
            continue
        yr = int(ym.group(1))
        if current_year - 5 <= yr <= current_year + 1:
            recent_5 += 1
        if current_year - 10 <= yr <= current_year + 1:
            recent_10 += 1
    return {
        "total_references": total,
        "with_doi_count": with_doi,
        "with_doi_pct": round(100.0 * with_doi / total, 1),
        "recent_5yr_count": recent_5,
        "recent_5yr_pct": round(100.0 * recent_5 / total, 1),
        "recent_10yr_count": recent_10,
        "recent_10yr_pct": round(100.0 * recent_10 / total, 1),
        "note": (
            "Indikasi umum (bukan aturan mutlak): jurnal SINTA sering mensyaratkan "
            ">=15-25 referensi dan sumber mutakhir <=5-10 tahun."
        ),
    }


def _check_bibtex(body: str, refs: str, bib_text: str, current_year: int) -> Dict[str, Any]:
    cited: Set[str] = set()
    for match in _LATEX_CITE_RE.finditer(body):
        for key in match.group(1).split(","):
            clean = key.strip()
            if clean:
                cited.add(clean)

    raw_keys: List[str] = []
    source_text = bib_text if bib_text.strip() else refs
    raw_entries: List[str] = []
    if "@" in source_text:
        for block in re.split(r"(?=@\w+\s*\{)", source_text):
            m = _BIBTEX_ENTRY_RE.match(block.strip())
            if m:
                raw_keys.append(m.group(1).strip())
                raw_entries.append(block.strip())
    else:
        for m in _BIBITEM_RE.finditer(refs):
            raw_keys.append(m.group(1).strip())
            raw_entries.append(m.group(0))

    seen: Set[str] = set()
    duplicates: List[str] = []
    for k in raw_keys:
        if k in seen and k not in duplicates:
            duplicates.append(k)
        seen.add(k)

    missing = sorted(cited - seen)
    uncited = sorted(seen - cited)

    # Stats on BibTeX entries
    years: List[str] = []
    doi_count = 0
    for ent in raw_entries:
        ym = _BIBTEX_YEAR_RE.search(ent)
        if ym:
            years.append(ym.group(1))
        if _BIBTEX_DOI_RE.search(ent):
            doi_count += 1
    total = len(raw_entries)
    r5 = sum(1 for y in years if current_year - 5 <= int(y) <= current_year + 1)
    r10 = sum(1 for y in years if current_year - 10 <= int(y) <= current_year + 1)
    stats = {
        "total_references": total,
        "with_doi_count": doi_count,
        "with_doi_pct": round(100.0 * doi_count / total, 1) if total else 0.0,
        "recent_5yr_count": r5,
        "recent_5yr_pct": round(100.0 * r5 / total, 1) if total else 0.0,
        "recent_10yr_count": r10,
        "recent_10yr_pct": round(100.0 * r10 / total, 1) if total else 0.0,
        "note": "Indikasi umum (bukan aturan mutlak): ikuti ketentuan jurnal target.",
    }
    return {
        "style": "bibtex",
        "cited_count": len(cited),
        "reference_count": len(seen),
        "missing_in_references": missing,
        "uncited_in_body": uncited,
        "duplicate_references": duplicates,
        "stats": stats,
        "ok": not missing and not uncited and not duplicates,
    }


def _check_ieee(body: str, refs: str, current_year: int) -> Dict[str, Any]:
    cited: Set[int] = set()
    for match in _IEEE_CITE_RE.finditer(body):
        for num in _parse_numeric_group(match.group(1)):
            cited.add(num)

    ref_nums: List[int] = []
    entries: List[str] = []
    for line in refs.splitlines():
        m = _IEEE_ENTRY_RE.match(line)
        if m:
            ref_nums.append(int(m.group(1)))
            entries.append(m.group(2).strip())

    seen: Set[int] = set()
    duplicates: List[str] = []
    for num in ref_nums:
        if num in seen:
            duplicates.append("[{}]".format(num))
        seen.add(num)

    missing = ["[{}]".format(n) for n in sorted(cited - seen)]
    uncited = ["[{}]".format(n) for n in sorted(seen - cited)]
    return {
        "style": "ieee",
        "cited_count": len(cited),
        "reference_count": len(seen),
        "missing_in_references": missing,
        "uncited_in_body": uncited,
        "duplicate_references": duplicates,
        "stats": _compute_ref_stats(entries, current_year),
        "ok": not missing and not uncited and not duplicates,
    }


def _check_apa(body: str, refs: str, current_year: int) -> Dict[str, Any]:
    cited_map: Dict[Tuple[str, str], str] = {}

    for grp in _PAREN_GROUP_RE.finditer(body):
        content = grp.group(1)
        if not _YEAR_RE.search(content):
            continue
        for seg in content.split(";"):
            seg_clean = seg.strip()
            for m in _AUTHOR_YEAR_ITEM_RE.finditer(seg_clean):
                author = m.group(1).strip()
                if author.lower() in _NON_AUTHOR_WORDS:
                    continue
                year = m.group(2)
                key = (_norm_surname(author), year)
                cited_map.setdefault(key, "{}, {}".format(author, year))

    for m in _NARRATIVE_CITE_RE.finditer(body):
        author = m.group(1).strip()
        if author.lower() in _NON_AUTHOR_WORDS:
            continue
        year = m.group(2)
        key = (_norm_surname(author), year)
        cited_map.setdefault(key, "{} ({})".format(author, year))

    entries = _split_apa_entries(refs)
    ref_map: Dict[Tuple[str, str], str] = {}
    duplicates: List[str] = []
    for entry in entries:
        clean = re.sub(r"^[-*•\d.]+\s+", "", entry).strip()
        first_word_m = re.match(r"([A-Za-zÀ-ÿ'`-]+)", clean)
        year_m = _YEAR_RE.search(clean)
        if not first_word_m or not year_m:
            continue
        author = first_word_m.group(1)
        year = year_m.group(1)
        key = (_norm_surname(author), year)
        if key in ref_map:
            duplicates.append("{}, {}".format(author, year))
        else:
            ref_map[key] = "{}, {}".format(author, year)

    missing = [cited_map[k] for k in sorted(set(cited_map.keys()) - set(ref_map.keys()))]
    uncited = [ref_map[k] for k in sorted(set(ref_map.keys()) - set(cited_map.keys()))]
    return {
        "style": "apa",
        "cited_count": len(cited_map),
        "reference_count": len(ref_map),
        "missing_in_references": missing,
        "uncited_in_body": uncited,
        "duplicate_references": duplicates,
        "stats": _compute_ref_stats(entries, current_year),
        "ok": not missing and not uncited and not duplicates,
    }


def check_consistency(
    text: str,
    *,
    style: str = "auto",
    bib_text: str = "",
    current_year: Optional[int] = None,
) -> Dict[str, Any]:
    """Check bidirectional consistency between in-text citations and bibliography."""
    year_now = current_year if current_year is not None else datetime.date.today().year
    body, refs = split_body_and_references(text)
    chosen = _detect_style(body, refs, bib_text) if style == "auto" else style.lower()
    if chosen == "bibtex":
        return _check_bibtex(body, refs, bib_text, year_now)
    if chosen == "ieee":
        return _check_ieee(body, refs, year_now)
    return _check_apa(body, refs, year_now)


def _render_text(report: Dict[str, Any]) -> str:
    lines = [
        "=== Cek Konsistensi Sitasi <-> Daftar Pustaka ===",
        "Gaya terdeteksi : {}".format(report["style"].upper()),
        "Sitasi unik     : {}".format(report["cited_count"]),
        "Entri pustaka   : {}".format(report["reference_count"]),
        "Status          : {}".format("LULUS" if report["ok"] else "PERLU PERBAIKAN"),
    ]
    if report["missing_in_references"]:
        lines.append("\n[FATAL] Sitasi ada di teks, TIDAK ADA di daftar pustaka:")
        for item in report["missing_in_references"]:
            lines.append("  - {}".format(item))
    if report["uncited_in_body"]:
        lines.append("\n[PERINGATAN] Ada di daftar pustaka, TIDAK PERNAH disitasi di teks:")
        for item in report["uncited_in_body"]:
            lines.append("  - {}".format(item))
    if report["duplicate_references"]:
        lines.append("\n[PERINGATAN] Kemungkinan entri duplikat:")
        for item in report["duplicate_references"]:
            lines.append("  - {}".format(item))
    st = report["stats"]
    lines.append(
        "\nStatistik referensi ({} total): DOI {}/{} ({}%) | <=5 thn: {}% | <=10 thn: {}%".format(
            st["total_references"],
            st["with_doi_count"],
            st["total_references"],
            st["with_doi_pct"],
            st["recent_5yr_pct"],
            st["recent_10yr_pct"],
        )
    )
    lines.append("Catatan: {}".format(st["note"]))
    return "\n".join(lines)


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        description="Cek konsistensi sitasi dalam teks <-> daftar pustaka (zero-dependency)."
    )
    parser.add_argument("manuscript", help="Path ke naskah (.md, .txt, .tex, .docx)")
    parser.add_argument(
        "--style",
        choices=["auto", "apa", "ieee", "bibtex"],
        default="auto",
        help="Gaya sitasi (default: auto)",
    )
    parser.add_argument("--bib", default=None, help="Path opsional ke file .bib")
    parser.add_argument("--json", action="store_true", help="Tampilkan output JSON")
    args = parser.parse_args(argv)

    try:
        text = read_document_text(args.manuscript)
        bib_text = read_document_text(args.bib) if args.bib else ""
    except (OSError, ValueError) as exc:
        print("Error: {}".format(exc), file=sys.stderr)
        return 2

    report = check_consistency(text, style=args.style, bib_text=bib_text)
    if args.json:
        print(json.dumps(report, indent=2, ensure_ascii=False))
    else:
        print(_render_text(report))
    return 0 if report["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
