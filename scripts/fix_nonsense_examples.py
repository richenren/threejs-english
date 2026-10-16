#!/usr/bin/env python3
"""
Replace nonsense / template-junk examples with category-safe child sentences.

Rules of thumb (kids 5–8):
- Never \"pass\" body parts, animals, places, furniture, weather, etc.
- \"Please pass the …\" only for food / tableware.
- Prefer concrete, everyday scenes.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data" / "vocabulary-enrichment.json"
PUBLIC = ROOT / "frontend" / "public" / "data" / "vocabulary-enrichment.json"
KIND_PATH = ROOT / "data" / "ipa-dict" / "ecdict_kind_subset.json"

# Words that should never use object-passing / bought / put-away templates.
BODY = {
    "arm", "hand", "foot", "leg", "eye", "ear", "nose", "mouth", "face", "head",
    "hair", "tooth", "neck", "back", "finger", "toe", "knee", "shoulder", "body",
}
PERSON = {
    "mother", "father", "mom", "dad", "mum", "sister", "brother", "baby", "boy",
    "girl", "friend", "teacher", "child", "children", "people", "man", "woman",
    "uncle", "aunt", "grandma", "grandpa", "family",
}
PLACE = {
    "school", "home", "park", "shop", "store", "hospital", "library", "classroom",
    "room", "kitchen", "garden", "zoo", "beach", "farm", "street", "road", "city",
    "town", "country", "mountain", "river", "sea", "lake", "forest", "hill",
    "bridge", "station", "airport", "museum", "playground", "bathroom", "bedroom",
    "living room", "door", "window",
}
ANIMAL = {
    "cat", "dog", "bird", "fish", "horse", "cow", "sheep", "pig", "rabbit", "bear",
    "lion", "tiger", "duck", "chicken", "hen", "chick", "monkey", "frog", "mouse",
    "elephant", "giraffe", "snake", "bee", "butterfly", "ant", "spider", "animal",
}
NATURE = {
    "sun", "moon", "star", "cloud", "rain", "snow", "wind", "sky", "tree", "flower",
    "grass", "leaf", "stone", "rock", "sand", "fire", "water", "air", "earth",
}
FURNITURE = {
    "desk", "table", "chair", "bed", "shelf", "sofa", "cabinet", "wardrobe",
    "mirror", "clock", "lamp", "stove", "fridge", "television", "tv", "computer",
}
# Tableware / food-ish where \"pass\" is natural at a meal.
PASSABLE = {
    "bowl", "spoon", "fork", "knife", "plate", "cup", "glass", "napkin", "tray",
    "bottle", "salt", "pepper", "bread", "rice", "soup", "salad", "fruit",
    "apple", "banana", "orange", "pear", "peach", "grape", "strawberry",
    "watermelon", "lemon", "mango", "pineapple", "cherry", "blueberry", "kiwi",
    "coconut", "carrot", "potato", "tomato", "onion", "corn", "cucumber",
    "pumpkin", "cabbage", "broccoli", "pea", "pepper", "mushroom", "lettuce",
    "garlic", "spinach", "noodle", "cookie", "yogurt", "pizza", "hamburger",
    "ice cream", "cake", "candy", "egg", "meat", "milk", "tea", "juice", "water",
}

# Hand-written banks (word -> examples). Wins over category templates.
HAND: dict[str, list[dict[str, str]]] = {
    "arm": [
        {"en": "Raise your arm high.", "cn": "把胳膊举高。", "sense": "胳膊"},
        {"en": "My arm is tired.", "cn": "我的胳膊酸了。", "sense": "胳膊"},
        {"en": "She holds the bag on her arm.", "cn": "她把包挎在胳膊上。", "sense": "胳膊"},
    ],
    "hand": [
        {"en": "Wash your hands.", "cn": "洗洗手。", "sense": "手"},
        {"en": "Hold my hand.", "cn": "握住我的手。", "sense": "手"},
        {"en": "Clap your hands.", "cn": "拍拍手。", "sense": "手"},
    ],
    "eye": [
        {"en": "Close your eyes.", "cn": "闭上眼睛。", "sense": "眼睛"},
        {"en": "She has bright eyes.", "cn": "她有明亮的眼睛。", "sense": "眼睛"},
        {"en": "My eye feels itchy.", "cn": "我的眼睛有点痒。", "sense": "眼睛"},
    ],
    "nose": [
        {"en": "Touch your nose.", "cn": "摸摸你的鼻子。", "sense": "鼻子"},
        {"en": "My nose is cold.", "cn": "我的鼻子冷冷的。", "sense": "鼻子"},
        {"en": "Blow your nose gently.", "cn": "轻轻擤鼻涕。", "sense": "鼻子"},
    ],
    "mouth": [
        {"en": "Open your mouth.", "cn": "张开嘴。", "sense": "嘴"},
        {"en": "Cover your mouth when you cough.", "cn": "咳嗽时捂住嘴。", "sense": "嘴"},
        {"en": "A smile is on her mouth.", "cn": "她嘴角带着微笑。", "sense": "嘴"},
    ],
    "door": [
        {"en": "Please open the door.", "cn": "请开门。", "sense": "门"},
        {"en": "Close the door quietly.", "cn": "轻轻关上门。", "sense": "门"},
        {"en": "Someone knocks on the door.", "cn": "有人敲门。", "sense": "门"},
    ],
    "cloud": [
        {"en": "A white cloud floats by.", "cn": "一朵白云飘过。", "sense": "云"},
        {"en": "Dark clouds mean rain.", "cn": "乌云意味着要下雨。", "sense": "云"},
        {"en": "I draw a cloud in the sky.", "cn": "我在天空里画一朵云。", "sense": "云"},
    ],
    "river": [
        {"en": "The river runs to the sea.", "cn": "河水流向大海。", "sense": "河"},
        {"en": "We walk by the river.", "cn": "我们在河边散步。", "sense": "河"},
        {"en": "Fish live in the river.", "cn": "鱼住在河里。", "sense": "河"},
    ],
    "mountain": [
        {"en": "The mountain is very high.", "cn": "山很高。", "sense": "山"},
        {"en": "We climb the mountain.", "cn": "我们爬山。", "sense": "山"},
        {"en": "Snow covers the mountain.", "cn": "雪覆盖着山。", "sense": "山"},
    ],
    "sea": [
        {"en": "The sea is blue.", "cn": "大海是蓝色的。", "sense": "海"},
        {"en": "We swim in the sea.", "cn": "我们在海里游泳。", "sense": "海"},
        {"en": "Ships sail on the sea.", "cn": "船在海上航行。", "sense": "海"},
    ],
    "beach": [
        {"en": "We play on the beach.", "cn": "我们在沙滩上玩。", "sense": "沙滩"},
        {"en": "The beach has soft sand.", "cn": "沙滩有软软的沙子。", "sense": "沙滩"},
        {"en": "I collect shells on the beach.", "cn": "我在沙滩捡贝壳。", "sense": "沙滩"},
    ],
    "monkey": [
        {"en": "The monkey climbs the tree.", "cn": "猴子爬树。", "sense": "猴子"},
        {"en": "A funny monkey makes us laugh.", "cn": "滑稽的猴子逗我们笑。", "sense": "猴子"},
        {"en": "Monkeys like bananas.", "cn": "猴子喜欢香蕉。", "sense": "猴子"},
    ],
    "frog": [
        {"en": "The frog jumps high.", "cn": "青蛙跳得很高。", "sense": "青蛙"},
        {"en": "A green frog sits by the pond.", "cn": "一只绿青蛙坐在池边。", "sense": "青蛙"},
        {"en": "Frogs can swim well.", "cn": "青蛙很会游泳。", "sense": "青蛙"},
    ],
    "desk": [
        {"en": "My books are on the desk.", "cn": "我的书在书桌上。", "sense": "书桌"},
        {"en": "Please clean your desk.", "cn": "请把书桌擦干净。", "sense": "书桌"},
        {"en": "I do homework at my desk.", "cn": "我在书桌前写作业。", "sense": "书桌"},
    ],
    "shelf": [
        {"en": "Put the book on the shelf.", "cn": "把书放在架子上。", "sense": "架子"},
        {"en": "The shelf is full of toys.", "cn": "架子上摆满了玩具。", "sense": "架子"},
        {"en": "I cannot reach the top shelf.", "cn": "我够不到最上面的架子。", "sense": "架子"},
    ],
    "stove": [
        {"en": "Mum cooks on the stove.", "cn": "妈妈在炉子上做饭。", "sense": "炉子"},
        {"en": "Keep away from the hot stove.", "cn": "离热炉子远一点。", "sense": "炉子"},
        {"en": "The stove is warm.", "cn": "炉子是热的。", "sense": "炉子"},
    ],
    "mirror": [
        {"en": "I look in the mirror.", "cn": "我照镜子。", "sense": "镜子"},
        {"en": "The mirror shows my smile.", "cn": "镜子里能看见我的笑脸。", "sense": "镜子"},
        {"en": "Wipe the mirror clean.", "cn": "把镜子擦干净。", "sense": "镜子"},
    ],
    "clock": [
        {"en": "Look at the clock.", "cn": "看看时钟。", "sense": "时钟"},
        {"en": "The clock says it is noon.", "cn": "时钟显示现在是中午。", "sense": "时钟"},
        {"en": "The clock ticks softly.", "cn": "时钟轻轻地滴答响。", "sense": "时钟"},
    ],
    "blanket": [
        {"en": "Pull up your blanket.", "cn": "把毯子拉好。", "sense": "毯子"},
        {"en": "This blanket is soft and warm.", "cn": "这条毯子又软又暖。", "sense": "毯子"},
        {"en": "I sleep under a blanket.", "cn": "我盖着毯子睡觉。", "sense": "毯子"},
    ],
    "schoolbag": [
        {"en": "Pack your schoolbag.", "cn": "整理好书包。", "sense": "书包"},
        {"en": "My schoolbag is heavy today.", "cn": "今天我的书包很重。", "sense": "书包"},
        {"en": "Hang the schoolbag on the hook.", "cn": "把书包挂在挂钩上。", "sense": "书包"},
    ],
}


def is_junk(en: str, word: str) -> bool:
    w = word.lower()
    en_l = en.strip()
    # Universal junk patterns
    if re.match(r"^Please pass the ", en_l) and w not in PASSABLE:
        return True
    if re.match(r"^Mum bought (a|an|the) ", en_l) and w in (BODY | PERSON | PLACE | ANIMAL | NATURE):
        return True
    if re.match(r"^I put the .+ away\.$", en_l) and w in (BODY | PERSON | PLACE | ANIMAL | NATURE | FURNITURE):
        return True
    if re.match(r"^There is (a|an) .+ here\.$", en_l) and w in (BODY | PERSON | PLACE | NATURE):
        return True
    if re.match(r"^Can you find the ", en_l) and w in (BODY | PERSON | NATURE):
        return True
    # Specific absurdities
    absurd = {
        "arm", "leg", "eye", "nose", "mouth", "cloud", "river", "mountain", "sea",
        "beach", "monkey", "frog", "door", "desk", "shelf", "stove", "mirror",
        "clock", "blanket", "mother", "father",
    }
    if w in absurd and re.match(r"^(Please pass the |Mum bought |I put the )", en_l):
        return True
    return False


def category_examples(word: str, sense: str) -> list[dict[str, str]]:
    w = word.lower()
    s = sense or w
    if w in BODY or re.search(r"(胳膊|手臂|手|脚|腿|眼|耳|鼻|嘴|脸|头|头发|牙|身体)", s):
        return [
            {"en": f"Wash your {w}.", "cn": f"洗洗你的{s}。", "sense": s},
            {"en": f"My {w} feels fine.", "cn": f"我的{s}感觉很好。", "sense": s},
            {"en": f"Touch your {w} gently.", "cn": f"轻轻摸摸你的{s}。", "sense": s},
        ]
    if w in PERSON or re.search(r"(母亲|妈妈|父亲|爸爸|老师|朋友|孩子|宝宝|男孩|女孩)", s):
        return [
            {"en": f"This is my {w}.", "cn": f"这是我的{s}。", "sense": s},
            {"en": f"I love my {w}.", "cn": f"我爱我的{s}。", "sense": s},
            {"en": f"My {w} is kind.", "cn": f"我的{s}很善良。", "sense": s},
        ]
    if w in ANIMAL or re.search(r"(猫|狗|鸟|鱼|马|牛|羊|猪|兔|熊|狮|虎|鸭|鸡|猴|蛙|虫|动物)", s):
        return [
            {"en": f"The {w} is cute.", "cn": f"这只{s}很可爱。", "sense": s},
            {"en": f"Look at the little {w}.", "cn": f"看这只小{s}。", "sense": s},
            {"en": f"A {w} can move fast.", "cn": f"{s}能行动很快。", "sense": s},
        ]
    if w in PLACE or re.search(r"(学校|家|公园|商店|医院|图书馆|教室|房间|厨房|海边|沙滩|山|河|海|农场)", s):
        return [
            {"en": f"We go to the {w}.", "cn": f"我们去{s}。", "sense": s},
            {"en": f"I like the {w}.", "cn": f"我喜欢{s}。", "sense": s},
            {"en": f"The {w} is nearby.", "cn": f"{s}就在附近。", "sense": s},
        ]
    if w in NATURE or re.search(r"(太阳|月亮|星星|云|雨|雪|风|天空|树|花|草|叶|水|火)", s):
        return [
            {"en": f"I see the {w}.", "cn": f"我看见{s}。", "sense": s},
            {"en": f"The {w} looks beautiful.", "cn": f"{s}看起来真美。", "sense": s},
            {"en": f"Tell me about the {w}.", "cn": f"跟我说说{s}吧。", "sense": s},
        ]
    if w in FURNITURE or re.search(r"(桌|椅|床|架|沙发|镜|钟|炉|冰箱)", s):
        return [
            {"en": f"The book is on the {w}.", "cn": f"书在{s}上。", "sense": s},
            {"en": f"Please clean the {w}.", "cn": f"请把{s}擦干净。", "sense": s},
            {"en": f"I sit near the {w}.", "cn": f"我坐在{s}旁边。", "sense": s},
        ]
    if w in PASSABLE or re.search(r"(碗|勺|叉|盘|杯|巾|瓶|苹果|香蕉|面包|米饭|牛奶|汤|蛋糕)", s):
        return [
            {"en": f"Please pass the {w}.", "cn": f"请把{s}递给我。", "sense": s},
            {"en": f"I need the {w}.", "cn": f"我需要{s}。", "sense": s},
            {"en": f"The {w} is on the table.", "cn": f"{s}在桌子上。", "sense": s},
        ]
    # Safe generic object fallback (no pass / bought / put-away)
    return [
        {"en": f"This is a {w}.", "cn": f"这是{s}。", "sense": s},
        {"en": f"I know the word \"{w}\".", "cn": f"我认识单词“{w}”。", "sense": s},
        {"en": f"Can you say \"{w}\"?", "cn": f"你会说“{w}”吗？", "sense": s},
    ]


def fix_entry(word: str, entry: dict) -> bool:
    w = word.lower()
    if w in HAND:
        entry["examples"] = [dict(x) for x in HAND[w]]
        return True
    examples = entry.get("examples") or []
    if not examples:
        sense = entry.get("meaningCn") or w
        entry["examples"] = category_examples(w, sense.split("；")[0].split(";")[0].strip())
        return True
    if any(is_junk(x.get("en") or "", w) for x in examples):
        sense = (examples[0].get("sense") if examples else None) or entry.get("meaningCn") or w
        sense = str(sense).split("；")[0].split(";")[0].strip()
        entry["examples"] = category_examples(w, sense)
        return True
    return False


def main() -> int:
    data = json.loads(OUT.read_text(encoding="utf-8"))
    words = data.get("words") or {}
    fixed = 0
    for w, e in words.items():
        if fix_entry(w, e):
            fixed += 1
    data["source"] = data.get("source") or {}
    data["source"]["examples"] = (
        "category-safe curated examples; "
        "removed nonsense templates like 'Please pass the arm'"
    )
    text = json.dumps(data, ensure_ascii=False, indent=2) + "\n"
    OUT.write_text(text, encoding="utf-8")
    PUBLIC.parent.mkdir(parents=True, exist_ok=True)
    PUBLIC.write_text(text, encoding="utf-8")
    # verify arm
    print("arm =>", json.dumps(words.get("arm", {}).get("examples"), ensure_ascii=False, indent=2))
    print(f"fixed_entries={fixed}/{len(words)}")
    print(f"wrote {OUT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
