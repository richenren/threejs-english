#!/usr/bin/env python3
"""Build _write_done_016_023.py from enrichment + hand overrides."""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
words_data = json.loads((ROOT / "data/vocabulary-enrichment.json").read_text(encoding="utf-8"))["words"]
BATCH = Path(__file__).resolve().parent

BANNED = (
    "Please pass",
    "Mum bought",
    "I put the ",
    "There is a ",
    "There is an ",
    "Can you find the ",
    "We need a ",
    "We need an ",
    "Look at the little ",
    "We feed the ",
    "Mum washed",
    "Please share",
    "I eat a ",
    "Wash your ",
    "Touch your ",
    "I love my ",
    "This is my ",
    "I see the ",
    "Tell me about the ",
    "Look at the ",
    "We buy a ",
)


def ok(en: str, w: str) -> bool:
    en = en.strip()
    if not en or w not in en.lower():
        return False
    if len(en.split()) > 12:
        return False
    if any(en.startswith(b) for b in BANNED):
        return False
    if re.match(r"^The \w+ is sweet", en, re.I):
        return False
    if re.match(r"^The \w+ is cute", en, re.I):
        return False
    if re.match(r"^The \w+ is on the table", en, re.I):
        return False
    if re.match(r"^The \w+ looks beautiful", en, re.I):
        return False
    if re.match(r"^A \w+ can run fast", en, re.I):
        return False
    if re.match(r"^My \w+ is kind", en, re.I):
        return False
    return True


OVERRIDES: dict[str, list[tuple[str, str]]] = {
    "sign": [
        ("The red sign says stop.", "红牌子上写着停。"),
        ("Sign your name in pencil.", "用铅笔签你的名字。"),
        ("We saw a zoo sign today.", "今天我们看到了动物园路牌。"),
    ],
    "fall": [
        ("Leaves fall in autumn.", "秋天叶子会落下。"),
        ("Don't fall on wet grass.", "别在湿草地上摔倒。"),
        ("Raindrops fall on the roof.", "雨点落在屋顶上。"),
    ],
    "ship": [
        ("A big ship crossed the bay.", "大船穿过了海湾。"),
        ("Toy ships float in the tub.", "玩具船在浴缸里漂。"),
        ("We waved at the ship.", "我们朝那艘船挥手。"),
    ],
    "train": [
        ("Our train leaves at nine.", "我们的火车九点出发。"),
        ("The toy train goes round.", "玩具火车转着圈跑。"),
        ("We board the train together.", "我们一起上火车。"),
    ],
    "rock": [
        ("We sat on a flat rock.", "我们坐在一块平平的岩石上。"),
        ("Gray rock lined the creek.", "小溪边都是灰色岩石。"),
        ("Climb the low rock carefully.", "小心爬上那块矮岩石。"),
    ],
    "ring": [
        ("She wears a silver ring.", "她戴着一枚银戒指。"),
        ("A loud ring came from the bell.", "铃响得很大声。"),
        ("Draw a ring around Mars.", "在火星周围画一个圈。"),
    ],
    "fair": [
        ("That split feels fair to me.", "那样分我觉得公平。"),
        ("We want a fair game.", "我们想要一场公平的比赛。"),
        ("Pick fair teams by counting.", "数人数来分公平两队。"),
    ],
    "letter": [
        ("I wrote a letter to Grandma.", "我给奶奶写了一封信。"),
        ("Letter B is for ball.", "字母 B 代表 ball。"),
        ("Post the letter in the box.", "把信投进邮筒。"),
    ],
    "space": [
        ("Stars fill dark space.", "星星布满黑暗的太空。"),
        ("Make space for the new kid.", "给新同学腾出空间。"),
        ("Rockets travel through space.", "火箭在太空中飞行。"),
    ],
    "stick": [
        ("Stick the label on straight.", "把标签贴正。"),
        ("Use a stick to draw lines.", "用木棍画线。"),
        ("Glue will stick paper fast.", "胶水会把纸粘牢。"),
    ],
    "personal": [
        ("Keep personal notes private.", "私人笔记要保密。"),
        ("I keep a personal diary.", "我写私人日记。"),
        ("Ask before reading personal mail.", "看私人邮件前先问。"),
    ],
    "mess": [
        ("What a mess in the playroom!", "游戏房好乱啊！"),
        ("Toys made a mess everywhere.", "玩具弄得满地都是。"),
        ("We cleaned the mess together.", "我们一起收拾脏乱。"),
    ],
    "bank": [
        ("We picnic on the river bank.", "我们在河岸野餐。"),
        ("Dad went to the bank today.", "爸爸今天去了银行。"),
        ("Coins roll down the bank.", "硬币滚下坡岸。"),
    ],
    "trip": [
        ("Our school trip was fun.", "我们的郊游很好玩。"),
        ("Pack snacks for the trip.", "为旅行装好零食。"),
        ("I tripped on the rug.", "我在地毯上绊了一下。"),
    ],
    "park": [
        ("We play in the park.", "我们在公园玩。"),
        ("Park your bike by the gate.", "把自行车停在门边。"),
        ("Ducks swim in the park pond.", "鸭子在公园池塘游。"),
    ],
    "share": [
        ("Let's share the big puzzle.", "我们一起拼这个大拼图。"),
        ("Share your idea with us.", "把你的想法告诉我们。"),
        ("We share markers in art.", "美术课共用彩笔。"),
    ],
    "fly": [
        ("Birds fly over the lake.", "鸟飞过湖面。"),
        ("Kites fly high in wind.", "风筝在风中飞得很高。"),
        ("We fly paper planes outside.", "我们在外面放飞纸飞机。"),
    ],
    "store": [
        ("Dad works at a store.", "爸爸在一家商店工作。"),
        ("We store toys in bins.", "我们把玩具收进箱里。"),
        ("The store opens at ten.", "商店十点开门。"),
    ],
    "north": [
        ("Compass needles point north.", "指南针指向北方。"),
        ("Cold winds blow from north.", "冷风从北边吹来。"),
        ("North is up on the map.", "地图上北边在上。"),
    ],
    "dirty": [
        ("Muddy boots got dirty.", "泥靴子弄脏了。"),
        ("Wash dirty hands with soap.", "用肥皂洗脏手。"),
        ("The dirty puddle splashed us.", "脏水坑溅了我们一身。"),
    ],
    "match": [
        ("Socks should match each other.", "袜子要成双配对。"),
        ("We lit a safe match.", "我们划了一根安全火柴。"),
        ("Your shirt matches your hat.", "你的衬衫和帽子很配。"),
    ],
}


def esc(s: str) -> str:
    return s.replace("\\", "\\\\").replace('"', '\\"')


lines: list[str] = [
    "#!/usr/bin/env python3",
    '"""Write done_016..023.json for unique example batches."""',
    "from __future__ import annotations",
    "import json",
    "from pathlib import Path",
    "",
    "ROOT = Path(__file__).resolve().parent",
    "EXTRA: dict[str, list[dict[str, str]]] = {}",
    "",
    "def ex(word: str, items: list[tuple[str, str, str]]) -> None:",
    '    EXTRA[word.lower()] = [{"en": a, "cn": b, "sense": c} for a, b, c in items]',
    "",
]

for n in range(16, 24):
    pending = json.loads((BATCH / f"pending_{n:03d}.json").read_text(encoding="utf-8"))
    lines.append(f"# --- batch {n:03d} ---")
    for item in pending:
        w = item["word"].lower()
        sense = item["meaningCn"].split("；")[0].split(";")[0].strip()
        if w in OVERRIDES:
            tuples = [(a, b, sense) for a, b in OVERRIDES[w]]
        else:
            exs = (words_data.get(w) or {}).get("examples") or []
            clean = [e for e in exs if ok(e.get("en", ""), w)][:3]
            if len(clean) < 3:
                raise SystemExit(f"missing clean examples for {w} in batch {n}")
            tuples = [(e["en"], e["cn"], e.get("sense") or sense) for e in clean]
        lines.append(f'ex("{w}", [')
        for a, b, c in tuples:
            lines.append(f'    ("{esc(a)}", "{esc(b)}", "{esc(c)}"),')
        lines.append("])")
    lines.append("")

lines.extend(
    [
        "def main() -> int:",
        "    for n in range(16, 24):",
        '        pending = json.loads((ROOT / f"pending_{n:03d}.json").read_text(encoding="utf-8"))',
        "        out = {}",
        "        for item in pending:",
        '            w = item["word"].lower()',
        "            if w not in EXTRA:",
        '                raise SystemExit(f"missing examples for {w}")',
        '            out[w] = {"examples": EXTRA[w][:6]}',
        '        path = ROOT / f"done_{n:03d}.json"',
        '        path.write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\\n", encoding="utf-8")',
        "        print(path.name, len(out))",
        "    return 0",
        "",
        'if __name__ == "__main__":',
        "    raise SystemExit(main())",
        "",
    ]
)

out_path = BATCH / "_write_done_016_023.py"
out_path.write_text("\n".join(lines), encoding="utf-8")
print("wrote", out_path, "lines", len(lines))
