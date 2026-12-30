"""Structural validation tests for jurnal-ilmiah Agent Skill & Claude plugin manifests."""

from __future__ import annotations

import json
import os
import re
import unittest

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILL_DIR = os.path.join(REPO_ROOT, "skills", "jurnal-ilmiah")


class TestSkillStructure(unittest.TestCase):
    def test_frontmatter_contains_only_generic_agent_skill_fields(self) -> None:
        skill_md = os.path.join(SKILL_DIR, "SKILL.md")
        with open(skill_md, "r", encoding="utf-8") as fh:
            content = fh.read()
        m = re.match(r"^---\n(.*?)\n---\n", content, flags=re.DOTALL)
        self.assertIsNotNone(m, "SKILL.md must begin with YAML frontmatter")
        keys = []
        for line in m.group(1).splitlines():  # type: ignore[union-attr]
            km = re.match(r"^([A-Za-z0-9_-]+):", line)
            if km:
                keys.append(km.group(1))
        self.assertEqual(keys, ["name", "description"])
        self.assertIn("name: jurnal-ilmiah", m.group(1))  # type: ignore[union-attr]

    def test_all_routed_files_exist(self) -> None:
        expected_refs = [
            "pola-korpus-scopus-sinta.md",
            "rumus-tabel-gambar-layout.md",
            "gaya-bahasa-id.md",
            "academic-english.md",
            "phrasebank.md",
            "sitasi.md",
            "target-jurnal-predator.md",
            "response-reviewer.md",
            "skripsi-ke-artikel.md",
            "checklist-submit.md",
            "deklarasi-etika-ai.md",
        ]
        for fname in expected_refs:
            self.assertTrue(
                os.path.isfile(os.path.join(SKILL_DIR, "references", fname)),
                "Missing reference: " + fname,
            )

        expected_scripts = [
            "_text_io.py",
            "check_doi.py",
            "check_layout_elements.py",
            "check_reference_consistency.py",
            "predatory_check.py",
            "style_naturalness_check.py",
            "word_count.py",
            "pre_submit_gate.py",
        ]
        for fname in expected_scripts:
            self.assertTrue(
                os.path.isfile(os.path.join(SKILL_DIR, "scripts", fname)),
                "Missing script: " + fname,
            )

        for fname in ("abstrak-sebelum-sesudah.md", "sampel-naskah-uji.md"):
            self.assertTrue(
                os.path.isfile(os.path.join(SKILL_DIR, "examples", fname)),
                "Missing example: " + fname,
            )

    def test_plugin_manifests_valid_and_v220(self) -> None:
        with open(os.path.join(REPO_ROOT, ".claude-plugin", "plugin.json"), encoding="utf-8") as fh:
            plugin = json.load(fh)
        self.assertEqual(plugin["name"], "jurnal-ilmiah")
        self.assertEqual(plugin["version"], "2.2.0")

        with open(os.path.join(REPO_ROOT, ".claude-plugin", "marketplace.json"), encoding="utf-8") as fh:
            mkt = json.load(fh)
        self.assertEqual(mkt["name"], "jurnal-ilmiah-skill")
        self.assertEqual(mkt["plugins"][0]["source"], "./")

    def test_integrity_rules_preserved_in_parent_skill(self) -> None:
        with open(os.path.join(SKILL_DIR, "SKILL.md"), encoding="utf-8") as fh:
            content = fh.read()
        self.assertIn("Jangan pernah mengarang referensi", content)
        self.assertIn("periksa-submit", content)
        self.assertIn("indikasi umum", content.lower())


if __name__ == "__main__":
    unittest.main()
