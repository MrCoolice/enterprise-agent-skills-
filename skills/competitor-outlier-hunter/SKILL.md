---
name: competitor-outlier-hunter
description: Zero-cost ($0) YouTube competitor outlier detector using yt-dlp (no API quota burned). Scans target competitor channels for @golgesiber and @gecelore, calculates each channel's own median views, flags 2.5x-10x overperforming outlier videos, extracts title length and hook patterns, and saves reports to Nextcloud.
---

# Competitor Outlier Hunter ($0 Rakip Patlama Avcısı)

Bu beceri, `@golgesiber` (siber güvenlik / tech belgesel) ve `@gecelore` (kozmik uyku / mitoloji / tarih) için rakip YouTube kanallarını **sıfır API kotası (`yt-dlp`)** ile tarar ve her kanalın kendi normal (medyan) izlenmesinin **2.5x–10x+ üstüne çıkmış "Outlier"** videolarını tespit eder.

## Neden Medyan Çarpanı (`Views / Median`)?
- 500K aboneli bir kanalda 200K izlenme normaldir (`1.0x`), ama 50K aboneli bir kanalda 250K izlenme **`5.0x` Outlier**'dır — yani konu, başlık ve kapak kancası algoritmayı kırmış demektir.

## Çalıştırma Komutları
```powershell
# Siber Güvenlik & Belgesel rakipleri (@golgesiber)
C:\Users\MrCoolice\AppData\Local\Programs\Python\Python312\python.exe C:\Projects\social-autopilot\competitor_outlier_hunter.py --niche golgesiber

# Kozmik / Bilim / Tarih / Mitoloji rakipleri (@gecelore)
C:\Users\MrCoolice\AppData\Local\Programs\Python\Python312\python.exe C:\Projects\social-autopilot\competitor_outlier_hunter.py --niche gecelore

# Her iki nişi birden tara + özel rakip ekle
C:\Users\MrCoolice\AppData\Local\Programs\Python\Python312\python.exe C:\Projects\social-autopilot\competitor_outlier_hunter.py --niche all --limit 25 --min-score 2.0
```

## Çıktı Konumu
- Nextcloud Raporu: `c:\Users\MrCoolice\Nextcloud\.Collectives\GolGeSiber Data Center\09-Sosyal_Medya_ve_Icerik\Rakip_Outlier_Raporlari\Outlier_Raporu_<niche>_YYYY-MM-DD.md`
- Ham JSON (Nextcloud DIŞI): `C:\Projects\GolgeStudio_Work\Outlier_Research\outliers_<niche>_YYYY-MM-DD.json`

## Kullanım Kuralı
- Her yeni uzun video veya Shorts planlamadan önce (sıfır-tekrar taramasıyla birlikte) bu rapordaki **Outlier (>= 2.5x)** başlık yapılarını ve konu boşluklarını incele; birebir kopyalama değil, Türkçe kitleye özgün "Neden?" açısıyla uyarla.
