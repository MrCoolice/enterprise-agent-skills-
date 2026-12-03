#  Kanonik Lore Doğrulama ve Kaynakça Protokolü (Anti-Hallucination)

Lore ve video essay dünyasında dinleyiciler evrene derin tutkuyla bağlıdır. Tek bir karakterin doğum tarihini, kılıcını veya olay sırasını yanlış anlatmak veya uydurmak, yorumlarda kanalın itibarını anında sıfırlar.

Bu protokol, Gece Lore için yazılan her cümlenin **%100 resmi kanona (Canon)** dayanmasını ve kullanıcının bunu tek tıkla denetleyebilmesini sağlayan doğrulama kalkanıdır.

---

## 1. 3 Seviyeli Kanon Hiyerarşisi (Asla Birbirine Karıştırılamaz)

Yazılan her senaryoda anlatılan bilgiler 3 şeffaf kategoriye ayrılır:

1. ** RESMİ KANON (Canon - Kesin Bilgi):**  
   Orijinal yazarın romanlarında, oyun içi kodekslerde (Codex), eşya açıklamalarında (Item Descriptions) veya resmi geliştirici beyanlarında geçen tartışmasız gerçekler.
2. ** UYARLAMA FARKLILIĞI (Adaptation Variance):**  
   Kitap ile film/dizi arasındaki farklar. (Örn: *"Villeneuve'ün filminde Paul böyle gösterilse de, Frank Herbert'in 1965 tarihli orijinal romanında..."* şeklinde açıkça belirtilir).
3. ** HAYRAN TEORİSİ / SPEKÜLASYON (Fan Theory):**  
   Kanon tarafından doğrulanmamış ama toplulukta kabul gören felsefi teoriler. Asla kesin gerçek gibi anlatılamaz; metinde *"Karanlık arşivlerin ve hayranların fısıldadığı tekinsiz bir teoriye göre..."* ifadesiyle ayrıştırılır.

---

## 2. Bölüm Başına Zorunlu "Kanıt Dosyası" (`LORE_KANIT_VE_KAYNAKCA.md`)

Yazılan her senaryonun yanında, o bölümün klasörüne (`03_BOLUMLER/EP.../`) bağımsız bir **Kanıt ve Doğrulama Dosyası** konulacaktır. 

Bu dosya şunları içerir:
- **Olay Kronolojisi:** Olayın evrenin hangi çağında/yılında geçtiği.
- **Resmi Kaynak Kitaplar / Kodeksler:** İddianın dayandığı resmi yayın (Örn: *Tolkien, The Silmarillion, Bölüm 18; Warhammer 40K Codex: Chaos Space Marines 9th Edition; Dune, Frank Herbert 1965*).
- **Oyun / Film İçi Alıntılar:** Orijinal İngilizce/Türkçe replik veya metin kesiti.
- **Doğrulama Linkleri:** Lexicanum, Tolkien Gateway, Dune Fandom veya resmi wiki doğrulama URL'leri.

---

## 3. Kullanıcı Denetim Mekanizması (Sen Nasıl Teyit Edeceksin?)

Senaryoyu sana sunduğumda asla sadece ham metni vermeyeceğim. Formatımız şu olacak:

```text
SENARYO CÜMLESİ:
"Horus, Davin'in lanetli ayında kadim bir hançerle yaralandığında, ruhunu çürütmeye başlayan fısıltılar çoktan zihnine sızmıştı..."

[KANON TEYİT KUTUSU]:
• Kaynak: 'False Gods' (The Horus Heresy Serisi, Dan Abnett & Graham McNeill, 2. Kitap, Bölüm 11)
• Olay: Anathame isimli Chaos hançeriyle yaralanma ve Warmaster'ın deliryumu.
• Statü: %100 Resmi Black Library Kanonu.
• Wiki Referansı: https://wh40k.lexicanum.com/wiki/Battle_of_Davin
```

Bu sayede:
1. Benim hiçbir şeyi kafamdan uydurmadığımı,
2. Hangi sahnenin hangi resmi kitaptan/oyun içi metinden alındığını,
3. İstediğin cümlenin kaynağını verdiğim linkten 2 saniyede doğrulayabileceğini bizzat göreceksin.

---

## 4. Görsel Kanon & Orijinal Karakter Referans Protokolü (`assets/canon_refs/`)

Metin kanonuna sadık kalmak tek başına yetmez; videoda görünen karakterlerin ve ikonik nesnelerin de **orijinal evrene birebir sadık** olması zorunludur (Kural 13):

1. **Kafadan Uydurma Karakter Yasağı:** Ana karakterler (yüz, saç, kıyafet, kılıç, ikonik siluet) asla referanssız saf metin promptu (`txt2img`) ile jenerik/uydurma tiplere dönüştürülemez.
2. **Orijinal Referans Klasörü (`assets/canon_refs/`):** Senaryo onayından hemen sonra resmi wiki, sanat kitabı (artbook) veya yapımcı resmi görsellerinden her ana karakter/mekan için onaylı referans görselleri toplanır ve `LORE_KANIT_VE_KAYNAKCA.md` dosyasına kaynak linkleriyle eklenir.
3. **Referans Kilitli Üretim:** Karakter içeren sahneler bu resmi referans görselleri girdi olarak verilerek (`gemini-nano-banana-2.1` çoklu referans kilidi, `kling-ai` Elements veya ComfyUI IP-Adapter/Redux/ControlNet) üretilir; kullanıcı ilk 2–3 karakter pilot karesini onaylamadan toplu sahne üretimine geçilmez.
