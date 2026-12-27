"""Unit tests for check_doi.py (mocked Crossref API + offline fallback)."""

from __future__ import annotations

import os
import sys
import unittest
import urllib.error
from typing import Any, Dict

SCRIPTS_DIR = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    "skills",
    "jurnal-ilmiah",
    "scripts",
)
if SCRIPTS_DIR not in sys.path:
    sys.path.insert(0, SCRIPTS_DIR)

from check_doi import (  # noqa: E402
    extract_dois_with_context,
    is_valid_doi_syntax,
    normalize_doi,
    verify_dois,
)


class TestCheckDoi(unittest.TestCase):
    def test_normalize_and_extract_dois(self) -> None:
        self.assertEqual(normalize_doi("https://doi.org/10.1038/s41586-021-03819-2."), "10.1038/s41586-021-03819-2")
        self.assertEqual(normalize_doi("doi: 10.1145/12345.67890,"), "10.1145/12345.67890")
        self.assertTrue(is_valid_doi_syntax("10.1038/s41586-021-03819-2"))
        self.assertFalse(is_valid_doi_syntax("not-a-doi"))

        text = (
            "Jumper, J. (2021). AlphaFold. https://doi.org/10.1038/s41586-021-03819-2.\n"
            "Duplicate doi:10.1038/s41586-021-03819-2\n"
        )
        items = extract_dois_with_context(text)
        self.assertEqual(len(items), 1)
        self.assertEqual(items[0][0], "10.1038/s41586-021-03819-2")

    def test_verified_and_metadata_mismatch(self) -> None:
        def fake_fetch(doi: str, **_kw: Any) -> Dict[str, Any]:
            if doi == "10.1038/valid":
                return {
                    "message": {
                        "title": ["Real Paper"],
                        "author": [{"family": "Jumper"}],
                        "published-print": {"date-parts": [[2021]]},
                        "container-title": ["Nature"],
                    }
                }
            raise urllib.error.HTTPError("https://api.crossref.org", 404, "Not Found", {}, None)  # type: ignore[arg-type]

        res_ok = verify_dois(
            [("10.1038/valid", "Jumper, J. (2021). Real Paper. https://doi.org/10.1038/valid")],
            fetcher=fake_fetch,
        )
        self.assertTrue(res_ok["ok"])
        self.assertEqual(res_ok["counts"]["verified"], 1)

        res_mismatch = verify_dois(
            [("10.1038/valid", "Smith, A. (2024). Wrong citation pointing to real DOI.")],
            fetcher=fake_fetch,
        )
        self.assertFalse(res_mismatch["ok"])
        self.assertEqual(res_mismatch["counts"]["metadata_mismatch"], 1)

        res_404 = verify_dois([("10.1038/missing", "")], fetcher=fake_fetch)
        self.assertFalse(res_404["ok"])
        self.assertEqual(res_404["counts"]["not_found"], 1)

    def test_offline_and_network_error_graceful(self) -> None:
        res_off = verify_dois([("10.1038/s41586-021-03819-2", "")], offline=True)
        self.assertTrue(res_off["ok"])
        self.assertEqual(res_off["counts"]["syntax_ok_offline"], 1)

        def fail_net(_doi: str, **_kw: Any) -> Dict[str, Any]:
            raise urllib.error.URLError("offline")

        res_net = verify_dois([("10.1038/s41586-021-03819-2", "")], fetcher=fail_net)
        self.assertTrue(res_net["ok"])
        self.assertTrue(res_net["network_warning"])
        self.assertEqual(res_net["counts"]["network_unavailable"], 1)


if __name__ == "__main__":
    unittest.main()
