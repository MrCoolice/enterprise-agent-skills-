# 🎬 GölgeSiber 28 Tarz Kütüphanesi & Algoritma Görsel Yönetmeni (`style-library-23.md`)

> **Konum:** `.agents/skills/youtube-ai-video-prompt-templates/references/style-library-23.md`  
> **Uyumluluk:** `AGENTS.md` (Kural 6, 8, 9, 10, 11, 12, 13) · Yerel RTX 4070 `$0` **FreeVideo** (`MiniMax H3 Video+Audio` + `Qwen-Image-2.1-Turbo` + `ACE-Step 1.5 XL Turbo`) · Remotion · Blender 5.3 OptiX

Bir konu, fikir veya taslak geldiğinde **doğrudan prompt yazmaya geçme**. Önce **Ön Kapı + Adım 1 (Algoritma Analizi)** ve **Adım 2 (28 Tarz Kütüphanesinden Seçim)** aşamalarını işlet, kullanıcıdan stil onayı al, ardından **Adım 3 (Hibrit Sahne Tablosu)** üret.

---

## 🗂️ 5 KATEGORİLİK HIZLI SEÇİM İNDEKSİ (`TARZ-01` – `TARZ-28`)
- **1. Gerçekçi & Belgesel:** `TARZ-04` (Sinematik Belgesel), `TARZ-09` (CCTV/Korku), `TARZ-12` (Mimari FPV), `TARZ-14` (Neo-Noir Siyah-Beyaz), `TARZ-16` (1. Şahıs Telefon POV), `TARZ-22` (Termal/FLIR İHA), `TARZ-26` (Kodak Super 8 Gezi)
- **2. Animasyon & İllüstrasyon:** `TARZ-01` (Grafik Roman/Noir), `TARZ-03` (Spider-Verse 12fps), `TARZ-07` (Ghibli Anime), `TARZ-17` (12fps Kil Stop-Motion), `TARZ-18` (2D Vektör/Kurzgesagt), `TARZ-24` (1930'lar Rubber Hose/Cuphead), `TARZ-25` (Japon Sumi-e Sulu Boya)
- **3. Bilim, Teknoloji & Veri:** `TARZ-10` (Makro/Mikro Probe), `TARZ-13` (3D İzometrik Diorama), `TARZ-15` (HUD Veri Akışı), `TARZ-19` (Teknik Blueprint/X-Ray), `TARZ-20` (3D Uydu/MapLibre Harita)
- **4. Soyut & Eğitim:** `TARZ-05` (Minimalist Surreal 3D), `TARZ-08` (Vox Kağıt Kolaj), `TARZ-23` (Kara Tahta/Da Vinci Eskiz), `TARZ-28` (Akıcı Sıvı Krom & Glassmorphism)
- **5. Atmosferik & Epik:** `TARZ-02` (Kozmik Uyku Belgesel), `TARZ-06` (80'ler Retro VHS), `TARZ-11` (Barok Yağlıboya), `TARZ-21` (PS1 Low-Poly Gizem), `TARZ-27` (Epik Tarih/Mitoloji IMAX CGI)

---

## ÖN KAPI (Zorunlu Kurumsal Kontrol)
1. **Sıfır-Tekrar & Outlier:** Konunun mevcut kuyruk/arşivde olmadığını doğrula (`AGENTS.md` Kural 6).
2. **Packaging-First:** Senaryodan önce **10 başlık (`38–52 kr`) + 3 kapak fikri** (karanlık mod rim-light kontrastı) ve **CCN / Veritasium** merak boşluğunu netleştir.
3. **Tekdüzelik Kilidi:** Aynı kanalda arka arkaya iki videoda aynı tarz kodu kullanılamaz (`AGENTS.md` Kural 12).

---

## ADIM 1: ALGORİTMA VE İZLEYİCİ PSİKOLOJİSİ ANALİZİ
Konuyu ve hedef kanalı (`@gecelore %50` · `@golgesiber %40` · `@dalamanairportsuites %10`) şu 4 eksende analiz et:

1. **Platform & Format Kilidi:**
   - **YouTube Shorts / Instagram Reels (`9:16` | `25–38 sn` | Infinite Loop):** İlk `0–3 sn` kaydırma freni (`FreeVideo --preset reels`), her `2–4 sn` açı/görsel değişimi, tek-parça sakin bariton ses (`-14 LUFS`), son cümle ilk cümleye kusursuz bağlanır. Tüm dikey promptlarda `center-framed, safe zone composition` zorunludur.
   - **Uzun YouTube Belgeseli (`16:9` | `8–15 dk` | `%25 / %25 / %50` Hibrit Oran):** Düz kronoloji yasak; **Ama / Bu Yüzden** akışı + katmanlı **Open Loop** + **3. dk & 6. dk Pivot**. Sahnelerin tamamına AI video basılmaz: `%20–25 FreeVideo Hero` (`8–12 klip × 5–8 sn`: ilk 30–40 sn Halo + 3./6. dk Pivot + doruklar) + `%25 Qwen-Image/FLUX Konsept` + `%50 Kanıt/Harita/Remotion/Pixabay`.
   - **Instagram Story (`9:16` | `3–5 kare`):** Yalnızca **`@gecelore`** (`21:40`/`22:15`) ve **`@dalamanairportsuites`** (`12:45`/`20:15`/`20:10`) için aktiftir (`@golgesiber` Story otopilotu kapalı). Üzerine anket/soru/link yerleşmesi için üst/alt `negative space` bırakılır.
2. **Duygusal Tetikleyici:** Merak / gizem, siber uyarı / korku, bilgi / sistem çözümü, nostalji veya kozmik sakinlik.
3. **Görsel & Tutarlılık İhtiyacı:** Tekrarlayan karakter/mekân varsa önce **Master Anchor Kare** (`FreeVideo --mode image` `Qwen-Image-2.1` / `--ref` veya `FLUX.1 Kontext`) kilitlenir, ardından `FreeVideo --mode video --first` (I2VA) ile canlandırılır.
4. **Algoritma Hedefi:** Instagram'da **DM Paylaşımı (`Shares/Reach > %1.5`)** ve **Kaydetme (Save)**; YouTube'da **CTR + 1./3./6. dk Retansiyon (AVD)** ve **Oturum Devamı (Session Next)**.

---

## ADIM 2: 28 TARZ KÜTÜPHANESİNDEN SEÇİM
Analize göre aşağıdaki **28 Tarz Kodundan** konuya en uygun **2–3 seçeneği** gerekçesiyle kullanıcıya öner (tek videoda görsel bütünlük için en fazla **2 tarz hibriti** kullanılır).

> **Evrensel Negatif & Temizlik Kilidi:** Tüm AI görsel/video promptlarının sonuna mutlaka `no text, no subtitles, no watermarks, no logos` eklenir. Eskimiş `8k`, `60fps` gibi yapay etiketler kullanılmaz (FreeVideo yerel 24 fps çalışır; stop-motion/Spider-Verse estetiği özellikle `12fps` adım ritmiyle verilir).

---

### [TARZ-01] Karanlık Grafik Roman & Siber Gerilim (Dark Graphic Novel / Tech Noir)
- **Kanal / Kullanım:** `@golgesiber`, `@gecelore` — Siber olaylar, hacker vakaları, karanlık tarih, gizem.
- **Algoritma & Ritim:** Yüksek retansiyon ve merak; orta-hızlı kurgu (`3–4 sn` kesme).
- **Motor & Müzik:** `Qwen-Image-2.1` → `FreeVideo I2VA` | `ACE-Step: electronic + tense`
- **Sabit Prompt Kodu:** `Dark graphic novel aesthetic, moody cyan and amber rim lighting, deep chiaroscuro shadows, subtle comic ink textures, 35mm cinematic lens, gritty noir atmosphere, no text, no subtitles, no watermarks, no logos.`

### [TARZ-02] Kozmik & Sakin Belgesel (Cosmic Sleep / Atmospheric Documentary)
- **Kanal / Kullanım:** `@gecelore` — Uzay, astronomi, felsefe, derin tarih, gece uyku belgeselleri.
- **Algoritma & Ritim:** Çok yüksek AVD ve gece izlenme süresi; çok yavaş (`6–10 sn` kesintisiz akış).
- **Motor & Müzik:** `FreeVideo T2VA` + NASA/ESA arşiv + Blender 3D | `ACE-Step: ambient + calm`
- **Sabit Prompt Kodu:** `Deep space telescope photography aesthetic, ultra-slow orbital camera drift, volumetric nebula dust, serene cosmic scale, soft bioluminescent glow, IMAX 70mm film grain, tranquil atmosphere, no text, no subtitles, no watermarks, no logos.`

### [TARZ-03] Yüksek Enerjili Modern 3D / Spider-Verse (Hyper-Kinetic Stylized 3D)
- **Kanal / Kullanım:** `@golgesiber`, `@gecelore` — Dinamik karakter hikâyesi, aksiyon lore, viral Shorts.
- **Algoritma & Ritim:** Güçlü ilk 2 sn kaydırma freni ve yüksek DM paylaşımı; hızlı (`2–3 sn` kesme, otantik `12fps` adım ritmi).
- **Motor & Müzik:** `FLUX.1 Kontext` / `Qwen-Image-2.1` → `FreeVideo I2VA` / `Wan 2.2` + `RealESRGAN Anime 4x` | `ACE-Step: electronic + upbeat`
- **Sabit Prompt Kodu:** `Stylized 3D animation inspired by Spider-Verse, vibrant neon rim accents, halftone comic shading, dynamic motion smear frames, exaggerated perspective, energetic lighting, 12fps animating on twos cadence, no text, no subtitles, no watermarks, no logos.`

### [TARZ-04] Fotogerçekçi Sinematik Belgesel (Photorealistic Gritty Realism)
- **Kanal / Kullanım:** `@golgesiber`, `@gecelore` — Gerçek hayat olayları, araştırmacı belgesel, biyografi.
- **Algoritma & Ritim:** Yüksek güven ve otorite; doğal tempo (`4–6 sn` dolly-in / gimbal).
- **Motor & Müzik:** `FreeVideo T2VA` + Pixabay 4K gerçek kamera | `ACE-Step: cinematic + tense`
- **Sabit Prompt Kodu:** `Shot on Arri Alexa 65, 50mm anamorphic lens, natural volumetric lighting, photorealistic textures, shallow depth of field, authentic investigative documentary cinematography, subtle organic 35mm film grain, zero artificial gloss, no text, no subtitles, no watermarks, no logos.`

### [TARZ-05] Minimalist Konsept & Metaforik Sanat (Surreal Minimalist 3D)
- **Kanal / Kullanım:** `@golgesiber`, `@gecelore` — Psikoloji, soyut teknoloji, finans, sistem metaforları.
- **Algoritma & Ritim:** Zirve **Kaydetme (Save)** oranı; sade `negative space` ile yüksek altyazı okunurluğu (`4–5 sn`).
- **Motor & Müzik:** `Qwen-Image-2.1` → `FreeVideo I2VA` | `ACE-Step: ambient + calm`
- **Sabit Prompt Kodu:** `Minimalist surreal 3D render, clean matte textures, soft studio global illumination, muted monochrome palette with a single vibrant signal focal color, generous negative space for typography, architectural symmetry, no text, no subtitles, no watermarks, no logos.`

### [TARZ-06] Nostaljik 80'ler/90'lar Retro VHS & Synthwave (Retro Analog)
- **Kanal / Kullanım:** `@golgesiber`, `@gecelore` — Eski bilgisayar/oyun tarihi, 80'ler–90'lar internet vakaları.
- **Algoritma & Ritim:** Güçlü **Yorum** tetikleyici (anı/nostalji); orta tempo (`4 sn`).
- **Motor & Müzik:** `FreeVideo T2VA` + Internet Archive | `ACE-Step: electronic + warm`
- **Sabit Prompt Kodu:** `1980s retro analog aesthetic, subtle VHS tracking texture, warm CRT monitor phosphor glow, synthwave magenta and teal reflections, vintage Kodak Portra 400 film grain, nostalgic atmosphere, no text, no subtitles, no watermarks, no logos.`

### [TARZ-07] El Çizimi Sıcak Anime / Ghibli (Warm Hand-Drawn Anime)
- **Kanal / Kullanım:** `@gecelore`, `@dalamanairportsuites` — Duygusal hikâyeler, doğa, masalsı anlatım.
- **Algoritma & Ritim:** Yüksek abone dönüşümü ve sıcak bağ; akıcı (`5–7 sn`, rüzgâr/ışık hareketi).
- **Motor & Müzik:** `Qwen-Image-2.1` → `FreeVideo I2VA` | `ACE-Step: piano + warm`
- **Sabit Prompt Kodu:** `Hand-drawn cel anime style inspired by classic Japanese animation, lush gouache watercolor painted backgrounds, warm golden hour sunlight, gentle wind physics in grass and clouds, painterly nostalgia, no text, no subtitles, no watermarks, no logos.`

### [TARZ-08] Kağıt Kesme & Kolaj Hareketli Grafik (Vox Paper Cutout & Mixed Media)
- **Kanal / Kullanım:** `@golgesiber`, `@gecelore` — Gazete kupürleri, mahkeme belgeleri, ekonomi/tarih dosyaları.
- **Algoritma & Ritim:** Bilgi yoğun konularda yüksek **Save** ve AVD (`3–4 sn` katman değişimi).
- **Motor & Müzik:** `Remotion` (fosforlu belge/kolaj) + `Qwen-Image-2.1` / `FreeVideo I2VA` | `ACE-Step: cinematic + tense`
- **Sabit Prompt Kodu:** `Mixed-media Vox editorial paper cutout animation, layered textured kraft paper and vintage halftone archival photography, tactile stop-motion 12fps frame cadence, subtle drop shadows between paper layers, charcoal and beige palette with signal-red accents, warm studio lighting, no text, no subtitles, no watermarks, no logos.`

### [TARZ-09] Buluntu Kayıt / Analog Korku / CCTV (Found Footage / Security Cam)
- **Kanal / Kullanım:** `@golgesiber`, `@gecelore` — Gerçek suç, siber saldırı anı, terk edilmiş tesis/veri merkezi.
- **Algoritma & Ritim:** Çok yüksek gerilim ve sonuna kadar izletme (`4–6 sn` gergin bekleyiş + ani kesme).
- **Motor & Müzik:** `FreeVideo T2VA` (dahili kamera uğultusu/statik SFX) | `ACE-Step: ambient + tense`
- **Sabit Prompt Kodu:** `Gritty night-vision CCTV security camera footage, high-contrast grainy monochrome with subtle green phosphor tint, wide-angle security lens distortion, eerie suspenseful atmosphere, raw unpolished realism, no text, no subtitles, no watermarks, no logos.`

### [TARZ-10] Makro & Mikro Dünya / Bilimsel Görselleştirme (Macro Probe Lens)
- **Kanal / Kullanım:** `@golgesiber`, `@gecelore` — İşlemci/çip içi, fiber kablo, biyoloji, "içinde ne var?" konsepti.
- **Algoritma & Ritim:** İlk saniye şaşkınlık ve yüksek **DM Paylaşımı** (`5–7 sn` akıcı probe lens dalışı).
- **Motor & Müzik:** `FreeVideo T2VA` / `Blender 5.3 OptiX` | `ACE-Step: ambient + tense`
- **Sabit Prompt Kodu:** `Extreme macro probe lens cinematography, hyper-realistic scientific visualization, delicate subsurface scattering, intricate microscopic details, dramatic rim lighting, shallow depth of field, smooth continuous push-in, no text, no subtitles, no watermarks, no logos.`

### [TARZ-11] Karanlık Fantezi & Gotik Yağlıboya (Dark Fantasy / Baroque Oil)
- **Kanal / Kullanım:** `@gecelore` — Mitoloji, Warhammer/Elden Ring/Diablo lore, epik karanlık tarih.
- **Algoritma & Ritim:** Yüksek sanatsal ağırlık ve **Save** (`6–8 sn` yavaş tablo canlandırması).
- **Motor & Müzik:** `Qwen-Image-2.1` → `FreeVideo I2VA` | `ACE-Step: cinematic + sad`
- **Sabit Prompt Kodu:** `Living Baroque oil painting inspired by Rembrandt and Caravaggio, heavy dramatic chiaroscuro lighting, rich impasto brushstrokes in subtle motion, moody antique gold and deep crimson shadows, monumental scale with tiny silhouette, epic dark fantasy atmosphere, no text, no subtitles, no watermarks, no logos.`

### [TARZ-12] Lüks & Mimari FPV / Akıcı Geçiş (Luxury Architectural FPV)
- **Kanal / Kullanım:** `@dalamanairportsuites` — Süit/villa/koy tanıtımı, seyahat rehberleri.
- **Algoritma & Ritim:** "Oradaymış" hissi, yüksek tamamlama ve profil ziyareti (`5–8 sn` pürüzsüz uçuş).
- **Motor & Müzik:** Gerçek süit çekimleri + `FreeVideo I2VA` (`--first` gerçek fotoğraf) | `ACE-Step: pop + warm`
- **Sabit Prompt Kodu:** `Smooth cinematic FPV drone walkthrough, warm Mediterranean golden hour sunlight streaming through glass, architectural digest aesthetic, ultra-wide 16mm lens, stabilized buttery continuous motion, rich natural colors, photorealistic, no text, no subtitles, no watermarks, no logos.`

### [TARZ-13] 3D İzometrik Diorama / Minyatür Dünya (Fern / Tilt-Shift Miniature)
- **Kanal / Kullanım:** `@golgesiber`, `@gecelore` — Veri merkezleri, ağ topolojileri, antik şehirler, siber suç sahneleri.
- **Algoritma & Ritim:** Detay incelemek için yüksek **tekrar izlenme (loop)** (`4–5 sn` yavaş orbit/pan).
- **Motor & Müzik:** `Blender 5.3 OptiX` + `Qwen-Image-2.1` → `FreeVideo I2VA` | `ACE-Step: electronic + calm`
- **Sabit Prompt Kodu:** `Isometric 3D miniature diorama, tilt-shift macro lens effect, intricate tiny architectural details, soft ambient occlusion and moody rim lighting, Blender Cycles render aesthetic, balanced dark cinematic palette, sharp focus on miniature center, no text, no subtitles, no watermarks, no logos.`

### [TARZ-14] Yüksek Kontrastlı Siyah-Beyaz Sinema (Neo-Noir Monochrome)
- **Kanal / Kullanım:** `@golgesiber`, `@gecelore` — Çarpıcı gerçekler, psikolojik tespit, polisiye vakalar.
- **Algoritma & Ritim:** Renk gürültüsünü kesip sese odaklar; yüksek otorite (`4–5 sn`).
- **Motor & Müzik:** `FreeVideo T2VA` | `ACE-Step: piano + sad`
- **Sabit Prompt Kodu:** `High-contrast black and white Neo-Noir cinematography, dramatic venetian blind shadows, wet rain-slicked street reflections, silver gelatin 35mm film grain, Leica monochrome aesthetic, intense moody atmosphere, no text, no subtitles, no watermarks, no logos.`

### [TARZ-15] Dijital Glitch & Veri Akışı (Cyber Data-Stream / HUD Interface)
- **Kanal / Kullanım:** `@golgesiber` — Yapay zeka haberleri, sıfır-gün açıkları, veri gizliliği, algoritma sırları.
- **Algoritma & Ritim:** Teknoloji kitlesini anında kilitler (`2–3 sn` keskin veri akışı ve odak değişimi).
- **Motor & Müzik:** `Remotion` canlı HUD + `FreeVideo T2VA` Hero | `ACE-Step: electronic + tense`
- **Sabit Prompt Kodu:** `Futuristic holographic HUD data visualization, glowing wireframe geometric structures, subtle digital glitch pulses, dark obsidian background with emerald and electric cyan light trails, macro screen glass reflections, crisp cyber aesthetic, no text, no subtitles, no watermarks, no logos.`

---

### ✨ 2026 GENİŞLETME PAKETİ (8 YENİ YÜKSEK RETANSİYON TARZI)

### [TARZ-16] 1. Şahıs Telefon / Ekran POV (First-Person Smartphone POV)
- **Kanal / Kullanım:** `@golgesiber` — SMS dolandırıcılığı, sahte linkler, telefon gizliliği, acil siber uyarılar.
- **Algoritma & Ritim:** En yüksek **Instagram DM Paylaşımı** (izleyici hemen ailesine/arkadaşına gönderir); `2–3 sn` tempolu.
- **Motor & Müzik:** `Remotion` canlı iPhone/Android UI + `SFXWright` bildirim sesi + `FreeVideo I2VA` | `ACE-Step: electronic + tense`
- **Sabit Prompt Kodu:** `First-person POV over-the-shoulder shot holding a modern dark smartphone in a dimly lit room, realistic screen glow illuminating fingertips, natural handheld micro-movement, authentic candid lighting, shallow depth of field, no text, no subtitles, no watermarks, no logos.`

### [TARZ-17] 12 fps Kil Stop-Motion (Tactile Claymation POV)
- **Kanal / Kullanım:** `@golgesiber`, `@gecelore` — Soyut para/sistem hikâyeleri, tuhaf gerçek olaylar, viral Shorts.
- **Algoritma & Ritim:** 2026'nın en yüksek kaydırma frenli viral estetiği; dokunsal yüzey sayesinde yüksek tekrar izlenme (`3–4 sn`).
- **Motor & Müzik:** `Qwen-Image-2.1` (veya SDXL Claymation LoRA) → `FreeVideo I2VA` | `ACE-Step: folk + upbeat`
- **Sabit Prompt Kodu:** `Tactile handcrafted polymer clay stop-motion animation, visible sculpting fingerprints on matte clay textures, miniature diorama set, warm soft-box studio lighting, macro lens shallow depth of field, authentic 12fps stop-motion stutter cadence, no text, no subtitles, no watermarks, no logos.`

### [TARZ-18] 2D Vektör & Bilgi Grafiği (Kurzgesagt / Flat Vector Explainer)
- **Kanal / Kullanım:** `@golgesiber`, `@gecelore` — Karmaşık teknoloji, ekonomi, kriptografi, uzay ölçeği anlatımı.
- **Algoritma & Ritim:** Bilgiyi 3 saniyede anlaşılır kılar; çok yüksek **Kaydetme (Save)** (`3–5 sn`).
- **Motor & Müzik:** `Remotion` + `Qwen-Image-2.1` / SDXL Vector LoRA | `ACE-Step: electronic + calm`
- **Sabit Prompt Kodu:** `Clean 2D flat vector illustration inspired by modern science explainers, bold geometric shapes, smooth cel gradients, deep navy background with vibrant turquoise and warm coral highlights, crisp edges, balanced minimalist composition, no text, no subtitles, no watermarks, no logos.`

### [TARZ-19] Teknik Blueprint & X-Ray Kesit (Blueprint / Cutaway Schematic)
- **Kanal / Kullanım:** `@golgesiber` — İşlemci, denizaltı kablosu, sunucu odası, güvenlik duvarı "nasıl çalışır?" videoları.
- **Algoritma & Ritim:** Aşırı yüksek **Save** ve teknoloji otoritesi (`4–5 sn` kesit açılımı).
- **Motor & Müzik:** `Qwen-Image-2.1` → `FreeVideo I2VA` / `Blender 5.3` | `ACE-Step: electronic + calm`
- **Sabit Prompt Kodu:** `Glowing translucent X-ray technical cutaway visualization on deep Prussian blue architectural blueprint grid, crisp luminous cyan and white schematic lines revealing intricate internal mechanical layers, slow orthographic camera glide, precision engineering aesthetic, no text, no subtitles, no watermarks, no logos.`

### [TARZ-20] 3D Uydu & Topografik Harita Flyover (Johnny Harris / MapLibre 3D)
- **Kanal / Kullanım:** `@golgesiber`, `@gecelore`, `@dalamanairportsuites` — Saldırı rotaları, jeopolitik, antik seferler, Dalaman koy/havalimanı rotaları.
- **Algoritma & Ritim:** Belgesel ciddiyeti ve görsel mod değişimi (uzun videoda her 60–90 sn'de nefes aldırır; `5–8 sn`).
- **Motor & Müzik:** `Remotion MapLibre GL JS + MapTiler` / `mapanimator.app` | `ACE-Step: cinematic + calm`
- **Sabit Prompt Kodu:** `High-altitude 3D topographic satellite map flyover, dark desaturated editorial relief terrain with glowing amber route line sweeping across coastlines and mountains, subtle atmospheric haze, smooth cinematic aerial camera tilt, documentary cartography aesthetic, no text, no subtitles, no watermarks, no logos.`

### [TARZ-21] PS1 / Erken 2000'ler Low-Poly Gizem (Retro Low-Poly Surrealism)
- **Kanal / Kullanım:** `@gecelore` — Kayıp medya (*lost media*), internet efsaneleri, korkutucu oyun lore'ları.
- **Algoritma & Ritim:** Dev alt kültür ilgisi, yüksek **Yorum** ve merak (`4–5 sn`).
- **Motor & Müzik:** `FreeVideo T2VA` / `Blender` | `ACE-Step: ambient + tense`
- **Sabit Prompt Kodu:** `Early 2000s PS1 era low-poly 3D aesthetic, crunchy pixelated textures, eerie dense vertex fog in the distance, dim nostalgic fluorescent lighting, liminal empty corridor atmosphere, subtle CRT scanline texture, surreal retro mystery, no text, no subtitles, no watermarks, no logos.`

### [TARZ-22] Termal / FLIR / Askerî İHA Görüşü (Tactical Thermal Recon)
- **Kanal / Kullanım:** `@golgesiber`, `@gecelore` — Siber-fiziksel sabotaj, gizli operasyon, uzay/savunma belgeselleri.
- **Algoritma & Ritim:** `TARZ-09`'un daha sinematik üst sürümü; anında dikkat kilidi (`3–5 sn`).
- **Motor & Müzik:** `FreeVideo T2VA` (dahili rüzgâr/drone uğultusu SFX) | `ACE-Step: cinematic + tense`
- **Sabit Prompt Kodu:** `Aerial tactical FLIR thermal infrared camera view from high altitude, glowing white-hot heat signatures moving across cool dark slate terrain, subtle optic stabilization drift, authentic military reconnaissance lens grain, tense covert atmosphere, no text, no subtitles, no watermarks, no logos.`

### [TARZ-23] Kara Tahta & Da Vinci Eskiz Defteri (Chalkboard / Vintage Sketchbook)
- **Kanal / Kullanım:** `@gecelore`, `@golgesiber` — Felsefe, bilim tarihi, antik mucitler, şifreleme tarihi.
- **Algoritma & Ritim:** Yüksek **Kaydetme (Save)** ve entelektüel otorite (`4–6 sn`).
- **Motor & Müzik:** `Qwen-Image-2.1` → `Remotion 2.5D` / `FreeVideo I2VA` | `ACE-Step: piano + calm`
- **Sabit Prompt Kodu:** `Aged parchment Da Vinci anatomical and mechanical ink sketchbook aesthetic, delicate sepia cross-hatching illustrations gently animating into life, warm candlelight raking across textured paper fibers, shallow macro focus, scholarly historical atmosphere, no text, no subtitles, no watermarks, no logos.`

---

### ✨ İKİNCİ GENİŞLETME PAKETİ (5 BENZERSİZ NİŞ & DENEYSEL TARZ)

### [TARZ-24] 1930'lar Klasik Rubber Hose Çizgi Film (Vintage 1930s / Cuphead)
- **Kanal / Kullanım:** `@golgesiber`, `@gecelore` — İronik toplumsal/siber eleştiri, kara mizah, retro oyun tarihi.
- **Algoritma & Ritim:** Sıra dışı estetikle güçlü ilk-saniye *scroll-stopper* ve yorum tetikleyici (`3–4 sn` abartılı ritmik hareket).
- **Motor & Müzik:** `Qwen-Image-2.1` → `FreeVideo I2VA` | `ACE-Step: folk + upbeat`
- **Sabit Prompt Kodu:** `1930s vintage rubber-hose cartoon animation style, warm sepia and faded monochrome palette, authentic celluloid film grain, subtle flickering projector light, whimsical bouncing character motion, classic hand-inked Cuphead aesthetic, no text, no subtitles, no watermarks, no logos.`

### [TARZ-25] Sulu Boya & Japon Sumi-e Mürekkep Akışı (Sumi-e Ink Wash)
- **Kanal / Kullanım:** `@gecelore` — Samuray/Doğu mitolojisi, felsefe, Zen, gece sakin anlatımları.
- **Algoritma & Ritim:** İzleyiciyi sakinleştirip uzun gece oturumunda tutar (`6–8 sn` mürekkebin kağıda yayılma akışı).
- **Motor & Müzik:** `Qwen-Image-2.1` → `FreeVideo I2VA` | `ACE-Step: ambient + calm`
- **Sabit Prompt Kodu:** `Traditional Japanese Sumi-e ink wash and watercolor painting in gentle motion, wet black ink and muted indigo bleeding organically across textured rice paper, generous minimalist negative space, serene poetic brush strokes, tranquil atmosphere, no text, no subtitles, no watermarks, no logos.`

### [TARZ-26] 16mm & Kodak Super 8 Vintage Gezi Filmi (Super 8 Nostalgia)
- **Kanal / Kullanım:** `@dalamanairportsuites`, `@gecelore` — Dalaman/Göcek/koy günlükleri, yaz anıları, samimi yaşam tarzı.
- **Algoritma & Ritim:** Reklam soğukluğunu kırıp gerçek anı defteri hissi verir; yüksek paylaşım ve duygusal bağ (`4–5 sn` elde kamera).
- **Motor & Müzik:** Gerçek süit/koy görüntüleri + `FreeVideo I2VA` | `ACE-Step: folk + warm`
- **Sabit Prompt Kodu:** `Authentic Kodak Super 8mm vintage film footage, warm Mediterranean sunlit halation, organic 16mm film grain, subtle gate weave and natural warm light leaks, candid handheld travel documentary aesthetic, rich nostalgic summer colors, no text, no subtitles, no watermarks, no logos.`

### [TARZ-27] Epik Mitolojik & Tarihi IMAX CGI Sinema (Epic Historical Blockbuster)
- **Kanal / Kullanım:** `@gecelore` — Antik uygarlıklar, büyük deniz/kara savaşları, imparatorluk yükseliş/çöküş açılışları.
- **Algoritma & Ritim:** Sinema fragmanı ağırlığıyla **Abone Dönüşümünü** zirveye taşır (`4–6 sn` geniş ölçekli drone/epos açıları).
- **Motor & Müzik:** `FreeVideo T2VA` (`Hero` açılış + doruklar) + `Blender 5.3` | `ACE-Step: cinematic + tense`
- **Sabit Prompt Kodu:** `Epic historical blockbuster cinema photography, colossal ancient architecture and vast monumental scale, dramatic storm clouds with volumetric god-rays piercing through, photorealistic CGI, IMAX 70mm anamorphic lens, sweeping aerial camera motion, awe-inspiring atmosphere, no text, no subtitles, no watermarks, no logos.`

### [TARZ-28] Akıcı Sıvı Krom & Glassmorphism Döngüsü (Abstract Fluid Loop)
- **Kanal / Kullanım:** `@golgesiber`, `@gecelore` — Podcast kesitleri, AI felsefesi, dikkat dağıtmayan hipnotik altyazı arka planları.
- **Algoritma & Ritim:** Gözü yormadan sese ve ekrandaki fikre odaklar; yüksek AVD (`6–8 sn` kesintisiz sıvı döngü).
- **Motor & Müzik:** `FreeVideo T2VA` / `Blender 5.3` | `ACE-Step: ambient + calm`
- **Sabit Prompt Kodu:** `Hypnotic abstract 3D liquid chrome and frosted glassmorphism waves, subtle iridescent light refraction, silky smooth fluid simulation, dark obsidian minimalist studio background, seamless hypnotic continuous motion, clean negative space for subtitles, no text, no subtitles, no watermarks, no logos.`

---

## ADIM 3: HİBRİT ÜRETİM ÇIKTISI FORMATI (Zorunlu Şablon)

Kullanıcı tarzı onayladıktan sonra çıktıyı şu düzende üret:

1. **Algoritma, Paketleme & Tarz Kararı:**
   - Seçilen Tarz Kodu *(en fazla 2 hibrit)* + 2 cümlelik algoritma gerekçesi
   - **Master Anchor Kare** *(tutarlı karakter/ortam gerekiyorsa `Qwen-Image-2.1` promptu)*
   - **Müzik & Atmosfer:** `FreeVideo --mode music` için `--music-style` + `--music-mood` seçimi
2. **Kanca (Hook) & Paylaşım Stratejisi:**
   - İlk `0–3 sn` görsel + işitsel kaydırma freni
   - IG Reels ise **DM Paylaşım Tetikleyicisi**, YT Uzun ise **3. dk & 6. dk Pivot** notu
3. **Hibrit Sahne Tablosu:**

| Sahne & Süre | Motor Etiketi | Türkçe Dış Ses / Ekran Yazısı | İngilizce Prompt (Tarz + Safe Zone + FreeVideo Ses Bloğu) | Kaynak Etiketi |
| :--- | :---: | :--- | :--- | :--- |
| `S01 \| 00:00–00:05` | `[FREEVIDEO-T2VA]` | *(Hook cümlesi)* | `[Shot 1] ... + [Sabit Prompt Kodu] + center-framed, safe zone composition. overall_soundscape: ...` | `Kaynak: ...` |
| `S02 \| 00:05–00:10` | `[QWEN-IMG + I2VA]` | *(Ama / Bu Yüzden devam)* | *(Anchor kare referanslı hareket promptu)* | `Kaynak: ...` |
| `S03 \| 00:10–00:15` | `[REMOTION / ARŞİV]` | *(Kanıt / Harita / UI)* | *(Pixabay / NASA / MapLibre 3D veya belge vurgusu)* | `Kaynak: ...` |
