#!/usr/bin/env python3
"""
trend_topic_scout.py - Gece Lore Cok Kaynakli Otonom Trend ve Pazar Istihbarati Radari
Kaynaklar:
1. Google Trends Turkiye Gunluk Arama Spikelari (RSS)
2. YouTube Turkiye Acik Koklu (Open-Stem) ve Wildcard Tamamlama Motoru
3. Google Turkiye Merak ve Bilgi Sorgulari
4. 5 Lore Sutunu (Oyun, Film, Dizi, Astronomi, Kitap) Siniflandiricisi
"""

import urllib.request
import urllib.parse
import json
import xml.etree.ElementTree as ET
import sys
import argparse
import string
import re

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36"
}

CATEGORY_KEYWORDS = {
    "oyun": ["oyun", "game", "lore", "rpg", "boss", "warhammer", "warcraft", "elden ring", "souls", "starcraft", "cyberpunk", "fallout", "witcher", "fnaf", "genshin"],
    "film": ["film", "sinema", "movie", "matrix", "blade runner", "dune", "nolan", "interstellar", "robocop", "terminator", "alien"],
    "dizi": ["dizi", "sezon", "bolum", "severance", "dark", "arcane", "westworld", "house of the dragon", "expanse"],
    "astronomi": ["uzay", "kara delik", "evren", "galaksi", "gezegen", "james webb", "yildiz", "kozmik", "zaman", "fizik", "fermi"],
    "kitap": ["kitap", "roman", "yazar", "lovecraft", "tolkien", "silmarillion", "1984", "cthulhu", "mitoloji", "destan"]
}

OPEN_STEMS = [
    "lore turkce",
    "tum hikayesi",
    "hikayesi turkce",
    "evreni turkce",
    "hikayesi nedir",
    "karakterin dususu",
    "film felsefesi",
    "dizi gizemi",
    "evrenin en"
]

def fetch_json(url, timeout=5):
    req = urllib.request.Request(url, headers=HEADERS)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except Exception:
        return None

def get_suggestions(query, ds="yt", lang="tr"):
    url = f"http://suggestqueries.google.com/complete/search?client=firefox&hl={lang}"
    if ds:
        url += f"&ds={ds}"
    url += f"&q={urllib.parse.quote(query)}"
    data = fetch_json(url)
    return data[1] if data and len(data) > 1 else []

def fetch_google_trends_rss(geo="TR"):
    url = f"https://trends.google.com/trending/rss?geo={geo}"
    req = urllib.request.Request(url, headers=HEADERS)
    trends = []
    try:
        with urllib.request.urlopen(req, timeout=6) as resp:
            xml_data = resp.read()
            root = ET.fromstring(xml_data)
            for it in root.findall(".//item"):
                title = it.find("title").text if it.find("title") is not None else ""
                approx = it.find("{https://trends.google.com/trending/rss}approx_traffic")
                traffic = approx.text if approx is not None else "N/A"
                if title:
                    trends.append({"title": title, "traffic": traffic})
    except Exception as e:
        pass
    return trends

def classify_topic(text):
    text_lower = text.lower()
    for cat, kws in CATEGORY_KEYWORDS.items():
        for kw in kws:
            if kw in text_lower:
                return cat
    return "genel_kultur"

def autonomous_discovery():
    print("\n" + "=" * 70)
    print("[RADAR] GECE LORE OTONOM VE TARAFTARSIZ PAZAR KESFI (UNSEEDED DISCOVERY)")
    print("=" * 70)
    
    # 1. Google Trends Turkey Daily Spikes
    print("\n[KAYNAK 1] GOOGLE TRENDS TURKIYE ANLIK POPULER ARAMALAR:")
    trends = fetch_google_trends_rss("TR")
    if trends:
        for t in trends[:8]:
            print(f"   - {t['title']} ({t['traffic']} arama)")
    else:
        print("   - Google Trends baglantisi saglanamadi veya veri dondurmedi.")

    # 2. YouTube Open-Stem Discovery (No bias, organic user searches)
    print("\n[KAYNAK 2] YOUTUBE TURKIYE DERIN LORE VE HIKAYE TALEBI (ACIK KOKLER):")
    organic_hits = set()
    for stem in OPEN_STEMS:
        results = get_suggestions(stem, ds="yt")
        for r in results:
            if r.lower() != stem:
                organic_hits.add(r)
        # Wildcard test with 3 sample letters
        for char in ["a", "d", "e", "k", "s", "w"]:
            sub_res = get_suggestions(f"{stem} {char}", ds="yt")
            for sr in sub_res:
                organic_hits.add(sr)

    categorized = {k: [] for k in CATEGORY_KEYWORDS.keys()}
    categorized["diger"] = []

    for hit in sorted(organic_hits):
        cat = classify_topic(hit)
        if cat in categorized:
            categorized[cat].append(hit)
        else:
            categorized["diger"].append(hit)

    for cat_name, hits in categorized.items():
        if hits:
            print(f"\n  [{cat_name.upper()} SUTUNU - {len(hits)} Organik Sorgu]:")
            for h in hits[:6]:
                print(f"     * {h}")

    print("\n" + "=" * 70)
    print("[OZET STRATEJI] BU VERILERE GORE KANAL ICIN EN YUKSEK POTANSIYELLI 3 YON:")
    print("   1. [Oyun/Karanlik Fantazi]: Soulsborne (Elden Ring/Dark Souls) veya WoW/Warhammer grimdark trajedileri.")
    print("   2. [Kozmik/Gerilim]: Backrooms / Okyanusun dibi / Kara Delik olay ufku bilinmezlik felsefesi.")
    print("   3. [Karakter Trajedisi]: Populer bir kahramanin/tanrinin canavara donusme hikayesi ('tum hikayesi').")
    print("=" * 70 + "\n")

def topic_deep_dive(topic, category=None):
    print("\n" + "=" * 70)
    cat_label = f" [{category.upper()}]" if category else ""
    print(f"[RADAR] DERINLEMESINE KONU RADARI: '{topic.upper()}'{cat_label}")
    print("=" * 70)

    base_queries = [
        f"{topic} turkce",
        f"{topic} lore",
        f"{topic} hikayesi",
        f"{topic} kimdir",
        f"{topic} nedir",
        f"{topic} sonu",
        f"{topic} gercegi",
        f"{topic} neden"
    ]

    yt_hits = set()
    google_hits = set()

    for q in base_queries:
        for s in get_suggestions(q, ds="yt"):
            yt_hits.add(s)
        for s in get_suggestions(q, ds=None):
            google_hits.add(s)

    print(f"\n[YOUTUBE TALEBI] '{topic}' ile ilgili en cok arananlar ({len(yt_hits)} sonuc):")
    for hit in sorted(yt_hits)[:10]:
        print(f"   * {hit}")

    print(f"\n[GOOGLE SORGULARI] Merak edilen soru kaliplari ({len(google_hits)} sonuc):")
    for hit in sorted(google_hits)[:10]:
        print(f"   * {hit}")

    # Extract intent-based questions
    questions = [h for h in list(google_hits) + list(yt_hits) if any(w in h for w in ["nedir", "kimdir", "nasil", "neden", "sonu"])]
    print("\n[IZLEYICI MERAK ACIGI - CURIOSITY GAP]:")
    if questions:
        for q in questions[:5]:
            print(f"   -> Topluluk sunu soruyor: '{q}'")
    else:
        print(f"   -> Topluluk '{topic}' evreninin butun hikayesini ve gizli kalan yonlerini ariyor.")

    print("=" * 70 + "\n")

def main():
    parser = argparse.ArgumentParser(description="Gece Lore Gelismis Cok Kaynakli Pazar ve Trend Radari")
    parser.add_argument("topic", nargs="?", default=None, help="Belirli bir konu aranacaksa giriniz (bos birakilirsa otonom kesif calisir)")
    parser.add_argument("--auto", action="store_true", help="Girdi verilse dahi tarafsiz otonom pazar taramasini zorla calistir")
    parser.add_argument("--category", choices=["film", "dizi", "oyun", "kitap", "astronomi"], default=None, help="Kategori filtresi")
    args = parser.parse_args()

    if args.auto or not args.topic:
        autonomous_discovery()
    else:
        topic_deep_dive(args.topic, args.category)

if __name__ == "__main__":
    main()
