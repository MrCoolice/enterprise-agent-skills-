# 2026 YouTube Shorts & Dikey Video Anayasasi: Akilli Cumle Sonu Kesim ve Gomulu Altyazi Standardi

Bu dokuman; Gece Lore kanalinin YouTube Shorts, Instagram Reels ve TikTok dikey video uretiminde uygulanacak zorunlu altyazi, guvenli alan, ses kesim ve algoritmik dagitim standartlarini belirler.

---

## 1. Akilli Cumle Sonu Kesim Protokolu (Zero Mid-Sentence Cut)

### Kesin Yasak: Sabit / Rastgele Sureyle Kesim
Bir uzun videodan Shorts dilimi cikarilirken asla `-t 38` veya `-t 42` gibi kafadan sabit saniyelerle video kesilemez.
- **Neden?** Seslendirmen konusmanin veya bir kelimenin ortasindayken video aniden biterse, izleyicide "hatali/amator video" hissi olusur ve kanca tamamen cop olur.

### Zorunlu Akustik Kesim Kurali:
1. **Cumle Sonu Sessizlik Noktasi (Sentence Boundary):** 
   - Shorts kesiti, hedeflenen 35-45 saniyelik kancanin icinde cümlenin bittigi andaki gercek sessizlik anindan (`silencedetect`) kesilmek ZORUNDADIR.
   - Son kelimenin bittigi andan sonra tam **0.4 saniyelik ses yumusatma kuyrugu (Audio Fadeout: `afade=t=out:d=0.4`)** ve hafif bir CTA eklenir.
2. **Yeni Cumleye Asla Girilemez:**
   - Eger bir sonraki cumle basliyorsa, video o cumle baslamadan en az 0.3 saniye once sonlandirilmalidir.
   - Ornek: Cumle 37.01'de *"Kara Gemiler"* diyerek bitiyorsa, video 42'ye kadar uzatilamaz; tam 37.8'de sonlanmalidir.

---

## 2. Zorunlu Gomulu Altyazi ve Birebir Kelime Kurali (100% Verbatim)

### Kesin Yasak: Ozetleme veya Atlayarak Altyazi Yazma
Altyazi asla ozetlenemez, cumleler kisaltilamaz veya atlanamaz. Seslendirmenin agzindan cikan her hece ekranda birebir yer almalidir.

### Neden Zorunlu?
1. **Sessiz Izleme Orani:** Dikey video izleyicilerinin %65-70'i videolari sesi tamamen kapali olarak tuketmektedir.
2. **Kaydirma Engeli (Stop-the-Scroll):** Ilk 1.5 saniyede ekranda buyuk ve dinamik altyazi yoksa izleyici videoyu gecer. Ekranda yazi belirdiginde beyin otomatik olarak okumaya baslar.
3. **Tutma Orani (Retention):** Gomulu altyazili dikey videolarin ortalama izlenme orani (APV) %35 ila %45 daha yuksektir.

### Tipografi ve Renk Hiyerarsisi
- **Font Ailesi:** Bebas Neue, Montserrat Black, Cinzel Bold veya Helvetica Neue Black.
- **Font Boyutu:** 1080x1920 cozunurlukte 48px - 54px arasi (buyuk ve net okunabilir).
- **Renk Paleti:**
  - Ana Govde: Parlak Beyaz (`#FFFFFF`).
  - Vurgu Kelimeleri: Altin Sarisi (`#E3C16F`) veya Kan Kizili (`#E63333`).
- **Kontrast Korumasi:** 
  - 4px siyah stroke (dis cizgi).
  - %75 opaklikta derin golge (Drop Shadow).

### Dikey Video Guvenli Alani (Safe Zone)
YouTube Shorts ve TikTok'ta ekranin bazi bolgeleri arayuz butonlariyla doludur:
- **Ust %15:** Arama butonu ve ses ismi bulunur. (YAZI KONMAZ)
- **Alt %25:** Kanal adi, abone ol butonu, video basligi ve ses bandi bulunur. (YAZI KONMAZ)
- **Sag %18:** Begen, Yorum, Paylas, Ses ikonlari dikey dizilidir. (YAZI KONMAZ)
- **Altyazi Guvenli Bolgesi:** Ekranin dikey ekseninde **%55 ila %70** yuksekligindeki merkez alan (gogus ve orta-alt bolge).

---

## 3. 1 Uzun Video -> 3 Dikey Kanca Yayin Takvimi

Her uzun video yayinlandiginda mutlaka 3 adet 35-45 saniyelik dikey Shorts uretilir ve asagidaki takvime gore planlanir:

| Gun | Saat | Icerik Turu | Kanca Turu | Zorunlu Ayar |
| :--- | :--- | :--- | :--- | :--- |
| **Pazar** | 20:30 | 16:9 Ana Bolum | Tam Hikaye | Ilgili Oynatma Listesi secilir |
| **Pazartesi** | 20:00 | Shorts #1 | Merak / Sok Kancasi | Iliskili Video: Pazar gunku Ana Bolum |
| **Carsamba** | 20:00 | Shorts #2 | Trajedi / Vahset Kancasi | Iliskili Video: Pazar gunku Ana Bolum |
| **Cuma** | 20:00 | Shorts #3 | Felsefi Kapanis / Cliffhanger | Iliskili Video: Pazar gunku Ana Bolum |

---

## 4. Cliffhanger (Asili Kalma) Yasasi

1. **Shorts Asla Sonucu Soyylemez:**
   - Amac Shorts icinde hikayeyi bitirmek degildir; merak uyandirip izleyiciyi ana videoya cekmektir.
   - En kritik kirilma veya dehset aninda cumle kesilir.
2. **Harekete Gecirici Cagri (CTA):**
   - Son 1 saniyede ekranda kucuk bir okla alttaki link gosterilir:  
     `"TAMAMI ILISKILI VIDEODA"`
3. **Baslik Formati:**
   - Baslikta mutlaka `#Shorts` etiketi ve ana konu yer alir (Orn: `10.000 Yildir Sayiklayan Imparator #Shorts`).
