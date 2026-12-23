#!/usr/bin/env python3
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).parent


def pending_path(n: int) -> Path:
    return ROOT / f"pending_{n:03d}.json"


def done_path(n: int) -> Path:
    return ROOT / f"done_{n:03d}.json"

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

BANNED_ANYWHERE = (
    "on the table",
    "looks beautiful",
    "Tell me about the ",
    "Look at the little ",
    "We buy a ",
    "I eat a ",
    "Wash your ",
    "Touch your ",
    "I love my ",
    "This is my ",
    "I see the ",
    "Please pass ",
    "Can you find ",
)


def wc(en: str) -> int:
    return len(re.findall(r"\b[\w']+\b", en))


def validate_batch(n: int) -> tuple[int, list[str]]:
    pending = json.loads(pending_path(n).read_text(encoding="utf-8"))
    done = json.loads(done_path(n).read_text(encoding="utf-8"))
    words = [x["word"] for x in pending]
    errs: list[str] = []
    if set(words) != set(done.keys()):
        missing = set(words) - set(done.keys())
        extra = set(done.keys()) - set(words)
        if missing:
            errs.append(f"missing: {sorted(missing)}")
        if extra:
            errs.append(f"extra: {sorted(extra)}")
    for w in words:
        val = done.get(w)
        if not val:
            continue
        exs = val.get("examples") or []
        if not (2 <= len(exs) <= 6):
            errs.append(f"{w}: count {len(exs)}")
        for i, e in enumerate(exs):
            en = (e.get("en") or "").strip()
            cn = (e.get("cn") or "").strip()
            sense = (e.get("sense") or "").strip()
            if not en or not cn or not sense:
                errs.append(f"{w}[{i}]: empty field")
            if w.lower() not in en.lower():
                errs.append(f"{w}[{i}]: word missing in en")
            if wc(en) > 12:
                errs.append(f"{w}[{i}]: {wc(en)} words > 12: {en}")
            if any(en.startswith(p) for p in BANNED_PREFIXES):
                errs.append(f"{w}[{i}]: banned prefix: {en}")
            low = en.lower()
            for b in BANNED_ANYWHERE:
                if b.lower() in low:
                    errs.append(f"{w}[{i}]: banned phrase {b}: {en}")
            if re.search(rf"\bthe {re.escape(w)}\b is (sweet|cute)\b", low):
                errs.append(f"{w}[{i}]: template sweet/cute")
            if re.search(rf"\ba {re.escape(w)}\b can run fast\b", low):
                errs.append(f"{w}[{i}]: template run fast")
            if re.search(rf"\bmy {re.escape(w)}\b is kind\b", low):
                errs.append(f"{w}[{i}]: template kind")
    return len(words), errs


def main() -> int:
    start, end = 32, 39
    if len(sys.argv) >= 3:
        start, end = int(sys.argv[1]), int(sys.argv[2])
    total = 0
    bad = 0
    for n in range(start, end + 1):
        if not done_path(n).is_file():
            print(f"{n}: MISSING done file")
            bad += 1
            continue
        cnt, errs = validate_batch(n)
        total += cnt
        done_data = json.loads(done_path(n).read_text(encoding="utf-8"))
        ex_count = sum(
            len(done_data[w["word"]]["examples"])
            for w in json.loads(pending_path(n).read_text(encoding="utf-8"))
            if w["word"] in done_data
        )
        print(f"done_{n:03d}: words={cnt} examples={ex_count} errors={len(errs)}")
        for e in errs[:8]:
            print(f"  {e}")
        if len(errs) > 8:
            print(f"  ... +{len(errs)-8} more")
        if errs:
            bad += 1
    print(f"TOTAL words={total} batches_ok={end-start+1-bad}")
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
