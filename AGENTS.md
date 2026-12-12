<!-- BEGIN:universal-agent-rules -->
# 🛡️ GölgeSiber Kurumsal Ajan Direktifleri ve Çalışma Standardı

Bu proje ve altındaki tüm sohbet pencereleri aşağıdaki evrensel standartlara bağlıdır:

1. **Dil Standardı:** Kullanıcı aksini istemedikçe HER ZAMAN akıcı, teknik açıdan yetkin ve doğal Türkçe kullan. Yapay zeka kalıplarından arındırılmış konuş.
2. **Yerel Ortam ve Doğrulama:**
   - Python 3.12: `C:\Users\MrCoolice\AppData\Local\Programs\Python\Python312\python.exe`
   - Node.js & npm: `C:\Program Files\nodejs\node.exe`
   - Blender 5.3: `C:\Program Files\Blender Foundation\Blender 5.3\blender.exe`
   - GPU / VRAM: NVIDIA GeForce RTX 4070 (12 GB VRAM, Ada Lovelace, Compute Cap 8.9)
   - Yerel AI Servisleri: Ollama (`11434` — `qwen3-vl:8b` [Vision+Tools], `deepseek-r1:14b`, `qwen2.5-coder:14b`; **otomatik başlatma KAPALI / İsteğe Bağlı On-Demand** — FreeVideo RAM/VRAM hızını korumak için arka planda çalışmaz, `OLLAMA_KEEP_ALIVE=1m`; ajan ihtiyaç duyduğunda `Start-Process ollama -ArgumentList "serve" -WindowStyle Hidden` ile açar, işi bitince `Stop-Process -Name "*ollama*" -Force` ile kapatır), Antigravity Gateway (`51001`), **FreeVideo / ComfyUI (`http://127.0.0.1:8188` — `MiniMax H3 Video+Audio`, `Qwen-Image-2.1-Turbo`, `ACE-Step 1.5 XL Turbo`, köprü: `.agents/skills/ai-video-generation/scripts/freevideo_engine.py`)**
   - Masaüstü Kurgu & Araştırma: OpenFilm (`C:\Program Files\OpenFilm\OpenFilm.exe` → `C:\Projects\GolgeStudio_Work`), Agent-Reach `1.6.1` (`agent-reach` CLI — YouTube, Web/Exa, GitHub)
3. **Kör Kodlama Yapma:** Kod yazdıktan sonra projeyi derle veya lint testini çalıştır; hata olmadığından emin olmadan işi bitirme.
4. **Hafıza & Mimari:** Kalıcı mimari haritası `ARCHITECTURE.md` dosyasındadır. Değişiklik yaptığında tarihi güncelle.
5. **Akıllı Model Seçimi, Proaktif Yönlendirme ve Görev Hiyerarşisi:**
   - **Proaktif Model Yönlendirme Zorunluluğu:** Ajan sohbet penceresindeki model seçiciyi kendi başına değiştiremez; bu yüzden **her yeni iş fazına geçmeden önce** kullanıcıya 1 satırla hangi modele geçmesinin en akıllıca ve ekonomik olacağını açıkça öner (`"Sıradaki adım için model seçiciden [X] modeline geçebilirsin"`). Pro/Claude kotasını rutin işlerde asla boşa yakma.
   - **Görev → Model Matrisi:**
     - **Senaryo, SEO, Başlık, Planlama, Araştırma:** **NVIDIA NIM (`DeepSeek / Llama-70B / Qwen`, Gateway `51001`)** *(yoksa **Gemini Flash / `flash_lite`**)* — Pro kotası `$0` gider; yerel 14B'den çok daha zeki ve doğal Türkçe üretir.
     - **Python Scripti, FFmpeg, ComfyUI Otomasyonu, YouTube Sync:** **NVIDIA NIM (`DeepSeek / Qwen-Coder`)** *(tool takılırsa **Gemini Flash**)* — rutin otomasyon kodu için Pro yakma.
     - **Kapak / Keyframe Görsel İnceleme & OpenFilm Yerel Kurgu (Vision):** **Gemini Flash** (bulut QA) veya **OpenFilm + Yerel Ollama `qwen3-vl:8b` (`$0`, Vision+Tools)** — görseli okuyup kalite hatası yakalamak ve yerel timeline kurgusu için Pro kotası yakma.
     - **Görsel / Video / Müzik Render Üretimi (`TİER GPU`):** **Yerel RTX 4070 (`FreeVideo MiniMax H3 + Qwen-Image-2.1 + ACE-Step 1.5` + `ComfyUI Juggernaut-XL / FLUX.1 Kontext` + `Wan 2.2` + `Blender OptiX` + `FFmpeg NVENC`)** — chat modeli ne olursa olsun render yerel GPU'da `$0` döner.
     - **Kritik Mimari, Zor Bug, Güvenlik / Vergi-Muhasebe (`TİER S`):** **Gemini Pro / Claude** — sadece gerçekten kritik karar, karmaşık mimari, Next.js/OPNsense/ZFS/güvenlik/vergi hesabında aç.
     - **Yerel Ollama (`qwen2.5-coder:14b` / `deepseek-r1:14b`):** Sadece arka plan toplu işleri (JSON, basit çeviri, offline/gizli veri tarama, basit bash/müzik analizi); yaratıcı Türkçe belgesel senaryosu için kullanma.
6. **İçerik Üretim Kuralları (Kural 6, 8–13 → `golgesiber-content-rules` skill):** YouTube / Shorts / Reels / Story / senaryo / video / seslendirme / kapak / yayın planlama işlerinde başlamadan önce **mutlaka** `.agents/skills/golgesiber-content-rules/SKILL.md` okunur. Özet: sıfır-tekrar taraması, Türkiye prime time saatleri, `38–52 kr` başlık + `25–38 sn` Infinite Loop, Gemini Flash TTS / Chatterbox (`edge-tts` yasak) + `-14 LUFS`, fact-check + `Kaynak:` etiketi, tekdüzelik önleyen stil matrisi, FreeVideo `%25/%25/%50` hibrit hattı, Meta `yuv420p` kodlama kilidi.
7. **Nextcloud SSD TBW & Bant Genişliği Koruması (Yerel Stüdyo + Hafif Bulut Vitrin):**
   - Ham üretim dosyaları (Pixabay/Mixkit B-Roll klipleri, ara TTS `.wav` parçaları, `04_SES`, `hero_keyframes`, `hero_wan22`, Remotion ara render dosyaları ve YouTube'a yüklenen büyük `16:9` master `.mp4` dosyaları) **kesinlikle Nextcloud dışındaki yerel `C:\Projects\GolgeStudio_Work\<Kanal>\<Bolum>\` klasörüne** yazılır.
   - Nextcloud (`09-Sosyal_Medya_ve_Icerik\` ve `_YAYIN_KUYRUGU\`) içinde yalnızca hafif vitrin tutulur: Senaryo/SEO/Kaynakça `.md` dosyaları, `SOURCES_LICENSE.json`, kapaklar (`.jpg`), ve telefon/Instagram için gereken `15–40 MB`'lık dikey Short/Reels paketleri. Uzun `16:9` belgeseller `post.json` içinde `source_video_path` ile yerel `C:\Projects\GolgeStudio_Work\...` yolunu gösterir.
8. **İsteğe Bağlı (On-Demand) MCP Sunucuları (`mcp-ondemand-ops` skill):** Token tasarrufu için `elevenlabs`, `reddit`, `prompts-chat`, `google-stitch` (`mcp_config.json` yedeği: `.agents/_archive_skills/2026-12-12/mcp_ondemand_backup.json`) ve `semrush_mcp` (Plugin) varsayılan olarak **KAPALI** tutulur. İlgili görev geldiğinde ajan `mcp-ondemand-ops` skill'ini izleyerek sadece gereken sunucuyu geçici açar, iş bitince geri kapatır.
<!-- END:universal-agent-rules -->
