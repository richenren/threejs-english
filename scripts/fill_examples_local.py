#!/usr/bin/env python3
"""
Fill child-safe EN+CN example sentences for vocabulary-enrichment.json
without calling an external LLM API.

NOTE: Prefer the sense-aware regenerator:
  python scripts/_fetch_ecdict_senses.py
  python scripts/regen_examples_senses.py --force

This module still exports CUSTOM (curated function-word examples) for reuse.
Running this file directly delegates to regen_examples_senses.py when available.

Usage:
  python scripts/fill_examples_local.py
  python scripts/fill_examples_local.py --force   # overwrite existing examples
"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT_PATH = ROOT / "data" / "vocabulary-enrichment.json"
KIND_PATH = ROOT / "data" / "ipa-dict" / "ecdict_kind_subset.json"

VOWELS = set("aeiou")

# High-frequency function / grammar words with handcrafted examples.
CUSTOM: dict[str, list[dict[str, str]]] = {
    "a": [
        {"en": "I have a cat.", "cn": "我有一只猫。"},
        {"en": "She wants a book.", "cn": "她想要一本书。"},
        {"en": "This is a big ball.", "cn": "这是一个大球。"},
    ],
    "an": [
        {"en": "I eat an apple.", "cn": "我吃一个苹果。"},
        {"en": "He sees an egg.", "cn": "他看见一个鸡蛋。"},
        {"en": "She has an orange.", "cn": "她有一个橙子。"},
    ],
    "the": [
        {"en": "The sun is bright.", "cn": "太阳很明亮。"},
        {"en": "Open the door, please.", "cn": "请打开门。"},
        {"en": "I like the red bag.", "cn": "我喜欢那个红色的包。"},
    ],
    "i": [
        {"en": "I am happy.", "cn": "我很高兴。"},
        {"en": "I like apples.", "cn": "我喜欢苹果。"},
        {"en": "I can run fast.", "cn": "我能跑得很快。"},
    ],
    "you": [
        {"en": "You are kind.", "cn": "你很善良。"},
        {"en": "Can you help me?", "cn": "你能帮我吗？"},
        {"en": "I see you.", "cn": "我看见你了。"},
    ],
    "he": [
        {"en": "He is my friend.", "cn": "他是我的朋友。"},
        {"en": "He likes milk.", "cn": "他喜欢牛奶。"},
        {"en": "He can jump high.", "cn": "他能跳得很高。"},
    ],
    "she": [
        {"en": "She is my sister.", "cn": "她是我的姐姐。"},
        {"en": "She has a doll.", "cn": "她有一个玩偶。"},
        {"en": "She can sing well.", "cn": "她歌唱得很好。"},
    ],
    "it": [
        {"en": "It is a dog.", "cn": "它是一只狗。"},
        {"en": "It is blue.", "cn": "它是蓝色的。"},
        {"en": "I like it.", "cn": "我喜欢它。"},
    ],
    "we": [
        {"en": "We are friends.", "cn": "我们是朋友。"},
        {"en": "We play together.", "cn": "我们一起玩。"},
        {"en": "We like school.", "cn": "我们喜欢学校。"},
    ],
    "they": [
        {"en": "They are happy.", "cn": "他们很高兴。"},
        {"en": "They have a ball.", "cn": "他们有一个球。"},
        {"en": "They can dance.", "cn": "他们会跳舞。"},
    ],
    "is": [
        {"en": "This is my book.", "cn": "这是我的书。"},
        {"en": "She is kind.", "cn": "她很善良。"},
        {"en": "The cat is soft.", "cn": "这只猫很柔软。"},
    ],
    "am": [
        {"en": "I am a student.", "cn": "我是一名学生。"},
        {"en": "I am happy today.", "cn": "我今天很高兴。"},
        {"en": "I am here.", "cn": "我在这里。"},
    ],
    "are": [
        {"en": "You are my friend.", "cn": "你是我的朋友。"},
        {"en": "We are ready.", "cn": "我们准备好了。"},
        {"en": "They are at home.", "cn": "他们在家。"},
    ],
    "be": [
        {"en": "Be kind to others.", "cn": "对别人要友善。"},
        {"en": "I want to be brave.", "cn": "我想变得勇敢。"},
        {"en": "Please be quiet.", "cn": "请安静。"},
    ],
    "do": [
        {"en": "I do my homework.", "cn": "我做我的作业。"},
        {"en": "Do you like fruit?", "cn": "你喜欢水果吗？"},
        {"en": "We do it together.", "cn": "我们一起做。"},
    ],
    "does": [
        {"en": "He does his work.", "cn": "他做他的工作。"},
        {"en": "Does she like cats?", "cn": "她喜欢猫吗？"},
        {"en": "It does not rain.", "cn": "天没有下雨。"},
    ],
    "did": [
        {"en": "I did my best.", "cn": "我尽了全力。"},
        {"en": "Did you see it?", "cn": "你看见了吗？"},
        {"en": "She did her homework.", "cn": "她做了作业。"},
    ],
    "have": [
        {"en": "I have a red bag.", "cn": "我有一个红包。"},
        {"en": "We have lunch now.", "cn": "我们现在吃午饭。"},
        {"en": "They have two dogs.", "cn": "他们有两只狗。"},
    ],
    "has": [
        {"en": "She has a bike.", "cn": "她有一辆自行车。"},
        {"en": "He has blue eyes.", "cn": "他有蓝色的眼睛。"},
        {"en": "The dog has a bone.", "cn": "这只狗有一根骨头。"},
    ],
    "had": [
        {"en": "I had an apple.", "cn": "我吃了一个苹果。"},
        {"en": "She had a good day.", "cn": "她度过了愉快的一天。"},
        {"en": "We had fun together.", "cn": "我们一起玩得很开心。"},
    ],
    "can": [
        {"en": "I can swim.", "cn": "我会游泳。"},
        {"en": "Can you help me?", "cn": "你能帮我吗？"},
        {"en": "She can draw well.", "cn": "她画画很好。"},
    ],
    "could": [
        {"en": "I could hear birds.", "cn": "我能听见鸟叫声。"},
        {"en": "Could you open it?", "cn": "你能打开它吗？"},
        {"en": "He could run fast.", "cn": "他以前能跑得很快。"},
    ],
    "will": [
        {"en": "I will help you.", "cn": "我会帮你。"},
        {"en": "We will play later.", "cn": "我们稍后会玩。"},
        {"en": "It will be sunny.", "cn": "天气会晴朗。"},
    ],
    "would": [
        {"en": "I would like milk.", "cn": "我想要牛奶。"},
        {"en": "Would you come?", "cn": "你会来吗？"},
        {"en": "She would smile.", "cn": "她会微笑。"},
    ],
    "may": [
        {"en": "You may sit here.", "cn": "你可以坐在这里。"},
        {"en": "May I come in?", "cn": "我可以进来吗？"},
        {"en": "It may rain today.", "cn": "今天可能会下雨。"},
    ],
    "might": [
        {"en": "It might be cold.", "cn": "天气可能很冷。"},
        {"en": "We might play outside.", "cn": "我们可能在外面玩。"},
        {"en": "He might like it.", "cn": "他可能喜欢它。"},
    ],
    "must": [
        {"en": "You must be kind.", "cn": "你必须善良。"},
        {"en": "We must go home.", "cn": "我们必须回家。"},
        {"en": "I must wash my hands.", "cn": "我必须洗手。"},
    ],
    "should": [
        {"en": "You should sleep early.", "cn": "你应该早点睡觉。"},
        {"en": "We should help others.", "cn": "我们应该帮助别人。"},
        {"en": "I should read more.", "cn": "我应该多读书。"},
    ],
    "and": [
        {"en": "I like cats and dogs.", "cn": "我喜欢猫和狗。"},
        {"en": "Mum and Dad are home.", "cn": "妈妈和爸爸在家。"},
        {"en": "Red and blue are colors.", "cn": "红色和蓝色是颜色。"},
    ],
    "or": [
        {"en": "Do you want tea or milk?", "cn": "你想要茶还是牛奶？"},
        {"en": "We can walk or run.", "cn": "我们可以走或跑。"},
        {"en": "Is it big or small?", "cn": "它是大的还是小的？"},
    ],
    "but": [
        {"en": "I am small but fast.", "cn": "我个子小但很快。"},
        {"en": "It is cold but sunny.", "cn": "天气冷但是晴朗。"},
        {"en": "I tried but failed.", "cn": "我试了但失败了。"},
    ],
    "if": [
        {"en": "If it rains, stay home.", "cn": "如果下雨，就待在家里。"},
        {"en": "Call me if you need help.", "cn": "如果你需要帮助就叫我。"},
        {"en": "If you are ready, start.", "cn": "如果你准备好了，就开始。"},
    ],
    "because": [
        {"en": "I smile because I am happy.", "cn": "我微笑因为我高兴。"},
        {"en": "We stay in because it rains.", "cn": "我们待在屋里因为下雨。"},
        {"en": "She rests because she is tired.", "cn": "她休息因为她累了。"},
    ],
    "of": [
        {"en": "This is a cup of milk.", "cn": "这是一杯牛奶。"},
        {"en": "I like the color of it.", "cn": "我喜欢它的颜色。"},
        {"en": "He is a friend of mine.", "cn": "他是我的一个朋友。"},
    ],
    "in": [
        {"en": "The cat is in the box.", "cn": "猫在盒子里。"},
        {"en": "I play in the park.", "cn": "我在公园里玩。"},
        {"en": "Put it in your bag.", "cn": "把它放进你的包里。"},
    ],
    "on": [
        {"en": "The book is on the desk.", "cn": "书在桌子上。"},
        {"en": "I put my hat on.", "cn": "我戴上帽子。"},
        {"en": "We sit on the mat.", "cn": "我们坐在垫子上。"},
    ],
    "at": [
        {"en": "I am at school.", "cn": "我在学校。"},
        {"en": "Look at the bird.", "cn": "看那只鸟。"},
        {"en": "We meet at noon.", "cn": "我们中午见面。"},
    ],
    "to": [
        {"en": "I go to school.", "cn": "我去学校。"},
        {"en": "Give it to me.", "cn": "把它给我。"},
        {"en": "I like to read.", "cn": "我喜欢阅读。"},
    ],
    "for": [
        {"en": "This gift is for you.", "cn": "这份礼物是给你的。"},
        {"en": "I wait for Mum.", "cn": "我等妈妈。"},
        {"en": "Thank you for helping.", "cn": "谢谢你帮忙。"},
    ],
    "with": [
        {"en": "I play with my friends.", "cn": "我和朋友们一起玩。"},
        {"en": "She draws with a pencil.", "cn": "她用铅笔画画。"},
        {"en": "Come with me.", "cn": "跟我来。"},
    ],
    "from": [
        {"en": "I am from China.", "cn": "我来自中国。"},
        {"en": "Take a book from the shelf.", "cn": "从书架上拿一本书。"},
        {"en": "The gift is from Dad.", "cn": "这份礼物来自爸爸。"},
    ],
    "by": [
        {"en": "I sit by the window.", "cn": "我坐在窗户旁边。"},
        {"en": "We go by bus.", "cn": "我们坐公交车去。"},
        {"en": "The bag is by the door.", "cn": "包在门旁边。"},
    ],
    "as": [
        {"en": "She works as a teacher.", "cn": "她当老师。"},
        {"en": "It is as soft as cotton.", "cn": "它像棉花一样柔软。"},
        {"en": "Do as I do.", "cn": "照我做的去做。"},
    ],
    "this": [
        {"en": "This is my bag.", "cn": "这是我的包。"},
        {"en": "I like this song.", "cn": "我喜欢这首歌。"},
        {"en": "Look at this picture.", "cn": "看这张图片。"},
    ],
    "that": [
        {"en": "That is a big tree.", "cn": "那是一棵大树。"},
        {"en": "I want that book.", "cn": "我想要那本书。"},
        {"en": "Is that your pen?", "cn": "那是你的钢笔吗？"},
    ],
    "these": [
        {"en": "These are my toys.", "cn": "这些是我的玩具。"},
        {"en": "I like these shoes.", "cn": "我喜欢这些鞋子。"},
        {"en": "Are these yours?", "cn": "这些是你的吗？"},
    ],
    "those": [
        {"en": "Those birds are flying.", "cn": "那些鸟在飞。"},
        {"en": "I see those stars.", "cn": "我看见那些星星。"},
        {"en": "Are those your books?", "cn": "那些是你的书吗？"},
    ],
    "my": [
        {"en": "This is my room.", "cn": "这是我的房间。"},
        {"en": "My mum is kind.", "cn": "我的妈妈很善良。"},
        {"en": "I love my family.", "cn": "我爱我的家人。"},
    ],
    "your": [
        {"en": "Is this your book?", "cn": "这是你的书吗？"},
        {"en": "Wash your hands.", "cn": "洗你的手。"},
        {"en": "I like your smile.", "cn": "我喜欢你的微笑。"},
    ],
    "his": [
        {"en": "This is his bag.", "cn": "这是他的包。"},
        {"en": "His dog is cute.", "cn": "他的狗很可爱。"},
        {"en": "I like his drawing.", "cn": "我喜欢他的画。"},
    ],
    "her": [
        {"en": "Her name is Lily.", "cn": "她的名字是莉莉。"},
        {"en": "I like her dress.", "cn": "我喜欢她的裙子。"},
        {"en": "This is her pencil.", "cn": "这是她的铅笔。"},
    ],
    "its": [
        {"en": "The dog wags its tail.", "cn": "狗摇着它的尾巴。"},
        {"en": "The tree lost its leaves.", "cn": "树掉了它的叶子。"},
        {"en": "The cat cleaned its paw.", "cn": "猫清理了它的爪子。"},
    ],
    "our": [
        {"en": "This is our classroom.", "cn": "这是我们的教室。"},
        {"en": "Our teacher is kind.", "cn": "我们的老师很善良。"},
        {"en": "We love our school.", "cn": "我们爱我们的学校。"},
    ],
    "their": [
        {"en": "Their house is big.", "cn": "他们的房子很大。"},
        {"en": "I like their song.", "cn": "我喜欢他们的歌。"},
        {"en": "Their dog is friendly.", "cn": "他们的狗很友好。"},
    ],
    "not": [
        {"en": "I am not hungry.", "cn": "我不饿。"},
        {"en": "Do not run inside.", "cn": "不要在里面跑。"},
        {"en": "It is not cold.", "cn": "天气不冷。"},
    ],
    "no": [
        {"en": "There is no milk.", "cn": "没有牛奶了。"},
        {"en": "No, thank you.", "cn": "不用了，谢谢。"},
        {"en": "I have no time now.", "cn": "我现在没有时间。"},
    ],
    "yes": [
        {"en": "Yes, I can help.", "cn": "是的，我可以帮忙。"},
        {"en": "Yes, it is mine.", "cn": "是的，这是我的。"},
        {"en": "Yes, please.", "cn": "好的，请。"},
    ],
    "very": [
        {"en": "I am very happy.", "cn": "我非常高兴。"},
        {"en": "It is very soft.", "cn": "它非常柔软。"},
        {"en": "Thank you very much.", "cn": "非常感谢你。"},
    ],
    "too": [
        {"en": "I want to go too.", "cn": "我也想去。"},
        {"en": "It is too hot.", "cn": "天气太热了。"},
        {"en": "She is kind too.", "cn": "她也很善良。"},
    ],
    "so": [
        {"en": "I am so happy.", "cn": "我好开心。"},
        {"en": "It is so big.", "cn": "它好大。"},
        {"en": "Be quiet so I can read.", "cn": "安静点，好让我读书。"},
    ],
    "just": [
        {"en": "I just finished it.", "cn": "我刚刚完成它。"},
        {"en": "Just try again.", "cn": "再试一次就好。"},
        {"en": "He is just a baby.", "cn": "他只是个宝宝。"},
    ],
    "also": [
        {"en": "I also like fruit.", "cn": "我也喜欢水果。"},
        {"en": "She can also swim.", "cn": "她也会游泳。"},
        {"en": "We also need paper.", "cn": "我们也需要纸。"},
    ],
    "here": [
        {"en": "Come here, please.", "cn": "请到这里来。"},
        {"en": "I live here.", "cn": "我住在这里。"},
        {"en": "Put it here.", "cn": "把它放在这里。"},
    ],
    "there": [
        {"en": "Look over there.", "cn": "看那边。"},
        {"en": "There is a bird.", "cn": "那里有一只鸟。"},
        {"en": "Sit there, please.", "cn": "请坐在那里。"},
    ],
    "what": [
        {"en": "What is your name?", "cn": "你叫什么名字？"},
        {"en": "What do you like?", "cn": "你喜欢什么？"},
        {"en": "What a nice day!", "cn": "多好的一天啊！"},
    ],
    "where": [
        {"en": "Where is my bag?", "cn": "我的包在哪里？"},
        {"en": "Where do you live?", "cn": "你住在哪里？"},
        {"en": "Where is the park?", "cn": "公园在哪里？"},
    ],
    "when": [
        {"en": "When is lunch?", "cn": "午饭是什么时候？"},
        {"en": "When do you sleep?", "cn": "你什么时候睡觉？"},
        {"en": "Tell me when you are ready.", "cn": "你准备好了就告诉我。"},
    ],
    "who": [
        {"en": "Who is that girl?", "cn": "那个女孩是谁？"},
        {"en": "Who can help me?", "cn": "谁能帮我？"},
        {"en": "Who is your teacher?", "cn": "你的老师是谁？"},
    ],
    "why": [
        {"en": "Why are you sad?", "cn": "你为什么难过？"},
        {"en": "Why is it cold?", "cn": "为什么这么冷？"},
        {"en": "Tell me why you smiled.", "cn": "告诉我你为什么笑。"},
    ],
    "how": [
        {"en": "How are you today?", "cn": "你今天好吗？"},
        {"en": "How old are you?", "cn": "你几岁了？"},
        {"en": "How do I open it?", "cn": "我怎么打开它？"},
    ],
    "which": [
        {"en": "Which bag is yours?", "cn": "哪个包是你的？"},
        {"en": "Which color do you like?", "cn": "你喜欢哪种颜色？"},
        {"en": "Which way is home?", "cn": "哪条路回家？"},
    ],
}


NUMBERS = {
    "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten",
    "twelve", "twenty", "thirty", "fifty", "thousand", "billion",
    "third", "fourth", "fifth",
}

PREPS = {
    "about", "above", "across", "after", "against", "among", "around", "before",
    "below", "beneath", "beside", "besides", "between", "beyond", "during",
    "into", "onto", "over", "per", "plus", "since", "than", "till", "toward",
    "towards", "under", "until", "upon", "without",
}


def func_examples(w: str, cn: str) -> list[dict[str, str]]:
    if w in NUMBERS or re.search(r"(二|三|四|五|六|七|八|九|十|百|千|第)", cn):
        cn_num = {"二": "两", "三": "三", "四": "四", "五": "五", "六": "六", "七": "七", "八": "八", "九": "九", "十": "十"}.get(cn, cn)
        return [
            {"en": f"I have {w} apples.", "cn": f"我有{cn_num}个苹果。"},
            {"en": f"She is number {w}.", "cn": f"她是编号 {w}。"},
            {"en": f"We need {w} books.", "cn": f"我们需要{cn_num}本书。"},
        ]
    if w in {"me", "him", "them", "us"}:
        return [
            {"en": f"Please help {w}.", "cn": f"请帮助{cn}。"},
            {"en": f"Look at {w}.", "cn": f"看看{cn}。"},
            {"en": f"Come with {w}.", "cn": f"跟{cn}来。"},
        ]
    if w in {"myself", "himself", "herself", "itself", "ourselves", "themselves", "yourself", "yourselves"}:
        return [
            {"en": f"I can do it by {w}." if w == "myself" else f"He can do it by {w}.", "cn": f"可以靠{cn}完成。"},
            {"en": f"She made it {w}." if "her" in w or w.endswith("self") else f"They made it {w}.", "cn": f"是{cn}完成的。"},
            {"en": f"Be kind to {w}.", "cn": f"对{cn}好一点。"},
        ]
    if w in {"hers", "ours", "yours"}:
        return [
            {"en": f"This bag is {w}.", "cn": f"这个包是{cn}的。"},
            {"en": f"Is that book {w}?", "cn": f"那本书是{cn}的吗？"},
            {"en": f"These toys are {w}.", "cn": f"这些玩具是{cn}的。"},
        ]
    if w in {"someone", "somebody", "anyone", "anybody", "everyone", "everybody", "something", "anything", "everything", "some"}:
        return [
            {"en": f"{w.capitalize()} is here.", "cn": f"{cn}在这里。"},
            {"en": f"I need {w}.", "cn": f"我需要{cn}。"},
            {"en": f"Can {w} help?", "cn": f"{cn}能帮忙吗？"},
        ]
    PREP_CUSTOM = {
        "about": [
            {"en": "This book is about animals.", "cn": "这本书是关于动物的。"},
            {"en": "We talk about school.", "cn": "我们谈论学校。"},
            {"en": "I arrive at about three.", "cn": "我大约三点到。"},
        ],
        "after": [
            {"en": "We play after lunch.", "cn": "我们午饭后玩耍。"},
            {"en": "Wash hands after school.", "cn": "放学后洗手。"},
            {"en": "Come after me.", "cn": "跟在我后面。"},
        ],
        "before": [
            {"en": "Wash hands before dinner.", "cn": "吃饭前洗手。"},
            {"en": "Stand before the class.", "cn": "站在全班前面。"},
            {"en": "I finish before seven.", "cn": "我七点前完成。"},
        ],
        "between": [
            {"en": "Sit between Mum and Dad.", "cn": "坐在妈妈和爸爸中间。"},
            {"en": "The park is between two shops.", "cn": "公园在两家商店之间。"},
            {"en": "Choose between red and blue.", "cn": "在红色和蓝色之间选。"},
        ],
        "without": [
            {"en": "Do not go without me.", "cn": "不要丢下我自己去。"},
            {"en": "I drink tea without sugar.", "cn": "我喝茶不加糖。"},
            {"en": "Can you draw without a ruler?", "cn": "你能不用尺子画画吗？"},
        ],
        "into": [
            {"en": "Put the toys into the box.", "cn": "把玩具放进盒子里。"},
            {"en": "We walk into the room.", "cn": "我们走进房间。"},
            {"en": "Pour milk into the cup.", "cn": "把牛奶倒进杯子。"},
        ],
        "under": [
            {"en": "The cat is under the table.", "cn": "猫在桌子下面。"},
            {"en": "Look under your bed.", "cn": "看看床底下。"},
            {"en": "We sit under a tree.", "cn": "我们坐在树下。"},
        ],
        "during": [
            {"en": "Be quiet during class.", "cn": "上课时请安静。"},
            {"en": "I sleep during the night.", "cn": "我在夜里睡觉。"},
            {"en": "We play during break.", "cn": "我们课间玩耍。"},
        ],
    }
    if w in PREP_CUSTOM:
        return [dict(x) for x in PREP_CUSTOM[w]]
    if w in PREPS:
        return [
            {"en": f"The ball is {w} the box.", "cn": f"球在盒子{cn}。"},
            {"en": f"We walk {w} the park.", "cn": f"我们走过公园（{w}）。"},
            {"en": f"Put it {w} your bag.", "cn": f"把它放到包里（用到 {w}）。"},
        ]
    if w in {"although", "unless", "whether", "nor", "while", "since"}:
        return [
            {"en": f"I smile {w} I am tired.", "cn": f"即使累了，我仍微笑。" if w == "although" else f"我会用“{cn}”造句。"},
            {"en": f"Tell me {w} you are ready.", "cn": f"告诉我你是否准备好了。" if w == "whether" else f"句子里有“{w}”。"},
            {"en": f"We wait {w} it stops.", "cn": f"我们等到它停下来。" if w in {"until", "till", "unless"} else f"请读出单词 {w}。"},
        ]
    if w in {"shall", "ought"}:
        return [
            {"en": f"We {w} be kind.", "cn": f"我们{cn}友善。"},
            {"en": f"You {w} try again.", "cn": f"你{cn}再试一次。"},
            {"en": f"I {w} help you.", "cn": f"我{cn}帮助你。"},
        ]
    if w in {"whom", "whose", "whatever", "whenever"}:
        return [
            {"en": f"{w.capitalize()} is this bag?", "cn": f"这是{cn}的包？" if w == "whose" else f"这是关于“{cn}”的问句。"},
            {"en": f"I know {w} you mean.", "cn": f"我明白你指的{cn}。"},
            {"en": f"Say {w} you like.", "cn": f"说你喜欢的{cn}。"},
        ]
    return [
        {"en": f"I can say \"{w}\".", "cn": f"我会说“{w}”（{cn}）。"},
        {"en": f"This sentence has \"{w}\".", "cn": f"这句话里有“{w}”。"},
        {"en": f"Please read the word {w}.", "cn": f"请读单词 {w}。"},
    ]


def article(word: str) -> str:
    w = word.strip().lower()
    if " " in w:
        first = w.split()[0]
        return "an" if first[:1] in VOWELS else "a"
    return "an" if w[:1] in VOWELS else "a"


def load_kinds() -> dict[str, str]:
    if KIND_PATH.is_file():
        return {k.lower(): v for k, v in json.loads(KIND_PATH.read_text(encoding="utf-8")).items()}
    return {}


def guess_kind(word: str, meaning_cn: str, kinds: dict[str, str]) -> str:
    w = word.lower().strip()
    if w in CUSTOM:
        return "custom"
    tagged = kinds.get(w)
    if tagged in {"verb", "adj", "adv", "noun", "func"}:
        return tagged
    if meaning_cn.endswith("的"):
        return "adj"
    if w.endswith("ly") and len(w) > 4:
        return "adv"
    return "noun"


def short_sense(meaning_cn: str, word: str) -> str:
    cn = (meaning_cn or word).strip()
    cn = cn.split("；")[0].split(";")[0].split("，")[0].split(",")[0].strip()
    return cn or word


def examples_for(word: str, meaning_cn: str, kinds: dict[str, str]) -> list[dict[str, str]]:
    w = word.lower().strip()
    if w in CUSTOM:
        return [dict(x) for x in CUSTOM[w]]

    cn = short_sense(meaning_cn, w)
    kind = guess_kind(w, cn, kinds)
    art = article(w)

    if kind == "verb":
        return [
            {"en": f"I {w} every day.", "cn": f"我每天都在{cn}。"},
            {"en": f"Can you {w}?", "cn": f"你会{cn}吗？"},
            {"en": f"We {w} together.", "cn": f"我们一起{cn}。"},
        ]
    if kind == "adj":
        return [
            {"en": f"It is {w}.", "cn": f"它很{cn.rstrip('的')}。"},
            {"en": f"You are so {w}.", "cn": f"你真{cn.rstrip('的')}。"},
            {"en": f"What a {w} day!", "cn": f"多么{cn.rstrip('的')}的一天啊！"},
        ]
    if kind == "adv":
        return [
            {"en": f"Please speak {w}.", "cn": f"请{cn}说。"},
            {"en": f"She runs {w}.", "cn": f"她跑得{cn}。"},
            {"en": f"I can do it {w}.", "cn": f"我可以{cn}做。"},
        ]
    if kind == "func":
        return func_examples(w, cn)

    # noun / phrase default
    return [
        {"en": f"I see {art} {w}.", "cn": f"我看见一个{cn}。"},
        {"en": f"This is my {w}.", "cn": f"这是我的{cn}。"},
        {"en": f"I like {w}.", "cn": f"我喜欢{cn}。"},
    ]


def main() -> int:
    """Delegate to sense-aware regenerator when present."""
    regen = Path(__file__).resolve().parent / "regen_examples_senses.py"
    if regen.is_file():
        import runpy
        import sys

        sys.argv = [str(regen)] + sys.argv[1:]
        runpy.run_path(str(regen), run_name="__main__")
        return 0

    parser = argparse.ArgumentParser()
    parser.add_argument("--force", action="store_true")
    args = parser.parse_args()

    data = json.loads(OUT_PATH.read_text(encoding="utf-8"))
    words = data.get("words") or {}
    kinds = load_kinds()
    filled = skipped = 0
    for word, entry in words.items():
        if not args.force and len(entry.get("examples") or []) >= 3:
            skipped += 1
            continue
        cn = entry.get("meaningCn") or word
        ex = examples_for(word, cn, kinds)
        if len(ex) != 3:
            raise RuntimeError(f"need 3 examples for {word}, got {len(ex)}")
        for item in ex:
            if not item.get("en") or not item.get("cn"):
                raise RuntimeError(f"empty example for {word}: {item}")
            if word.lower() not in item["en"].lower() and word.lower() not in CUSTOM:
                raise RuntimeError(f"target word missing in example for {word}: {item['en']}")
        entry["examples"] = ex
        filled += 1

    data["source"]["examples"] = (
        "local child-safe templates + curated function-word set "
        "(upgrade later via generate_vocab_enrichment.py --examples)"
    )
    text = json.dumps(data, ensure_ascii=False, indent=2) + "\n"
    OUT_PATH.write_text(text, encoding="utf-8")
    public_copy = ROOT / "frontend" / "public" / "data" / "vocabulary-enrichment.json"
    public_copy.parent.mkdir(parents=True, exist_ok=True)
    public_copy.write_text(text, encoding="utf-8")
    complete = sum(1 for e in words.values() if len(e.get("examples") or []) >= 3)
    print(f"filled={filled} skipped={skipped} complete={complete}/{len(words)}")
    print(f"wrote {OUT_PATH}")
    print(f"wrote {public_copy}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
