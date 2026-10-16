#!/usr/bin/env python3
"""
Generate phonetic + example enrichment for the 2073 curriculum words.

Phonetics (offline):
  - US: data/ipa-dict/en_US.txt (open-dict-data/ipa-dict)
  - UK: data/ipa-dict/en_UK.txt, fallback ECDICT subset

Examples (needs OPENAI_API_KEY):
  - 3 child-safe sentences with Chinese translations each

Usage:
  # phonetics only (default, no API key)
  python scripts/generate_vocab_enrichment.py

  # phonetics + examples
  python scripts/generate_vocab_enrichment.py --examples

  # resume / limit
  python scripts/generate_vocab_enrichment.py --examples --max-words 20 --batch-size 5
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from vocab_assets_lib import (
    SCRIPTS,
    curriculum_words,
    load_csv_meanings,
    load_meta_overrides,
    meta_for_word,
    short_cn,
)
from vocab_auto_generate import has_openai_key, load_local_env, log, openai_proxy_handler

ROOT = SCRIPTS.parent
IPA_DIR = ROOT / "data" / "ipa-dict"
OUT_PATH = ROOT / "data" / "vocabulary-enrichment.json"
CORE_CSV = ROOT / "backend/src/main/resources/core-vocabulary/kids-core-2000.csv"

MANUAL_PHONETIC = {
    "ice cream": {"us": "/ˈaɪs ˌkɹim/", "uk": "/ˈaɪs kɹiːm/"},
    "living room": {"us": "/ˈlɪvɪŋ ˌɹum/", "uk": "/ˈlɪvɪŋ ɹuːm/"},
    "schoolbag": {"us": "/ˈskulˌbæɡ/", "uk": "/ˈskuːlbæɡ/"},
}

# Kid-friendly gloss overrides when ECDICT first sense is awkward.
MANUAL_CN = {
    "blueberry": "蓝莓",
    "ice cream": "冰淇淋",
    "living room": "客厅",
    "schoolbag": "书包",
    "hamburger": "汉堡包",
    "yogurt": "酸奶",
    "noodle": "面条",
    "cookie": "饼干",
    "chopsticks": "筷子",
    "fridge": "冰箱",
}


def pick_first_ipa(raw: str) -> str:
    """Pick the first pronunciation; fix slash pairs like '/ðə, ði/' -> '/ðə/'."""
    s = raw.strip()
    if not s:
        return ""
    # Alternatives are often written inside one slash pair: /a, b/
    if s.startswith("/") and "," in s:
        first = s.split(",", 1)[0].strip()
        if not first.endswith("/"):
            first += "/"
        return first
    # Or as separate slash groups: /a/, /b/
    m = re.match(r"/[^/]+/", s)
    if m:
        return m.group(0)
    part = s.split(",")[0].strip()
    if not part.startswith("/"):
        part = f"/{part.strip('/')}/"
    elif not part.endswith("/"):
        part += "/"
    return part


def load_ipa_txt(path: Path) -> dict[str, str]:
    out: dict[str, str] = {}
    if not path.is_file():
        return out
    for line in path.read_text(encoding="utf-8").splitlines():
        if "\t" not in line:
            continue
        word, ipa = line.split("\t", 1)
        word = word.strip().lower()
        ipa = pick_first_ipa(ipa)
        if word and ipa and word not in out:
            out[word] = ipa
    return out


def normalize_ecdict_phonetic(raw: str) -> str:
    s = raw.strip().strip("/")
    if not s:
        return ""
    s = s.replace("ә", "ə").replace("Ё", "ə")
    s = s.replace("^", "ɡ")
    s = re.sub(r"(?<!ː):", "ː", s)
    s = s.replace("'", "ˈ").replace(",", "ˌ")
    if not s.startswith("/"):
        s = f"/{s}/"
    return s


def load_ecdict_subset() -> dict[str, str]:
    path = IPA_DIR / "ecdict_phonetic_subset.json"
    if not path.is_file():
        return {}
    raw = json.loads(path.read_text(encoding="utf-8"))
    return {k.lower(): normalize_ecdict_phonetic(v) for k, v in raw.items() if v}


def resolve_phonetics(
    word: str,
    us_map: dict[str, str],
    uk_map: dict[str, str],
    ecdict: dict[str, str],
) -> tuple[str, str]:
    w = word.lower().strip()
    if w in MANUAL_PHONETIC:
        return MANUAL_PHONETIC[w]["us"], MANUAL_PHONETIC[w]["uk"]

    us = us_map.get(w, "")
    uk = uk_map.get(w, "")
    ed = ecdict.get(w, "")

    if not us and " " in w:
        parts = [us_map.get(p, ecdict.get(p, "")) for p in w.split()]
        if all(parts):
            us = "/" + " ".join(p.strip("/") for p in parts) + "/"
    if not uk and " " in w:
        parts = [uk_map.get(p, ecdict.get(p, "")) for p in w.split()]
        if all(parts):
            uk = "/" + " ".join(p.strip("/") for p in parts) + "/"

    if not us:
        us = ed
    if not uk:
        uk = ed or us
    return us, uk


def load_enrichment() -> dict:
    if OUT_PATH.is_file():
        try:
            return json.loads(OUT_PATH.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            pass
    return {
        "version": 1,
        "generatedAt": None,
        "source": {
            "phoneticUs": "open-dict-data/ipa-dict en_US",
            "phoneticUk": "open-dict-data/ipa-dict en_UK + ECDICT fallback",
            "examples": "openai-compatible chat completions (child-safe)",
        },
        "words": {},
    }


def save_enrichment(data: dict) -> None:
    data["generatedAt"] = datetime.now(timezone.utc).isoformat()
    data["count"] = len(data.get("words", {}))
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    text = json.dumps(data, ensure_ascii=False, indent=2) + "\n"
    OUT_PATH.write_text(text, encoding="utf-8")
    # Frontend serves enrichment from public/data for the vocab learn card.
    public_copy = ROOT / "frontend" / "public" / "data" / "vocabulary-enrichment.json"
    public_copy.parent.mkdir(parents=True, exist_ok=True)
    public_copy.write_text(text, encoding="utf-8")


def chat_json(messages: list[dict], model: str) -> dict:
    api_key = os.environ["OPENAI_API_KEY"]
    base = os.environ.get("OPENAI_BASE_URL", "https://api.openai.com/v1").rstrip("/")
    body = json.dumps(
        {
            "model": model,
            "temperature": 0.4,
            "response_format": {"type": "json_object"},
            "messages": messages,
        }
    ).encode("utf-8")
    req = urllib.request.Request(
        f"{base}/chat/completions",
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
    opener = urllib.request.build_opener(*handlers) if handlers else urllib.request.build_opener()
    with opener.open(req, timeout=90) as resp:
        payload = json.loads(resp.read().decode("utf-8"))
    content = payload["choices"][0]["message"]["content"]
    return json.loads(content)


def generate_examples_batch(items: list[dict], model: str) -> dict[str, list[dict]]:
    """items: [{word, meaningCn}] -> {word: [{en, cn}, ...]}"""
    catalog = "\n".join(f"- {it['word']}: {it['meaningCn']}" for it in items)
    system = (
        "You create child-safe English vocabulary examples for ages 5-8 (Chinese learners). "
        'Return ONLY JSON object with key "items": an array of '
        '{"word":"...","examples":[{"en":"...","cn":"..."}, ...]}. '
        "Rules: exactly 3 examples per word; short simple sentences (max 10 English words); "
        "use the target word naturally; match the given Chinese meaning; "
        "wholesome everyday contexts; no violence, romance, politics, or slang; "
        "cn must be natural Simplified Chinese."
    )
    user = f"Generate examples for these words:\n{catalog}"
    result = chat_json(
        [{"role": "system", "content": system}, {"role": "user", "content": user}],
        model=model,
    )
    out: dict[str, list[dict]] = {}
    for row in result.get("items") or []:
        word = str(row.get("word") or "").strip().lower()
        examples = []
        for ex in (row.get("examples") or [])[:3]:
            en = str(ex.get("en") or "").strip()
            cn = str(ex.get("cn") or "").strip()
            if en and cn:
                examples.append({"en": en, "cn": cn})
        if word and len(examples) == 3:
            out[word] = examples
    return out


def load_all_meanings() -> dict[str, str]:
    meanings = load_csv_meanings()
    if CORE_CSV.is_file():
        for i, line in enumerate(CORE_CSV.read_text(encoding="utf-8").splitlines()):
            if i == 0 or not line.strip():
                continue
            parts = line.split(",")
            if not parts:
                continue
            w = parts[0].strip().lower()
            cn = parts[1].strip() if len(parts) > 1 else ""
            if w and cn and w not in meanings:
                meanings[w] = short_cn(cn)
    cn_path = IPA_DIR / "ecdict_cn_subset.json"
    if cn_path.is_file():
        for w, cn in json.loads(cn_path.read_text(encoding="utf-8")).items():
            key = w.lower()
            if key not in meanings and cn:
                meanings[key] = short_cn(cn)
    meanings.update(MANUAL_CN)
    return meanings


def fill_phonetics(data: dict) -> tuple[int, int, int]:
    us_map = load_ipa_txt(IPA_DIR / "en_US.txt")
    uk_map = load_ipa_txt(IPA_DIR / "en_UK.txt")
    ecdict = load_ecdict_subset()
    meanings = load_all_meanings()
    overrides = load_meta_overrides()
    words = curriculum_words()

    us_ok = uk_ok = both = 0
    for word in words:
        meta = meta_for_word(word, meanings, overrides)
        us, uk = resolve_phonetics(word, us_map, uk_map, ecdict)
        prev = data["words"].get(word) or {}
        entry = {
            "text": word,
            "meaningCn": meta["cn"],
            "phoneticUs": us,
            "phoneticUk": uk,
            "examples": prev.get("examples") or [],
        }
        data["words"][word] = entry
        if us:
            us_ok += 1
        if uk:
            uk_ok += 1
        if us and uk:
            both += 1
    return us_ok, uk_ok, both


def fill_examples(data: dict, batch_size: int, max_words: int, sleep_s: float, model: str) -> int:
    words = curriculum_words()
    pending = [
        w
        for w in words
        if len((data["words"].get(w) or {}).get("examples") or []) < 3
    ]
    if max_words > 0:
        pending = pending[:max_words]

    done = 0
    for i in range(0, len(pending), batch_size):
        chunk = pending[i : i + batch_size]
        items = [
            {
                "word": w,
                "meaningCn": (data["words"].get(w) or {}).get("meaningCn") or w,
            }
            for w in chunk
        ]
        try:
            got = generate_examples_batch(items, model=model)
        except (urllib.error.URLError, urllib.error.HTTPError, TimeoutError, json.JSONDecodeError, KeyError) as e:
            log(f"examples batch failed at {chunk[0]}: {type(e).__name__}: {e}")
            time.sleep(max(2.0, sleep_s))
            continue

        for w in chunk:
            examples = got.get(w)
            if not examples:
                log(f"missing examples for {w}")
                continue
            data["words"][w]["examples"] = examples
            done += 1

        save_enrichment(data)
        log(f"examples progress {done}/{len(pending)} (saved)")
        if sleep_s > 0:
            time.sleep(sleep_s)
    return done


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate vocabulary phonetics and examples.")
    parser.add_argument("--examples", action="store_true", help="Also generate 3 example sentences via LLM")
    parser.add_argument("--batch-size", type=int, default=8)
    parser.add_argument("--max-words", type=int, default=0, help="Limit example generation count (0=all)")
    parser.add_argument("--sleep", type=float, default=0.8)
    parser.add_argument(
        "--model",
        default=os.environ.get("OPENAI_CHAT_MODEL") or os.environ.get("OPENAI_MODEL") or "gpt-4o-mini",
    )
    args = parser.parse_args()

    load_local_env()
    data = load_enrichment()

    log("filling phonetics...")
    us_ok, uk_ok, both = fill_phonetics(data)
    save_enrichment(data)
    total = len(curriculum_words())
    log(f"phonetics done: US {us_ok}/{total}, UK {uk_ok}/{total}, both {both}/{total}")
    log(f"wrote {OUT_PATH}")

    if not args.examples:
        log("skip examples (pass --examples to generate).")
        return 0

    if not has_openai_key():
        log("ERROR: OPENAI_API_KEY required for --examples. Set scripts/vocab_auto.env")
        return 2

    log(f"filling examples with model={args.model} batch={args.batch_size}")
    done = fill_examples(data, args.batch_size, args.max_words, args.sleep, args.model)
    save_enrichment(data)
    complete = sum(1 for w in curriculum_words() if len((data["words"].get(w) or {}).get("examples") or []) >= 3)
    log(f"examples this run: {done}; complete words: {complete}/{total}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
