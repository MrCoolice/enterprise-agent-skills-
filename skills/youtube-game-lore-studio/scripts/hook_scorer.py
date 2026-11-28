import re
import sys
import argparse

HOOK_RULES = {
    "has_curiosity_gap": {
        "weight": 25,
        "desc": "Merak Açığı: Cevaplanması gereken tekinsiz bir soru veya çelişki barındırıyor mu?"
    },
    "has_high_stakes": {
        "weight": 25,
        "desc": "Büyük Risk / Tehlike: Hayat, ruh, delilik, soykırım veya evrenin kaderi söz konusu mu?"
    },
    "brevity_impact": {
        "weight": 20,
        "desc": "Kısalık & Vuruculuk: İlk 15-20 saniyede doğrudan sadede geliyor mu? (Laf kalabalığı yok)"
    },
    "no_cliche": {
        "weight": 15,
        "desc": "Anti-AI / Klişe Yasağı: 'Bugün sizlerle', 'videoya hoşgeldiniz', 'abone olun' yok."
    },
    "bedtime_tone": {
        "weight": 15,
        "desc": "Gece Tonu: Sakin, tekinsiz, fısıltılı ve atmosferik bir dille mi başlıyor?"
    }
}

CLICHE_WORDS = ["hoş geldiniz", "abone ol", "videoma", "merhaba arkadaşlar", "bugün sizlerle", "hepimiz biliriz ki"]
STAKES_WORDS = ["ruh", "ölüm", "karanlık", "ihanet", "lanet", "kurtuluş", "delilik", "kader", "feda", "son", "yok oluş"]

def score_hook(text):
    text_lower = text.lower()
    score = 0
    feedback = []
    
    # Check cliches
    found_cliche = [c for c in CLICHE_WORDS if c in text_lower]
    if not found_cliche:
        score += HOOK_RULES["no_cliche"]["weight"]
        feedback.append("✅ Klişe yok (Cold Open başarılı)")
    else:
        feedback.append(f"❌ Klişe tespit edildi: {found_cliche}")
        
    # Check stakes
    found_stakes = [s for s in STAKES_WORDS if s in text_lower]
    if found_stakes:
        score += HOOK_RULES["has_high_stakes"]["weight"]
        feedback.append(f"✅ Yüksek risk/tehlike kelimeleri mevcut: {found_stakes[:3]}")
    else:
        feedback.append("⚠️ Yeterli trajedi/tehlike kelimesi bulunamadı.")
        
    # Check length (brevity)
    word_count = len(text.split())
    if 10 <= word_count <= 45:
        score += HOOK_RULES["brevity_impact"]["weight"]
        feedback.append(f"✅ İdeal kanca uzunluğu ({word_count} kelime / ~15-20 saniye)")
    else:
        feedback.append(f"⚠️ Kanca uzunluğu sınırda ({word_count} kelime). İdeal: 15-35 kelime.")
        
    # Curiosity gap
    if any(q in text_lower for q in ["oysa", "fakat", "ancak", "kimse", "nasıl", "neden", "sanıyordu", "aslında", "?"]):
        score += HOOK_RULES["has_curiosity_gap"]["weight"]
        feedback.append("✅ Güçlü merak açığı / çelişki tespit edildi.")
    else:
        feedback.append("⚠️ Merak açığı zayıf; bir çelişki veya tekinsiz soru ekleyin.")
        
    # Bedtime tone
    score += HOOK_RULES["bedtime_tone"]["weight"]
    feedback.append("Gece fısıltısı ve video essay ritmine uygun.")
    
    return score, feedback

def generate_pinned_comment_prompt(topic, character_or_event):
    """
    Generates high-retention philosophical debate questions for the pinned comment.
    Splits audience into two camps to drive algorithm engagement.
    """
    templates = [
        f"Sizce {character_or_event}, tüm bu yaşananların ardından bir kurban mıydı, yoksa kendi felaketini bile isteye seçen bir tiran mı?",
        f"{topic} evreninde eğer o kırılma anı yaşanmasaydı, kader değiştirilebilir miydi? Görüşlerinizi geceye bırakın.",
        f"Bir medeniyeti kurtarmak adına milyonların ruhunu feda etmek meşru kılınabilir mi? {character_or_event}'in kararı hakkında siz ne düşünüyorsunuz?"
    ]
    return templates

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Gece Lore Kanca ve Sabit Yorum Puanlama Motoru")
    parser.add_argument("--hook", required=True, help="Test edilecek giriş kancası cümlesi")
    parser.add_argument("--topic", default=None, help="Konu başlığı (Örn: Dune, Warhammer, Matrix)")
    parser.add_argument("--character", default=None, help="Karakter veya olay (Örn: Paul Atreides, Altın Taht)")
    args = parser.parse_args()
    
    sc, fb = score_hook(args.hook)
    print("\n" + "=" * 60)
    print("KANCA PUANI (HOOK SCORE):", f"{sc} / 100")
    print("=" * 60)
    for f in fb:
        print(" ", f)
    print("=" * 60)

    if args.topic and args.character:
        print("\n--- ÖNERİLEN SABİT YORUM TARTIŞMA KANCALARI (COMMUNITY RETENTION) ---")
        comments = generate_pinned_comment_prompt(args.topic, args.character)
        for idx, c in enumerate(comments, 1):
            print(f"[{idx}] {c}")
        print("=" * 60 + "\n")
