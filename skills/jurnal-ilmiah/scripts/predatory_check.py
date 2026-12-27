#!/usr/bin/env python3
"""Heuristic predatory-journal red-flag checker (zero-dependency, non-definitive).

Checks objective warning signs (ISSN ISO 3297 Mod-11 checksum, bogus impact metrics,
unrealistic review turnaround, guaranteed acceptance language, free webmail editorial
contacts, overly broad scope, APC anomalies) and optionally queries DOAJ API (--online).

Exit codes:
  0 = no high-risk flags detected
  1 = one or more red flags detected (requires manual verification)
  2 = file/argument error
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from typing import Any, Callable, Dict, List, Optional

_SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if _SCRIPT_DIR not in sys.path:
    sys.path.insert(0, _SCRIPT_DIR)

from _text_io import read_document_text  # noqa: E402

_ISSN_RE = re.compile(r"^(\d{4})-?(\d{3}[\dX])$", re.IGNORECASE)
_FREE_EMAIL_RE = re.compile(r"\b[A-Za-z0-9._%+-]+@(?:gmail|yahoo|hotmail|outlook|ymail)\.(?:com|co\.id|net)\b", re.IGNORECASE)

_BOGUS_METRICS = [
    ("Global Impact Factor", re.compile(r"\b(?:global\s+impact\s+factor|GIF)\b", re.IGNORECASE)),
    ("SJIF (Scientific Journal Impact Factor)", re.compile(r"\bSJIF\b")),
    ("Index Copernicus Value (ICV)", re.compile(r"\b(?:index\s+copernicus|\bICV\b)", re.IGNORECASE)),
    ("Cosmos Impact Factor", re.compile(r"\bcosmos\s+impact\s+factor\b", re.IGNORECASE)),
    ("Universal Impact Factor (UIF)", re.compile(r"\b(?:universal\s+impact\s+factor|\bUIF\b)", re.IGNORECASE)),
    ("InfoBase Index", re.compile(r"\binfobase\s+index\b", re.IGNORECASE)),
]

_SPAM_PHRASES = [
    ("janji acceptance / pasti terbit", re.compile(r"\b(?:guaranteed\s+(?:acceptance|publication)|100%\s+acceptance|pasti\s+terbit|dijamin\s+diterima)\b", re.IGNORECASE)),
    ("klaim rapid/fast-track ekstrem", re.compile(r"\b(?:publish(?:ed)?\s+in\s+(?:24|48|72)\s+hours?|review\s+in\s+[1-3]\s+days?|terbit\s+dalam\s+[1-5]\s+hari)\b", re.IGNORECASE)),
    ("pujian/call-for-papers generik", re.compile(r"\b(?:esteemed\s+researcher|warm\s+greetings\s+from|kindly\s+submit\s+your\s+unpublished)\b", re.IGNORECASE)),
    ("klaim scope segala bidang", re.compile(r"\b(?:all\s+(?:areas|fields|disciplines)\s+of\s+(?:science|knowledge|research)|semua\s+bidang\s+ilmu)\b", re.IGNORECASE)),
]

_BROAD_SCOPE_TERMS = [
    "engineering",
    "medicine",
    "medical",
    "law",
    "literature",
    "business",
    "agriculture",
    "education",
    "psychology",
    "physics",
    "economics",
    "kedokteran",
    "hukum",
    "sastra",
    "pertanian",
    "teknik",
    "pendidikan",
    "ekonomi",
]

OFFICIAL_LINKS = [
    "SINTA: https://sinta.kemdiktisaintek.go.id",
    "Garuda: https://garuda.kemdiktisaintek.go.id",
    "Scopus Sources: https://www.scopus.com/sources",
    "WoS Master Journal List: https://mjl.clarivate.com",
    "DOAJ: https://doaj.org",
    "Think. Check. Submit.: https://thinkchecksubmit.org",
]


def validate_issn(issn: str) -> bool:
    """Validate ISO 3297 ISSN Mod-11 checksum."""
    m = _ISSN_RE.match(issn.strip())
    if not m:
        return False
    digits = (m.group(1) + m.group(2)).upper()
    total = 0
    for idx, ch in enumerate(digits[:7]):
        total += int(ch) * (8 - idx)
    rem = total % 11
    expected = "0" if rem == 0 else ("X" if 11 - rem == 10 else str(11 - rem))
    return digits[7] == expected


def _fetch_json(url: str, timeout: float = 10.0) -> Dict[str, Any]:
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": "jurnal-ilmiah-skill/2.0.0 (https://github.com/nazaa-arch/jurnal-ilmiah-skill)",
            "Accept": "application/json",
        },
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8", errors="replace"))


def _check_doaj(issn: str, fetcher: Callable[..., Dict[str, Any]], timeout: float) -> Dict[str, Any]:
    url = "https://doaj.org/api/search/journals/issn:{}".format(urllib.parse.quote(issn.strip(), safe=""))
    try:
        data = fetcher(url, timeout=timeout)
        total = int(data.get("total", 0)) if isinstance(data, dict) else 0
        return {"checked": True, "in_doaj": total > 0, "detail": "Ditemukan di DOAJ." if total > 0 else "Tidak ditemukan di DOAJ (bukan otomatis predator)."}
    except (urllib.error.URLError, urllib.error.HTTPError, TimeoutError, OSError, ValueError) as exc:
        return {"checked": False, "in_doaj": None, "detail": "Gagal mengecek DOAJ ({}).".format(exc)}


def analyze_journal(
    *,
    name: str = "",
    url: str = "",
    issn: str = "",
    apc_usd: Optional[float] = None,
    review_days: Optional[int] = None,
    scope: str = "",
    claims_text: str = "",
    online: bool = False,
    timeout: float = 10.0,
    fetcher: Optional[Callable[..., Dict[str, Any]]] = None,
) -> Dict[str, Any]:
    """Evaluate heuristic predatory-journal indicators (non-definitive)."""
    flags: List[Dict[str, str]] = []
    combined_text = " ".join([name, scope, claims_text])

    if issn:
        if not validate_issn(issn):
            flags.append(
                {
                    "severity": "HIGH",
                    "code": "INVALID_ISSN_CHECKSUM",
                    "detail": "ISSN '{}' gagal validasi checksum ISO 3297 Mod-11.".format(issn),
                }
            )

    if review_days is not None:
        if review_days <= 3:
            flags.append(
                {
                    "severity": "HIGH",
                    "code": "UNREALISTIC_REVIEW_SPEED",
                    "detail": "Klaim review {} hari sangat tidak wajar untuk peer-review substantif.".format(review_days),
                }
            )
        elif review_days <= 7:
            flags.append(
                {
                    "severity": "MEDIUM",
                    "code": "VERY_FAST_REVIEW",
                    "detail": "Klaim review {} hari perlu diverifikasi kualitas peer-review-nya.".format(review_days),
                }
            )

    if apc_usd is not None:
        if apc_usd >= 3500:
            flags.append(
                {
                    "severity": "MEDIUM",
                    "code": "HIGH_APC_VERIFY",
                    "detail": "APC USD {:.0f} tinggi — pastikan benar-benar penerbit bereputasi dan transparan.".format(apc_usd),
                }
            )
        elif 0 < apc_usd <= 150:
            flags.append(
                {
                    "severity": "LOW",
                    "code": "LOW_APC_CHECK_INDEX",
                    "detail": "APC USD {:.0f} sangat rendah — wajar untuk beberapa jurnal lokal/SINTA, tetapi pastikan proses review asli.".format(apc_usd),
                }
            )

    if _FREE_EMAIL_RE.search(combined_text):
        flags.append(
            {
                "severity": "MEDIUM",
                "code": "FREE_WEBMAIL_CONTACT",
                "detail": "Kontak editor menggunakan email gratis (gmail/yahoo/dll.) tanpa domain institusi.",
            }
        )

    for label, pat in _BOGUS_METRICS:
        if pat.search(combined_text):
            flags.append(
                {
                    "severity": "HIGH",
                    "code": "SUSPECT_METRIC",
                    "detail": "Mengklaim metrik meragukan / bukan standar Scopus/Clarivate: {}.".format(label),
                }
            )

    for label, pat in _SPAM_PHRASES:
        if pat.search(combined_text):
            flags.append(
                {
                    "severity": "HIGH",
                    "code": "RED_FLAG_LANGUAGE",
                    "detail": "Terdeteksi redaksi peringatan: {}.".format(label),
                }
            )

    if scope:
        lowered = scope.lower()
        hits = [term for term in _BROAD_SCOPE_TERMS if term in lowered]
        if len(set(hits)) >= 4:
            flags.append(
                {
                    "severity": "MEDIUM",
                    "code": "OVERLY_BROAD_SCOPE",
                    "detail": "Scope tampak terlalu luas ({} disiplin berbeda: {}).".format(
                        len(set(hits)), ", ".join(sorted(set(hits)))
                    ),
                }
            )

    if url and url.lower().startswith("http://"):
        flags.append(
            {
                "severity": "LOW",
                "code": "NON_HTTPS_URL",
                "detail": "Situs jurnal tidak menggunakan HTTPS.",
            }
        )

    doaj_result: Optional[Dict[str, Any]] = None
    if online and issn and validate_issn(issn):
        fetch_fn = fetcher if fetcher is not None else _fetch_json
        doaj_result = _check_doaj(issn, fetch_fn, timeout)

    high_count = sum(1 for f in flags if f["severity"] == "HIGH")
    med_count = sum(1 for f in flags if f["severity"] == "MEDIUM")
    if high_count >= 1 or med_count >= 2:
        risk = "HIGH"
    elif med_count == 1 or flags:
        risk = "MEDIUM"
    else:
        risk = "LOW"

    return {
        "journal_name": name or "(tidak disebutkan)",
        "issn": issn or None,
        "risk_level": risk,
        "flags": flags,
        "doaj": doaj_result,
        "disclaimer": (
            "Hasil ini BUKAN vonis definitif jurnal predator, melainkan indikator awal "
            "untuk verifikasi manual di basis data resmi."
        ),
        "verify_links": OFFICIAL_LINKS,
        "ok": risk == "LOW",
    }


def _render_text(report: Dict[str, Any]) -> str:
    lines = [
        "=== Cek Indikator Jurnal Predator (Heuristik) ===",
        "Jurnal       : {}".format(report["journal_name"]),
        "ISSN         : {}".format(report["issn"] or "-"),
        "Tingkat flag : {}".format(report["risk_level"]),
    ]
    if report["flags"]:
        lines.append("\nIndikator terdeteksi:")
        for fl in report["flags"]:
            lines.append("  - [{}] {}: {}".format(fl["severity"], fl["code"], fl["detail"]))
    else:
        lines.append("\nTidak ada tanda peringatan kasar yang terdeteksi dari input yang diberikan.")
    if report["doaj"] is not None:
        lines.append("\nDOAJ API: {}".format(report["doaj"]["detail"]))
    lines.append("\nDisclaimer: {}".format(report["disclaimer"]))
    lines.append("Verifikasi manual di:")
    for link in report["verify_links"]:
        lines.append("  - {}".format(link))
    return "\n".join(lines)


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        description="Cek indikator kasar jurnal predator & validasi checksum ISSN (non-definitif)."
    )
    parser.add_argument("--name", default="", help="Nama jurnal")
    parser.add_argument("--url", default="", help="URL situs jurnal")
    parser.add_argument("--issn", default="", help="ISSN jurnal (mis. 1234-5678)")
    parser.add_argument("--apc-usd", type=float, default=None, help="Biaya APC dalam USD")
    parser.add_argument("--review-days", type=int, default=None, help="Klaim durasi peer-review (hari)")
    parser.add_argument("--scope", default="", help="Ringkasan aims & scope jurnal")
    parser.add_argument("--claims", default="", help="Teks email undangan / klaim indexing")
    parser.add_argument("--file", default=None, help="File teks berisi email undangan / info jurnal")
    parser.add_argument("--online", action="store_true", help="Cek tambahan ke DOAJ API (butuh internet)")
    parser.add_argument("--timeout", type=float, default=10.0, help="Timeout HTTP dalam detik")
    parser.add_argument("--json", action="store_true", help="Tampilkan output JSON")
    args = parser.parse_args(argv)

    claims_text = args.claims
    if args.file:
        try:
            claims_text = (claims_text + "\n" + read_document_text(args.file)).strip()
        except (OSError, ValueError) as exc:
            print("Error: {}".format(exc), file=sys.stderr)
            return 2

    report = analyze_journal(
        name=args.name,
        url=args.url,
        issn=args.issn,
        apc_usd=args.apc_usd,
        review_days=args.review_days,
        scope=args.scope,
        claims_text=claims_text,
        online=args.online,
        timeout=args.timeout,
    )
    if args.json:
        print(json.dumps(report, indent=2, ensure_ascii=False))
    else:
        print(_render_text(report))
    return 0 if report["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
