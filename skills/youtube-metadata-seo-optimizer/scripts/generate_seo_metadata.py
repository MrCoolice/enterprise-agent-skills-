#!/usr/bin/env python3
"""
generate_seo_metadata.py - Dynamic Gece Lore YouTube Metadata, Chapters & Community Pack Generator (v2)
Reads the target episode's actual SENARYO.md and scenes.json (zero hardcoded Warhammer/EP01 stubs!),
extracts chapters/timestamps, generates <= 60 char Turkish A/B/C titles, builds FSEK m.35 compliant
descriptions, and prepares Community Post drafts.
"""

import os
import re
import sys
import json
import argparse
from pathlib import Path


def format_mmss(seconds: float) -> str:
    sec = max(0, int(round(seconds)))
    m, s = divmod(sec, 60)
    return f"{m:02d}:{s:02d}"


def extract_chapters_from_script(script_path: Path, scenes_path: Path) -> list:
    chapters = []
    if script_path.exists():
        text = script_path.read_text(encoding="utf-8", errors="ignore")
        # Extract ## / ### act headings
        headings = re.findall(r"^#{2,3}\s+(.+)$", text, flags=re.MULTILINE)
        filtered = [
            re.sub(r"[\*_`]", "", h).strip()
            for h in headings
            if not any(
                skip in h.lower()
                for skip in ("fonetik", "telaffuz", "kaynak", "notlar", "seo", "tam senaryo metni")
            )
        ]
        # Prefer explicit [MM:SS - MM:SS] headings if present in SENARYO.md
        explicit_ts = []
        for h in filtered:
            m = re.match(r"^\[(\d{1,2}:\d{2})(?:\s*-\s*\d{1,2}:\d{2})?\]\s*(.+)$", h)
            if m:
                explicit_ts.append(f"{m.group(1)} - {m.group(2).strip()}")
        if explicit_ts:
            return explicit_ts[:8]

        total_sec = 900
        if scenes_path.exists():
            try:
                scenes = json.loads(scenes_path.read_text(encoding="utf-8"))
                total_sec = sum(float(s.get("duration_sec") or s.get("duration_seconds") or 10) for s in scenes) or 900
            except Exception:
                pass
        if filtered:
            step = total_sec / max(1, len(filtered))
            for idx, title in enumerate(filtered[:8]):
                t_sec = 0 if idx == 0 else int(idx * step)
                chapters.append(f"{format_mmss(t_sec)} - {title}")

    if not chapters:
        chapters = [
            "00:00 - Giris ve Karanlik Acilis (Cold Open)",
            "01:30 - Perde I: Hikayenin Kokleri",
            "05:00 - Perde II: Kirilma Noktasi",
            "09:30 - Perde III: Buyuk Bedel",
            "13:30 - Perde IV: Felsefi Kapanis ve Acik Dongu",
        ]
    return chapters


def extract_first_hook(script_path: Path, ep_title: str) -> str:
    if script_path.exists():
        text = script_path.read_text(encoding="utf-8", errors="ignore")
        spoken = []
        for block in re.split(r"\r?\n\s*\r?\n", text):
            b = block.strip()
            if not b or b.startswith(("#", "---", "|", ">", "*(", "[")):
                continue
            lines = [ln.strip() for ln in b.splitlines() if ln.strip()]
            if lines and all(re.match(r"^\*\*[^*]+:\*\*", ln) for ln in lines):
                continue
            plain = re.sub(r"[\*_`]", "", b).strip()
            if len(plain.split()) >= 4:
                spoken.append(plain)
            if len(" ".join(spoken)) >= 140:
                break
        if spoken:
            return " ".join(spoken)[:260]
    return f"Bu gece Gece Lore arsivinden {ep_title} dosyasinin en karanlik katmanlarini aciyoruz."


def generate_seo_metadata(episode_dir_path: str, universe: str = None, rights_holder: str = None) -> bool:
    episode_dir = Path(episode_dir_path).resolve()
    if not episode_dir.exists():
        print(f"[ERROR] Bolum klasoru bulunamadi: {episode_dir}")
        return False

    slug_parts = episode_dir.name.split("_")
    ep_code = slug_parts[0] if slug_parts and slug_parts[0].upper().startswith("EP") else "EP"
    clean_title = " ".join(slug_parts[1:] if len(slug_parts) > 1 else slug_parts)
    universe_name = universe or clean_title
    rights = rights_holder or f"{universe_name} ilgili hak sahipleri"

    script_path = episode_dir / "SENARYO.md"
    scenes_path = episode_dir / "scenes.json"
    chapters = extract_chapters_from_script(script_path, scenes_path)
    lead_hook = extract_first_hook(script_path, clean_title)

    # Keep Stage-1 (0-1K) titles strictly <= 60 characters
    short_u = universe_name[:28].strip()
    title_a = f"{short_u} Nedir? Unutulan Karanlık Gerçek | Gece Lore"[:60]
    title_b = f"{short_u}: Kimsenin Anlatmadığı Trajedi | Lore"[:60]
    title_c = f"{short_u} Hikayesi ve Derin Analiz (Türkçe Lore)"[:60]

    tag_base = re.sub(r"[^a-zA-Z0-9çğıöşüÇĞİÖŞÜ\s]", "", universe_name).lower().strip()
    tags = [
        f"{tag_base} türkçe",
        f"{tag_base} lore",
        f"{tag_base} hikayesi",
        "gece lore",
        "uyku hikayesi",
        "karanlık hikaye anlatımı",
        "video essay türkçe",
        "derin lore analizi",
        "yatmadan önce dinlenecek hikayeler",
        "sesli hikaye",
        "bilimkurgu fantezi lore",
        "kült evren hikayeleri",
    ]

    out_dir = episode_dir / "01_SES_VE_METIN"
    out_dir.mkdir(parents=True, exist_ok=True)
    out_file = out_dir / "YOUTUBE_VE_TOPLULUK_SEO_PAKETI.md"

    chapters_block = "\n".join(chapters)
    content = f"""# {ep_code} — {clean_title} | YouTube Metadata, SEO & Topluluk Paketi

> **Otomatik Üretim:** `generate_seo_metadata.py` v2 (Bölüm `SENARYO.md` & `scenes.json` verisinden türetildi)
> **Kural:** Sıfır Emoji • Başlıklar <= 60 karakter • FSEK m. 35 & Fair Use Uyumlu • Kapak yazısıyla kelime tekrarı yapılmaz

---

## 1. A/B/C Başlık Alternatifleri (<= 60 Karakter — Aşama 1 SEO + Merak)

1. **Seçenek A (Arama + Merak — Önerilen):** ({len(title_a)} karakter)
   `{title_a}`
2. **Seçenek B (Trajedi / CTR):** ({len(title_b)} karakter)
   `{title_b}`
3. **Seçenek C (Saf YouTube Search):** ({len(title_c)} karakter)
   `{title_c}`

---

## 2. Kopyala-Yapıştır YouTube Açıklaması

```text
{lead_hook}

Bu gece Gece Lore arşivinde {clean_title} evreninin perde arkasındaki karanlık hikayeyi, karakter motivasyonlarını ve unutulmuş detayları derinlemesine inceliyoruz. Kulaklığınızı takın, ışıkları kısın ve karanlığın hikayesine kulak verin.

BÖLÜMLER (ZAMAN DAMGALARI):
{chapters_block}

----------------------------------------------------------
TELİF VE YASAL UYUMLULUK BEYANI:
Bu videoda atıfta bulunulan {universe_name} evreni, karakterleri ve görsel-işitsel unsurlar {rights} mülkiyetindedir.
Bu içerik; 5846 sayılı FSEK m. 35 (İktibas Serbestisi) ve ABD Telif Hakkı Yasası Madde 107 (Fair Use) prensipleri uyarınca; eleştiri, analiz, eğitim, tahlil ve edebi hikaye anlatımı amacıyla ölçülü ve dönüştürücü (transformative) nitelikte hazırlanmıştır.
----------------------------------------------------------

Instagram: https://instagram.com/gecelore
#GeceLore #LoreTürkçe #VideoEssay #UykuHikayesi
```

---

## 3. Etiketler (YouTube Studio Tags)

```text
{", ".join(tags)}
```

---

## 4. YouTube Topluluk Sekmesi (Community Posts)

### Gönderi 1 — Yayından 24 Saat Önce (Anket & Merak)
- **Görsel:** `assets/scene_01.jpg`
- **Metin:**
  `Yarın gece 23:00'te yeni Gece Lore dosyası aralanıyor: {clean_title}. Kulaklıklarınızı hazırlayın.`
- **Anket Sorusu:** `{clean_title} evreninde sizce en ağır bedeli kim ödedi?`

### Gönderi 2 — Cuma 23:00 (Bölüm Yayında)
- **Görsel:** `assets/scene_03.jpg`
- **Metin:**
  `Yeni Gece Lore bölümü yayında: {clean_title}. Işıkları kapatın, karanlığın hikayesine kulak verin.`

### Gönderi 3 — Yayından 3 Gün Sonra (Tartışma)
- **Metin:**
  `{clean_title} hikayesinde o kırılma anı yaşanmasaydı sonuç değişir miydi? Bir sonraki Gece Lore dosyasında hangi evreni açalım?`
"""

    out_file.write_text(content, encoding="utf-8")
    print(f"[SEO ENGINE v2] [OK] Dynamic SEO & Community pack saved -> {out_file}")
    return True


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Gece Lore Dynamic YouTube SEO & Community Pack Generator (v2)")
    parser.add_argument("episode_dir", help="Path to episode folder (e.g. EP02_Samurai_Jack_50_Yillik_Lanet)")
    parser.add_argument("--universe", default=None, help="Universe / IP name (optional, inferred from folder)")
    parser.add_argument("--rights-holder", default=None, help="Copyright holder name for FSEK m.35 notice")
    args = parser.parse_args()

    ok = generate_seo_metadata(args.episode_dir, args.universe, args.rights_holder)
    sys.exit(0 if ok else 1)
