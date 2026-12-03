#!/usr/bin/env python3
"""
nasa_media_fetcher.py - Gece Lore Official NASA/JPL Public Domain Media Fetcher (v1.0)
Queries the free, keyless official NASA Image & Video Library API (https://images-api.nasa.gov)
to download verified Public Domain high-resolution space photographs and MP4 videos
along with an attribution manifest for YouTube monetization compliance.
"""

import argparse
import json
import os
import re
import subprocess
import time
from pathlib import Path
from typing import Any, Dict, List, Optional
import requests


API_BASE = "https://images-api.nasa.gov"


def search_nasa(query: str, media_type: str = "image", page_size: int = 10) -> List[Dict[str, Any]]:
    resp = requests.get(
        f"{API_BASE}/search",
        params={"q": query, "media_type": media_type, "page_size": page_size},
        timeout=25,
    )
    resp.raise_for_status()
    return resp.json().get("collection", {}).get("items", [])


def get_asset_urls(nasa_id: str) -> List[str]:
    resp = requests.get(f"{API_BASE}/asset/{nasa_id}", timeout=25)
    resp.raise_for_status()
    items = resp.json().get("collection", {}).get("items", [])
    return [it["href"] for it in items if isinstance(it, dict) and "href" in it]


def pick_best_image_url(urls: List[str]) -> Optional[str]:
    # Prefer large/medium jpg/png (avoid 100MB uncompressed tif if a crisp ~large/orig jpg exists)
    jpgs = [u for u in urls if u.lower().endswith((".jpg", ".jpeg"))]
    for tag in ("~large.", "~orig.", "~medium."):
        for u in jpgs:
            if tag in u.lower():
                return u
    if jpgs:
        return jpgs[0]
    pngs = [u for u in urls if u.lower().endswith(".png")]
    return pngs[0] if pngs else None


def pick_best_video_url(urls: List[str]) -> Optional[str]:
    mp4s = [u for u in urls if u.lower().endswith(".mp4")]
    for tag in ("~orig.", "~large.", "~medium.", "~mobile."):
        for u in mp4s:
            if tag in u.lower():
                return u
    return mp4s[0] if mp4s else None


def safe_name(text: str, max_len: int = 44) -> str:
    s = re.sub(r"[^a-zA-Z0-9_-]+", "_", text).strip("_")
    return s[:max_len] or "nasa_asset"


def download_file(url: str, dest: Path, max_mb: float = 180.0) -> bool:
    url = url.replace("http://", "https://")
    with requests.get(url, stream=True, timeout=60) as r:
        r.raise_for_status()
        cl = r.headers.get("Content-Length")
        if cl and int(cl) > max_mb * 1024 * 1024:
            print(f"    [SKIP] File too large ({int(cl)/(1024*1024):.1f} MB > {max_mb} MB): {dest.name}")
            return False
        dest.parent.mkdir(parents=True, exist_ok=True)
        with open(dest, "wb") as f:
            for chunk in r.iter_content(chunk_size=256 * 1024):
                if chunk:
                    f.write(chunk)
    return dest.exists() and dest.stat().st_size > 2048


def fetch_by_nasa_ids(nasa_ids: List[Dict[str, str]], out_dir: Path) -> List[Dict[str, Any]]:
    """Download curated official NASA IDs (photos or videos) cleanly with attribution log."""
    out_dir.mkdir(parents=True, exist_ok=True)
    manifest: List[Dict[str, Any]] = []

    for idx, spec in enumerate(nasa_ids, start=1):
        nid = spec["nasa_id"]
        kind = spec.get("media_type", "image")
        label = spec.get("label", nid)
        print(f"[{idx}/{len(nasa_ids)}] Fetching {nid} ({kind}) - {label}...", flush=True)

        try:
            items = search_nasa(nid, media_type=kind, page_size=3)
            meta = items[0]["data"][0] if items and items[0].get("data") else {"nasa_id": nid, "title": label}
            urls = get_asset_urls(nid)
            best = pick_best_image_url(urls) if kind == "image" else pick_best_video_url(urls)
            if not best:
                print(f"    [WARN] No downloadable {kind} URL found for {nid}", flush=True)
                continue

            ext = Path(best.split("?")[0]).suffix.lower() or (".jpg" if kind == "image" else ".mp4")
            dest = out_dir / f"{idx:02d}_{safe_name(nid)}_{safe_name(label, 28)}{ext}"
            if dest.exists() and dest.stat().st_size > 2048:
                print(f"    [CACHE] {dest.name} ({dest.stat().st_size/1024:.0f} KB)", flush=True)
                ok = True
            else:
                ok = download_file(best, dest, max_mb=220.0)
                if ok:
                    print(f"    [OK] Saved {dest.name} ({dest.stat().st_size/(1024*1024):.2f} MB)", flush=True)

            if ok:
                manifest.append({
                    "index": idx,
                    "nasa_id": nid,
                    "media_type": kind,
                    "label": label,
                    "title": meta.get("title", label),
                    "center": meta.get("center", "NASA/JPL"),
                    "date_created": meta.get("date_created", ""),
                    "description": (meta.get("description") or "")[:300],
                    "credit": meta.get("secondary_creator") or "NASA/JPL-Caltech",
                    "file": str(dest),
                    "source_url": best,
                })
        except Exception as exc:
            print(f"    [ERR] {nid}: {exc}", flush=True)
        time.sleep(0.3)

    manifest_path = out_dir / "nasa_manifest.json"
    manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"\n[NASA FETCHER] Saved {len(manifest)} verified Public Domain assets -> {manifest_path}", flush=True)
    return manifest


def main() -> None:
    parser = argparse.ArgumentParser(description="Gece Lore Official NASA/JPL Public Domain Media Fetcher")
    parser.add_argument("--spec-json", help="JSON list of curated {nasa_id, media_type, label} objects")
    parser.add_argument("--query", help="Ad-hoc search query on images-api.nasa.gov")
    parser.add_argument("--media-type", default="image", choices=["image", "video"])
    parser.add_argument("--limit", type=int, default=8)
    parser.add_argument("--out-dir", required=True, help="Output directory")
    args = parser.parse_args()

    out_dir = Path(args.out_dir)
    if args.spec_json:
        specs = json.loads(Path(args.spec_json).read_text(encoding="utf-8"))
        fetch_by_nasa_ids(specs, out_dir)
    elif args.query:
        items = search_nasa(args.query, media_type=args.media_type, page_size=args.limit)
        for it in items:
            d = (it.get("data") or [{}])[0]
            print(f"{d.get('nasa_id','?'):<24} | {d.get('date_created','')[:10]} | {d.get('title','')[:75]}")
    else:
        parser.error("Provide --spec-json or --query.")


if __name__ == "__main__":
    main()
