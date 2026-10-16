#!/usr/bin/env python3
"""Merge scripts/_llm_example_batches/done_*.json into vocabulary-enrichment.json."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data" / "vocabulary-enrichment.json"
PUBLIC = ROOT / "frontend" / "public" / "data" / "vocabulary-enrichment.json"
BATCH = ROOT / "scripts" / "_llm_example_batches"


def main() -> int:
    data = json.loads(OUT.read_text(encoding="utf-8"))
    words = data.get("words") or {}
    merged = 0
    files = sorted(BATCH.glob("done_*.json"))
    for path in files:
        payload = json.loads(path.read_text(encoding="utf-8"))
        # Accept either {word: {examples:[...]}} or [{word, examples:[...]}]
        items = []
        if isinstance(payload, dict) and "words" in payload:
            items = list((payload.get("words") or {}).items())
        elif isinstance(payload, dict):
            items = list(payload.items())
        elif isinstance(payload, list):
            items = [(x.get("word", "").lower(), x) for x in payload]
        else:
            continue
        for key, val in items:
            w = str(key).lower().strip()
            if not w or w not in words:
                continue
            ex = val.get("examples") if isinstance(val, dict) else None
            if not ex or not isinstance(ex, list):
                continue
            clean = []
            for e in ex[:6]:
                if not isinstance(e, dict):
                    continue
                en = str(e.get("en") or "").strip()
                cn = str(e.get("cn") or "").strip()
                sense = str(e.get("sense") or "").strip()
                if en and cn:
                    clean.append({"en": en, "cn": cn, **({"sense": sense} if sense else {})})
            if clean:
                words[w]["examples"] = clean
                merged += 1
    data["words"] = words
    data["source"] = data.get("source") or {}
    data["source"]["examples"] = "agent-generated child-safe sense-aware examples (no external API key)"
    data["count"] = len(words)
    text = json.dumps(data, ensure_ascii=False, indent=2) + "\n"
    OUT.write_text(text, encoding="utf-8")
    PUBLIC.parent.mkdir(parents=True, exist_ok=True)
    PUBLIC.write_text(text, encoding="utf-8")
    complete = sum(1 for e in words.values() if len(e.get("examples") or []) >= 1)
    print(f"merged_files={len(files)} updated_words={merged} with_examples={complete}/{len(words)}")
    print(f"wrote {OUT}")
    print(f"wrote {PUBLIC}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
