#!/usr/bin/env python3
"""Zero-dependency validator for equations, tables, figures, captions,
and heading/layout hierarchy calibrated on 879 full-text Scopus Q1-Q3
and SINTA 1-2 articles (3,308 tables, 4,858 figures, 3,800+ equations).

Supports .md, .txt, .tex, and .docx via _text_io.py.

Exit codes:
  0 = PASS or WARN (default)
  1 = WARN detected when --strict is set
  2 = file/argument error
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from typing import Any, Dict, List, Optional, Set, Tuple

_SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if _SCRIPT_DIR not in sys.path:
    sys.path.insert(0, _SCRIPT_DIR)

from _text_io import read_document_text  # noqa: E402

_REF_HEADER_RE = re.compile(
    r"^\s*(?:#{1,4}\s*)?(?:daftar\s+pustaka|referensi|references|bibliography)\s*$",
    re.IGNORECASE | re.MULTILINE,
)

# Caption line patterns (Markdown/TXT/DOCX) — require explicit separator (`.`, `:`) or bold label
# so narrative sentences like "Tabel 1 merangkum..." are recognized as in-text references.
_MD_TABLE_CAP_RE = re.compile(
    r"^\s*(?:\*{0,2}(Tabel|Table|TABLE)\s+(\d+)\*{0,2}\s*[\.:]\s+|\*\*(Tabel|Table|TABLE)\s+(\d+)\*\*\s+)(.+)$"
)
_MD_FIG_CAP_RE = re.compile(
    r"^\s*(?:\*{0,2}(Gambar|Figure|Fig\.)\s+(\d+)\*{0,2}\s*[\.:]\s+|\*\*(Gambar|Figure|Fig\.)\s+(\d+)\*\*\s+)(.+)$"
)

# In-text reference patterns
_TABLE_REF_RE = re.compile(r"\b(?:Tabel|Tables?)\s+(\d+)\b", re.IGNORECASE)
_FIG_ABBR_REF_RE = re.compile(r"\bFigs?\.\s*(\d+)\b")
_FIG_FULL_REF_RE = re.compile(r"\bFigures?\s+(\d+)\b", re.IGNORECASE)
_FIG_ID_REF_RE = re.compile(r"\bGambar\s+(\d+)\b", re.IGNORECASE)

_EQ_TAG_MD_RE = re.compile(r"\\tag\{\s*(\d+)\s*\}|\(\s*(\d+)\s*\)\s*\$\$")
_EQ_STANDALONE_LINE_RE = re.compile(r"(?:[=+\-−∑∫√≈≤≥×/\\]|frac|sum).*\(\s*(\d{1,2})\s*\)\s*$")
_EQ_REF_ABBR_RE = re.compile(r"\bEqs?\.\s*\(?(\d+)\)?")
_EQ_REF_FULL_RE = re.compile(r"\bEquations?\s*\(?(\d+)\)?", re.IGNORECASE)
_EQ_REF_ID_RE = re.compile(r"\bPersamaan\s*\(?(\d+)\)?", re.IGNORECASE)
_LATEX_EQREF_RE = re.compile(r"\\eqref\{([^}]+)\}|\\ref\{eq:([^}]+)\}")

_POS_REF_RE = re.compile(
    r"\b(?:Tabel|Tables?|Gambar|Figs?\.|Figures?)\s+\d+\s+"
    r"(?:di\s+bawah(?:\s+ini)?|di\s+atas|berikut(?:\s+ini)?|below|above)\b",
    re.IGNORECASE,
)

_DI_MANA_AFTER_EQ_RE = re.compile(r"\bdi\s+mana\b|\bdimana\b", re.IGNORECASE)


def _strip_refs_and_code(text: str, is_latex: bool) -> str:
    m_ref = _REF_HEADER_RE.search(text)
    if m_ref:
        text = text[: m_ref.start()]
    if not is_latex:
        text = re.sub(r"```.*?```", " ", text, flags=re.DOTALL)
    else:
        text = re.sub(r"\\begin\{(?:verbatim|lstlisting)\}.*?\\end\{(?:verbatim|lstlisting)\}", " ", text, flags=re.DOTALL)
    return text


def _find_gaps_and_dups(nums: List[int]) -> Tuple[List[int], List[int]]:
    dups = sorted({n for n in nums if nums.count(n) > 1})
    uniq = sorted(set(nums))
    gaps: List[int] = []
    if uniq:
        expected = list(range(1, max(uniq) + 1))
        gaps = [x for x in expected if x not in uniq]
    return gaps, dups


def analyze_layout_elements(text: str, *, is_latex: bool = False) -> Dict[str, Any]:
    """Audit tables, figures, equations, captions, and heading hierarchy."""
    body = _strip_refs_and_code(text, is_latex=is_latex)
    lines = body.splitlines()
    findings: List[Dict[str, Any]] = []
    penalty = 0

    def add_finding(category: str, severity_pts: int, message: str, examples: Optional[List[str]] = None) -> None:
        nonlocal penalty
        penalty += severity_pts
        findings.append(
            {
                "category": category,
                "examples": examples or [],
                "message": message,
            }
        )

    # 1. Tables & Figures extraction
    table_caps: List[int] = []
    fig_caps: List[int] = []
    table_cap_lines: List[int] = []
    fig_cap_lines: List[int] = []
    table_caption_below_detected: List[str] = []
    eq_nums: List[int] = []
    eq_lines: List[int] = []
    latex_eq_labels: Dict[str, int] = {}

    if is_latex:
        for i, m in enumerate(re.finditer(r"\\begin\{table\*?\}(.*?)\\end\{table\*?\}", body, re.DOTALL), start=1):
            block = m.group(1)
            if "\\caption" in block:
                table_caps.append(i)
                cap_pos = block.find("\\caption")
                tab_pos = block.find("\\begin{tabular")
                if tab_pos != -1 and cap_pos > tab_pos:
                    table_caption_below_detected.append(f"Table {i}")
        for i, m in enumerate(re.finditer(r"\\begin\{figure\*?\}(.*?)\\end\{figure\*?\}", body, re.DOTALL), start=1):
            if "\\caption" in m.group(1):
                fig_caps.append(i)
        eq_counter = 0
        for m in re.finditer(r"\\begin\{equation\}(.*?)\\end\{equation\}", body, re.DOTALL):
            eq_counter += 1
            eq_nums.append(eq_counter)
            lbl_m = re.search(r"\\label\{([^}]+)\}", m.group(1))
            if lbl_m:
                latex_eq_labels[lbl_m.group(1)] = eq_counter
            tail = body[m.end() : m.end() + 80]
            if _DI_MANA_AFTER_EQ_RE.search(tail):
                add_finding(
                    "equation_dimana",
                    5,
                    "Ditemukan 'di mana' tepat setelah persamaan; gunakan 'dengan ... menyatakan ...' sesuai EYD V.",
                    [f"Persamaan ({eq_counter})"],
                )
        prose_for_refs = re.sub(r"\\caption\{[^}]*\}", " ", body)
    else:
        cap_line_set: Set[int] = set()
        for idx, raw in enumerate(lines):
            s = raw.strip()
            mt = _MD_TABLE_CAP_RE.match(s)
            if mt:
                lbl_word = mt.group(1) or mt.group(3)
                num = int(mt.group(2) or mt.group(4))
                table_caps.append(num)
                table_cap_lines.append(idx)
                cap_line_set.add(idx)
                # Check if table caption appears immediately BELOW a markdown pipe table
                prev_idx = idx - 1
                while prev_idx >= 0 and not lines[prev_idx].strip():
                    prev_idx -= 1
                if prev_idx >= 0 and lines[prev_idx].strip().startswith("|"):
                    table_caption_below_detected.append(f"{lbl_word} {num}")
                continue
            mf = _MD_FIG_CAP_RE.match(s)
            if mf:
                num = int(mf.group(2) or mf.group(4))
                fig_caps.append(num)
                fig_cap_lines.append(idx)
                cap_line_set.add(idx)
                continue

            # Display equation lines
            m_tag = _EQ_TAG_MD_RE.search(s)
            if m_tag:
                en = int(m_tag.group(1) or m_tag.group(2))
                eq_nums.append(en)
                eq_lines.append(idx)
                continue
            if not s.startswith("#") and not s.startswith("|") and _EQ_STANDALONE_LINE_RE.search(s):
                m_ln = _EQ_STANDALONE_LINE_RE.search(s)
                if m_ln:
                    eq_nums.append(int(m_ln.group(1)))
                    eq_lines.append(idx)

        # Check 'di mana' right after display equation (within next 2 non-empty lines)
        for el_idx in eq_lines:
            checked = 0
            for k in range(el_idx + 1, min(len(lines), el_idx + 4)):
                nxt = lines[k].strip()
                if not nxt:
                    continue
                checked += 1
                if _DI_MANA_AFTER_EQ_RE.search(nxt):
                    add_finding(
                        "equation_dimana",
                        5,
                        "Hindari 'di mana' tepat setelah rumus (EYD V); gunakan 'dengan ... menyatakan ...' atau 'keterangan:'.",
                        [nxt[:50]],
                    )
                    break
                if checked >= 1:
                    break

        # Strip caption lines before scanning in-text cross-references
        prose_for_refs = "\n".join(ln for i, ln in enumerate(lines) if i not in cap_line_set)

    # Check in-text references
    table_refs = [int(m.group(1)) for m in _TABLE_REF_RE.finditer(prose_for_refs)]
    fig_abbr_refs = [int(m.group(1)) for m in _FIG_ABBR_REF_RE.finditer(prose_for_refs)]
    fig_full_refs = [int(m.group(1)) for m in _FIG_FULL_REF_RE.finditer(prose_for_refs)]
    fig_id_refs = [int(m.group(1)) for m in _FIG_ID_REF_RE.finditer(prose_for_refs)]
    fig_all_refs = fig_abbr_refs + fig_full_refs + fig_id_refs

    eq_abbr_refs = [int(m.group(1)) for m in _EQ_REF_ABBR_RE.finditer(prose_for_refs)]
    eq_full_refs = [int(m.group(1)) for m in _EQ_REF_FULL_RE.finditer(prose_for_refs)]
    eq_id_refs = [int(m.group(1)) for m in _EQ_REF_ID_RE.finditer(prose_for_refs)]
    eq_all_refs = eq_abbr_refs + eq_full_refs + eq_id_refs
    if is_latex:
        for m in _LATEX_EQREF_RE.finditer(prose_for_refs):
            key = m.group(1) or ("eq:" + (m.group(2) or ""))
            if key in latex_eq_labels:
                eq_all_refs.append(latex_eq_labels[key])

    # Tables checks
    t_gaps, t_dups = _find_gaps_and_dups(table_caps)
    if t_gaps:
        add_finding("table_numbering_gap", 8, f"Penomoran tabel melompat (hilang: {t_gaps}).", [str(x) for x in t_gaps])
    if t_dups:
        add_finding("table_numbering_duplicate", 8, f"Nomor tabel duplikat: {t_dups}.", [str(x) for x in t_dups])
    orphan_tables = sorted(set(table_caps) - set(table_refs))
    if orphan_tables and not is_latex:
        add_finding("orphan_table", 10, "Ada tabel ber-caption yang tidak dirujuk di dalam teks.", [f"Tabel/Table {x}" for x in orphan_tables])
    dangling_tables = sorted(set(table_refs) - set(table_caps))
    if dangling_tables and table_caps:
        add_finding("dangling_table_ref", 10, "Ada rujukan tabel di teks tanpa caption yang cocok.", [f"Tabel/Table {x}" for x in dangling_tables])
    if table_caption_below_detected:
        add_finding("table_caption_position", 8, "Judul tabel harus ditempatkan di ATAS tabel, bukan di bawah.", table_caption_below_detected)

    # Figures checks
    f_gaps, f_dups = _find_gaps_and_dups(fig_caps)
    if f_gaps:
        add_finding("figure_numbering_gap", 8, f"Penomoran gambar melompat (hilang: {f_gaps}).", [str(x) for x in f_gaps])
    if f_dups:
        add_finding("figure_numbering_duplicate", 8, f"Nomor gambar duplikat: {f_dups}.", [str(x) for x in f_dups])
    orphan_figs = sorted(set(fig_caps) - set(fig_all_refs))
    if orphan_figs and not is_latex:
        add_finding("orphan_figure", 10, "Ada gambar ber-caption yang tidak dirujuk di dalam teks.", [f"Gambar/Fig {x}" for x in orphan_figs])
    dangling_figs = sorted(set(fig_all_refs) - set(fig_caps))
    if dangling_figs and fig_caps:
        add_finding("dangling_figure_ref", 10, "Ada rujukan gambar di teks tanpa caption yang cocok.", [f"Gambar/Fig {x}" for x in dangling_figs])
    if fig_abbr_refs and fig_full_refs:
        add_finding(
            "mixed_figure_label",
            6,
            "Gaya rujukan gambar tercampur ('Fig. N' dan 'Figure N'). Pilih satu secara konsisten.",
            [f"Fig. ({len(fig_abbr_refs)}x)", f"Figure ({len(fig_full_refs)}x)"],
        )

    # Equations checks
    e_gaps, e_dups = _find_gaps_and_dups(eq_nums)
    if e_gaps:
        add_finding("equation_numbering_gap", 8, f"Penomoran persamaan melompat (hilang: {e_gaps}).", [str(x) for x in e_gaps])
    if e_dups:
        add_finding("equation_numbering_duplicate", 8, f"Nomor persamaan duplikat: {e_dups}.", [str(x) for x in e_dups])
    orphan_eqs = sorted(set(eq_nums) - set(eq_all_refs))
    if orphan_eqs:
        add_finding("orphan_equation", 8, "Ada persamaan bernomor yang belum dirujuk di teks.", [f"({x})" for x in orphan_eqs])
    if eq_abbr_refs and eq_full_refs:
        add_finding(
            "mixed_equation_label",
            6,
            "Gaya rujukan persamaan tercampur ('Eq. (N)' dan 'Equation (N)'). Pilih satu secara konsisten.",
            [f"Eq. ({len(eq_abbr_refs)}x)", f"Equation ({len(eq_full_refs)}x)"],
        )

    # Positional references ('Tabel 1 di bawah ini', 'Figure 1 below')
    pos_hits = [m.group(0) for m in _POS_REF_RE.finditer(prose_for_refs)]
    if pos_hits:
        add_finding(
            "positional_reference",
            min(12, len(pos_hits) * 4),
            "Rujukan posisional ('di bawah ini'/'below'/'above') jarang dipakai di korpus Scopus/SINTA (<1,4%). Sebut nomor langsung.",
            sorted(set(pos_hits))[:5],
        )

    # Heading hierarchy & numbering consistency
    heading_levels: List[Tuple[int, str]] = []
    if is_latex:
        for m in re.finditer(r"\\(section|subsection|subsubsection)\*?\{([^}]+)\}", body):
            lvl = {"section": 1, "subsection": 2, "subsubsection": 3}[m.group(1)]
            heading_levels.append((lvl, m.group(2).strip()))
    else:
        for ln in lines:
            mh = re.match(r"^(#{1,6})\s+(.+)$", ln.strip())
            if mh:
                heading_levels.append((len(mh.group(1)), mh.group(2).strip()))

    prev_lvl: Optional[int] = None
    jumps: List[str] = []
    for lvl, title in heading_levels:
        if prev_lvl is not None and lvl > prev_lvl + 1:
            jumps.append(f"H{prev_lvl}->H{lvl} ({title[:30]})")
        prev_lvl = lvl
    if jumps:
        add_finding(
            "heading_level_jump",
            6,
            "Hierarki heading melompati level (mis. ## langsung ke ####).",
            jumps[:4],
        )

    top_headings = [t for lvl, t in heading_levels if lvl in (1, 2)]
    has_arabic = any(re.match(r"^\d+[\.\)\s]", t) for t in top_headings)
    has_roman = any(re.match(r"^[IVX]+[\.\)\s]", t) for t in top_headings)
    if has_arabic and has_roman:
        add_finding(
            "mixed_heading_numbering",
            6,
            "Penomoran heading utama tercampur (Romawi 'I.' dan Arab '1.'). Gunakan satu gaya.",
        )

    score = max(0, min(100, 100 - penalty))
    return {
        "status": "PASS" if not findings else "WARN",
        "layout_score": score,
        "counts": {
            "tables_captioned": len(table_caps),
            "tables_referenced": len(set(table_refs)),
            "figures_captioned": len(fig_caps),
            "figures_referenced": len(set(fig_all_refs)),
            "equations_numbered": len(eq_nums),
            "equations_referenced": len(set(eq_all_refs)),
            "headings": len(heading_levels),
        },
        "findings": findings,
    }


def _render_text(report: Dict[str, Any]) -> str:
    c = report["counts"]
    lines = [
        "=== Audit Tata Letak, Rumus, Tabel & Gambar ===",
        f"Status : {report['status']}  |  Skor Tata Letak: {report['layout_score']}/100",
        "Elemen : Tabel {}/{} dirujuk | Gambar {}/{} dirujuk | Rumus {}/{} dirujuk | Heading {}".format(
            c["tables_captioned"], c["tables_referenced"],
            c["figures_captioned"], c["figures_referenced"],
            c["equations_numbered"], c["equations_referenced"],
            c["headings"],
        ),
    ]
    if report["findings"]:
        lines.append("\nCatatan perbaikan:")
        for f in report["findings"]:
            ex = f" [{', '.join(f['examples'])}]" if f["examples"] else ""
            lines.append(f"  - [{f['category']}]{ex}: {f['message']}")
    else:
        lines.append("\nSeluruh elemen tata letak, rumus, tabel, dan gambar konsisten.")
    return "\n".join(lines)


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        description="Audit konsistensi rumus, tabel, gambar, caption, dan hierarki heading."
    )
    parser.add_argument("manuscript", help="Path ke naskah (.md, .txt, .tex, .docx)")
    parser.add_argument("--strict", action="store_true", help="Exit 1 bila ada temuan WARN")
    parser.add_argument("--json", action="store_true", help="Tampilkan output JSON")
    args = parser.parse_args(argv)

    try:
        text = read_document_text(args.manuscript)
    except (OSError, ValueError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2

    is_latex = os.path.splitext(args.manuscript)[1].lower() == ".tex"
    report = analyze_layout_elements(text, is_latex=is_latex)
    if args.json:
        print(json.dumps(report, indent=2, ensure_ascii=False))
    else:
        print(_render_text(report))

    if args.strict and report["status"] == "WARN":
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
