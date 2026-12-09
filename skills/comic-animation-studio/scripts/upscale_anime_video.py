#!/usr/bin/env python3
"""
upscale_anime_video.py — Razor-Sharp RealESRGAN_x4plus_anime_6B.pth Video Upscaler
Upscales low-res 640x368 Wan 2.2 comic/anime MP4 clips cleanly to 1920x1080 H.264 NVENC
without softening inked contours or halftone dots (torch.set_grad_enabled(False)).
"""

import argparse
import asyncio
import gc
import os
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

os.environ.pop("PYTORCH_CUDA_ALLOC_CONF", None)
COMFY_ROOT = r"C:\Projects\ComfyUI_Setup\ComfyUI_windows_portable\ComfyUI"
sys.path.insert(0, COMFY_ROOT)

import numpy as np
from PIL import Image
import torch
torch.set_grad_enabled(False)
import nodes


def probe_fps_duration(path: str):
    out = subprocess.check_output(
        [
            "ffprobe", "-v", "error", "-select_streams", "v:0",
            "-show_entries", "stream=r_frame_rate,duration",
            "-of", "default=noprint_wrappers=1:nokey=1", path,
        ],
        text=True,
    ).strip().splitlines()
    num, den = out[0].split("/")
    fps = float(num) / float(den)
    return fps


def main():
    parser = argparse.ArgumentParser(description="RealESRGAN Anime 4x ComfyUI Video Upscaler")
    parser.add_argument("--input", required=True, help="Input MP4 clip")
    parser.add_argument("--output", required=True, help="Output upscaled 1080p MP4")
    parser.add_argument("--model", default="RealESRGAN_x4plus_anime_6B.pth")
    parser.add_argument("--target-width", type=int, default=1920)
    parser.add_argument("--target-height", type=int, default=1080)
    args = parser.parse_args()

    src = Path(args.input).resolve()
    if not src.exists():
        raise FileNotFoundError(f"Input video not found: {src}")

    t0 = time.time()
    fps = probe_fps_duration(str(src))
    asyncio.run(nodes.init_extra_nodes())

    loader_cls = nodes.NODE_CLASS_MAPPINGS["UpscaleModelLoader"]
    upscale_cls = nodes.NODE_CLASS_MAPPINGS["ImageUpscaleWithModel"]

    up_loader = loader_cls()
    load_fn = getattr(up_loader, up_loader.FUNCTION)
    up_model = load_fn(args.model)[0]

    upscaler = upscale_cls()
    up_fn = getattr(upscaler, upscaler.FUNCTION)

    tmp_dir = Path(tempfile.mkdtemp(prefix="esrgan_anime_"))
    in_dir = tmp_dir / "in"
    out_dir = tmp_dir / "out"
    in_dir.mkdir()
    out_dir.mkdir()

    try:
        subprocess.run(
            ["ffmpeg", "-y", "-i", str(src), str(in_dir / "%05d.png")],
            check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        )
        frames = sorted(in_dir.glob("*.png"))
        print(f"[UPSCALER] Upscaling {len(frames)} frames via {args.model} on RTX 4070...", flush=True)

        for idx, fp in enumerate(frames, 1):
            arr = np.array(Image.open(fp).convert("RGB")).astype(np.float32) / 255.0
            t_in = torch.from_numpy(arr)[None,]
            res = up_fn(up_model, t_in)
            up_tensor = res.result[0] if hasattr(res, "result") else res[0]
            out_arr = (up_tensor[0].detach().cpu().numpy() * 255.0).clip(0, 255).astype(np.uint8)
            Image.fromarray(out_arr).save(out_dir / fp.name)
            if idx % 15 == 0 or idx == len(frames):
                print(f"[UPSCALER] Frame {idx}/{len(frames)}", flush=True)

        out_mp4 = Path(args.output).resolve()
        out_mp4.parent.mkdir(parents=True, exist_ok=True)
        vf = f"scale={args.target_width}:{args.target_height}:flags=lanczos,format=yuv420p"
        subprocess.run(
            [
                "ffmpeg", "-y", "-framerate", f"{fps:.4f}",
                "-i", str(out_dir / "%05d.png"),
                "-vf", vf,
                "-c:v", "h264_nvenc", "-preset", "p6", "-b:v", "15M",
                "-movflags", "+faststart", str(out_mp4),
            ],
            check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        )
        size_mb = out_mp4.stat().st_size / (1024 * 1024)
        print(f"[SUCCESS] Upscaled video saved: {out_mp4} ({size_mb:.2f} MB in {time.time() - t0:.1f}s)", flush=True)
    finally:
        del up_model
        gc.collect()
        if torch.cuda.is_available():
            torch.cuda.empty_cache()
        shutil.rmtree(tmp_dir, ignore_errors=True)


if __name__ == "__main__":
    main()
