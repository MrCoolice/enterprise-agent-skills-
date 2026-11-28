# ⛓️ Gece Lore Uçtan Uca Üretim Zinciri (The Master Pipeline)

Bu doküman, bir fikrin akla düşmesinden YouTube ve Shorts'ta yayına girmesine kadar geçen **10 adımlık operasyonel üretim zincirini** tanımlar. Her video istisnasız bu hattan geçer.

---

```mermaid
flowchart TD
    A["1. Çok Kaynaklı Trend Radarı<br/>(Google Trends + Reddit + Vizyon)"] --> B["2. LORE TEYİT & KANON DOĞRULAMA KAPISI<br/>(Kitap/Kodeks/Wiki Kanıt Dosyası • Kullanıcı Onayı)"]
    B --> C["3. Doğrulanmış Senaryo & Fonetik Kılavuz<br/>(1.800–2.200 Kelime • 4 Perde)"]
    C --> D["4. Gardırop Akustiğinde Ses Kaydı<br/>(OnePlus / Çene Hizası 45°)"]
    D --> E["5. -14 LUFS Broadcast Mastering<br/>(Yerel FFmpeg Ses Motoru)"]
    E --> F["6. Görsel Cephanelik (45–60 Sahne)<br/>(Sinematikler + Blender 2.5D + Harita)"]
    F --> G["7. CapCut Otomasyonu (1-Tık Taslak)<br/>(lore_draft_generator.py)"]
    G --> H["8. Thumbnail Prompt & Başlık Mimarisi<br/>(Kling Gotik Prompt + 3 Başlık Testi)"]
    H --> I["9. 3x Shorts Hunisi & Kinetik Altyazı<br/>(Pzt/Çar/Cmt 20:30 • İlişkili Video)"]
    I --> J["10. Cuma 23:00 Lansmanı & 48 Saat Döngüsü<br/>(FSEK m. 35 Zırhı • İlk Yorum Sabitleme)"]
```

---

## ADIM 1: Fırsat Radarı & Çok Kaynaklı Konu Keşfi (Neyi Anlatacağız?)
Kafamıza göre rastgele konu seçmiyoruz. Film, dizi, oyun ve kitap lore'u için 5 kaynaklı radarımız taranır (Bkz: `TREND_RADARI_VE_KONU_KESIF_REHBERI.md`):

1. **Google Trends & YouTube Autocomplete (Türkiye Arama Hacmi):**
   - Türkiye'de son 30–90 günde yükselen sorgular ve arama tamamlama boşlukları (`[Konu] türkçe lore`, `[Karakter] kimdir`, `[Film/Dizi] sonu açıklaması`).
2. **Reddit & Viral Teori Madenciliği:**
   - `r/FanTheories`, `r/lore`, `r/scifi`, `r/Fantasy`, `r/books`, `r/movies` ve Türk edebiyat forumları (*Kayıp Rıhtım, Ekşi Sözlük*). Dünyada binlerce upvote almış cevapsız gizemler ve karanlık teoriler.
3. **Sinema & Dizi Katalizör Takvimi:**
   - Vizyona girecek büyük filmler ve dizi sezon finallerinden 1–2 hafta önce arka plandaki kadim lore dosyasını açma (Dune, Fallout, Alien, Rings of Power vb.).
4. **Kült Kitap & Karanlık Edebiyat:**
   - Lovecraft (Cthulhu Mitosu), Frank Herbert (Dune), Tolkien (Silmarillion), Asimov (Vakıf), distopyalar (1984, Cesur Yeni Dünya).
5. **SteamDB & İndirim Dalgaları:**
   - Steam/GOG'da %70+ indirime giren kült RPG ve evrenler (Warhammer, The Witcher, Dark Souls, Fallout).


---

## ADIM 2: LORE TEYİT & KANON DOĞRULAMA KAPISI (Fact-Checking Gate)
> **Kritik Kural:** Bu kapıdan geçilmeden ve kullanıcı kanıt dosyasını onaylamadan tek bir senaryo cümlesi bile yazılamaz!

1. **Kanonik Veri Madenciliği:**  
   Konu belirlendikten sonra yazarın orijinal metinleri, resmi romanlar, stüdyo kodeksleri (Codex) ve resmi wiki arşivleri (Lexicanum, Tolkien Gateway, Dune Wiki) taranır.
2. **Kanıt Dosyasının Üretilmesi (`LORE_KANIT_VE_KAYNAKCA.md`):**  
   Bölüm klasörüne iddiaların dayandığı kitap/bölüm numarası, orijinal replikler ve doğrulama linkleri dökülür.
3. **Kanon / Uyarlama / Teori Sınıflandırması:**  
   Neyin yazarın kesin gerçeği (Kanon), neyin film farkı, neyin hayran teorisi olduğu raporda netleştirilir.
4. **🛑 KULLANICI TEYİT & ONAY NOKTASI (CHECKPOINT):**  
   Yapay zeka kanıt dosyasını kullanıcıya sunar. Kullanıcı *"Tamam, bilgiler doğru ve kanonik; senaryoya geç"* demeden Adım 3'e geçilmez. Böylece yapay zekanın kafadan uydurma yapması %100 engellenir.


---

## ADIM 3: Senaryo Yazımı & Fonetik Telaffuz Kılavuzu
- **Uzunluk:** 1.800 – 2.200 kelime (Net 15–18 dakika tok konuşma süresi).
- **Dil Filtresi:** `turkish-anti-ai-skill` standartları. Mekanik yapay zeka kalıpları yasak.
- **🔤 Fonetik Telaffuz Tablosu:** Senaryonun başına, seslendirmenin kusursuz olması için yabancı terimlerin Türkçe okunuşları eklenir (Örn: *Tzeentch -> "Zinç"*, *Kwisatz Haderach -> "Kvizat Haderak"*, *Cthulhu -> "Kutulu"*).
- **Zaman Damgaları:** Senaryoda nerede fısıldanacak, nerede müzik yükselecek not düşülür (`[MÜZİK YAVAŞLAR - NEFES PAYI]`).

---

## ADIM 4: Ses Kaydı (Ev Stüdyosu)
- **Ekipman:** OnePlus telefon veya harici mikrofon.
- **Akustik:** Kıyafet dolu gardırobun içi veya kalın battaniyenin altı (yankıyı sıfırlamak için).
- **Mikrofon Açısı:** Çene hizasında 45 derece açı, 15 cm mesafe (patlamaları önleme).
- **Ritim:** Yavaş, göğüsten gelen tok ve hipnotize edici ses tonu.

---

## ADIM 5: Ses Mühendisliği & -14 LUFS Mastering
Kayıt biter bitmez yerel FFmpeg motorumuz çalıştırılır:
```bash
python C:\Projects\enterprise-agent-skills\skills\youtube-game-lore-studio\scripts\audio_engineer_audit.py --input "raw_kayit.wav" --output "mastered_kayit.wav"
```
- Dip gürültüsü silinir (`afftdn`).
- 200–400 Hz ısıtılır, konuşma berraklaştırılır.
- -14.0 LUFS ve -1.0 dB True Peak ile ses YouTube standardına eşitlenir.

---

## ADIM 6: Görsel ve B-Roll Toplama (45–60 Sahne)
- 15 dakikalık videoya 45–60 sahne gerekir (ortalama 10 saniyede bir değişim).
- 4K Resmi Sinematikler + Blender 2.5D derinlik haritalı illüstrasyonlar + Eski parşömen haritalar + Ateş/duman bindirmeleri.
- Bütün görseller `assets/` klasöründe kronolojik sırayla numaralandırılır (`01_giris_atmosfer.jpg`, `02_karakter_yuruyus.mp4`).

---

## ADIM 7: CapCut Otomasyonu (1-Tık Taslak)
Saatlerce timeline'da elle sürükle-bırak yapmamak için Python otomasyonumuz çalıştırılır:
```bash
python C:\Projects\enterprise-agent-skills\skills\youtube-game-lore-studio\scripts\lore_draft_generator.py --voice "mastered_kayit.wav" --bgm "dark_ambient.mp3" --assets-dir "assets/"
```
CapCut masaüstü uygulamasını açtığında tüm sahneler, seslendirme ve arka plan müziği milisaniyesi milisaniyesine dizilmiş olarak karşına çıkar. Sadece son renk ve yazı ayarını yapıp `Dışa Aktar` (Export) dersin.

---

## ADIM 8: Thumbnail Prompt Mimarisi & Yüksek CTR Başlık
- **Thumbnail Felsefesi:** Sadece 2-3 güçlü odak noktası. Yüzü karanlıkta kalan bir karakter + arkada yanan bir şehir + devasa kontrast. Üzerine en fazla 2-3 kelime: *"KENDİNİ KURBAN ETTİ"* veya *"KİMSE KURTULAMADI"*.
- **🎨 Kling / AI Thumbnail Prompt Şablonu:**
  ```text
  Dark gothic cinematic illustration, obsidian black atmosphere, dramatic golden rim lighting, hyper-detailed character face half-shrouded in shadow, grimdark aesthetic, burning ancient ruins in deep background, volumetric dust particles, 8k resolution, oil painting and cinematic concept art style, masterpiece, gloomy bedtime mood, no text, no cartoon --ar 16:9
  ```
- **Başlık Varyantları:**
  - *Merak Odaklı:* İnsanlığı Kurtaracağını Sanıyordu... ([Evren Adı] Tarihinin En Büyük Trajedisi)
  - *Arama Odaklı:* [Karakter Adı] Kimdir? [Mekan / Olay]'ın Karanlık Hikayesi | [Evren] Lore
  - *Trajedi Odaklı:* Bir Kahramanın Çöküşü: [Karakter]'ın İhanet Dosyası

---

## ADIM 9: 3x Shorts Hunisi & Kinetik Altyazı
Ana videonun içinden en vurucu 3 an seçilir:
1. **Shorts 1 (Pazartesi 20:30 - Merak):** Girişteki kanca sahnesi (40–45 sn).
2. **Shorts 2 (Çarşamba 20:30 - Trajedi):** En korkunç an / ihanet anı (50–55 sn).
3. **Shorts 3 (Cumartesi 20:30 - Felsefe):** Karakterin son sözü veya anlatıcının kapanış cümlesi (30 sn).
- **🔤 Kinetik Altyazı Şartı:** Dikey videolarda izleyicinin ilk 3 saniyede kaydırmasını (Swipe-Away) önlemek için CapCut'ın *Otomatik Altyazı (Auto-Captions)* özelliğiyle kelime kelime sarı/beyaz parlayan dinamik altyazı kullanılır.
- **Trafik Köprüsü:** Tüm Shorts'ların altına ana video "İlişkili Video" (Related Video) olarak bağlanarak uzun videoya trafik akıtılır.

---

## ADIM 10: Cuma 23:00 Lansmanı & İlk 48 Saat Protokolü
1. **Yükleme:** Video Perşembe gününden YouTube'a "Liste Dışı" yüklenir. 4K işlemesi (VP09/AV01 codec) tamamlanır.
2. **Yayın:** Cuma 23:00'te herkese açılır.
3. **İlk Yorum Sabitleme:** İzleyiciyi sohbete çeken açık uçlu bir soruyla ilk yorumu sabitle:  
   *"Sizce karakter bu noktada başka bir seçim yapabilir miydi? Yorumlarda buluşalım."*
4. **İlk 24 Saat:** Gelen her yoruma kalp ve detaylı yanıt ver (algoritmanın videoyu erken etkileşimli görmesini sağlar).
