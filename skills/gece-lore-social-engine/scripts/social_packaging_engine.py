import os
import sys
import json
import subprocess
from pathlib import Path

def process_episode_social_media(episode_dir_path):
    episode_dir = Path(episode_dir_path)
    if not episode_dir.exists():
        print(f"HATA: Bolum klasoru bulunamadi: {episode_dir}")
        return False

    shorts_dir = episode_dir / "SHORTS"
    social_dir = episode_dir / "SOSYAL_MEDYA"
    reels_dir = social_dir / "INSTAGRAM_REELS"
    story_dir = social_dir / "INSTAGRAM_STORY"
    meta_dir = social_dir / "KAPAKLAR_VE_METINLER"

    reels_dir.mkdir(parents=True, exist_ok=True)
    story_dir.mkdir(parents=True, exist_ok=True)
    meta_dir.mkdir(parents=True, exist_ok=True)

    # SHORTS klasorundeki .mp4 dosyalarini bul
    short_videos = [f for f in shorts_dir.glob("*.mp4") if not f.name.startswith("_") and "SUBTITLED" in f.name]
    if not short_videos:
        short_videos = [f for f in shorts_dir.glob("*.mp4") if not f.name.startswith("_")]

    if not short_videos:
        print(f"UYARI: {shorts_dir} altinda islenecek Shorts MP4 dosyasi bulunamadi.")
        return False

    print(f"Bulunan video sayisi: {len(short_videos)}")

    manifest = []

    for idx, src_path in enumerate(sorted(short_videos), start=1):
        stem = src_path.stem.replace("_SUBTITLED_9x16", "").replace("_9x16", "")
        reels_filename = f"Reels_{idx:02d}_{stem}.mp4"
        story_filename = f"Story_{idx:02d}_{stem}_Teaser.mp4"
        cover_filename = f"Cover_{idx:02d}_{stem}_1x1.jpg"

        reels_target = reels_dir / reels_filename
        story_target = story_dir / story_filename
        cover_target = meta_dir / cover_filename

        # Eger dosya yoksa veya render edilmemisse renderla
        if not reels_target.exists():
            print(f"[{idx}] Reels renderlaniyor: {reels_filename}")
            cmd_reels = [
                "ffmpeg", "-y", "-i", str(src_path),
                "-c:v", "h264_nvenc", "-preset", "p4", "-b:v", "8M", "-maxrate", "12M",
                "-c:a", "aac", "-b:a", "192k",
                str(reels_target)
            ]
            subprocess.run(cmd_reels, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=True)

        if not story_target.exists():
            print(f"[{idx}] Story Teaser renderlaniyor: {story_filename}")
            cmd_story = [
                "ffmpeg", "-y", "-i", str(src_path),
                "-t", "13",
                "-vf", "fade=t=out:st=12:d=1",
                "-af", "afade=t=out:st=11.5:d=1.5",
                "-c:v", "h264_nvenc", "-preset", "p4", "-b:v", "6M",
                "-c:a", "aac", "-b:a", "192k",
                str(story_target)
            ]
            subprocess.run(cmd_story, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=True)

        if not cover_target.exists():
            print(f"[{idx}] 1:1 Izgara Kapagi olusturuluyor: {cover_filename}")
            cmd_cover = [
                "ffmpeg", "-y", "-ss", "00:00:03", "-i", str(src_path),
                "-vframes", "1",
                "-vf", "crop=1080:1080:0:(in_h-out_h)/2",
                str(cover_target)
            ]
            subprocess.run(cmd_cover, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=True)

        manifest.append({
            "index": idx,
            "title_tag": stem.replace("_", " "),
            "reels_file": reels_filename,
            "story_file": story_filename,
            "cover_file": cover_filename
        })

    # Otomatik Aciklama, Kanca, Instagram + TikTok + X Metinleri
    ep_name = episode_dir.name.replace("_", " ")
    markdown_path = meta_dir / "OTOMATIK_SOSYAL_MEDYA_METINLERI.md"

    md_lines = [
        f"# {ep_name} - Coklu Platform Sosyal Medya Dagitim Paketi",
        "",
        "Bu paket Gece Lore Sosyal Medya Motoru tarafindan Instagram, TikTok ve X (Twitter) icin otomatik derlenmistir.",
        "",
        "---",
        ""
    ]

    for item in manifest:
        idx = item["index"]
        tag = item["title_tag"]
        r_file = item["reels_file"]
        s_file = item["story_file"]
        c_file = item["cover_file"]

        md_lines.extend([
            f"## {idx}. VIDEO PAKETI: {tag}",
            "",
            f"- **Reels / TikTok MP4:** `INSTAGRAM_REELS/{r_file}`",
            f"- **Instagram Story Teaser:** `INSTAGRAM_STORY/{s_file}`",
            f"- **1:1 Profil Izgara Kapagi:** `KAPAKLAR_VE_METINLER/{c_file}`",
            "",
            "### A) Instagram Reels Aciklama Metni & Hashtagler",
            "```text",
            f"Karanlik evrenin derinliklerinden bir fisilti: {tag}.",
            "",
            "Bazen en buyuk sirlar, unutulmus efsanelerin ve karanlik arsivlerin derinliklerinde saklidir.",
            "Bu hikayenin ardindaki gercek neydi?",
            "",
            "Bolumun tamamini uyku oncesi derin anlatimla dinlemek icin biyografideki YouTube linkine goz atabilirsiniz.",
            "",
            ".",
            ".",
            "#gecelore #hikaye #bilimkurgu #fantazi #seslikitap",
            "```",
            "",
            "### B) TikTok Paylasim Metni & Viral Kanca (Hook)",
            "```text",
            f"Bunu ogrendikten sonra bir daha asla ayni bakamayacaksiniz: {tag} 💀",
            "",
            "Tamami Gece Lore YouTube kanalinda yayinda. Link profilde!",
            "#warhammertr #gecelore #hikaye #bilimkurgu #karanlik #oyunhikayeleri #fyptr",
            "```",
            "",
            "### C) X (Twitter) Dizi (Thread) Gonderi Metni",
            "```text",
            f"10.000 yildir saklanan o korkunc gercek: {tag}.",
            "",
            "Insanlik onu bir tanri sandi, oysa o evrenin en buyuk acisini ceken bir tutsak.",
            "",
            "Gece Lore 1. Bolum yayinda: https://youtube.com/@GeceLore",
            "```",
            "",
            "### D) Instagram Story Paylasim ve Cikartma Rehberi",
            f"1. `{s_file}` dosyasini hikayeye yukleyin.",
            "2. **Link Cikartmasi:** URL: `https://youtube.com/@GeceLore` | Metin: `Hikayenin Devamini Dinle`",
            f"3. **Anket Cikartmasi:** Soru: `{tag} gercekten bir kurtulus mu?` | Secenekler: [Kurtulus] / [Lanet]",
            "",
            "---",
            ""
        ])

    with open(markdown_path, "w", encoding="utf-8") as f:
        f.write("\n".join(md_lines))

    print(f"Coklu platform metinleri guncellendi: {markdown_path}")
    return True

if __name__ == "__main__":
    target = sys.argv[1] if len(sys.argv) > 1 else r"C:\Users\MrCoolice\Nextcloud\.Collectives\GECE LORE YouTube\03_BOLUMLER\EP01_Warhammer_Altin_Taht"
    process_episode_social_media(target)
