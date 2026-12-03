#!/usr/bin/env python3
"""
sync_timeline_engine.py - Weighted Audio-Visual Duration & Scene Synchronizer (v2)
Gece Lore YouTube Production Pipeline - Millisecond Precision

Aligns visual assets (videos, 2.5D parallax clips, images) to the measured duration of
the narrator's voiceover using WEIGHTED scene durations (duration_sec or word count),
eliminating audio-visual drift caused by equal-length scene splitting.
"""

import os
import json
import glob
import argparse
import subprocess


def get_media_duration_seconds(file_path: str) -> float:
    if not os.path.exists(file_path):
        return 0.0
    cmd = [
        "ffprobe", "-v", "error",
        "-show_entries", "format=duration",
        "-of", "default=noprint_wrappers=1:nokey=1",
        os.path.abspath(file_path),
    ]
    try:
        res = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, check=True)
        return float(res.stdout.strip())
    except Exception as e:
        print(f"[WARNING] ffprobe failed for {file_path}: {e}")
        return 0.0


def compute_scene_weights(scenes: list) -> list:
    weights = []
    for sc in scenes:
        explicit = sc.get("duration_sec") or sc.get("duration_seconds") or sc.get("duration")
        if explicit and float(explicit) > 0:
            weights.append(float(explicit))
        else:
            text = sc.get("full_narration") or sc.get("narration_excerpt") or ""
            words = max(4, len(text.split()))
            weights.append(words / 1.9)
    return weights


def sync_assets_to_voice(voice_path: str, scenes_json_path: str, assets_dir: str, out_synced_path: str) -> bool:
    voice_dur = get_media_duration_seconds(voice_path)
    if voice_dur <= 0:
        print(f"[ERROR] Invalid or zero voice duration for: {voice_path}")
        return False

    scenes_dir = os.path.dirname(os.path.abspath(scenes_json_path))
    with open(scenes_json_path, "r", encoding="utf-8") as f:
        scenes = json.load(f)

    if not scenes:
        print("[ERROR] Scenes list is empty!")
        return False

    extensions = ("*.mp4", "*.mov", "*.jpg", "*.jpeg", "*.png", "*.webp")
    available_files = []
    if assets_dir and os.path.exists(assets_dir):
        for ext in extensions:
            available_files.extend(glob.glob(os.path.join(assets_dir, ext)))
            available_files.extend(glob.glob(os.path.join(assets_dir, "**", ext), recursive=True))
    available_files = sorted(set(os.path.abspath(p) for p in available_files if "_shorts" not in os.path.basename(p).lower()))

    weights = compute_scene_weights(scenes)
    total_weight = sum(weights) or len(scenes)

    print(f"[SYNC v2] Voiceover Duration: {voice_dur:.2f}s ({voice_dur/60:.2f} min) | Scenes: {len(scenes)} | Assets: {len(available_files)}")

    synced_scenes = []
    current_time = 0.0

    for idx, sc in enumerate(scenes):
        sid = int(sc.get("scene_id") or sc.get("scene_index") or (idx + 1))

        # Prefer explicit existing image/asset_file from scene record, else match by index
        explicit_asset = sc.get("image") or sc.get("asset_file")
        matched_asset = None
        if explicit_asset:
            cand = explicit_asset if os.path.isabs(explicit_asset) else os.path.join(scenes_dir, explicit_asset)
            if os.path.exists(cand):
                matched_asset = os.path.abspath(cand)
        if not matched_asset and available_files:
            matched_asset = available_files[idx] if idx < len(available_files) else available_files[idx % len(available_files)]
        if not matched_asset:
            matched_asset = explicit_asset or f"assets/scene_{sid:02d}.jpg"

        is_video = matched_asset.lower().endswith((".mp4", ".mov", ".mkv"))
        if idx == len(scenes) - 1:
            assigned_dur = round(max(1.0, voice_dur - current_time), 3)
        else:
            assigned_dur = round(max(2.0, voice_dur * (weights[idx] / total_weight)), 3)

        prompt = sc.get("image_prompt") or sc.get("ai_image_prompt") or sc.get("prompt") or ""
        synced_scenes.append({
            "scene_id": sid,
            "scene_index": sid,
            "start_time_sec": round(current_time, 3),
            "duration_sec": assigned_dur,
            "duration_seconds": assigned_dur,
            "end_time_sec": round(current_time + assigned_dur, 3),
            "image": matched_asset,
            "asset_file": matched_asset,
            "media_type": "video" if is_video else "image",
            "image_prompt": prompt,
            "sfx_cue": sc.get("sfx_cue", ""),
            "narration_excerpt": sc.get("narration_excerpt", ""),
        })
        current_time += assigned_dur

    with open(out_synced_path, "w", encoding="utf-8") as f:
        json.dump(synced_scenes, f, indent=2, ensure_ascii=False)

    print(f"[SYNC v2] [OK] Weighted timeline written -> {out_synced_path} (Total: {current_time:.2f}s == Voice: {voice_dur:.2f}s)")
    return True


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Gece Lore Weighted Audio-Visual Synchronizer (v2)")
    parser.add_argument("--voice", required=True, help="Path to mastered narration audio file")
    parser.add_argument("--scenes-json", required=True, help="Path to canonical scenes.json")
    parser.add_argument("--assets-dir", default="assets/", help="Directory containing scene images & clips")
    parser.add_argument("--out-synced", default="synced_scenes.json", help="Output path for synced timeline JSON")
    args = parser.parse_args()

    sync_assets_to_voice(args.voice, args.scenes_json, args.assets_dir, args.out_synced)
