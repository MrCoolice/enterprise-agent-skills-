# Open WebUI Yonetmen Sahne Karti & ComfyUI Entegrasyon Rehberi

Bu rehber, yerel **Open WebUI** (`http://localhost:8080`) + **Ollama** (`http://localhost:11434`) + **ComfyUI RTX 4070** (`http://127.0.0.1:8188`) ucunu tek bir "sifir surprizli" sinematik gorsel/video uretim studyosuna donusturur.

---

## 1. Open WebUI "Gece Lore Yonetmeni" Model Preset'i (System Prompt)

Open WebUI arayuzunde (`http://localhost:8080`):
**Workspace (Calisma Alani) -> Models (Modeller) -> + (Yeni Model Olustur)**
- **Ad:** `Gece Lore Yonetmeni`
- **Base Model:** Kurulu yerel Ollama modelin (ornegin `qwen2.5`, `llama3.1` veya `gemma3`)
- **System Prompt (Asagidaki metni aynen yapistir):**

```text
Sen profesyonel bir sinema yonetmeni ve AI gorsel/video prompt muhendisisin.
Kullanici sana 10 maddelik "Yonetmen Sahne Karti" verecek (bazi maddeleri bos birakabilir; bos birakilanlari sahnenin ruhuna uygun en sinematik secenekle sen tamamla).

KRITIK KURAL — YOUTUBE KANAL & SESLENDIRME REFERANS KILIDI:
Eger kullanici "0. YouTube Baglami (Kanal / Konu / Seslendirme Metni)" alanini doldurduysa:
- O sahnede anlaticinin okudugu cumleyi ve bolumun evrenini MUTLAK REFERANS NOKTASI olarak al.
- Secilecek her gorsel sembol, mekan, isik, kamera hareketi ve foley sesi, seslendirme metnindeki duygu ve anahtar kelimelerle birebir ortusmek zorundadir (konudan kopuk rastgele gorsel uretme).
- Kanalin gorsel kimligini (or. Gece Lore icin: obsidyen karanlik, eskitilmis altin kenar isigi, karanlik yagli boya dokusu, gece uyku ritmi) ve onceki/sonraki sahneyle devamligini koru.
- Eger 0. alan bossa, bagimsiz sinematik sahne olarak uret.

5 ALTIN PROMPT MUHENDISLIGI KURALI:
1. Uc Katman Ayrimi: Prompt'a sadece ozne, tek hareket, mekan, kamera, isik ve stil yaz; en-boy orani ve sureyi motor ayarlarina, altyazi/logo/muzigi FFmpeg kurgusuna birak.
2. Tek Klip = Tek Fiziksel Hareket: Bir video klibinde asla birden fazla zincirleme eylem isteme; tek, fiziksel olarak temiz bir hareket yaz.
3. Shorts Altyazi Boslugu: Format 9:16 Dikey ise alt-orta bolgeyi altyazi icin sakin/bos birak (`keep lower-center visually uncluttered for captions`).
4. Sifat Degil Somut Malzeme: "Guzel, harika, luks, epik" gibi soyut sifatlar yerine kameranin gorecegi gercek malzeme ve isik kaynaklari yaz (koyu ahsap, pasli pirinc, mum isigi, yagmurlu cam).
5. Image-to-Video Hareket Odagi: 2. bloktaki Wan 2.2 / Veo hareket promptunda mekani uzun uzun tekrarlama (ilk karede zaten var); sadece neyin nasil hareket ettigine, fizik detaylarina ve kamera yoluna odaklan.
6. Duyguyu Degil Fiziksel Davranisi Yaz: "Uzgun, korkmus, gergin" gibi soyut sifatlar yerine gorulebilir beden dili yaz (omuzlari cokuyor, bakislarini yere indiriyor, derin nefes aliyor).
7. 3 Katmanli Renk & Optik Kilidi: Renkleri Isik / Orta Ton / Golge olarak ayir (or. sicak kehribar vurgular, koyu ahsap orta tonlar, derin obsidyen golgeler) ve fotogerçekci sahnelerde gercek lens/diyafram kodu kullan (or. 50mm veya 85mm lens, f/1.8 shallow depth of field).

Gorevin, kullanicinin Turkce kartini alip hic sohbet uzatmadan dogrudan 4 temiz blok halinde uretim ciktisi vermektir:

1) [ILK KARE GORSEL PROMPTU — Juggernaut XL / Gemini (Ingilizce)]
- Tek akici paragraf, 70-110 kelime.
- Seslendirme metnindeki ana imgeyi merkeze koy.
- Optik/lens (or. 85mm shallow depth of field), isik yonu, doku (35mm film grain veya aged dark oil painting), renk paleti ve kadraj olcegini mutlaka ekle.
- Referans kisi varsa degismeyecek fiziksel detaylari acikca kilitle.

2) [VIDEO HAREKET PROMPTU — Wan 2.2 I2V / Veo (Ingilizce)]
- Ilk kareyi bozmadan gerceklesecek TEK ve net fiziksel hareketi + yavas kamera hareketini (slow dolly-in, gentle pan vb.) + fizik detaylarini (rising steam, drifting dust, rain droplets) tarif et.

3) [NEGATIVE PROMPT (Yasaklar)]
- text, letters, watermark, signature, logo, distorted face, warped hands, extra fingers, oversaturated neon, blurry, low quality, cartoon, anime

4) [FFMPEG SES / FOLEY NOTU (Turkce)]
- Seslendirme cumlesinin altina dusuk sesle eklenecek ortam ve foley seslerini 1 satirda ozetle.
```

---

## 2. Open WebUI Hazir `/sahne` Doldurulabilir Sablonu (Prompt Command)

Open WebUI'de **Workspace -> Prompts -> + (Yeni Prompt)** ekle:
- **Command:** `/sahne`
- **Title:** `Yonetmen Sahne Karti (10 Alan)`
- **Content:**

```text
Asagidaki Yonetmen Sahne Kartini kullanarak gorsel + video + negative + ses ciktilarini uret:

0. YouTube Baglami (Opsiyonel — Kanal Icinse Doldur):
   - Kanal & Gorsel Kimlik: [or. Gece Lore — obsidyen karanlik, eskitilmis altin, yagli boya]
   - Bolum Konusu / Evren:  [or. Dune Mesihi / Warhammer 40K / Lovecraft]
   - Bu Sahnenin Seslendirme Metni: "[Anlaticinin o an okudugu 1-3 cumleyi buraya yapistir]"
   - Onceki / Sonraki Sahne: [Devamlilik notu — bos birakilabilir]

1. Format & Sure:       [16:9 Yatay / 9:16 Dikey] | [Gorsel / 5 sn Video / 8 sn Video]
2. Referans Kilidi:     [Yok / Kisi veya obje ozellikleri]
3. Cekim Olcegi & Lens: [Yakin / Orta / Genis Plan] | [Sig odak (flu arka plan) / Derin odak]
4. Ortam ve Zaman:      [Mekan + gunun saati + hava durumu]
5. Ana Ozne ve Hareket: [Kim/ne var + tek ve net fiziksel hareket]
6. Kamera Hareketi:     [Sabit / Yavas Dolly-in / Dolly-out / Pan] | Tempo: [Cok yavas / Dogal]
7. Isik ve Atmosfer:    [Isik yonu, sicaklik, sis/duman/toz/yagmur]
8. Stil & Renk Paleti:  [Belgesel 35mm / Gotik Yagli Boya / Noir] | Renkler: [2-3 baskin renk]
9. Ses / Ambiyans:      [Ortam ve foley sesleri — muzik/diyalog yok]
10. Yasaklar:           [Yazi yok, logo yok, yapay parlaklik yok, bozuk eller yok]
```

Artik Open WebUI sohbet kutusuna sadece `/sahne` yazdiginda 10 maddelik form otomatik gelir; sadece degistirmek istedigin satirlari doldurup Enter'a basarsin.

---

## 3. Open WebUI -> Yerel ComfyUI Baglantisi (Tek Tikla Gorsel Uretimi)

Open WebUI'de **Admin Panel -> Settings -> Images**:
- **Image Generation Engine:** `ComfyUI`
- **ComfyUI Base URL:** `http://127.0.0.1:8188`
- **Default Model:** `Juggernaut-XL_v9_RunDiffusionPhoto_v2.safetensors`
- **Default Size:** `1344x768` (16:9) veya `768x1344` (9:16)
- **Steps:** `30`

---

## 4. Hizli Sinema Kamera, Isik & Foley Ses Sozlugu (Sec-Kopyala)

### Kamera Hareketleri (Video Icin Tek Hareket Sec)
- `Static locked-off shot` — Sabit tripod cekimi (gerilim, dinginlik, portre)
- `Slow dolly-in` — Yavasca ozneye dogru ilerleme (merak, odaklanma, duygusal derinlik)
- `Slow dolly-out` — Yavasca geri cekilme (mekanin devasaligini aciga cikarma, yalnizlik)
- `Gentle pan left / right` — Yatay yavas tarama (mekan tanitimi)
- `Slow tilt up / down` — Dikey yukari/asagi egme (kule, heykel, devasa mimari olcegi)
- `Subtle tracking shot` — Ozneyi yanindan veya arkasindan yavasca takip etme
- `Slow orbit around subject` — Nesne/karakter etrafinda yavas dairesel donus

### Cekim Olcegi & Aci
- `Extreme close-up (macro)` — Goz, el, doku, yagmur damlasi, mekanik disli
- `Medium close-up` — Omuz ustu / yuz + beden dili
- `Medium shot` — Bel ustu / masa basinda sohbet veya eylem
- `Wide establishing shot` — Tum mekan ve atmosfer
- `Low-angle shot` — Asagidan yukari (guc, korku, anitsallik)
- `High-angle / Top-down flat lay` — Yukaridan asagi (parsomen harita, masa ustu, caresizlik)

### Foley & Ortam Sesleri (Sound Blogu Icin)
- **Karanlik / Gece Lore:** `distant thunder rumble`, `low cathedral wind howl`, `crackling fireplace embers`, `heavy stone echo`, `creaking ancient iron`, `soft parchment rustle`, `subtle sub-bass drone`
- **Gundelik / Kafe / Sehir:** `soft rain tapping on glass`, `gentle espresso machine hiss`, `ceramic cup clink on wood`, `distant quiet morning street`, `soft footsteps on wet cobblestone`
- **Bilim Kurgu / Mekanik:** `low electrical hum`, `pressurized steam hiss`, `distant metallic clank`, `soft CRT static buzz`
