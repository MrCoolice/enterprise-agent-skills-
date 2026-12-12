---
name: comic-animation-studio
description: Zero-cost ($0) local RTX 4070 stylized comic/cartoon animation pipeline (FLUX.1 Kontext character lock -> SDXL/Illustrious keyframe -> Wan 2.2 5B 12fps/24fps -> RealESRGAN Anime 4x -> MMAudio SFX -> Gemini Flash TTS).
---

# 🎨 Comic, Spider-Verse & DC Noir Animation Studio (`comic-animation-studio`)

Bu beceri; **12 GB VRAM RTX 4070** üzerinde sıfır bulut kredisiyle (`$0`) **Marvel *Spider-Verse*** (renkli/dinamik `12 fps` adım ritmi) ve **DC Noir** (karanlık Gotham grafik roman) tarzında **karakter tutarlılığı kilitli** kısa animasyon ve fragman üretimi içindir.

---

## 🛠️ 1. Kurulu Yerel Bileşenler (`$0`)

1. **Karakter Kilidi (Zero-Drift):** `ComfyUI-GGUF` (`city96`) + `models\diffusion_models\flux1-kontext-dev-Q4_K_M.gguf` + `clip_l.safetensors` + `t5xxl_fp8_e4m3fn_scaled.safetensors` + `ae.safetensors`
   - Script: `.agents/skills/comic-animation-studio/scripts/flux_kontext_character_lock.py`
2. **Stil & Keyframe Motoru:** `Juggernaut-XL_v9_RunDiffusionPhoto_v2.safetensors` + `Psychedelic_Noir__sdxl.safetensors` (veya opsiyonel *Illustrious XL* + *Spider-Verse PDXL* LoRA)
3. **Hareket Motoru (Wan 2.2 5B veya FreeVideo MiniMax H3 — `$0` Yerel):**
   - **Wan 2.2 5B:** `.agents/skills/youtube-game-lore-studio/scripts/wan22_i2v_direct.py` (`torch.set_grad_enabled(False)` zorunlu + `--negative` içinden `"cartoon, anime"` çıkarılmalıdır!)
   - **FreeVideo (ComfyUI `127.0.0.1:8188` — Video + Dahili Ses/Müzik):** `.agents/skills/ai-video-generation/scripts/freevideo_engine.py` (`--first` ile I2V, `--first --last` ile İlk-Son kare geçişi, `--preset reels` / `youtube`). Karakter kilidi alınmış `FLUX.1 Kontext` karelerini doğrudan hareket + atmosfer sesiyle canlandırmak için ikinci `$0` motor olarak kullanılır.
4. **Çizgi Roman/Anime Keskin 1080p Upscaler:** `models\upscale_models\RealESRGAN_x4plus_anime_6B.pth`
   - Script: `.agents/skills/comic-animation-studio/scripts/upscale_anime_video.py`
5. **Kare-Senkronlu Foley & Dublaj:** `local-foley-music-studio` (`MMAudio`) + `Google Gemini Flash TTS` (`Charon`, `Fenrir`, `Aoede`)

---

## 🎬 2. Zorunlu Üretim Akışı

1. **Character Bible + 1 Referans Kare:** Önce özgün (telifsiz) kahramanın net kıyafet/maske/renk tasarımı kilitlenir.
2. **Çoklu Sahne Pozlama (`flux_kontext_character_lock.py`):** Aynı referans karakter `FLUX.1 Kontext Q4_K_M` (`--steps 20`, `Guidance 2.5–3.5`) ile yeni açılara/aksiyonlara sokulur (**Görsel QA Gate 1** zorunlu).
3. **Sıralı Wan 2.2 Animasyonu:** Her sahne `640x368`, `33–49 kare @ 12fps` (otantik *Spider-Verse* atlamalı hareketi için `12fps`, akıcı sinema için `24fps` + opsiyonel RIFE) olarak **tek tek sırayla** üretilir (12 GB VRAM'de asla iki Wan aynı anda açılmaz!).
4. **Anime/Comic Upscale + Kurgu:** `upscale_anime_video.py` (`RealESRGAN_x4plus_anime_6B.pth`) ile konturlar bozulmadan `1920x1080` NVENC MP4'e çıkarılır; FFmpeg ile `2` karelik magenta/cyan/beyaz comic impact flash kesmeleri eklenir.
5. **Seslendirme & Foley:** `local-foley-music-studio` ile yağmur/şimşek/uçuş SFX'i + gerekirse Gemini Flash TTS diyalogları `-14 LUFS` ile birleştirilir.

---

## ⚠️ 3. Altın Kurallar

- **Doğrudan `torch.set_grad_enabled(False)`:** Her özel ComfyUI Python scriptinde inference-only modu aç; aksi halde 5B/12B modellerde 25+ GB autograd VRAM şişmesi oluşur.
- **Sıfır Telif:** Bilinen marka logo/isimleri (`Spider-Man`, `Batman`) yerine daima özgün kahraman ve amblemler üret.
- **2–3 Saniyelik Hızlı Kesme:** AI video fiziğinin bozulmaması için her aksiyon vuruşunu 2.5–3.5 sn klipler hâlinde kes.
