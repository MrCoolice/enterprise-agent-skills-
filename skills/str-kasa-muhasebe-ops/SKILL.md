---
name: str-kasa-muhasebe-ops
description: "Handles STR partnership accounting, cashier ledger, profit-share math, Turkish tourism tax, and e-Arsiv invoice parsing."
---

# 📊 STR Kasa, Muhasebe, Vergi & Ortaklık (%25 Ulaş / %75 Orçun) Mühendislik Becerisi

Bu beceri; **Dalaman Airport Suites (`dalaman-airport-suites` — `CT 116`, Belge No: `48-12785`)** için ortaklık muhasebesini (`%25 Ulaş` / `%75 Orçun`), cepten ödenen fatura mahsuplarını (`paid_by`), Türkiye turizm vergi/dekont ayrıştırmasını (`pypdf`), dönemsel (`Ay + Yıl`) finansal raporlamayı ve **Excel (`Sayfa1`/`Sayfa2`) ⟷ SQLite (`accounting_transactions`) ⟷ Google Sheets (`gsheets`)** mutabakatını standartlaştırır.

> **Kapsam Sınırı:** Bu beceri **gelir-gider muhasebesi, ortaklık hakediş/mahsup hesabı, PDF fatura/dekont okuma, vergi sınıflandırması ve Excel/Google Sheets finansal raporlama** içindir. Gecelik oda fiyatlama ve OTA komisyon paritesi için `str-revenue-listing-master`, WhatsApp bot gateway için `whatsapp-bot-gateway-ops`, kaynak kod güvenlik denetimi için `code-security-audit` kullanılır.

---

## 🤝 1. Ortaklık & Hakediş Matematiği (`%25 Ulaş` / `%75 Orçun` — Altın Kural)

Resmi Excel mutabakat tablosu (`Sayfa1!B68:E68` ve `Sayfa2!A1:F5`) ile birebir uyumlu matematiksel formüller:

### A. Temel İşletme Kârı (`%100`)
$$\text{Net Kâr} = \text{Toplam Brüt Gelir} - \text{Toplam İşletme Gideri}$$
- **Önemli Kural:** İster ortak kasadan (`paid_by = 'kasa'`), ister Ulaş'ın cebinden (`paid_by = 'ulas'`) ödenmiş olsun, daireye ait **tüm gerçek işletme giderleri** (Vergi, Temizlik, Aidat, Elektrik, Vodafone İnternet, Demirbaş) önce `Toplam İşletme Gideri` içinde toplanır ve `Net Kâr`'dan düşülür.

### B. Ulaş Hakediş & Fatura Mahsup Hesabı (`%25 Ortaklık Payı`)
1. **%25 Brüt Gelir Payı:** $\text{Brüt Gelir Payı}_{\text{Ulaş}} = \text{Toplam Gelir} \times 0.25$
2. **%25 İşletme Gideri Katılımı (Ulaş'ın Ödediği Gider Payı):** $\text{Gider Payı}_{\text{Ulaş}} = \text{Toplam Gider} \times 0.25$
3. **%25 Net Kâr Payı (`Sayfa1!E68`):**
   $$\text{Net Kâr Payı}_{\text{Ulaş}} = (\text{Toplam Gelir} - \text{Toplam Gider}) \times 0.25 = \text{Brüt Gelir Payı}_{\text{Ulaş}} - \text{Gider Payı}_{\text{Ulaş}}$$
4. **Ulaş'ın Cebinden Ödediği Giderlerin `%100` İadesi (`Sayfa2!B5` — `paid_by = 'ulas'`):**
   - Ulaş bir işletme faturasının (ör. Dalaman Vodafone Ev İnterneti `7.777,00 ₺`, `949,00 ₺` vb.) tamamını kendi cebinden ödediğinde:
     - Fatura önce işletme giderine yazıldığı için Ulaş'ın `%25 Net Kâr Payı` otomatik olarak $\text{Fatura} \times 0.25$ kadar azalır (böylece Ulaş kendi `%25` gider payını üstlenmiş olur).
     - Ardından faturanın tamamı (`+%100`) **`Ulaş Cebinden Ödediği Giderler`** olarak Ulaş'ın alacağına eklenir:
   $$\text{Toplam Hak Edilen}_{\text{Ulaş}} = \text{Net Kâr Payı}_{\text{Ulaş}} + \sum \text{Gider}(\text{paid\_by} = \text{'ulas'})$$
   - *(Sağlama: $+\text{Fatura} - 0.25 \times \text{Fatura} = +0.75 \times \text{Fatura}$; yani Ulaş tam olarak ortağın `%75` payı kadar alacaklı olur).*
5. **Ulaş Kalan Bakiye (`Sayfa2!F5`):**
   $$\text{Bakiye}_{\text{Ulaş}} = \text{Toplam Hak Edilen}_{\text{Ulaş}} - \text{Kasadan Alınan}_{\text{Ulaş}} \quad (\text{Örn: } 43.700,00\text{ ₺})$$

### C. Orçun Hakediş & Kasa Hesabı (`%75 Ortaklık Payı`)
1. **%75 Brüt Gelir Payı:** $\text{Toplam Gelir} \times 0.75$
2. **%75 İşletme Gideri Katılımı:** $\text{Toplam Gider} \times 0.75$
3. **%75 Net Kâr Payı:** $\text{Net Kâr} \times 0.75$
4. **Ulaş'ın Cebinden Ödediği Faturalardan Orçun'a Düşen `%75` Pay:** $\sum \text{Gider}(\text{paid\_by} = \text{'ulas'}) \times 0.75$

---

## 🧾 2. Türkiye STR Vergi & e-Arşiv PDF Fatura/Dekont Sınıflandırma Kuralları

`services/accounting.py` (`parse_receipt_pdf`) üzerinde PDF dekont veya e-Arşiv fatura okunurken **öncelik sırası** şöyle olmalıdır:

1. **Tutar Yakalama Önceliği (KDV Matrahı Tuzağını Önleme):**
   - e-Arşiv faturalarında (Vodafone, Aydem vb.) alt kısımda `%20 KDV Uygulanan Toplam Tutar (Matrah)` yer alır. Yanlışlıkla vergisiz matrahı (`730,00 TL`) çekmemek için **her zaman önce**:
     1. `FATURA TUTARI : <tutar> TL`
     2. `Fatura Toplamı <tutar>`
     3. `Miktarı : <tutar> TL`
     4. `Ödenecek Tutar / Toplam : <tutar>`
     sırasıyla aranmalıdır.
2. **Kategori & Ödeyen (`paid_by`) Önceliği (e-Arşiv Vergi Kutusu Tuzağını Önleme):**
   - Her e-Arşiv faturasında `VERGİLER / %20 KDV / %10 ÖİV` tablosu bulunduğu için, **`VERGİ / KDV` kontrolü en son yapılmalıdır**:
     1. **İnternet & Telekom (`VODAFONE`, `İNTERNET`, `TELEKOM`, `SUPERONLINE`):**
        - Kategori: `Faturalar & Abonelik`
        - Ödeyen (`paid_by`): **`ulas`** (`👤 Ulaş Cebinden Ödedi — %100 Mahsup`)
        - Açıklama: `Vodafone Net Ev İnterneti Faturası (Ulaş Ödedi - <FaturaNo>)`
     2. **Elektrik & Su (`AYDEM`, `ADM`, `ELEKTRİK`, `MUSKİ`):**
        - Kategori: `Faturalar & Abonelik` | Ödeyen: `kasa`
     3. **Site / Apartman Aidatı (`AİDAT`, `SİRİUS`, `SİTE YÖNETİMİ`):**
        - Kategori: `Bina Aidatı` | Ödeyen: `kasa`
     4. **Temizlik & Çamaşırhane (`TEMİZLİK`, `ÇAMAŞIR`):**
        - Kategori: `Temizlik & Hizmet` | Ödeyen: `kasa`
     5. **Resmi Vergi Dairesi Tahsilat Dekontları (`VERGİ`, `KDV`, `DAMGA`, `KONAKLAMA V`, `TRZM PY`, `GEÇİCİ GEL V`):**
        - Kategori: `Vergi ve Harçlar` | Ödeyen: `kasa`

---

## 📅 3. Dönemsel (`Ay + Yıl`) Filtreleme & Google Sheets (`gsheets`) Mutabakatı

1. **Yıl + Ay (`period_key = YYYY-MM`) Standardı:**
   - Hiçbir gelir/gider yalnızca `"KASIM"` veya `"HAZİRAN"` olarak yıllar arası birbirine karıştırılmaz; her kayıt `date` (`YYYY-MM-DD`) alanından türetilen **`KASIM 2026`**, **`OCAK 2027`**, **`HAZİRAN 2027`** dönem anahtarıyla (`YYYY-MM`) gruplanır.
2. **Canlı Dönem Özeti & CSV/Google Sheets Dışa Aktarım:**
   - Kullanıcı herhangi bir Yıl, Ay, Tarih Aralığı (`start_date ➔ end_date`), Kategori veya Ödeyen (`ulas` / `kasa`) seçtiğinde hem ekrandaki **Seçili Dönem Özeti** hem de `/api/accounting/export-csv` çıktısı seçili dönemin `%100`, `%25 Ulaş` ve `%75 Orçun` kırılımını üretir.
   - Kullanıcı bir Google Sheets bağlantısı paylaştığında `gsheets` becerisi ile `Sayfa1` (Gelir/Gider) ve `Sayfa2` (Ulaş/Orçun Hakediş & Mahsup) sayfaları formülleri korunarak senkronize edilir.
