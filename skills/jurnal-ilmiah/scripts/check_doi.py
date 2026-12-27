#!/usr/bin/env python3
"""Verify DOIs in a manuscript or bibliography via Crossref API (zero-dependency).

Uses stdlib urllib.request (no pip install required). Supports --offline syntax-only
validation and degrades gracefully when no internet access is available.

Also cross-checks Crossref publication year and first author surname against the
surrounding reference line to catch real DOIs that point to the wrong paper.

Exit codes:
  0 = all DOIs valid (or syntax-valid in --offline mode)
  1 = invalid, not found, or metadata mismatch detected
  2 = file/argument error
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from typing import Any, Callable, Dict, List, Optional, Tuple

_SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if _SCRIPT_DIR not in sys.path:
    sys.path.insert(0, _SCRIPT_DIR)

from _text_io import read_document_text  # noqa: E402

DOI_EXTRACT_RE = re.compile(
    r"(?:https?://(?:dx\.)?doi\.org/|doi\s*:\s*|\b)(10\.\d{4,9}/[^\s,;)\]>\"']+)",
    re.IGNORECASE,
)
DOI_SYNTAX_RE = re.compile(r"^10\.\d{4,9}/[-._;()/:A-Za-z0-9]+$")
_YEAR_RE = re.compile(r"\b((?:19|20)\d{2})\b")

CROSSREF_API = "https://api.crossref.org/works/"


def normalize_doi(raw: str) -> str:
    """Strip prefixes and trailing punctuation from a DOI string."""
    doi = raw.strip()
    doi = re.sub(r"^https?://(?:dx\.)?doi\.org/", "", doi, flags=re.IGNORECASE)
    doi = re.sub(r"^doi\s*:\s*", "", doi, flags=re.IGNORECASE)
    doi = doi.rstrip(".,;:)]>\"'")
    return doi


def is_valid_doi_syntax(doi: str) -> bool:
    """Return True if DOI matches standard Crossref/IDF syntax."""
    return bool(DOI_SYNTAX_RE.match(doi))


def extract_dois_with_context(text: str) -> List[Tuple[str, str]]:
    """Extract unique DOIs preserving order along with their surrounding line."""
    found: List[Tuple[str, str]] = []
    seen = set()
    for line in text.splitlines():
        for match in DOI_EXTRACT_RE.finditer(line):
            doi = normalize_doi(match.group(1))
            key = doi.lower()
            if doi and key not in seen:
                seen.add(key)
                found.append((doi, line.strip()))
    return found


def fetch_crossref_work(
    doi: str,
    *,
    timeout: float = 10.0,
    mailto: Optional[str] = None,
    retries: int = 2,
) -> Dict[str, Any]:
    """Fetch work metadata from Crossref REST API using stdlib urllib."""
    url = CROSSREF_API + urllib.parse.quote(doi, safe="")
    ua = "jurnal-ilmiah-skill/2.0.0 (https://github.com/nazaa-arch/jurnal-ilmiah-skill)"
    if mailto:
        ua += " (mailto:{})".format(mailto)
    req = urllib.request.Request(url, headers={"User-Agent": ua, "Accept": "application/json"})
    last_exc: Optional[Exception] = None
    for attempt in range(retries + 1):
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return json.loads(resp.read().decode("utf-8", errors="replace"))
        except urllib.error.HTTPError as exc:
            if exc.code == 404:
                raise
            last_exc = exc
            if exc.code in (429, 500, 502, 503, 504) and attempt < retries:
                time.sleep(0.6 * (attempt + 1))
                continue
            raise
        except (urllib.error.URLError, TimeoutError, OSError) as exc:
            last_exc = exc
            if attempt < retries:
                time.sleep(0.4 * (attempt + 1))
                continue
            raise
    if last_exc is not None:
        raise last_exc
    raise RuntimeError("Gagal menghubungi Crossref API.")


def _extract_metadata(payload: Dict[str, Any]) -> Dict[str, Any]:
    msg = payload.get("message", {}) if isinstance(payload, dict) else {}
    titles = msg.get("title") or []
    title = str(titles[0]) if titles else ""
    authors = msg.get("author") or []
    first_family = ""
    if authors and isinstance(authors[0], dict):
        first_family = str(authors[0].get("family") or "")
    year: Optional[int] = None
    for date_key in ("published-print", "published-online", "issued", "created"):
        part = msg.get(date_key, {})
        date_parts = part.get("date-parts") if isinstance(part, dict) else None
        if date_parts and isinstance(date_parts[0], list) and date_parts[0]:
            try:
                year = int(date_parts[0][0])
                break
            except (ValueError, TypeError):
                continue
    container = msg.get("container-title") or []
    journal = str(container[0]) if container else ""
    return {
        "title": title,
        "first_author": first_family,
        "year": year,
        "journal": journal,
    }


def _check_context_mismatch(context: str, meta: Dict[str, Any]) -> List[str]:
    issues: List[str] = []
    if not context:
        return issues
    # Strip the DOI URL itself before checking year/author inside context line
    ctx_no_doi = DOI_EXTRACT_RE.sub(" ", context)
    years_in_ctx = {int(y) for y in _YEAR_RE.findall(ctx_no_doi)}
    meta_year = meta.get("year")
    if meta_year and years_in_ctx and meta_year not in years_in_ctx:
        issues.append(
            "Tahun Crossref ({}) tidak cocok dengan teks referensi ({})".format(
                meta_year, sorted(years_in_ctx)
            )
        )
    first_author = str(meta.get("first_author") or "").strip()
    if len(first_author) >= 3 and len(ctx_no_doi.strip()) >= 20:
        if first_author.lower() not in ctx_no_doi.lower():
            issues.append(
                "Nama belakang penulis pertama Crossref ('{}') tidak muncul di baris referensi.".format(
                    first_author
                )
            )
    return issues


def verify_dois(
    items: List[Tuple[str, str]],
    *,
    offline: bool = False,
    timeout: float = 10.0,
    mailto: Optional[str] = None,
    fetcher: Optional[Callable[..., Dict[str, Any]]] = None,
) -> Dict[str, Any]:
    """Verify a list of (doi, context_line) tuples."""
    fetch_fn = fetcher if fetcher is not None else fetch_crossref_work
    results: List[Dict[str, Any]] = []
    counts = {
        "verified": 0,
        "syntax_ok_offline": 0,
        "invalid_syntax": 0,
        "not_found": 0,
        "metadata_mismatch": 0,
        "network_unavailable": 0,
    }
    network_error_seen = False

    for doi, context in items:
        if not is_valid_doi_syntax(doi):
            counts["invalid_syntax"] += 1
            results.append({"doi": doi, "status": "INVALID_SYNTAX", "detail": "Format DOI tidak valid."})
            continue
        if offline or network_error_seen:
            counts["syntax_ok_offline"] += 1
            status = "SYNTAX_OK_OFFLINE" if offline else "NETWORK_UNAVAILABLE"
            if not offline:
                counts["syntax_ok_offline"] -= 1
                counts["network_unavailable"] += 1
            results.append(
                {
                    "doi": doi,
                    "status": status,
                    "detail": "Mode offline: hanya sintaks divalidasi."
                    if offline
                    else "Akses jaringan Crossref tidak tersedia; dilewati.",
                }
            )
            continue
        try:
            payload = fetch_fn(doi, timeout=timeout, mailto=mailto)
        except urllib.error.HTTPError as exc:
            if exc.code == 404:
                counts["not_found"] += 1
                results.append(
                    {"doi": doi, "status": "NOT_FOUND", "detail": "DOI tidak ditemukan di Crossref (HTTP 404)."}
                )
            else:
                counts["network_unavailable"] += 1
                results.append(
                    {
                        "doi": doi,
                        "status": "NETWORK_UNAVAILABLE",
                        "detail": "Crossref mengembalikan HTTP {}.".format(exc.code),
                    }
                )
            continue
        except (urllib.error.URLError, TimeoutError, OSError, ValueError) as exc:
            network_error_seen = True
            counts["network_unavailable"] += 1
            results.append(
                {
                    "doi": doi,
                    "status": "NETWORK_UNAVAILABLE",
                    "detail": "Tidak dapat terhubung ke Crossref ({}).".format(exc),
                }
            )
            continue

        meta = _extract_metadata(payload)
        mismatches = _check_context_mismatch(context, meta)
        if mismatches:
            counts["metadata_mismatch"] += 1
            results.append(
                {
                    "doi": doi,
                    "status": "METADATA_MISMATCH",
                    "metadata": meta,
                    "detail": "; ".join(mismatches),
                }
            )
        else:
            counts["verified"] += 1
            results.append({"doi": doi, "status": "VERIFIED", "metadata": meta, "detail": "OK"})

    has_fatal = (
        counts["invalid_syntax"] > 0
        or counts["not_found"] > 0
        or counts["metadata_mismatch"] > 0
    )
    return {
        "total": len(items),
        "offline": offline,
        "counts": counts,
        "results": results,
        "ok": not has_fatal,
        "network_warning": counts["network_unavailable"] > 0,
    }


def _render_text(report: Dict[str, Any]) -> str:
    lines = [
        "=== Verifikasi DOI (Crossref API) ===",
        "Total DOI ditemukan : {}".format(report["total"]),
        "Mode                : {}".format("OFFLINE (sintaks saja)" if report["offline"] else "ONLINE"),
    ]
    c = report["counts"]
    lines.append(
        "Ringkasan           : verified={} | offline_ok={} | mismatch={} | not_found={} | invalid={} | net_err={}".format(
            c["verified"],
            c["syntax_ok_offline"],
            c["metadata_mismatch"],
            c["not_found"],
            c["invalid_syntax"],
            c["network_unavailable"],
        )
    )
    for row in report["results"]:
        meta = row.get("metadata") or {}
        extra = ""
        if meta.get("year") or meta.get("first_author"):
            extra = " [{} {}]".format(meta.get("first_author", ""), meta.get("year", "")).rstrip()
            extra = " " + extra.lstrip()
        lines.append("  - [{}] {}{} — {}".format(row["status"], row["doi"], extra, row["detail"]))
    if report["network_warning"]:
        lines.append(
            "\nCatatan: Koneksi Crossref tidak tersedia. Validasi online dilewati; jalankan ulang saat online."
        )
    return "\n".join(lines)


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        description="Validasi sintaks dan metadata DOI via Crossref API (zero-dependency)."
    )
    parser.add_argument("manuscript", nargs="?", default=None, help="Path ke naskah (.md/.txt/.tex/.bib/.docx)")
    parser.add_argument("--doi", action="append", default=[], help="DOI spesifik (boleh diulang)")
    parser.add_argument("--offline", action="store_true", help="Validasi sintaks saja tanpa akses internet")
    parser.add_argument("--timeout", type=float, default=10.0, help="Timeout HTTP dalam detik (default: 10)")
    parser.add_argument("--mailto", default=None, help="Email opsional untuk Crossref polite pool")
    parser.add_argument("--json", action="store_true", help="Tampilkan output JSON")
    args = parser.parse_args(argv)

    items: List[Tuple[str, str]] = []
    if args.manuscript:
        try:
            text = read_document_text(args.manuscript)
        except (OSError, ValueError) as exc:
            print("Error: {}".format(exc), file=sys.stderr)
            return 2
        items.extend(extract_dois_with_context(text))
    for raw_doi in args.doi:
        items.append((normalize_doi(raw_doi), ""))

    if not items and not args.manuscript:
        parser.print_usage(sys.stderr)
        return 2

    report = verify_dois(items, offline=args.offline, timeout=args.timeout, mailto=args.mailto)
    if args.json:
        print(json.dumps(report, indent=2, ensure_ascii=False))
    else:
        print(_render_text(report))
    return 0 if report["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
