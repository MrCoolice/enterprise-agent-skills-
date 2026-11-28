import json
import sys
import argparse
import re

SCENE_TYPES = ["Cinematic B-Roll", "Blender 2.5D Parallax", "Parchment Map", "Dark Atmospheric AI Still", "Macro Detail"]

DEFAULT_SFX = [
    "deep ambient wind howl",
    "soft torch fire crackle",
    "distant church bell tolling",
    "ancient parchment rustling",
    "low cinematic sub-bass drone",
    "heavy footsteps echoing in stone hall",
    "gentle rain against stone window",
    "subtle heartbeat pulse"
]

def generate_shot_list(script_text, topic_title="Ancient Lore"):
    paragraphs = [p.strip() for p in script_text.split("\n\n") if p.strip() and not p.startswith("#")]
    shots = []
    
    current_time_sec = 0
    sfx_idx = 0
    
    for i, p in enumerate(paragraphs):
        # calculate approximate duration (~115 words per min = ~1.9 words per sec)
        words = len(p.split())
        dur_sec = max(8, round(words / 1.9))
        
        scene_type = SCENE_TYPES[i % len(SCENE_TYPES)]
        sfx = DEFAULT_SFX[sfx_idx % len(DEFAULT_SFX)]
        sfx_idx += 1
        
        prompt = (
            f"Dark gothic cinematic illustration for {topic_title}, {scene_type.lower()}, "
            f"obsidian black atmosphere #0B0C10, dramatic golden rim light, hyper-detailed, "
            f"volumetric dust, 8k resolution, bedtime gloomy mood, masterpiece, no text --ar 16:9"
        )
        
        shot = {
            "scene_id": i + 1,
            "start_time_sec": current_time_sec,
            "duration_sec": dur_sec,
            "scene_type": scene_type,
            "narration_excerpt": p[:90] + ("..." if len(p) > 90 else ""),
            "ai_image_prompt": prompt,
            "sfx_cue": sfx
        }
        shots.append(shot)
        current_time_sec += dur_sec
        
    return shots

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Gece Lore Otomatik Çekim Listesi & SFX Planlayıcı")
    parser.add_argument("--script-file", help="Senaryo txt/md dosyası yolu")
    parser.add_argument("--topic", default="Karanlık Hikaye", help="Bölüm konusu")
    parser.add_argument("--out-json", help="Çıktı JSON dosyası")
    args = parser.parse_args()
    
    sample_text = (
        "Zifiri karanlığın ortasında, sadece tek bir meşalenin titrek alevi titriyordu.\n\n"
        "Kadim kütüphanenin tozlu rafları arasında fısıldanan bu isim, krallıkların çöküşüne şahit olmuştu.\n\n"
        "Oysa başlangıçta her şey saf bir fedakarlık gibi görünüyordu. Kimse yaklaşan felaketi sezmemişti.\n\n"
        "Karanlık asla yok olmaz. Sadece bir sonraki zayıf ruhun kapısını çalana kadar derin uykusuna çekilir."
    )
    
    text = sample_text
    if args.script_file:
        with open(args.script_file, "r", encoding="utf-8") as f:
            text = f.read()
            
    res = generate_shot_list(text, args.topic)
    
    if args.out_json:
        with open(args.out_json, "w", encoding="utf-8") as f:
            json.dump(res, f, ensure_ascii=False, indent=2)
        print(f"✅ Çekim listesi {args.out_json} dosyasına kaydedildi.")
    else:
        print("\n" + "=" * 65)
        print(f"🎬 GECE LORE OTOMATİK ÇEKİM LİSTESİ ({len(res)} Sahne)")
        print("=" * 65)
        for s in res:
            print(f"\n[Sahne {s['scene_id']}] Süre: ~{s['duration_sec']}sn | Tür: {s['scene_type']}")
            print(f"  🎙️ Metin: \"{s['narration_excerpt']}\"")
            print(f"  🎨 AI Görsel Promptu: {s['ai_image_prompt']}")
            print(f"  🎧 SFX Efekti: {s['sfx_cue']}")
        print("=" * 65 + "\n")
