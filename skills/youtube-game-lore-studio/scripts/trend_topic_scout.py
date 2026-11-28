import urllib.request
import urllib.parse
import json
import sys
import argparse

CATEGORY_EXPANSIONS = {
    "film": ["filmi konusu", "film analizi", "filmi sonu", "film felsefesi", "film açıklaması"],
    "dizi": ["dizisi konusu", "sezon sonu", "dizi analizi", "dizi hikayesi", "karakteri kimdir"],
    "oyun": ["oyun hikayesi", "lore türkçe", "hikayesi nedir", "karakter analizi", "evreni"],
    "kitap": ["kitap özeti", "kitap analizi", "evreni anlatımı", "mitosu", "yazarı kimdir"]
}

def get_suggestions(query, ds="yt", lang="tr"):
    url = f"http://suggestqueries.google.com/complete/search?client=firefox&hl={lang}"
    if ds:
        url += f"&ds={ds}"
    url += f"&q={urllib.parse.quote(query)}"
    
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    try:
        with urllib.request.urlopen(req, timeout=5) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            return data[1] if len(data) > 1 else []
    except Exception:
        return []

def scout(topic, category=None):
    print("\n" + "=" * 65)
    cat_label = f" [{category.upper()}]" if category else ""
    print(f"📡 GECE LORE ÇOK KAYNAKLI TREND RADARI: '{topic.upper()}'{cat_label}")
    print("=" * 65)
    
    base_queries = [
        f"{topic} türkçe",
        f"{topic} lore",
        f"{topic} hikayesi",
        f"{topic} kimdir",
        f"{topic} nedir"
    ]
    
    if category and category.lower() in CATEGORY_EXPANSIONS:
        for suffix in CATEGORY_EXPANSIONS[category.lower()]:
            base_queries.append(f"{topic} {suffix}")
            
    yt_hits = set()
    google_hits = set()
    
    for q in base_queries:
        for s in get_suggestions(q, ds="yt"):
            yt_hits.add(s)
        for s in get_suggestions(q, ds=None):
            google_hits.add(s)
            
    print(f"\n🔴 1. YOUTUBE TÜRKİYE ORGANİK ARAMA TALEBİ ({len(yt_hits)} Sonuç):")
    for hit in sorted(yt_hits)[:10]:
        print(f"   • {hit}")
        
    print(f"\n🔵 2. GOOGLE TÜRKİYE BİLGİ & MERAK SORGULARI ({len(google_hits)} Sonuç):")
    for hit in sorted(google_hits)[:10]:
        print(f"   • {hit}")
        
    print("\n🧠 3. GECE LORE İÇİN ÖNERİLEN 3 VİRAL VİDEO ESSAY AÇISI:")
    print(f"   1. [Merak & Gizem]: '{topic.title()}: İnsanlığın Görmezden Geldiği En Karanlık Sır'")
    print(f"   2. [Karakter & Trajedi]: '{topic.title()} Evreninin En Trajik Sonu: Neden Kimse Kurtulamadı?'")
    print(f"   3. [Felsefe & Uyku Lore]: '{topic.title()} ve Bilinmeyenin Dehşeti (Karanlıkta Dinlenecek Dosya)'")
    print("=" * 65 + "\n")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Gece Lore Trend & Konu Radarı")
    parser.add_argument("topic", help="Aranacak evren, film, dizi, oyun veya kitap adı")
    parser.add_argument("--category", choices=["film", "dizi", "oyun", "kitap"], default=None, help="Kategori filtresi")
    args = parser.parse_args()
    
    scout(args.topic, args.category)
