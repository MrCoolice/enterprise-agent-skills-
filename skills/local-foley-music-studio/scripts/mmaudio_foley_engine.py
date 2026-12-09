#!/usr/bin/env python3
"""
mmaudio_foley_engine.py — Zero-Cost ($0) Local RTX 4070 Video-to-SFX Foley & Broadcast Mastering
Uses C:\\Projects\\MMAudio on 12 GB VRAM (downscales temp input to max 640px width for Vision Encoder),
generates synchronized SFX WAV, normalizes to -14 LUFS / -1.5 dBTP, muxes onto original untouched MP4,
and optionally emits a spectrogram PNG for Audio QA.
"""

import argparse
import os
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

MMAUDIO_DIR = Path(r"C:\Projects\MMAudio")
DEFAULT_PYTHON = Path(r"C:\Projects\ComfyUI_Setup\ComfyUI_windows_portable\python_embeded\python.exe")


def probe_duration(path: str) -> float:
    out = subprocess.check_output(
        [
            "ffprobe", "-v", "error", "-show_entries", "format=duration",
            "-of", "default=noprint_wrappers=1:nokey=1", path,
        ],
        text=True,
    ).strip()
    return float(out)


def main():
    parser = argparse.ArgumentParser(description="Local RTX 4070 MMAudio Foley & -14 LUFS Muxer")
    parser.add_argument("--video", required=True, help="Source MP4 path (1080p/4K kept untouched)")
    parser.add_argument("--prompt", required=True, help="SFX/Foley prompt description")
    parser.add_argument("--negative", default="music, singing, speech, muffled static, distortion")
    parser.add_argument("--variant", default="large_44k_v2", choices=["small_16k", "small_44k", "medium_44k", "large_44k", "large_44k_v2"])
    parser.add_argument("--steps", type=int, default=25)
    parser.add_argument("--cfg", type=float, default=4.5)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--sfx-gain", type=float, default=1.0, help="Pre-loudnorm gain adjustment")
    parser.add_argument("--output", required=True, help="Final mastered MP4 output path")
    parser.add_argument("--spec-qa", default="", help="Optional spectrogram QA PNG output path")
    args = parser.parse_args()

    src_video = Path(args.video).resolve()
    if not src_video.exists():
        raise FileNotFoundError(f"Video not found: {src_video}")
    if not MMAUDIO_DIR.exists():
        raise FileNotFoundError(f"MMAudio repo not found at {MMAUDIO_DIR}")

    dur = probe_duration(str(src_video))
    print(f"[MMAUDIO] Source duration: {dur:.2f}s | Variant: {args.variant}", flush=True)

    py_exe = str(DEFAULT_PYTHON if DEFAULT_PYTHON.exists() else Path(sys.executable))
    tmp_dir = Path(tempfile.mkdtemp(prefix="mmaudio_foley_"))

    try:
        # 1. Downscale to <=640px wide so vision encoder never spikes 12GB VRAM
        proxy_mp4 = tmp_dir / "proxy_640.mp4"
        subprocess.run(
            [
                "ffmpeg", "-y", "-i", str(src_video),
                "-vf", "scale='min(640,iw)':-2:flags=bilinear",
                "-an", "-c:v", "libx264", "-preset", "ultrafast", "-crf", "20",
                str(proxy_mp4),
            ],
            check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        )

        # 2. Run MMAudio demo.py via runpy so Windows embedded python3xx._pth never blocks PYTHONPATH
        mma_out = tmp_dir / "mma_out"
        mma_out.mkdir(parents=True, exist_ok=True)
        demo_argv = [
            str(MMAUDIO_DIR / "demo.py"),
            "--variant", args.variant,
            "--video", str(proxy_mp4),
            "--prompt", args.prompt,
            "--negative_prompt", args.negative,
            "--duration", f"{dur:.2f}",
            "--cfg_strength", str(args.cfg),
            "--num_steps", str(args.steps),
            "--seed", str(args.seed),
            "--skip_video_composite",
            "--output", str(mma_out),
        ]
        runner_code = "\n".join([
            "import sys, runpy, wave, pathlib, numpy as np, torchaudio",
            "def _safe_save(uri, src, sr, **kw):",
            "    arr = src.detach().cpu().float().numpy()",
            "    arr = arr.T if arr.ndim == 2 else arr",
            "    try:",
            "        import soundfile as sf",
            "        sf.write(str(uri), arr, int(sr))",
            "        return",
            "    except Exception:",
            "        pass",
            "    p = pathlib.Path(str(uri)).with_suffix('.wav')",
            "    pcm = (np.clip(arr, -1.0, 1.0) * 32767.0).astype(np.int16)",
            "    ch = 1 if pcm.ndim == 1 else pcm.shape[1]",
            "    with wave.open(str(p), 'wb') as wf:",
            "        wf.setnchannels(ch)",
            "        wf.setsampwidth(2)",
            "        wf.setframerate(int(sr))",
            "        wf.writeframes(pcm.tobytes())",
            "torchaudio.save = _safe_save",
            f"sys.path.insert(0, {repr(str(MMAUDIO_DIR))})",
            f"sys.argv = {repr(demo_argv)}",
            f"runpy.run_path({repr(str(MMAUDIO_DIR / 'demo.py'))}, run_name='__main__')",
        ])
        cmd = [py_exe, "-c", runner_code]
        t0 = time.time()
        print(f"[MMAUDIO] Synthesizing frame-synced SFX on RTX 4070...", flush=True)
        subprocess.run(cmd, cwd=str(MMAUDIO_DIR), check=True)
        print(f"[MMAUDIO] Foley generation finished in {time.time() - t0:.1f}s", flush=True)

        flac_or_wav = list(mma_out.glob("*.flac")) + list(mma_out.glob("*.wav"))
        if not flac_or_wav:
            raise RuntimeError(f"No audio generated by MMAudio in {mma_out}")
        raw_audio = flac_or_wav[0]

        # 3. Broadcast mastering (-14 LUFS / -1.5 dBTP) + exact trim/pad to source video duration
        master_wav = tmp_dir / "sfx_master.wav"
        af = (
            f"aresample=48000,highpass=f=35,volume={args.sfx_gain},"
            f"apad,atrim=0:{dur:.3f},afade=t=in:st=0:d=0.05,afade=t=out:st={max(0, dur - 0.12):.3f}:d=0.12,"
            f"loudnorm=I=-14.0:TP=-1.5:LRA=8"
        )
        subprocess.run(
            ["ffmpeg", "-y", "-i", str(raw_audio), "-af", af, "-ar", "48000", "-ac", "2", "-c:a", "pcm_s16le", str(master_wav)],
            check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        )

        # 4. Mux untouched original 1080p/4K video stream with mastered SFX
        out_mp4 = Path(args.output).resolve()
        out_mp4.parent.mkdir(parents=True, exist_ok=True)
        subprocess.run(
            [
                "ffmpeg", "-y", "-i", str(src_video), "-i", str(master_wav),
                "-map", "0:v:0", "-map", "1:a:0",
                "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
                "-shortest", "-movflags", "+faststart", str(out_mp4),
            ],
            check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        )

        # 5. Optional Spectrogram QA image
        if args.spec_qa:
            spec_path = Path(args.spec_qa).resolve()
            spec_path.parent.mkdir(parents=True, exist_ok=True)
            subprocess.run(
                ["ffmpeg", "-y", "-i", str(master_wav), "-lavfi", "showspectrumpic=s=1000x320:legend=0:color=intensity", str(spec_path)],
                check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
            )

        size_mb = out_mp4.stat().st_size / (1024 * 1024)
        print(f"[SUCCESS] Saved Foley-mastered video: {out_mp4} ({size_mb:.2f} MB)", flush=True)
    finally:
        shutil.rmtree(tmp_dir, ignore_errors=True)


if __name__ == "__main__":
    main()
