#!/usr/bin/env python3
"""
wan22_i2v_direct.py - Zero-Overlap Phased RTX 4070 Wan 2.2 5B Image-to-Video Engine
Optimized for RTX 4070 (12 GB VRAM):
- Removed expandable_segments to let native comfy-aimdo DynamicVRAM handle memory seamlessly.
- Phase 1: CLIP loads, encodes prompts, unloads from VRAM.
- Phase 2: VAE loads, encodes start image, unloads from VRAM.
- Phase 3: UNET loads in FP8 Fast, runs 20 steps of Flow Matching, unloads from VRAM.
- Phase 4: VAE reloads, decodes latents, unloads.
- Phase 5: FFmpeg Lanczos 1080p Full HD NVENC encode.
"""

import os
import sys
import gc
import time
import shutil
import argparse
import tempfile
import subprocess
from PIL import Image
import numpy as np

# Ensure no conflicting alloc config with comfy-aimdo
os.environ.pop("PYTORCH_CUDA_ALLOC_CONF", None)

COMFY_ROOT = r"C:\Projects\ComfyUI_Setup\ComfyUI_windows_portable\ComfyUI"
sys.path.insert(0, COMFY_ROOT)

DEFAULT_NEGATIVE = (
    "blurry, distorted face, morphing hands, warped fingers, text, watermark, logo, "
    "low quality, oversaturated, jitter, flicker, static freeze, cartoon, anime"
)


def clear_vram():
    gc.collect()
    import torch
    if torch.cuda.is_available():
        torch.cuda.empty_cache()


def main():
    parser = argparse.ArgumentParser(description="12GB VRAM Optimized Wan 2.2 5B Image-to-Video")
    parser.add_argument("--image", required=True, help="First-frame input image path")
    parser.add_argument("--prompt", required=True, help="Cinematic video prompt")
    parser.add_argument("--negative", default=DEFAULT_NEGATIVE, help="Negative prompt")
    parser.add_argument("--output", required=True, help="Output MP4 file path")
    parser.add_argument("--width", type=int, default=640)
    parser.add_argument("--height", type=int, default=368)
    parser.add_argument("--length", type=int, default=49, help="Frames (49 = 4.08s @ 12fps)")
    parser.add_argument("--fps", type=int, default=12)
    parser.add_argument("--steps", type=int, default=20)
    parser.add_argument("--cfg", type=float, default=5.0)
    parser.add_argument("--seed", type=int, default=42001)
    parser.add_argument("--dtype", default="fp8_e4m3fn_fast", help="UNET weight precision")
    args = parser.parse_args()

    if not os.path.exists(args.image):
        raise FileNotFoundError(f"Input image not found: {args.image}")

    t_start = time.time()
    duration_sec = args.length / args.fps
    print(f"[WAN 2.2 DIRECT] Starting 12GB VRAM generation on RTX 4070...", flush=True)
    print(f"[WAN 2.2 DIRECT] Config: {args.width}x{args.height}, {args.length} frames ({duration_sec:.2f}s @ {args.fps}fps), {args.steps} steps, dtype={args.dtype}", flush=True)

    import asyncio
    import torch
    torch.set_grad_enabled(False)
    import nodes
    import comfy.model_management

    # Force ComfyUI LOW_VRAM dynamic streaming for 12GB VRAM cards
    comfy.model_management.vram_state = comfy.model_management.VRAMState.LOW_VRAM
    print("[WAN 2.2 DIRECT] Activated ComfyUI LOW_VRAM dynamic streaming mode.", flush=True)

    print("[WAN 2.2 DIRECT] Phase 1/5: Initializing ComfyUI modules...", flush=True)
    asyncio.run(nodes.init_extra_nodes())

    # --- PHASE 2: CLIP ENCODE ---
    print("[WAN 2.2 DIRECT] Phase 2/5: Loading CLIP UMT5 FP8 and encoding prompts...", flush=True)
    clip_loader = nodes.CLIPLoader()
    clip = clip_loader.load_clip("umt5_xxl_fp8_e4m3fn_scaled.safetensors", "wan")[0]
    clip_encode = nodes.CLIPTextEncode()
    positive = clip_encode.encode(clip, args.prompt)[0]
    negative = clip_encode.encode(clip, args.negative)[0]

    del clip
    del clip_encode
    del clip_loader
    clear_vram()
    print("[WAN 2.2 DIRECT] CLIP successfully unloaded. VRAM ready for VAE.", flush=True)

    # --- PHASE 3: VAE ENCODE START IMAGE ---
    print(f"[WAN 2.2 DIRECT] Phase 3/5: Loading VAE and encoding start image: {args.image}...", flush=True)
    vae_loader = nodes.VAELoader()
    vae = vae_loader.load_vae("wan2.2_vae.safetensors")[0]

    pil_img = Image.open(args.image).convert("RGB")
    img_np = np.array(pil_img).astype(np.float32) / 255.0
    img_tensor = torch.from_numpy(img_np)[None,]

    wan_latent_cls = nodes.NODE_CLASS_MAPPINGS["Wan22ImageToVideoLatent"]
    wan_res = wan_latent_cls().execute(vae, args.width, args.height, args.length, 1, start_image=img_tensor)
    latent = wan_res.result[0] if hasattr(wan_res, "result") else wan_res[0]

    del vae
    del vae_loader
    clear_vram()
    print("[WAN 2.2 DIRECT] VAE encoder unloaded. VRAM completely clean for Diffusion.", flush=True)

    # --- PHASE 4: UNET DIFFUSION (100% EXCLUSIVE VRAM) ---
    print(f"[WAN 2.2 DIRECT] Phase 4/5: Loading Wan 2.2 UNET in {args.dtype} mode...", flush=True)
    unet_loader = nodes.UNETLoader()
    model = unet_loader.load_unet("wan2.2_ti2v_5B_fp16.safetensors", args.dtype)[0]

    sd3_cls = nodes.NODE_CLASS_MAPPINGS.get("ModelSamplingSD3")
    if sd3_cls:
        model = sd3_cls().patch(model, 8.0)[0]

    print(f"[WAN 2.2 DIRECT] Running Flow Matching Sampling ({args.steps} steps, uni_pc, cfg={args.cfg})...", flush=True)
    t_samp = time.time()
    ksampler = nodes.KSampler()
    samples = ksampler.sample(
        model, args.seed, args.steps, args.cfg,
        "uni_pc", "simple", positive, negative, latent, denoise=1.0
    )[0]
    print(f"[WAN 2.2 DIRECT] Sampling completed in {time.time() - t_samp:.1f}s!", flush=True)

    del model
    del ksampler
    del unet_loader
    del positive
    del negative
    del latent
    clear_vram()
    print("[WAN 2.2 DIRECT] UNET unloaded. VRAM ready for VAE Decode.", flush=True)

    # --- PHASE 5: VAE DECODE & EXPORT ---
    print("[WAN 2.2 DIRECT] Phase 5/5: Reloading VAE and decoding frames...", flush=True)
    t_dec = time.time()
    vae = nodes.VAELoader().load_vae("wan2.2_vae.safetensors")[0]
    vae_decode = nodes.VAEDecode()
    decoded = vae_decode.decode(vae, samples)[0]
    print(f"[WAN 2.2 DIRECT] VAE decode completed in {time.time() - t_dec:.1f}s! Decoded frames: {decoded.shape[0]} ({decoded.shape[2]}x{decoded.shape[1]})", flush=True)

    del vae
    del vae_decode
    del samples
    clear_vram()

    temp_dir = tempfile.mkdtemp(prefix="wan22_frames_")
    try:
        frame_count = decoded.shape[0]
        print(f"[WAN 2.2 DIRECT] Saving {frame_count} frames to disk...", flush=True)
        frame_files = []
        for i in range(frame_count):
            frame_arr = (decoded[i].detach().cpu().numpy() * 255.0).clip(0, 255).astype(np.uint8)
            frame_path = os.path.join(temp_dir, f"frame_{i:05d}.png")
            Image.fromarray(frame_arr).save(frame_path)
            frame_files.append(frame_path)

        concat_list = os.path.join(temp_dir, "concat.txt")
        with open(concat_list, "w", encoding="utf-8") as f:
            for fp in frame_files:
                f.write(f"file '{fp.replace(chr(92), '/')}'\n")
                f.write(f"duration {1.0 / args.fps:.6f}\n")
            if frame_files:
                f.write(f"file '{frame_files[-1].replace(chr(92), '/')}'\n")

        os.makedirs(os.path.dirname(os.path.abspath(args.output)), exist_ok=True)
        print(f"[WAN 2.2 DIRECT] Encoding 1080p Full HD via NVENC Lanczos...", flush=True)
        subprocess.run(
            [
                "ffmpeg", "-y",
                "-f", "concat", "-safe", "0", "-i", concat_list,
                "-vf", "scale=1920:1080:flags=lanczos,format=yuv420p",
                "-r", str(args.fps),
                "-c:v", "h264_nvenc", "-preset", "p6", "-b:v", "14M",
                "-movflags", "+faststart",
                args.output,
            ],
            check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
        )

        size_mb = os.path.getsize(args.output) / (1024 * 1024)
        total_time = time.time() - t_start
        print(f"[WAN 2.2 DIRECT] [SUCCESS] Saved pristine video: {args.output} ({size_mb:.1f} MB, total elapsed {total_time:.1f}s)", flush=True)
    finally:
        shutil.rmtree(temp_dir, ignore_errors=True)


if __name__ == "__main__":
    main()
