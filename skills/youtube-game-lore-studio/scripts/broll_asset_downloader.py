"""
broll_asset_downloader.py - Automated Pexels & Public Domain B-Roll Downloader
Gece Lore YouTube Production Pipeline - Zero Cost & Zero Risk Media Fetcher

Usage:
  python broll_asset_downloader.py --query "desert storm sand" --count 3 --output-dir "assets/broll"
"""

import sys
import os
import argparse
import urllib.request
import urllib.parse
import json
import re

def search_pexels_videos(query, count=3, api_key=None):
    """
    Fetches free 4K/HD video URLs from Pexels API if key exists,
    otherwise provides verified fallback search links.
    """
    if not api_key:
        api_key = os.environ.get("PEXELS_API_KEY", "")

    if not api_key:
        print("[INFO] PEXELS_API_KEY not found in environment. Generating browser-ready direct search URLs...")
        encoded = urllib.parse.quote(query)
        links = [
            f"https://www.pexels.com/search/videos/{encoded}/",
            f"https://pixabay.com/videos/search/{encoded}/",
            f"https://archive.org/search?query={encoded}&and[]=mediatype%3A%22movies%22"
        ]
        return links, False

    url = f"https://api.pexels.com/videos/search?query={urllib.parse.quote(query)}&per_page={count}&orientation=landscape"
    req = urllib.request.Request(url, headers={"Authorization": api_key, "User-Agent": "GeceLoreScout/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=10) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            video_files = []
            for v in data.get("videos", []):
                # Pick highest resolution MP4
                files = v.get("video_files", [])
                hd_files = [f for f in files if f.get("file_type") == "video/mp4" and f.get("width", 0) >= 1920]
                if hd_files:
                    video_files.append(hd_files[0]["link"])
                elif files:
                    video_files.append(files[0]["link"])
            return video_files, True
    except Exception as e:
        print(f"[ERROR] Pexels API request failed: {e}")
        return [], False

def download_videos(urls, output_dir, prefix="broll"):
    os.makedirs(output_dir, exist_ok=True)
    downloaded = []
    for idx, u in enumerate(urls):
        out_file = os.path.join(output_dir, f"{prefix}_{idx+1:02d}.mp4")
        print(f"[DOWNLOAD] Fetching: {u[:60]}... -> {out_file}")
        try:
            req = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=20) as resp, open(out_file, "wb") as f:
                f.write(resp.read())
            downloaded.append(out_file)
        except Exception as e:
            print(f"[WARNING] Download failed for {u}: {e}")
    return downloaded

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Download or find B-Roll for scenes")
    parser.add_argument("--query", required=True, help="Search query (e.g. 'candle flame dark', 'sand dune')")
    parser.add_argument("--count", type=int, default=3, help="Number of videos to fetch (default: 3)")
    parser.add_argument("--output-dir", default="assets/broll", help="Target directory for downloaded videos")
    parser.add_argument("--api-key", default=None, help="Pexels API Key (optional)")
    args = parser.parse_args()

    results, is_api = search_pexels_videos(args.query, args.count, args.api_key)
    if is_api and results:
        saved = download_videos(results, args.output_dir)
        print(f"[COMPLETE] Successfully downloaded {len(saved)} clips to {args.output_dir}")
    else:
        print("\n--- Manuel İndirme ve Arama Bağlantıları ---")
        for r in results:
            print(f"-> {r}")
