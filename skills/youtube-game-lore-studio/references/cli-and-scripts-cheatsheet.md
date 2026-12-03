# ️ Gece Lore Komut ve Script Kullanım Rehberi (CLI Cheatsheet)

Bu rehber, **Gece Lore** stüdyosunun yerel motorlarını (Python scriptleri) adım adım nasıl çalıştıracağını, hangi parametreleri aldığını ve çıktılarını açıklar. Tüm scriptler harici ücretli API gerektirmeden yerel makinede çalışır.

---

##  Hızlı Komut Özeti

| Görev | Script Adı | Temel Komut Örneği |
| :--- | :--- | :--- |
| **1. Konu & Trend Arama** | `trend_topic_scout.py` | `python trend_topic_scout.py "dune" --category film` |
| **2. Giriş Kancası Puanlama** | `hook_scorer.py` | `python hook_scorer.py --hook "Giriş cümleniz..."` |
| **3. Ses Analizi & -14 LUFS** | `audio_engineer_audit.py` | `python audio_engineer_audit.py --input "raw.wav" --output "mastered.wav"` |
| **4. Çekim & SFX Listesi** | `shot_list_generator.py` | `python shot_list_generator.py --script-file "senaryo.md" --out-json "scenes.json"` |
| **5. CapCut 1-Tık Taslak** | `lore_draft_generator.py` | `python lore_draft_generator.py --voice "ses.wav" --bgm "muzik.mp3" --assets-dir "assets/"` |
| **6. Başlık & Kapak Linter**| `title_thumb_linter.py` | `python title_thumb_linter.py --title "Başlık..." --thumb "KAPAK YAZISI"` |

---

## 1. Konu ve Trend Radarı (`trend_topic_scout.py`)
Türkiye'de Google ve YouTube'da insanların gerçekten arattığı soruları ve Gece Lore için 3 video açısını çıkarır.

```bash
# Genel Arama:
python C:\Projects\enterprise-agent-skills\skills\youtube-game-lore-studio\scripts\trend_topic_scout.py "warhammer"

# Kategori Filtreli Aramalar:
python C:\Projects\enterprise-agent-skills\skills\youtube-game-lore-studio\scripts\trend_topic_scout.py "matrix" --category film
python C:\Projects\enterprise-agent-skills\skills\youtube-game-lore-studio\scripts\trend_topic_scout.py "dune" --category kitap
python C:\Projects\enterprise-agent-skills\skills\youtube-game-lore-studio\scripts\trend_topic_scout.py "fallout" --category dizi
python C:\Projects\enterprise-agent-skills\skills\youtube-game-lore-studio\scripts\trend_topic_scout.py "elden ring" --category oyun
```
- **Parametreler:**
  - `topic`: Aranacak evren, karakter veya eser adı.
  - `--category`: `film`, `dizi`, `kitap`, `oyun` (seçilirse o mecraya özel arama kalıplarını tarar).

---

## 2. Giriş Kancası Puanlayıcı (`hook_scorer.py`)
Videonun ilk 15-20 saniyelik giriş metnini 21 YouTube kuralına göre 100 üzerinden puanlar; klişeleri, merak açığını ve kelime sayısını denetler.

```bash
python C:\Projects\enterprise-agent-skills\skills\youtube-game-lore-studio\scripts\hook_scorer.py --hook "Galaksinin en uç köşesinde terk edilen bir hayalet, nasıl tüm evrenin en büyük kabusuna dönüştü? Oysa o sadece kurtarılmayı bekliyordu..."
```
- **Parametreler:**
  - `--hook`: Test edilecek giriş cümlesi (tırnak içinde).
- **Çıktı:** 100 üzerinden puan, klişe tespiti, tehlike/risk kelime analizi ve düzeltme tavsiyeleri.

---

## 3. Ses Mühendisliği & -14 LUFS Mastering (`audio_engineer_audit.py`)
OnePlus telefonla gardıropta kaydedilen ham ses dosyasındaki dip gürültüyü temizler, sıcaklık EQ uygular ve YouTube standardı olan -14.0 LUFS'a eşitler.

```bash
# Sadece Analiz (Kaç LUFS, gürültü var mı?):
python C:\Projects\enterprise-agent-skills\skills\youtube-game-lore-studio\scripts\audio_engineer_audit.py --input "C:\Users\devops-engineer\Downloads\ham_kayit.wav" --audit-only

# Otomatik Temizleme & Broadcast Mastering:
python C:\Projects\enterprise-agent-skills\skills\youtube-game-lore-studio\scripts\audio_engineer_audit.py --input "ham_kayit.wav" --output "mastered_kayit.wav"
```
- **Parametreler:**
  - `--input`: Ham ses dosyası yolu (`.wav` veya `.mp3`).
  - `--output`: Master'lanmış sesin kaydedileceği hedef yol.
  - `--audit-only`: Sesi değiştirmeden sadece desibel, True Peak ve gürültü raporu basar.

---

## 4. Çekim Listesi, AI Görsel Prompt & SFX Motoru (`shot_list_generator.py`)
Yazılan senaryo metnini 45-60 sahnelik zaman damgalı plana böler; her sahneye özel AI (Yerel RTX FLUX/SDXL & Gemini API) görsel promptunu ve SFX ses efektini (rüzgar, meşale çıtırtısı vb.) üretir.

```bash
# Ekrana dökmek için:
python C:\Projects\enterprise-agent-skills\skills\youtube-game-lore-studio\scripts\shot_list_generator.py --script-file "senaryo.md" --topic "Dune Bene Gesserit"

# JSON dosyası olarak kaydetmek için (CapCut otomasyonuna beslemek üzere):
python C:\Projects\enterprise-agent-skills\skills\youtube-game-lore-studio\scripts\shot_list_generator.py --script-file "senaryo.md" --topic "Dune Bene Gesserit" --out-json "scenes.json"
```

---

## 5. CapCut Masaüstü Otomasyonu (`lore_draft_generator.py`)
Ses dosyasını, arka plan müziğini ve toplanan görselleri alarak CapCut Masaüstü'nde anında açılabilen hazır 16:9 proje taslağı üretir.

```bash
python C:\Projects\enterprise-agent-skills\skills\youtube-game-lore-studio\scripts\lore_draft_generator.py --name "Bolum_01" --voice "mastered_kayit.wav" --bgm "dark_ambient.mp3" --assets-dir "C:\Users\devops-engineer\Pictures\GeceLoreAssets"
```
- **Sonuç:** CapCut Masaüstü uygulamasını açtığında proje listenin en üstünde görünür. Tek tıkla açıp videoyu dışa aktarabilirsin.

---

## 6. Başlık ve Thumbnail Linter'ı (`title_thumb_linter.py`)
Videonun başlığı ile kapak resmini birlikte denetler; mobilde kırpılmayı (>60 karakter) ve kapakla başlığın aynı kelimeleri tekrar etmesini önler.

```bash
python C:\Projects\enterprise-agent-skills\skills\youtube-game-lore-studio\scripts\title_thumb_linter.py --title "İnsanlığı Kurtaracağını Sanıyordu... | Kadim Dosya" --thumb "KİMSE KURTULAMADI"
```
- **Çıktı:** 100 üzerinden paket skoru, mobilde kesilme uyarısı ve kelime tekrarı raporu.

---

## 7. Otomatik Ses Kısma / Ducking Mikseri (`audio_ducking_mixer.py`)
Anlatıcı konuştuğunda arka plan ambient müziğini otomatik olarak -24 dB'e çeker; duraklama ve nefes anlarında müziği yumuşakça -16 dB'e yükseltir.
```powershell
python "C:\Projects\enterprise-agent-skills\skills\youtube-game-lore-studio\scripts\audio_ducking_mixer.py" `
  --voice "raw_ses.mp3" `
  --bgm "ambient_rain.mp3" `
  --output "final_master_mix.mp3"
```

---

## 8. Sinematik Harita & Rota Animasyonu (`render_map_route.py`)
Parşömen harita üzerinde iki nokta arasında parlayan rota çizgisi (altın/kırmızı) çizerken kamerayı harita üzerinde sinematik olarak uçurur.
```powershell
& "C:\Program Files\Blender Foundation\Blender 5.3\blender.exe" -b -P "C:\Projects\enterprise-agent-skills\skills\youtube-game-lore-studio\scripts\render_map_route.py" -- `
  --map "harita.jpg" `
  --output "rota_ucusu.mp4" `
  --duration 6 `
  --route-color gold
```

---

## 9. Otomatik B-Roll İndirici (`broll_asset_downloader.py`)
Senaryodaki atmosferik sahne kelimelerini arayarak telifsiz Pexels / Kamu Malı 4K videoları klasöre çeker.
```powershell
python "C:\Projects\enterprise-agent-skills\skills\youtube-game-lore-studio\scripts\broll_asset_downloader.py" `
  --query "desert storm sand dune" `
  --count 3 `
  --output-dir "assets/broll"
```

---

## 10. Ses-Görsel Zaman Senkronizasyon Motoru (`sync_timeline_engine.py`)
Kaydedilen gerçek ses dosyasının süresini (`ffprobe` ile milisaniyesine kadar) ölçer; toplanan görsel ve videoların ekranda kalma sürelerini bu ses dalgasına birebir eşitler. Ses bittiğinde videonun ve görsellerin de kusursuz bir şekilde bitmesini sağlar (Sıfır kayma / Sıfır boşluk).
```powershell
python "C:\Projects\enterprise-agent-skills\skills\youtube-game-lore-studio\scripts\sync_timeline_engine.py" `
  --voice "mastered_ses.mp3" `
  --scenes-json "scenes.json" `
  --assets-dir "assets/" `
  --out-synced "synced_scenes.json"
```

---

## 11. Çoklu Türkçe TTS Seslendirme Motoru (`tts_narrator_engine.py`)
3 farklı seslendirme motorunu (Yerel RTX 4070 Chatterbox Multilingual `tr`, Google Gemini 3.8 Flash TTS ve Microsoft Edge Neural TTS) tek arayüzde çalıştırır ve `--master` bayrağıyla doğrudan `-14.0 LUFS / -1.5 dBTP` Gece Lore yayın standardında ses çıkarır.
```powershell
# 1) Yerel RTX 4070 Chatterbox Multilingual (MIT Lisansli, %100 Ucretsiz & Sinirsiz):
& "C:\Projects\tts-engine-venv\Scripts\python.exe" "C:\Projects\enterprise-agent-skills\skills\youtube-game-lore-studio\scripts\tts_narrator_engine.py" `
  --engine chatterbox --script "SENARYO.md" --output "mastered_ses.mp3" --master

# 2) Google Gemini 3.8 Flash TTS (Charon / Enceladus / Kore):
& "C:\Projects\tts-engine-venv\Scripts\python.exe" "C:\Projects\enterprise-agent-skills\skills\youtube-game-lore-studio\scripts\tts_narrator_engine.py" `
  --engine gemini --voice Charon --script "SENARYO.md" --output "mastered_ses.mp3" --master

# 3) Microsoft Edge Neural TTS (Aninda & Sifir Maliyet):
& "C:\Projects\tts-engine-venv\Scripts\python.exe" "C:\Projects\enterprise-agent-skills\skills\youtube-game-lore-studio\scripts\tts_narrator_engine.py" `
  --engine edge --voice male --script "SENARYO.md" --output "mastered_ses.mp3" --master
```
