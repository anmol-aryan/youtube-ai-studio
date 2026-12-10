"""Download free stock videos from Pixabay for every planned stock asset.

Reads PIXABAY_API_KEY from .env (never printed). Applies automatic filters
from the manifest's selection rules (tags, size, duration). Things a script
cannot judge (logos in frame, faces, readable screens) are flagged for the
owner: every downloaded clip gets "needs_owner_review": true.
Pixabay's terms: downloads are allowed, hotlinking is not; cache API results.
"""
import datetime as dt
import json
import os
import time

import requests
from dotenv import load_dotenv

from common import ROOT, VDIR, load_json, save_json

API = "https://pixabay.com/api/videos/"
# Always rejected.
HARD_TAGS = {"logo", "brand", "ai generated", "ai-generated", "generated", "ai art", "midjourney",
             "face", "portrait", "selfie", "politician", "iphone", "apple", "samsung", "google"}
# Rejected in the strict pass only (devices may show readable screens; people may be identifiable).
SOFT_TAGS = {"woman", "man", "girl", "boy", "person", "people", "crowd", "smartphone",
             "laptop", "monitor", "screen", "text", "flag"}


def search(key, query, cache_dir):
    cache = cache_dir / (query.replace(" ", "_")[:60] + ".json")
    if cache.exists() and time.time() - cache.stat().st_mtime < 24 * 3600:
        return json.loads(cache.read_text())
    params = {"key": key, "q": query, "video_type": "film", "safesearch": "true", "per_page": 50}
    for attempt in range(4):
        r = requests.get(API, params=params, timeout=30)
        if r.status_code == 429:
            time.sleep(10 * (attempt + 1))
            continue
        if r.status_code in (400, 401, 403):
            raise SystemExit(f"Pixabay rejected the request (HTTP {r.status_code}). Check PIXABAY_API_KEY in .env.")
        r.raise_for_status()
        data = r.json()
        cache.write_text(json.dumps(data))
        time.sleep(0.8)
        return data
    raise SystemExit("Pixabay rate limit; wait a minute and run again.")


def pick(hits, asset, used_ids, strict=True):
    want_portrait = asset.get("orientation") == "portrait"
    min_dur = asset.get("min_duration_s", 5)
    best = None
    for h in hits:
        if h["id"] in used_ids:
            continue
        tags = {t.strip().lower() for t in h.get("tags", "").split(",")}
        if tags & HARD_TAGS or (strict and tags & SOFT_TAGS):
            continue
        if h.get("duration", 0) < min_dur:
            continue
        vids = h.get("videos", {})
        cands = [v for v in (vids.get("medium"), vids.get("large")) if v and v.get("url")]
        cands = [v for v in cands if min(v["width"], v["height"]) >= 1080 or max(v["width"], v["height"]) >= 1920]
        if not cands:
            continue
        v = min(cands, key=lambda v: v["width"] * v["height"])  # smallest that is HD: kinder to an old Mac
        score = 1 if (v["height"] > v["width"]) == want_portrait else 0
        if best is None or score > best[0]:
            best = (score, h, v)
        if score == 1:
            break
    return best


def main():
    load_dotenv(ROOT / ".env")
    key = os.environ.get("PIXABAY_API_KEY", "").strip()
    if not key:
        raise SystemExit("PIXABAY_API_KEY is empty in .env")
    mpath = VDIR / "asset_manifest.json"
    manifest = load_json(mpath)
    out_dir = VDIR / "visuals" / "stock"
    cache_dir = out_dir / "_api_cache"
    cache_dir.mkdir(parents=True, exist_ok=True)
    used = set()
    ok, failed = 0, []
    for a in manifest["assets"]:
        if a.get("type") != "stock_video":
            continue
        if a.get("local_path") and (VDIR / a["local_path"]).exists():
            used.add(a.get("pixabay_id"))
            ok += 1
            continue
        choice, relaxed = None, False
        for strict in (True, False):
            for q in [a["search_query"]] + a.get("alternate_queries", []):
                choice = pick(search(key, q, cache_dir).get("hits", []), a, used, strict)
                if choice:
                    break
            if choice:
                relaxed = not strict
                break
        if not choice:
            failed.append(a["id"])
            a["status"] = "blocked_no_match"
            print(f"NO MATCH  {a['id']}")
            continue
        _, hit, v = choice
        dest = out_dir / f"{a['id']}.mp4"
        with requests.get(v["url"], stream=True, timeout=120) as r:
            r.raise_for_status()
            with open(dest, "wb") as f:
                for chunk in r.iter_content(1 << 20):
                    f.write(chunk)
        used.add(hit["id"])
        a.update(provider="pixabay", pixabay_id=hit["id"], provider_page_url=hit["pageURL"],
                 author=hit.get("user"), licence_name="Pixabay Content License",
                 licence_url="https://pixabay.com/service/license-summary/",
                 download_date=dt.date.today().isoformat(), local_path=str(dest.relative_to(VDIR)),
                 width=v["width"], height=v["height"], source_duration_s=hit.get("duration"),
                 pixabay_tags=hit.get("tags"), status="downloaded", needs_owner_review=True,
                 selection_note=("relaxed filter: may show people or devices; check closely" if relaxed
                                 else "strict tag filter passed; still check for logos, faces, readable screens"))
        ok += 1
        print(f"OK        {a['id']}  <- {hit['pageURL']}")
        save_json(mpath, manifest)
    save_json(mpath, manifest)
    print(f"{ok} stock clips ready, {len(failed)} without a match: {failed}")
    if failed:
        print("Scenes for unmatched clips fall back to branded backgrounds.")


if __name__ == "__main__":
    main()
