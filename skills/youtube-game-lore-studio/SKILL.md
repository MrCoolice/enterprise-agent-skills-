---
name: youtube-game-lore-studio
description: "Autonomous YouTube gaming, movie, and book lore video essay engine. Produces deep bedtime storytelling, 2026 YouTube SEO/retention architecture, English gaming phonetics protection, mandatory pre-render AI scene image generation, and direct RTX NVENC 16:9 & 9:16 MP4 rendering."
---

# YouTube Game, Movie & Book Lore Studio (2026 Master Production Engine)

Bu beceri; oyunlarin (Diablo, StarCraft, Elden Ring, Warhammer, Fallout), kult filmlerin (Dune, Matrix, Yuzuklerin Efendisi) ve kitaplarin (Lovecraft, Asimov, 1984) derin hikayelerini "Audio-First" (yatakta dinlenebilir video essay / gece hikayesi) formatinda ureten, 2026 YouTube algoritmasina tam uyumlu otonom produksiyon motorudur.

---

## Hizli Referans Kilavuzlari (Token Tasarrufu):
- Isimlendirme & Handle (@) Mimarisi: `references/channel-naming-and-handle-architecture.md` (Radyo Testi, ASCII Handle, 3 Platform Eslesmesi).
- Kanal Kurulumu & Sosyal Medya: `references/channel-setup-and-social-launch.md` (Altin Ucgen, Kanal Anahtar Kelimeleri, Bio Mimarisi).
- Gorsel Cephanelik & Thumbnail: `references/thumbnail-shorts-visual-strategy.md` (Sinematik B-Roll, AI Konsept Sanati, 60-30-10 Thumbnail, 3 Shorts Takvimi).
- Trend Avi & Icerik Arbitraji: `references/trend-arbitrage-competitor-analysis.md` (Global Outlier Mining, Turkiye Bosluk Analizi, Katalizor Takvimi).
- SEO & Trafik Hunisi: `references/seo-growth-funnel.md` (Search-to-Browse, 1 Uzun -> 3 Dikey Kanca, Chaptering).
- Ritim & Akis Standardi: `references/bedtime-lore-pacing.md` (60-75 BPM Kalp Atisi Pacing, Hipnotik Mikro-Hareket).
- Telif, FSEK m. 35 & Fair Use: `references/copyright-fsek-fair-use-compliance.md` (Iktibas Serbestisi, Content ID Muzik Korunmasi, Zorunlu Yasal Beyan).
- Kanonik Lore Teyit Protokolu: `references/canon-fact-checking-protocol.md` (Sifir halusinasyon, kaynak kutugu).
- Komut & Script Kullanim Rehberi: `references/cli-and-scripts-cheatsheet.md` (Yerel Python motorlarinin tum parametreleri).
- Uctan Uca Uretim Hatti: `references/master-production-pipeline.md` (10 Adimlik ana zincir).
- Studyo Ses Muhendisligi: `audio-mastering-engineer` becerisi ve `scripts/audio_engineer_audit.py`.

---

## 1. Temel Uretim Kurallari

1. Sirkulasyon & Kalite (Evergreen):
   - Haftada 1 adet kusursuz video (15-20 dakika). Asla her gun video atilmaz; omurluk icerik uretilir.
2. Ilk 45 Saniyede "Stakes" (Drop-Off Korumasi):
   - Jenerik, kanal logosu, abone ol cagrisi YASAKTIR. Dogrudan hikayenin en sarsici gizemiyle baslar (Cold Open).
3. Oturum Uzatma (Binge Loop):
   - Kapanis vedayla degil; siradaki hikayeye baglanan Acik Donguyle (Open Loop) biter ve bitis ekraninda oynatma listesi acilir.
4. Ingilizce Oyun Isimlerinin Korunmasi:
   - "StarCraft", "Kerrigan", "Tristram", "Sanctuary", "Warhammer" gibi terimler orijinal fonetigiyle okunur; Turkce harf harf okunamaz.
5. Telif & FSEK m. 35 Uyumlulugu:
   - Asla ham oyun albumu muzikleri (OST) kullanilmaz; sinematikler 8-15 saniyelik donusturucu tahlillerle kesilir ve aciklamada FSEK m. 35 yasal koruma beyani yer alir.
6. Mutlak Emoji Yasagi (Sifir Emoji Standardi):
   - Basliklarda, aciklamalarda, kapaklarda, metinlerde, kodlarda ve yanitlarda kesinlikle emoji kullanilmaz.
7. Zorunlu Render Oncesi Coklu Gorsel Uretim Kapisi (Gorseller Videodan Once):
   - Video render asamasina gecmeden ONCE `scenes.json` icindeki her sahne icin yuksek cozunurluklu ozel AI gorselleri (`assets/scene_01.jpg`, `scene_02.jpg`, ... ve Shorts icin 9:16 dikey versiyonlar `scene_01_shorts.jpg`, ...) uretilip diskte dogrulanmak ZORUNDADIR.
   - Tek bir gorselle (placeholder) veya eksik gorsel setiyle video uretimi kesinlikle yasaktir.
   - **Gorsel Motor Oncelik Sirasi (Estetik ve Maliyet Standardi):**
     1. **Yerel RTX 4070 (ComfyUI / Forge — FLUX.1 Dev GGUF veya SDXL + Sabit Stil LoRA):** Ana uretim motoru (%75-80 sahne, sifir kota, tam stil birligi).
     2. **Gemini API (`GEMINI_API_KEY` / dahili gorsel motoru):** Antik parsomen haritalar, semalar ve yuksek anlamsal kompozisyon isteyen kritik sahneler.
     3. **Harici Yedek API (`fal.ai` / `Pollinations`) ve Cloudflare Workers AI:** Yalnizca hizli taslak veya acil yedek.
   - **4 Altin Sanatsal Kural:** Low-Key Chiaroscuro (karenin en az %60'i derin golge, odak noktasi sicak altin/kehribar), tek ressam dili (eskitilmis yagli boya / karanlik konsept sanati), anitsal olcek icin minik insan siluetleri ve gozu dinlendiren negatif alan (sis/bosluk).
   - **7 Bloklu Sinematik Prompt Standardi (`scenes.json`):** Her sahne promptu su 7 yapilandirilmis blokla yazilir:
     - `Scene:` Ortam, mekan ve atmosferik doku
     - `Action / Focus:` Ana ozne ve sahnedeki odak hareketi
     - `Camera:` Kadraj olcegi, lens derinligi ve kamera hareketi (16:9 / 9:16)
     - `Light:` Isik acisi, renk sicakligi ve golge karakteri
     - `Style:` Sabit sanatsal doku (film greni / yagli boya) + `no text, no watermarks, no logos`
     - `Duration:` Sahne suresi (saniye)
     - `Sound:` FFmpeg ses katmani icin ortam ve foley ipucu (diyalog/muzik haric)
8. Sifir Pro / Sifir Ucretli Kilit Standardi:
   - Hicbir uretim adiminda CapCut Pro efekti, harici ucretli video-AI kredisi veya VIP sablon kullanilmaz. Tum hareketlendirme ve kurgu yerel RTX GPU (Blender 2.5D Paralaks + FFmpeg NVENC v2) ile sifir ek maliyetle yapilir.
9. Dogrudan Final MP4 Ciktisi (CapCut Bagimsiz):
   - Birincil cikti kanali yerel NVIDIA RTX NVENC GPU render motorudur. Final 16:9 ve 9:16 MP4 dosyalari dogrudan bolum klasorune kaydedilir; kullanicinin CapCut'tan disari aktarma yapmasina gerek kalmaz. CapCut taslagi sadece kullanici ozellikle manuel kurgu isterse opsiyonel olarak uretilir.

---

## 2. Zorunlu Uretim Zinciri Sirasi (Gorsel -> Video)

1. Kanon Teyit & Kullanici Onayi (`LORE_KANIT_VE_KAYNAKCA.md`)
2. Senaryo & Sahne Plani (`SENARYO.md` + `scenes.json`)
3. Seslendirme & -14 LUFS Mastering (`mastered_ses.mp3`)
4. **ZORUNLU KAPI - Coklu Sahne Gorsel Uretimi (`assets/scene_01.jpg`..`N` + `scene_XX_shorts.jpg`):**
   - Tum sahne gorselleri uretilip diskte dogrulanmadan Adim 5'e gecilmez.
5. **Dogrudan GPU Final Video Render (`scripts/render_video_engine.py`):**
   ```powershell
   python "C:\Projects\enterprise-agent-skills\skills\youtube-game-lore-studio\scripts\render_video_engine.py" `
     --scenes-json "scenes_16x9.json" `
     --audio "mastered_ses.mp3" `
     --output "Bolum_Adi_16x9.mp4"
   ```
   Dikey Shorts cikti icin `--shorts` bayragi ile 9:16 gorsel listesi kullanilir. Tum komutlari ajan kendisi calistirir; kullanicidan terminal komutu calistirmasi istenmez.
