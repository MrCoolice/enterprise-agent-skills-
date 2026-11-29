#!/usr/bin/env python3
"""
comfyui_batch_generate.py - Gece Lore Local RTX 4070 ComfyUI Batch Image Generator
Starts ComfyUI headless in the same session (if not already running), generates all missing
16:9 scene paintings from scenes_v2.json using Juggernaut-XL v9 (or any configured SDXL checkpoint),
creates 9:16 Shorts crops via FFmpeg, and cleanly shuts down ComfyUI when done.
Zero API quota, zero credits, 100% local NVIDIA RTX GPU.
"""

import os
import sys
import json
import time
import shutil
import random
import argparse
import subprocess
import urllib.request
import urllib.error

DEFAULT_COMFY_ROOT = r"C:\Projects\ComfyUI_Setup\ComfyUI_windows_portable"
DEFAULT_CHECKPOINT = "Juggernaut-XL_v9_RunDiffusionPhoto_v2.safetensors"
COMFY_HOST = "127.0.0.1"
COMFY_PORT = 8188

GECE_LORE_STYLE_SUFFIX = (
    ", aged dark oil painting on canvas, low-key chiaroscuro Rembrandt lighting, "
    "deep obsidian shadows, antique tarnished gold rim light, atmospheric gothic dust, "
    "museum concept art quality, rich brushwork, cinematic 16:9 widescreen"
)

GECE_LORE_NEGATIVE = (
    "text, letters, watermark, signature, logo, bright daylight, neon colors, "
    "oversaturated, cartoon, anime, plastic 3d render, blurry, low quality, deformed, "
    "modern UI, frame border, split screen"
)


def is_server_ready(base_url: str) -> bool:
    try:
        with urllib.request.urlopen(f"{base_url}/system_stats", timeout=2) as r:
            return r.status == 200
    except Exception:
        return False


def build_sdxl_workflow(
    prompt: str,
    negative: str,
    checkpoint: str,
    width: int = 1344,
    height: int = 768,
    steps: int = 30,
    cfg: float = 5.5,
    seed: int = 40000,
    filename_prefix: str = "gecelore_scene",
):
    return {
        "3": {
            "class_type": "KSampler",
            "inputs": {
                "seed": seed,
                "steps": steps,
                "cfg": cfg,
                "sampler_name": "dpmpp_2m_sde",
                "scheduler": "karras",
                "denoise": 1.0,
                "model": ["4", 0],
                "positive": ["6", 0],
                "negative": ["7", 0],
                "latent_image": ["5", 0],
            },
        },
        "4": {
            "class_type": "CheckpointLoaderSimple",
            "inputs": {"ckpt_name": checkpoint},
        },
        "5": {
            "class_type": "EmptyLatentImage",
            "inputs": {"width": width, "height": height, "batch_size": 1},
        },
        "6": {
            "class_type": "CLIPTextEncode",
            "inputs": {"text": prompt, "clip": ["4", 1]},
        },
        "7": {
            "class_type": "CLIPTextEncode",
            "inputs": {"text": negative, "clip": ["4", 1]},
        },
        "8": {
            "class_type": "VAEDecode",
            "inputs": {"samples": ["3", 0], "vae": ["4", 2]},
        },
        "9": {
            "class_type": "SaveImage",
            "inputs": {"filename_prefix": filename_prefix, "images": ["8", 0]},
        },
    }


def queue_and_wait(base_url: str, workflow: dict, comfy_output_dir: str, timeout_sec: int = 180) -> str:
    payload = json.dumps({"prompt": workflow}).encode("utf-8")
    req = urllib.request.Request(
        f"{base_url}/prompt",
        data=payload,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        res = json.loads(resp.read().decode("utf-8"))
    prompt_id = res["prompt_id"]

    t0 = time.time()
    while time.time() - t0 < timeout_sec:
        time.sleep(1.5)
        with urllib.request.urlopen(f"{base_url}/history/{prompt_id}", timeout=15) as resp:
            hist = json.loads(resp.read().decode("utf-8"))
        if prompt_id in hist:
            outputs = hist[prompt_id].get("outputs", {})
            for node_out in outputs.values():
                imgs = node_out.get("images", [])
                if imgs:
                    fname = imgs[0]["filename"]
                    subfolder = imgs[0].get("subfolder", "")
                    return os.path.join(comfy_output_dir, subfolder, fname)
            raise RuntimeError(f"ComfyUI finished prompt {prompt_id} without image output")
    raise TimeoutError(f"ComfyUI timed out waiting for prompt {prompt_id}")


def convert_to_jpg_and_shorts(src_png: str, dst_16x9_jpg: str, dst_9x16_jpg: str):
    os.makedirs(os.path.dirname(dst_16x9_jpg), exist_ok=True)
    # Upscale cleanly to 1920x1080 JPG
    subprocess.run(
        [
            "ffmpeg", "-y", "-i", src_png,
            "-vf", "scale=1920:1080:flags=lanczos",
            "-q:v", "2", dst_16x9_jpg,
        ],
        check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
    )
    # Create 1080x1920 Shorts vertical crop
    subprocess.run(
        [
            "ffmpeg", "-y", "-i", dst_16x9_jpg,
            "-vf", "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920",
            "-q:v", "2", dst_9x16_jpg,
        ],
        check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
    )


def main():
    parser = argparse.ArgumentParser(description="Gece Lore Local RTX ComfyUI Batch Scene Generator")
    parser.add_argument("--scenes-json", required=True, help="Path to scenes_v2.json")
    parser.add_argument("--ep-dir", required=True, help="Episode base directory")
    parser.add_argument("--comfy-root", default=DEFAULT_COMFY_ROOT)
    parser.add_argument("--checkpoint", default=DEFAULT_CHECKPOINT)
    parser.add_argument("--steps", type=int, default=30)
    parser.add_argument("--cfg", type=float, default=5.5)
    parser.add_argument("--limit", type=int, default=0, help="Max missing scenes to generate (0 = all)")
    args = parser.parse_args()

    with open(args.scenes_json, "r", encoding="utf-8") as f:
        scenes = json.load(f)

    missing = []
    for sc in scenes:
        dst16 = os.path.join(args.ep_dir, sc["asset_file"])
        dst9 = os.path.join(args.ep_dir, sc["shorts_file"])
        if not os.path.exists(dst16):
            missing.append((sc, dst16, dst9))

    if not missing:
        print("[COMFYUI BATCH] All scenes already exist on disk. Nothing to generate.")
        return

    if args.limit > 0:
        missing = missing[: args.limit]

    print(f"[COMFYUI BATCH] Missing scenes to generate on local RTX 4070: {len(missing)}")

    base_url = f"http://{COMFY_HOST}:{COMFY_PORT}"
    comfy_py = os.path.join(args.comfy_root, "python_embeded", "python.exe")
    comfy_main = os.path.join(args.comfy_root, "ComfyUI", "main.py")
    comfy_out_dir = os.path.join(args.comfy_root, "ComfyUI", "output")

    started_proc = None
    boot_log_f = None
    if not is_server_ready(base_url):
        print("[COMFYUI BATCH] Starting local ComfyUI server headless...", flush=True)
        boot_log_path = os.path.join(args.comfy_root, "comfyui_boot.log")
        boot_log_f = open(boot_log_path, "w", encoding="utf-8")
        started_proc = subprocess.Popen(
            [comfy_py, "-s", comfy_main, "--listen", COMFY_HOST, "--port", str(COMFY_PORT), "--disable-auto-launch"],
            cwd=args.comfy_root,
            stdout=boot_log_f,
            stderr=subprocess.STDOUT,
        )
        ready = False
        for _ in range(180):
            if is_server_ready(base_url):
                ready = True
                break
            if started_proc.poll() is not None:
                boot_log_f.flush()
                with open(boot_log_path, "r", encoding="utf-8", errors="ignore") as rf:
                    err = rf.read()
                raise RuntimeError(f"ComfyUI exited early:\n{err[-1500:]}")
            time.sleep(1.0)
        if not ready:
            started_proc.terminate()
            boot_log_f.flush()
            with open(boot_log_path, "r", encoding="utf-8", errors="ignore") as rf:
                err = rf.read()
            raise TimeoutError(f"ComfyUI server did not become ready in 180s:\n{err[-1500:]}")
        print("[COMFYUI BATCH] ComfyUI server is READY on RTX 4070.", flush=True)

    try:
        for idx, (sc, dst16, dst9) in enumerate(missing, 1):
            sid = sc["scene_id"]
            raw_prompt = sc["image_prompt"].replace("--ar 16:9", "").strip()
            full_prompt = raw_prompt + GECE_LORE_STYLE_SUFFIX
            seed = 40000 + sid * 137

            print(f"  [{idx}/{len(missing)}] S{sid:02d} -> {os.path.basename(dst16)} (seed={seed})...", flush=True)
            wf = build_sdxl_workflow(
                prompt=full_prompt,
                negative=GECE_LORE_NEGATIVE,
                checkpoint=args.checkpoint,
                steps=args.steps,
                cfg=args.cfg,
                seed=seed,
                filename_prefix=f"ep01_s{sid:02d}",
            )
            t0 = time.time()
            png_path = queue_and_wait(base_url, wf, comfy_out_dir)
            convert_to_jpg_and_shorts(png_path, dst16, dst9)
            print(f"    [OK] Saved 16:9 & 9:16 in {time.time() - t0:.1f}s -> {os.path.basename(dst16)}", flush=True)
    finally:
        if started_proc is not None:
            print("[COMFYUI BATCH] Shutting down headless ComfyUI server...")
            started_proc.terminate()
            try:
                started_proc.wait(timeout=10)
            except Exception:
                started_proc.kill()

    print(f"[COMFYUI BATCH] [OK] Completed {len(missing)} scene(s) locally on RTX 4070.")


if __name__ == "__main__":
    main()
