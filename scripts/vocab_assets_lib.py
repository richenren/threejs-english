"""Shared vocabulary asset helpers: curriculum order, cards, manifest, classification."""
from __future__ import annotations

import json
import re
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
CORE_ORDER = ROOT / "frontend/src/game/coreVocabularyOrder.ts"
CSV_PATH = ROOT / "backend/src/main/resources/vocabulary/common-english-2000.csv"
OUT = ROOT / "frontend/public/vocabulary-assets"
MANIFEST_PATH = ROOT / "data/vocabulary-assets-manifest.json"
SCRIPTS = ROOT / "scripts"
SIZE = 512

FONT_EN = r"C:\Windows\Fonts\arialbd.ttf"
FONT_EN_REG = r"C:\Windows\Fonts\arial.ttf"
FONT_CN = r"C:\Windows\Fonts\msyh.ttc"

GRAMMAR_WORDS = {
    "a", "an", "the", "is", "am", "are", "be", "been", "being", "was", "were",
    "do", "does", "did", "have", "has", "had", "will", "would", "shall", "should",
    "can", "could", "may", "might", "must", "ought",
    "if", "because", "than", "as", "of", "its", "until", "while", "since", "or",
}

GLYPH_HINTS = (
    "因为", "虽然", "但是", "可能", "必须", "应该", "非常", "已经", "总是", "从未",
    "也许", "关于", "如果", "是否", "或者", "所以", "可以", "将会", "存在", "思想",
    "感觉", "理解", "记得", "相信", "希望", "重要", "不同", "相同", "问题", "原因",
    "意思", "任何", "某", "没什么", "一切", "每个", "无论", "大概", "确切", "忘记",
    "发生", "稍后", "以前", "仍然", "只是", "也", "还", "太", "很", "更",
)


def load_font(path: str, size: int, index: int = 0) -> ImageFont.FreeTypeFont:
    try:
        return ImageFont.truetype(path, size, index=index)
    except OSError:
        return ImageFont.truetype(path, size)


def fit_text(
    draw: ImageDraw.ImageDraw,
    text: str,
    font_path: str,
    max_w: int,
    start: int,
    min_size: int = 18,
    index: int = 0,
) -> ImageFont.FreeTypeFont:
    size = start
    while size >= min_size:
        font = load_font(font_path, size, index)
        bbox = draw.textbbox((0, 0), text, font=font)
        if bbox[2] - bbox[0] <= max_w:
            return font
        size -= 2
    return load_font(font_path, min_size, index)


def rounded_bg(kind: str) -> tuple[Image.Image, ImageDraw.ImageDraw, str]:
    img = Image.new("RGB", (SIZE, SIZE), "#F7F3EA")
    draw = ImageDraw.Draw(img)
    if kind == "grammar":
        accent, panel = "#2F6F8F", "#E8F2F7"
        tag = "语法卡"
    else:
        accent, panel = "#B8793A", "#F3E6D4"
        tag = "字卡"
    draw.rounded_rectangle((28, 28, SIZE - 28, SIZE - 28), radius=36, fill=panel, outline=accent, width=4)
    draw.rounded_rectangle((48, 48, 220, 92), radius=16, fill=accent)
    tag_font = load_font(FONT_CN, 22)
    tb = draw.textbbox((0, 0), tag, font=tag_font)
    tw = tb[2] - tb[0]
    draw.text((48 + (172 - tw) // 2, 58), tag, font=tag_font, fill="white")
    return img, draw, accent


def center_text(
    draw: ImageDraw.ImageDraw, text: str, font: ImageFont.FreeTypeFont, y: int, fill: str
) -> None:
    bbox = draw.textbbox((0, 0), text, font=font)
    w = bbox[2] - bbox[0]
    draw.text(((SIZE - w) // 2, y), text, font=font, fill=fill)


def make_card(word: str, cn: str, example: str, kind: str) -> Image.Image:
    img, draw, accent = rounded_bg(kind)
    word_font = fit_text(draw, word, FONT_EN, SIZE - 100, 120 if len(word) <= 4 else 96)
    cn_font = fit_text(draw, cn, FONT_CN, SIZE - 100, 36, 20)
    ex_font = fit_text(draw, example, FONT_EN_REG, SIZE - 110, 28, 16)
    wb = draw.textbbox((0, 0), word, font=word_font)
    word_h = wb[3] - wb[1]
    center_text(draw, word, word_font, 160, "#1F2A37")
    center_text(draw, cn, cn_font, 160 + word_h + 28, "#4B5563")
    draw.line((90, 360, SIZE - 90, 360), fill=accent, width=2)
    center_text(draw, example, ex_font, 390, "#334155")
    return img


def load_csv_meanings() -> dict[str, str]:
    meanings: dict[str, str] = {}
    for i, line in enumerate(CSV_PATH.read_text(encoding="utf-8").splitlines()):
        if i == 0 or not line.strip():
            continue
        parts = line.split(",", 1)
        w = parts[0].strip().lower()
        cn = parts[1].strip() if len(parts) > 1 else w
        meanings[w] = cn.split("；")[0].split(";")[0].strip()
    return meanings


def curriculum_words() -> list[str]:
    core = [
        m.group(1).lower()
        for m in re.finditer(r'"([^"]+)"', CORE_ORDER.read_text(encoding="utf-8"))
    ]
    rows = []
    for i, line in enumerate(CSV_PATH.read_text(encoding="utf-8").splitlines()):
        if i == 0 or not line.strip():
            continue
        rows.append(line.split(",", 1)[0].strip().lower())
    ordered: list[str] = []
    used: set[str] = set()
    for w in core:
        if w not in used:
            ordered.append(w)
            used.add(w)
    for w in rows:
        if w not in used:
            ordered.append(w)
            used.add(w)
    return ordered


def load_meta_overrides() -> dict[str, dict]:
    overrides: dict[str, dict] = {}
    for path in sorted(SCRIPTS.glob("_batch_*_meta.json")):
        try:
            items = json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            continue
        for item in items:
            overrides[item["word"].lower()] = item
    return overrides


def short_cn(meaning: str) -> str:
    m = meaning.split("；")[0].split(";")[0].split(",")[0].strip()
    return m[:24] if m else meaning[:24]


def default_example(word: str, kind: str) -> str:
    if kind == "grammar":
        return f"I {word} happy." if word in {"am", "is", "are"} else f"… {word} …"
    return f"I see {word}."


def classify_asset_kind(word: str, meaning_cn: str, override: dict | None) -> str:
    if override and override.get("kind"):
        return override["kind"]
    w = word.lower()
    if w in GRAMMAR_WORDS:
        return "grammar"
    if any(h in meaning_cn for h in GLYPH_HINTS) and len(w) <= 12:
        return "glyph"
    if len(w) <= 2 or w in {"so", "just", "also", "too", "very", "much", "even", "still", "only"}:
        return "glyph"
    return "scene"


def meta_for_word(word: str, meanings: dict[str, str], overrides: dict[str, dict]) -> dict:
    w = word.lower()
    ov = overrides.get(w)
    cn_raw = meanings.get(w, w)
    cn = ov.get("cn") if ov and ov.get("cn") else short_cn(cn_raw)
    kind = classify_asset_kind(w, cn_raw, ov)
    example = ov.get("example") if ov and ov.get("example") else default_example(w, kind)
    return {"word": w, "kind": kind, "cn": cn, "example": example}


def normalize_asset_name(word: str) -> str:
    """Match frontend normalizeVocabularyAssetName (ice cream -> ice-cream)."""
    name = word.strip().lower().replace("’", "-").replace("'", "-")
    name = re.sub(r"\s+", "-", name)
    name = re.sub(r"[^a-z0-9-]", "", name)
    name = re.sub(r"-+", "-", name).strip("-")
    return name


def asset_webp_path(word: str) -> Path:
    return OUT / f"{normalize_asset_name(word)}.webp"


def save_webp(img: Image.Image, word: str, quality: int = 82) -> Path:
    dest = asset_webp_path(word)
    img.save(dest, "WEBP", quality=quality, method=6)
    return dest


def save_scene_webp(src: Path, word: str) -> Path:
    img = Image.open(src).convert("RGB").resize((SIZE, SIZE), Image.Resampling.LANCZOS)
    return save_webp(img, word, quality=82)


def load_manifest() -> dict:
    return json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))


def manifest_words(manifest: dict) -> set[str]:
    return {a["word"].lower() for a in manifest.get("assets", [])}


def upsert_manifest_entry(manifest: dict, word: str, kind: str, style: str) -> None:
    name = normalize_asset_name(word)
    entry = {
        "word": word,
        "path": f"/vocabulary-assets/{name}.webp",
        "sourceType": "generated",
        "license": "project-generated",
        "status": "approved",
        "style": style,
        "assetKind": kind,
    }
    by_word = {a["word"].lower(): i for i, a in enumerate(manifest["assets"])}
    key = word.lower()
    if key in by_word:
        manifest["assets"][by_word[key]] = entry
    else:
        manifest["assets"].append(entry)


def write_manifest(manifest: dict) -> None:
    MANIFEST_PATH.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def missing_words(limit: int | None = None) -> list[str]:
    words = curriculum_words()
    manifest = load_manifest()
    in_manifest = manifest_words(manifest)
    missing: list[str] = []
    for w in words:
        webp = asset_webp_path(w)
        if w not in in_manifest or not webp.is_file() or webp.stat().st_size < 500:
            missing.append(w)
        if limit and len(missing) >= limit:
            break
    return missing


def scene_prompt(word: str, cn: str, kind: str) -> str:
    return (
        f"Photorealistic children's vocabulary {'scene' if kind == 'scene' else 'card'} for {word.upper()}. "
        f"Meaning: {cn}. "
        "Child-safe, wholesome, soft studio lighting, clean light cream background, "
        "no blood, no violence, no horror, no text, no watermark, square 1:1."
    )
