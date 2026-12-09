#!/usr/bin/env python3
"""Pre-production 8-gate virality and retention linter for YouTube scripts."""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import dataclass, asdict
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

FORBIDDEN_OPENERS = [
    r"\bmerhaba\b",
    r"\bselam\b",
    r"\bhoş\s*geldiniz\b",
    r"\bkanalıma\b",
    r"\bkanalımıza\b",
    r"\bbugün\s+sizlerle\b",
    r"\bvideoya\s+geçmeden\b",
    r"\babone\s+olmayı\b",
    r"\bhey\s+guys\b",
    r"\bwelcome\s+back\b",
]

FORBIDDEN_CLOSERS = [
    r"videomuzun\s+sonuna",
    r"videonun\s+sonuna",
    r"izlediğiniz\s+için\s+teşekkür",
    r"abone\s+olmayı\s+unutmayın",
    r"zili\s+açın",
    r"bir\s+sonraki\s+videoda\s+görüşmek",
    r"kendinize\s+iyi\s+bakın",
    r"beğenmeyi\s+unutmayın",
    r"thanks\s+for\s+watching",
]

CAUSAL_CONNECTORS = [
    r"\bama\b",
    r"\bfakat\b",
    r"\bancak\b",
    r"\blakin\b",
    r"bu\s+yüzden",
    r"\bdolayısıyla\b",
    r"\bçünkü\b",
    r"\boysa\b",
    r"ne\s+var\s+ki",
    r"tam\s+o\s+anda",
    r"sonuç\s+olarak",
    r"\bbut\b",
    r"\btherefore\b",
]

FLAT_CHRONOLOGY = [
    r"ve\s+sonra",
    r"\bardından\b",
    r"daha\s+sonra",
    r"bundan\s+sonra",
    r"and\s+then",
]

SOURCE_MARKERS = [
    r"\bkaynak\s*:",
    r"\bkaynaklar\b",
    r"\bnasa\b",
    r"\besa\b",
    r"\bjwst\b",
    r"\bcisa\b",
    r"\bcve-\d+",
    r"\bdoj\b",
    r"\bfbi\b",
    r"\breuters\b",
    r"\bbbc\b",
    r"https?://",
    r"resm[îi]\s+rapor",
]

TURKISH_STOPWORDS = {
    "ve", "ile", "bir", "bu", "şu", "o", "da", "de", "mi", "mu", "mı", "mü",
    "için", "gibi", "kadar", "nasıl", "neden", "ne", "kim", "ama", "fakat",
    "en", "çok", "daha", "the", "a", "an", "of", "to", "in", "on", "is", "why",
}


@dataclass
class GateResult:
    gate: str
    status: str  # PASS | WARN | FAIL
    score: int
    max_score: int
    detail: str


def strip_markdown_meta(text: str) -> str:
    """Remove frontmatter, headings, stage tags, and markdown symbols for word timing."""
    text = re.sub(r"^---.*?---", " ", text, flags=re.DOTALL)
    lines = []
    for line in text.splitlines():
        s = line.strip()
        if not s:
            lines.append("")
            continue
        if re.match(r"^(Başlık|Title|Kapak|Thumb|Thumbnail|Kaynak|Kaynaklar|Etiket|Tags?)\s*:", s, re.I):
            continue
        if s.startswith("#") or re.match(r"^[-*]\s*\[(ON SCREEN|GÖRSEL|SFX|MÜZİK)", s, re.I):
            continue
        s = re.sub(r"\[[^\]]+\]", " ", s)
        s = re.sub(r"[`*_>#]", " ", s)
        lines.append(s)
    return "\n".join(lines)


def extract_meta_field(raw_text: str, patterns: list[str]) -> str:
    """Extract optional metadata field from script markdown."""
    for pat in patterns:
        m = re.search(rf"^(?:[-*]\s*)?(?:{pat})\s*:\s*(.+)$", raw_text, flags=re.I | re.M)
        if m:
            return m.group(1).strip().strip('"\'`*')
    return ""


def tokenize_words(text: str) -> list[str]:
    """Split text into lowercase word tokens preserving Turkish characters."""
    return re.findall(r"[0-9A-Za-zÇĞİÖŞÜçğıöşü]+", text.lower())


def check_packaging(title: str, thumb: str, first_50_words: list[str], mode: str) -> tuple[GateResult, GateResult]:
    """Validate title length, thumbnail word budget, anti-duplication, and 0-10s echo."""
    if not title and not thumb:
        return (
            GateResult("2. Paketleme (Başlık + Kapak)", "WARN", 8, 15, "Başlık/kapak girilmedi (--title / --thumb ile ver)."),
            GateResult("3b. 0-10s Vaat Yankısı", "WARN", 5, 10, "Başlık olmadığından ilk 10 sn yankı eşlemesi atlandı."),
        )

    issues = []
    score = 15
    t_len = len(title)
    if title:
        if t_len > 58:
            issues.append(f"Başlık çok uzun ({t_len} kr > 58; ana sayfa hedefi 38–52 kr)")
            score -= 5
        elif t_len < 22 and mode == "long":
            issues.append(f"Başlık çok kısa ({t_len} kr)")
            score -= 3

    thumb_words = tokenize_words(thumb) if thumb else []
    if thumb and len(thumb_words) > 4:
        issues.append(f"Kapak metni fazla kalabalık ({len(thumb_words)} kelime; hedef <= 3)")
        score -= 5

    t_keywords = [w for w in tokenize_words(title) if w not in TURKISH_STOPWORDS and len(w) >= 3]
    th_keywords = [w for w in thumb_words if w not in TURKISH_STOPWORDS and len(w) >= 3]
    if t_keywords and th_keywords:
        overlap = set(t_keywords) & set(th_keywords)
        ratio = len(overlap) / min(len(set(t_keywords)), len(set(th_keywords)))
        if ratio >= 0.5:
            issues.append(f"Başlık ve kapak aynı kelimeleri tekrarlıyor ({', '.join(sorted(overlap))})")
            score -= 5

    pkg_status = "PASS" if score >= 13 else ("WARN" if score >= 8 else "FAIL")
    pkg_detail = "; ".join(issues) if issues else f"Başlık {t_len} kr, kapak {len(thumb_words)} kelime — temiz."

    # 0-10s Echo check (match root prefix of at least 4 chars for Turkish agglutination)
    probe_words = t_keywords + th_keywords
    first_blob = " ".join(first_50_words)
    matched = [
        kw for kw in probe_words
        if kw[: max(4, min(len(kw), 5))] in first_blob
    ]
    if not probe_words:
        echo_gate = GateResult("3b. 0-10s Vaat Yankısı", "WARN", 5, 10, "Anahtar kelime çıkarılamadı.")
    elif matched:
        echo_gate = GateResult("3b. 0-10s Vaat Yankısı", "PASS", 10, 10, f"İlk 15s içinde yankı bulundu ({', '.join(matched[:4])}).")
    else:
        echo_gate = GateResult("3b. 0-10s Vaat Yankısı", "FAIL", 0, 10, "İlk 50 kelimede başlık/kapak vaadinin yankısı yok.")

    return GateResult("2. Paketleme (Başlık + Kapak)", pkg_status, max(0, score), 15, pkg_detail), echo_gate


def lint_script(
    raw_text: str,
    mode: str,
    channel: str,
    title_override: str = "",
    thumb_override: str = "",
) -> dict:
    """Run all 8 retention and packaging gates and return structured verdict."""
    spoken = strip_markdown_meta(raw_text)
    words = tokenize_words(spoken)
    word_count = len(words)
    wpm = 140.0
    est_seconds = round((word_count / wpm) * 60)

    title = title_override or extract_meta_field(raw_text, ["Başlık", "Title"])
    thumb = thumb_override or extract_meta_field(raw_text, ["Kapak", "Thumb", "Thumbnail", "Kapak Yazısı"])

    first_40 = " ".join(words[:40])
    first_50 = words[:50]
    last_60 = " ".join(words[-60:])

    gates: list[GateResult] = []

    # 1. Length & Channel Timing Gate
    if mode == "short":
        if 22 <= est_seconds <= 42:
            gates.append(GateResult("1. Süre & Ritim Bandı", "PASS", 10, 10, f"{word_count} kelime (~{est_seconds} sn; Short hedefi 25–38 sn)."))
        elif 15 <= est_seconds <= 58:
            gates.append(GateResult("1. Süre & Ritim Bandı", "WARN", 6, 10, f"~{est_seconds} sn; ilk 1.000 abone Short hedefi 25–38 sn."))
        else:
            gates.append(GateResult("1. Süre & Ritim Bandı", "FAIL", 2, 10, f"~{est_seconds} sn Short için hedef dışı (ideal 25–38 sn)."))
    else:
        asl_note = "ASL 6–10 sn (uyku)" if channel == "gecelore" else "ASL <= 5 sn + jump-cut"
        if word_count >= 450:
            gates.append(GateResult("1. Süre & Ritim Bandı", "PASS", 10, 10, f"{word_count} kelime (~{est_seconds // 60} dk {est_seconds % 60} sn; {asl_note})."))
        elif word_count >= 180:
            gates.append(GateResult("1. Süre & Ritim Bandı", "WARN", 6, 10, f"{word_count} kelime (~{est_seconds} sn); uzun video için kısa ({asl_note})."))
        else:
            gates.append(GateResult("1. Süre & Ritim Bandı", "FAIL", 2, 10, f"{word_count} kelime uzun format için yetersiz."))

    # 2 & 3b. Packaging & 0-10s Echo
    pkg_gate, echo_gate = check_packaging(title, thumb, first_50, mode)
    gates.append(pkg_gate)

    # 3a. Forbidden Opener
    bad_open = [pat for pat in FORBIDDEN_OPENERS if re.search(pat, first_40, re.I)]
    if bad_open:
        gates.append(GateResult("3a. Yasaksız Kanca (0–15s)", "FAIL", 0, 15, f"İlk 40 kelimede yasak giriş tespit edildi ({len(bad_open)} kalıp)."))
    else:
        gates.append(GateResult("3a. Yasaksız Kanca (0–15s)", "PASS", 15, 15, "Selam/jenerik/abone anonsu yok; doğrudan konuya giriş."))
    gates.append(echo_gate)

    # 4. But / Therefore vs Flat Chronology
    spoken_lower = spoken.lower()
    causal_hits = sum(len(re.findall(p, spoken_lower)) for p in CAUSAL_CONNECTORS)
    flat_hits = sum(len(re.findall(p, spoken_lower)) for p in FLAT_CHRONOLOGY)
    if mode == "short":
        if causal_hits >= 1 and flat_hits <= causal_hits:
            gates.append(GateResult("4. Ama / Bu Yüzden Motoru", "PASS", 15, 15, f"Çatışma/sonuç bağlacı: {causal_hits}, düz kronoloji: {flat_hits}."))
        elif flat_hits > causal_hits:
            gates.append(GateResult("4. Ama / Bu Yüzden Motoru", "FAIL", 5, 15, f"Düz kronoloji ({flat_hits}) baskın; 'AMA / BU YÜZDEN' kırılması ekle."))
        else:
            gates.append(GateResult("4. Ama / Bu Yüzden Motoru", "WARN", 10, 15, "Short içinde belirgin bir 'AMA / BU YÜZDEN' kırılması netleştirilebilir."))
    else:
        if causal_hits >= 3 and causal_hits > flat_hits:
            gates.append(GateResult("4. Ama / Bu Yüzden Motoru", "PASS", 15, 15, f"Çatışma/sonuç ({causal_hits}) > düz kronoloji ({flat_hits})."))
        elif causal_hits >= 1 and flat_hits == 0:
            gates.append(GateResult("4. Ama / Bu Yüzden Motoru", "WARN", 10, 15, f"Yalnızca {causal_hits} çatışma/sonuç bağlacı; gerilimi artır."))
        else:
            gates.append(GateResult("4. Ama / Bu Yüzden Motoru", "FAIL", 4, 15, f"Düz kronoloji fazla ({flat_hits}) veya çatışma bağlacı zayıf ({causal_hits})."))

    # 5. Structure: 3/6 min Pivot & Halo/Flash-Forward (long) OR Loop/DM CTA (short)
    if mode == "long":
        section_markers = re.findall(r"(^#{1,3}\s+.+|\b\d{1,2}:\d{2}\b|\b(?:perde|bölüm|re-hook|pivot|flash-forward|halo)\b)", raw_text, flags=re.I | re.M)
        paragraphs = [p.strip() for p in spoken.split("\n\n") if len(tokenize_words(p)) > 260]
        expected_sections = max(3, est_seconds // 180)
        has_ff = bool(re.search(r"(flash-forward|halo|0:00|00:00|0:30|00:30)", raw_text, re.I))
        if len(section_markers) >= expected_sections and not paragraphs and has_ff:
            gates.append(GateResult("5. Yapı, Halo & 3/6. dk Pivot", "PASS", 15, 15, f"{len(section_markers)} bölüm/zaman kırılımı + Halo/FF işareti mevcut; ölü duvar yok."))
        elif len(section_markers) >= 2 and len(paragraphs) <= 1:
            gates.append(GateResult("5. Yapı, Halo & 3/6. dk Pivot", "WARN", 9, 15, f"{len(section_markers)} kırılım var (hedef >= {expected_sections}); 260+ kelimelik blok: {len(paragraphs)}."))
        else:
            gates.append(GateResult("5. Yapı, Halo & 3/6. dk Pivot", "FAIL", 3, 15, f"Bölüm/3–6. dk pivot işaretleri yetersiz ({len(section_markers)}/{expected_sections}) veya uzun ölü blok ({len(paragraphs)})."))
    else:
        has_loop_or_dm = bool(re.search(r"(loop|gönder|paylaş|kaydet|\?)", raw_text, re.I))
        if has_loop_or_dm:
            gates.append(GateResult("5. Infinite Loop & DM Tetikleyici", "PASS", 15, 15, "Soru / Loop / paylaşım tetikleyicisi tespit edildi."))
        else:
            gates.append(GateResult("5. Infinite Loop & DM Tetikleyici", "WARN", 7, 15, "Infinite Loop veya DM paylaşım/yorum sorusu işaretle."))

    # 6. Sharp Outro (Forbidden Closers)
    bad_close = [pat for pat in FORBIDDEN_CLOSERS if re.search(pat, last_60, re.I)]
    if bad_close:
        gates.append(GateResult("6. Keskin Kapanış (Vedasız)", "FAIL", 0, 10, f"Son 60 kelimede retansiyon kıran veda/abone anonsu var ({len(bad_close)} kalıp)."))
    elif "?" in last_60 or mode == "short":
        gates.append(GateResult("6. Keskin Kapanış (Vedasız)", "PASS", 10, 10, "Veda klişesi yok; soru/köprü odaklı keskin kapanış."))
    else:
        gates.append(GateResult("6. Keskin Kapanış (Vedasız)", "WARN", 7, 10, "Veda klişesi yok ama son 4–5 saniyeye tek somut yorum sorusu eklenebilir."))

    # 7. Fact-Check & Source Attribution
    has_source = any(re.search(p, raw_text, re.I) for p in SOURCE_MARKERS)
    if has_source:
        gates.append(GateResult("7. Fact-Check & Kaynak Atıfı", "PASS", 10, 10, "Birincil/resmî kaynak veya 'Kaynak:' atıfı mevcut."))
    else:
        gates.append(GateResult("7. Fact-Check & Kaynak Atıfı", "FAIL", 0, 10, "'Kaynak:' / birincil kurum atıfı bulunamadı (AGENTS Kural 11)."))

    total_score = sum(g.score for g in gates)
    max_score = sum(g.max_score for g in gates)
    fail_count = sum(1 for g in gates if g.status == "FAIL")

    if fail_count == 0 and total_score >= 82:
        verdict = "SHIP"
    elif fail_count <= 2 and total_score >= 55:
        verdict = "FIX"
    else:
        verdict = "KILL"

    return {
        "mode": mode,
        "channel": channel,
        "word_count": word_count,
        "estimated_seconds": est_seconds,
        "score": total_score,
        "max_score": max_score,
        "verdict": verdict,
        "gates": [asdict(g) for g in gates],
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="YouTube Virality & Retention Gate Linter")
    parser.add_argument("--script", required=True, help="Path to markdown script file")
    parser.add_argument("--mode", choices=["long", "short"], default="long")
    parser.add_argument("--channel", choices=["golgesiber", "gecelore", "dalaman"], default="golgesiber")
    parser.add_argument("--title", default="", help="Optional video title override")
    parser.add_argument("--thumb", default="", help="Optional thumbnail text override")
    parser.add_argument("--json", action="store_true", help="Output JSON")
    args = parser.parse_args()

    script_path = Path(args.script)
    if not script_path.exists():
        print(f"ERROR: Script not found: {script_path}", file=sys.stderr)
        return 2

    raw_text = script_path.read_text(encoding="utf-8")
    result = lint_script(raw_text, args.mode, args.channel, args.title, args.thumb)

    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0 if result["verdict"] == "SHIP" else 1

    print(f"=== YouTube Virality Gate ({result['channel']} / {result['mode']}) ===")
    print(f"Dosya: {script_path.name} | {result['word_count']} kelime | ~{result['estimated_seconds']} sn")
    print(f"Puan : {result['score']}/{result['max_score']}  |  KARAR: {result['verdict']}\n")
    for g in result["gates"]:
        tag = f"[{g['status']:<4}]"
        print(f"  {tag} {g['gate']:<30} ({g['score']:>2}/{g['max_score']:<2}) -> {g['detail']}")

    fixes = [g for g in result["gates"] if g["status"] != "PASS"]
    if fixes:
        print("\nÖncelikli Düzeltmeler:")
        for idx, g in enumerate(fixes[:3], 1):
            print(f"  {idx}. {g['gate']}: {g['detail']}")

    return 0 if result["verdict"] == "SHIP" else 1


if __name__ == "__main__":
    raise SystemExit(main())
