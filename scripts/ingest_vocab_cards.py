"""Convert scene JPGs and render glyph/grammar cards into vocabulary-assets WebP."""
from __future__ import annotations

import json
import sys
from pathlib import Path

from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))

from vocab_assets_lib import (
    SIZE,
    load_manifest,
    make_card,
    save_webp,
    upsert_manifest_entry,
    write_manifest,
)

ROOT = Path(__file__).resolve().parents[1]
SRC = Path(r"C:\Users\bluce\.cursor\projects\d-E-project-codes-LLM-threejs-english\assets")
META = ROOT / "scripts/_batch_231_260_meta.json"


def ingest_scene(word: str) -> None:
    for name in (f"{word}-scene.jpg", f"{word}-scene.png"):
        src = SRC / name
        if src.exists():
            img = Image.open(src).convert("RGB").resize((SIZE, SIZE), Image.Resampling.LANCZOS)
            dest = save_webp(img, word, quality=82)
            print("scene", word, dest.stat().st_size)
            return
    raise FileNotFoundError(word)


def main() -> None:
    meta_path = Path(sys.argv[1]) if len(sys.argv) > 1 else META
    items = json.loads(meta_path.read_text(encoding="utf-8"))
    manifest = load_manifest()

    for item in items:
        word = item["word"]
        kind = item["kind"]
        if kind == "scene":
            ingest_scene(word)
            style = "photorealistic"
        else:
            img = make_card(word, item["cn"], item["example"], kind)
            dest = save_webp(img, word, quality=86)
            print(kind, word, dest.stat().st_size)
            style = "programmatic-card"

        upsert_manifest_entry(manifest, word, kind, style)

    write_manifest(manifest)
    print("manifest total", len(manifest["assets"]))


if __name__ == "__main__":
    main()
