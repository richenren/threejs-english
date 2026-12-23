#!/usr/bin/env python3
"""Validate done_XXX.json in this folder."""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

BATCH = Path(__file__).resolve().parent
BANNED_STARTS = (
    "Please pass the ",
    "Please pass ",
    "Mum bought ",
    "I put away ",
    "I put the ",
    "There is a ",
    "There is an ",
    "Can you find the ",
    "Can you find ",
    "We need a ",
    "We need an ",
    "Look at the little ",
    "We feed the ",
    "Mum washed the ",
    "Please share the ",
    "The book is on the ",
    "I eat a ",
    "I eat an ",
    "Wash your ",
    "Touch your ",
    "My ",
    "I love my ",
    "This is my ",
    "A ",
    "Tell me about the ",
    "Look at the ",
    "We buy a ",
    "We buy an ",
    "The ",
)


def skeleton(en: str, word: str) -> str:
    return re.sub(rf"(?i)\b{re.escape(word)}\b", "{w}", en)


def word_count(s: str) -> int:
    return len(s.split())


def validate(path: Path, pending_path: Path) -> list[str]:
    errs: list[str] = []
    pending = json.loads(pending_path.read_text(encoding="utf-8"))
    expected = [x["word"] for x in pending]
    data = json.loads(path.read_text(encoding="utf-8"))
    if set(data.keys()) != set(expected):
        missing = set(expected) - set(data.keys())
        extra = set(data.keys()) - set(expected)
        if missing:
            errs.append(f"missing words: {sorted(missing)[:5]}...")
        if extra:
            errs.append(f"extra words: {sorted(extra)[:5]}...")

    skels: dict[str, str] = {}
    for w in expected:
        val = data.get(w)
        if not val:
            continue
        exs = val.get("examples") or []
        if not (3 <= len(exs) <= 6):
            errs.append(f"{w}: need 3-6 examples, got {len(exs)}")
        senses = set()
        for i, e in enumerate(exs):
            en = (e.get("en") or "").strip()
            cn = (e.get("cn") or "").strip()
            sense = (e.get("sense") or "").strip()
            if not en or not cn:
                errs.append(f"{w}[{i}]: empty en/cn")
                continue
            if w not in en.lower():
                errs.append(f"{w}[{i}]: word not in en: {en}")
            if word_count(en) > 12:
                errs.append(f"{w}[{i}]: >12 words: {en}")
            for banned in BANNED_STARTS:
                if en.startswith(banned):
                    # allow "My dad" etc — only block "My X is kind" style
                    if banned == "My " and " is kind" not in en:
                        break
                    if banned == "The " and not any(
                        x in en for x in (" is sweet", " is cute", " is on the table", " looks beautiful")
                    ):
                        break
                    if banned == "A " and " can run fast" not in en:
                        break
                    errs.append(f"{w}[{i}]: banned start: {en}")
                    break
            sk = skeleton(en, w)
            if sk in skels.values():
                errs.append(f"{w}[{i}]: duplicate skeleton with {skels[sk]}: {sk}")
            else:
                for ow, osk in skels.items():
                    if osk == sk:
                        errs.append(f"{w}[{i}]: duplicate skeleton with {ow}: {sk}")
                        break
                skels[w] = sk
            if sense:
                senses.add(sense)
        meaning = next((x["meaningCn"] for x in pending if x["word"] == w), "")
        parts = [p.strip() for p in meaning.split("；") if p.strip()]
        if len(parts) > 1 and len(senses) < 2:
            errs.append(f"{w}: multi-sense meaning but only one sense in examples: {senses}")
    return errs


def main() -> int:
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 8
    path = BATCH / f"done_{n:03d}.json"
    pending = BATCH / f"pending_{n:03d}.json"
    errs = validate(path, pending)
    if errs:
        print(f"FAIL {path.name}:")
        for e in errs[:40]:
            print(" ", e)
        if len(errs) > 40:
            print(f"  ... and {len(errs)-40} more")
        return 1
    data = json.loads(path.read_text(encoding="utf-8"))
    nex = sum(len(v.get("examples") or []) for v in data.values())
    print(f"OK {path.name}: words={len(data)} examples={nex}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
