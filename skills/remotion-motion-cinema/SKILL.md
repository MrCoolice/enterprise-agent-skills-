---
name: remotion-motion-cinema
description: 2026 high-retention Vox, Johnny Harris, Fern, and Lemmino documentary + viral cyberpunk Shorts motion graphics engine in Remotion. Enforces MapLibre 3D flyovers, tactile paper/document highlight animations, spring-physics live UI popups, infinite loops, and SFX-synced pacing.
---

# Remotion Motion Cinema & High-Retention Engine (2026 Standardı)

Bu skill, Vox, Johnny Harris, Fern ve Lemmino belgesel standartları ile viral siberpunk Shorts formatlarını Remotion üzerinde üretmek için zorunlu tasarım, hareket ve ritim kurallarını tanımlar.

## 1. Genel Yasaklar
- **KESİN YASAK:** Durağan Canvas slaytları, statik kutu/grafik kartları, 4 saniyeden uzun hareketsiz sahneler, düz linear (sabit hızlı) hareketler, Pillow (PIL) veya ham matplotlib/static UI çizimleri.

## 2. Uzun Belgesel Standartları (16:9 - Fern / Johnny Harris / Lemmino Tarzı)
- **Cold Open Paradox (0:00–0:30):** Standart kanal intro/jeneriği yok. İlk 15 saniyede doğrudan en çarpıcı paradoks, sub-bass ses tasarımı ve hareketli görsel kanca.
- **Halo Etkisi (İlk 30–40 sn Yoğun Motion):** En yoğun hareketli sayı, ok/vurgu, 3D zoom ve kinetik aksiyon ilk 30–40 saniyeye yığılır; sonrasında her 2–3 dk'da ritim tazelenir.
- **Kanal Bazlı ASL (Ortalama Plan Süresi) & Jump-Cut:** `@golgesiber` ve çizgi roman/aksiyon kurgularında kamera açısı/kadraj **`ASL <= 5 sn`** (2–5 sn) tutulur, tüm ölü sessizlikler jump-cut ile tıraşlanır. `@gecelore` uzun uyku belgesellerinde sakin uyku akışı için **`ASL 6–10 sn`** istisnası uygulanır.
- **3D Harita Uçuşu (`remotion-maps` / MapLibre GL 60° pitch):** Gerçek uydu/koyu harita katmanı üzerinde akan neon rota çizgisi, kamera takibi ve hedef ripple halkası.
- **Tactile Documentary Collage:** Resmi DOJ / FBI / CISA / mahkeme belgeleri 3D perspektifle (`perspective(1200px) rotateX`) sahneye uçar; film grain + kağıt dokusu + gerçekçi gölge üstünde canlı fosforlu kalem (`animated highlighter`) satırları çizer.
- **Mid-video Slump Önleme:** Her 2–3 dakikada bir görsel mod değişimi (Arşiv → 3D Harita → Gerçek 4K B-Roll → Wan 2.2 Hero Sahne → Canlı Veri Sayacı) ve kritik kırılma anlarında 0.5–1.0 sn tam müzik kesintisi (`weaponized silence`).

## 3. Shorts / Reels Standartları (9:16 - Anti-Swipe & Infinite Loop)
- **0.0–1.5 sn Anti-Swipe Kapısı:** Anında hareket (glitch, zoom-punch, düşen canlı WhatsApp/Banka bildirimi) + 3–4 kelimelik devasa kanca metni.
- **Pattern Interrupt:** Her 2.0–2.5 saniyede bir görsel ritim değişikliği (whip-pan, zoom punch, screen shake, CRT scanline, RGB split).
- **Spring Physics Live UI:** `damping: 12, stiffness: 100, mass: 0.8` parametreleriyle canlı UI popupları ve güvenli alan içinde word-level elastik altyazı (`@remotion/captions`, max 2-4 kelime/kare).
- **Seamless Infinite Loop:** Son cümle ve son kare, 00:00 açılış karesine kusursuz bağlanır (APV > %100).
- **Instagram DM Tetikleyicisi:** "Bunu hemen [X] arkadaşına gönder" doğallığında yüksek paylaşım değeri.
- **Meta Graph API Kodlama Kilidi (`yuvj420p` Yasak):** Tüm final dikey `video.mp4` ve `story_teaser.mp4` çıktıları Meta transcode hatasını önlemek için `-c:v libx264 -profile:v high -level 4.1 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv -b:v 6M -maxrate 8M -c:a aac -b:a 192k -ar 48000 -ac 2 -movflags +faststart` standardında üretilir.

## 4. Ses & SFX Senkronizasyonu
- Her görsel olaya senkron Foley/SFX (`whoosh`, `sub-bass impact`, `UI ping`, `keyboard clack`, `glitch static`, `alarm hum`) eklenir.
- Çıkış sesleri `-14 LUFS` broadcast mastering standardına göre normalize edilir.

## 4.5. `@gecelore` Cosmic 3D Cinema Standardı (Astrapera / IMAX Uzay Dili — Zorunlu)
- Uzay, gezegen ve kozmik `@gecelore` Shorts/Reels/Belgesel sahnelerinde düz çizgi-film vektörü yerine **Blender 5.3 (RTX 4070 Cycles OptiX + AgX)** ile gerçek NASA/Solar System Scope 2K–4K dokulu 3D sahneler üretilir.
- Üzerine Remotion ile yalnızca **ultra-minimal `1px` yarı-saydam bilim HUD'u** (yörünge/eksen çizgileri, mikro etiketler) ve koca neon kutular olmadan **zarif, temiz beyaz belgesel altyazısı** (yalnızca kritik sayı/kelime yumuşak altın `#FDE68A` veya buz mavisi `#7DD3FC` vurgulu) bindirilir.

## 4.6. Harita & Rota Animasyonları (`MapAnimator.app` + Yerel MapLibre 3D Flyover)
- **Hızlı Görsel Rota Videosu (`https://mapanimator.app/`):** Tarayıcı içinde yerel işleyen ücretsiz/hafif rota animasyon aracıdır (resmi API'si yoktur; istendiğinde `/browser` alt ajanıyla açılıp rota/GPX çizilerek MP4 dışa aktarılır).
  - **En Yüksek Değerli Kullanımlar:** `@dalamanairportsuites` için *"Dalaman Havalimanı (36.7131, 28.7925) → Suite 11 Sirius Rezidans (36.7648, 28.8003, 7.1 km / 10 dk) → Göcek Marina (36.7524, 28.9403) / Sarıgerme (36.7117, 28.7028)"* 3D araba/uçak rota Reels'leri.
- **%100 Otonom Kodla Render (MapLibre 3D Flyover):** Siber belgesel (`@golgesiber`) veya toplu Reels üretiminde tarayıcı açmadan doğrudan Remotion + MapLibre GL 60° pitch ile 9:16 / 16:9 60fps MP4 render alınır.

## ZORUNLU Saniye-Saniye Kurgu Kilitleri (2026 Retention Blueprint)
- **Uzun Belgesel (`16:9`):** `0–5s` Click Validation (logo/intro yasak, doğrudan sıcak sahne) → `0–10s` Başlık+Kapak Görsel/Sözlü Yankı + Enerji Çıpası & Paradoks/Stakes → `10–40s` Halo Motion Yoğunluğu + resmi kanıt & yol haritası → Kanal bazlı hareket (`@golgesiber`/aksiyon `ASL 2–5s` + jump-cut; `@gecelore` uyku `ASL 6–10s`) → Her `60–90s` Re-Hook & görsel mod değişimi → Son `4–5s` Keskin Kapanış (tek somut yorum sorusu + bitiş ekranı + sıradaki video köprüsü; *"videonun sonuna geldik"* veda anonsu yasak).
- **Dikey Short/Reels (`9:16`):** `0–3s` 0.1s'de patlayan canlı UI/görsel şok → `3–10s` her `1.5–2.5s`'de kesme/zoom-punch → `10–12s` Re-Hook kırılması → `12–25s+` somut savunma/paylaşım vuruşu → Son `2s` kesintisiz Infinite Loop match-cut (veya uzun video köprüsü).
