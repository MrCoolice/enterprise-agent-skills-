#!/usr/bin/env python3
"""
flux_kontext_character_lock.py — Zero-LoRA FLUX.1 Kontext Dev (Q4_K_M GGUF) Character Consistency Generator
Locks character identity/costume from 1 reference image and generates new shots/angles/poses on 12 GB VRAM
using ComfyUI-GGUF + DualCLIPLoader (clip_l + t5xxl_fp8) + ae.safetensors + torch.set_grad_enabled(False).
"""

import argparse
import asyncio
import gc
import os
import sys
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
import comfy.model_management


def unwrap(res):
    if hasattr(res, "result"):
        return res.result[0]
    if isinstance(res, (tuple, list)):
        return res[0]
    return res


def clear_vram():
    gc.collect()
    if torch.cuda.is_available():
        torch.cuda.empty_cache()


def main():
    parser = argparse.ArgumentParser(description="FLUX.1 Kontext Q4_K_M GGUF Character Consistency")
    parser.add_argument("--ref", required=True, help="Reference character PNG/JPG path")
    parser.add_argument("--prompt", required=True, help="Scene / action / camera transformation instruction")
    parser.add_argument("--output", required=True, help="Output PNG path")
    parser.add_argument("--unet", default="flux1-kontext-dev-Q4_K_M.gguf")
    parser.add_argument("--clip1", default="clip_l.safetensors")
    parser.add_argument("--clip2", default="t5xxl_fp8_e4m3fn_scaled.safetensors")
    parser.add_argument("--vae", default="ae.safetensors")
    parser.add_argument("--guidance", type=float, default=2.8)
    parser.add_argument("--steps", type=int, default=20)
    parser.add_argument("--seed", type=int, default=9901)
    args = parser.parse_args()

    ref_path = Path(args.ref).resolve()
    if not ref_path.exists():
        raise FileNotFoundError(f"Reference image not found: {ref_path}")

    t0 = time.time()
    comfy.model_management.vram_state = comfy.model_management.VRAMState.LOW_VRAM
    asyncio.run(nodes.init_extra_nodes())

    # 1. Scale reference image to Kontext optimal bucket
    pil_ref = Image.open(ref_path).convert("RGB")
    ref_tensor = torch.from_numpy(np.array(pil_ref).astype(np.float32) / 255.0)[None,]

    scale_cls = nodes.NODE_CLASS_MAPPINGS["FluxKontextImageScale"]
    scaled_img = unwrap(scale_cls.execute(ref_tensor)) if hasattr(scale_cls, "execute") else unwrap(scale_cls().scale(ref_tensor))
    h, w = int(scaled_img.shape[1]), int(scaled_img.shape[2])
    print(f"[KONTEXT] Scaled reference bucket: {w}x{h}", flush=True)

    # 2. VAE encode reference image, then unload VAE temporarily
    vae = unwrap(nodes.VAELoader().load_vae(args.vae))
    ref_latent = unwrap(nodes.VAEEncode().encode(vae, scaled_img))
    del vae
    clear_vram()

    # 3. Encode prompt via DualCLIP (flux) & attach FluxGuidance + ReferenceLatent
    dual_clip = unwrap(nodes.DualCLIPLoader().load_clip(args.clip1, args.clip2, "flux"))
    pos = unwrap(nodes.CLIPTextEncode().encode(dual_clip, args.prompt))
    neg = unwrap(nodes.CLIPTextEncode().encode(dual_clip, ""))
    del dual_clip
    clear_vram()

    ref_lat_cls = nodes.NODE_CLASS_MAPPINGS["ReferenceLatent"]
    pos = unwrap(ref_lat_cls.execute(pos, latent=ref_latent))

    guid_cls = nodes.NODE_CLASS_MAPPINGS["FluxGuidance"]
    pos = unwrap(guid_cls.execute(pos, args.guidance))

    # 4. Load FLUX.1 Kontext GGUF & sample
    unet_cls = nodes.NODE_CLASS_MAPPINGS["UnetLoaderGGUF"]
    model = unwrap(unet_cls().load_unet(args.unet))

    samples = unwrap(
        nodes.KSampler().sample(
            model, args.seed, args.steps, 1.0,
            "euler", "simple", pos, neg, ref_latent, denoise=1.0
        )
    )
    del model, unet_cls, pos, neg, ref_latent
    clear_vram()

    # 5. Decode output image
    vae = unwrap(nodes.VAELoader().load_vae(args.vae))
    decoded = unwrap(nodes.VAEDecode().decode(vae, samples))
    arr = (decoded[0].detach().cpu().numpy() * 255.0).clip(0, 255).astype(np.uint8)
    out_path = Path(args.output).resolve()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    Image.fromarray(arr).save(out_path)
    del vae, decoded, samples
    clear_vram()

    print(f"[SUCCESS] Saved character-locked Kontext frame: {out_path} ({w}x{h} in {time.time() - t0:.1f}s)", flush=True)


if __name__ == "__main__":
    main()
