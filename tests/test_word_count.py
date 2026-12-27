"""Unit tests for word_count.py and stdlib .docx reading."""

from __future__ import annotations

import os
import sys
import tempfile
import unittest
import zipfile

SCRIPTS_DIR = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    "skills",
    "jurnal-ilmiah",
    "scripts",
)
if SCRIPTS_DIR not in sys.path:
    sys.path.insert(0, SCRIPTS_DIR)

from _text_io import read_document_text, read_docx_core_author  # noqa: E402
from word_count import analyze_word_counts  # noqa: E402


class TestWordCountAndDocx(unittest.TestCase):
    def test_imrad_word_counts_and_limits(self) -> None:
        md = (
            "# Judul Penelitian\n\n"
            "## Abstrak\nSatu dua tiga empat lima.\n\n"
            "## Pendahuluan\nIni paragraf pendahuluan berisi sepuluh kata untuk pengujian otomatis saja.\n\n"
            "## Metode\nData dikumpulkan lalu dianalisis secara kuantitatif.\n\n"
            "## Hasil dan Pembahasan\nModel mencapai akurasi 92,4% pada pengujian sintetis.\n\n"
            "## Kesimpulan\nMetode ini efektif.\n\n"
            "## Daftar Pustaka\nSari, A. (2023). Judul.\n"
        )
        res = analyze_word_counts(md, max_words=500, abstract_min=3, abstract_max=20)
        self.assertTrue(res["ok"])
        self.assertIn("results_discussion", res["sections"])
        self.assertEqual(res["warnings"], [])

        too_short = analyze_word_counts(md, min_words=1000)
        self.assertFalse(too_short["ok"])
        self.assertTrue(len(too_short["issues"]) == 1)

    def test_latex_word_count(self) -> None:
        tex = (
            "\\section{Introduction}\n"
            "This study proposes \\emph{lightweight} models \\cite{a2023}.\n"
            "% ignored comment words words words\n"
            "\\section{Methods}\n"
            "Experiments were performed.\n"
        )
        res = analyze_word_counts(tex, is_latex=True)
        self.assertIn("introduction", res["sections"])
        self.assertIn("methods", res["sections"])
        self.assertNotIn("ignored", tex.splitlines()[0])

    def test_docx_reader_and_author_metadata(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            docx_path = os.path.join(tmp, "sample.docx")
            doc_xml = (
                '<?xml version="1.0" encoding="UTF-8"?>'
                '<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
                "<w:body>"
                "<w:p><w:pPr><w:pStyle w:val=\"Heading1\"/></w:pPr>"
                "<w:r><w:t>Pendahuluan</w:t></w:r></w:p>"
                "<w:p><w:r><w:t>Teks isi naskah uji.</w:t></w:r></w:p>"
                "</w:body></w:document>"
            )
            core_xml = (
                '<?xml version="1.0" encoding="UTF-8"?>'
                '<cp:coreProperties xmlns:cp="http://schemas.openxmlformats.org/package/2006/metadata/core-properties" '
                'xmlns:dc="http://purl.org/dc/elements/1.1/">'
                "<dc:creator>Penulis Rahasia</dc:creator>"
                "</cp:coreProperties>"
            )
            with zipfile.ZipFile(docx_path, "w") as zf:
                zf.writestr("word/document.xml", doc_xml)
                zf.writestr("docProps/core.xml", core_xml)

            extracted = read_document_text(docx_path)
            self.assertIn("## Pendahuluan", extracted)
            self.assertIn("Teks isi naskah uji.", extracted)
            self.assertEqual(read_docx_core_author(docx_path), "Penulis Rahasia")


if __name__ == "__main__":
    unittest.main()
