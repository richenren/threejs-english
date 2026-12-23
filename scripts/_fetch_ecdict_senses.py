#!/usr/bin/env python3
"""Stream ECDICT CSV (MIT) and extract translation senses for curriculum words.

Does not keep the full ~170MB CSV on disk unless --cache-csv is passed.
"""
from __future__ import annotations

import argparse
import csv
import io
import json
import os
from pathlib import Path
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data" / "ipa-dict" / "ecdict_translation_subset.json"
ENRICH = ROOT / "data" / "vocabulary-enrichment.json"
CSV_CACHE = ROOT / "data" / "ipa-dict" / "ecdict.csv"
ECDICT_URL = "https://raw.githubusercontent.com/skywind3000/ECDICT/master/ecdict.csv"


def clear_proxy_env() -> None:
    for k in list(os.environ):
        if "proxy" in k.lower():
            os.environ.pop(k, None)


def curriculum_words() -> set[str]:
    data = json.loads(ENRICH.read_text(encoding="utf-8"))
    return {w.lower() for w in (data.get("words") or {})}


def open_csv(cache: bool) -> io.TextIOBase:
    if CSV_CACHE.is_file() and CSV_CACHE.stat().st_size > 1_000_000:
        print(f"using cached {CSV_CACHE}")
        return CSV_CACHE.open("r", encoding="utf-8", errors="replace", newline="")

    clear_proxy_env()
    print(f"streaming {ECDICT_URL} ...")
    req = Request(ECDICT_URL, headers={"User-Agent": "threejs-english-vocab/1.0"})
    resp = urlopen(req, timeout=600)
    if cache:
        CSV_CACHE.parent.mkdir(parents=True, exist_ok=True)
        print(f"caching to {CSV_CACHE} ...")
        data = resp.read()
        CSV_CACHE.write_bytes(data)
        print(f"saved {CSV_CACHE.stat().st_size} bytes")
        return CSV_CACHE.open("r", encoding="utf-8", errors="replace", newline="")
    return io.TextIOWrapper(resp, encoding="utf-8", errors="replace", newline="")


def extract(fh: io.TextIOBase, wanted: set[str]) -> dict[str, str]:
    out: dict[str, str] = {}
    reader = csv.DictReader(fh)
    for row in reader:
        w = (row.get("word") or "").strip().lower()
        if w not in wanted or w in out:
            continue
        trans = (row.get("translation") or "").strip()
        if trans:
            out[w] = trans
        if len(out) >= len(wanted):
            break
    return out


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--cache-csv", action="store_true")
    args = parser.parse_args()

    wanted = curriculum_words()
    print(f"curriculum words: {len(wanted)}")
    with open_csv(cache=args.cache_csv) as fh:
        subset = extract(fh, wanted)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(subset, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"extracted {len(subset)}/{len(wanted)} -> {OUT}")
    for w in ("apple", "light", "present", "bank", "can", "orange", "right", "run"):
        print("---", w, "---")
        print((subset.get(w) or "")[:240].replace("\\n", " | "))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
