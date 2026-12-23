#!/usr/bin/env python3
"""Generate done_000..004.json from pending batches using regen_examples_senses."""
from __future__ import annotations

import importlib.util
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SCRIPTS = ROOT / "scripts"
BATCH_DIR = Path(__file__).resolve().parent

MAX_EXAMPLES = 6

# Kid-facing gloss fixes when pending meaningCn is broken or too technical.
MEANING_FIX: dict[str, str] = {
    "sleep": "睡觉",
    "walk": "走路",
    "run": "跑",
    "jump": "跳跃",
    "stand": "站",
    "wash": "洗",
    "cut": "切；剪",
    "mix": "混合",
    "pour": "倒",
    "smile": "微笑",
    "look": "看",
    "listen": "听",
    "dance": "跳舞",
    "circle": "圆形",
    "square": "正方形",
    "ruler": "尺子",
    "heart": "心；心脏",
    "glass": "玻璃杯",
    "kiwi": "猕猴桃",
    "mushroom": "蘑菇",
    "butter": "黄油",
    "corn": "玉米",
    "pepper": "辣椒",
    "teacher": "教师",
    "sink": "水槽；下沉",
    "blue": "蓝色",
    "yellow": "黄色",
    "green": "绿色",
    "pink": "粉色",
    "purple": "紫色",
    "black": "黑色",
    "white": "白色",
    "brown": "棕色",
    "gray": "灰色",
    "red": "红色",
    "star": "星星",
    "want": "想要",
    "need": "需要",
    "good": "好的",
    "more": "更多",
    "way": "路；方向",
    "man": "男人",
    "like": "喜欢",
    "is": "是",
    "are": "是",
    "no": "不",
    "will": "将；会",
    "oh": "哦",
    "hey": "嘿",
    "well": "嗯；好吧",
    "yes": "是；好的",
}

EXTRA_CURATED: dict[str, list[dict[str, str]]] = {
    "sleep": [
        {"en": "I sleep at night.", "cn": "我晚上睡觉。", "sense": "睡觉"},
        {"en": "The baby needs sleep.", "cn": "宝宝需要睡觉。", "sense": "睡觉"},
        {"en": "We sleep after story time.", "cn": "听完故事我们就睡觉。", "sense": "睡觉"},
    ],
    "walk": [
        {"en": "We walk to school.", "cn": "我们走路去学校。", "sense": "走路"},
        {"en": "Grandpa walks slowly.", "cn": "爷爷走得很慢。", "sense": "走路"},
        {"en": "Let's walk in the park.", "cn": "我们去公园走走吧。", "sense": "走路"},
    ],
    "circle": [
        {"en": "Draw a red circle.", "cn": "画一个红色的圆。", "sense": "圆形"},
        {"en": "The plate is a circle.", "cn": "盘子是圆形的。", "sense": "圆形"},
        {"en": "We sit in a circle.", "cn": "我们围成一圈坐。", "sense": "圆形"},
    ],
    "square": [
        {"en": "This box is a square.", "cn": "这个盒子是正方形的。", "sense": "正方形"},
        {"en": "Color the square blue.", "cn": "把正方形涂成蓝色。", "sense": "正方形"},
        {"en": "Cut a paper square.", "cn": "剪一个正方形纸片。", "sense": "正方形"},
    ],
    "ruler": [
        {"en": "I draw with a ruler.", "cn": "我用尺子画画。", "sense": "尺子"},
        {"en": "The ruler is on the desk.", "cn": "尺子在书桌上。", "sense": "尺子"},
        {"en": "Please pass the ruler.", "cn": "请把尺子递给我。", "sense": "尺子"},
    ],
    "heart": [
        {"en": "I draw a pink heart.", "cn": "我画一颗粉色的心。", "sense": "心"},
        {"en": "My heart beats fast.", "cn": "我的心跳得很快。", "sense": "心脏"},
        {"en": "She has a kind heart.", "cn": "她有一颗善良的心。", "sense": "心"},
    ],
    "glass": [
        {"en": "Mum fills my glass.", "cn": "妈妈把我的玻璃杯装满。", "sense": "玻璃杯"},
        {"en": "The glass is on the table.", "cn": "玻璃杯在桌子上。", "sense": "玻璃杯"},
        {"en": "Please wash the glass.", "cn": "请洗一下玻璃杯。", "sense": "玻璃杯"},
    ],
    "kiwi": [
        {"en": "The kiwi is sweet.", "cn": "这个猕猴桃很甜。", "sense": "猕猴桃"},
        {"en": "I peel a kiwi.", "cn": "我剥一个猕猴桃。", "sense": "猕猴桃"},
        {"en": "Mum cut the kiwi.", "cn": "妈妈切了猕猴桃。", "sense": "猕猴桃"},
    ],
    "mushroom": [
        {"en": "We pick a mushroom.", "cn": "我们采一朵蘑菇。", "sense": "蘑菇"},
        {"en": "The mushroom is small.", "cn": "这朵蘑菇很小。", "sense": "蘑菇"},
        {"en": "Soup has mushroom.", "cn": "汤里有蘑菇。", "sense": "蘑菇"},
    ],
    "butter": [
        {"en": "Spread butter on bread.", "cn": "在面包上涂黄油。", "sense": "黄油"},
        {"en": "The butter is soft.", "cn": "黄油很软。", "sense": "黄油"},
        {"en": "Mum buys butter.", "cn": "妈妈买黄油。", "sense": "黄油"},
    ],
    "corn": [
        {"en": "We eat sweet corn.", "cn": "我们吃甜玉米。", "sense": "玉米"},
        {"en": "The corn is yellow.", "cn": "玉米是黄色的。", "sense": "玉米"},
        {"en": "Dad cooks corn.", "cn": "爸爸煮玉米。", "sense": "玉米"},
    ],
    "pepper": [
        {"en": "Add a little pepper.", "cn": "加一点胡椒粉。", "sense": "胡椒粉"},
        {"en": "The pepper is spicy.", "cn": "胡椒粉很辣。", "sense": "胡椒粉"},
        {"en": "Shake pepper on soup.", "cn": "在汤上撒点胡椒粉。", "sense": "胡椒粉"},
    ],
    "teacher": [
        {"en": "My teacher is kind.", "cn": "我的老师很善良。", "sense": "教师"},
        {"en": "The teacher reads a book.", "cn": "老师读一本书。", "sense": "教师"},
        {"en": "I hug my teacher.", "cn": "我抱抱我的老师。", "sense": "教师"},
    ],
    "wake": [
        {"en": "I wake up early.", "cn": "我很早醒来。", "sense": "醒来"},
        {"en": "Mum will wake me.", "cn": "妈妈会叫醒我。", "sense": "唤醒"},
        {"en": "Birds wake me up.", "cn": "鸟把我叫醒了。", "sense": "唤醒"},
    ],
    "orange": [
        {"en": "My hat is orange.", "cn": "我的帽子是橙色的。", "sense": "橙色"},
        {"en": "We paint orange flowers.", "cn": "我们画橙色的花。", "sense": "橙色"},
        {"en": "Orange is a warm color.", "cn": "橙色是暖色。", "sense": "橙色"},
    ],
    "mix": [
        {"en": "Mix red and blue.", "cn": "把红色和蓝色混在一起。", "sense": "混合"},
        {"en": "Let's mix the paint.", "cn": "我们把颜料混合吧。", "sense": "混合"},
        {"en": "Mum can mix juice.", "cn": "妈妈会调配果汁。", "sense": "混合"},
    ],
    "pour": [
        {"en": "Pour milk in the cup.", "cn": "把牛奶倒进杯子里。", "sense": "倒"},
        {"en": "I pour water slowly.", "cn": "我慢慢倒水。", "sense": "倒"},
        {"en": "Please pour some tea.", "cn": "请倒点茶。", "sense": "倒"},
    ],
    "cut": [
        {"en": "Cut the apple, please.", "cn": "请把苹果切开。", "sense": "切"},
        {"en": "I cut paper with scissors.", "cn": "我用剪刀剪纸。", "sense": "剪"},
        {"en": "Dad can cut bread.", "cn": "爸爸会切面包。", "sense": "切"},
    ],
    "stand": [
        {"en": "Please stand in line.", "cn": "请排队站好。", "sense": "站"},
        {"en": "I stand by the door.", "cn": "我站在门边。", "sense": "站"},
        {"en": "We stand and sing.", "cn": "我们站着唱歌。", "sense": "站"},
    ],
    "jump": [
        {"en": "The frog can jump.", "cn": "青蛙会跳。", "sense": "跳跃"},
        {"en": "Let's jump together.", "cn": "我们一起跳吧。", "sense": "跳跃"},
        {"en": "I jump over the rope.", "cn": "我跳过绳子。", "sense": "跳跃"},
    ],
    "wash": [
        {"en": "Wash your hands, please.", "cn": "请洗手。", "sense": "洗"},
        {"en": "I wash my face.", "cn": "我洗脸。", "sense": "洗"},
        {"en": "We wash the dishes.", "cn": "我们洗碗。", "sense": "洗"},
    ],
    "smile": [
        {"en": "She has a big smile.", "cn": "她笑得很开心。", "sense": "微笑"},
        {"en": "Smile for the photo.", "cn": "拍照时微笑一下。", "sense": "微笑"},
        {"en": "Your smile is nice.", "cn": "你的微笑很好看。", "sense": "微笑"},
    ],
    "look": [
        {"en": "Look at the rainbow.", "cn": "看看彩虹。", "sense": "看"},
        {"en": "I look out the window.", "cn": "我往窗外看。", "sense": "看"},
        {"en": "Look both ways first.", "cn": "先朝两边看看。", "sense": "看"},
    ],
    "dance": [
        {"en": "We dance to music.", "cn": "我们跟着音乐跳舞。", "sense": "跳舞"},
        {"en": "She can dance well.", "cn": "她跳舞跳得很好。", "sense": "跳舞"},
        {"en": "Let's dance together.", "cn": "我们一起跳舞吧。", "sense": "跳舞"},
    ],
    "think": [
        {"en": "I think it will rain.", "cn": "我觉得会下雨。", "sense": "认为"},
        {"en": "Think before you answer.", "cn": "回答前先想一想。", "sense": "想"},
        {"en": "What do you think?", "cn": "你怎么想？", "sense": "认为"},
    ],
    "take": [
        {"en": "Take your bag, please.", "cn": "请带上你的包。", "sense": "拿"},
        {"en": "We take a short walk.", "cn": "我们散一会儿步。", "sense": "带"},
        {"en": "Take my hand.", "cn": "牵着我的手。", "sense": "拿"},
    ],
    "make": [
        {"en": "Let's make a card.", "cn": "我们做一张卡片吧。", "sense": "制作"},
        {"en": "I make my bed.", "cn": "我整理床铺。", "sense": "制作"},
        {"en": "We make soup together.", "cn": "我们一起做汤。", "sense": "制作"},
    ],
    "tell": [
        {"en": "Tell me a story.", "cn": "给我讲个故事。", "sense": "告诉"},
        {"en": "I tell Dad the news.", "cn": "我把消息告诉爸爸。", "sense": "告诉"},
        {"en": "Please tell the truth.", "cn": "请说实话。", "sense": "告诉"},
    ],
    "say": [
        {"en": "Say hello, please.", "cn": "请说你好。", "sense": "说"},
        {"en": "What did you say?", "cn": "你说了什么？", "sense": "说"},
        {"en": "I say thank you.", "cn": "我说谢谢。", "sense": "说"},
    ],
    "know": [
        {"en": "I know your name.", "cn": "我知道你的名字。", "sense": "知道"},
        {"en": "Do you know the way?", "cn": "你知道路吗？", "sense": "知道"},
        {"en": "We know this song.", "cn": "我们会这首歌。", "sense": "知道"},
    ],
    "get": [
        {"en": "I get a sticker.", "cn": "我得到一张贴纸。", "sense": "得到"},
        {"en": "Get your coat, please.", "cn": "请去拿你的外套。", "sense": "得到"},
        {"en": "We get home late.", "cn": "我们很晚到家。", "sense": "得到"},
    ],
    "go": [
        {"en": "We go to the park.", "cn": "我们去公园。", "sense": "去"},
        {"en": "Let's go now.", "cn": "我们现在走吧。", "sense": "走"},
        {"en": "I go with Mum.", "cn": "我和我妈妈一起去。", "sense": "去"},
    ],
    "come": [
        {"en": "Come here, please.", "cn": "请过来。", "sense": "来"},
        {"en": "My friend will come.", "cn": "我的朋友会来。", "sense": "来"},
        {"en": "Come and play.", "cn": "来玩吧。", "sense": "来"},
    ],
    "see": [
        {"en": "I see a bird.", "cn": "我看见一只鸟。", "sense": "看见"},
        {"en": "Can you see the moon?", "cn": "你能看见月亮吗？", "sense": "看见"},
        {"en": "We see our friends.", "cn": "我们看见朋友们。", "sense": "看见"},
    ],
    "want": [
        {"en": "I want some water.", "cn": "我想要点水。", "sense": "想要"},
        {"en": "Do you want a cookie?", "cn": "你想要饼干吗？", "sense": "想要"},
        {"en": "We want to play.", "cn": "我们想要玩。", "sense": "想要"},
    ],
    "need": [
        {"en": "I need my hat.", "cn": "我需要我的帽子。", "sense": "需要"},
        {"en": "Plants need water.", "cn": "植物需要水。", "sense": "需要"},
        {"en": "We need more time.", "cn": "我们需要更多时间。", "sense": "需要"},
    ],
    "good": [
        {"en": "You did a good job.", "cn": "你做得很好。", "sense": "好的"},
        {"en": "That is a good idea.", "cn": "那是个好主意。", "sense": "好的"},
        {"en": "Have a good day.", "cn": "祝你有美好的一天。", "sense": "好的"},
    ],
    "man": [
        {"en": "The man walks a dog.", "cn": "那位男士在遛狗。", "sense": "男人"},
        {"en": "A kind man helped us.", "cn": "一位好心的男士帮了我们。", "sense": "男人"},
        {"en": "The man wears a hat.", "cn": "那位男士戴着帽子。", "sense": "男人"},
    ],
    "people": [
        {"en": "Many people are here.", "cn": "这里有很多人。", "sense": "人们"},
        {"en": "People wave hello.", "cn": "人们挥手打招呼。", "sense": "人们"},
        {"en": "Kind people help others.", "cn": "善良的人帮助别人。", "sense": "人们"},
    ],
    "something": [
        {"en": "I hear something.", "cn": "我听见有什么声音。", "sense": "某物"},
        {"en": "Something is in the box.", "cn": "盒子里有东西。", "sense": "某物"},
        {"en": "Tell me something fun.", "cn": "告诉我有趣的事。", "sense": "某事"},
    ],
    "way": [
        {"en": "This way, please.", "cn": "请走这边。", "sense": "方向"},
        {"en": "We find a new way.", "cn": "我们找到一条新路。", "sense": "路"},
        {"en": "Which way is home?", "cn": "哪条路回家？", "sense": "路"},
    ],
    "more": [
        {"en": "I want more juice.", "cn": "我想要更多果汁。", "sense": "更多"},
        {"en": "One more story, please.", "cn": "请再讲一个故事。", "sense": "更多"},
        {"en": "We need more paper.", "cn": "我们需要更多纸。", "sense": "更多"},
    ],
    "oh": [
        {"en": "Oh, what a surprise!", "cn": "哦，真惊喜！", "sense": "哦"},
        {"en": "Oh, I forgot my hat.", "cn": "哦，我忘了帽子。", "sense": "哦"},
        {"en": "Oh, look at that bird!", "cn": "哦，看那只鸟！", "sense": "哦"},
    ],
    "hey": [
        {"en": "Hey, wait for me!", "cn": "嘿，等等我！", "sense": "嘿"},
        {"en": "Hey, that is my ball.", "cn": "嘿，那是我的球。", "sense": "嘿"},
        {"en": "Hey, come and play.", "cn": "嘿，来玩吧。", "sense": "嘿"},
    ],
    "yeah": [
        {"en": "Yeah, I like it.", "cn": "是的，我喜欢。", "sense": "是的"},
        {"en": "Yeah, let's go.", "cn": "好呀，我们走吧。", "sense": "是的"},
        {"en": "Yeah, that sounds fun.", "cn": "对，听起来很好玩。", "sense": "是的"},
    ],
    "really": [
        {"en": "I really like dogs.", "cn": "我真的喜欢狗。", "sense": "真的"},
        {"en": "Is it really cold?", "cn": "真的很冷吗？", "sense": "真的"},
        {"en": "I really thank you.", "cn": "我真的谢谢你。", "sense": "真的"},
    ],
    "never": [
        {"en": "I never run inside.", "cn": "我从不在室内跑。", "sense": "从不"},
        {"en": "She never lies.", "cn": "她从不说谎。", "sense": "从不"},
        {"en": "We never give up.", "cn": "我们从不放弃。", "sense": "从不"},
    ],
    "only": [
        {"en": "I only want one.", "cn": "我只要一个。", "sense": "只"},
        {"en": "Only Mum can help.", "cn": "只有妈妈能帮忙。", "sense": "仅仅"},
        {"en": "We only have milk.", "cn": "我们只有牛奶。", "sense": "只"},
    ],
    "very": [
        {"en": "I am very happy.", "cn": "我非常高兴。", "sense": "非常"},
        {"en": "It is very hot.", "cn": "天气非常热。", "sense": "非常"},
        {"en": "Thank you very much.", "cn": "非常感谢你。", "sense": "非常"},
    ],
    "too": [
        {"en": "I want to go too.", "cn": "我也想去。", "sense": "也"},
        {"en": "It is too loud.", "cn": "太吵了。", "sense": "太"},
        {"en": "She is kind too.", "cn": "她也很善良。", "sense": "也"},
    ],
    "so": [
        {"en": "I am so tired.", "cn": "我好累。", "sense": "这么"},
        {"en": "It is so big.", "cn": "它这么大。", "sense": "这么"},
        {"en": "I fell, so I cried.", "cn": "我摔了，所以我哭了。", "sense": "所以"},
    ],
    "just": [
        {"en": "I just got home.", "cn": "我刚到家。", "sense": "刚刚"},
        {"en": "Just one more, please.", "cn": "请再来一个就好。", "sense": "只是"},
        {"en": "He is just a baby.", "cn": "他只是个小宝宝。", "sense": "只是"},
    ],
    "all": [
        {"en": "We ate all the cake.", "cn": "我们把蛋糕全吃完了。", "sense": "全部"},
        {"en": "All my friends came.", "cn": "我的朋友全都来了。", "sense": "所有"},
        {"en": "All done!", "cn": "全部完成！", "sense": "全部"},
    ],
    "like": [
        {"en": "I like ice cream.", "cn": "我喜欢冰淇淋。", "sense": "喜欢"},
        {"en": "Do you like cats?", "cn": "你喜欢猫吗？", "sense": "喜欢"},
        {"en": "We like this song.", "cn": "我们喜欢这首歌。", "sense": "喜欢"},
    ],
    "that": [
        {"en": "That is my bag.", "cn": "那是我的包。", "sense": "那个"},
        {"en": "I want that book.", "cn": "我想要那本书。", "sense": "那个"},
        {"en": "Is that your pen?", "cn": "那是你的笔吗？", "sense": "那个"},
    ],
    "is": [
        {"en": "This is my room.", "cn": "这是我的房间。", "sense": "是"},
        {"en": "She is my friend.", "cn": "她是我的朋友。", "sense": "是"},
        {"en": "It is very sunny.", "cn": "天气很晴朗。", "sense": "是"},
    ],
    "are": [
        {"en": "We are ready.", "cn": "我们准备好了。", "sense": "是"},
        {"en": "They are at home.", "cn": "他们在家。", "sense": "是"},
        {"en": "You are kind.", "cn": "你很善良。", "sense": "是"},
    ],
    "no": [
        {"en": "No, thank you.", "cn": "不用了，谢谢。", "sense": "不"},
        {"en": "There is no milk.", "cn": "没有牛奶了。", "sense": "不"},
        {"en": "No running inside.", "cn": "不要在室内跑。", "sense": "不"},
    ],
    "will": [
        {"en": "I will help you.", "cn": "我会帮你。", "sense": "会"},
        {"en": "We will play later.", "cn": "我们待会再玩。", "sense": "将"},
        {"en": "It will be fun.", "cn": "会很好玩的。", "sense": "会"},
    ],
    "me": [
        {"en": "Please help me.", "cn": "请帮帮我。", "sense": "我"},
        {"en": "Look at me.", "cn": "看看我。", "sense": "我"},
        {"en": "Come with me.", "cn": "跟我来。", "sense": "我"},
    ],
    "him": [
        {"en": "I see him.", "cn": "我看见他。", "sense": "他"},
        {"en": "Give it to him.", "cn": "把它给他。", "sense": "他"},
        {"en": "Help him, please.", "cn": "请帮帮他。", "sense": "他"},
    ],
    "them": [
        {"en": "I like them.", "cn": "我喜欢他们。", "sense": "他们"},
        {"en": "Give toys to them.", "cn": "把玩具给他们。", "sense": "他们"},
        {"en": "Look at them.", "cn": "看看他们。", "sense": "他们"},
    ],
    "us": [
        {"en": "Come with us.", "cn": "跟我们来。", "sense": "我们"},
        {"en": "Tell us a story.", "cn": "给我们讲个故事。", "sense": "我们"},
        {"en": "They help us.", "cn": "他们帮助我们。", "sense": "我们"},
    ],
    "some": [
        {"en": "I want some milk.", "cn": "我想要一些牛奶。", "sense": "一些"},
        {"en": "Some birds are singing.", "cn": "有些鸟在唱歌。", "sense": "一些"},
        {"en": "Take some cookies.", "cn": "拿一些饼干。", "sense": "一些"},
    ],
    "one": [
        {"en": "I have one cat.", "cn": "我有一只猫。", "sense": "一个"},
        {"en": "One more hug, please.", "cn": "请再抱一下。", "sense": "一"},
        {"en": "One, two, three, go!", "cn": "一、二、三，开始！", "sense": "一"},
    ],
    "over": [
        {"en": "The plane flies over us.", "cn": "飞机从我们上方飞过。", "sense": "在……上方"},
        {"en": "Jump over the puddle.", "cn": "跳过水坑。", "sense": "在……上方"},
        {"en": "The game is over.", "cn": "游戏结束了。", "sense": "在……上方"},
    ],
    "down": [
        {"en": "Sit down, please.", "cn": "请坐下。", "sense": "向下"},
        {"en": "The ball rolled down.", "cn": "球滚下去了。", "sense": "向下"},
        {"en": "Look down at the ant.", "cn": "低头看看蚂蚁。", "sense": "向下"},
    ],
    "up": [
        {"en": "Stand up, please.", "cn": "请站起来。", "sense": "向上"},
        {"en": "Look up at the sky.", "cn": "抬头看看天空。", "sense": "向上"},
        {"en": "The kite goes up.", "cn": "风筝升上去了。", "sense": "向上"},
    ],
    "out": [
        {"en": "Let's play outside.", "cn": "我们去外面玩吧。", "sense": "在外面"},
        {"en": "Go out and run.", "cn": "出去跑一跑。", "sense": "在外面"},
        {"en": "The cat is out.", "cn": "猫在外面。", "sense": "在外面"},
    ],
}


def _load_regen():
    path = SCRIPTS / "regen_examples_senses.py"
    spec = importlib.util.spec_from_file_location("regen_examples_senses", path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"cannot load {path}")
    mod = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = mod
    spec.loader.exec_module(mod)
    return mod


def fix_meaning(word: str, meaning_cn: str) -> str:
    w = word.lower().strip()
    mc = (meaning_cn or "").strip().strip('"').strip()
    if w in MEANING_FIX:
        return MEANING_FIX[w]
    if mc in ("n&", "", '"教师'):
        return MEANING_FIX.get(w, w)
    return mc


def sense_matches(example_sense: str, target: str) -> bool:
    if example_sense == target:
        return True
    if example_sense in target or target in example_sense:
        return True
    return False


def filter_by_senses(examples: list[dict[str, str]], senses: list[str]) -> list[dict[str, str]]:
    if len(senses) <= 1:
        return examples
    out = []
    for ex in examples:
        s = ex.get("sense") or ""
        if any(sense_matches(s, t) for t in senses):
            out.append(ex)
    return out or examples


def pos_for_kind(kind: str) -> str:
    return {"verb": "v", "adj": "adj", "adv": "adv", "func": "func"}.get(kind, "n")


def ensure_counts(
    word: str,
    examples: list[dict[str, str]],
    senses: list[str],
    regen,
    kind: str,
) -> list[dict[str, str]]:
    w = word.lower()
    # At least 1 per sense; if single sense, at least 3 examples.
    by_sense: dict[str, list[dict[str, str]]] = {s: [] for s in senses}
    for ex in examples:
        s = ex.get("sense") or senses[0]
        for target in senses:
            if sense_matches(s, target):
                by_sense[target].append(ex)
                break
        else:
            by_sense[senses[0]].append(ex)

    out: list[dict[str, str]] = []
    sense_tuples = [(pos_for_kind(kind), s) for s in senses]
    for i, sense in enumerate(senses):
        bucket = regen.sense_bucket(sense, pos_for_kind(kind), kind)
        temps = regen.templates_for(bucket)
        existing = by_sense.get(sense) or []
        need = 1 if len(senses) > 1 else 3
        for j, ex in enumerate(existing):
            if len(out) >= MAX_EXAMPLES:
                break
            out.append(ex)
        idx = 0
        while len([e for e in out if sense_matches(e.get("sense", ""), sense)]) < need and len(out) < MAX_EXAMPLES:
            en_fmt, cn_fmt = temps[(regen.stable_hash(w + sense) + idx) % len(temps)]
            filled = regen.fill_template(en_fmt, cn_fmt, w, sense, bucket)
            if filled not in out and all(filled["en"] != e["en"] for e in out):
                out.append(filled)
            idx += 1
            if idx > 12:
                break
    if not out and sense_tuples:
        out = regen.examples_from_senses(w, sense_tuples, kind)
    return out[:MAX_EXAMPLES]


def validate(word: str, examples: list[dict[str, str]]) -> None:
    w = word.lower()
    if not examples:
        raise ValueError(f"{word}: no examples")
    for ex in examples:
        en = ex.get("en") or ""
        if w not in en.lower() and " " not in w:
            raise ValueError(f"{word}: missing in {en}")
        if " " in w:
            parts = w.split()
            if not all(p in en.lower() for p in parts):
                raise ValueError(f"{word}: missing part in {en}")
        if len(en.split()) > 12:
            raise ValueError(f"{word}: too long: {en}")


def generate_for_item(item: dict, regen, kinds: dict, ecdict: dict, custom: dict) -> list[dict[str, str]]:
    word = item["word"]
    w = word.lower()
    kind = item.get("kind") or kinds.get(w, "noun")
    if kind not in {"verb", "adj", "adv", "func", "noun"}:
        kind = kinds.get(w, "noun")
    meaning = fix_meaning(w, item.get("meaningCn") or "")
    senses = regen.parse_meaning_cn(meaning)
    if not senses:
        senses = [meaning or word]

    merged_curated = {**regen.CURATED, **EXTRA_CURATED}
    if w in merged_curated:
        ex = filter_by_senses([dict(x) for x in merged_curated[w]], senses)
        if len(senses) > 1:
            ex = ex[:MAX_EXAMPLES]
        else:
            ex = ensure_counts(word, ex, senses, regen, kind)
        validate(word, ex)
        return ex

    if w in custom:
        ex = filter_by_senses([dict(x) for x in custom[w]], senses)
        for e in ex:
            if not e.get("sense"):
                e["sense"] = senses[0]
        ex = ensure_counts(word, ex, senses, regen, kind)
        validate(word, ex)
        return ex

    kinds_local = dict(kinds)
    kinds_local[w] = kind
    entry = {"meaningCn": meaning}
    ex = regen.regenerate_word(word, entry, kinds_local, ecdict, custom)
    ex = ensure_counts(word, ex, senses, regen, kind)
    validate(word, ex)
    return ex


def main() -> int:
    regen = _load_regen()
    kinds = regen.load_kinds()
    ecdict = regen.load_ecdict()
    custom = regen.build_custom()

    counts: dict[str, int] = {}
    for batch_idx in range(5):
        pending_path = BATCH_DIR / f"pending_{batch_idx:03d}.json"
        items = json.loads(pending_path.read_text(encoding="utf-8"))
        payload: dict[str, dict] = {}
        for item in items:
            word = item["word"]
            key = word.lower()
            examples = generate_for_item(item, regen, kinds, ecdict, custom)
            payload[key] = {"examples": examples}
        out_path = BATCH_DIR / f"done_{batch_idx:03d}.json"
        out_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        counts[f"done_{batch_idx:03d}.json"] = len(payload)
        print(f"wrote {out_path.name} words={len(payload)}")

    print("counts:", counts)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
