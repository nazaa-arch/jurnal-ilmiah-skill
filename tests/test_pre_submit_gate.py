"""Unit tests for fail-fast 5-gate pre_submit_gate.py."""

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

from pre_submit_gate import run_pre_submit_gate  # noqa: E402

_SAMPLE_PATH = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    "skills",
    "jurnal-ilmiah",
    "examples",
    "sampel-naskah-uji.md",
)


class TestPreSubmitGate(unittest.TestCase):
    def test_sample_manuscript_passes_all_gates(self) -> None:
        with open(_SAMPLE_PATH, encoding="utf-8") as fh:
            text = fh.read()
        res = run_pre_submit_gate(
            text,
            scope_keywords=["cnn", "citra", "medis"],
            require_bilingual=True,
            blind_review=True,
            offline=True,
        )
        self.assertTrue(res["ok"])
        self.assertIsNone(res["stopped_at_gate"])
        self.assertEqual(len(res["gates"]), 5)

    def test_stops_immediately_at_gate_1_on_scope_mismatch(self) -> None:
        text = "## Abstrak\nIni artikel sastra.\n## Daftar Pustaka\nSari (2023)."
        res = run_pre_submit_gate(text, scope_keywords=["blockchain", "smart contract"], fail_fast=True)
        self.assertFalse(res["ok"])
        self.assertEqual(res["stopped_at_gate"], 1)
        self.assertEqual([g["status"] for g in res["gates"]], ["FATAL", "SKIPPED", "SKIPPED", "SKIPPED", "SKIPPED"])

    def test_stops_at_gate_2_on_placeholder_and_blind_review_leak(self) -> None:
        text = (
            "Penulis: Budi Santoso\n"
            "## Abstrak\nRiset CNN [PERLU SITASI].\n"
            "## Abstract\nCNN study.\n"
            "## Pendahuluan\nTeks.\n"
            "## Daftar Pustaka\nSari (2023).\n"
        )
        res = run_pre_submit_gate(
            text,
            scope_keywords=["cnn"],
            require_bilingual=True,
            blind_review=True,
            docx_author="Budi Santoso",
            fail_fast=True,
        )
        self.assertFalse(res["ok"])
        self.assertEqual(res["stopped_at_gate"], 2)
        self.assertEqual(res["gates"][2]["status"], "SKIPPED")
        self.assertEqual(res["gates"][3]["status"], "SKIPPED")
        self.assertEqual(res["gates"][4]["status"], "SKIPPED")

    def test_stops_at_gate_3_on_missing_citation(self) -> None:
        text = (
            "## Abstrak\nRiset CNN medis.\n"
            "## Abstract\nMedical CNN study.\n"
            "## Pendahuluan\nLihat (Fiktif, 2025).\n"
            "## Metode\nUji.\n"
            "## Kesimpulan\nBaik.\n"
            "## Daftar Pustaka\nSari, A. (2023). Judul.\n"
        )
        res = run_pre_submit_gate(text, scope_keywords=["cnn", "medis"], fail_fast=True)
        self.assertFalse(res["ok"])
        self.assertEqual(res["stopped_at_gate"], 3)
        self.assertEqual(res["gates"][3]["status"], "SKIPPED")
        self.assertEqual(res["gates"][4]["status"], "SKIPPED")

    def test_no_fail_fast_runs_all_gates(self) -> None:
        text = "## Abstrak\nArtikel sastra [ISI: angka].\n"
        res = run_pre_submit_gate(text, scope_keywords=["quantum"], fail_fast=False)
        self.assertFalse(res["ok"])
        self.assertTrue(all(g["status"] != "SKIPPED" for g in res["gates"]))


if __name__ == "__main__":
    unittest.main()
