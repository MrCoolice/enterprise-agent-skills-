
# YouTube AI Video Prompt & Physics Architecture Templates

Bu beceri (skill); LobsterLead ve AIÜrünler metodolojilerini, Gece Lore ve YouTube video essay / shorts üretim süreçlerimize entegre eden **fizik kurallarına duyarlı modüler video prompt motorudur.**

Yapay zeka video modelleri (Wan 2.2, Kling, Luma, Runway vb.) gerçek dünya mantığını kendi kendine kuramaz. "Kahve dök" dendiğinde kapalı çaydanlıktan sıvı fışkırtması veya "silahı bırak" dendiğinde silahın havada asılı kalması **modelin değil, prompttaki fiziksel geometri ve durum (state) eksikliğinin sonucudur.**

---

## 1. Promptların Çuvallama Nedenleri ve Fiziksel Çözüm Kuralları

1. **Açıklık ve Ağız Kuralı (Aperture & State Rule):**
   - *Hata:* Promptta sadece "sürahi" veya "çay potu" denirse, görsel modeli kapaklı/kapalı bir demlik çizer; video modeli ise sıvıyı o kapalı porselenin içinden geçirir.
   - *Kural:* Sıvı akacaksa nesne promptta **"açık ağızlı, kapaksız sürahi / geniş dökme oluğu (open-top pitcher with wide open spout, no lid, visible open mouth)"** olarak netleştirilmelidir.
2. **Yerçekimi ve Zemin Denge Kuralı (Center of Mass & Collision):**
   - *Hata:* "Silah yere düşer" demek yetmez; model silahı dik saplayabilir.
   - *Kural:* Eylemin son fiziksel durumu prompta yazılmalıdır: *"Silah metal ızgaraya çarpar, seker ve tamamen yan yatarak hareketsiz kalır (hits grating, bounces slightly, settles completely flat on its side)"*.
3. **Soyut Sıfat Zehirlenmesi:**
   - "Güzel", "etkileyici", "harika" gibi kelimeler difüzyonun hesaplama gücünü çalar. Bunların yerine somut açılar ve milimetreler kullanılır: *"45 derece eğilme", "sabit 24 fps stop-motion ritmi", "35mm lens"*.

---

## 2. Standart 5 Katmanlı YouTube Video Prompt Formülü

Her video promptu bu 5 katmandan oluşmak zorundadır:

$$\text{Prompt} = [\text{Özne ve Fiziksel Durumu}] + [\text{Fiziksel Eylem ve Mekanik Kısıt}] + [\text{Zamanlama ve Hız}] + [\text{Kamera ve Lens}] + [\text{Işık, Doku ve Kısıtlamalar}]$$

---

## 3. Doğrulanmış YouTube Şablon Kütüphanesi

### ŞABLON 1: Minyatür & Stop-Motion El Yapımı Tek Plan (Sıvı & Nesne Döngüsü)
*Kullanım:* El yapımı kil, sevimli barista, zanaat animasyonları, rahatlatıcı masal videoları.

```text
[SURE] saniyelik el yapımı stop motion tek plan video oluştur.
Özgün minyatür kil [KARAKTER/TİLKİ], üzerinde [ÖNLÜK_RENGİ] kumaş önlükle rustik minyatür ahşap tezgahın arkasında dursun.
Fiziksel Durum: Karakterin elindeki seramik sürahi KAPAKSIZDIR, AĞZI TAMAMEN AÇIKTIR ve geniş bir dökme ağzına sahiptir.
Tek Hareket: Karakter açık ağızlı sürahiyi 45 derece eğerek içindeki koyu kahveyi seramik fincanın içine döker; sıvı sadece açık ağızdan yerçekimiyle fincana akar, katı yüzeyden geçmez. Ardından sürahiyi yavaşça kaldırıp tezgaha dik konumda bırakır.
Zamanlama: 0-2 sn bekleme ve hazırlık, 2-5 sn dökme eylemi, 5-8 sn sürahiyi tezgaha geri koyma ve durulma.
Kamera: Tamamen sabit kilitli tripod kamera; sarsıntı, zum veya açı değişimi yok.
Işık & Doku: Üstten sarkan sıcak bakır sarkıt lambalar, yumuşak sıcak ambiyans, kil üzerinde belirgin parmak izleri ve ahşap dokusu.
Kısıtlamalar: Ağız hareketi veya konuşma ekleme. Karakterin kulakları, gözleri ve fincan kulpu kareler arasında anatomik olarak sabit kalsın. Çıktı oranı: [ORAN].
```

**Wan 2.2 / ComfyUI İngilizce Çevirisi:**
```text
Handcrafted stop-motion claymation, locked-off static camera, [SURE] seconds single take. Miniature clay [KARAKTER] wearing [ONLUK] apron behind a rustic wooden counter. Holding an open-top ceramic pitcher with a wide open pouring spout and NO LID. The character gently tilts the open pitcher at 45 degrees, dark coffee streams smoothly from the open spout into the small ceramic cup obeying gravity, no liquid through solid surfaces, then carefully returns the pitcher upright on the counter. Warm copper pendant lamps, tactile clay fingerprints, subtle stop-motion 12fps cadence, zero mouth movement, rigid counter and cup, clean composition, 4k.
```

---

### ŞABLON 2: Üç Sahnede Karakter ve Nesne Devamlılığı (Continuity Protocol)
*Kullanım:* Bölümlü anlatılar, Gece Lore sahneleri, çok adımlı hikayeler.

```text
Birbirine bağlanan 3 kısa AI video planı için devamlılık dosyası:
Karakter: [KARAKTER_ADI]
Sabit Kalacaklar: Göz rengi, yüz kemik yapısı, sakal biçimi, kostüm zırh plakaları, sol koldaki yama.
Değişebilecekler: Karakterin elindeki nesne, yüz ifadesi (şaşkınlık/kararlılık), çevre ışığı.

Plan 1 (Giriş - [SURE] sn): Karakter [MEKAN]'da [BAŞLANGIÇ_EYLEMİ] yapar. Kamera [AÇI].
Plan 2 (Kırılma - [SURE] sn): Karakter aniden [OLAY]'ı fark eder. Elindeki nesneyi [FİZİKSEL_EYLEM - örn: yere bırakır ve nesne tamamen düz yatar].
Plan 3 (Tepki/Sonuç - [SURE] sn): Kamera yüze yakın plana girer; karakter [MİMİK/BAKIŞ] ile [SON_EYLEM]'i tamamlar. Ekran kararır.
```

---

### ŞABLON 3: Atmosferik Sinematik Açılış & Doğa / B-Roll (Gece Lore Ekolü)
*Kullanım:* Belgesel girişi, tarihi gizemler, bilimkurgu ve terk edilmiş mekanlar.

```text
[SURE] saniyelik sinematik tek plan video oluştur.
Mekan: [MEKAN_TANIMI - örn: Yağmurdan yeni çıkmış terk edilmiş Tarsonis sanayi iskelesi / Sisli Karadeniz yaylası].
Ön Plan: [ÖN_PLAN_NESNESİ - örn: Islak metal ızgara zemin, su birikintisi yansımaları].
Kamera Hareketi: Yere yakın (low-angle) başlangıçtan çok yavaşça ileri kayarak (slow dolly-forward) hafifçe yükselsin. Ani hızlanma veya dönme yok.
Zamanlama: İlk 3 saniye ön plandaki [NESNE] ve su damlaları net; 3-6 saniye ufuktaki yapılar kademeli açılsın; finalde geniş mekan kompozisyonu otursun.
Işık & Atmosfer: Soğuk mavi çelik tonları (#1A2B3C), havadaki yoğun yağmur sisi, uzaktaki soluk amber ışık huzmeleri.
Kısıtlamalar: İnsan kalabalığı, yazı, logo, hızlı kesme veya eriyen binalar ekleme.
```

---

### ŞABLON 4: Karakter Odaklı Absürt / Tepki Planı (Mikro Evren & Antropomorfik)
*Kullanım:* YouTube Shorts, TikTok viral videolar, şaşıran hayvan/böcek kurguları.

```text
Özgün [KARAKTER - örn: kravatlı küçük kurgusal hamam böceği / fötr şapkalı baykuş] referansından kısa bir tepki planı oluştur.
Mekan: [MİNYATÜR_MEKAN]. Beklenmedik Nesne: [ÖNÜNE_DÜŞEN_NESNE].
Eylem ve Zamanlama:
- 0-2 sn: Karakter nesneye bakar, hareketsizce inceler.
- 2-4 sn: Kısa bir an duraksar, gözleri büyür, antenleri/kulakları hafifçe dikleşir (şaşkınlık).
- 4-6 sn: Şaşkınlıkla doğrudan kameraya tek ve net bir bakış atar.
Kamera: Sabit göz hizası mikro makro lens, yumuşak alan derinliği.
Kısıtlamalar: Canavara dönüşme, ağız açılması, konuşma balonu veya sarsıntı ekleme. Karakterin ana referanstaki gövde rengi ve giysisi değişmesin.
```

---

### ŞABLON 5: Kusursuz Döngü (Seamless Loop Manzara / Ambiyans)
*Kullanım:* Lo-Fi müzik arkası, uyku lore videoları, sonsuz akan arka planlar.

```text
[MEKAN] manzarasında [SURE] saniyelik sakin ve kusursuz döngü (seamless loop) videosu oluştur.
Kamera: Kesinlikle sabit tripod.
Hareket: Yalnızca doğal çevresel döngü (yapraklarda hafif rüzgar salınımı, su yüzeyinde mikroskobik dalgalar, bacadan çıkan yavaş duman).
Fizik Kuralı: İlk karedeki su seviyesi ve duman yönü, son kare ile piksel piksel örtüşsün; video başa sardığında atlama hissedilmesin.
Işık: Değişmeyen homojen akşam loşluğu, sabit Kelvin değeri.
```

---

## 4. Negatif Prompt Temizleme Protokolü (Modeli Boğmayan Standart)

Video difüzyon modellerinde (özellikle Wan 2.2 ve Kling) negatif kutusuna onlarca çelişkili kelime yazmak motorun dikkatini dağıtır. Standart negatif kiti sadece şunlardan ibaret olmalıdır:

```text
camera shake, rapid camera motion, morphing objects, extra limbs, liquid passing through solid surfaces, open mouth, talking, speech bubbles, text, watermark, bad anatomy, 3d cgi plastic smooth, blurry frame edges
```

---

## 5. Kamera, Lens ve Sinematik Fizik Sözlüğü (Veo & ai-boost Ekolü)

Promptların sonuna eklenecek optik ve fiziksel kilit kelimeler:

| Amaç / Etki | Zorunlu Kilit Kelimeler (Prompt Enjeksiyonu) |
| :--- | :--- |
| **Portre / Duygu Odaklı** | `85mm prime lens, f/1.4 shallow depth of field, 180-degree shutter angle, subtle natural micro-handheld drift` |
| **Geniş Çevre / Lore Açılış** | `35mm anamorphic lens, horizontal blue flare, deep focus, slow controlled dolly-forward at constant speed` |
| **Minyatür / Makro / Zanaat** | `100mm macro lens, rack focus from foreground cup to background face, tactile surface grain, locked-off static tripod` |
| **Katı Cisim & Eylemsizlik** | `physical inertia, real momentum and air resistance, rigid collision with ground, settling completely flat on surface` |
| **Sıvı & Akışkan Fiziği** | `fluid dynamics, gravity-driven liquid stream strictly exiting from open spout orifice, no fluid clipping through solid boundaries` |

---

## 6. Karakter Duygu ve İfade Matrisi (Claude Animation Base Ekolü)

Yüz yakın planlarında "şaşırdı" veya "kızgın" gibi genel kelimeler yerine aşağıdaki 6 temel biyometrik kas kilidi kullanılır:

1. `EMOTION_VENGEANCE`: `eyes narrowed with cold resolve, clenched jaw muscles, slight flaring nostrils, unwavering intense forward gaze, zero eyebrow twitching` (Soğuk intikam / kararlılık).
2. `EMOTION_SHOCK`: `subtle pupil dilation, eyebrows raised slightly without cartoon distortion, brief head freeze, mouth remains closed, sudden antenna/ear perk` (Mikro şaşkınlık / duraksama).
3. `EMOTION_WONDER`: `soft relaxed eye aperture, gentle upward tilt of chin, ambient light reflection in pupils, calm steady breathing` (Kozmik hayranlık / keşif).
4. `EMOTION_FATIGUE`: `heavy drooping eyelids, subtle tension around temple, slow deliberate head turn, weary stoic expression` (Savaş yorgunluğu).
5. `EMOTION_CUNNING`: `subtle asymmetrical squint, one eyebrow micro-raised, slight knowing smirk without teeth, sharp piercing gaze` (Kurnazlık / planlama).
6. `EMOTION_TACTILE_FOCUS`: `eyes locked onto the working hands, brow slightly furrowed in concentration, steady neck position` (Zanaat / odaklanma).

---

## 7. Ajan Video Reçetesi: 16:9 Master'dan Otomatik 9:16 Shorts/Reels Üretimi

16:9 oranında üretilen master sinematik videoları, YouTube Shorts ve Instagram Reels için kayıpsız dikey formata dönüştüren standart FFmpeg reçetesi:

```bash
# Arka planı 9:16 bulanıklaştırılmış (blurred), ortasında net 16:9 video yer alan dikey montaj
ffmpeg -y -i master_16x9.mp4 -filter_complex "\
[0:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=20:5[bg]; \
[0:v]scale=1080:608:flags=lanczos[fg]; \
[bg][fg]overlay=(W-w)/2:(H-h)/2[vfinal]" \
-map "[vfinal]" -map 0:a? -c:v h264_nvenc -preset p7 -b:v 12M -c:a aac -b:a 192k output_shorts_9x16.mp4
```

---

## 8. Üretim Öncesi 5 Maddelik Kontrol Listesi (Pre-Flight Checklist - Vivideo Ekolü)

Herhangi bir videonun `Çalıştır` (Queue) butonuna basılmadan önce prompt şu 5 soruya karşı taranmak zorundadır:

1. **Geometrik Durum Açık mı?** Modelin yanlış tahmin edebileceği kapalı kapak, katı yüzey gibi belirsizlikler elendi mi? (Örn: kapalı çaydanlık yerine kapaksız açık sürahi).
2. **Kamera ve Hareketi Yönettiniz mi?** Yalnızca görsel görünüm değil; kameranın sabit mi yoksa belirli bir eksende mi hareket ettiği yazıldı mı?
3. **Neyin Kesinlikle Sabit Kalacağı Belirtildi mi?** Karakterin yüz kemikleri, gözleri, kulakları, fincan kulpu veya arka plan binaları donma kuralına bağlandı mı?
4. **Tek Bir Çekim mi Tarif Edildi?** Birden fazla eylem tek bir prompta tıkıştırılmak yerine bağımsız sahne dilimlerine (0-2s, 2-5s, 5-8s) ayrıldı mı?
5. **Tek Değişken İlkesi (Single Variable Testing):** Üretim hatalı çıkarsa tüm promptu silip baştan yazmak yasaktır; sadece hataya sebep olan tek bir değişken (kelime veya açı) değiştirilip tekrar üretilir.

---

## 9. Ajan Takımı ile Uçtan Uca YouTube Kurgu Hattı (Avenox Pipeline Ekolü)

Kanal sahibi yalnızca karar verici ve yaratıcı yönetmendir; teknik işçilik ajan takımlarına delege edilir:

```mermaid
flowchart LR
    A["Kullanıcı Onayı & Referans Görsel"] --> B["Ajan 1: Storyboard & 5 Katmanlı Prompt"]
    B --> C["Ajan 2: Pre-Flight Kontrol & ComfyUI Render"]
    C --> D["Ajan 3: 1080p Lanczos Upscale & SFX Eşleme"]
    D --> E["Ajan 4: 16:9 Master & 9:16 Shorts Derleme"]
```

1. **Ajan 1 (Prompt & Storyboard Mimarı):** Sahneyi 5 katmanlı formülle yazar, nesne durumlarını (açık/kapalı) kilitler.
2. **Ajan 2 (ComfyUI Motoru):** Yerel RTX 4070 üzerinde Wan 2.2 TI2V ile saf video renderını alır.
3. **Ajan 3 (Ses & Montaj Ajanı):** Orijinal SFX / foley sesini senkronize eder, sinematik altyazıyı yakar ve Lanczos ile 1080p'ye yükseltir.
4. **Ajan 4 (Dağıtım Ajanı):** Master videodan anında 9:16 Shorts/Reels versiyonunu türetir ve Nextcloud'da arşivler.

---

## 10. Görsel Sanat Yönetmenliği ve Yönlendirici Soru Protokolü (Interactive Director Protocol)

Kullanıcı genel bir fikir, tema veya evren söylediğinde (Örn: *"RoboCop yapalım"*, *"80'ler animasyon yapalım"*), asistan pasif bir şekilde doğrudan prompt üretmeye **GEÇEMEZ.** Durup stüdyo sanat yönetmeni gibi şu 3 yönlendirici soruyu/seçeneği sunmak zorundadır:

1. **Dönem ve Doku Ekolü (Era DNA):** Evrenin en otantik görsel referansını (tarih, yönetmen ekolü, lens, film stoğu) masaya koyar.
2. **Kamera & Kadraj Tercihi:** Geniş sinematik anamorfik mi, kilitli tripod mu, yoksa dönemine uygun elde taşınan kamera mı?
3. **Mekanik / Geometrik Durum:** Karakterin zırhı, vizörü, elindeki nesnenin kapak/ağız durumu nedir?

---

## 11. Evren ve Dönem Estetik DNA Kataloğu (Master Era & Universe Presets)

Promptlara eklenecek dönem kilit dizilimleri:

| Evren / Dönem | Referans Ekol | Zorunlu Kilit Kelimeler (Prompt Enjeksiyonu) |
| :--- | :--- | :--- |
| **80s Cyber-Dystopia** | Paul Verhoeven, RoboCop (1987), Terminator 1 | `35mm Kodak 5247 film grain, Phil Tippett practical stop-motion hydraulics, CRT green phosphorous scanlines, wet Detroit asphalt, smoky neon rim lighting, 180-degree shutter, industrial steel blue (#1F2937)` |
| **80s Retro Cel Animation** | Akira (1988), Bubblegum Crisis, Toei Cel | `Traditional 2D hand-painted acrylic background, cel-shaded animation, visible ink outlines, neon light bloom flares, 12fps tactile cadence, subtle CRT scanlines, chromatic aberration` |
| **70s Cosmic & Industrial Sci-Fi** | Ridley Scott (Alien 1979), Outland, 2001 | `Panavision C-series anamorphic lenses, horizontal cyan streaks, stark harsh white and deep obsidian shadows, practical miniature model aesthetics, claustrophobic industrial corridors` |
| **90s Dark Fantasy / Grimdark** | Berserk (1997), Dark Souls, Warhammer Fantasy | `Heavy cross-hatching textures, rusted iron and blood red palette (#3F1D1D), medieval parchment vignettes, oppressive chiaroscuro lighting, slow deliberate atmospheric camera drift` |
| **Aardman / Wes Anderson Miniature** | Fantastic Mr. Fox, Wallace & Gromit | `Handcrafted tactile claymation, visible artisan fingerprints, miniature rustic wood grain, warm directional copper pendant lamps, 12fps stepped movement, locked-off static tripod, zero digital smoothing` |
| **90s / 2000s High-Contrast Cyberpunk** | Matrix (1999), Dark City | `Sickly phosphor green tint (#00FF66 shadows), dark wet trenchcoats, high-contrast sodium vapor backlight, slow-motion bullet-time camera arc, clean razor-sharp edge definition` |

---

## 12. Gece Lore 5 Temel Yayın Sütunu Görsel DNA ve Optik Matrisi

Kanalın 5 ana teması için yapay zeka klişelerini engelleyen ve doğrudan konuya kilitlenen standart yönetmenlik kütüphanesi:

### 1. OYUN LORE (Gaming Lore)
- **Soulslike & Dark Fantasy (Elden Ring, Dark Souls):**
  - *Prompt Enjeksiyonu:* `Panavision 35mm anamorphic, heavy chiaroscuro lighting, battle-worn rusted plate armor with physical scratches, ash and embers drifting with air currents, crumbling gothic cathedral ruins, deep burgundy and charcoal (#1A0F0F), 2.39:1 widescreen.`
- **Endüstriyel Askeri Karantina (Half-Life 2, StarCraft, Fallout):**
  - *Prompt Enjeksiyonu:* `Brutalist weathered concrete, rain-slicked industrial metal grating, sodium-vapor flickering yellow emergency light, dense atmospheric rain, steam vents, 180° shutter angle, cold teal and steel-grey (#1E293B).`
- **Biyomekanik & Retro Sualtı (BioShock, System Shock):**
  - *Prompt Enjeksiyonu:* `Raptured underwater Art Deco corridors, brass piping with fluid pressure leaks, neon sign reflections on flooded tile floors, CRT green oscilloscope lines, deep ocean emerald (#064E3B).`

### 2. FİLM LORE (Cinema Lore)
- **70s / 80s Pratik Efekt Ekolü (Alien 1979, Blade Runner, The Thing):**
  - *Prompt Enjeksiyonu:* `35mm Kodak 5247 film grain, Panavision horizontal blue streak flares, dense cigarette smoke and volumetric dust motes, tactile practical set miniature models, zero digital smoothing, deep vignette.`
- **Modern Monolitik Brütalizm (Denis Villeneuve - Dune, Blade Runner 2049):**
  - *Prompt Enjeksiyonu:* `ARRI Alexa 65 large format, massive monolithic stone scale dwarfing human figures, atmospheric heat haze shimmering, brutalist minimal geometry, unified ochre sand palette (#C28535), 70mm IMAX framing.`
- **90s High-Concept Neo-Noir (The Matrix 1999, Dark City):**
  - *Prompt Enjeksiyonu:* `Sickly phosphor green shadow tint (#051A0E), high-contrast rain-soaked city streets, dark wet vinyl trenchcoats, slow controlled dolly-in, sharp razor edge contrast, symmetrical framing.`

### 3. DİZİ LORE (TV Series Lore)
- **Kurumsal Distopya & Klinik Gerilim (Severance, Westworld):**
  - *Prompt Enjeksiyonu:* `Clinical 90-degree framing, Kubrickian one-point perspective, cold fluorescent flicker-free lighting (5600K), sterile pale green carpet, acoustic ceiling tile geometry, oppressive silence, zero clutter.`
- **Kozmik Zaman Döngüsü & Kara Orman (Dark, True Detective S1):**
  - *Prompt Enjeksiyonu:* `16mm gritty film stock, rain-soaked pine needle forest floor, dense mist rolling between dark trunks, yellow rain slicker contrast, wet cave entrance, desaturated cold earth tones (#27272A).`
- **Gotik Hanedan & Kış Soğuğu (House of the Dragon, Game of Thrones):**
  - *Prompt Enjeksiyonu:* `Natural candlelight and flickering brazier exposure, volumetric fireplace smoke, heavy velvet and fur textures, cold winter daylight slicing through narrow stone arrow-slits, medieval realism.`

### 4. ASTRONOMİ LORE (Space & Cosmos Lore)
- **Derin Uzay & Mutlak Boşluk (James Webb, Kara Delikler, Nötron Yıldızları):**
  - *Prompt Enjeksiyonu:* `True vacuum pitch black (#000000), Einstein gravitational lensing ring curving background stars, accretion disk plasma shimmer, subtle redshift glow, cold absolute cosmic silence, hyper-realistic astrophysics.`
- **Kurgusal Megayapılar (Dyson Küresi, O'Neill Silindiri):**
  - *Prompt Enjeksiyonu:* `Colossal megastructure scale, slow rotational inertia, star light peeking through hexagonal panel gaps, micrometeoroid dust glinting, extreme telephoto perspective compression.`
- **Yabancı Egzoplanet Yüzeyleri (Titan, Europa, Ötegezegenler):**
  - *Prompt Enjeksiyonu:* `Liquid methane mirror-smooth lakes, thick orange photochemical nitrogen haze, two distant binary suns on horizon, geometric ice ridges with subsurface blue bioluminescence.`

### 5. KİTAP LORE (Literature & Book Lore)
- **Kozmik Dehşet & Delilik (H.P. Lovecraft, E.A. Poe):**
  - *Prompt Enjeksiyonu:* `Aged yellowed parchment texture, flickering kerosene lantern glow, non-Euclidean architecture angles, sea fog rolling into Victorian oak study, dust motes in warm beam, dark moss green (#14281D).`
- **Felsefi Bilimkurgu (Stanislaw Lem - Solaris, Isaac Asimov - Vakıf):**
  - *Prompt Enjeksiyonu:* `Hypnotic viscous ocean surface forming mathematical geometric shapes, monumental galactic marble archives, slow dignified camera tracking, timeless contemplative lighting, majestic scale.`
- **Yüksek Epik Mitoloji (J.R.R. Tolkien - Silmarillion):**
  - *Prompt Enjeksiyonu:* `Pre-solar starlight illumination, ethereal silver and deep sapphire palette (#1E3A8A), crystalline jewel reflections, distant volcanic smoke of Angband, romantic painterly realism.`

---

## 13. Sistem Dayanıklılığı ve Hata Yönetimi Protokolü (Fallback & Frame Budgeting)

1. **Bulut Kota (HTTP 429) Zarif İntibakı (Graceful Fallback):**
   - Eğer Imagen 3 veya Kling bulut API'si kota aşımı (`HTTP 429 RESOURCE_EXHAUSTED` veya kredi yetersizliği) verirse, süreç durdurulamaz.
   - Ajan beklemeden doğrudan yerel **RTX 4070 ComfyUI Juggernaut-XL v9 (Text-to-Image)** veya **Wan 2.2 TI2V (Image-to-Video)** motoruna otomatik geçiş yapar ve üretimi tamamlar.
2. **Çerçeve Bütçelemesi ve Zaman Esnetmesi (Frame Budgeting):**
   - Wan 2.2 TI2V modeli standart 49 kare (24 fps'de ~2 saniye) üretir.
   - Kullanıcı 5-8 saniyelik "tek plan" istediğinde, ajan tek seferde bu sürenin çıkmayacağını bilir; render sonrası FFmpeg ile:
     - 12 fps taktil stop-motion zaman esnetmesi (`setpts=1.96*PTS`),
     - Eylemin başa dönüş ping-pong kurgusu veya
     - First-and-Last frame interpolasyonunu otomatik uygulayarak tam 8.0 saniyeye tamamlar.
3. **Varlık ve Dizin Disiplini (Asset Directory Hygiene):**
   - Üretilen tüm ham ve işlenmiş videolar `C:\Users\MrCoolice\Nextcloud\.Collectives\GECE LORE YouTube\03_BOLUMLER\_AI_VIDEO_TESTLERI\<PROJE_ADI>\` altında `BOLUM_X_SAHNE_Y_1080P.mp4` formatında arşivlenir.
