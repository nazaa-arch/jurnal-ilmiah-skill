#!/usr/bin/env python3
"""Zero-dependency stylometric naturalness & anti-AI auditor calibrated on
2,820 abstracts + 350 full-text IMRaD articles from Scopus Q1-Q3 and SINTA 1-2.

Supports .md, .txt, .tex, and .docx via _text_io.py.

Exit codes:
  0 = PASS or WARN (default)
  1 = WARN exceeded strict threshold (only when --strict is set)
  2 = file/argument error
"""

from __future__ import annotations

import argparse
import json
import math
import os
import re
import statistics
import sys
from collections import Counter
from typing import Any, Dict, List, Optional, Tuple

_SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if _SCRIPT_DIR not in sys.path:
    sys.path.insert(0, _SCRIPT_DIR)

from _text_io import read_document_text  # noqa: E402

# Empirical baselines derived from 65,085 filtered body sentences across
# 2,820 abstracts + 350 full-text IMRaD papers (Scopus Q1-Q3 & SINTA 1-2).
TIER_BASELINES: Dict[str, Dict[str, Any]] = {
    "scopus-q1": {
        "lang": "en",
        "mean_words": (19.0, 29.0),
        "cv_min": 0.34,
        "em_dash_max_per_1k": 1.2,
        "participial_max_per_1k": 1.4,
        "add_trans_max_per_1k": 1.6,
        "bullet_max_pct": 8.0,
    },
    "scopus-q2": {
        "lang": "en",
        "mean_words": (18.5, 28.5),
        "cv_min": 0.33,
        "em_dash_max_per_1k": 1.3,
        "participial_max_per_1k": 1.6,
        "add_trans_max_per_1k": 1.8,
        "bullet_max_pct": 8.0,
    },
    "scopus-q3": {
        "lang": "en",
        "mean_words": (18.0, 27.5),
        "cv_min": 0.33,
        "em_dash_max_per_1k": 1.1,
        "participial_max_per_1k": 1.4,
        "add_trans_max_per_1k": 1.8,
        "bullet_max_pct": 10.0,
    },
    "sinta-1": {
        "lang": "en",
        "mean_words": (17.0, 26.5),
        "cv_min": 0.34,
        "em_dash_max_per_1k": 0.8,
        "participial_max_per_1k": 1.0,
        "add_trans_max_per_1k": 1.8,
        "bullet_max_pct": 12.0,
    },
    "sinta-2": {
        "lang": "id",
        "mean_words": (15.0, 24.5),
        "cv_min": 0.35,
        "em_dash_max_per_1k": 0.5,
        "participial_max_per_1k": 0.5,
        "add_trans_max_per_1k": 1.6,
        "bullet_max_pct": 12.0,
    },
}

_AI_CLICHES_EN = [
    "delve",
    "tapestry",
    "testament",
    "realm",
    "embark",
    "in today's",
    "harness",
    "meticulous",
    "groundbreaking",
    "seamlessly",
    "paramount",
    "it is worth noting",
    "transformative",
    "multifaceted",
    "plays a crucial role",
    "foster",
    "intricate",
    "landscape",
    "pivotal",
    "underscore",
]

_AI_CLICHES_ID = [
    "menyelami",
    "menggarisbawahi",
    "tidak dapat dipungkiri",
    "seiring dengan perkembangan",
    "peran yang sangat vital",
    "bukti nyata",
    "wawasan yang berharga",
    "sangat signifikan sekali",
    "di era digital",
    "krusial",
    "lanskap",
    "pada dasarnya",
]

_ADDITIVE_TRANS_EN = [
    "furthermore",
    "moreover",
    "additionally",
    "consequently",
    "importantly",
    "notably",
]

_ADDITIVE_TRANS_ID = [
    "selain itu",
    "lebih lanjut",
    "oleh karena itu",
    "sebagai tambahan",
    "selanjutnya",
    "secara keseluruhan",
]

_PARTICIPIAL_TAIL_RE = re.compile(
    r",\s+(?:thereby|thus|ultimately)?\s*"
    r"(?:highlighting|underscoring|demonstrating|illustrating|showcasing|"
    r"emphasizing|paving|enabling|ensuring|fostering|reinforcing|signaling|"
    r"reflecting|providing|offering)\b",
    re.IGNORECASE,
)

_ID_STOPWORDS = {
    "yang", "dan", "dari", "pada", "dengan", "untuk", "dalam", "ini",
    "tersebut", "penelitian", "metode", "hasil", "dapat", "juga", "atau",
}
_EN_STOPWORDS = {
    "the", "and", "of", "to", "in", "for", "with", "this", "that", "was",
    "were", "are", "from", "study", "results", "method", "using",
}

_ABBREV_RE = re.compile(
    r"\b(?:e\.g|i\.e|et al|vs|fig|eq|ref|dr|prof|mr|mrs|ms|no|vol|pp|st|dkk|dsb|dll|hal|approx|ca|cf)\.",
    re.IGNORECASE,
)
_SENT_SPLIT_RE = re.compile(r"(?<=[.!?])\s+(?=[A-Z0-9(\[\"'])")
_WORD_RE = re.compile(r"[A-Za-zÀ-ÿ0-9]+(?:[-'][A-Za-zÀ-ÿ0-9]+)*")
_REF_HEADER_RE = re.compile(
    r"^\s*(?:#{1,4}\s*)?(?:daftar\s+pustaka|referensi|references|bibliography)\s*$",
    re.IGNORECASE | re.MULTILINE,
)


def _strip_non_prose(text: str, is_latex: bool = False) -> Tuple[str, float]:
    """Remove references, code blocks, tables, and headings; also return bullet %."""
    # Cut off references section
    m_ref = _REF_HEADER_RE.search(text)
    if m_ref:
        text = text[: m_ref.start()]

    if is_latex:
        text = re.sub(r"\\begin\{(?:table|figure|equation|verbatim|lstlisting)\}.*?\\end\{(?:table|figure|equation|verbatim|lstlisting)\}", " ", text, flags=re.DOTALL)
        text = re.sub(r"\\[a-zA-Z]+\*?(?:\[[^\]]*\])?", " ", text)
    else:
        text = re.sub(r"```.*?```", " ", text, flags=re.DOTALL)

    prose_lines: List[str] = []
    bullet_lines = 0
    total_body_lines = 0
    for raw in text.splitlines():
        line = raw.strip()
        if not line:
            prose_lines.append("")
            continue
        # Skip markdown headings, tables, horizontal rules, keyword lines
        if line.startswith("#") or line.startswith("|") or re.fullmatch(r"[-*_]{3,}", line):
            continue
        if re.match(r"^\*{0,2}(?:kata\s+kunci|keywords?)\*{0,2}\s*:", line, re.IGNORECASE):
            continue
        total_body_lines += 1
        if re.match(r"^(?:[-*•]|\d+[\.\)])\s+", line):
            bullet_lines += 1
            # Do not count bullets as prose narrative sentences
            continue
        # Remove inline markdown formatting
        cleaned = re.sub(r"`[^`]+`", " ", line)
        cleaned = re.sub(r"\*\*|\*", "", cleaned)
        prose_lines.append(cleaned)

    bullet_pct = (100.0 * bullet_lines / total_body_lines) if total_body_lines else 0.0
    return "\n".join(prose_lines), bullet_pct


def _detect_language(prose: str) -> str:
    tokens = [w.lower() for w in _WORD_RE.findall(prose)]
    if not tokens:
        return "en"
    id_hits = sum(1 for t in tokens if t in _ID_STOPWORDS)
    en_hits = sum(1 for t in tokens if t in _EN_STOPWORDS)
    return "id" if id_hits >= en_hits else "en"


def _split_sentences(text: str) -> List[str]:
    t = re.sub(r"\s+", " ", text).strip()
    if not t:
        return []
    t = _ABBREV_RE.sub(lambda m: m.group(0).replace(".", "<DOT>"), t)
    t = re.sub(r"(\d)\.(\d)", r"\1<DOT>\2", t)
    out: List[str] = []
    for part in _SENT_SPLIT_RE.split(t):
        s = part.replace("<DOT>", ".").strip()
        if len(_WORD_RE.findall(s)) >= 4:
            out.append(s)
    return out


def analyze_style_naturalness(
    text: str,
    *,
    lang: str = "auto",
    tier: str = "scopus-q1",
    is_latex: bool = False,
) -> Dict[str, Any]:
    """Audit prose naturalness & AI-like habits against Scopus/SINTA baselines."""
    prose, bullet_pct = _strip_non_prose(text, is_latex=is_latex)
    detected_lang = _detect_language(prose) if lang == "auto" else lang
    tier_key = tier if tier in TIER_BASELINES else ("sinta-2" if detected_lang == "id" else "scopus-q1")
    baseline = TIER_BASELINES[tier_key]

    paragraphs = [p.strip() for p in re.split(r"\n\s*\n", prose) if p.strip()]
    sentences: List[str] = []
    para_openers: List[str] = []
    for p in paragraphs:
        ps = _split_sentences(p)
        if not ps:
            continue
        sentences.extend(ps)
        first_words = [w.lower() for w in _WORD_RE.findall(ps[0])[:2]]
        if len(first_words) == 2:
            para_openers.append(" ".join(first_words))

    sent_lengths = [len(_WORD_RE.findall(s)) for s in sentences]
    total_words = len(_WORD_RE.findall(prose))
    per_1k = (1000.0 / total_words) if total_words > 0 else 0.0

    if not sent_lengths or total_words == 0:
        return {
            "status": "WARN",
            "naturalness_score": 0,
            "lang": detected_lang,
            "tier": tier_key,
            "metrics": {"sentence_count": 0, "total_words": total_words},
            "findings": [
                {
                    "category": "insufficient_text",
                    "count": 0,
                    "examples": [],
                    "message": "Tidak cukup prosa untuk diaudit.",
                }
            ],
        }

    mean_len = statistics.mean(sent_lengths)
    median_len = statistics.median(sent_lengths)
    sd_len = statistics.stdev(sent_lengths) if len(sent_lengths) > 1 else 0.0
    cv_len = (sd_len / mean_len) if mean_len > 0 else 0.0
    short_pct = 100.0 * sum(1 for x in sent_lengths if x <= 12) / len(sent_lengths)
    med_pct = 100.0 * sum(1 for x in sent_lengths if 13 <= x <= 25) / len(sent_lengths)
    long_pct = 100.0 * sum(1 for x in sent_lengths if x > 25) / len(sent_lengths)

    em_dash_count = prose.count("—") + len(re.findall(r"(?<!-)--(?!-)", prose))
    em_dash_per_1k = em_dash_count * per_1k
    part_matches = [m.group(0).strip() for m in _PARTICIPIAL_TAIL_RE.finditer(prose)]
    part_per_1k = len(part_matches) * per_1k

    low = prose.lower()
    cliche_list = _AI_CLICHES_ID if detected_lang == "id" else _AI_CLICHES_EN
    cliche_hits: List[Tuple[str, int]] = []
    total_cliche_hits = 0
    for term in cliche_list:
        hits = len(re.findall(r"\b" + re.escape(term) + r"\b", low))
        if hits:
            cliche_hits.append((term, hits))
            total_cliche_hits += hits

    trans_list = _ADDITIVE_TRANS_ID if detected_lang == "id" else _ADDITIVE_TRANS_EN
    trans_hits: List[str] = []
    for s in sentences:
        sl = s.lower()
        for tr in trans_list:
            if sl.startswith(tr + " ") or sl.startswith(tr + ","):
                trans_hits.append(tr)
                break
    add_trans_per_1k = len(trans_hits) * per_1k

    opener_counts = Counter(para_openers)
    repeated_openers = [op for op, cnt in opener_counts.items() if cnt >= 3]

    # Evaluate findings against empirical Scopus/SINTA thresholds
    findings: List[Dict[str, Any]] = []
    penalty = 0

    if total_cliche_hits > 0:
        sample = [f"{t} ({c}x)" for t, c in sorted(cliche_hits, key=lambda x: -x[1])[:8]]
        penalty += min(30, total_cliche_hits * 7)
        findings.append(
            {
                "category": "ai_cliches",
                "count": total_cliche_hits,
                "examples": sample,
                "message": (
                    "Ditemukan kata/frasa klise khas AI yang hampir nol di korpus Scopus Q1-Q3 / SINTA 1-2. "
                    "Ganti dengan verba/nomina akademik konkret."
                ),
            }
        )

    if len(sent_lengths) >= 6 and cv_len < baseline["cv_min"]:
        penalty += 15
        findings.append(
            {
                "category": "low_burstiness",
                "count": len(sent_lengths),
                "examples": [f"CV={cv_len:.3f} (target korpus >= {baseline['cv_min']:.2f})"],
                "message": (
                    "Panjang kalimat terlalu seragam (monoton khas draf AI). "
                    "Variasikan kalimat pendek (8-12 kata) dengan kalimat analitis sedang-panjang."
                ),
            }
        )

    if em_dash_count >= 2 and em_dash_per_1k > baseline["em_dash_max_per_1k"]:
        penalty += min(15, em_dash_count * 3)
        findings.append(
            {
                "category": "em_dash_overuse",
                "count": em_dash_count,
                "examples": [f"{em_dash_per_1k:.2f}/1k kata (batas indikasi {baseline['em_dash_max_per_1k']}/1k)"],
                "message": (
                    "Frekuensi em-dash (—) melebihi kebiasaan korpus jurnal. "
                    "Ganti dengan koma, tanda kurung, titik koma, atau dua kalimat terpisah."
                ),
            }
        )

    if len(part_matches) >= 1 and part_per_1k > baseline["participial_max_per_1k"]:
        penalty += min(15, len(part_matches) * 5)
        findings.append(
            {
                "category": "participial_tails",
                "count": len(part_matches),
                "examples": part_matches[:5],
                "message": (
                    "Ekor partisipial (', thereby highlighting...', ', underscoring...') terlalu sering muncul. "
                    "Hentikan kalimat pada temuan angka atau jelaskan implikasi di kalimat baru."
                ),
            }
        )

    if len(trans_hits) >= 2 and add_trans_per_1k > baseline["add_trans_max_per_1k"]:
        top_tr = [f"{k} ({v}x)" for k, v in Counter(trans_hits).most_common(5)]
        penalty += min(15, (len(trans_hits) - 1) * 4)
        findings.append(
            {
                "category": "transition_clustering",
                "count": len(trans_hits),
                "examples": top_tr,
                "message": (
                    "Pembuka transisi mekanis (Furthermore/Moreover/Selain itu/Lebih lanjut) terlalu padat. "
                    "Jangkar kohesi lewat subjek kalimat sebelumnya."
                ),
            }
        )

    if repeated_openers:
        penalty += min(10, len(repeated_openers) * 4)
        findings.append(
            {
                "category": "repetitive_paragraph_openers",
                "count": len(repeated_openers),
                "examples": repeated_openers[:5],
                "message": "Beberapa paragraf dibuka dengan pola 2 kata yang sama (≥3x). Variasikan struktur kalimat pembuka.",
            }
        )

    if bullet_pct > baseline["bullet_max_pct"]:
        penalty += 10
        findings.append(
            {
                "category": "bullet_overuse",
                "count": round(bullet_pct, 1),
                "examples": [f"{bullet_pct:.1f}% baris (batas korpus {baseline['bullet_max_pct']:.0f}%)"],
                "message": (
                    "Terlalu banyak daftar berpoin di dalam isi prosa. "
                    "Artikel Scopus Q1-Q3 dan SINTA 1-2 mengutamakan paragraf naratif utuh."
                ),
            }
        )

    score = max(0, min(100, 100 - penalty))
    status = "PASS" if not findings else "WARN"

    return {
        "status": status,
        "naturalness_score": score,
        "lang": detected_lang,
        "tier": tier_key,
        "metrics": {
            "sentence_count": len(sent_lengths),
            "total_words": total_words,
            "mean_sentence_words": round(mean_len, 2),
            "median_sentence_words": round(median_len, 2),
            "sd_sentence_words": round(sd_len, 2),
            "cv_burstiness": round(cv_len, 3),
            "pct_short_le12": round(short_pct, 1),
            "pct_medium_13_25": round(med_pct, 1),
            "pct_long_gt25": round(long_pct, 1),
            "em_dash_count": em_dash_count,
            "em_dash_per_1k": round(em_dash_per_1k, 2),
            "participial_tails_count": len(part_matches),
            "participial_tails_per_1k": round(part_per_1k, 2),
            "additive_transitions_per_1k": round(add_trans_per_1k, 2),
            "bullet_line_pct": round(bullet_pct, 1),
            "ai_cliche_hits": total_cliche_hits,
        },
        "findings": findings,
    }


def _render_text(report: Dict[str, Any]) -> str:
    m = report["metrics"]
    lines = [
        f"=== Audit Kealamian Gaya Bahasa ({report['tier']}, lang={report['lang']}) ===",
        f"Status : {report['status']}  |  Skor Kealamian: {report['naturalness_score']}/100",
    ]
    if m.get("sentence_count", 0) > 0:
        lines.append(
            "Ritme  : {} kalimat, {} kata | mean={} | median={} | CV(burstiness)={} | "
            "<=12: {}%, 13-25: {}%, >25: {}%".format(
                m["sentence_count"],
                m["total_words"],
                m["mean_sentence_words"],
                m["median_sentence_words"],
                m["cv_burstiness"],
                m["pct_short_le12"],
                m["pct_medium_13_25"],
                m["pct_long_gt25"],
            )
        )
        lines.append(
            "Sinyal : klise AI={} | em-dash={}/1k | ekor partisipial={}/1k | "
            "transisi aditif={}/1k | bullet={}%".format(
                m["ai_cliche_hits"],
                m["em_dash_per_1k"],
                m["participial_tails_per_1k"],
                m["additive_transitions_per_1k"],
                m["bullet_line_pct"],
            )
        )
    if report["findings"]:
        lines.append("\nCatatan perbaikan:")
        for f in report["findings"]:
            ex = f" [{', '.join(str(x) for x in f['examples'])}]" if f["examples"] else ""
            lines.append(f"  - [{f['category']}]{ex}: {f['message']}")
    else:
        lines.append("\nProsa selaras dengan baseline empiris korpus Scopus Q1-Q3 / SINTA 1-2.")
    return "\n".join(lines)


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        description="Audit kealamian gaya bahasa & deteksi pola AI berbasis korpus Scopus Q1-Q3 & SINTA 1-2."
    )
    parser.add_argument("manuscript", help="Path ke naskah (.md, .txt, .tex, .docx)")
    parser.add_argument("--lang", choices=["auto", "id", "en"], default="auto")
    parser.add_argument(
        "--tier",
        choices=list(TIER_BASELINES.keys()),
        default="scopus-q1",
        help="Target tier kalibrasi baseline korpus",
    )
    parser.add_argument("--strict", action="store_true", help="Exit 1 bila ada temuan WARN")
    parser.add_argument("--json", action="store_true", help="Tampilkan output JSON")
    args = parser.parse_args(argv)

    try:
        text = read_document_text(args.manuscript)
    except (OSError, ValueError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2

    is_latex = os.path.splitext(args.manuscript)[1].lower() == ".tex"
    report = analyze_style_naturalness(text, lang=args.lang, tier=args.tier, is_latex=is_latex)
    if args.json:
        print(json.dumps(report, indent=2, ensure_ascii=False))
    else:
        print(_render_text(report))

    if args.strict and report["status"] == "WARN":
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
