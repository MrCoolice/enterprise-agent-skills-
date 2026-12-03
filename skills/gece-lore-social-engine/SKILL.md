---
name: gece-lore-social-engine
description: Gece Lore YouTube bolumlerinden otomatik Instagram Reels, Instagram Story teaserlari, 1:1 profil izgara kapaklari ve kopyala-yapistir metin/hashtag paketleri ureten ozel otomasyon motoru.
---

# Gece Lore Sosyal Medya Motoru (Reels & Story Generator)

Bu skill, Gece Lore kanalina ait her bolumun `SHORTS/` klasorundeki dikey videolari analiz eder ve tek bir komutla Instagram Reels, Hikaye (Story) ve kapak/metin paketine donusturur.

## Yetenekler
1. **Reels Optimizasyonu:** 1080x1920 dikey videolari Instagram sikistirma algoritmasina uygun 8 Mbps NVENC ile isler.
2. **Story Teaser Uretimi:** Videonun ilk 12-13 saniyelik en can alici kancasini (hook) keser, son 1 saniyesine kararma (fade-out) ve ses kisilmasi ekleyerek yarim kalmislik hissi olusturur.
3. **1:1 Profil Izgara Kapagi:** Reels paylasilirken profil 1:1 izgarasinda duzgun gorunmesi icin videonun 3. saniyesinden merkez odakli 1080x1080 kapak goruntusu cikarir.
4. **Otomatik Metin ve Anket Dokumani:** Bolumun konusuna ozel hazir kopyala-yapistir Reels aciklamasi, 5 odak hashtag, Story link sticker metni ve etkilesim artirici anket sorulari uretir.

## Otomasyon Komutu

Herhangi bir bolum icin su komut calistirildiginda ilgili bolumun altina `SOSYAL_MEDYA/` paketi otomatik kurulur:

```bash
python C:\Projects\enterprise-agent-skills\skills\gece-lore-social-engine\scripts\social_packaging_engine.py "<BOLUM_KLASORU_YOLU>"
```
