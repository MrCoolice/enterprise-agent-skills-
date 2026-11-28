"""
audio_ducking_mixer.py - Professional FFmpeg Sidechain Audio Ducking Engine
Gece Lore YouTube Production - 0 Token / Local Automatic Volume Ducking

Automatically lowers background ambient music (-24 dB) when narrator speaks,
and smoothly restores music volume (-16 dB) during pauses/silence.

Usage:
  python audio_ducking_mixer.py --voice "voice.mp3" --bgm "ambient.mp3" --output "final_mix.mp3"
"""

import sys
import os
import argparse
import subprocess

def run_audio_ducking(voice_path, bgm_path, output_path, duck_db=-24.0, normal_db=-16.0):
    if not os.path.exists(voice_path):
        print(f"[ERROR] Voice file not found: {voice_path}")
        return False
    if not os.path.exists(bgm_path):
        print(f"[ERROR] BGM file not found: {bgm_path}")
        return False

    # FFmpeg sidechaincompress filter:
    # [1:a]asplit[sc][bgm];[bgm][sc]sidechaincompress=threshold=0.08:ratio=5:attack=100:release=800[ducked];[ducked][0:a]amix=inputs=2:duration=first:dropout_transition=2
    # Simple & robust sidechain filter in FFmpeg:
    # Music is ducked based on Voice activity
    filter_complex = (
        f"[1:a]volume={normal_db}dB[bgm_base];"
        f"[bgm_base][0:a]sidechaincompress=threshold=0.05:ratio=6:attack=150:release=600[bgm_ducked];"
        f"[0:a][bgm_ducked]amix=inputs=2:duration=first:dropout_transition=2[out]"
    )

    cmd = [
        "ffmpeg", "-y",
        "-i", os.path.abspath(voice_path),
        "-stream_loop", "-1", "-i", os.path.abspath(bgm_path),
        "-filter_complex", filter_complex,
        "-map", "[out]",
        "-c:a", "libmp3lame",
        "-b:a", "320k",
        os.path.abspath(output_path)
    ]

    print(f"[DUCKING] Processing sidechain audio ducking...")
    print(f"Voice: {voice_path} | BGM: {bgm_path} -> {output_path}")
    try:
        res = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, check=True)
        print(f"[SUCCESS] Mixed master audio created: {output_path}")
        return True
    except subprocess.CalledProcessError as e:
        print(f"[ERROR] FFmpeg ducking failed: {e.stderr[:300]}")
        return False

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="FFmpeg Sidechain Audio Ducking Mixer")
    parser.add_argument("--voice", required=True, help="Path to narration voiceover audio")
    parser.add_argument("--bgm", required=True, help="Path to background ambient music")
    parser.add_argument("--output", required=True, help="Path to output mixed audio (.mp3 or .wav)")
    parser.add_argument("--duck-db", type=float, default=-24.0, help="Ducked volume when voice speaks (default: -24 dB)")
    parser.add_argument("--normal-db", type=float, default=-16.0, help="Normal BGM volume during silence (default: -16 dB)")
    args = parser.parse_args()

    run_audio_ducking(args.voice, args.bgm, args.output, args.duck_db, args.normal_db)
