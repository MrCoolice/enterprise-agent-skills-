#!/usr/bin/env python3
"""
shot_list_generator.py - Gece Lore Canonical Shot List & Scene Planner (v2)
Parses a narration Markdown/text script into the unified Gece Lore scenes.json schema
compatible with comfyui_batch_generate.py, sync_timeline_engine.py, and render_video_engine.py.
Filters out headings, stage/music cues (*(Muzik:...)*, [MUZIK...]), horizontal rules, and tables.
"""

import json
import re
import argparse

SCENE_TYPES = [
    "Cinematic B-Roll",
    "Blender 2.5D Parallax",
    "Parchment Map",
    "Dark Atmospheric AI Still",
    "Macro Detail",
]

DEFAULT_SFX = [
    "deep ambient wind howl",
    "soft torch fire crackle",
    "distant temple bell tolling",
    "ancient parchment rustling",
    "low cinematic sub-bass drone",
    "heavy footsteps echoing in stone hall",
    "gentle rain against stone window",
    "subtle heartbeat pulse",
]

STYLE_PRESETS = {
    "gotik": (
        "dark gothic cinematic concept art, aged oil painting texture, "
        "low-key chiaroscuro lighting, obsidian shadows #0B0C10, antique gold rim light, "
        "volumetric dust, 8k, no text, no watermark"
    ),
    "oyun": (
        "grimdark cinematic game concept art, brutalist monumental scale, "
        "Panavision 35mm anamorphic, deep chiaroscuro shadows, embers and rain haze, "
        "tactile weathered textures, 8k, no text, no watermark"
    ),
    "film": (
        "35mm Kodak 5247 film still, Panavision C-series anamorphic lens, "
        "atmospheric haze, monolithic cinematic composition, high-contrast rim light, "
        "practical film grain, 8k, no text, no watermark"
    ),
    "dizi": (
        "prestige cinematic TV cinematography, moody nocturnal atmosphere, "
        "16mm subtle film grain, desaturated cold shadows with warm practical light, "
        "wide establishing composition, 8k, no text, no watermark"
    ),
    "samurai": (
        "moody stylized feudal noir illustration, Genndy Tartakovsky painterly minimalism "
        "meets dark ukiyo-e ink wash, dramatic obsidian silhouettes, crimson and amber highlights, "
        "rainy misty wasteland, 8k cinematic widescreen, no text, no watermark"
    ),
    "astronomi": (
        "hyper-realistic deep space astrophysics visualization, true vacuum pitch black #000000, "
        "gravitational lensing light arcs, faint plasma nebula shimmer, monumental cosmic scale, "
        "8k IMAX framing, no text, no watermark"
    ),
    "kitap": (
        "classic dark literary oil painting illustration, flickering lantern light, "
        "aged parchment atmosphere, misty Victorian shadows, contemplative painterly realism, "
        "8k, no text, no watermark"
    ),
}


def is_spoken_paragraph(paragraph: str) -> bool:
    p = paragraph.strip()
    if not p:
        return False
    if p.startswith(("#", "---", "===", "|", ">", "```")):
        return False
    # Ignore pure stage/music/audio cue lines like *(Muzik: ...)* or [MUZIK ...]
    if re.fullmatch(r"[\*_\s]*[\(\[].*?[\)\]][\*_\s]*", p, flags=re.DOTALL):
        return False
    # Ignore top-of-script metadata blocks like "**Evren / Sutun:** ..." or "**Hedef Sure:** ..."
    lines = [ln.strip() for ln in p.splitlines() if ln.strip()]
    if lines and all(re.match(r"^\*\*[^*]+:\*\*", ln) for ln in lines):
        return False
    # Strip markdown emphasis to verify real words exist
    plain = re.sub(r"[\*_`#>]", "", p).strip()
    return len(plain.split()) >= 3


def generate_shot_list(script_text: str, topic_title: str = "Ancient Lore", style: str = "gotik"):
    raw_blocks = re.split(r"\r?\n\s*\r?\n", script_text)
    paragraphs = [p.strip() for p in raw_blocks if is_spoken_paragraph(p)]

    style_dna = STYLE_PRESETS.get(style.lower(), STYLE_PRESETS["gotik"])
    shots = []
    current_time_sec = 0

    for i, p in enumerate(paragraphs):
        sid = i + 1
        words = len(p.split())
        # ~115 words/min (~1.9 words/sec) bedtime storytelling pace
        dur_sec = max(6, round(words / 1.9))
        scene_type = SCENE_TYPES[i % len(SCENE_TYPES)]
        sfx = DEFAULT_SFX[i % len(DEFAULT_SFX)]
        excerpt = p[:96] + ("..." if len(p) > 96 else "")

        prompt = (
            f"Scene: {topic_title}, {scene_type.lower()} atmosphere illustrating '{excerpt}'. "
            f"Style: {style_dna}"
        )

        shots.append({
            "scene_id": sid,
            "start_time_sec": current_time_sec,
            "duration_sec": dur_sec,
            "scene_type": scene_type,
            "narration_excerpt": excerpt,
            "full_narration": p,
            "image_prompt": prompt,
            "ai_image_prompt": prompt,
            "asset_file": f"assets/scene_{sid:02d}.jpg",
            "shorts_file": f"assets/scene_{sid:02d}_shorts.jpg",
            "sfx_cue": sfx,
        })
        current_time_sec += dur_sec

    return shots


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Gece Lore Canonical Shot List & SFX Planner (v2)")
    parser.add_argument("--script-file", required=True, help="Path to SENARYO.md / txt file")
    parser.add_argument("--topic", default="Gece Lore", help="Episode topic / universe")
    parser.add_argument(
        "--style",
        choices=list(STYLE_PRESETS.keys()),
        default="gotik",
        help="Visual pillar DNA preset",
    )
    parser.add_argument("--out-json", help="Output canonical scenes.json path")
    args = parser.parse_args()

    with open(args.script_file, "r", encoding="utf-8") as f:
        text = f.read()

    res = generate_shot_list(text, args.topic, args.style)

    if args.out_json:
        with open(args.out_json, "w", encoding="utf-8") as f:
            json.dump(res, f, ensure_ascii=False, indent=2)
        total_dur = sum(s["duration_sec"] for s in res)
        print(f"[SHOT LIST v2] Saved {len(res)} scenes (~{total_dur/60:.1f} min) -> {args.out_json}")
    else:
        for s in res[:10]:
            print(f"[S{s['scene_id']:02d} | {s['duration_sec']}s | {s['scene_type']}] {s['narration_excerpt']}")
        print(f"Total scenes: {len(res)}")
