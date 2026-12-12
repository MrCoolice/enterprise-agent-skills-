#!/usr/bin/env python3
"""
Civitai Model & LoRA Hunter (API v1, zero external deps).
Searches SFW ComfyUI LoRAs/Checkpoints (SDXL, Flux, Wan 2.2) with trigger words
and optionally downloads a model version directly into local ComfyUI models/loras.
"""

import argparse
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

API_BASE = "https://civitai.com/api/v1"
DEFAULT_LORA_DIR = Path(r"C:\Projects\ComfyUI_Setup\ComfyUI_windows_portable\ComfyUI\models\loras")

STYLE_PRESETS = {
    "claymation": {"query": "claymation", "base": "SDXL 1.0", "file_hint": "clay"},
    "noir": {"query": "noir comic", "base": "SDXL 1.0", "file_hint": "noir"},
    "vector": {"query": "kurzgesagt", "base": "SDXL 1.0", "file_hint": "kurzgesagt"},
}


def _headers() -> dict:
    h = {"User-Agent": "GolgeSiber-ComfyUI-Hunter/1.0"}
    api_key = os.environ.get("CIVITAI_API_KEY", "").strip()
    if api_key:
        h["Authorization"] = f"Bearer {api_key}"
    return h


def search_models(query: str, model_type: str = "LORA", base_model: str = "", limit: int = 8) -> list[dict]:
    params = {
        "query": query,
        "types": model_type,
        "sort": "Highest Rated",
        "nsfw": "false",
        "limit": str(limit),
    }
    if base_model:
        params["baseModels"] = base_model
    url = f"{API_BASE}/models?{urllib.parse.urlencode(params)}"
    req = urllib.request.Request(url, headers=_headers())
    with urllib.request.urlopen(req, timeout=20) as resp:
        data = json.loads(resp.read().decode("utf-8"))

    results = []
    for item in data.get("items", []):
        versions = item.get("modelVersions") or []
        v0 = versions[0] if versions else {}
        files = v0.get("files") or []
        primary_file = next((f for f in files if f.get("primary")), files[0] if files else {})
        stats = item.get("stats") or {}
        results.append({
            "id": item.get("id"),
            "name": item.get("name"),
            "type": item.get("type"),
            "baseModel": v0.get("baseModel"),
            "versionId": v0.get("id"),
            "versionName": v0.get("name"),
            "trainedWords": v0.get("trainedWords") or [],
            "downloads": stats.get("downloadCount", 0),
            "rating": round(float(stats.get("rating", 0)), 2),
            "sizeMB": round(float(primary_file.get("sizeKB", 0)) / 1024.0, 1),
            "fileName": primary_file.get("name", ""),
            "downloadUrl": primary_file.get("downloadUrl", ""),
            "pageUrl": f"https://civitai.com/models/{item.get('id')}",
        })
    return results


def download_version(version_id: int, out_dir: Path) -> Path:
    out_dir.mkdir(parents=True, exist_ok=True)
    meta_url = f"{API_BASE}/model-versions/{version_id}"
    req = urllib.request.Request(meta_url, headers=_headers())
    with urllib.request.urlopen(req, timeout=20) as resp:
        meta = json.loads(resp.read().decode("utf-8"))
    files = meta.get("files") or []
    primary = next((f for f in files if f.get("primary")), files[0] if files else None)
    if not primary or not primary.get("downloadUrl"):
        raise RuntimeError(f"Version {version_id} has no downloadable file.")

    fname = primary.get("name") or f"civitai_{version_id}.safetensors"
    dest = out_dir / fname
    dl_url = primary["downloadUrl"]
    api_key = os.environ.get("CIVITAI_API_KEY", "").strip()
    if api_key and "token=" not in dl_url:
        sep = "&" if "?" in dl_url else "?"
        dl_url = f"{dl_url}{sep}token={urllib.parse.quote(api_key)}"

    print(f"Downloading {fname} -> {dest} ...")
    dl_req = urllib.request.Request(dl_url, headers=_headers())
    with urllib.request.urlopen(dl_req, timeout=300) as r:
        with open(dest, "wb") as f_out:
            while True:
                chunk = r.read(1024 * 1024)
                if not chunk:
                    break
                f_out.write(chunk)
    print(f"OK: {dest} ({dest.stat().st_size / (1024*1024):.1f} MB)")
    return dest


def ensure_style(style_name: str, out_dir: Path, dry_run: bool = False) -> None:
    preset = STYLE_PRESETS[style_name]
    out_dir.mkdir(parents=True, exist_ok=True)
    hint = preset["file_hint"].lower()
    for p in out_dir.glob("*.safetensors"):
        if hint in p.name.lower():
            print(f"ALREADY_INSTALLED: {p}")
            return

    items = search_models(preset["query"], "LORA", preset["base"], limit=6)
    if not items:
        raise RuntimeError(f"Civitai returned no SDXL 1.0 LoRA for style '{style_name}'.")

    under_limit = [m for m in items if 0 < m.get("sizeMB", 0) < 450]
    pool = sorted(under_limit if under_limit else items, key=lambda m: m.get("downloads", 0), reverse=True)

    for chosen in pool:
        tw = ", ".join(chosen["trainedWords"][:5]) if chosen["trainedWords"] else "-"
        print(
            f"SELECTED [{style_name}]: {chosen['name']} [{chosen['baseModel']}] "
            f"({chosen['sizeMB']} MB | ↓ {chosen['downloads']:,} | versionId={chosen['versionId']} | trigger: {tw})"
        )
        if dry_run:
            print(f"DRY_RUN: would download {chosen['fileName']} to {out_dir}")
            return
        try:
            download_version(chosen["versionId"], out_dir)
            return
        except urllib.error.HTTPError as e:
            if e.code in (401, 403):
                print(f"SKIP (HTTP {e.code}, login/API key required): {chosen['name']}")
                continue
            raise

    raise RuntimeError(f"All Civitai candidates for style '{style_name}' required login/API key (CIVITAI_API_KEY).")


def main():
    parser = argparse.ArgumentParser(description="Civitai SFW Model & LoRA Hunter for local ComfyUI")
    parser.add_argument("--query", "-q", help="Search keyword (e.g. claymation, noir comic, cyberpunk)")
    parser.add_argument("--type", "-t", default="LORA", choices=["LORA", "Checkpoint", "Controlnet", "TextualInversion"])
    parser.add_argument("--base", "-b", default="", help="Base model filter (e.g. 'SDXL 1.0', 'Flux.1 D')")
    parser.add_argument("--limit", "-n", type=int, default=6)
    parser.add_argument("--download", type=int, help="Civitai modelVersion ID to download")
    parser.add_argument("--ensure-style", choices=sorted(STYLE_PRESETS.keys()), help="Check local ComfyUI loras for a Rule 12 style and auto-download if missing")
    parser.add_argument("--dry-run", action="store_true", help="With --ensure-style, search and print selection without downloading")
    parser.add_argument("--out", default=str(DEFAULT_LORA_DIR), help="Target directory for download")
    parser.add_argument("--json", action="store_true", help="Output raw JSON")
    args = parser.parse_args()

    if args.ensure_style:
        ensure_style(args.ensure_style, Path(args.out), dry_run=args.dry_run)
        return

    if args.download:
        download_version(args.download, Path(args.out))
        return

    if not args.query:
        parser.error("Provide --query for search, --ensure-style, or --download <versionId>.")

    items = search_models(args.query, args.type, args.base, args.limit)
    if args.json:
        print(json.dumps(items, ensure_ascii=False, indent=2))
        return

    if not items:
        print("Sonuç bulunamadı.")
        return

    for idx, m in enumerate(items, 1):
        tw = ", ".join(m["trainedWords"][:5]) if m["trainedWords"] else "-"
        print(f"{idx}. {m['name']} [{m['baseModel']}] ({m['sizeMB']} MB | ★ {m['rating']} | ↓ {m['downloads']:,})")
        print(f"   versionId: {m['versionId']} | trigger: {tw}")
        print(f"   URL: {m['pageUrl']}")


if __name__ == "__main__":
    main()
