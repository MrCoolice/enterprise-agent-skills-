---
name: local-foley-music-studio
description: Zero-cost ($0) local RTX 4070 video-to-SFX Foley (MMAudio) and copyright-free BGM/broadcast mastering (-14 LUFS) studio for Gece Lore, GolgeSiber, and Spider-Verse / Blender 3D videos.
---

# 🔊 Local Foley & Broadcast Mastering Studio (`local-foley-music-studio`)

Bu beceri; sessiz **Blender 5.3 3D**, **Wan 2.2** veya **Remotion** videolarına kare-senkronlu gerçekçi ses efektleri (Foley / SFX) üretip `-14 LUFS / -1.5 dBTP` yayın standardında miksleyen tam yerel (`$0`) ses stüdyosunu yönetir.

---

## 🛠️ 1. Kurulu Yerel Araçlar (12 GB VRAM RTX 4070)

- **MMAudio Motoru:** `C:\Projects\MMAudio\` (standalone `hkchengrex/MMAudio`, `small_16k` ve `large_44k_v2` uyumlu)
- **Çalışma Ortamı:** `C:\Projects\ComfyUI_Setup\ComfyUI_windows_portable\python_embeded\python.exe`
- **Ana Otomasyon Scripti:** `.agents/skills/local-foley-music-studio/scripts/mmaudio_foley_engine.py`

---

## ⚙️ 2. 12 GB VRAM Koruma Kuralları (Zorunlu)

1. **Sıralı Çalıştırma Kuralı:** Wan 2.2 veya Blender Cycles render aktifken **asla paralel MMAudio çalıştırma**. Video dosyası diske kaydedildikten sonra ayrı fazda çalıştır.
2. **Vision Encoder Çözünürlük Sınırı:** `mmaudio_foley_engine.py`, vision encoder VRAM patlamasını önlemek için giriş videosunu otomatik olarak geçici bir `max-width 640px` kopyaya ölçekler; ses üretildikten sonra sesi **orijinal 1080p/4K MP4'e kayıpsız (`-c:v copy`)** gömer.
3. **Broadcast Mastering & Vision/Audio QA:** Her çıktı mutlaka `loudnorm=I=-14.0:TP=-1.5:LRA=8` ile normalize edilir ve `showspectrumpic` PNG spektrogramıyla doğrulanır.

---

## 🚀 3. Tek Komut Kullanımı

```powershell
& "C:\Projects\ComfyUI_Setup\ComfyUI_windows_portable\python_embeded\python.exe" "c:\Users\MrCoolice\Nextcloud\.Collectives\GolGeSiber Data Center\.agents\skills\local-foley-music-studio\scripts\mmaudio_foley_engine.py" `
  --video "C:\Projects\GolgeStudio_Work\...\video.mp4" `
  --prompt "electric lightning crackle, heavy neon city rain, wind whipping fabric, whoosh" `
  --negative "music, singing, speech, muffled static, clipping" `
  --variant large_44k_v2 `
  --output "C:\Projects\GolgeStudio_Work\...\video_sfx.mp4" `
  --spec-qa "C:\...\spec_qa.png"
```

---

## 🧩 4. Genişleme Yol Haritası (Faz 2)

- **Telifsiz Müzik Katmanı:** İleride `ACE-Step 1.5` (lokal müzik üretimi) eklendiğinde SFX + BGM yan yana (`volume=0.35` ducking ile) aynı mastering zincirine bağlanır.
- **Konuşma + Foley Kombini:** Türkçe anlatım (`Gemini Flash TTS`) varsa, Foley SFX seviyesi anlatım sırasında `-12 dB` bastırılarak net konuşma anlaşılırlığı korunur.
