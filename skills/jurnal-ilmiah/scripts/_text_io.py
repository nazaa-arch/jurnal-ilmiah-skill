"""Shared zero-dependency document reader helpers for jurnal-ilmiah scripts.

Supports .md, .txt, .tex, .bib, and .docx (via stdlib zipfile + ElementTree).
Compatible with Python 3.7+.
"""

from __future__ import annotations

import os
import re
import zipfile
from typing import List, Optional, Tuple
from xml.etree import ElementTree as ET

_W_NS = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"

_REF_HEADING_RE = re.compile(
    r"^\s*(?:#{1,6}\s*|\\section\*?\{)?\s*"
    r"(?:daftar\s+pustaka|referensi|rujukan|references|bibliography|works\s+cited)"
    r"\s*\}?\s*:?\s*$",
    re.IGNORECASE,
)

_LATEX_CMD_INLINE_RE = re.compile(
    r"\\(?:emph|textit|textbf|texttt|underline|mbox|text)\{([^{}]*)\}"
)
_LATEX_SKIP_ENV_RE = re.compile(
    r"\\begin\{(?:equation|align|gather|figure|table|verbatim|lstlisting)\*?\}.*?"
    r"\\end\{(?:equation|align|gather|figure|table|verbatim|lstlisting)\*?\}",
    re.DOTALL,
)
_LATEX_SECTION_RE = re.compile(
    r"\\(?:sub)*section\*?(?:\[[^\]]*\])?\{([^{}]*)\}"
)
_LATEX_COMMENT_RE = re.compile(r"(?<!\\)%.*$")


def read_document_text(path: str) -> str:
    """Read plain text from .md, .txt, .tex, .bib, or .docx files."""
    if not os.path.exists(path):
        raise FileNotFoundError("File tidak ditemukan: {}".format(path))
    ext = os.path.splitext(path)[1].lower()
    if ext == ".docx":
        return _read_docx_text(path)
    with open(path, "r", encoding="utf-8", errors="replace") as handle:
        return handle.read()


def _read_docx_text(path: str) -> str:
    """Extract paragraph text from a .docx archive without external libraries."""
    paragraphs: List[str] = []
    with zipfile.ZipFile(path, "r") as zf:
        if "word/document.xml" not in zf.namelist():
            raise ValueError("Arsip .docx tidak valid (word/document.xml tidak ditemukan).")
        raw_xml = zf.read("word/document.xml")
    root = ET.fromstring(raw_xml)
    for para in root.iter(_W_NS + "p"):
        # Preserve heading cues briefly if style contains Heading
        style_name = ""
        p_style = para.find(".//" + _W_NS + "pStyle")
        if p_style is not None:
            style_name = p_style.attrib.get(_W_NS + "val", "")
        chunks: List[str] = []
        for elem in para.iter():
            if elem.tag == _W_NS + "t" and elem.text:
                chunks.append(elem.text)
            elif elem.tag == _W_NS + "tab":
                chunks.append(" ")
            elif elem.tag == _W_NS + "br":
                chunks.append("\n")
        line = "".join(chunks).strip()
        if not line:
            continue
        if style_name.lower().startswith("heading"):
            paragraphs.append("## " + line)
        else:
            paragraphs.append(line)
    return "\n\n".join(paragraphs)


def read_docx_core_author(path: str) -> Optional[str]:
    """Read dc:creator metadata from a .docx file if present (for blind-review check)."""
    if os.path.splitext(path)[1].lower() != ".docx":
        return None
    try:
        with zipfile.ZipFile(path, "r") as zf:
            if "docProps/core.xml" not in zf.namelist():
                return None
            root = ET.fromstring(zf.read("docProps/core.xml"))
    except (zipfile.BadZipFile, ET.ParseError, OSError):
        return None
    for elem in root.iter():
        if elem.tag.endswith("}creator") and elem.text and elem.text.strip():
            return elem.text.strip()
    return None


def strip_latex_markup(text: str) -> str:
    """Convert common LaTeX constructs into plain text for counting and checks."""
    cleaned_lines = [_LATEX_COMMENT_RE.sub("", line) for line in text.splitlines()]
    out = "\n".join(cleaned_lines)
    out = _LATEX_SKIP_ENV_RE.sub(" ", out)
    out = _LATEX_SECTION_RE.sub(lambda m: "\n## " + m.group(1) + "\n", out)
    for _ in range(3):
        out = _LATEX_CMD_INLINE_RE.sub(lambda m: m.group(1), out)
    out = re.sub(r"\\(?:cite|citep|citet|parencite|textcite|ref|label)\*?\{[^{}]*\}", " ", out)
    out = re.sub(r"\\[a-zA-Z]+\*?(?:\[[^\]]*\])?", " ", out)
    out = out.replace("{", " ").replace("}", " ")
    return out


def split_body_and_references(text: str) -> Tuple[str, str]:
    """Split a manuscript into (body_text, references_text)."""
    lines = text.splitlines()
    split_idx: Optional[int] = None
    for idx, line in enumerate(lines):
        if _REF_HEADING_RE.match(line.strip()):
            split_idx = idx
            break
        # Also detect BibTeX/thebibliography start
        if re.match(r"^\s*\\begin\{thebibliography\}", line):
            split_idx = idx
            break
    if split_idx is None:
        return text, ""
    body = "\n".join(lines[:split_idx])
    refs = "\n".join(lines[split_idx + 1 :])
    refs = re.sub(r"\\end\{thebibliography\}.*$", "", refs, flags=re.DOTALL)
    return body, refs
