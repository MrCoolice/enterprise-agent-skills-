---
name: youtube-game-lore-studio
description: "Autonomous YouTube gaming, movie, and book lore video essay engine. Produces deep bedtime storytelling, 2026 YouTube SEO/retention architecture, English gaming phonetics protection, and 16:9 CapCut + Blender 2.5D drafts."
---

# YouTube Game, Movie & Book Lore Studio (2026 Master Production Engine)

Bu beceri; oyunların (Diablo, StarCraft, Elden Ring, Warhammer, Fallout), kült filmlerin (Dune, Matrix, Yüzüklerin Efendisi) ve kitapların (Lovecraft, Asimov, 1984) derin hikayelerini "Audio-First" (yatakta dinlenebilir video essay / gece hikayesi) formatında üreten, 2026 YouTube algoritmasına tam uyumlu otonom prodüksiyon motorudur.

---

## Hızlı Referans Kılavuzları (Token Tasarrufu):
- İsimlendirme & Handle (@) Mimarisi: `references/channel-naming-and-handle-architecture.md` (Radyo Testi, ASCII Handle, 3 Platform Eşleşmesi).
- Kanal Kurulumu & Sosyal Medya: `references/channel-setup-and-social-launch.md` (Altın Üçgen, Kanal Anahtar Kelimeleri, Bio Mimarisi).
- Görsel Cephanelik & Thumbnail: `references/thumbnail-shorts-visual-strategy.md` (Sinematik B-Roll, Blender 2.5D, 60-30-10 Thumbnail, 3 Shorts Takvimi).
- Trend Avı & İçerik Arbitrajı: `references/trend-arbitrage-competitor-analysis.md` (Global Outlier Mining, Türkiye Boşluk Analizi, Katalizör Takvimi).
- SEO & Trafik Hunisi: `references/seo-growth-funnel.md` (Search-to-Browse, 1 Uzun -> 3 Dikey Kanca, Chaptering).
- Ritim & Akış Standardı: `references/bedtime-lore-pacing.md` (60-75 BPM Kalp Atışı Pacing, Hipnotik Mikro-Hareket).
- Telif, FSEK m. 35 & Fair Use: `references/copyright-fsek-fair-use-compliance.md` (İktibas Serbestisi, Content ID Müzik Korunması, Zorunlu Yasal Beyan).
- Kanonik Lore Teyit Protokolü: `references/canon-fact-checking-protocol.md` (Sıfır halüsinasyon, kaynak kütüğü).
- Komut & Script Kullanım Rehberi: `references/cli-and-scripts-cheatsheet.md` (6 Yerel Python motorunun tüm parametreleri).
- Uçtan Uca Üretim Hattı: `references/master-production-pipeline.md` (10 Adımlık ana zincir).
- Stüdyo Ses Mühendisliği: `audio-mastering-engineer` becerisi ve `scripts/audio_engineer_audit.py`.

---

## 1. Temel Üretim Kuralları

1. Sirkülasyon & Kalite (Evergreen):
   - Haftada 1 adet kusursuz video (15–20 dakika). Asla her gün video atılmaz; ömürlük içerik üretilir.
2. İlk 45 Saniyede "Stakes" (Drop-Off Koruması):
   - Jenerik, kanal logosu, abone ol çağrısı YASAKTIR. Doğrudan hikayenin en sarsıcı gizemiyle başlar (Cold Open).
3. Oturum Uzatma (Binge Loop):
   - Kapanış vedayla değil; sıradaki hikayeye bağlanan Açık Döngüyle (Open Loop) biter ve bitiş ekranında oynatma listesi açılır.
4. İngilizce Oyun İsimlerinin Korunması:
   - "StarCraft", "Kerrigan", "Tristram", "Sanctuary" gibi terimler orijinal Blizzard fonetiğiyle okunur; Türkçe harf harf okunamaz.
5. Telif & FSEK m. 35 Uyumluluğu:
   - Asla ham oyun albümü müzikleri (OST) kullanılmaz; sinematikler 8–15 saniyelik dönüştürücü tahlillerle kesilir ve açıklamada FSEK m. 35 yasal koruma beyanı yer alır.
6. Mutlak Emoji Yasağı (Sıfır Emoji Standardı):
   - Başlıklarda, açıklamalarda, kapaklarda, metinlerde ve dokümantasyonda kesinlikle emoji kullanılmaz.

---

## 2. CapCut 16:9 & Blender 2.5D Kurgu Otomasyonu

Kurgu için yerel Python motoru kullanılır:
```powershell
python "C:\Users\devops-engineer\.gemini\config\skills\youtube-game-lore-studio\scripts\lore_draft_generator.py" `
  --name "Kanal_Bolum_Adi" `
  --scenes-json "scenes.json" `
  --voice "voiceover.mp3" `
  --bgm "ambient_rain.mp3"
```
Üretilen draft doğrudan CapCut Desktop'a oturur; kullanıcı CapCut'ı açıp tek tıkla **"Dışa Aktar" (Export)** der.
