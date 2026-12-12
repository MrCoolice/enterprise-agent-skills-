---
name: instagram-analytics-auditor
description: Official Meta Instagram Graph API ($0, zero ban risk) multi-account analytics auditor for @golgesiber, @gecelore, and @dalamanairportsuites. Pulls Reels skip rate, avg watch time, views, reach, DM shares, saves, audience demographics, and generates strategic Markdown reports to Nextcloud.
---

# Instagram Analytics Auditor (Meta Graph API Motoru)

Bu beceri, GölgeSiber ekosistemindeki tüm profesyonel Instagram hesaplarını (`@golgesiber`, `@gecelore`, `@dalamanairportsuites` vb.) **resmî Meta Instagram Graph API** üzerinden ücretsiz ve sıfır ban riskiyle analiz eder.

## 1. Dosya Yolları & Güvenlik
- **Motor Scripti:** `C:\Projects\social-autopilot\instagram_analytics_auditor.py`
- **Gizli Kasa (Nextcloud DIŞI):**
  - `C:\Projects\social-autopilot\secrets\instagram.env` (`META_APP_ID`, `META_APP_SECRET`, 60 günlük `META_ACCESS_TOKEN`, `META_GRAPH_VERSION=v27.0`)
  - `C:\Projects\social-autopilot\secrets\instagram_permanent_tokens.json` (**3 hesap için `Expires: NEVER` süresiz Page Access Token'ları** — motor öncelikli olarak buradan okur)
- **Rapor Çıktı Klasörü (Nextcloud):** `c:\Users\MrCoolice\Nextcloud\.Collectives\GolGeSiber Data Center\09-Sosyal_Medya_ve_Icerik\Instagram_Analiz_Raporlari\`
- **Güvenlik Kuralı:** `META_ACCESS_TOKEN`, `META_APP_SECRET` ve `instagram_permanent_tokens.json` asla Nextcloud'a, git'e veya sohbet çıktısına yazdırılmaz.

## 2. Çalıştırma Komutları

### A. Süresiz (`Expires: NEVER`) Page Token'larını Yenileme (Sadece Facebook şifresi değişirse gerekir)
```powershell
C:\Users\MrCoolice\AppData\Local\Programs\Python\Python312\python.exe C:\Projects\social-autopilot\instagram_analytics_auditor.py --make-permanent
```

### B. Tüm Bağlı Hesaplar İçin Full Analiz Raporu Üretme
```powershell
C:\Users\MrCoolice\AppData\Local\Programs\Python\Python312\python.exe C:\Projects\social-autopilot\instagram_analytics_auditor.py --limit 25
```

### C. Tek Hesap veya Sadece Bağlı Hesapları Listeleme
```powershell
C:\Users\MrCoolice\AppData\Local\Programs\Python\Python312\python.exe C:\Projects\social-autopilot\instagram_analytics_auditor.py --discover
```

## 3. Çekilen Metrikler & Algoritma Kıstasları
- **Reels Kanca & Tutma:** `reels_skip_rate` *(hedef < %45)*, `ig_reels_avg_watch_time` *(ms → sn)*, `ig_reels_video_view_total_time`, `views` *(tekrar izlenme dahil)*, `Views/Reach` *(Tekrar İzlenme Çarpanı)*.
- **Viralite (Instagram 2026 Ana Sinyalleri):** `shares` *(DM Paylaşım Oranı = Shares / Reach, hedef > %1.5)*, `saved` *(Kaydetme Oranı = Saved / Reach, hedef > %2.0)*, `reach`, `likes`, `comments`, `total_interactions`.
- **Hesap Geneli (Son 28 Gün):** `reach`, `views`, `accounts_engaged`, `profile_views`, `follows_and_unfollows` ve takipçi demografisi *(ülke/şehir/yaş-cinsiyet)*.

## 4. Çıktı Standardı
Her denetimde Nextcloud'a `Instagram_Full_Analiz_YYYY-MM-DD.md` dosyası yazılır:
1. Hesaplar arası özet kıyaslama tablosu (Takipçi, 28g Erişim, Ort. İzlenme, DM Paylaşım %, Kaydetme %)
2. Her hesap için En İyi 5 & En Zayıf 5 gönderi/Reels tablosu
3. Kanca (`skip rate`), DM paylaşımı ve yayın saati bazlı somut aksiyon önerileri
