---
name: audio-mastering-engineer
description: "Autonomous audio mastering engineer for vocal recordings, detects issues, provides coaching, and applies broadcast mastering."
---

# 🎙️ Audio Mastering Engineer (Otonom Stüdyo Ses Mühendisi)

Bu beceri; telefon (OnePlus, iPhone vb.) veya masaüstü mikrofonuyla kaydedilen ham vokal ses dosyalarını **baş ses mühendisi (Chief Mastering Engineer)** titizliğiyle denetler, akustik hataları tespit eder ve broadcast yayın standardına (-14 LUFS, Warmth EQ, De-noise) dönüştürür.

---

## 🎧 1. Üç Kademeli Akustik Denetim Protokolü

Kullanıcı bir ses dosyası (`.m4a`, `.mp3`, `.wav`) getirdiğinde motor şu 3 karardan birini verir:

1. 🔴 **REDDET (Baştan Kaydet):**
   - **Ses Çatlaması (Clipping > -0.3 dBFS):** Mikrofona doğrudan üflenmiş veya aşırı bağırılmış.
   - **Oda Yankısı (Reverb):** Boş ve çıplak duvarlı odada kaydedilmiş.
   - *Mühendis Talimatı:* Gardırobun içine doğru konuş veya yorgan altına geç; telefonu çenene 45 derece çaprazda tut.
2. 🟡 **ŞARTLI KABUL (Cerrahi Düzeltme):**
   - Ton ve nefes harika, ancak belirli bir saniyede kelime yutulmuş veya ani ses düşüşü var.
   - *Mühendis Talimatı:* Kullanıcıya tüm kaydı değil, yalnızca problemli 5-10 saniyelik cümleyi tekrar okutur.
3. 🟢 **ONAY (Doğrudan Master İşlemine):**
   - Sinyal temiz, akustik kuru ve dinamik aralık dengeli. Otomatik DSP mastering zincirine aktarılır.

---

## 🎚️ 2. Yayın Standardı Mastering Zinciri (DSP Chain)

Onaylanan veya şartlı kabul edilen sesler şu profesyonel radyo/belgesel filtrelerinden geçer:
- **75 Hz High-pass Filter:** Masa titremesi, klima ve zemin uğultusunu keser.
- **Spectral Noise Gate (`afftdn`):** Dip hışırtısını ve arka plan statik sesini yok eder.
- **Parametrik Sıcaklık EQ:**
  - `+2.5 dB @ 130 Hz:` Radyocu göğüs rezonansı ve sıcaklık.
  - `-2.0 dB @ 400 Hz:` Kutu/teneke ve çamur sesini temizler.
  - `+1.5 dB @ 3.5 kHz:` Fısıltı netliği ve anlaşılabilirlik.
- **Opto/VCA Dinamik Kompresör:** Fısıltı ile vurgulu cümleler arasındaki ses farkını dengeler.
- **EBU R128 Normalizasyonu:** `-14 LUFS` ve `-1.5 dBTP` YouTube yayın standardına kilitler.

---

## 💻 3. Komut Satırı Kullanımı

```powershell
# Ham mikrofon/telefon kaydini masterlama:
"C:\Users\MrCoolice\AppData\Local\Programs\Python\Python312\python.exe" "c:\Users\MrCoolice\Nextcloud\.Collectives\GolGeSiber Data Center\.agents\skills\audio-mastering-engineer\scripts\audio_mastering_engine.py" "C:\Projects\test_voices\kayit.m4a" --master

# 5-Vites Sinematik Audio Drama TTS + Mastering (v2):
"C:\Projects\tts-engine-venv\Scripts\python.exe" "C:\Projects\enterprise-agent-skills\skills\youtube-game-lore-studio\scripts\tts_narrator_engine.py" --engine gemini --voice Charon --director-json "director_plan.json" --cache-dir "beats_cache" --output "mastered_ses.mp3" --master
```

---

## 🎭 4. Sinematik Ses Yönetmeni (v2) — Audio Drama & TTS Ruh Katma Protokolü

`audio-drama-voice-studio` ve `ai-audiobook-narration` prensiplerini ekstra skill şişirmesi yaratmadan doğrudan bu beceriye ve `tts_narrator_engine.py` v2 motoruna gömen kalıcı üretim standardı:

1. **Zorunlu Ön Dinleme (Audition) Kapısı:** 15–20 dakikalık tam bölüm seslendirilmeden önce mutlaka 8–45 saniyelik dinamik tempo/telaffuz demosu alınır ve kullanıcı onayı olmadan tam üretime geçilmez.
2. **Karakter Cast Sheet & Cinsiyete Uygun Seslendirme (Kural 11):** Ana anlatıcı tek sabit kanal sesinde kalır; senaryodaki kadın replikleri kadın sesiyle (`Aoede`/`Leda`), karanlık/hayalet replikleri ayrı karanlık erkek sesiyle (`Fenrir` + `effect: "phantom"` hafif yankı) ayrıştırılır. Tüm sayılar TTS öncesi Türkçe yazıya normalize edilir (`50 -> elli`).
3. **5-Vites Dinamik Ritim Haritası (Kural 12 — Anti-Monotoni):** Uzun bölüm asla tek tonda okutulmaz. Her paragraf `--director-json` içinde şu 5 vitesten birine atanır ve numaralandırılmış önbellekli klipler (`beat_001...wav`) halinde işlenir (tek replik revizyonu & kaldığı yerden devam):
   - `V1_HOOK` (%15): Yakın mikrofon, kısık merak girişi (`0,55–0,65 sn` durak).
   - `V2_FLOW` (%45 — Ana Omurga): Canlı, doğal, sohbetçi belgesel akışı (`0,30–0,35 sn` durak).
   - `V3_TENSION` (%20): Hızlanan tempo, keskin fiil vurgusu (`0,25 sn` durak).
   - `V4_FEMALE` / `V4_PHANTOM` (%10): Karakter replikleri (`0,65–0,85 sn` durak).
   - `V5_CLIMAX` (%10): Sadece 2–3 büyük duygusal kırılmada yavaşlayan derin vurgu (`0,90–1,00 sn` durak).
4. **Dijital Sterillik Kırıcı Sinema Mastering'i (AI TTS İçin):**
   - `75 Hz HPF` + Sıcaklık EQ (`+2.5 dB @ 130 Hz`, `-2.0 dB @ 400 Hz`, `+1.5 dB @ 3.5 kHz`)
   - Yumuşak De-Esser (`-1.8 dB @ 6.8 kHz`) + `16 kHz` broadcast üst yuvarlama
   - Sıcak dinamik kompresör (`ratio 2.4:1`) + dijital sessizliği kıran **`-52 dB` mikro oda tonu (Room Tone)**
   - EBU R128 `-14.0 LUFS / -1.5 dBTP` final normalizasyon.
5. **ZORUNLU Gemini TTS `9.9 kHz` Çınlama (Vocoder Ringing) Koruması:**
   - `gemini-2.5-flash-preview-tts` uzun metin boşluklarında `9.85–10.05 kHz` aralığında `-20 dBFS` tiz çınlama (`tiy`) bırakabilir.
   - Gemini TTS kullanılan her anlatımda ses kanalına mutlaka **`bandreject=f=9900:t=h:w=1400` + `lowpass=f=8000:poles=2`** uygulandıktan **SONRA** `agate` (noise gate) uygulanmalı ve final çıktı `showspectrumpic` (log frekans) ile gözle doğrulanmalıdır.
