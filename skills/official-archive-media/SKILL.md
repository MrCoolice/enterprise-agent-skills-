---
name: official-archive-media
description: Verified official archive and real-camera media hunter for documentaries and viral Shorts. Sources Public Domain (DOJ, FBI, CISA, NASA, ESA), Wikimedia Commons (CC0/CC-BY), and 4K Pexels/Pixabay/Mixkit footage, then animates stills via local RTX 4070 Wan 2.2 Image-to-Video or 2.5D parallax with mandatory Vision QA.
---

# Official Archive & Real-Camera Media Hunter

Bu skill, belgeseller ve viral Shorts projeleri için doğrulanmış resmi devlet/kurum arşivlerini, telifsiz gerçek kamera görüntülerini toplamak ve bunları yerel RTX 4070 üzerinde hareketlendirerek telifsiz yayın güvenliği sağlamak üzere tasarlanmıştır.

## 1. Kaynak Öncelik Sıralaması
1. **Resmi Kamu / Devlet Arşivleri (Public Domain):** `justice.gov`, `fbi.gov`, `cisa.gov`, `nasa.gov`, `esawebb.org` (CC-BY 4.0).
2. **Wikimedia Commons API:** Lisans doğrulamalı CC0 / Public Domain / CC-BY (Açıklama dosyalarında zorunlu atıf kaydı ile).
3. **Pexels / Pixabay / Mixkit:** 4K gerçek kamera videoları (en boy oranı zorunlu eşleşmesi: 16:9 yatay, 9:16 dikey veya temiz crop).
4. **Yerel RTX 4070 FreeVideo (ComfyUI `127.0.0.1:8188`) / Wan 2.2 TI2V / Juggernaut-XL:** Referans destekli yapay zeka görsel üretimi ve canlandırması (`.agents/skills/ai-video-generation/scripts/freevideo_engine.py --first <kare.png>` ile dahili sesli/sessiz I2V veya İlk-Son kare geçişi).

## 2. Lisans & Telif Kalkanı (`SOURCES_LICENSE.json`)
- İndirilen her medya dosyasının yanına anında bir `SOURCES_LICENSE.json` kaydedilir (Kaynak URL, lisans türü, yazar/kurum bilgisi, atıf metni). YouTube Content ID itirazlarında kanıt 10 saniyede hazırdır.

## 3. Canlandırma Kuralı
- Hiçbir sabit arşiv fotoğrafı düz/statik slayt olarak konulmaz.
- Ya yerel **Wan 2.2 Image-to-Video** ile organik kamera/atmosfer hareketine dönüştürülür ya da Remotion içinde 2.5D katmanlı parallax + kamera tilt + film grain + fosforlu işaretleme ile hareketli hale getirilir.

## 4. Zorunlu Vision QA (Görsel Kalite Denetimi)
- İndirilen veya üretilen her medya karesi `contact-sheet` formatında toplanıp **Vision (Gemini Flash)** ile incelenir.
- Filigranlı, dikey/yatay oran hatası barındıran, düşük çözünürlüklü veya klişe ucuz stok görseller anında elenir.

## 5. 2026 Saniye-Saniye Retention & FreeVideo Hibrit Kuralına Göre Zorunlu Minimum Klip & Görsel Kotaları
- **YouTube Shorts / Instagram Reels (`25–38 sn`, her `2.0–2.5 sn` kesme):**
  - Toplam **en az `10–12` dinamik görsel kesme**.
  - **İlk `3–5 sn` Hook** + orta bölümde **`3–4` adet yerel RTX 4070 `FreeVideo` (`freevideo_engine.py --mode video`) Hero klibi** + en az **`5–7` farklı telifsiz HD/4K gerçek kamera video klibi** (aynı klip arka arkaya tekrar etmez) + **`4–5` canlı Remotion Spring UI / belge / sayaç katmanı**.
- **Uzun YouTube Belgeseli (`8–15 dk`, `%25 Hero / %25 Konsept / %50 Kanıt` hibrit oranı, her `60–90 sn` görsel mod değişimi):**
  - Toplam **en az `75–90` görsel plan/kesme**.
  - En az **`25–35` farklı telifsiz HD/4K gerçek kamera video klibi** + **`8–12` resmi Public Domain / Wikimedia kanıt görseli** + **`8–12` yerel RTX 4070 `FreeVideo` (`5–8 sn`) / `Wan 2.2` Hero klibi** (İlk 30–40 sn Halo + 3./6. dk Pivot + doruklar) + **`6–8` hareketli Remotion 3D harita / grafik / fosforlu belge sahnesi**.

## 6. Telifsiz & Sıfır Content ID Riskli Video / Arşiv Siteleri Veritabanı (2026)
| Platform | Çözünürlük | Lisans & YouTube Güvenliği | Otomasyon / API | En İyi Kullanım |
| :--- | :---: | :--- | :---: | :--- |
| **Pixabay Video** (`pixabay.com`) | **4K** | Pixabay License (Ticari + YouTube ücretsiz, atıf gerekmez) | **Varsayılan Ücretsiz REST API** (`PIXABAY_API_KEY`, `C:\Projects\social-autopilot\.env`) | Timelapse, animasyonlu soyut B-Roll, doğa, sanayi, tarih/atmosfer |
| **Pexels Video** (`pexels.com`) | **4K** | Pexels License (Ticari + YouTube ücretsiz, atıf gerekmez) | Yeni API key alımı şu an duraklatılmış (*paused*); otomatik 4K çekimde `PIXABAY_API_KEY` (`C:\Projects\social-autopilot\.env`) + Mixkit + Coverr + Wikimedia + NASA/ESA/DOJ/FBI kullanılır | Genel B-Roll, 9:16 dikey, ofis, şehir, teknoloji, drone |
| **Mixkit** (`mixkit.co`) | **1080p / 4K** | Mixkit Free Stock License (Ticari + YouTube ücretsiz, atıfsız) | Direkt HD/1080p indirme (API anahtarı gerekmez) | Sinematik koyu sahneler, liman, veri merkezi, şehir |
| **Coverr** (`coverr.co`) | **4K** | Coverr Free License (Ticari + YouTube ücretsiz, atıfsız) | Direkt indirme | Estetik sinematik arka planlar ve ofis/teknoloji |
| **NASA Image & Video Library** (`images-api.nasa.gov`) | **4K** | **Public Domain** (US Gov — %100 telifsiz) | **Ücretsiz REST API** (anahtarsız) | **Gece Lore** uzay/gezegen/roket/Dünya görüntüleri |
| **ESA / James Webb** (`esawebb.org` / `esahubble.org`) | **4K** | **CC BY 4.0** *(Açıklamada zorunlu atıf + link)* | Direkt indirme | **Gece Lore** derin uzay & teleskop çekimleri |
| **Wikimedia Commons** (`commons.wikimedia.org`) | **HD / 4K** | **Public Domain / CC0 / CC-BY** *(lisans filtreli)* | **Ücretsiz MediaWiki API** | Gerçek tarihi arşiv fotoğrafları, malware ekranları, gemi/tesis |
| **US DOJ / FBI / CISA** (`justice.gov`, `fbi.gov`, `cisa.gov`) | **PDF / HD** | **Public Domain** (US Federal Gov) | Direkt indirme | Siber güvenlik belgeseli iddianame, poster ve resmi rapor kanıtı |
| **Internet Archive** (`archive.org`) | **SD / HD** | **Public Domain / CC0** *(Prelinger & Gov koleksiyonları)* | Metadata API | Tarihi bilgisayar/soğuk savaş/eski haber arşiv görüntüleri |
| **Openverse API** (`api.openverse.org/v1/`) | **HD / Audio** | **CC0 1.0 / Public Domain (PDM)** *(WordPress Vakfı)* | **Ücretsiz REST API** (anahtarsız — `scripts/openverse_media_fetcher.py`) | Telifsiz CC0 Freesound SFX, ambient ses ve NASA/Wikimedia/Smithsonian görseller + otomatik Kural 11 atıf JSON'u |

*(Önemli Güvenlik Notu: Pexels/Pixabay kliplerinde arka planda belirgin marka logosu veya telifli müzik içeren ses kanalı olmamasına dikkat et; tüm B-Roll videoları Remotion'da daima `muted` kullanılır.)*
