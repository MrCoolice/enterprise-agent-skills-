#!/usr/bin/env python3
"""
audio_ducking_mixer.py - Professional FFmpeg Sidechain Audio Ducking Engine (v2)
Gece Lore YouTube Production - Zero -6 dB Vocal Loss + True -14 LUFS Protection

Fixes over v1:
- Uses `amix=inputs=2:duration=first:dropout_transition=2:normalize=0` so mastered
  -14 LUFS vocals are NOT halved (-6 dB) when mixed with BGM.
- Actually computes sidechain compression ratio from `--duck-db` vs `--normal-db`.
- Applies gentle final `loudnorm=I=-14:TP=-1.5:LRA=10` safety ceiling to guarantee
  YouTube broadcast compliance.
"""

import os
import sys
import argparse
import subprocess


def run_audio_ducking(voice_path: str, bgm_path: str, output_path: str, duck_db: float = -24.0, normal_db: float = -16.0) -> bool:
    if not os.path.exists(voice_path):
        print(f"[ERROR] Voice file not found: {voice_path}")
        return False
    if not os.path.exists(bgm_path):
        print(f"[ERROR] BGM file not found: {bgm_path}")
        return False

    # Compute attenuation depth between normal_db and duck_db
    duck_delta = max(2.0, abs(normal_db - duck_db))
    ratio = min(20.0, max(3.0, round(duck_delta * 0.75, 1)))

    filter_complex = (
        f"[0:a]asplit=2[voice_main][voice_sc];"
        f"[1:a]volume={normal_db}dB[bgm_base];"
        f"[bgm_base][voice_sc]sidechaincompress=threshold=0.03:ratio={ratio}:attack=120:release=650:makeup=1[bgm_ducked];"
        f"[voice_main][bgm_ducked]amix=inputs=2:duration=first:dropout_transition=2:normalize=0,"
        f"loudnorm=I=-14:TP=-1.5:LRA=10[out]"
    )

    out_abs = os.path.abspath(output_path)
    out_dir = os.path.dirname(out_abs)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)

    ext = os.path.splitext(out_abs)[1].lower()
    cmd = [
        "ffmpeg", "-y",
        "-i", os.path.abspath(voice_path),
        "-stream_loop", "-1", "-i", os.path.abspath(bgm_path),
        "-filter_complex", filter_complex,
        "-map", "[out]",
    ]
    if ext == ".wav":
        cmd.extend(["-c:a", "pcm_s16le", "-ar", "48000", out_abs])
    else:
        cmd.extend(["-c:a", "libmp3lame", "-b:a", "320k", out_abs])

    print(f"[DUCKING v2] Normal BGM: {normal_db} dB | Duck Target: {duck_db} dB (ratio={ratio}) | normalize=0 + -14 LUFS")
    try:
        subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, encoding="utf-8", errors="ignore", check=True)
        print(f"[DUCKING v2] [OK] Mixed broadcast master created: {out_abs}")
        return True
    except subprocess.CalledProcessError as e:
        print(f"[ERROR] FFmpeg ducking failed:\n{(e.stderr or '')[-800:]}")
        return False


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="FFmpeg Sidechain Audio Ducking Mixer (v2)")
    parser.add_argument("--voice", required=True, help="Path to narration voiceover audio")
    parser.add_argument("--bgm", required=True, help="Path to background ambient music")
    parser.add_argument("--output", required=True, help="Path to output mixed audio (.mp3 or .wav)")
    parser.add_argument("--duck-db", type=float, default=-24.0, help="Target ducked BGM level during speech")
    parser.add_argument("--normal-db", type=float, default=-16.0, help="Normal BGM level during pauses")
    args = parser.parse_args()

    ok = run_audio_ducking(args.voice, args.bgm, args.output, args.duck_db, args.normal_db)
    sys.exit(0 if ok else 1)
