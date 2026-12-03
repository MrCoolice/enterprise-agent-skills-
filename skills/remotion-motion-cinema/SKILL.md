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
- **3D Harita Uçuşu (`remotion-maps` / MapLibre GL 60° pitch):** Gerçek uydu/koyu harita katmanı üzerinde akan neon rota çizgisi, kamera takibi ve hedef ripple halkası.
- **Tactile Documentary Collage:** Resmi DOJ / FBI / CISA / mahkeme belgeleri 3D perspektifle (`perspective(1200px) rotateX`) sahneye uçar; film grain + kağıt dokusu + gerçekçi gölge üstünde canlı fosforlu kalem (`animated highlighter`) satırları çizer.
- **Mid-video Slump Önleme:** Her 2–3 dakikada bir görsel mod değişimi (Arşiv → 3D Harita → Gerçek 4K B-Roll → Wan 2.2 Hero Sahne → Canlı Veri Sayacı) ve kritik kırılma anlarında 0.5–1.0 sn tam müzik kesintisi (`weaponized silence`).

## 3. Shorts / Reels Standartları (9:16 - Anti-Swipe & Infinite Loop)
- **0.0–1.5 sn Anti-Swipe Kapısı:** Anında hareket (glitch, zoom-punch, düşen canlı WhatsApp/Banka bildirimi) + 3–4 kelimelik devasa kanca metni.
- **Pattern Interrupt:** Her 2.0–2.5 saniyede bir görsel ritim değişikliği (whip-pan, zoom punch, screen shake, CRT scanline, RGB split).
- **Spring Physics Live UI:** `damping: 12, stiffness: 100, mass: 0.8` parametreleriyle canlı UI popupları ve güvenli alan içinde word-level elastik altyazı (`@remotion/captions`, max 2-4 kelime/kare).
- **Seamless Infinite Loop:** Son cümle ve son kare, 00:00 açılış karesine kusursuz bağlanır (APV > %100).
- **Instagram DM Tetikleyicisi:** "Bunu hemen [X] arkadaşına gönder" doğallığında yüksek paylaşım değeri.

## 4. Ses & SFX Senkronizasyonu
- Her görsel olaya senkron Foley/SFX (`whoosh`, `sub-bass impact`, `UI ping`, `keyboard clack`, `glitch static`, `alarm hum`) eklenir.
- Çıkış sesleri `-14 LUFS` broadcast mastering standardına göre normalize edilir.

## ZORUNLU Saniye-Saniye Kurgu Kilitleri (2026 Retention Blueprint)
- **Uzun Belgesel (`16:9`):** `0–5s` Click Validation (logo/intro yasak, doğrudan sıcak sahne) → `5–10s` Paradoks/Stakes → `10–30s` Resmi kanıt + yol haritası → Her `6–8s` görsel hareket → Her `60–90s` Re-Hook & görsel mod değişimi → Son `15–20s` vedasız Session Next köprüsü.
- **Dikey Short/Reels (`9:16`):** `0–3s` 0.1s'de patlayan canlı UI/görsel şok → `3–10s` her `1.5–2.5s`'de kesme/zoom-punch → `10–12s` Re-Hook kırılması → `12–25s+` somut savunma/paylaşım vuruşu → Son `2s` kesintisiz Infinite Loop match-cut (veya uzun video köprüsü).
