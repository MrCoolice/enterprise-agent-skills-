"""
sync_timeline_engine.py - Audio-Visual Duration & Scene Synchronizer
Gece Lore YouTube Production Pipeline - Zero Token / Millisecond Precision

Aligns visual assets (videos, 2.5D parallax clips, images) and ambient BGM exactly 
to the real measured duration of the narrator's voiceover.

Usage:
  python sync_timeline_engine.py --voice "mastered_voice.mp3" --scenes-json "scenes.json" --assets-dir "assets/" --out-synced "synced_scenes.json"
"""

import sys
import os
import json
import argparse
import subprocess
import glob

def get_media_duration_seconds(file_path):
    """Measures precise media duration using ffprobe."""
    if not os.path.exists(file_path):
        return 0.0
    cmd = [
        "ffprobe", "-v", "error",
        "-show_entries", "format=duration",
        "-of", "default=noprint_wrappers=1:nokey=1",
        os.path.abspath(file_path)
    ]
    try:
        res = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, check=True)
        return float(res.stdout.strip())
    except Exception as e:
        print(f"[WARNING] ffprobe failed for {file_path}: {e}")
        return 0.0

def sync_assets_to_voice(voice_path, scenes_json_path, assets_dir, out_synced_path):
    voice_dur = get_media_duration_seconds(voice_path)
    if voice_dur <= 0:
        print(f"[ERROR] Invalid or zero voice duration for: {voice_path}")
        return False

    with open(scenes_json_path, "r", encoding="utf-8") as f:
        scenes = json.load(f)

    if not scenes:
        print("[ERROR] Scenes list is empty!")
        return False

    total_scenes = len(scenes)
    # Calculate exact duration per scene so visual timeline matches voice timeline 100%
    base_scene_dur = voice_dur / total_scenes

    # Scan available media assets in assets_dir
    extensions = ("*.mp4", "*.mov", "*.jpg", "*.jpeg", "*.png", "*.webp")
    available_files = []
    if os.path.exists(assets_dir):
        for ext in extensions:
            available_files.extend(glob.glob(os.path.join(assets_dir, ext)))
            available_files.extend(glob.glob(os.path.join(assets_dir, "**", ext)))
    
    # Sort files naturally
    available_files = sorted(list(set(available_files)))

    print(f"[SYNC] Voiceover Duration: {voice_dur:.2f} seconds ({voice_dur/60:.2f} mins)")
    print(f"[SYNC] Total Scenes: {total_scenes} | Exact Target Duration per Scene: {base_scene_dur:.2f}s")
    print(f"[SYNC] Available Asset Files in Library: {len(available_files)}")

    synced_scenes = []
    current_time = 0.0

    for idx, sc in enumerate(scenes):
        # Match an asset file if available, or keep scene's image path
        if idx < len(available_files):
            matched_asset = os.path.abspath(available_files[idx])
        else:
            # Loop assets or use fallback
            matched_asset = os.path.abspath(available_files[idx % max(1, len(available_files))]) if available_files else sc.get("image", "placeholder.jpg")

        # Check if asset is a video
        is_video = matched_asset.lower().endswith((".mp4", ".mov"))
        asset_dur = get_media_duration_seconds(matched_asset) if is_video else base_scene_dur

        # If asset is shorter than base_scene_dur, CapCut will loop/freeze or we use base_scene_dur
        assigned_dur = round(base_scene_dur, 3)
        if idx == total_scenes - 1:
            # Adjust last scene to eliminate rounding discrepancies
            assigned_dur = round(voice_dur - current_time, 3)

        synced_item = {
            "scene_index": idx + 1,
            "start_time_seconds": round(current_time, 3),
            "duration_seconds": assigned_dur,
            "end_time_seconds": round(current_time + assigned_dur, 3),
            "image": matched_asset,
            "media_type": "video" if is_video else "image",
            "prompt": sc.get("prompt", ""),
            "sfx_cue": sc.get("sfx_cue", ""),
            "scene_description": sc.get("scene_description", "")
        }
        synced_scenes.append(synced_item)
        current_time += assigned_dur

    with open(out_synced_path, "w", encoding="utf-8") as f:
        json.dump(synced_scenes, f, indent=2, ensure_ascii=False)

    print(f"[SUCCESS] Perfectly synchronized timeline written to: {out_synced_path}")
    print(f"[TIMELINE] Voice: {voice_dur:.2f}s == Visual Timeline: {current_time:.2f}s (100% Match)")
    return True

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Synchronize scenes and assets duration to voiceover")
    parser.add_argument("--voice", required=True, help="Path to mastered narration audio file")
    parser.add_argument("--scenes-json", required=True, help="Path to initial scenes JSON plan")
    parser.add_argument("--assets-dir", default="assets/", help="Directory containing images, B-roll & parallax MP4s")
    parser.add_argument("--out-synced", default="synced_scenes.json", help="Output path for synced scenes JSON")
    args = parser.parse_args()

    sync_assets_to_voice(args.voice, args.scenes_json, args.assets_dir, args.out_synced)
