#!/usr/bin/env python3
"""
produce_episode.py - Master Single-Command Production Pipeline Orchestrator (v2)
Gece Lore YouTube - 100% Autonomous Local RTX NVENC Production Engine

Orchestrates all steps dynamically (zero hardcoded episodes):
1. Audits & Masters Raw Voice (-14 LUFS / -1.5 dBTP)
2. Applies Sidechain Audio Ducking (-24 dB music)
3. Renders 16:9 Landscape MP4 via multi-scene render_video_engine.py (NVIDIA NVENC)
4. Optionally renders 9:16 Vertical Shorts MP4(s) when --scenes-9x16 is provided
5. Lints Title & Thumbnail (title_thumb_linter.py --title ... --thumb ...)
6. Scores Hook & Generates Pinned Comment Debate Prompts (hook_scorer.py)

Usage:
  python produce_episode.py \
    --episode-dir "C:/Users/MrCoolice/Nextcloud/.Collectives/GECE LORE YouTube/03_BOLUMLER/EP02_Samurai_Jack_50_Yillik_Lanet" \
    --name "EP02_Samurai_Jack_50_Yillik_Lanet" \
    --voice "raw_kayit.m4a" \
    --bgm "dark_ambient.mp3" \
    --title "Samurai Jack: 50 Yillik Lanet ve Hic Yaslanmayan Savasci" \
    --thumb "50 YILLIK LANET"
"""

import sys
import os
import glob
import argparse
import subprocess

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PYTHON_EXE = sys.executable


def run_cmd(cmd, desc):
    print(f"\n[ORCHESTRATOR] >>> {desc}...")
    try:
        res = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, encoding="utf-8", errors="ignore", check=True)
        print(f"[ORCHESTRATOR] SUCCESS: {desc}")
        if res.stdout:
            lines = res.stdout.strip().split("\n")
            for line in lines[-6:]:
                print(f"   {line}")
        return True
    except subprocess.CalledProcessError as e:
        err_out = (e.stderr or e.stdout or "")[-600:]
        print(f"[ORCHESTRATOR] ERROR in {desc}:\n{err_out}")
        return False


def discover_scenes_json(episode_dir, explicit_path=None):
    if explicit_path:
        return os.path.abspath(explicit_path)
    candidates = [
        os.path.join(episode_dir, "scenes_16x9.json"),
        *sorted(glob.glob(os.path.join(episode_dir, "*_full_16x9.json"))),
        os.path.join(episode_dir, "scenes.json"),
    ]
    for path in candidates:
        if os.path.isfile(path):
            return path
    return None


def orchestrate_episode(
    episode_dir,
    episode_name,
    raw_voice=None,
    bgm_file=None,
    scenes_16x9=None,
    scenes_9x16=None,
    title=None,
    thumb_text=None,
    hook_text=None,
    topic=None,
    character=None,
):
    episode_dir = os.path.abspath(episode_dir)
    os.makedirs(episode_dir, exist_ok=True)

    mastered_voice = os.path.join(episode_dir, "mastered_ses.mp3")
    master_mix_bgm = os.path.join(episode_dir, "master_mix_bgm.mp3")

    # Step 1: Voice Mastering
    if raw_voice and os.path.exists(raw_voice):
        audit_script = os.path.join(SCRIPT_DIR, "audio_engineer_audit.py")
        run_cmd(
            [PYTHON_EXE, audit_script, "--input", raw_voice, "--output", mastered_voice],
            "1. Studio Voice Mastering (-14 LUFS / -1.5 dBTP)",
        )
    elif os.path.exists(mastered_voice):
        print(f"[ORCHESTRATOR] Using existing mastered voice: {mastered_voice}")
    else:
        print("[ORCHESTRATOR] SKIPPED voice step (no --voice provided and no mastered_ses.mp3 found).")

    # Step 2: Sidechain Audio Ducking
    if os.path.exists(mastered_voice) and bgm_file and os.path.exists(bgm_file):
        duck_script = os.path.join(SCRIPT_DIR, "audio_ducking_mixer.py")
        if os.path.exists(duck_script):
            run_cmd(
                [PYTHON_EXE, duck_script, "--voice", mastered_voice, "--bgm", bgm_file, "--output", master_mix_bgm],
                "2. Sidechain Audio Ducking (-24 dB)",
            )

    effective_audio = master_mix_bgm if os.path.exists(master_mix_bgm) else mastered_voice

    # Step 3: Multi-Scene 16:9 GPU Render (render_video_engine.py v2)
    render_script = os.path.join(SCRIPT_DIR, "render_video_engine.py")
    resolved_16x9 = discover_scenes_json(episode_dir, scenes_16x9)
    out_16x9 = os.path.join(episode_dir, f"{episode_name}_16x9.mp4")

    if resolved_16x9 and os.path.exists(effective_audio):
        cmd_16x9 = [
            PYTHON_EXE, render_script,
            "--scenes-json", resolved_16x9,
            "--audio", effective_audio,
            "--output", out_16x9,
        ]
        run_cmd(cmd_16x9, f"3. Rendering 16:9 Multi-Scene Full HD Video ({os.path.basename(resolved_16x9)})")
    else:
        print(f"[ORCHESTRATOR] SKIPPED 16:9 render (scenes_json={resolved_16x9}, audio_exists={os.path.exists(effective_audio)}).")

    # Step 4: Optional 9:16 Vertical Shorts Render
    out_9x16 = None
    if scenes_9x16 and os.path.isfile(scenes_9x16) and os.path.exists(effective_audio):
        out_9x16 = os.path.join(episode_dir, f"{episode_name}_9x16_SHORTS.mp4")
        cmd_9x16 = [
            PYTHON_EXE, render_script,
            "--scenes-json", os.path.abspath(scenes_9x16),
            "--audio", effective_audio,
            "--output", out_9x16,
            "--shorts",
        ]
        run_cmd(cmd_9x16, "4. Rendering 9:16 Vertical Shorts Video (NVIDIA NVENC)")

    # Step 5: Title and Thumbnail Linter (fixed --thumb flag)
    linter_script = os.path.join(SCRIPT_DIR, "title_thumb_linter.py")
    if title and os.path.exists(linter_script):
        cmd_lint = [PYTHON_EXE, linter_script, "--title", title]
        if thumb_text:
            cmd_lint.extend(["--thumb", thumb_text])
        run_cmd(cmd_lint, "5. Title & Thumbnail Linter")

    # Step 6: Hook Scorer & Pinned Comment Generator (fixed --character flag)
    hook_script = os.path.join(SCRIPT_DIR, "hook_scorer.py")
    if hook_text and os.path.exists(hook_script):
        cmd_hook = [PYTHON_EXE, hook_script, "--hook", hook_text]
        if topic:
            cmd_hook.extend(["--topic", topic])
        if character:
            cmd_hook.extend(["--character", character])
        run_cmd(cmd_hook, "6. Hook Scorer & Pinned Comment Generator")

    print("\n" + "=" * 60)
    print(f"[ORCHESTRATOR] EPISODE PIPELINE FINISHED: {episode_name}")
    if os.path.exists(out_16x9):
        print(f"   16:9 Video:   {out_16x9}")
    if out_9x16 and os.path.exists(out_9x16):
        print(f"   Shorts Video: {out_9x16}")
    print("=" * 60)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Gece Lore Master Single-Command Production Pipeline v2")
    parser.add_argument("--episode-dir", required=True, help="Path to episode folder")
    parser.add_argument("--name", required=True, help="Episode slug name")
    parser.add_argument("--voice", help="Path to raw voiceover file")
    parser.add_argument("--bgm", help="Path to background music file")
    parser.add_argument("--scenes-16x9", help="Path to 16:9 scenes JSON (auto-detected if omitted)")
    parser.add_argument("--scenes-9x16", help="Optional path to 9:16 Shorts scenes JSON")
    parser.add_argument("--title", help="Video title to lint (<= 60 chars)")
    parser.add_argument("--thumb", help="Thumbnail overlay text to lint (<= 4 words)")
    parser.add_argument("--hook", help="Cold-open hook sentence to score (>= 85)")
    parser.add_argument("--topic", help="Lore universe/topic for pinned comment debate")
    parser.add_argument("--character", help="Main character/event for pinned comment debate")

    args = parser.parse_args()
    orchestrate_episode(
        episode_dir=args.episode_dir,
        episode_name=args.name,
        raw_voice=args.voice,
        bgm_file=args.bgm,
        scenes_16x9=args.scenes_16x9,
        scenes_9x16=args.scenes_9x16,
        title=args.title,
        thumb_text=args.thumb,
        hook_text=args.hook,
        topic=args.topic,
        character=args.character,
    )
