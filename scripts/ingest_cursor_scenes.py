"""Ingest Cursor GenerateImage outputs (*-scene.jpg) into vocabulary-assets."""
from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from PIL import Image

from vocab_assets_lib import (
    SIZE,
    load_manifest,
    normalize_asset_name,
    save_webp,
    upsert_manifest_entry,
    write_manifest,
)

ASSETS = Path(r"C:\Users\bluce\.cursor\projects\d-E-project-codes-LLM-threejs-english\assets")


def find_src(word: str) -> Path | None:
    name = normalize_asset_name(word)
    for candidate in (
        ASSETS / f"{name}-scene.jpg",
        ASSETS / f"{name}-scene.png",
        ASSETS / f"{word}-scene.jpg",
        ASSETS / f"{word}-scene.png",
    ):
        if candidate.exists():
            return candidate
    return None


def ingest_words(words: list[str]) -> tuple[list[str], list[str]]:
    manifest = load_manifest()
    ok, missing = [], []
    for word in words:
        src = find_src(word)
        if not src:
            missing.append(word)
            continue
        img = Image.open(src).convert("RGB").resize((SIZE, SIZE), Image.Resampling.LANCZOS)
        dest = save_webp(img, word, quality=82)
        upsert_manifest_entry(manifest, word, "scene", "photorealistic")
        ok.append(word)
        print("scene", word, dest.stat().st_size)
    write_manifest(manifest)
    return ok, missing


def main() -> None:
    if len(sys.argv) < 2:
        print("Usage: ingest_cursor_scenes.py word1 word2 ... | @meta.json")
        raise SystemExit(2)
    arg = sys.argv[1]
    if arg.startswith("@") and arg.endswith(".json"):
        data = json.loads(Path(arg[1:]).read_text(encoding="utf-8"))
        words = [x["word"] if isinstance(x, dict) else x for x in data]
    else:
        words = sys.argv[1:]
    ok, missing = ingest_words(words)
    print("ok", len(ok), "missing_src", missing)


if __name__ == "__main__":
    main()
