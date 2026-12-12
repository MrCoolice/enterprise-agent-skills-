---
name: blender-asset-cinema
description: Photorealistic 3D animation and cinema pipeline in Blender 5.3 (RTX 4070 OptiX) using Blender MCP assets (Poly Haven HDRI/PBR, Sketchfab, generate_3d), AgX color management, and mandatory live look visual QA. Prohibits primitive-cube modeling.
---

# Blender Asset & Cinema Pipeline (Blender 5.3 + RTX 4070 OptiX)

Bu skill, Blender 5.3 ve RTX 4070 (12GB VRAM, OptiX RTX Denoising) üzerinde sıfırdan ilkel geometriler (primitive cube/sphere) ile uydurma modelleme yapmayı **kesinlikle yasaklar**; bunun yerine gerçek dünya varlıklarını (Poly Haven HDRI/PBR, Sketchfab, generate_3d) kullanarak fotogerçekçi sinematik 3D animasyon ve render pipeline'ı uygular.

## 1. Kesin Kurallar ve Yasaklar
- **KESİN YASAK:** Sahnelerde bina, araç, insan, sunucu veya şehir nesnelerini sıfırdan `primitive_cube_add` ile ilkel bloklar halinde modellemek.
- **ZORUNLU ASSET KULLANIMI:** Kurulumdaki `blender` MCP'sinin `search_assets` / `import_asset` (Poly Haven CC0 HDRI + PBR material + modeller, Sketchfab GLB/FBX) veya `generate_3d` / `generate_gaussian_world` araçları ile gerçek yüksek detaylı asset'ler sahneye aktarılacaktır.

## 2. Render & Görsel Standartlar
- **Color Management:** `AgX` (`AgX - Medium High Contrast`) renk yönetimi zorunludur. Standart sRGB / Filmic kullanılmaz.
- **Cycles OptiX:** RTX 4070 donanım hızlandırmalı OptiX denoiser etkinleştirilir.
- **Işık ve Atmosfer:** 3-nokta sinematik ışıklandırma + Poly Haven HDRI çevre ışığı + Hacimsel sis (`Principled Volume` world shader) + Kamera Depth-of-Field (f/2.0 – f/2.8 diyafram) + Bezier veya organik elde tutulan kamera sarsıntısı (`handheld camera drift`).

## 3. Zorunlu QA (Kalite Kontrol) Kapısı
- Final render tuşuna basılmadan önce her sahnede `look` aracı veya düşük sample viewport çıktısı alınarak **Vision** ile görsel denetim yapılır.
- Uçan nesne, ters yüzey normali (`flipped normals`), patlak/karanlık pozlama veya yapay "oyuncak" hissi tespit edilirse render kesinlikle başlatılmaz, düzeltilir.
