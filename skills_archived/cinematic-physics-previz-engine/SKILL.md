---
name: cinematic-physics-previz-engine
description: Blender 3D physics pre-viz, depth maps, ComfyUI InstantID facial locking, and first-to-last frame interpolation.
---

# Cinematic Physics Pre-Viz & Consistent Character Engine

Bu beceri (skill), yapay zeka video üretim modellerinin (Wan 2.2, Kling, Sora, Runway, SDXL vb.) en büyük 3 kronik kusurunu ortadan kaldırmak için tasarlanmış hibrit bir VFX ve animasyon mühendisliği standardıdır:
1. **Fizik Halüsinasyonları (Physics Hallucinations):** Silahların düşmeyip dik kalması, nesnelerin içinden su fışkırması, yerçekimi ve çarpışma eksikliği.
2. **Karakter Kayması (Identity Drift):** Farklı sahnelerde aynı karakter için farklı yüz hatlarının çizilmesi.
3. **Mekansal Anlatım Eksikliği (Spatial Misdirection):** Uzaklaşan araçların asılı kalması veya kompozisyonel ölçek hataları.

---

## 1. Katı Cisim & Akışkan Fiziği (Blender Headless Pre-Viz -> Depth ControlNet)

Difüzyon modelleri piksel olasılık dağılımı ile çizim yapar; Newton mekaniğini hesaplamaz. Katı cisim (tüfek düşüşü, kutu devrilmesi, zemin çarpışması) veya akışkan sıçraması gereken sahnelerde **saf metin promptuyla render alınamaz.**

### Standart İş Akışı
1. **Blender Headless Python (`bpy`) ile 3D Bloklama:**
   - Düşecek nesnenin (örneğin tüfek) ve zeminin kaba geometrisi (primitive mesh) sahneye eklenir.
   - `bpy.ops.rigidbody.object_add()` ile yerçekimi, kütle (2.5 kg) ve esneklik (friction/bounciness) atanır.
   - 24-48 karelik (1-2 saniye) fizik simülasyonu çalıştırılır (`bake_physics`).
2. **Derinlik (Depth) Pass Çıktısı:**
   - Materyal veya ışıklandırmaya gerek yoktur. Yalnızca Z-Depth (veya Mist pass) siyah-beyaz derinlik videosu olarak MP4/PNG sequence olarak kaydedilir.
3. **ComfyUI / Wan 2.2 ControlNet Entegrasyonu:**
   - Üretilen depth videosu `ControlNet (Depth)` düğümüne beslenir.
   - Difüzyon modeli pikselleri serbestçe hayal etmek yerine, Blender'ın hatasız fiziksel hareket eğrisini (trajectory) ve zemin çarpışma açısını boyamak zorunda kalır.
   - **Sonuç:** Tüfek yere çarpar, seker ve fizik kurallarına uygun şekilde yatar.

---

## 2. Biyometrik Yüz Kilitleme (Biometric Identity Lock via InstantID / PuLID)

Metin promptundaki *"handsome 40-year-old male with beard"* tanımı, her üretim tohumunda (seed) ve her farklı modelde farklı bir insan çizer.

### Standart İş Akışı
1. **InsightFace 512-D Biyometrik Vektör:**
   - Kullanıcının onaylı referans fotoğrafı InsightFace modülü ile taranarak göz bebeği mesafesi, burun köprüsü açısı ve çene oranı 512 boyutlu embedding vektörüne dönüştürülür.
2. **ComfyUI InstantID / PuLID Düğümü:**
   - ComfyUI'da KSampler öncesinde `Apply InstantID` veya `PuLID-Flux/SDXL` düğümü modele bağlanır.
   - Ağırlık (Weight) değeri `0.80 - 0.90` aralığında tutulur.
   - İster 50 mm portre, ister yağmur altında diz çökmüş komutan olsun; üretilen tüm karelerin yüz morfolojisi referans fotoğrafla matematiksel olarak %100 örtüşür.

---

## 3. Mekansal Hareket ve Terk Edilme (First-and-Last Frame Interpolation)

Image-to-Video modelleri tek bir durağan kareden kamerayı nereye hareket ettireceğini bilemez; araçları gökyüzünde asılı bırakabilir.

### Standart İş Akışı
1. **Başlangıç Karesi (Frame A):** Tahliye gemisi platformun 15 metre üzerinde, devasa ölçekte, motor alevleri zemini aydınlatırken.
2. **Bitiş Karesi (Frame B):** Tahliye gemisi fırtına bulutlarının arasında küçülmüş bir ışık noktası, platform bomboş, komutan tamamen izole.
3. **Kareler Arası Geçiş (Frame-to-Frame / I2V Transition):**
   - Video motoruna Frame A (ilk kare) ve Frame B (son kare) kilitlenir.
   - Motor iki uç nokta arasındaki hızlanma (acceleration) eğrisini doldurur.
   - **Sonuç:** Geminin kalkıp uzaklaştığı ve komutanı geride bıraktığı tereddütsüz şekilde anlaşılır.

---

## 4. Hızlı Başvuru Şablonu (Blender Headless Rigid Body Betiği)

```python
# scripts/blender_rigid_body_drop.py
import bpy

# Sahneyi temizle
bpy.ops.wm.read_factory_settings(use_empty=True)

# Zemin ekle (Passive Rigid Body)
bpy.ops.mesh.primitive_plane_add(size=20, location=(0, 0, 0))
floor = bpy.context.active_object
bpy.ops.rigidbody.object_add()
floor.rigid_body.type = 'PASSIVE'

# Nesne (Tüfek/Kutu) ekle (Active Rigid Body)
bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0, 0, 3), rotation=(0.4, 0.2, 0.8))
rifle_proxy = bpy.context.active_object
rifle_proxy.scale = (0.2, 1.2, 0.3)
bpy.ops.rigidbody.object_add()
rifle_proxy.rigid_body.type = 'ACTIVE'
rifle_proxy.rigid_body.mass = 4.0

# 48 kare simülasyon ve Depth pass render ayarları
scene = bpy.context.scene
scene.frame_start = 1
scene.frame_end = 48
scene.render.engine = 'BLENDER_EEVEE_NEXT'
scene.view_layers["ViewLayer"].use_pass_z = True
```

---

## 5. Uygulama Kuralları
- **Kural 1:** Çarpışma, devrilme veya fırlatma içeren sahnelerde saf I2V yerine önce Blender depth proxy hazırlanmalıdır.
- **Kural 2:** Aynı karakterin göründüğü 2 veya daha fazla sahnede promptla yüz üretimi yasaktır; InsightFace / InstantID referansı kilitlenmek zorundadır.
- **Kural 3:** Hızlı uzaklaşan veya yaklaşan unsurlarda First-and-Last frame çifti üretilerek aralık doldurulmalıdır.

---

## 6. Civitai LoRA & Stil Modeli Avcısı (`civitai_lora_hunter.py`, `$0`)
- Görsel stil rotasyonu (Kural 12: *2.5D Noir Çizgi Roman*, *Claymation Stop-Motion*, *Kurzgesagt Vektör*, *Sinematik Belgesel*) için RTX 4070 ComfyUI (`Juggernaut-XL_v9_RunDiffusionPhoto_v2.safetensors`) uyumlu SDXL 1.0 LoRA gerektiğinde yerleşik script kullanılır:
  - **Otomatik Stil Sağlama (`--ensure-style`):** `python .agents/skills/cinematic-physics-previz-engine/scripts/civitai_lora_hunter.py --ensure-style <claymation|noir|vector>` (önce yerel `loras` klasörünü kontrol eder, yoksa en popüler SDXL 1.0 LoRA'yı indirir; `--dry-run` ile test edilebilir).
  - **Manuel Arama:** `python .agents/skills/cinematic-physics-previz-engine/scripts/civitai_lora_hunter.py --query "claymation" --base "SDXL 1.0" --type LORA`
  - **İndirme:** `python .agents/skills/cinematic-physics-previz-engine/scripts/civitai_lora_hunter.py --download <versionId>` (varsayılan hedef: `C:\Projects\ComfyUI_Setup\ComfyUI_windows_portable\ComfyUI\models\loras`; giriş gerektiren modeller için `CIVITAI_API_KEY` ortam değişkeni okunur).
