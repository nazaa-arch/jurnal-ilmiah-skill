"""Unit tests for check_layout_elements.py (equations, tables, figures, headings)."""

from __future__ import annotations

import io
import json
import os
import sys
import tempfile
import unittest
from contextlib import redirect_stdout

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPTS_DIR = os.path.join(REPO_ROOT, "skills", "jurnal-ilmiah", "scripts")
if SCRIPTS_DIR not in sys.path:
    sys.path.insert(0, SCRIPTS_DIR)

from check_layout_elements import analyze_layout_elements, main  # noqa: E402


class TestCheckLayoutElements(unittest.TestCase):
    def test_clean_markdown_manuscript_passes(self) -> None:
        text = """# Judul Artikel

## 1. Metode

Evaluasi model dihitung mengikuti Persamaan (1),

$$F1 = \\frac{2PR}{P + R}, \\tag{1}$$

dengan P menyatakan presisi dan R menyatakan recall.

## 2. Hasil

Tabel 1 merangkum perbandingan akurasi dan latensi antarskenario.

Tabel 1. Perbandingan kinerja model pada data uji.

| Model | Akurasi |
| --- | ---: |
| Baseline | 91,2% |
| MobileNetV3 | 92,4% |

Gambar 1 menyajikan kurva ROC rata-rata dari validasi silang lima lipatan.

Gambar 1. Kurva ROC model yang diusulkan pada lima lipatan uji.
"""
        report = analyze_layout_elements(text, is_latex=False)
        self.assertEqual(report["status"], "PASS")
        self.assertEqual(report["layout_score"], 100)
        self.assertEqual(report["counts"]["tables_captioned"], 1)
        self.assertEqual(report["counts"]["figures_captioned"], 1)
        self.assertEqual(report["counts"]["equations_numbered"], 1)

    def test_detects_layout_equation_table_figure_issues(self) -> None:
        text = """## 1. Pendahuluan

#### Subbagian Melompat

## II. Hasil

$$y = wx + b \\tag{1}$$

di mana w adalah bobot model.

$$z = ax + c \\tag{3}$$

As shown in Fig. 1 and Figure 2 below, performance rises. Also see Table 1 below and Table 4.

| Model | Skor |
| --- | ---: |
| A | 90 |

Table 1. Caption mistakenly below table.

Table 3. Orphan table with gap.

Figure 1. First figure.
"""
        report = analyze_layout_elements(text, is_latex=False)
        self.assertEqual(report["status"], "WARN")
        cats = {f["category"] for f in report["findings"]}
        self.assertIn("heading_level_jump", cats)
        self.assertIn("mixed_heading_numbering", cats)
        self.assertIn("equation_dimana", cats)
        self.assertIn("equation_numbering_gap", cats)
        self.assertIn("orphan_equation", cats)
        self.assertIn("table_caption_position", cats)
        self.assertIn("table_numbering_gap", cats)
        self.assertIn("orphan_table", cats)
        self.assertIn("dangling_table_ref", cats)
        self.assertIn("mixed_figure_label", cats)
        self.assertIn("positional_reference", cats)

    def test_clean_latex_document_passes(self) -> None:
        tex = r"""\section{Methods}
The loss is computed using \eqref{eq:ce}.
\begin{equation}
\label{eq:ce}
L = -\sum y \log(\hat{y}).
\end{equation}
\section{Results}
Table 1 summarizes accuracy, and Fig. 1 shows training curves.
\begin{table}
\caption{Model accuracy.}
\begin{tabular}{lc}A & 92.4\end{tabular}
\end{table}
\begin{figure}
\caption{Training loss curve.}
\end{figure}
"""
        report = analyze_layout_elements(tex, is_latex=True)
        self.assertEqual(report["status"], "PASS")
        self.assertEqual(report["counts"]["equations_referenced"], 1)

    def test_cli_json_and_strict_exit_code(self) -> None:
        bad = "## 1. Test\n\n#### Jump\n\nSee Table 1 below.\n"
        with tempfile.NamedTemporaryFile("w", suffix=".md", delete=False, encoding="utf-8") as tmp:
            tmp.write(bad)
            path = tmp.name
        try:
            buf = io.StringIO()
            with redirect_stdout(buf):
                rc_warn = main([path, "--json"])
            self.assertEqual(rc_warn, 0)
            parsed = json.loads(buf.getvalue())
            self.assertEqual(parsed["status"], "WARN")

            buf2 = io.StringIO()
            with redirect_stdout(buf2):
                rc_strict = main([path, "--strict"])
            self.assertEqual(rc_strict, 1)
        finally:
            os.unlink(path)


if __name__ == "__main__":
    unittest.main()
