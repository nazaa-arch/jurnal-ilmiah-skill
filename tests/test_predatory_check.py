"""Unit tests for predatory_check.py."""

from __future__ import annotations

import os
import sys
import unittest
from typing import Any, Dict

SCRIPTS_DIR = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    "skills",
    "jurnal-ilmiah",
    "scripts",
)
if SCRIPTS_DIR not in sys.path:
    sys.path.insert(0, SCRIPTS_DIR)

from predatory_check import analyze_journal, validate_issn  # noqa: E402


class TestPredatoryCheck(unittest.TestCase):
    def test_issn_checksum_validation(self) -> None:
        self.assertTrue(validate_issn("0028-0836"))  # Nature
        self.assertTrue(validate_issn("0317-8471"))
        self.assertTrue(validate_issn("2049-3630"))
        self.assertFalse(validate_issn("1234-5678"))
        self.assertFalse(validate_issn("abcd-efgh"))

    def test_flags_predatory_indicators(self) -> None:
        res = analyze_journal(
            name="International Journal of All Science",
            issn="1234-5678",
            url="http://example-journal.test",
            apc_usd=4000,
            review_days=2,
            scope="engineering, medicine, law, literature, business",
            claims_text="Guaranteed acceptance! Global Impact Factor 9.5. Email editor@gmail.com",
        )
        self.assertFalse(res["ok"])
        self.assertEqual(res["risk_level"], "HIGH")
        codes = {f["code"] for f in res["flags"]}
        self.assertIn("INVALID_ISSN_CHECKSUM", codes)
        self.assertIn("UNREALISTIC_REVIEW_SPEED", codes)
        self.assertIn("SUSPECT_METRIC", codes)
        self.assertIn("RED_FLAG_LANGUAGE", codes)
        self.assertIn("FREE_WEBMAIL_CONTACT", codes)
        self.assertIn("OVERLY_BROAD_SCOPE", codes)
        self.assertIn("BUKAN vonis definitif", res["disclaimer"])

    def test_clean_journal_with_mocked_doaj(self) -> None:
        def fake_doaj(_url: str, **_kw: Any) -> Dict[str, Any]:
            return {"total": 1}

        res = analyze_journal(
            name="Journal of Clean Computing",
            issn="0028-0836",
            url="https://journal.example.edu",
            review_days=45,
            online=True,
            fetcher=fake_doaj,
        )
        self.assertTrue(res["ok"])
        self.assertEqual(res["risk_level"], "LOW")
        self.assertTrue(res["doaj"]["in_doaj"])


if __name__ == "__main__":
    unittest.main()
