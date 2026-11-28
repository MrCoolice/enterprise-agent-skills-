import argparse
import sys

def lint_package(title, thumb_text):
    print("\n" + "=" * 65)
    print("📦 YOUTUBE BAŞLIK VE THUMBNAIL EŞLEŞME LİNTER'I")
    print("=" * 65)
    print(f"🎬 Başlık: \"{title}\" ({len(title)} karakter)")
    print(f"🖼️ Thumbnail Yazısı: \"{thumb_text}\" ({len(thumb_text.split())} kelime)")
    print("-" * 65)
    
    score = 100
    issues = []
    passes = []
    
    # 1. Title Truncation Check (Mobile Safe Zone: max 55-60 chars)
    if len(title) > 60:
        score -= 20
        issues.append(f"❌ Mobilde Kırpılma Riski: Başlık {len(title)} karakter! Mobilde ilk 50-55 karakterden sonrası '...' olur. En vurucu kelimeleri en başa çekin.")
    else:
        passes.append(f"✅ Başlık mobil ekranlara tam sığıyor ({len(title)} <= 60 karakter).")
        
    # 2. Thumbnail Word Count (Max 2-4 words)
    thumb_words = thumb_text.strip().split()
    if len(thumb_words) > 4:
        score -= 25
        issues.append(f"❌ Thumbnail'de Çok Fazla Yazı ({len(thumb_words)} kelime)! Mobilde kapak küçüldüğünde okunmaz. En fazla 2-3 kelimeye düşürün.")
    elif len(thumb_words) == 0:
        passes.append("ℹ️ Thumbnail yazısız (Sadece güçlü görsel odak).")
    else:
        passes.append(f"✅ Thumbnail yazı uzunluğu ideal ({len(thumb_words)} kelime).")
        
    # 3. Duplication Check (Never repeat thumbnail words in title)
    title_words = set(w.lower().strip(".,:;!?\"'") for w in title.split())
    thumb_set = set(w.lower().strip(".,:;!?\"'") for w in thumb_words)
    overlap = title_words.intersection(thumb_set)
    # ignore short stopwords
    stopwords = {"bir", "ve", "ile", "de", "da", "bu", "o", "en", "ne"}
    real_overlap = [w for w in overlap if w not in stopwords]
    
    if len(real_overlap) >= 2:
        score -= 25
        issues.append(f"❌ Tekrar Hatası: Thumbnail yazısı ile Başlık aynı kelimeleri tekrar ediyor: {real_overlap}. Başlık merak uyandırmalı, thumbnail duyguyu/tehlikeyi vurmalıdır!")
    else:
        passes.append("✅ Başlık ve thumbnail birbirini tamamlıyor, kelime tekrarı yok.")
        
    # 4. Curiosity / Stakes Check
    if any(q in title.lower() for q in ["...", "?", "neden", "nasıl", "kimdir", "sırrı", "karanlık"]):
        passes.append("✅ Başlıkta merak uyandırıcı soru/üç nokta kancası mevcut.")
    else:
        score -= 10
        issues.append("⚠️ Başlık fazla düz/ansiklopedik; izleyicide soru işareti uyandıran bir kanca ekleyin.")
        
    print(f"\n🎯 PAKET SKORU: {max(0, score)} / 100")
    print("\n🟢 Başarılı Yönler:")
    for p in passes:
        print("  ", p)
    if issues:
        print("\n🔴 Düzeltilmesi Gerekenler:")
        for i in issues:
            print("  ", i)
    print("=" * 65 + "\n")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="YouTube Başlık & Thumbnail Eşleşme Linter'ı")
    parser.add_argument("--title", required=True, help="Video Başlığı")
    parser.add_argument("--thumb", default="", help="Thumbnail Üzerindeki Yazı")
    args = parser.parse_args()
    
    lint_package(args.title, args.thumb)
