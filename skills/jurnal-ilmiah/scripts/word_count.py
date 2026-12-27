#!/usr/bin/env python3
"""IMRaD section word counter and journal-limit checker (zero-dependency).

Supports .md, .txt, .tex, and .docx. Recognizes Indonesian & English section headings,
including combined "Hasil dan Pembahasan" / "Results and Discussion".

Exit codes:
  0 = within configured bounds (or informational run)
  1 = one or more configured limits violated
  2 = file/argument error
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from typing import Any, Dict, List, Optional, Tuple

_SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if _SCRIPT_DIR not in sys.path:
    sys.path.insert(0, _SCRIPT_DIR)

from _text_io import read_document_text, strip_latex_markup  # noqa: E402

_HEADING_MD_RE = re.compile(r"^\s*#{1,3}\s+(.+?)\s*$")
_HEADING_PLAIN_RE = re.compile(
    r"^\s*(?:\d+\.?\s+)?"
    r"(abstrak|abstract|pendahuluan|introduction|tinjauan\s+pustaka|literature\s+review|"
    r"related\s+work|metode(?:\s+penelitian)?|metodologi|methods?|methodology|"
    r"hasil\s+dan\s+pembahasan|results?\s+and\s+discussion|hasil|results?|"
    r"pembahasan|discussion|kesimpulan(?:\s+dan\s+saran)?|simpulan|conclusions?|"
    r"ucapan\s+terima\s+kasih|acknowledg(?:e)?ments?|deklarasi.*|daftar\s+pustaka|"
    r"referensi|references|bibliography)\s*:?\s*$",
    re.IGNORECASE,
)

_SECTION_PATTERNS: List[Tuple[str, re.Pattern]] = [
    ("abstract_id", re.compile(r"\babstrak\b", re.IGNORECASE)),
    ("abstract_en", re.compile(r"\babstract\b", re.IGNORECASE)),
    ("references", re.compile(r"\b(?:daftar\s+pustaka|referensi|rujukan|references|bibliography)\b", re.IGNORECASE)),
    ("results_discussion", re.compile(r"(?:hasil\s+dan\s+pembahasan|results?\s+and\s+discussion)", re.IGNORECASE)),
    ("introduction", re.compile(r"\b(?:pendahuluan|introduction)\b", re.IGNORECASE)),
    ("literature_review", re.compile(r"\b(?:tinjauan\s+pustaka|literature\s+review|related\s+work)\b", re.IGNORECASE)),
    ("methods", re.compile(r"\b(?:metode|metodologi|methods?|methodology|materials?\s+and\s+methods?)\b", re.IGNORECASE)),
    ("results", re.compile(r"\b(?:hasil|results?|findings)\b", re.IGNORECASE)),
    ("discussion", re.compile(r"\b(?:pembahasan|discussion)\b", re.IGNORECASE)),
    ("conclusion", re.compile(r"\b(?:kesimpulan|simpulan|conclusions?)\b", re.IGNORECASE)),
    ("declarations", re.compile(r"\b(?:deklarasi|declarations?|acknowledg(?:e)?ments?|ucapan\s+terima\s+kasih|funding|conflict|etika|ethics)\b", re.IGNORECASE)),
]

_IMRAD_GUIDES: Dict[str, str] = {
    "introduction": "15-20%",
    "methods": "20-25%",
    "results": "20-25%",
    "discussion": "20-25%",
    "results_discussion": "40-50%",
    "conclusion": "5-10%",
}

_EXCLUDED_FROM_BODY = {"abstract_id", "abstract_en", "references", "declarations", "preamble"}


def _classify_heading(heading: str) -> str:
    for key, pat in _SECTION_PATTERNS:
        if pat.search(heading):
            return key
    return "other"


def _count_words(text: str) -> int:
    clean = re.sub(r"```.*?```", " ", text, flags=re.DOTALL)
    clean = re.sub(r"[#*_`|>-]+", " ", clean)
    clean = re.sub(r"\*\*?kata\s+kunci.*?:.*$", " ", clean, flags=re.IGNORECASE | re.MULTILINE)
    clean = re.sub(r"\*\*?keywords.*?:.*$", " ", clean, flags=re.IGNORECASE | re.MULTILINE)
    tokens = re.findall(r"[A-Za-zÀ-ÿ0-9]+(?:[-'.,][A-Za-zÀ-ÿ0-9]+)*", clean)
    return len(tokens)


def analyze_word_counts(
    text: str,
    *,
    is_latex: bool = False,
    min_words: Optional[int] = None,
    max_words: Optional[int] = None,
    abstract_min: int = 150,
    abstract_max: int = 250,
    include_refs_in_total: bool = False,
) -> Dict[str, Any]:
    """Count words per IMRaD section and check optional journal limits."""
    prepared = strip_latex_markup(text) if is_latex else text
    sections: Dict[str, int] = {}
    current_key = "preamble"
    buffer: List[str] = []

    def _flush() -> None:
        if not buffer:
            return
        wc = _count_words("\n".join(buffer))
        if wc > 0:
            sections[current_key] = sections.get(current_key, 0) + wc
        buffer.clear()

    for line in prepared.splitlines():
        md_m = _HEADING_MD_RE.match(line)
        plain_m = _HEADING_PLAIN_RE.match(line) if not md_m else None
        if md_m:
            title = md_m.group(1).strip()
            # Top-level "# Title" stays preamble unless it matches a known section
            cat = _classify_heading(title)
            if line.lstrip().startswith("# ") and cat == "other":
                buffer.append(title)
                continue
            if cat != "other":
                _flush()
                current_key = cat
                continue
        elif plain_m:
            _flush()
            current_key = _classify_heading(plain_m.group(1))
            continue
        buffer.append(line)
    _flush()

    body_words = sum(wc for key, wc in sections.items() if key not in _EXCLUDED_FROM_BODY)
    total_words = sum(
        wc for key, wc in sections.items() if include_refs_in_total or key != "references"
    )

    shares: Dict[str, float] = {}
    if body_words > 0:
        for key, wc in sections.items():
            if key not in _EXCLUDED_FROM_BODY:
                shares[key] = round(100.0 * wc / body_words, 1)

    issues: List[str] = []
    warnings: List[str] = []

    if min_words is not None and total_words < min_words:
        issues.append(
            "Total kata ({}) di bawah batas minimal jurnal ({}).".format(total_words, min_words)
        )
    if max_words is not None and total_words > max_words:
        issues.append(
            "Total kata ({}) melebihi batas maksimal jurnal ({}).".format(total_words, max_words)
        )

    for abs_key, label in (("abstract_id", "Abstrak ID"), ("abstract_en", "Abstract EN")):
        if abs_key in sections:
            awc = sections[abs_key]
            if awc < abstract_min or awc > abstract_max:
                warnings.append(
                    "{} ({} kata) di luar indikasi umum {}-{} kata (cek aturan jurnal).".format(
                        label, awc, abstract_min, abstract_max
                    )
                )

    return {
        "total_words": total_words,
        "body_words_imrad": body_words,
        "sections": sections,
        "imrad_shares_pct": shares,
        "imrad_guides": _IMRAD_GUIDES,
        "issues": issues,
        "warnings": warnings,
        "ok": len(issues) == 0,
    }


def _render_text(report: Dict[str, Any]) -> str:
    lines = [
        "=== Hitung Kata IMRaD ===",
        "Total kata (tanpa daftar pustaka) : {}".format(report["total_words"]),
        "Total isi inti IMRaD              : {}".format(report["body_words_imrad"]),
        "",
        "Rincian per bagian:",
    ]
    for key, wc in report["sections"].items():
        share = report["imrad_shares_pct"].get(key)
        guide = report["imrad_guides"].get(key)
        if share is not None and guide:
            lines.append("  - {:<20} : {:>5} kata ({:>5}% | indikasi umum: {})".format(key, wc, share, guide))
        elif share is not None:
            lines.append("  - {:<20} : {:>5} kata ({:>5}%)".format(key, wc, share))
        else:
            lines.append("  - {:<20} : {:>5} kata".format(key, wc))
    if report["issues"]:
        lines.append("\n[BATAS TERLANGGAR]")
        for item in report["issues"]:
            lines.append("  - {}".format(item))
    if report["warnings"]:
        lines.append("\n[CATATAN / INDIKASI UMUM]")
        for item in report["warnings"]:
            lines.append("  - {}".format(item))
    return "\n".join(lines)


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        description="Hitung kata per bagian IMRaD dan bandingkan dengan batas jurnal (zero-dependency)."
    )
    parser.add_argument("manuscript", help="Path ke naskah (.md, .txt, .tex, .docx)")
    parser.add_argument("--min-words", type=int, default=None, help="Batas minimal total kata jurnal")
    parser.add_argument("--max-words", type=int, default=None, help="Batas maksimal total kata jurnal")
    parser.add_argument("--abstract-min", type=int, default=150, help="Indikasi min kata abstrak (default: 150)")
    parser.add_argument("--abstract-max", type=int, default=250, help="Indikasi maks kata abstrak (default: 250)")
    parser.add_argument("--include-refs", action="store_true", help="Sertakan daftar pustaka dalam total kata")
    parser.add_argument("--json", action="store_true", help="Tampilkan output JSON")
    args = parser.parse_args(argv)

    try:
        text = read_document_text(args.manuscript)
    except (OSError, ValueError) as exc:
        print("Error: {}".format(exc), file=sys.stderr)
        return 2

    is_latex = os.path.splitext(args.manuscript)[1].lower() == ".tex"
    report = analyze_word_counts(
        text,
        is_latex=is_latex,
        min_words=args.min_words,
        max_words=args.max_words,
        abstract_min=args.abstract_min,
        abstract_max=args.abstract_max,
        include_refs_in_total=args.include_refs,
    )
    if args.json:
        print(json.dumps(report, indent=2, ensure_ascii=False))
    else:
        print(_render_text(report))
    return 0 if report["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
