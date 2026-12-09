---
name: youtube-virality-gate
description: Pre-production 8-gate SHIP/FIX/KILL virality and retention audit combining MrBeast production rules, Paddy Galloway CCN/40-30-20-10, George Blackman But/Therefore + Open Loops, Veritasium Unexpected Familiarity, and local Turkish script_retention_linter.py.
---

# YouTube Virality & Retention Gate (`SHIP / FIX / KILL`)

TTS veya RTX 4070 / Remotion render aşamasına geçmeden önce her YouTube Uzun, Shorts ve Instagram Reels paketini **8 kapıdan** geçiren son kontrol motorudur.

## 1. Sekiz Üretim-Öncesi Kontrol Kapısı
1. **CCN Fit & Alt-Niş Uyumu:** Fikir yalnız sadık aboneye (*Core*) değil ana sayfadaki yabancıya (*New*) da ilk bakışta anlamlı mı; kanalın dar alt-nişine (`@gecelore` uyku/mitoloji, `@golgesiber` gerçek siber olay/gizlilik) oturuyor mu?
2. **Paketleme-Önce (10 Başlık + Karanlık Mod Kapak):** En az 10 başlık elendi mi; Ana Sayfa başlığı `38–52 kr` (max `58 kr`), kapak max `3` kelime, tekrar yok ve koyu fonda parlak rim-light / 1.5 sn sıkı kadraj sağlanmış mı?
3. **0–10 sn Vaat Yankısı & Yasak Selam Yok:** İlk 40 kelimede *"merhaba, hoş geldiniz, abone olun"* yok mu ve başlık+kapaktaki ana obje ilk 4–10 sn içinde sözlü/görsel yankılanıyor mu?
4. **İlk 30–40 sn Halo Etkisi & *Flash-Forward*:** Uzun videoda ilk 30 sn'de final/kriz anından 2–3 sn *Flash-Forward* var mı ve en yoğun hareketli grafik/3D aksiyon ilk 40 saniyeye yığılmış mı?
5. ***"Ama / Bu Yüzden"*** **Akışı + Katmanlı *Open Loop*:** Düz *"ve sonra"* kronolojisi yerine çatışma/sonuç bağlaçları (**AMA / BU YÜZDEN**) baskın mı; her bölüm cevabı kapanmadan önce yeni bir *Open Loop* açıyor mu?
6. **3. & 6. Dakika Pivot + Kanal Bazlı ASL:** Uzun videoda her 2–4 dakikada bir tırmanan bölüm kırılması (`3. dk / 6. dk Pivot`) var mı? Kurgu temposu kanala uygun mu (`@golgesiber` & aksiyon `ASL <= 5 sn`; `@gecelore` uyku `ASL 6–10 sn`)?
7. **4–5 sn Keskin Kapanış + Tek Yorum Sorusu:** Son 60 kelimede *"videomuzun sonuna geldik, beğenin, zili açın"* yasakları temiz mi; tek somut yorum sorusu + bitiş kartı (Short'ta `25–38 sn` Infinite Loop + DM tetikleyici) kurulu mu?
8. **Fact-Check & `Kaynak:` Atıfı:** İddialar birincil kaynağa (`NASA/ESA/JWST`, `CISA/CVE`, `DOJ/FBI`, `AA/Reuters`) dayalı ve `Kaynak:` etiketi ekli mi?

## 2. Karar Kuralı
- **`SHIP` (`8/8` veya kritik red olmaksızın `7/8`):** Doğrudan TTS + görsel render hattına geç.
- **`FIX` (`5–6/8` veya 1 kritik kapı ihlali):** Yalnızca kırmızı/sarı kalan kapıları düzeltip tekrar lint çalıştır.
- **`KILL` (`<5/8` veya zayıf CCN/paketleme tavanı):** Prodüksiyonu durdur; konuyu veya paketlemeyi değiştir.

## 3. Yerel Otomatik Denetim (`script_retention_linter.py`)

```powershell
# Uzun belgesel kontrolü
C:\Users\MrCoolice\AppData\Local\Programs\Python\Python312\python.exe "c:\Users\MrCoolice\Nextcloud\.Collectives\GolGeSiber Data Center\.agents\skills\youtube-virality-gate\scripts\script_retention_linter.py" --script "senaryo.md" --mode long --channel golgesiber

# Dikey Shorts / Reels kontrolü (opsiyonel başlık/kapak override ile)
C:\Users\MrCoolice\AppData\Local\Programs\Python\Python312\python.exe "c:\Users\MrCoolice\Nextcloud\.Collectives\GolGeSiber Data Center\.agents\skills\youtube-virality-gate\scripts\script_retention_linter.py" --script "short.md" --mode short --channel gecelore --title "Bu Gezegen Neden Ters Dönüyor?" --thumb "TERS GEZEGEN"
```
