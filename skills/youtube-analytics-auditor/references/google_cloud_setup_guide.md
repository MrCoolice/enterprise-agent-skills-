# Google Cloud Console YouTube API & Analytics Kurulum Rehberi

Gece Lore kanalının performans analizlerini, izleyici elde tutma (audience retention) grafiklerini ve kitle metriklerini yapay zekaya bağlamak için gereken 3 adımlı resmi kurulum adımları aşağıdadır.

---

## 1. Google Cloud Projesi Oluşturma
1. Tarayıcınızda [Google Cloud Console](https://console.cloud.google.com/) adresine gidin ve YouTube kanalınızın bağlı olduğu Google hesabıyla giriş yapın.
2. Sol üstteki proje seçiciye tıklayıp **"New Project" (Yeni Proje)** butonuna basın.
3. Proje Adı olarak `GeceLore-Studio` yazıp **"Create"** butonuna tıklayın.

---

## 2. Gerekli YouTube API'lerini Etkinleştirme
1. Sol menüden **APIs & Services > Library (Kitaplık)** sekmesine gidin.
2. Arama kutusuna `YouTube Data API v3` yazın, sonuca tıklayıp **"Enable" (Etkinleştir)** butonuna basın.
3. Tekrar kitaplığa dönüp `YouTube Analytics API` yazın, sonuca tıklayıp **"Enable"** butonuna basın.

---

## 3. Kimlik Bilgilerini (Credentials) Oluşturma

İki farklı kullanım senaryosu vardır:

### Senaryo A: Hızlı ve Genel Analiz (Sadece API Key)
* **Kullanım Amacı:** Kendi videolarınızın ve rakip kanalların herkese açık izlenme, beğeni, yorum sayılarını ve etiketlerini çekmek.
* **Nasıl Alınır:**
  1. **APIs & Services > Credentials (Kimlik Bilgileri)** sekmesine gidin.
  2. Üstteki **"+ Create Credentials"** butonuna basıp **"API key"** seçeneğini seçin.
  3. Ekranda çıkan anahtarı kopyalayın (Örn: `YOUR_GOOGLE_API_KEY`).
  4. Bunu `C:\Projects\enterprise-agent-skills\skills\youtube-analytics-auditor\.env` içine `YOUTUBE_API_KEY=YOUR_GOOGLE_API_KEY` olarak kaydedin.

### Senaryo B: Derin YouTube Studio Analitiği (OAuth 2.0 Client ID)
* **Kullanım Amacı:** Kanal sahibi gizli verilerini (CTR / Tıklama Oranı, İzleyici Terk Noktaları / Retention Curves, Shorts Feed Geçiş Oranları) okumak.
* **Nasıl Alınır:**
  1. Önce **OAuth consent screen (OAuth onay ekranı)** sekmesinden Kullanıcı Türünü **External (Harici)** seçip kanal adını girin ve kaydedin.
  2. **Credentials > + Create Credentials > OAuth client ID** seçeneğine tıklayın.
  3. Application type: **Desktop app (Masaüstü uygulaması)** seçin.
  4. Oluşturulduktan sonra açılan pencereden **"Download JSON"** butonuna basarak dosyayı indirin.
  5. İndirilen dosyanın adını `client_secret.json` yaparak `C:\Projects\enterprise-agent-skills\skills\youtube-analytics-auditor\` klasörünün içine bırakın.

---

## 4. Analiz Raporunu Çalıştırma
Kimlik bilgileri yerleştirildiğinde agent şu komutla doğrudan tam denetim raporu üretir:
```bash
python scripts/yt_analytics_engine.py --mode public --report-out "C:\Users\MrCoolice\Nextcloud\.Collectives\GECE LORE YouTube\03_BOLUMLER\HAFTALIK_PERFORMANS_RAPORU.md"
```
Rapor doğrudan Nextcloud klasörünüze kaydedilir.
