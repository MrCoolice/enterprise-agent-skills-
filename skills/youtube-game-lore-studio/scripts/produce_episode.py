"""
produce_episode.py - Master Single-Command Production Pipeline Orchestrator
Gece Lore YouTube - 100% Autonomous Zero-Command Video Production Engine

Orchestrates all steps automatically:
1. Audits & Masters Raw Voice (-14 LUFS)
2. Applies Sidechain Audio Ducking (-24 dB music)
3. Measures Audio Duration & Perfectly Synchronizes Timeline
4. Directly Renders 16:9 Landscape MP4 (NVIDIA NVENC, Ken Burns, -14 LUFS)
5. Directly Renders 9:16 Vertical Shorts MP4 (NVIDIA NVENC)
6. Lints Title & Thumbnail
7. Generates Pinned Comment Debate Question

Usage:
  python produce_episode.py --episode-dir "C:/Users/MrCoolice/Nextcloud/.Collectives/GECE LORE YouTube/03_BOLUMLER/EP01_ILK_BOLUM" --name "EP01_Altin_Tahtin_Kurbanlari"
"""

import sys
import os
import argparse
import subprocess
import json

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))

def run_cmd(cmd, desc):
    print(f"\n[ORCHESTRATOR] >>> {desc}...")
    try:
        res = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, check=True)
        print(f"[ORCHESTRATOR] SUCCESS: {desc}")
        if res.stdout:
            lines = res.stdout.strip().split("\n")
            for l in lines[-3:]:
                print(f"   {l}")
        return True
    except subprocess.CalledProcessError as e:
        print(f"[ORCHESTRATOR] ERROR in {desc}: {e.stderr[:400]}")
        return False

def orchestrate_episode(episode_dir, episode_name, raw_voice=None, bgm_file=None):
    episode_dir = os.path.abspath(episode_dir)
    assets_dir = os.path.join(episode_dir, "assets")
    os.makedirs(assets_dir, exist_ok=True)

    mastered_voice = os.path.join(episode_dir, "mastered_ses.mp3")
    master_mix_bgm = os.path.join(episode_dir, "master_mix_bgm.mp3")
    scenes_json = os.path.join(episode_dir, "scenes.json")

    # Step A: Voice Mastering (If raw voice provided)
    if raw_voice and os.path.exists(raw_voice):
        audit_script = os.path.join(SCRIPT_DIR, "audio_engineer_audit.py")
        run_cmd(["python", audit_script, "--input", raw_voice, "--output", mastered_voice], "1. Studio Voice Mastering (-14 LUFS)")
    elif os.path.exists(mastered_voice):
        print(f"[ORCHESTRATOR] Using existing mastered voice: {mastered_voice}")

    # Step B: Audio Ducking Mixer
    if os.path.exists(mastered_voice) and bgm_file and os.path.exists(bgm_file):
        duck_script = os.path.join(SCRIPT_DIR, "audio_ducking_mixer.py")
        run_cmd(["python", duck_script, "--voice", mastered_voice, "--bgm", bgm_file, "--output", master_mix_bgm], "2. Sidechain Audio Ducking (-24 dB)")

    effective_audio = master_mix_bgm if os.path.exists(master_mix_bgm) else mastered_voice

    # Step C: Render 16:9 Landscape MP4 Video
    img_main = os.path.join(assets_dir, "warhammer_throne_main.jpg")
    img_shorts = os.path.join(assets_dir, "warhammer_throne_shorts.jpg")
    render_script = os.path.join(SCRIPT_DIR, "render_video_engine.py")

    out_16x9 = os.path.join(episode_dir, f"{episode_name}_16x9.mp4")
    out_9x16 = os.path.join(episode_dir, f"{episode_name}_9x16_SHORTS.mp4")

    if os.path.exists(img_main) and os.path.exists(effective_audio):
        cmd_16x9 = [
            "python", render_script,
            "--image", img_main,
            "--audio", effective_audio,
            "--output", out_16x9
        ]
        run_cmd(cmd_16x9, "3. Rendering 16:9 Landscape Full HD Video (NVIDIA NVENC)")

    if os.path.exists(img_shorts) and os.path.exists(effective_audio):
        cmd_9x16 = [
            "python", render_script,
            "--image", img_shorts,
            "--audio", effective_audio,
            "--output", out_9x16,
            "--shorts"
        ]
        run_cmd(cmd_9x16, "4. Rendering 9:16 Vertical Shorts Video (NVIDIA NVENC)")

    # Step D: Title and Thumbnail Linter
    linter_script = os.path.join(SCRIPT_DIR, "title_thumb_linter.py")
    if os.path.exists(linter_script):
        run_cmd([
            "python", linter_script,
            "--title", "Altın Tahtın Gizlenen Gerçeği: Her Gün Kurban Edilen 1.000 Masum Ruh",
            "--thumb-text", "1.000 Ruh / Korkunç Sır"
        ], "5. Title & Thumbnail Linter")

    # Step E: Hook Scorer & Debate Question
    hook_script = os.path.join(SCRIPT_DIR, "hook_scorer.py")
    if os.path.exists(hook_script):
        hook_text = "Galaksinin en parlak ışığı, her gün bin masum insanın çığlıklarıyla besleniyor."
        run_cmd([
            "python", hook_script,
            "--hook", hook_text,
            "--topic", "Warhammer 40K Altın Taht"
        ], "6. Hook Scorer & Pinned Comment Generator")

    print("\n" + "=" * 60)
    print(f"[ORCHESTRATOR] EPISODE PRODUCTION COMPLETED!")
    print(f"   16:9 Video:  {out_16x9}")
    print(f"   Shorts Video: {out_9x16}")
    print("=" * 60)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Master Single-Command Production Pipeline")
    parser.add_argument("--episode-dir", required=True, help="Path to episode folder")
    parser.add_argument("--name", required=True, help="Episode slug name")
    parser.add_argument("--voice", help="Path to raw voiceover file")
    parser.add_argument("--bgm", help="Path to background music file")

    args = parser.parse_args()
    orchestrate_episode(
        episode_dir=args.episode_dir,
        episode_name=args.name,
        raw_voice=args.voice,
        bgm_file=args.bgm
    )
