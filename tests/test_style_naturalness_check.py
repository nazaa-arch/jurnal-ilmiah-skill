"""Unit tests for style_naturalness_check.py (corpus-calibrated anti-AI audit)."""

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

from style_naturalness_check import analyze_style_naturalness, main  # noqa: E402


class TestStyleNaturalnessCheck(unittest.TestCase):
    def test_ai_heavy_english_triggers_multiple_warnings(self) -> None:
        text = """## Introduction

In today's evolving landscape, deep learning plays a crucial role as we delve into a rich tapestry of medical imaging — offering a testament to transformative innovation, thereby highlighting its pivotal impact.

Furthermore, meticulous pipelines seamlessly harness multifaceted features — underscoring the paramount importance of accuracy, thereby demonstrating remarkable results.

Moreover, these groundbreaking frameworks foster intricate representations, thereby paving the way for future clinical deployment.

Additionally, it is worth noting that this realm continues to embark on novel journeys.
"""
        report = analyze_style_naturalness(text, lang="auto", tier="scopus-q1")
        self.assertEqual(report["lang"], "en")
        self.assertEqual(report["status"], "WARN")
        self.assertLess(report["naturalness_score"], 60)
        cats = {f["category"] for f in report["findings"]}
        self.assertIn("ai_cliches", cats)
        self.assertIn("participial_tails", cats)
        self.assertIn("em_dash_overuse", cats)
        self.assertIn("transition_clustering", cats)

    def test_ai_heavy_indonesian_and_monotonous_cadence(self) -> None:
        text = """## Pendahuluan

Seiring dengan perkembangan teknologi di era digital saat ini, analisis data medis memegang peran yang sangat vital dan menjadi hal yang krusial.

Selain itu, pendekatan ini menyelami pola data klinis secara mendalam untuk menghasilkan wawasan yang berharga dan bukti nyata bagi semua tenaga medis.

Lebih lanjut, hasil pengujian ini menggarisbawahi bahwa tidak dapat dipungkiri bahwa lanskap layanan kesehatan modern membutuhkan sebuah solusi cerdas yang terpadu.

Oleh karena itu, kerangka kerja baru ini dirancang untuk memenuhi kebutuhan evaluasi klinis yang cepat pada berbagai rumah sakit daerah di Indonesia.

Selain itu, metode pembelajaran mesin terawasi ini mampu meningkatkan akurasi klasifikasi penyakit pasien secara konsisten pada seluruh kelompok usia dewasa modern.

Lebih lanjut, proses validasi silang lima lipatan digunakan untuk memastikan kestabilan performa model ketika diterapkan pada data pengujian baru di klinik.
"""
        report = analyze_style_naturalness(text, lang="auto", tier="sinta-2")
        self.assertEqual(report["lang"], "id")
        self.assertEqual(report["status"], "WARN")
        cats = {f["category"] for f in report["findings"]}
        self.assertIn("ai_cliches", cats)
        self.assertIn("transition_clustering", cats)
        self.assertIn("low_burstiness", cats)

    def test_natural_scopus_prose_passes_cleanly(self) -> None:
        text = """## Abstract

Early triage of pneumonia from chest radiographs remains constrained by limited computing capacity in primary care clinics. This study evaluates a lightweight convolutional neural network (CNN) based on MobileNetV3-Small for binary pneumonia classification. A public dataset of 5,856 radiographs was partitioned into stratified training, validation, and test sets, with images resized, normalized, and geometrically augmented before training. On the held-out test set, the model reached 92.4% accuracy, 93.1% sensitivity, and a 92.6% F1-score. Its 10.8 MB footprint was substantially smaller than the VGG16 baseline. Compact CNNs may assist preliminary screening on low-power hardware. Prospective multi-center validation is still required before clinical deployment.

## References

Smith, J. (2024). Sample entry.
"""
        report = analyze_style_naturalness(text, lang="auto", tier="scopus-q1")
        self.assertEqual(report["lang"], "en")
        self.assertEqual(report["status"], "PASS")
        self.assertEqual(report["naturalness_score"], 100)
        self.assertEqual(report["findings"], [])

    def test_cli_json_and_strict_exit_code(self) -> None:
        ai_text = "In today's realm, we delve into a pivotal tapestry, thereby highlighting transformative gains."
        with tempfile.NamedTemporaryFile("w", suffix=".md", delete=False, encoding="utf-8") as tmp:
            tmp.write(ai_text)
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
