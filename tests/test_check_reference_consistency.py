"""Unit tests for check_reference_consistency.py."""

from __future__ import annotations

import os
import sys
import unittest

SCRIPTS_DIR = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    "skills",
    "jurnal-ilmiah",
    "scripts",
)
if SCRIPTS_DIR not in sys.path:
    sys.path.insert(0, SCRIPTS_DIR)

from check_reference_consistency import check_consistency  # noqa: E402


class TestReferenceConsistency(unittest.TestCase):
    def test_apa_clean_bidirectional_match(self) -> None:
        text = (
            "## Pendahuluan\n"
            "Studi awal (Sari & Putra, 2023) dan riset lanjut (Wijaya et al., 2022).\n"
            "Sejalan dengan Sari & Putra (2023), hasil ini stabil.\n\n"
            "## Daftar Pustaka\n\n"
            "Sari, D., & Putra, A. (2023). Judul A. Jurnal A, 1(1), 1-10. https://doi.org/10.1000/abc\n\n"
            "Wijaya, B., Santoso, C., & Lestari, D. (2022). Judul B. Jurnal B, 2(1), 11-20.\n"
        )
        res = check_consistency(text, style="apa", current_year=2026)
        self.assertTrue(res["ok"])
        self.assertEqual(res["missing_in_references"], [])
        self.assertEqual(res["uncited_in_body"], [])
        self.assertEqual(res["stats"]["with_doi_count"], 1)

    def test_apa_detects_missing_uncited_and_duplicate(self) -> None:
        text = (
            "## Pendahuluan\n"
            "Temuan oleh (Hantu, 2024) dan (Sari, 2023; Budi, 2022).\n\n"
            "## Daftar Pustaka\n\n"
            "Sari, D. (2023). Judul A. Jurnal A.\n\n"
            "Sari, D. (2023). Judul A duplikat. Jurnal A.\n\n"
            "Budi, E. (2022). Judul B. Jurnal B.\n\n"
            "Takpernah, F. (2021). Judul C. Jurnal C.\n"
        )
        res = check_consistency(text, style="apa", current_year=2026)
        self.assertFalse(res["ok"])
        self.assertEqual(res["missing_in_references"], ["Hantu, 2024"])
        self.assertEqual(res["uncited_in_body"], ["Takpernah, 2021"])
        self.assertEqual(res["duplicate_references"], ["Sari, 2023"])

    def test_ieee_ranges_and_missing(self) -> None:
        text = (
            "## Introduction\n"
            "Prior work [1], [2, 3], and [4–5] explored CNNs. Missing [6].\n\n"
            "## References\n"
            "[1] A. One, 'T1,' J1, 2022.\n"
            "[2] B. Two, 'T2,' J2, 2023.\n"
            "[3] C. Three, 'T3,' J3, 2024.\n"
            "[4] D. Four, 'T4,' J4, 2025.\n"
            "[5] E. Five, 'T5,' J5, 2021.\n"
            "[7] F. Seven, 'T7,' J7, 2020.\n"
        )
        res = check_consistency(text, style="auto", current_year=2026)
        self.assertEqual(res["style"], "ieee")
        self.assertFalse(res["ok"])
        self.assertEqual(res["missing_in_references"], ["[6]"])
        self.assertEqual(res["uncited_in_body"], ["[7]"])

    def test_bibtex_latex_consistency(self) -> None:
        tex = r"\section{Intro} See \cite{smith2023,missing2024} and \citet{sari2022}."
        bib = (
            "@article{smith2023,\n  year = {2023},\n  doi = {10.1000/x}\n}\n"
            "@article{sari2022,\n  year = {2022}\n}\n"
            "@article{unused2020,\n  year = {2020}\n}\n"
        )
        res = check_consistency(tex, style="bibtex", bib_text=bib, current_year=2026)
        self.assertFalse(res["ok"])
        self.assertEqual(res["missing_in_references"], ["missing2024"])
        self.assertEqual(res["uncited_in_body"], ["unused2020"])
        self.assertEqual(res["stats"]["with_doi_count"], 1)


if __name__ == "__main__":
    unittest.main()
