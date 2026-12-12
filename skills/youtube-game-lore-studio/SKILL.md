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
- Shorts Altyazi & Algoritma Standardi: `references/shorts-subtitles-and-algorithm-rules.md` (Gomulu Altyazi, Guvenli Alan, 3x Yayin Takvimi).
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
     1. **Yerel RTX 4070 (FreeVideo `Qwen-Image-2.1-Turbo` + ComfyUI `FLUX.1 Kontext` / SDXL):** Ana uretim motoru (%75-80 sahne, sifir kota, tam stil ve karakter birligi; FreeVideo koprusu: `.agents/skills/ai-video-generation/scripts/freevideo_engine.py --mode image`).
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
8. Sifir Pro / Sifir Ucretli Kilit & FreeVideo Hibrit Oran Standardi:
   - Hicbir uretim adiminda CapCut Pro efekti, harici ucretli video-AI kredisi veya VIP sablon kullanilmaz. Tum hareketlendirme ve kurgu yerel RTX GPU (**FreeVideo MiniMax H3 + Qwen-Image-2.1 + ACE-Step 1.5** + Blender 2.5D Paralaks + Remotion + FFmpeg NVENC) ile sifir ek maliyetle yapilir.
   - **Uzun Bolum Hibrit Orani (`%25 / %25 / %50`):** 15-20 dk bolumun tamami AI video basilmaz; ilk 30-40 sn Halo Etkisi, 3. dk / 6. dk pivotlari ve doruklar **FreeVideo (`8-12 Hero klip x 5-8 sn`)**, konsept/karakter kareleri **FreeVideo `Qwen-Image-2.1` / `FLUX.1 Kontext`**, kalan bolumler 2.5D paralaks + arsiv/harita + telifsiz **FreeVideo `ACE-Step 1.5` (`--mode music`)** atmosfer muzigi ile birlestirilir.
9. Dogrudan Final MP4 Ciktisi (CapCut Bagimsiz):
   - Birincil cikti kanali yerel NVIDIA RTX NVENC GPU render motorudur. Final 16:9 ve 9:16 MP4 dosyalari dogrudan bolum klasorune kaydedilir; kullanicinin CapCut'tan disari aktarma yapmasina gerek kalmaz. CapCut taslagi sadece kullanici ozellikle manuel kurgu isterse opsiyonel olarak uretilir.
10. Evrene Uyarlanabilir Gorsel Estetik DNA'si (Adaptive Universe Aesthetic):
   - Tek tip gotik yagliboya dayatmasi YASAKTIR. Her bolum, secilen evrenin sanatsal ruhuna uygun gorsel DNA ile uretilir (`--style`: `samurai`, `oyun`, `film`, `dizi`, `astronomi`, `kitap`, `gotik`). Bolum oncesi sanat yonetmeni olarak evrene en uygun estetik palet belirlenir ve `comfyui_batch_generate.py` ile `shot_list_generator.py` bu stille calistirilir.
11. Cinsiyete Uygun Coklu Karakter Seslendirmesi (Gender-Matched Voice Casting):
   - Ana anlatici kanal kimligine uygun tek sabit seste kalir; ancak senaryodaki **kadin karakter replikleri ve alintilari mutlaka kadin sesiyle**, **erkek karakter replikleri mutlaka erkek sesiyle** (gerektiginde fisilti/yanki/atmosfer efektiyle) seslendirilir. Sayilar TTS oncesinde dogal Turkce yaziya normalize edilir (orn. `50` -> `elli`).
12. 5-Vites Dinamik Ritim & Anti-Monotoni Yasasi (Tempo & Duygu Dalgalanmasi):
   - 15-20 dakikalik bir bolum asla tek bir yavas/agir fisilti tonunda okunmaz (izleyiciyi daraltir ve retention'i dusurur). Her bolum `tts_narrator_engine.py` v2 `--director-json` ile 5 vitesli dinamik ritim haritasina gore seslendirilir:
     - `V1_HOOK` (~%15): Kisik, merak uyandiran yakin mikrofon girisi.
     - `V2_FLOW` (~%45 - Ana Omurga): Dogal, canli, sohbetci belgesel akisi (karsinda zeki bir arkadas anlatiyormus gibi dogal inis-cikis ve vurgu).
     - `V3_TENSION` (~%20): Savas, ihanet ve gerilim anlarinda hizlanan, enerjik, keskin vurgulu tempo.
     - `V4_CAST` (~%10): Kural 11'e uygun kadin/hayalet karakter replikleri (radyo tiyatrosu nefes alani).
     - `V5_CLIMAX` (~%10): Yalnizca 2-3 buyuk duygusal kirilmada yavaslayan, derin huzun/huzur vurgusu (kontrast sayesinde tuyleri urpertir).
13. Kanonik Karakter Sadakati & Orijinal Referans Gorsel Zorunlulugu (Zero Generic / Canon Visual Lock):
   - Hikayedeki karakterler (orn. Samurai Jack, Aku, Ashi, Emperor of Mankind, Paul Atreides vb.) asla saf metinden (`txt2img`) kafadan uydurma jenerik yuz/siluet/zirh olarak uretilemez.
   - **Zorunlu Referans Kapisi:** Gorsel uretime gecmeden ONCE resmi wiki, sanat kitabi (artbook), yapimci resmi kareleri ve lore'da onaylanmis orijinal karakter gorselleri arastirilip `assets/canon_refs/` klasorune toplanir ve `LORE_KANIT_VE_KAYNAKCA.md` icine "Kanonik Gorsel Referans Kutugu" olarak islenir.
   - **Karakter Kilitleme Yontemi:** Karakter iceren tum sahneler, toplanan bu resmi referans gorsellerini girdi alarak uretilir:
     1. **Coklu Referans Kilidi:** `gemini-nano-banana-2.1` (14 referans gorsele / 4 karaktere kadar birebir tutarlilik) veya `kling-ai` Elements / `image_to_image`,
     2. **Yerel RTX 4070 Referans Kilidi:** ComfyUI IP-Adapter / Redux / ControlNet (resmi karakter silueti ve renk paletine sadik yeniden yorumlama),
     3. **FSEK m. 35 / Fair Use Analitik Kullanim:** Orijinal evrene birebir sadakat gerektiren ikonik anlarda, telif kurallari icinde donusturucu elestiri/tahlil amacli referans bazli sinematik kareler kullanilir.
   - Kullanicidan `assets/canon_refs/` referans seti ve ilk 2-3 karakter pilot karesi onaylanmadan toplu sahne uretimine gecilmez.

---

## 2. Zorunlu Uretim Zinciri Sirasi (Gorsel -> Video)

1. **Kanon Teyit, Orijinal Gorsel Referans Toplama & Kullanici Onayi (`LORE_KANIT_VE_KAYNAKCA.md` + `assets/canon_refs/`):** Resmi metin kaynaklari taranir; AYNI ANDA evrenin resmi wiki/artbook/yapimci kaynaklarindan onaylanmis orijinal karakter ve mekan referans gorselleri toplanip kullaniciya onaylatilir (Kural 13).
2. **ZORUNLU KAPI - Rakip Transkript Analizi & Ilk 30 Saniye Kanca Muhendisligi:**
   - Konu onaylandiktan sonra, **SENARYO YAZILMADAN ONCE**, YouTube'da o konuda yayinlanmis en cok izlenen rakip video tespit edilir.
   - `baoyu-youtube-transcript` motoruyla transkripti indirilir:
     `npx -y bun C:\Projects\.agents\skills\baoyu-youtube-transcript\scripts\main.ts <rakip-video-url>`
   - Asistan su analizi bolum dosyasina (`RAKIP_KANCA_ANALIZI.md`) yazar ve kullaniciya sunar:
     *"Bu videonun ilk 30 saniyesinde izleyiciyi ekrana kilitleyen kanca cumlesi neydi? Hangi gerilimi kurdu, hangi merak acigini acti?"*
   - Gece Lore icin bu kancadan DAHA GUCLU ve `hook_scorer.py` testinden >=85 alan ozgun giris kancasi yazilir ve kullaniciya onaylatilir.
3. **Senaryo & Sahne Plani (`SENARYO.md` + `scenes.json`):** Onaylanan kanca uzerine 1.800-2.200 kelimelik 4 perdeli kurgu yazilir.
3.5. **ZORUNLU KAPI — Üretim-Öncesi Virality & Retansiyon Denetimi (`youtube-virality-gate`):** `script_retention_linter.py` çalıştırılır (`--mode long|short`); **`SHIP`** almadan TTS veya GPU render başlatılmaz. Ayrıca `AGENTS.md` Kural 12 gereği ajan senaryoya en uygun **2–3 görsel stili** (3D IMAX, Çizgi Roman/Spider-Verse, Noir, Arşiv, Vektör, Claymation) gerekçesiyle önerir.
4. **Seslendirme & -14 LUFS Mastering (`mastered_ses.mp3`):** Kullanici kendi sesiyle kayit alabilir veya `scripts/tts_narrator_engine.py` uzerinden 3 motorla otonom Turkce seslendirme uretilebilir (`--engine chatterbox` yerel RTX 4070 MIT lisansli 5-10 sn ses klonlama, `--engine gemini` Google `gemini-3.8-flash-tts`, `--engine edge` Microsoft Neural `tr-TR-AhmetNeural`/`EmelNeural`). `audio_engineer_audit.py` veya `--master` bayragi ile dip gurultu temizlenir, `-14.0 LUFS / -1.5 dBTP` standardi saglanir.
5. **ZORUNLU KAPI - Coklu Sahne Gorsel Uretimi (`assets/scene_01.jpg`..`N` + `scene_XX_shorts.jpg`):**
   - Tum sahne gorselleri yerel RTX 4070 ComfyUI'da uretilip diskte dogrulanmadan video renderina gecilmez. Dinamik karakter veya çizgi roman stili seçildiyse `comic-animation-studio` (`FLUX.1 Kontext` karakter kilidi → `Wan 2.2` → `RealESRGAN Anime 4x`) hattı kullanılır.
6. **Dogrudan GPU Final Video Render (`scripts/render_video_engine.py`):**
   ```powershell
   python "C:\Projects\enterprise-agent-skills\skills\youtube-game-lore-studio\scripts\render_video_engine.py" `
     --scenes-json "scenes_16x9.json" `
     --audio "mastered_ses.mp3" `
     --output "Bolum_Adi_16x9.mp4"
   ```
   Dikey Shorts cikti icin `--shorts` bayragi ile 9:16 gorsel listesi kullanilir. Tum komutlari ajan kendisi calistirir; kullanicidan terminal komutu calistirmasi istenmez.
6.5. **Yerel Video-to-SFX Foley & Final Mastering (`local-foley-music-studio`):** Aksiyon, 3D ve animasyon sahnelerinde yerel RTX 4070 `mmaudio_foley_engine.py` ile sahneye senkron Foley SFX eklenir, `-14 LUFS / -1.5 dBTP` mastering ve `showspectrumpic` spektrogram QA ile doğrulanır.

---

## 3. Entegre YouTube & Gece Lore Beceri Zinciri (2026 Unified Stack)

| Uretim Fazi | Birincil Beceri / Motor | Gorevi |
| :--- | :--- | :--- |
| **1. Rakip & Trend Madenciligi** | `baoyu-youtube-transcript` + `scripts/trend_topic_scout.py` | Rakip outlier transkript, bolum ve kanca analizi |
| **2. Uzun Form & Kanca Mimarisi** | `youtube-long-form` + `hook-writer` + `scripts/hook_scorer.py` | CHAIN cercevesi, ilk 30-45 sn drop-off korumasi, Binge Loop |
| **2.5. Üretim-Öncesi Virality Kapısı** | `youtube-virality-gate` (`script_retention_linter.py`) | 8-kapılı `SHIP / FIX / KILL`, 0-10s vaat yankısı, Ama/Bu Yüzden ve 3/6. dk pivot denetimi |
| **3. Shorts & Sosyal Paketleme** | `youtube-shorts` + `gece-lore-social-engine` | 1 uzun -> 3 dikey Shorts (Pzt/Car/Cmt 20:30), Reels/Story/1:1 kapak |
| **4. YouTube SEO & AI Atif** | `youtube-seo` + `youtube-metadata-seo-optimizer` + `ai-seo` | <= 60 karakter Turkce baslik, FSEK m.35 aciklama, AI Overviews uyumu |
| **5. Kapak Tasarimi (CTR)** | `thumbnail-design` + `scripts/title_thumb_linter.py` | CLICK & 60-30-10 kontrast, Native Studio Test & Compare |
| **6. Seslendirme, Vokal & SFX Mastering** | `scripts/tts_narrator_engine.py` (`gemini-3.8-flash-tts` / `chatterbox` RTX 4070) + `audio-mastering-engineer` + `local-foley-music-studio` (`mmaudio_foley_engine.py`) + `gece-lore-sfx-designer` | Bulut/yerel Turkce TTS (`edge-tts` yasak) + Video-to-SFX Foley + -14 LUFS / -1.5 dBTP |
| **7. 3D, Çizgi Roman & GPU Render** | `comic-animation-studio` (`FLUX.1 Kontext` + `RealESRGAN Anime 4x`) + `blender-asset-cinema` + `remotion-motion-cinema` + `youtube-ai-video-prompt-templates` + `cinematic-physics-previz-engine` + `ffmpeg` | RTX 4070 yerel ComfyUI/Wan 2.2/Blender/Remotion/NVENC final MP4 |
| **8. Canli Kanal Analitigi** | `youtube-analytics-auditor` (`yt_analytics_engine.py` v2) | Otomatik `.env` + `uploadsPlaylist` video taramasi + OAuth Studio metrikleri + Double Down (`2x+`) & Comments-to-Ideas |
