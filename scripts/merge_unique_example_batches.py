#!/usr/bin/env python3
"""Merge unique example batches + report template collision stats."""
from __future__ import annotations

import json
import re
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data" / "vocabulary-enrichment.json"
PUBLIC = ROOT / "frontend" / "public" / "data" / "vocabulary-enrichment.json"
BATCH = ROOT / "scripts" / "_unique_example_batches"

BANNED_PREFIXES = (
    "Please pass the ",
    "Mum bought ",
    "I put the ",
    "There is a ",
    "There is an ",
    "Can you find the ",
    "We need a ",
    "We need an ",
    "Look at the little ",
    "We feed the ",
    "Mum washed the ",
    "Please share the ",
    "The book is on the ",
)


def skeleton(en: str, word: str) -> str:
    return re.sub(rf"(?i)\b{re.escape(word)}\b", "{w}", en)


def main() -> int:
    data = json.loads(OUT.read_text(encoding="utf-8"))
    words = data.get("words") or {}
    merged = 0
    for path in sorted(BATCH.glob("done_*.json")):
        payload = json.loads(path.read_text(encoding="utf-8"))
        items = payload.items() if isinstance(payload, dict) else []
        if isinstance(payload, list):
            items = [(x.get("word", ""), x) for x in payload]
        for key, val in items:
            w = str(key).lower().strip()
            if w not in words or not isinstance(val, dict):
                continue
            ex = val.get("examples") or []
            clean = []
            for e in ex[:6]:
                if not isinstance(e, dict):
                    continue
                en = str(e.get("en") or "").strip()
                cn = str(e.get("cn") or "").strip()
                sense = str(e.get("sense") or "").strip()
                if not en or not cn:
                    continue
                if w not in en.lower():
                    continue
                if any(en.startswith(p) for p in BANNED_PREFIXES):
                    continue
                clean.append({"en": en, "cn": cn, **({"sense": sense} if sense else {})})
            if clean:
                words[w]["examples"] = clean
                merged += 1

    # collision report
    skel = Counter()
    for w, e in words.items():
        for x in e.get("examples") or []:
            skel[skeleton(x.get("en") or "", w)] += 1
    hot = [(s, c) for s, c in skel.items() if c >= 5]
    hot.sort(key=lambda x: -x[1])

    data["words"] = words
    data["source"] = data.get("source") or {}
    data["source"]["examples"] = "unique agent-written child-safe examples (anti-template redo)"
    text = json.dumps(data, ensure_ascii=False, indent=2) + "\n"
    OUT.write_text(text, encoding="utf-8")
    PUBLIC.parent.mkdir(parents=True, exist_ok=True)
    PUBLIC.write_text(text, encoding="utf-8")

    complete = sum(1 for e in words.values() if len(e.get("examples") or []) >= 2)
    print(f"merged={merged} complete>={2}:{complete}/{len(words)}")
    print(f"skeletons>=5: {len(hot)}")
    for s, c in hot[:15]:
        print(f"  {c}  {s}")
    print(f"wrote {OUT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
