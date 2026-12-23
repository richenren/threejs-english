#!/usr/bin/env python3
"""
Regenerate sense-aware child-safe EN+CN examples for vocabulary-enrichment.json.

Uses:
  - meaningCn senses (split on ； / ;)
  - fuller ECDICT translation senses when available (MIT)
  - curated CUSTOM function-word examples
  - curated multi-sense overrides for common polysemes
  - varied POS/sense templates (NOT the fixed I see / This is my / I like trio)

Usage:
  python scripts/_fetch_ecdict_senses.py          # once, refresh ECDICT subset
  python scripts/regen_examples_senses.py
  python scripts/regen_examples_senses.py --force
  python scripts/regen_examples_senses.py --write-batches   # also dump batch files
"""
from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import re
import sys
from pathlib import Path


def stable_hash(text: str) -> int:
    return int(hashlib.md5(text.encode("utf-8")).hexdigest()[:8], 16)

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = Path(__file__).resolve().parent
OUT_PATH = ROOT / "data" / "vocabulary-enrichment.json"
PUBLIC_PATH = ROOT / "frontend" / "public" / "data" / "vocabulary-enrichment.json"
KIND_PATH = ROOT / "data" / "ipa-dict" / "ecdict_kind_subset.json"
ECDICT_PATH = ROOT / "data" / "ipa-dict" / "ecdict_translation_subset.json"
BATCH_DIR = ROOT / "scripts" / "_example_batches"

VOWELS = set("aeiou")
MAX_EXAMPLES = 6


def _load_custom() -> dict[str, list[dict[str, str]]]:
    path = SCRIPTS / "fill_examples_local.py"
    spec = importlib.util.spec_from_file_location("fill_examples_local", path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"cannot load {path}")
    mod = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = mod
    spec.loader.exec_module(mod)
    return dict(mod.CUSTOM)


_CUSTOM_RAW = _load_custom()

POS_PREFIX = re.compile(
    r"^(?:n|v|vt|vi|a|adj|adv|prep|conj|pron|art|num|int|aux|pl|abbr|interj)\.\s*",
    re.I,
)
DOMAIN_PREFIX = re.compile(r"^\[.*?\]\s*")
BLOCK_SENSE = re.compile(
    r"(性欲|色情|淫|妓|裸|枪|瞄准|右派|纳粹|毒品|赌博|杀人|尸体|尸|娼|"
    r"作废|计算机|计]|医]|军]|政]|冤|伸冤|昭雪|轻浮|杰出人物)"
)
# Soft-block whole ECDICT lines that are domain-only or conjugation notes.
SKIP_LINE = re.compile(r"(的过去式|过去分词|复数|比较级|最高级)")

KID_BOOST = re.compile(
    r"(苹果|香蕉|猫|狗|书|学校|家|水|颜色|红|蓝|绿|公园|朋友|妈妈|爸爸|"
    r"吃|跑|玩|看|听|说|写|读|灯|光|礼物|银行|岸|罐头|能|右边|正确|停车|"
    r"橙子|橙色|花|鸟|鱼|球|门|窗|床|衣服|鞋|手|脚|头|眼睛|耳朵|嘴|"
    r"太阳|月亮|星星|雨|风|雪|树|草|山|河|海|车|船|飞机|火车)"
)


def article(word: str) -> str:
    w = word.strip().lower()
    first = w.split()[0] if w else ""
    return "an" if first[:1] in VOWELS else "a"


def strip_sense(s: str) -> str:
    s = s.strip().strip("。.！!？?；;，,、 ")
    s = re.sub(r"^[（(].*?[）)]\s*", "", s)
    return s.strip()


def parse_meaning_cn(meaning_cn: str) -> list[str]:
    raw = (meaning_cn or "").strip()
    if not raw:
        return []
    parts = re.split(r"[；;]", raw)
    out: list[str] = []
    seen: set[str] = set()
    for p in parts:
        s = strip_sense(p)
        if s and s not in seen:
            seen.add(s)
            out.append(s)
    return out


SKIP_SENSES = {
    "家伙",
    "容器",
    "瞄准",
    "现在的",
    "出席的",
    "发光体",
    "光源",
    "眼光",
    "火花",
    "少量的",
    "轻微的",
    "轻快的",
    "轻浮的",
    "容易的",
    "突降",
    "偶然碰到",
    "点着",
    "变亮",
    "轻地",
    "嫡亲的",
    "供认",
    "承认",
    "斥责",
    "过时",
    "生叶",
    "许可",
    "不断的",
    "终极的",
    "结局",
    "仿造",
    "模仿",
    "模范",
    "典型",
    "打扮",
    "梳妆",
    "急升",
    "猛涨",
    "烟火",
    "税款",
    "课以税",
    "脱离",
    "退场",
    "一些的",
    "高声地",
    "大声地",
    "使飞",
    "飞过",
    "星系",
    "枣椰树",
}


def parse_ecdict_translation(raw: str) -> list[tuple[str, str]]:
    """Return [(pos, sense_cn), ...] from ECDICT translation field.

    Takes at most 2 kid-friendly fragments per POS line to avoid synonym spam.
    """
    if not raw:
        return []
    text = raw.replace("\\n", "\n")
    out: list[tuple[str, str]] = []
    seen: set[str] = set()
    for line in text.split("\n"):
        line = line.strip()
        if not line or SKIP_LINE.search(line):
            continue
        line = DOMAIN_PREFIX.sub("", line).strip()
        if not line:
            continue
        pos = "n"
        m = POS_PREFIX.match(line)
        if m:
            tag = m.group(0).lower().rstrip(". ")
            pos = {"a": "adj", "vt": "v", "vi": "v"}.get(tag, tag)
            line = line[m.end() :]
        line_senses: list[tuple[str, str, float]] = []
        for part in re.split(r"[,，、/]", line):
            s = strip_sense(part)
            if not s or len(s) > 8:
                continue
            if BLOCK_SENSE.search(s) or s in SKIP_SENSES:
                continue
            if s in seen:
                continue
            if s.endswith("的") and len(s) > 3 and pos == "adj":
                # keep short kid adjectives like 轻的/红的; drop long abstract ones
                if len(s) > 4:
                    continue
            sc = kid_score(s, [], pos)
            if sc < 0:
                continue
            line_senses.append((pos, s, sc))
        line_senses.sort(key=lambda x: (-x[2], len(x[1])))
        # One best fragment per POS line (avoid synonym spam)
        for pos, s, _sc in line_senses[:1]:
            if s in seen:
                continue
            seen.add(s)
            out.append((pos, s))
    return out


def kid_score(sense: str, meaning_senses: list[str], pos: str) -> float:
    score = 0.0
    if sense in meaning_senses:
        score += 50
    for ms in meaning_senses:
        if ms and (ms in sense or sense in ms):
            score += 30
            break
    if KID_BOOST.search(sense):
        score += 20
    if 1 <= len(sense) <= 4:
        score += 8
    elif len(sense) <= 6:
        score += 3
    else:
        score -= 5
    if pos in {"n", "v", "adj", "adv", "aux"}:
        score += 2
    if BLOCK_SENSE.search(sense):
        score -= 100
    # Prefer concrete kid glosses over technical ones
    if re.search(r"(权利|正义|经营|管理|运行|连续|趋向|帐簿|名册)", sense):
        score -= 15
    return score


def _near_duplicate(a: str, b: str) -> bool:
    if a == b:
        return True
    # Treat 光/光亮 style pairs as one sense family
    if a in b or b in a:
        return True
    return False


def select_senses(
    word: str,
    meaning_cn: str,
    ecdict_raw: str,
    kind: str,
    max_senses: int = MAX_EXAMPLES,
) -> list[tuple[str, str]]:
    """Return kid-facing senses.

    Primary source: project meaningCn (split on ；).
    ECDICT extras are opt-in and heavily filtered — raw dictionary senses often
    add adult/technical verb readings that break children's examples.
    """
    meaning_senses = parse_meaning_cn(meaning_cn)
    primary_pos = {"verb": "v", "adj": "adj", "adv": "adv", "func": "func"}.get(kind, "n")
    chosen: list[tuple[str, str]] = []
    seen: set[str] = set()
    for s in meaning_senses:
        if s and s not in seen:
            chosen.append((primary_pos, s))
            seen.add(s)

    # Concrete nouns: do NOT pull ECDICT verb/tech senses (pan→摇镜头, nose→探听).
    # Polysemy for kids is handled by CURATED + meaningCn multi-gloss.
    if kind == "noun":
        if not chosen:
            chosen = [("n", (meaning_cn.strip() or word))]
        return chosen[:max_senses]

    # For verb/adj/func, allow at most 1 high-score ECDICT extra sense.
    ecdict = parse_ecdict_translation(ecdict_raw)
    ranked = sorted(
        ((pos, s, kid_score(s, meaning_senses, pos)) for pos, s in ecdict),
        key=lambda x: (-x[2], len(x[1])),
    )
    for pos, s, sc in ranked:
        if len(chosen) >= max_senses:
            break
        if s in seen or sc < 28:
            continue
        if any(_near_duplicate(s, prev) for _, prev in chosen):
            continue
        if "..." in s or "…" in s:
            continue
        # Keep same POS family as the word kind
        if kind == "verb" and not pos.startswith("v"):
            continue
        if kind == "adj" and pos != "adj":
            continue
        chosen.append((pos, s))
        seen.add(s)
        break

    if not chosen:
        chosen = [(primary_pos, meaning_cn.strip() or word)]
    return chosen[:max_senses]


def sense_bucket(sense: str, pos: str, kind: str = "noun") -> str:
    """Pick template family. Prefer POS/kind over Chinese keyword heuristics."""
    s = sense
    # True auxiliaries / modals only — NOT all "func" (preps/pronouns).
    if pos == "aux" or re.search(r"^(能|会|可以|将|必须|应该|可能)$", s):
        return "aux"
    if pos in {"prep", "conj", "pron", "art", "func"} or kind == "func":
        return "func"
    # Verbs: trust POS first; Chinese cues only when kind is already verb-ish.
    if pos in {"v", "vt", "vi"} or kind == "verb":
        return "verb"
    if pos == "adj" or kind == "adj" or (s.endswith("的") and kind != "noun"):
        return "adj"
    if pos == "adv" or kind == "adv" or s.endswith("地"):
        return "adv"
    if re.search(r"(苹果|香蕉|橙|梨|桃|葡萄|草莓|西瓜|柠檬|芒果|菠萝|凤梨|水果|面包|米饭|牛奶|水|茶|果汁|蛋糕|糖|蛋|肉|鱼|饭|菜)", s):
        return "food"
    if re.search(r"(猫|狗|鸟|鱼|马|牛|羊|猪|兔|熊|狮|虎|鸭|鸡|虫|蜜蜂|蝴蝶|动物)", s):
        return "animal"
    if re.search(r"(红|蓝|绿|黄|白|黑|粉|紫|橙|灰|棕|颜色)", s) and "色" in s:
        return "color"
    if re.search(r"(手|脚|头|眼|耳|嘴|鼻|脸|牙|头发|身体|臂|腿)", s):
        return "body"
    if re.search(r"(学校|家|公园|商店|医院|图书馆|教室|房间|厨房|花园|动物园|海滩|农场)", s):
        return "place"
    if re.search(r"(母亲|妈妈|父亲|爸爸|哥哥|姐姐|弟弟|妹妹|老师|朋友|孩子|宝宝|男孩|女孩)", s):
        return "person"
    return "noun"


def templates_for(bucket: str) -> list[tuple[str, str]]:
    """(en_fmt, cn_fmt) using {w} {art} {cn}."""
    if bucket == "verb":
        return [
            ("I {w} every day.", "我每天都{cn}。"),
            ("Can you {w} with me?", "你能和我一起{cn}吗？"),
            ("Let's {w} together.", "我们一起{cn}吧。"),
            ("She can {w} well.", "她很会{cn}。"),
            ("We {w} at school.", "我们在学校{cn}。"),
        ]
    if bucket == "adj":
        return [
            ("It looks {w}.", "它看起来很{cn}。"),
            ("You are so {w}.", "你真{cn}。"),
            ("What a {w} day!", "多么{cn}的一天啊！"),
            ("My bag is {w}.", "我的包很{cn}。"),
            ("She feels {w} today.", "她今天觉得{cn}。"),
        ]
    if bucket == "adv":
        return [
            ("Please speak {w}.", "请{cn}说。"),
            ("She runs {w}.", "她跑得{cn}。"),
            ("I can do it {w}.", "我可以{cn}做。"),
            ("Walk {w}, please.", "请{cn}走。"),
        ]
    if bucket == "aux":
        return [
            ("I {w} swim.", "我{cn}游泳。"),
            ("{W} you help me?", "你{cn}帮我吗？"),
            ("She {w} draw well.", "她{cn}画得很好。"),
        ]
    if bucket == "func":
        # Generic function-word fallback; CUSTOM/CURATED should cover most of these.
        return [
            ("Listen for the word \"{w}\".", "听听单词“{w}”（{cn}）。"),
            ("This sentence uses \"{w}\".", "这句话用到了“{w}”。"),
            ("Can you say \"{w}\"?", "你会说“{w}”吗？"),
        ]
    if bucket == "food":
        return [
            ("I eat {art} {w}.", "我吃一个{cn}。"),
            ("The {w} is sweet.", "这个{cn}是甜的。"),
            ("Mum washed the {w}.", "妈妈洗了{cn}。"),
            ("Please share the {w}.", "请分享这个{cn}。"),
            ("We buy {art} {w}.", "我们买一个{cn}。"),
        ]
    if bucket == "animal":
        return [
            ("The {w} is cute.", "这只{cn}很可爱。"),
            ("I see {art} {w} outside.", "我在外面看见一只{cn}。"),
            ("A {w} can run fast.", "{cn}能跑得很快。"),
            ("Look at the little {w}.", "看这只小{cn}。"),
            ("We feed the {w}.", "我们喂{cn}。"),
        ]
    if bucket == "color":
        return [
            ("My bag is {w}.", "我的包是{cn}的。"),
            ("I color the sky {w}.", "我把天空涂成{cn}。"),
            ("She likes {w}.", "她喜欢{cn}。"),
            ("The flower is {w}.", "这朵花是{cn}的。"),
        ]
    if bucket == "body":
        return [
            ("Wash your {w}.", "洗洗你的{cn}。"),
            ("My {w} is clean.", "我的{cn}很干净。"),
            ("Touch your {w}.", "摸摸你的{cn}。"),
            ("I hurt my {w}.", "我伤到了{cn}。"),
        ]
    if bucket == "place":
        return [
            ("We go to the {w}.", "我们去{cn}。"),
            ("I am at the {w}.", "我在{cn}。"),
            ("The {w} is near.", "{cn}很近。"),
            ("Let's visit the {w}.", "我们去看看{cn}吧。"),
        ]
    if bucket == "person":
        return [
            ("This is my {w}.", "这是我的{cn}。"),
            ("I love my {w}.", "我爱我的{cn}。"),
            ("My {w} is kind.", "我的{cn}很善良。"),
            ("I hug my {w}.", "我抱抱我的{cn}。"),
            ("Where is my {w}?", "我的{cn}在哪里？"),
        ]
    # noun / default — NEVER use \"pass/bought/put away\" here (causes nonsense
    # like \"Please pass the arm\"). Mealtime \"pass\" belongs only in food bucket.
    return [
        ("Look at the {w}.", "看看这个{cn}。"),
        ("This is {art} {w}.", "这是一个{cn}。"),
        ("I know the word \"{w}\".", "我认识单词“{w}”。"),
        ("Can you say \"{w}\"?", "你会说“{w}”吗？"),
        ("Tell me about the {w}.", "跟我说说这个{cn}。"),
        ("The {w} is here.", "{cn}在这里。"),
    ]


def clean_adj_cn(cn: str) -> str:
    return cn.rstrip("的地")


def fill_template(en_fmt: str, cn_fmt: str, word: str, sense: str, bucket: str) -> dict[str, str]:
    w = word.lower().strip()
    art = article(w)
    cn = clean_adj_cn(sense) if bucket == "adj" else sense
    en = en_fmt.format(w=w, W=w.capitalize(), art=art, cn=cn)
    cn_s = cn_fmt.format(w=w, art=art, cn=cn)
    # Soft word-count cap (~12 words)
    if len(en.split()) > 12:
        en = " ".join(en.split()[:12]).rstrip(".,!?") + "."
    return {"en": en, "cn": cn_s, "sense": sense}


# ---------------------------------------------------------------------------
# Curated multi-sense examples (child-safe). These win over templates.
# ---------------------------------------------------------------------------
CURATED: dict[str, list[dict[str, str]]] = {
    "about": [
        {"en": "This book is about animals.", "cn": "这本书是关于动物的。", "sense": "关于"},
        {"en": "We talk about school.", "cn": "我们谈论学校。", "sense": "关于"},
        {"en": "I arrive at about three.", "cn": "我大约三点到。", "sense": "大约"},
    ],
    "pineapple": [
        {"en": "I cut a pineapple.", "cn": "我切了一个菠萝。", "sense": "菠萝"},
        {"en": "The pineapple is sweet.", "cn": "这个菠萝很甜。", "sense": "菠萝"},
        {"en": "Mum bought a pineapple.", "cn": "妈妈买了一个菠萝。", "sense": "菠萝"},
    ],
    "light": [
        {"en": "Please turn on the light.", "cn": "请打开灯。", "sense": "灯"},
        {"en": "The bag is light.", "cn": "这个包很轻。", "sense": "轻的"},
        {"en": "The room is light.", "cn": "房间很明亮。", "sense": "明亮的"},
        {"en": "Dad lights the candle.", "cn": "爸爸点燃蜡烛。", "sense": "点燃"},
    ],
    "present": [
        {"en": "I got a birthday present.", "cn": "我收到一份生日礼物。", "sense": "礼物"},
        {"en": "She is present today.", "cn": "她今天出席了。", "sense": "出席"},
        {"en": "We live in the present.", "cn": "我们活在现在。", "sense": "现在"},
        {"en": "Please present your drawing.", "cn": "请展示你的画。", "sense": "展示"},
    ],
    "bank": [
        {"en": "Mum goes to the bank.", "cn": "妈妈去银行。", "sense": "银行"},
        {"en": "We sit by the river bank.", "cn": "我们坐在河岸边。", "sense": "岸"},
    ],
    "can": [
        {"en": "I can swim.", "cn": "我会游泳。", "sense": "能"},
        {"en": "Can you help me?", "cn": "你能帮我吗？", "sense": "可以"},
        {"en": "Open the can carefully.", "cn": "小心打开罐头。", "sense": "罐头"},
    ],
    "right": [
        {"en": "That answer is right.", "cn": "那个答案是对的。", "sense": "对的"},
        {"en": "Turn right at the park.", "cn": "在公园右转。", "sense": "右边"},
        {"en": "Please sit on my right.", "cn": "请坐在我右边。", "sense": "右边"},
    ],
    "left": [
        {"en": "Turn left here.", "cn": "在这里左转。", "sense": "左边"},
        {"en": "I left my bag at home.", "cn": "我把包落在家里了。", "sense": "留下"},
    ],
    "park": [
        {"en": "We play in the park.", "cn": "我们在公园玩。", "sense": "公园"},
        {"en": "Dad parks the car.", "cn": "爸爸停车。", "sense": "停车"},
    ],
    "book": [
        {"en": "I read a funny book.", "cn": "我读一本有趣的书。", "sense": "书"},
        {"en": "Mum books a room.", "cn": "妈妈预订房间。", "sense": "预订"},
    ],
    "orange": [
        {"en": "I peel an orange.", "cn": "我剥一个橙子。", "sense": "橙子"},
        {"en": "My shirt is orange.", "cn": "我的衬衫是橙色的。", "sense": "橙色"},
    ],
    "watch": [
        {"en": "I wear a watch.", "cn": "我戴着手表。", "sense": "手表"},
        {"en": "We watch a cartoon.", "cn": "我们看动画片。", "sense": "观看"},
    ],
    "fly": [
        {"en": "Birds can fly.", "cn": "鸟会飞。", "sense": "飞"},
        {"en": "A fly is on the wall.", "cn": "墙上有一只苍蝇。", "sense": "苍蝇"},
    ],
    "letter": [
        {"en": "I write a letter.", "cn": "我写一封信。", "sense": "信"},
        {"en": "A is the first letter.", "cn": "A 是第一个字母。", "sense": "字母"},
    ],
    "fall": [
        {"en": "Leaves fall in autumn.", "cn": "秋天叶子落下。", "sense": "落下"},
        {"en": "Be careful not to fall.", "cn": "小心别摔倒。", "sense": "摔倒"},
    ],
    "spring": [
        {"en": "Flowers grow in spring.", "cn": "春天花儿开放。", "sense": "春天"},
        {"en": "Water comes from a spring.", "cn": "水来自泉眼。", "sense": "泉"},
    ],
    "match": [
        {"en": "Find a matching pair.", "cn": "找出配对的一对。", "sense": "配对"},
        {"en": "We watch a ball match.", "cn": "我们看一场球赛。", "sense": "比赛"},
    ],
    "tie": [
        {"en": "Dad wears a tie.", "cn": "爸爸打着领带。", "sense": "领带"},
        {"en": "Please tie your shoes.", "cn": "请系好鞋带。", "sense": "系"},
    ],
    "ship": [
        {"en": "The ship is on the sea.", "cn": "船在海上。", "sense": "船"},
        {"en": "We ship the gift today.", "cn": "我们今天寄出礼物。", "sense": "运送"},
    ],
    "train": [
        {"en": "We ride the train.", "cn": "我们坐火车。", "sense": "火车"},
        {"en": "I train for the race.", "cn": "我为比赛训练。", "sense": "训练"},
    ],
    "plant": [
        {"en": "This plant is green.", "cn": "这株植物是绿色的。", "sense": "植物"},
        {"en": "We plant seeds in spring.", "cn": "我们春天播种。", "sense": "种植"},
    ],
    "cook": [
        {"en": "Mum can cook well.", "cn": "妈妈很会做饭。", "sense": "烹饪"},
        {"en": "The cook makes soup.", "cn": "厨师做汤。", "sense": "厨师"},
    ],
    "drink": [
        {"en": "I drink water.", "cn": "我喝水。", "sense": "喝"},
        {"en": "Please take a drink.", "cn": "请喝一口饮料。", "sense": "饮料"},
    ],
    "back": [
        {"en": "Come back soon.", "cn": "快点回来。", "sense": "回来"},
        {"en": "My back feels fine.", "cn": "我的背感觉很好。", "sense": "背"},
        {"en": "Sit at the back.", "cn": "坐在后面。", "sense": "后面"},
    ],
    "well": [
        {"en": "I am very well.", "cn": "我很好。", "sense": "好"},
        {"en": "Well, let's begin.", "cn": "嗯，我们开始吧。", "sense": "嗯"},
        {"en": "She sings well.", "cn": "她唱得很好。", "sense": "好地"},
    ],
    "kind": [
        {"en": "Be kind to friends.", "cn": "对朋友要友善。", "sense": "友善"},
        {"en": "What kind of fruit?", "cn": "哪种水果？", "sense": "种类"},
    ],
    "mean": [
        {"en": "What does it mean?", "cn": "这是什么意思？", "sense": "意思"},
        {"en": "Do not be mean.", "cn": "不要小气刻薄。", "sense": "刻薄"},
    ],
    "miss": [
        {"en": "I miss my grandma.", "cn": "我想念奶奶。", "sense": "想念"},
        {"en": "Do not miss the bus.", "cn": "别错过公交车。", "sense": "错过"},
    ],
    "show": [
        {"en": "Please show me the book.", "cn": "请把书给我看。", "sense": "展示"},
        {"en": "We watch a puppet show.", "cn": "我们看木偶表演。", "sense": "演出"},
    ],
    "play": [
        {"en": "We play in the yard.", "cn": "我们在院子里玩。", "sense": "玩"},
        {"en": "I play the piano.", "cn": "我弹钢琴。", "sense": "演奏"},
    ],
    "run": [
        {"en": "I run in the park.", "cn": "我在公园跑步。", "sense": "跑"},
        {"en": "The water runs fast.", "cn": "水流得很快。", "sense": "流动"},
        {"en": "She can run a shop.", "cn": "她能经营小店。", "sense": "经营"},
    ],
    "close": [
        {"en": "Please close the door.", "cn": "请关门。", "sense": "关闭"},
        {"en": "Come close to me.", "cn": "靠近我一点。", "sense": "靠近"},
    ],
    "open": [
        {"en": "Open the window, please.", "cn": "请打开窗户。", "sense": "打开"},
        {"en": "The shop is open.", "cn": "商店开门了。", "sense": "开放的"},
    ],
    "cold": [
        {"en": "It is cold today.", "cn": "今天很冷。", "sense": "冷"},
        {"en": "I have a cold.", "cn": "我感冒了。", "sense": "感冒"},
    ],
    "fair": [
        {"en": "Please be fair.", "cn": "请公平一点。", "sense": "公平"},
        {"en": "We go to the fair.", "cn": "我们去集市。", "sense": "集市"},
    ],
    "fine": [
        {"en": "I feel fine today.", "cn": "我今天感觉很好。", "sense": "好的"},
        {"en": "What a fine day!", "cn": "多好的一天啊！", "sense": "晴朗"},
    ],
    "hard": [
        {"en": "This rock is hard.", "cn": "这块石头很硬。", "sense": "硬"},
        {"en": "The test is hard.", "cn": "考试很难。", "sense": "难"},
    ],
    "last": [
        {"en": "I was last in line.", "cn": "我排在最后一个。", "sense": "最后"},
        {"en": "The battery lasts long.", "cn": "电池耐用很久。", "sense": "持续"},
    ],
    "long": [
        {"en": "The river is long.", "cn": "这条河很长。", "sense": "长"},
        {"en": "I long for summer.", "cn": "我盼望夏天。", "sense": "渴望"},
    ],
    "point": [
        {"en": "Point to the bird.", "cn": "指向那只鸟。", "sense": "指向"},
        {"en": "Good point!", "cn": "说得好！", "sense": "要点"},
    ],
    "rest": [
        {"en": "Please rest a little.", "cn": "请休息一下。", "sense": "休息"},
        {"en": "The rest are here.", "cn": "其余的都在这里。", "sense": "其余"},
    ],
    "ring": [
        {"en": "The phone will ring.", "cn": "电话会响。", "sense": "响"},
        {"en": "She wears a ring.", "cn": "她戴着戒指。", "sense": "戒指"},
    ],
    "rock": [
        {"en": "I sit on a rock.", "cn": "我坐在石头上。", "sense": "岩石"},
        {"en": "Rock the baby gently.", "cn": "轻轻摇摇宝宝。", "sense": "摇"},
    ],
    "roll": [
        {"en": "Roll the ball to me.", "cn": "把球滚给我。", "sense": "滚"},
        {"en": "I eat a bread roll.", "cn": "我吃一个小面包卷。", "sense": "卷"},
    ],
    "row": [
        {"en": "Sit in the front row.", "cn": "坐在前排。", "sense": "排"},
        {"en": "We row the boat.", "cn": "我们划船。", "sense": "划"},
    ],
    "safe": [
        {"en": "Hold my hand to be safe.", "cn": "牵着我的手才安全。", "sense": "安全"},
        {"en": "Put toys in a safe place.", "cn": "把玩具放在安全的地方。", "sense": "安全的"},
    ],
    "scale": [
        {"en": "We weigh fruit on a scale.", "cn": "我们用秤称水果。", "sense": "秤"},
        {"en": "A fish has scales.", "cn": "鱼有鳞片。", "sense": "鳞"},
    ],
    "second": [
        {"en": "I am second in line.", "cn": "我排第二。", "sense": "第二"},
        {"en": "Wait one second.", "cn": "等一秒钟。", "sense": "秒"},
    ],
    "set": [
        {"en": "Please set the table.", "cn": "请摆好桌子。", "sense": "摆放"},
        {"en": "I have a toy set.", "cn": "我有一套玩具。", "sense": "一套"},
    ],
    "shake": [
        {"en": "Shake hands with friends.", "cn": "和朋友握手。", "sense": "摇"},
        {"en": "Shake the bottle gently.", "cn": "轻轻摇瓶子。", "sense": "摇晃"},
    ],
    "shape": [
        {"en": "A ball is a round shape.", "cn": "球是圆形。", "sense": "形状"},
        {"en": "Shape the clay carefully.", "cn": "小心地塑形黏土。", "sense": "塑造"},
    ],
    "share": [
        {"en": "Please share your toys.", "cn": "请分享你的玩具。", "sense": "分享"},
        {"en": "We each get a share.", "cn": "我们每人分到一份。", "sense": "一份"},
    ],
    "sign": [
        {"en": "Read the stop sign.", "cn": "看停车标志。", "sense": "标志"},
        {"en": "Please sign your name.", "cn": "请签上你的名字。", "sense": "签名"},
    ],
    "sink": [
        {"en": "Wash hands at the sink.", "cn": "在水槽边洗手。", "sense": "水槽"},
        {"en": "Heavy rocks sink.", "cn": "重的石头会下沉。", "sense": "下沉"},
    ],
    "space": [
        {"en": "Leave some space here.", "cn": "这里留一点空间。", "sense": "空间"},
        {"en": "Stars are in space.", "cn": "星星在太空里。", "sense": "太空"},
    ],
    "spell": [
        {"en": "Can you spell apple?", "cn": "你会拼写 apple 吗？", "sense": "拼写"},
        {"en": "A magic spell is fun.", "cn": "神奇咒语很有趣。", "sense": "咒语"},
    ],
    "stick": [
        {"en": "I pick up a stick.", "cn": "我捡起一根棍子。", "sense": "棍子"},
        {"en": "Stick the paper here.", "cn": "把纸贴在这里。", "sense": "粘贴"},
    ],
    "store": [
        {"en": "We shop at the store.", "cn": "我们在商店买东西。", "sense": "商店"},
        {"en": "Store toys in the box.", "cn": "把玩具收进盒子。", "sense": "储存"},
    ],
    "story": [
        {"en": "Mum reads a story.", "cn": "妈妈读一个故事。", "sense": "故事"},
        {"en": "Our flat has one story.", "cn": "我们的公寓有一层。", "sense": "楼层"},
    ],
    "trip": [
        {"en": "We take a short trip.", "cn": "我们进行短途旅行。", "sense": "旅行"},
        {"en": "Do not trip on the toy.", "cn": "别被玩具绊倒。", "sense": "绊倒"},
    ],
    "wave": [
        {"en": "Wave to your friend.", "cn": "向你的朋友挥手。", "sense": "挥手"},
        {"en": "A big wave hits the sand.", "cn": "大浪打到沙滩上。", "sense": "波浪"},
    ],
    "wind": [
        {"en": "The wind is cool.", "cn": "风很凉爽。", "sense": "风"},
        {"en": "Wind the toy carefully.", "cn": "小心地给玩具上发条。", "sense": "上发条"},
    ],
    "yard": [
        {"en": "We play in the yard.", "cn": "我们在院子里玩。", "sense": "院子"},
        {"en": "One yard is not far.", "cn": "一码并不远。", "sense": "码"},
    ],
}


def with_sense_tags(examples: list[dict[str, str]], default_sense: str) -> list[dict[str, str]]:
    out = []
    for ex in examples:
        item = dict(ex)
        if not item.get("sense"):
            item["sense"] = default_sense
        out.append(item)
    return out


def examples_from_senses(
    word: str,
    senses: list[tuple[str, str]],
    kind: str = "noun",
) -> list[dict[str, str]]:
    w = word.lower().strip()
    if w in CURATED:
        return [dict(x) for x in CURATED[w]][:MAX_EXAMPLES]

    n = len(senses)
    # One sense -> up to 3 varied examples; multi -> >=1 each, cap 6
    per = 1
    if n == 1:
        per = 3
    elif n == 2:
        per = 2
    examples: list[dict[str, str]] = []
    for i, (pos, sense) in enumerate(senses):
        bucket = sense_bucket(sense, pos, kind)
        temps = templates_for(bucket)
        # rotate templates by word hash + sense index for variety
        start = (stable_hash(w) + i * 3) % len(temps)
        for j in range(per):
            if len(examples) >= MAX_EXAMPLES:
                break
            en_fmt, cn_fmt = temps[(start + j) % len(temps)]
            examples.append(fill_template(en_fmt, cn_fmt, w, sense, bucket))
        if len(examples) >= MAX_EXAMPLES:
            break

    # Ensure at least one example
    if not examples and senses:
        pos, sense = senses[0]
        bucket = sense_bucket(sense, pos, kind)
        en_fmt, cn_fmt = templates_for(bucket)[0]
        examples.append(fill_template(en_fmt, cn_fmt, w, sense, bucket))
    return examples[:MAX_EXAMPLES]


def load_kinds() -> dict[str, str]:
    if KIND_PATH.is_file():
        return {k.lower(): v for k, v in json.loads(KIND_PATH.read_text(encoding="utf-8")).items()}
    return {}


def load_ecdict() -> dict[str, str]:
    if ECDICT_PATH.is_file():
        return {k.lower(): v for k, v in json.loads(ECDICT_PATH.read_text(encoding="utf-8")).items()}
    return {}


def build_custom() -> dict[str, list[dict[str, str]]]:
    """CUSTOM examples with sense tags derived from first meaning-like phrase."""
    out: dict[str, list[dict[str, str]]] = {}
    for w, exs in _CUSTOM_RAW.items():
        tagged = []
        for ex in exs:
            item = dict(ex)
            # Infer a short sense from Chinese when possible
            cn = item.get("cn") or ""
            # crude: use first content word-ish chunk
            item.setdefault("sense", strip_sense(re.split(r"[，,。]", cn)[0])[:6] or w)
            tagged.append(item)
        out[w] = tagged
    # Better sense labels for common function words
    sense_map = {
        "a": "一个",
        "an": "一个",
        "the": "这/那",
        "i": "我",
        "you": "你",
        "he": "他",
        "she": "她",
        "it": "它",
        "we": "我们",
        "they": "他们",
        "is": "是",
        "am": "是",
        "are": "是",
        "be": "是/成为",
        "do": "做",
        "does": "做",
        "did": "做了",
        "have": "有",
        "has": "有",
        "had": "有/吃过",
        "can": "能",
        "could": "能",
        "will": "将",
        "would": "会",
        "may": "可以",
        "might": "可能",
        "must": "必须",
        "should": "应该",
        "and": "和",
        "or": "或",
        "but": "但是",
        "if": "如果",
        "because": "因为",
        "of": "的",
        "in": "在…里",
        "on": "在…上",
        "at": "在",
        "to": "到",
        "for": "为了",
        "with": "和…一起",
        "from": "从",
        "by": "在旁边",
        "as": "作为/像",
        "this": "这个",
        "that": "那个",
        "these": "这些",
        "those": "那些",
        "my": "我的",
        "your": "你的",
        "his": "他的",
        "her": "她的",
        "its": "它的",
        "our": "我们的",
        "their": "他们的",
        "not": "不",
        "no": "没有/不",
        "yes": "是的",
        "very": "非常",
        "too": "也/太",
        "so": "如此/所以",
        "just": "刚刚/只是",
        "also": "也",
        "here": "这里",
        "there": "那里",
        "what": "什么",
        "where": "哪里",
        "when": "何时",
        "who": "谁",
        "why": "为什么",
        "how": "怎样",
        "which": "哪个",
    }
    for w, sense in sense_map.items():
        if w in out:
            for ex in out[w]:
                ex["sense"] = sense
    return out


def is_forbidden_trio(examples: list[dict[str, str]]) -> bool:
    ens = " | ".join(e.get("en", "") for e in examples)
    return ("I see" in ens and "This is my" in ens and "I like" in ens)


def regenerate_word(
    word: str,
    entry: dict,
    kinds: dict[str, str],
    ecdict: dict[str, str],
    custom: dict[str, list[dict[str, str]]],
) -> list[dict[str, str]]:
    w = word.lower().strip()
    meaning = entry.get("meaningCn") or w
    # CURATED (polysemy) wins over CUSTOM; CUSTOM covers function words.
    if w in CURATED:
        return [dict(x) for x in CURATED[w]][:MAX_EXAMPLES]
    if w in custom:
        return [dict(x) for x in custom[w]][:MAX_EXAMPLES]

    kind = kinds.get(w, "noun")
    senses = select_senses(w, meaning, ecdict.get(w, ""), kind)
    examples = examples_from_senses(w, senses, kind)
    if is_forbidden_trio(examples):
        # safety net — force noun template rotation
        examples = []
        for i, (pos, sense) in enumerate(senses[:3]):
            temps = templates_for("noun")
            en_fmt, cn_fmt = temps[(stable_hash(w) + i) % len(temps)]
            examples.append(fill_template(en_fmt, cn_fmt, w, sense, "noun"))
    return examples[:MAX_EXAMPLES]


def write_batches(words: dict[str, dict], batch_size: int = 100) -> None:
    BATCH_DIR.mkdir(parents=True, exist_ok=True)
    keys = list(words.keys())
    for i in range(0, len(keys), batch_size):
        chunk_keys = keys[i : i + batch_size]
        payload = {k: {"examples": words[k].get("examples") or []} for k in chunk_keys}
        idx = i // batch_size + 1
        path = BATCH_DIR / f"done_{idx:03d}.json"
        path.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def merge_batches_into(words: dict[str, dict]) -> int:
    if not BATCH_DIR.is_dir():
        return 0
    merged = 0
    for path in sorted(BATCH_DIR.glob("done_*.json")):
        data = json.loads(path.read_text(encoding="utf-8"))
        for w, payload in data.items():
            key = w.lower()
            if key not in words:
                continue
            ex = payload.get("examples") or []
            if ex:
                words[key]["examples"] = ex
                merged += 1
    return merged


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--force", action="store_true", help="overwrite all generated examples")
    parser.add_argument("--write-batches", action="store_true")
    parser.add_argument("--from-batches", action="store_true", help="merge batch files then write")
    parser.add_argument("--keep-custom-only", action="store_true", help="only refresh non-CUSTOM if force")
    args = parser.parse_args()

    if not ECDICT_PATH.is_file():
        print(f"missing {ECDICT_PATH}; run: python scripts/_fetch_ecdict_senses.py")
        return 1

    data = json.loads(OUT_PATH.read_text(encoding="utf-8"))
    words: dict[str, dict] = data.get("words") or {}
    kinds = load_kinds()
    ecdict = load_ecdict()
    custom = build_custom()

    if args.from_batches:
        n = merge_batches_into(words)
        print(f"merged examples for {n} words from {BATCH_DIR}")
    else:
        updated = 0
        multi_sense = 0
        total_ex = 0
        for word, entry in words.items():
            w = word.lower()
            existing = entry.get("examples") or []
            if not args.force and existing and all(e.get("sense") for e in existing):
                # already sense-tagged; skip unless force
                total_ex += len(existing)
                if len({e.get("sense") for e in existing}) > 1:
                    multi_sense += 1
                continue

            examples = regenerate_word(word, entry, kinds, ecdict, custom)
            # Validate
            if not examples:
                raise RuntimeError(f"no examples for {word}")
            for item in examples:
                if not item.get("en") or not item.get("cn") or not item.get("sense"):
                    raise RuntimeError(f"bad example for {word}: {item}")
            if is_forbidden_trio(examples):
                raise RuntimeError(f"forbidden trio still present for {word}")

            entry["examples"] = examples
            updated += 1
            total_ex += len(examples)
            if len({e["sense"] for e in examples}) > 1:
                multi_sense += 1

        avg = total_ex / max(1, len(words))
        print(f"updated={updated} words={len(words)} multi_sense={multi_sense} avg_examples={avg:.2f}")

        if args.write_batches:
            write_batches(words)
            print(f"wrote batches under {BATCH_DIR}")

    source = data.setdefault("source", {})
    source["examples"] = (
        "sense-aware local templates + curated CUSTOM/CURATED; "
        "senses from meaningCn + ECDICT translation subset (MIT)"
    )

    text = json.dumps(data, ensure_ascii=False, indent=2) + "\n"
    OUT_PATH.write_text(text, encoding="utf-8")
    PUBLIC_PATH.parent.mkdir(parents=True, exist_ok=True)
    PUBLIC_PATH.write_text(text, encoding="utf-8")
    print(f"wrote {OUT_PATH}")
    print(f"wrote {PUBLIC_PATH}")

    # print samples
    for sample in ("apple", "light", "present", "can", "orange"):
        if sample in words:
            print("---", sample, "---")
            print(json.dumps(words[sample].get("examples"), ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
