# FreeVideo Referans Görselli (I2VA) Prompt Şablonu

Kaynak fikir: generateprompt.net video prompt örnekleri (`[Reference Image Applied]` + Konu/Çekim/Kamera/Işık yapısı). FreeVideo (MiniMax H3) için uyarlandı: görsel referans `--first` ile verilir, prompt görselin NE olduğunu tekrar etmez; yalnızca **hareketi, kamerayı, sesi** anlatır.

## Altın Kural
1. Görsel kimliği (karakter, kıyafet, mekân, stil) **görsel taşır**. Promptta tekrar tarif etme, sadece `the subject from the first frame` de.
2. Prompt = `[Shot N]` zaman blokları + `overall_soundscape:` + `non_diegetic_music:`.
3. Tek klipte tek ana eylem, tek kamera hareketi. 5-8 sn ideal.
4. Tarz kodu (`style-library-23.md`) görseli üretirken kullanılır; videoda stil tekrarı gerekmez, yalnızca `same style as first frame` yazılır.
5. Sonda her zaman: `no text, no subtitles, no watermarks, no logos`.

## Şablon (kopyala-doldur)

```text
[Shot 1] {KAMERA: slow push-in | tracking | orbit | handheld} on the subject from the first frame, {TEK EYLEM, fiziksel son durumuyla}. {ORTAM HAREKETİ: yağmur, sis, kıvılcım}. Same style, lighting and character as the first frame; no change in outfit or proportions.
[Shot 2] At 00:{SS}.000, {İKİNCİ HAREKET veya kamera değişimi}. {GÖRSEL VURGU}.
[Shot 3] At 00:{SS}.000, {KAPANIŞ: ilk kareyle uyumlu duruş / loop noktası}. No text, no subtitles, no watermarks, no logos.

overall_soundscape: {ortam sesi, foley, mesafe, yoğunluk}.

non_diegetic_music: {tür, tempo, duygu; kısa ve sade}.
```

## Dolu Örnek (Kil Stop-Motion, 5 sn, 9:16)
Görsel: `pilot_anchor.png` (kil bekçi + fener, ıslak kaldırım).

```text
[Shot 1] Slow push-in on the subject from the first frame, the clay watchman lifts his lantern a few centimeters and the warm light sweeps across the wet cobblestones. Fine rain falls steadily. Same style, lighting and character as the first frame; no change in outfit or proportions. Authentic 12fps stop-motion cadence.
[Shot 2] At 00:03.000, the lantern flame flickers once, the watchman turns his head slightly toward the camera and holds still.
[Shot 3] At 00:04.500, the camera settles, lantern lowered back to the starting height so the last frame matches the first frame. No text, no subtitles, no watermarks, no logos.

overall_soundscape: Soft rain on stone, faint clay creaks, a distant low town bell, quiet and close.

non_diegetic_music: Gentle music box with a slow pulse, warm and slightly eerie.
```

## CLI
```powershell
python freevideo_engine.py --mode image --preset reels --prompt "<TARZ kodu + sahne>" --output C:\Projects\GolgeStudio_Work\FreeVideo_Outputs\anchor.png
python freevideo_engine.py --mode video --preset reels --seconds 5 --first C:\Projects\GolgeStudio_Work\FreeVideo_Outputs\anchor.png --prompt-file prompt.txt
```
Ardışık klipler için ikinci klibi `--first` ile ilk klibin son karesi veya `--continue-from` ile uzat.
