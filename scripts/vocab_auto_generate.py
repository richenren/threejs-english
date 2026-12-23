#!/usr/bin/env python3
"""
Poll and generate vocabulary assets until the curriculum list is complete.

Requires OPENAI_API_KEY for scene (photorealistic) images.
Without a key, scene words fall back to local glyph cards (so the loop does not hang).

Usage:
  python scripts/vocab_auto_generate.py
  python scripts/vocab_auto_generate.py --batch-size 5 --sleep 3
  python scripts/vocab_auto_generate.py --max-words 50
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import argparse
import base64
import json
import os
import re
import time
import urllib.error
import urllib.request
from datetime import datetime, timezone

from vocab_assets_lib import (
    SCRIPTS,
    load_csv_meanings,
    load_meta_overrides,
    load_manifest,
    make_card,
    meta_for_word,
    missing_words,
    normalize_asset_name,
    save_scene_webp,
    save_webp,
    scene_prompt,
    upsert_manifest_entry,
    write_manifest,
)

STATE_PATH = SCRIPTS / ".vocab_auto_state.json"
LOG_PATH = SCRIPTS / ".vocab_auto.log"
SCENE_CACHE = SCRIPTS / ".vocab_scene_cache"
ENV_FILE = SCRIPTS / "vocab_auto.env"
ROOT = SCRIPTS.parent
KIND_ORDER = {"grammar": 0, "glyph": 1, "scene": 2}


def log(msg: str) -> None:
    line = f"{datetime.now(timezone.utc).isoformat()} {msg}"
    print(line, flush=True)
    with LOG_PATH.open("a", encoding="utf-8") as f:
        f.write(line + "\n")


def load_state() -> dict:
    if STATE_PATH.exists():
        try:
            return json.loads(STATE_PATH.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            pass
    return {"generated": 0, "errors": [], "skipped": []}


def save_state(state: dict) -> None:
    STATE_PATH.write_text(json.dumps(state, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def load_local_env() -> None:
    """Load OPENAI_* from scripts/vocab_auto.env and backend application-local.yml."""
    if ENV_FILE.is_file():
        for line in ENV_FILE.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, val = line.split("=", 1)
            key, val = key.strip(), val.strip().strip('"').strip("'")
            if key and val and key not in os.environ:
                os.environ[key] = val

    for yml in (
        ROOT / "backend/config/application-local.yml",
        ROOT / "backend/src/main/resources/application-local.yml",
    ):
        if not yml.is_file():
            continue
        text = yml.read_text(encoding="utf-8")
        for key, env in (("api-key", "OPENAI_API_KEY"), ("base-url", "OPENAI_BASE_URL")):
            if env in os.environ and os.environ[env]:
                continue
            m = re.search(rf"^\s*{re.escape(key)}:\s*[\"']?([^\"'\n#]+)", text, re.M)
            if m:
                val = m.group(1).strip()
                if val and "REPLACE" not in val and "example" not in val:
                    os.environ[env] = val


def has_openai_key() -> bool:
    key = (os.environ.get("OPENAI_API_KEY") or "").strip()
    return bool(key) and "REPLACE" not in key and "your-key" not in key.lower()


def openai_proxy_handler() -> urllib.request.ProxyHandler | None:
    proxy = os.environ.get("HTTPS_PROXY") or os.environ.get("HTTP_PROXY")
    if not proxy:
        return None
    return urllib.request.ProxyHandler({"http": proxy, "https": proxy})


def generate_scene_via_openai(word: str, prompt: str, dest: Path) -> None:
    api_key = os.environ.get("OPENAI_API_KEY")
    if not api_key:
        raise RuntimeError("OPENAI_API_KEY is not set (required for scene images).")

    base = os.environ.get("OPENAI_BASE_URL", "https://api.openai.com/v1").rstrip("/")
    model = os.environ.get("OPENAI_IMAGE_MODEL", "dall-e-3")
    url = f"{base}/images/generations"

    body = json.dumps(
        {
            "model": model,
            "prompt": prompt,
            "size": "1024x1024",
            "quality": "standard",
            "n": 1,
            "response_format": "b64_json",
        }
    ).encode("utf-8")

    req = urllib.request.Request(
        url,
        data=body,
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        },
        method="POST",
    )
    handlers = []
    ph = openai_proxy_handler()
    if ph:
        handlers.append(ph)
    opener = urllib.request.build_opener(*handlers)

    try:
        with opener.open(req, timeout=180) as resp:
            payload = json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")[:500]
        raise RuntimeError(f"HTTP {exc.code}: {detail}") from exc

    data = payload.get("data") or []
    if not data:
        raise RuntimeError(f"OpenAI returned no image data: {payload}")

    item = data[0]
    if item.get("b64_json"):
        dest.write_bytes(base64.b64decode(item["b64_json"]))
        return
    if item.get("url"):
        img_req = urllib.request.Request(item["url"])
        with opener.open(img_req, timeout=120) as img_resp:
            dest.write_bytes(img_resp.read())
        return
    raise RuntimeError(f"Unexpected OpenAI image payload: {list(item.keys())}")


def process_word(
    word: str,
    meanings: dict,
    overrides: dict,
    *,
    scene_fallback: str,
) -> str:
    """Generate one word. Returns effective kind used."""
    meta = meta_for_word(word, meanings, overrides)
    kind = meta["kind"]
    name = normalize_asset_name(word)

    if kind == "scene":
        if has_openai_key():
            SCENE_CACHE.mkdir(parents=True, exist_ok=True)
            cache = SCENE_CACHE / f"{name}.jpg"
            if not cache.exists():
                prompt = scene_prompt(word, meta["cn"], kind)
                generate_scene_via_openai(word, prompt, cache)
            save_scene_webp(cache, word)
            style = "photorealistic"
        elif scene_fallback == "glyph":
            kind = "glyph"
            img = make_card(word, meta["cn"], meta["example"], kind)
            save_webp(img, word, quality=86)
            style = "programmatic-card-fallback"
            log(f"FALLBACK glyph (no API key) {word}")
        else:
            raise RuntimeError("OPENAI_API_KEY is not set (required for scene images).")
    else:
        img = make_card(word, meta["cn"], meta["example"], kind)
        save_webp(img, word, quality=86)
        style = "programmatic-card"

    manifest = load_manifest()
    upsert_manifest_entry(manifest, word, kind, style)
    write_manifest(manifest)
    return kind


def main() -> int:
    parser = argparse.ArgumentParser(description="Auto-generate vocabulary assets until complete.")
    parser.add_argument("--batch-size", type=int, default=5, help="Words per outer iteration")
    parser.add_argument("--sleep", type=float, default=2.0, help="Seconds between words")
    parser.add_argument("--max-words", type=int, default=0, help="Stop after N new words (0 = unlimited)")
    parser.add_argument("--loop-delay", type=float, default=5.0, help="Seconds between polls")
    parser.add_argument(
        "--scene-fallback",
        choices=("glyph", "fail"),
        default="glyph",
        help="When OPENAI_API_KEY is missing: glyph cards or fail (default: glyph)",
    )
    parser.add_argument(
        "--max-stall",
        type=int,
        default=3,
        help="Exit after this many consecutive batches with zero progress",
    )
    args = parser.parse_args()

    load_local_env()
    meanings = load_csv_meanings()
    overrides = load_meta_overrides()
    state = load_state()
    generated_this_run = 0
    stall = 0

    if has_openai_key():
        log(f"OpenAI key OK, base={os.environ.get('OPENAI_BASE_URL', 'https://api.openai.com/v1')}")
    else:
        log(
            "WARN: OPENAI_API_KEY missing — scene words use "
            f"--scene-fallback={args.scene_fallback}. "
            "Set scripts/vocab_auto.env for photorealistic scenes."
        )

    log("vocab_auto_generate start")

    while True:
        todo = missing_words()
        todo.sort(
            key=lambda w: KIND_ORDER.get(meta_for_word(w, meanings, overrides)["kind"], 9)
        )
        if not todo:
            log("DONE: all curriculum words have assets.")
            save_state(state)
            return 0

        log(f"remaining={len(todo)} next={','.join(todo[:5])}")

        batch = todo[: args.batch_size]
        if args.max_words > 0:
            remaining = args.max_words - generated_this_run
            if remaining <= 0:
                log(f"Stopped: reached --max-words {args.max_words}")
                save_state(state)
                return 0
            batch = batch[:remaining]

        ok_count = 0
        for word in batch:
            try:
                process_word(word, meanings, overrides, scene_fallback=args.scene_fallback)
                state["generated"] = state.get("generated", 0) + 1
                generated_this_run += 1
                ok_count += 1
                save_state(state)
                log(f"OK {word}")
            except Exception as exc:  # noqa: BLE001
                err = f"{word}: {exc}"
                log(f"ERR {err}")
                state.setdefault("errors", []).append(err)
                if len(state["errors"]) > 200:
                    state["errors"] = state["errors"][-200:]
                save_state(state)
            if args.sleep > 0:
                time.sleep(args.sleep)

        if ok_count == 0:
            stall += 1
            log(f"STALL {stall}/{args.max_stall}: no progress this batch")
            if stall >= args.max_stall:
                log("Stopped: stuck with no progress. Fix API key / errors and re-run.")
                save_state(state)
                return 2
            time.sleep(max(args.loop_delay, 10))
        else:
            stall = 0

        if args.max_words > 0 and generated_this_run >= args.max_words:
            log(f"Stopped: reached --max-words {args.max_words}")
            save_state(state)
            return 0

        time.sleep(args.loop_delay)


if __name__ == "__main__":
    raise SystemExit(main())
