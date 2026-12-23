#!/usr/bin/env python3
"""Emit done_024.json … done_031.json from embedded example data."""
from __future__ import annotations

import json
import re
from pathlib import Path

HERE = Path(__file__).parent
BANNED = (
    "Please pass the ",
    "Mum bought ",
    "I put the ",
    "I put away ",
    "There is a ",
    "There is an ",
    "Can you find the ",
    "We need a ",
    "We need an ",
    "Look at the little ",
    "We feed the ",
    "We feed ",
    "Mum washed the ",
    "Please share the ",
    "The book is on the ",
    "Wash your ",
    "Touch your ",
    "Tell me about ",
    "Look at the ",
    "We buy a ",
    " on the table",
)


def wc(s: str) -> int:
    return len(s.split())


def validate(word: str, examples: list[tuple[str, str, str]]) -> None:
    w = word.lower()
    for en, cn, sense in examples:
        if w not in en.lower():
            raise ValueError(f"{word}: missing target in {en!r}")
        if wc(en) > 12:
            raise ValueError(f"{word}: >12 words: {en!r}")
        if not cn.strip():
            raise ValueError(f"{word}: empty cn")
        for b in BANNED:
            if b in en or en.startswith(b.strip()):
                raise ValueError(f"{word}: banned {en!r}")
        low = en.lower()
        for pat in (
            "the {} is sweet",
            "i eat a {}",
            "my {} is kind",
            "i love my {}",
            "this is my {}",
            "the {} is cute",
            "a {} can run fast",
            "i see the {}",
            "looks beautiful",
        ):
            if pat.format(w) in low or pat.format(w.replace(" ", "")) in low:
                raise ValueError(f"{word}: skeleton {en!r}")


def pack(batch: dict[str, list[tuple[str, str, str]]]) -> dict:
    out = {}
    for word, ex in batch.items():
        validate(word, ex)
        out[word] = {"examples": [{"en": e, "cn": c, "sense": s} for e, c, s in ex]}
    return out


# fmt: off
B024 = {
"nervous": [
("Your brain is part of the nervous system.", "大脑是神经系统的一部分。", "神经的"),
("Signals travel through nervous paths quickly.", "信号沿神经通路快速传递。", "神经的"),
("The nurse drew a simple nervous chart.", "护士画了一张简单的神经图。", "神经的"),
],
"choose": [
("You may choose any crayon you like.", "你可以选喜欢的蜡笔。", "选择， 挑选"),
("We choose games after homework time.", "做完作业后我们选游戏。", "选择， 挑选"),
("It is hard to choose one topping.", "很难只选一种配料。", "选择， 挑选"),
],
"themselves": [
("They dressed themselves before school today.", "他们今天上学前自己穿好衣服。", "他们自己"),
("The twins helped themselves to fruit.", "双胞胎自己拿了水果。", "他们自己"),
("Kids built the tower themselves.", "孩子们自己搭了塔。", "他们自己"),
],
"decide": [
("Let us decide which film to watch.", "我们来决定看哪部电影。", "决定"),
("She could not decide between two books.", "她两本书里难做决定。", "决定"),
("We decide by raising our hands.", "我们举手来做决定。", "决定"),
],
"press": [
("Press the red button to start.", "按红色按钮开始。", "压， 按， 挤"),
("Press gently on the soap pump.", "轻按皂液泵。", "压， 按， 挤"),
("Do not press too hard on clay.", "别在粘土上按太用力。", "压， 按， 挤"),
],
"bother": [
("Loud taps bother people who read.", "大声敲桌会打扰看书的人。", "打扰，麻烦"),
("Does the fly bother you at lunch?", "苍蝇会不会打扰你吃午饭？", "打扰，麻烦"),
("I did not mean to bother you.", "我不是故意打扰你。", "打扰，麻烦"),
],
"blame": [
("Do not blame your friend for accidents.", "别把意外怪朋友。", "责备"),
("She took the blame and said sorry.", "她承担责任并道歉。", "责备"),
("Blame the wind, not the cat.", "怪风吧，别怪猫。", "责备"),
],
"type": [
("Dad can type emails very fast.", "爸爸打字发邮件很快。", "打字"),
("I learn to type my own name.", "我学打自己的名字。", "打字"),
("Each finger helps you type letters.", "每根手指帮你打字。", "打字"),
],
"heaven": [
("Stars shine bright like heaven above.", "星星像天上一样亮。", "天堂"),
("The tale spoke of heaven and peace.", "故事讲到天堂与和平。", "天堂"),
("Clouds looked like gates to heaven.", "云像通往天堂的门。", "天堂"),
],
"paris": [
("Paris has a tall iron tower.", "巴黎有座很高的铁塔。", "巴黎"),
("We saw Paris on the travel map.", "我们在旅行地图上找到巴黎。", "巴黎"),
("Art museums fill the city of Paris.", "巴黎城里有很多美术馆。", "巴黎"),
],
"race": [
("The class held a short foot race.", "班里举行了短跑比赛。", "赛跑"),
("Who will win the sack race today?", "今天谁会赢布袋赛跑？", "赛跑"),
("Dad and I race to the gate.", "爸爸和我跑到大门。", "赛跑"),
],
"risk": [
("Ice makes steps a big risk.", "结冰的台阶很危险。", "风险"),
("Wear a helmet to cut the risk.", "戴头盔能降低风险。", "风险"),
("Skipping rope alone adds some risk.", "独自跳绳有些风险。", "风险"),
],
"action": [
("Quick action stopped the small leak.", "迅速行动止住了小漏。", "行动"),
("The hero took action at once.", "英雄立刻采取了行动。", "行动"),
("Every action has a result.", "每个行动都有结果。", "行动"),
],
"learned": [
("The learned guide knew many facts.", "博学的向导知道很多事实。", "博学的"),
("A learned owl read facts aloud.", "博学的猫头鹰朗读事实。", "博学的"),
("She is learned about ocean life.", "她对海洋生物很博学。", "博学的"),
],
"price": [
("The price tag shows five dollars.", "价签上写着五美元。", "价格"),
("Check the price before you pay.", "付款前先看清价格。", "价格"),
("The sale cut the price in half.", "促销把价格减半。", "价格"),
],
"otherwise": [
("Hurry, otherwise we miss the bus.", "快点，否则赶不上公交。", "否则"),
("Wear a coat; otherwise you shiver.", "穿外套，否则会发抖。", "否则"),
("Practice daily; otherwise skills fade.", "每天练，否则技能退步。", "否则"),
],
"fit": [
("Does this lid fit the jar?", "这盖子能盖紧罐子吗？", "安装"),
("These shoes still fit my feet.", "这双鞋还合脚。", "安装"),
("Workers fit new lights in hall.", "工人给大厅装新灯。", "安装"),
],
"notice": [
("A notice hung on the school door.", "校门口贴着一张通知。", "通知，布告"),
("Read the notice about the trip.", "读一读出游通知。", "通知，布告"),
("The bright notice says stay quiet.", "亮通知上写着保持安静。", "通知，布告"),
],
"awesome": [
("Your drawing looks truly awesome today!", "你今天的画真棒！", "令人敬畏的"),
("The fireworks show was awesome tonight.", "今晚烟花表演太震撼了。", "令人敬畏的"),
("What an awesome trick on skates!", "轮滑上这招太厉害了！", "令人敬畏的"),
],
"director": [
("The director planned each scene carefully.", "导演仔细规划每个场景。", "主任，主管"),
("Our play director counts the beats.", "我们的剧导演数拍子。", "主任，主管"),
("The camp director rang the bell.", "营地主管敲了铃。", "主任，主管"),
],
"guard": [
("A guard watches the museum door.", "警卫看着博物馆门。", "守卫"),
("The guard dog stays by the gate.", "看门狗守在门口。", "守卫"),
("Night guard keeps the shop safe.", "夜班守卫保店安全。", "守卫"),
],
"begin": [
("Class will begin at eight sharp.", "八点整开始上课。", "开始"),
("Let us begin with a song.", "我们先从一首歌开始。", "开始"),
("Rain may begin after lunch today.", "今天午饭后可能下雨。", "开始"),
],
"spot": [
("We picked a shady spot for lunch.", "我们选了阴凉处吃午饭。", "地点， 处所"),
("A red spot marked the trail turn.", "红点标出小路转弯处。", "地点， 处所"),
("Find a dry spot on the grass.", "在草地上找块干地方。", "地点， 处所"),
],
"innocent": [
("The puppy gave an innocent little whine.", "小狗无辜地轻轻哼。", "无辜的"),
("She wore an innocent smile after mud.", "玩泥后她笑得天真。", "无辜的"),
("Tell the innocent truth about break.", "把休息时的实情说实话。", "无辜的"),
],
"herself": [
("Emma tied her shoes herself.", "埃玛自己系鞋带。", "她自己"),
("She made the card herself.", "贺卡是她自己做的。", "她自己"),
("Grandma poured tea herself today.", "奶奶今天自己倒茶。", "她自己"),
],
"london": [
("London sits beside the River Thames.", "伦敦在泰晤士河旁。", "伦敦"),
("Buses are red all over London.", "伦敦到处都有红色公交。", "伦敦"),
("We mailed postcards from London.", "我们从伦敦寄了明信片。", "伦敦"),
],
"enemy": [
("In the story, the knight faced an enemy.", "故事里骑士遇到了敌人。", "敌人，仇敌"),
("Do not treat a classmate like an enemy.", "别把同学当仇敌。", "敌人，仇敌"),
("Peace beat the old tale enemy.", "和平战胜了故事里的敌人。", "敌人，仇敌"),
],
"battle": [
("The history book showed a big battle.", "历史书讲了一场大战役。", "战役"),
("Chess can feel like a quiet battle.", "下棋像一场安静的较量。", "战役"),
("They won the water balloon battle.", "他们赢了水气球大战。", "战役"),
],
"ourselves": [
("We built the fort ourselves.", "堡垒是我们自己搭的。", "我们自己"),
("We kept ourselves dry under umbrellas.", "我们在伞下保持干爽。", "我们自己"),
("Let us serve ourselves some salad.", "我们自己盛点沙拉吧。", "我们自己"),
],
"allow": [
("Rules allow bikes on this path.", "规定允许这条小路骑车。", "允许"),
("Does your school allow hat day?", "你们学校允许帽子日吗？", "允许"),
("Parents allow extra play after chores.", "做完家务父母允许多玩会儿。", "允许"),
],
"nine": [
("Nine ducks swam across the pond.", "九只鸭子游过池塘。", "九"),
("She turns nine at her party.", "派对上她满九岁。", "九"),
("Nine stars sit on the homework chart.", "作业表上有九颗星。", "九"),
],
"gay": [
("They wore gay ribbons for the fair.", "他们为集市系了鲜艳丝带。", "快乐的"),
("A gay tune made us clap.", "欢快的曲子让我们拍手。", "快乐的"),
("Spring brings gay colors to hills.", "春天给山丘添亮色。", "快乐的"),
],
"department": [
("Shoes are sold in that department.", "那个部门卖鞋。", "部， 局， 处， 科"),
("Which department handles lost items here?", "这里哪个部门管失物？", "部， 局， 处， 科"),
("The toy department opens at ten.", "玩具部十点开门。", "部， 局， 处， 科"),
],
"guilty": [
("The guilty pup hid behind couch.", "做错的小狗躲沙发后。", "有罪的"),
("He felt guilty after breaking vase.", "打碎花瓶后他很内疚。", "有罪的"),
("The jury said not guilty.", "陪审团裁定无罪。", "有罪的"),
],
"apart": [
("Keep fragile toys apart in boxes.", "易碎玩具分盒放。", "相距"),
("The twins sit apart during tests.", "考试时双胞胎分开坐。", "相距"),
("Pull the pages gently apart.", "轻轻把书页分开。", "相距"),
],
"duty": [
("It is your duty to lock up.", "锁门是你的责任。", "责任"),
("Guard duty starts at six tonight.", "今晚六点开始值班。", "责任"),
("Recycling is our class duty.", "回收是我们班的职责。", "责任"),
],
"suit": [
("Dad wore a blue suit today.", "爸爸今天穿蓝色西装。", "一套衣服"),
("The space suit keeps air inside.", "宇航服把空气留在里面。", "一套衣服"),
("Which suit fits best for prom?", "哪套礼服最适合舞会？", "一套衣服"),
],
"bell": [
("The school bell rings at three.", "校铃三点响。", "铃，钟"),
("A small bell tinkled on door.", "门上小铃叮当作响。", "铃，钟"),
("Ring the bell if you need help.", "需要帮助就按铃。", "铃，钟"),
],
"west": [
("The sun sets in the west.", "太阳在西边落下。", "西"),
("West wind blew leaves down street.", "西风把叶子吹满街。", "西"),
("Our trip heads west toward coast.", "我们的旅行向西去海岸。", "西"),
],
"hero": [
("The firefighter became a local hero.", "消防员成了当地英雄。", "英雄， 勇士"),
("Every story needs a brave hero.", "每个故事都需要勇士。", "英雄， 勇士"),
("She played the hero in drama.", "她在戏剧里演英雄。", "英雄， 勇士"),
],
}

B025 = {
"destroy": [
("Storms can destroy weak fences.", "风暴能摧毁不牢的篱笆。", "破坏， 毁灭"),
("Fire may destroy old dry wood.", "火可能烧毁干枯旧木。", "破坏， 毁灭"),
("Do not destroy nests in trees.", "别破坏树上的鸟巢。", "破坏， 毁灭"),
],
"stage": [
("Actors wait behind the stage curtain.", "演员在舞台幕布后等待。", "舞台， 后台"),
("Our class built a small stage.", "我们班搭了一个小舞台。", "舞台， 后台"),
("Lights brightened the empty stage.", "灯光照亮空荡的舞台。", "舞台， 后台"),
],
"bunch": [
("A bunch of keys jingled in pocket.", "一串钥匙在口袋里响。", "群"),
("She picked a bunch of daisies.", "她采了一束雏菊。", "群"),
("A bunch of kids ran outside.", "一群孩子跑到外面。", "群"),
],
"low": [
("The shelf is too low for me.", "架子对我来说太低。", "低的，浅的"),
("Clouds hung low before the rain.", "雨前云压得很低。", "低的，浅的"),
("Speak in a low voice inside.", "在里面请低声说话。", "低的，浅的"),
],
"admit": [
("I must admit I forgot homework.", "我得承认忘了作业。", "承认"),
("Will you admit you were wrong?", "你会承认你错了吗？", "承认"),
("The club will admit new members.", "俱乐部将接纳新成员。", "承认"),
],
"witness": [
("One witness saw the green car.", "一位证人看见绿车。", "证人"),
("The witness told the judge facts.", "证人向法官陈述事实。", "证人"),
("A neighbor became a helpful witness.", "邻居成了有用的证人。", "证人"),
],
"upstairs": [
("Grandpa sleeps upstairs every night.", "爷爷每晚在楼上睡。", "在楼上，向楼上"),
("Carry these boxes upstairs carefully.", "小心把这些箱子搬上楼。", "在楼上，向楼上"),
("Noise came from upstairs again.", "楼上又传来响声。", "在楼上，向楼上"),
],
"kick": [
("Do not kick the classroom door.", "别踢教室门。", "踢"),
("She can kick the ball far.", "她能把球踢很远。", "踢"),
("A gentle kick moved the puck.", "轻轻一踢动了冰球。", "踢"),
],
"twice": [
("Brush your teeth twice daily.", "每天刷两次牙。", "两次"),
("I checked my bag twice today.", "今天我查了两次书包。", "两次"),
("The bell rang twice at noon.", "中午铃响了两遍。", "两次"),
],
"cross": [
("Draw a cross on the map spot.", "在地图点上画十字。", "交叉，十字"),
("Red lines cross on the flag.", "红旗上红线交叉。", "交叉，十字"),
("We cross the bridge after school.", "放学后我们过桥。", "交叉，十字"),
],
"indeed": [
("It is indeed a long walk.", "这的确是一段远路。", "的确"),
("She indeed finished the puzzle first.", "她确实第一个拼完拼图。", "的确"),
("That was indeed a kind gift.", "那确实是一份好礼物。", "的确"),
],
"gas": [
("Helium is a light gas.", "氦气是一种轻气体。", "气体"),
("The stove uses gas to cook.", "炉子用气体做饭。", "气体"),
("Scientists measured gas in the tube.", "科学家测量管里气体。", "气体"),
],
"energy": [
("Food gives you energy to run.", "食物给你跑步的能量。", "能量"),
("Solar panels store clean energy.", "太阳能板储存清洁能源。", "能量"),
("Rest saves energy for tomorrow.", "休息为明天存能量。", "能量"),
],
"pregnant": [
("The cat is pregnant with kittens.", "猫怀孕了，要有小猫。", "怀孕的"),
("A pregnant whale swims slowly.", "怀孕的鲸鱼游得慢。", "怀孕的"),
("The vet said the dog is pregnant.", "兽医说狗怀孕了。", "怀孕的"),
],
"waste": [
("Do not waste water while brushing.", "刷牙别浪费水。", "浪费"),
("Left food is a sad waste.", "剩饭是可惜的浪费。", "浪费"),
("Turn off lights to waste less.", "关灯少浪费电。", "浪费"),
],
"favorite": [
("Blue is my favorite crayon color.", "蓝色是我最爱的蜡笔色。", "特别喜爱的"),
("What is your favorite winter sport?", "你最喜欢的冬季运动是什么？", "特别喜爱的"),
("Her favorite book has dragons.", "她最爱的书里有龙。", "特别喜爱的"),
],
"taste": [
("This soup has a mild taste.", "这汤味道很淡。", "味道"),
("Lemons taste sour but fresh.", "柠檬尝起来酸但清新。", "味道"),
("Try a taste before you add salt.", "加盐前先尝一点。", "味道"),
],
"writing": [
("Neat writing helps teachers read homework.", "工整书写帮老师看作业。", "书写"),
("Practice writing letters every morning.", "每天早上练写字母。", "书写"),
("Her writing won a school prize.", "她的书写得了校奖。", "书写"),
],
"form": [
("Fill out this form with care.", "认真填写这张表格。", "形式，形状"),
("Clouds form funny shapes at dusk.", "黄昏云形成有趣形状。", "形式，形状"),
("Teams form a circle for games.", "队员们围成圈做游戏。", "形式，形状"),
],
"silly": [
("That silly hat made us laugh.", "那顶傻帽子逗笑我们。", "愚蠢的"),
("Do not make silly faces in class.", "上课别做鬼脸。", "愚蠢的"),
("A silly joke broke the silence.", "傻笑话打破了安静。", "愚蠢的"),
],
"mention": [
("Did the letter mention our trip?", "信里提到我们的旅行吗？", "提到，谈到"),
("Do not mention secrets in hall.", "别在走廊说秘密。", "提到，谈到"),
("She forgot to mention the time.", "她忘了提时间。", "提到，谈到"),
],
"build": [
("We build a birdhouse after school.", "放学后我们做鸟屋。", "建筑，建造，盖"),
("Ants build tiny hills in grass.", "蚂蚁在草里建小丘。", "建筑，建造，盖"),
("Teams build bridges from cardboard.", "小组用纸板搭桥。", "建筑，建造，盖"),
],
"throat": [
("Warm tea soothed her sore throat.", "热茶缓解了喉咙痛。", "咽喉， 嗓子"),
("Sing softly to rest your throat.", "轻声唱让嗓子休息。", "咽喉， 嗓子"),
("A tickle hit his throat suddenly.", "他突然喉咙发痒。", "咽喉， 嗓子"),
],
"hole": [
("A tiny hole let light through.", "小孔透进一点光。", "洞， 孔眼"),
("Dig one hole for each seed.", "每颗种子挖一个坑。", "洞， 孔眼"),
("The sock had a hole near toe.", "袜子脚尖有个洞。", "洞， 孔眼"),
],
"track": [
("Trains run on a steel track.", "火车在铁轨上跑。", "轨道"),
("Mud covered the running track.", "泥盖住了跑道。", "轨道"),
("Follow the track through pine woods.", "沿小径穿过松林。", "轨道"),
],
"lock": [
("Turn the key in the lock.", "钥匙在锁里转动。", "锁，锁上"),
("Do not forget to lock gate.", "别忘了锁大门。", "锁，锁上"),
("The old lock needs some oil.", "旧锁需要上点油。", "锁，锁上"),
],
"above": [
("Kites flew high above the field.", "风筝在田野上空飞。", "在⋯⋯上面"),
("Hang the sign above the door.", "把牌子挂在门上方。", "在⋯⋯上面"),
("Stars sparkle above the quiet lake.", "静湖上方星星闪烁。", "在⋯⋯上面"),
],
"breakfast": [
("Oatmeal is warm breakfast today.", "今天早餐是热燕麦。", "早餐"),
("We ate breakfast before the hike.", "徒步前我们吃了早餐。", "早餐"),
("Early breakfast gave us energy.", "早早餐给我们能量。", "早餐"),
],
"engine": [
("The engine hummed as bus started.", "公交启动时引擎嗡嗡响。", "引擎，发动机"),
("Oil keeps the engine running smooth.", "机油让发动机运转顺。", "引擎，发动机"),
("Mechanics checked the small engine.", "师傅检查了小发动机。", "引擎，发动机"),
],
"complete": [
("Your puzzle is almost complete now.", "你的拼图快完成了。", "完整的"),
("A complete set has twelve cards.", "完整一套有十二张卡。", "完整的"),
("Finish one complete lap around track.", "完整跑一圈跑道。", "完整的"),
],
"video": [
("We watched a short science video.", "我们看了一段科学视频。", "视频"),
("Dad saved the birthday video.", "爸爸存了生日视频。", "视频"),
("The video showed how bees dance.", "视频展示蜜蜂如何跳舞。", "视频"),
],
"however": [
("It rained; however, we played inside.", "下雨了，不过我们在室内玩。", "无论如何"),
("She was tired; however, she smiled.", "她累了，但仍微笑。", "无论如何"),
("However hard it is, keep trying.", "不管多难，继续试。", "无论如何"),
],
"pressure": [
("Do not pressure friends to cheat.", "别逼朋友作弊。", "对…施加压力"),
("Air pressure changed before the storm.", "暴风雨前气压变了。", "对…施加压力"),
("Deep water adds pressure on ears.", "深水给耳朵加压。", "对…施加压力"),
],
"fresh": [
("Fresh bread smells warm and sweet.", "新鲜面包又香又暖。", "新鲜的"),
("We picked fresh herbs from garden.", "我们从花园采新鲜香草。", "新鲜的"),
("Open the window for fresh air.", "开窗换新鲜空气。", "新鲜的"),
],
"study": [
("Dad reads maps in his study.", "爸爸在书房看地图。", "书房"),
("Quiet rules apply in the study.", "书房里要保持安静。", "书房"),
("Her study has shelves of books.", "她的书房满墙书架。", "书房"),
],
"burn": [
("Candles burn with a soft glow.", "蜡烛燃烧发出柔光。", "燃烧， 点燃"),
("Do not burn paper near curtains.", "别在窗帘旁烧纸。", "燃烧， 点燃"),
("Logs burn slowly in the stove.", "木柴在炉里慢慢燃。", "燃烧， 点燃"),
],
"reading": [
("Night reading needs a small lamp.", "夜间阅读需要小台灯。", "阅读，朗读"),
("Our reading club meets on Fridays.", "读书俱乐部周五聚。", "阅读，朗读"),
("Silent reading filled the library.", "图书馆里静悄悄阅读。", "阅读，朗读"),
],
"crowd": [
("A crowd gathered for the parade.", "人群聚来看游行。", "聚集， 群集"),
("Stay close in a busy crowd.", "人多时要待在一起。", "聚集， 群集"),
("The crowd cheered for the band.", "人群为乐队欢呼。", "聚集， 群集"),
],
"treat": [
("Treat others the way you like.", "用你喜欢的方式待人。", "对待，处理"),
("Ice cream is a rare treat.", "冰淇淋是难得的款待。", "对待，处理"),
("Vets treat sick pets with care.", "兽医细心治疗病宠。", "对待，处理"),
],
"roll": [
("Roll the dough into a ball.", "把面团滚成球。", "滚动"),
("Wheels roll faster downhill.", "轮子下坡滚更快。", "滚动"),
("Clouds roll in before rain.", "雨前云滚滚而来。", "滚动"),
],
}

B026 = {
"double": [
("Tap double portions of brown sugar.", "加双倍红糖。", "两倍"),
("She ordered a double scoop cone.", "她要双球冰淇淋。", "两倍"),
("Double check locks before you leave.", "离开前再检查锁。", "两倍"),
],
"spirit": [
("Team spirit helped us win today.", "团队精神帮我们赢了。", "精神"),
("Holiday spirit filled the whole hall.", "节日气氛充满大厅。", "精神"),
("Keep a brave spirit during tests.", "考试时要勇敢。", "精神"),
],
"danger": [
("Red flags warn of cliff danger.", "红旗警示悬崖危险。", "危险"),
("Stay back from river danger signs.", "远离河流危险标志。", "危险"),
("Lightning brings danger during storms.", "雷暴时闪电很危险。", "危险"),
],
"cost": [
("The ticket cost ten dollars each.", "票每张十美元。", "费用"),
("Ask about the cost before buying.", "买前先问价格。", "费用"),
("Fuel cost rose this winter.", "今年冬天燃料费涨了。", "费用"),
],
"empty": [
("The box felt light and empty.", "箱子又轻又空。", "空的"),
("Pour out empty bottles for recycling.", "空瓶倒出来回收。", "空的"),
("The hall was empty after school.", "放学后大厅空荡荡。", "空的"),
],
"level": [
("Water reached a high level fast.", "水位很快涨得很高。", "水平"),
("Keep the bubble level while building.", "搭建时保持气泡水平。", "水平"),
("Her reading level grew this year.", "她今年阅读水平提高了。", "水平"),
],
"memory": [
("Photos keep a happy memory alive.", "照片留住美好记忆。", "记忆，记忆力"),
("My memory of camp stays bright.", "我对营地的记忆很亮。", "记忆，记忆力"),
("Games can boost your memory skills.", "游戏能提升记忆力。", "记忆，记忆力"),
],
"itself": [
("The door closed by itself suddenly.", "门突然自己关上了。", "它自己"),
("The toy robot moves by itself.", "玩具机器人自己动。", "它自己"),
("Nature itself painted the sunset sky.", "大自然自己画了晚霞。", "它自己"),
],
"interest": [
("Space is her biggest interest.", "太空是她最大兴趣。", "兴趣，爱好"),
("The talk held our interest for hours.", "讲座让我们兴趣盎然。", "兴趣，爱好"),
("Try a new interest each term.", "每学期试一个新爱好。", "兴趣，爱好"),
],
"following": [
("Read the following page with me.", "跟我读下一页。", "下面的"),
("Answer the following three questions.", "回答下面三个问题。", "下面的"),
("The following day brought clear skies.", "接下来一天晴空万里。", "下面的"),
],
"ray": [
("A ray of sun warmed bench.", "一缕阳光晒暖长椅。", "光辉， 光线"),
("Moon ray lit the quiet path.", "月光照亮安静小路。", "光辉， 光线"),
("Each ray passed through colored glass.", "每道光穿过彩色玻璃。", "光辉， 光线"),
],
"band": [
("The school band played at lunch.", "校乐队午餐时演奏。", "乐队"),
("A rubber band snapped on desk.", "橡皮筋在桌上弹开。", "乐队"),
("Join the band if you play flute.", "会吹笛就加入乐队。", "乐队"),
],
"flight": [
("Our flight leaves at six tomorrow.", "我们的航班明早六点起飞。", "航班， 班机"),
("Birds begin flight at dawn.", "鸟儿黎明开始飞翔。", "航班， 班机"),
("Check the flight board for delays.", "看航班屏有没有延误。", "航班， 班机"),
],
"nature": [
("We study plants in nature class.", "自然课我们学植物。", "自然界"),
("Respect nature on every hike.", "每次徒步都要爱护自然。", "自然界"),
("Nature trails wind through the park.", "自然小径蜿蜒过公园。", "自然界"),
],
"raise": [
("Farmers raise chickens near town.", "农民在城边养鸡。", "提高"),
("Help raise money for the library.", "帮忙为图书馆筹款。", "提高"),
("Raise your hand to ask questions.", "举手提问。", "提高"),
],
"pop": [
("Lids pop off when jars overheat.", "罐子过热盖子会蹦开。", "突然地从〔某物〕中出来，蹦出，离开，脱落"),
("Champagne corks pop with a bang.", "香槟塞砰地弹出。", "突然地从〔某物〕中出来，蹦出，离开，脱落"),
("Bubbles pop on the soda surface.", "苏打水面上泡泡破开。", "突然地从〔某物〕中出来，蹦出，离开，脱落"),
],
"neck": [
("Wear a scarf around your neck.", "脖子上围条围巾。", "脖子"),
("The giraffe has a long neck.", "长颈鹿脖子很长。", "脖子"),
("Stretch your neck after reading.", "看书后转转脖子。", "脖子"),
],
"suspect": [
("Police spoke with one suspect.", "警察和一个嫌疑犯谈了。", "嫌疑犯"),
("The suspect left a muddy footprint.", "嫌疑犯留下泥脚印。", "嫌疑犯"),
("No suspect matched the short description.", "没有嫌疑犯符合简述。", "嫌疑犯"),
],
"warm": [
("The blanket feels warm tonight.", "今晚毯子很暖和。", "温暖的"),
("Warm soup helped my cold hands.", "热汤暖了我冰手。", "温暖的"),
("Spring air grew warm and soft.", "春天气温变得温暖。", "温暖的"),
],
"extra": [
("Add extra time for slow readers.", "给读得慢的同学加时。", "特别地"),
("She packed an extra sandwich today.", "她今天多带了三明治。", "特别地"),
("Pay extra attention near the curb.", "路边要特别留心。", "特别地"),
],
"heavy": [
("The heavy bag tired my shoulders.", "沉包让肩膀酸。", "沉重的"),
("Rain brought heavy clouds all day.", "雨带来整天厚云。", "沉重的"),
("Lift with legs, not heavy back.", "用腿抬，别用腰硬扛。", "沉重的"),
],
"mommy": [
("Mommy read three stories tonight.", "妈妈今晚读了三个故事。", "妈咪"),
("Call for mommy if you feel scared.", "害怕就叫妈咪。", "妈咪"),
("Mommy packed fruit in my lunch.", "妈咪在我午餐里装了水果。", "妈咪"),
],
"wild": [
("Wild rabbits hid in tall grass.", "野兔躲在长草里。", "野生的， 未驯化的"),
("Do not feed wild ducks bread.", "别喂野鸭面包。", "野生的， 未驯化的"),
("Wild flowers bloom by the trail.", "野花开在小路边。", "野生的， 未驯化的"),
],
"ridiculous": [
("That ridiculous wig made us giggle.", "那顶荒唐假发逗笑我们。", "可笑的"),
("Wearing socks on hands looks ridiculous.", "手上套袜子看起来很可笑。", "可笑的"),
("A ridiculous rumor spread in class.", "班里传了荒唐谣言。", "可笑的"),
],
"simply": [
("Simply add milk and stir slowly.", "只需加奶慢慢搅。", "简单地"),
("She simply nodded and walked away.", "她只是点头走开了。", "简单地"),
("Simply follow the painted arrows.", "跟着箭头走就行。", "简单地"),
],
"animal": [
("Each animal needs food and water.", "每种动物都要吃喝。", "动物"),
("The zoo animal napped in shade.", "动物园动物在阴凉处打盹。", "动物"),
("Draw one animal from your hike.", "画一只徒步时看到的动物。", "动物"),
],
"shooting": [
("Star shooting games need steady hands.", "投篮游戏需要手稳。", "射击"),
("The comet looked like a shooting streak.", "彗星像一道划过天际的光。", "射击"),
("Practice shooting baskets after warm-up.", "热身后练投篮。", "射击"),
],
"camp": [
("We camp near the lake in summer.", "夏天我们在湖边露营。", "野营"),
("Camp rules say quiet after nine.", "营地规定九点后安静。", "野营"),
("Our camp cabin has bunk beds.", "营房里有双层床。", "野营"),
],
"medical": [
("The medical kit holds clean bandages.", "医疗包里有干净绷带。", "医学的"),
("Nurses wear medical masks in clinic.", "诊所里护士戴医用口罩。", "医学的"),
("Call for medical help if dizzy.", "头晕就寻求医疗帮助。", "医学的"),
],
"shame": [
("It is no shame to ask help.", "求助并不可耻。", "羞耻，羞愧"),
("She blushed with shame after teasing.", "取笑别人后她羞愧脸红。", "羞耻，羞愧"),
("Honesty beats hiding in shame.", "诚实胜过羞愧躲藏。", "羞耻，羞愧"),
],
"whom": [
("Whom did you invite to lunch?", "你午饭邀请了谁？", "谁"),
("To whom should I give this?", "这个我该给谁？", "谁"),
("Whom we trust tells the truth.", "我们信任的人说真话。", "谁"),
],
"famous": [
("The famous tower draws many tourists.", "著名塔吸引很多游客。", "著名的"),
("She met a famous author at fair.", "她在集市见到著名作家。", "著名的"),
("This famous song everyone can hum.", "这首名曲大家都会哼。", "著名的"),
],
"asleep": [
("The baby fell asleep during story.", "宝宝听故事时睡着了。", "睡着的"),
("Both cats are asleep on sofa.", "两只猫在沙发上睡着。", "睡着的"),
("Stay quiet while others are asleep.", "别人睡觉时保持安静。", "睡着的"),
],
"beauty": [
("Morning dew showed quiet beauty.", "晨露展现宁静之美。", "美， 美丽"),
("The beauty of math is patterns.", "数学之美在于规律。", "美， 美丽"),
("Kindness adds beauty to small acts.", "善意让小事更美。", "美， 美丽"),
],
"driver": [
("The bus driver waved us aboard.", "公交司机招手让我们上车。", "司机"),
("A careful driver stops at crosswalks.", "谨慎司机会在斑马线停。", "司机"),
("The taxi driver knew a shortcut.", "出租车司机知道捷径。", "司机"),
],
"awful": [
("The awful smell came from drains.", "难闻气味从下水道来。", "极坏的"),
("We had awful luck with rain.", "我们雨天真倒霉。", "极坏的"),
("That awful noise stopped at last.", "那讨厌噪音终于停了。", "极坏的"),
],
"large": [
("A large whale surfaced near boat.", "大鲸在船边浮出水面。", "大的"),
("We need one large box for toys.", "我们需要一个大箱装玩具。", "大的"),
("Large steps lead to the library.", "大台阶通向图书馆。", "大的"),
],
"local": [
("The local bakery opens at six.", "本地面包店六点开门。", "地方性的，本地的"),
("Local birds sing before sunrise.", "本地鸟儿日出前歌唱。", "地方性的，本地的"),
("Ask local guides about safe trails.", "问当地向导哪条路安全。", "地方性的，本地的"),
],
"deserve": [
("You deserve rest after hard work.", "辛苦后你值得休息。", "应受，应得"),
("Good teams deserve loud cheers.", "好队伍值得热烈欢呼。", "应受，应得"),
("Everyone deserves a fair turn.", "每个人都该有公平机会。", "应受，应得"),
],
"stone": [
("Smooth stone skipped across water.", "光滑石子在水面打漂。", "石头"),
("They built a stone wall together.", "他们一起砌石墙。", "石头"),
("A gray stone marked the trail.", "灰色石头标出小路。", "石头"),
],
}

B027 = {
"consider": [
("Consider both sides before you decide.", "决定前要考虑两边。", "考虑， 细想"),
("Teachers consider effort, not just scores.", "老师看努力，不只看分。", "考虑， 细想"),
("Please consider joining the choir.", "请考虑加入合唱团。", "考虑， 细想"),
],
"weekend": [
("Our weekend plan includes a hike.", "周末计划里有徒步。", "周末"),
("Rain changed our sunny weekend picnic.", "雨改变了周末野餐。", "周末"),
("Sleep late on a quiet weekend.", "安静周末可以睡晚。", "周末"),
],
"lay": [
("Lay the blanket on soft grass.", "把毯子铺在软草上。", "躺下"),
("Hens lay eggs in the coop.", "母鸡在鸡舍里下蛋。", "躺下"),
("Lay cards face down for game.", "把牌面朝下摆好。", "躺下"),
],
"plenty": [
("There is plenty of room inside.", "里面空间很充足。", "丰富，大量"),
("Bring plenty of water on hikes.", "徒步带足水。", "丰富，大量"),
("Plenty of stars shone last night.", "昨晚星星很多。", "丰富，大量"),
],
"willing": [
("She is willing to share markers.", "她愿意分享彩笔。", "乐意的"),
("Are you willing to try tofu?", "你愿意试吃豆腐吗？", "乐意的"),
("Volunteers were willing to stay late.", "志愿者乐意待到很晚。", "乐意的"),
],
"skin": [
("Sunblock protects skin in summer.", "防晒霜保护夏季皮肤。", "皮"),
("Orange skin peels off in strips.", "橙子皮一条一条剥下。", "皮"),
("Dry skin needs lotion after baths.", "浴后干皮肤要涂润肤霜。", "皮"),
],
"excellent": [
("Your spelling is excellent this week.", "你这周拼写很棒。", "卓越的"),
("An excellent meal ended the trip.", "一顿好饭为旅行收尾。", "卓越的"),
("She gave an excellent speech today.", "她今天演讲很出色。", "卓越的"),
],
"faith": [
("Keep faith in your own growth.", "相信自己的成长。", "信仰"),
("Their faith brought comfort after loss.", "信仰在失去后带来安慰。", "信仰"),
("Friendship needs faith and honesty.", "友谊需要信任与诚实。", "信仰"),
],
"beg": [
("Street performers beg for small coins.", "街头艺人乞讨零钱。", "乞讨"),
("Do not beg for extra dessert.", "别讨要额外甜点。", "乞讨"),
("Pups beg with soft sad eyes.", "小狗用可怜眼神讨食。", "乞讨"),
],
"opportunity": [
("Camp gave me opportunity to lead.", "营地给我领导机会。", "机会， 良机"),
("Do not miss this learning opportunity.", "别错过这次学习机会。", "机会， 良机"),
("Each mistake is opportunity to improve.", "每次错误都是改进机会。", "机会， 良机"),
],
"common": [
("Colds are common in cold winters.", "寒冬感冒很常见。", "共同的"),
("We share a common love of chess.", "我们都爱下棋。", "共同的"),
("Common rules keep games fair.", "共同规则让游戏公平。", "共同的"),
],
"bottom": [
("Sand filled the bottom of shoes.", "沙填满了鞋底。", "底部"),
("Scroll to the bottom of page.", "滑到页面底部。", "底部"),
("Fish hid at the pond bottom.", "鱼躲在塘底。", "底部"),
],
"german": [
("German shepherds train as guide dogs.", "德牧可训练成导盲犬。", "德国的"),
("We tried German bread at market.", "我们在市场尝了德国面包。", "德国的"),
("Her German class sings folk songs.", "她的德语课唱民歌。", "德国的"),
],
"justice": [
("Courts seek justice for all people.", "法院为众人寻求公正。", "司法，法律制裁"),
("Justice means fair rules for everyone.", "正义意味着对人人公平。", "司法，法律制裁"),
("The story praised brave justice fighters.", "故事赞扬正义勇士。", "司法，法律制裁"),
],
"hall": [
("Echoes bounced around the empty hall.", "空大厅里回声荡漾。", "大厅"),
("Art lines the school hall walls.", "学校大厅墙上有画。", "大厅"),
("Meet us in the main hall.", "在主大厅见我们。", "大厅"),
],
"main": [
("The main idea sits in first paragraph.", "主旨在第一段。", "主要部分，要点"),
("Take the main road toward town.", "走主干道进城。", "主要部分，要点"),
("Water main broke under the street.", "街下水管主干裂了。", "主要部分，要点"),
],
"necessary": [
("Sleep is necessary for growing kids.", "睡眠对成长中的孩子必要。", "必要的"),
("Pack only necessary clothes for camp.", "露营只带必要衣物。", "必要的"),
("Is it necessary to leave now?", "现在必须走吗？", "必要的"),
],
"although": [
("Although tired, she finished the race.", "虽然累，她跑完了比赛。", "尽管"),
("Although small, the cafe was cozy.", "店虽小却很温馨。", "尽管"),
("Although rain fell, birds still sang.", "虽下雨，鸟仍在唱。", "尽管"),
],
"rose": [
("A red rose bloomed by fence.", "篱笆旁开了朵红玫瑰。", "玫瑰"),
("She wore a rose in hair.", "她头发上别朵玫瑰。", "玫瑰"),
("The rose smelled sweet at dawn.", "黎明时玫瑰很香。", "玫瑰"),
],
"clearly": [
("Speak clearly so everyone can hear.", "说清楚让大家听见。", "清晰地"),
("The sign clearly shows exit arrows.", "标志清楚显示出口箭头。", "清晰地"),
("I clearly remember your kind help.", "我清楚记得你的帮助。", "清晰地"),
],
"hat": [
("Her straw hat blocked the sun.", "草帽挡住阳光。", "帽子"),
("Hang your hat on the hook.", "把帽子挂在钩上。", "帽子"),
("A tall hat made him laugh.", "高帽子逗笑了他。", "帽子"),
],
"corner": [
("Turn left at the next corner.", "下个拐角向左转。", "角落，拐角处"),
("A spider web filled the corner.", "角落里有张蜘蛛网。", "角落，拐角处"),
("Sit in the quiet library corner.", "坐在图书馆安静角落。", "角落，拐角处"),
],
"note": [
("Leave a note on the fridge.", "在冰箱上留张便条。", "笔记"),
("She took note of every bird.", "她记下每只鸟。", "笔记"),
("Music note stickers mark homework.", "音符贴纸标在作业上。", "笔记"),
],
"due": [
("Homework is due on Monday.", "作业周一交。", "到期的"),
("The library book is due tomorrow.", "图书馆书明天到期。", "到期的"),
("Rain is due this afternoon.", "今天下午预计有雨。", "到期的"),
],
"correct": [
("Correct the spelling on line three.", "改第三行的拼写。", "改正"),
("Is this answer correct or not?", "这答案对不对？", "改正"),
("Teachers correct papers after school.", "老师放学后改卷子。", "改正"),
],
"apologize": [
("Please apologize when words hurt friends.", "话伤朋友时要道歉。", "道歉"),
("He called to apologize for lateness.", "他打电话为迟到道歉。", "道歉"),
("It is brave to apologize first.", "先道歉需要勇气。", "道歉"),
],
"language": [
("Spanish is a fun new language.", "西班牙语是有趣的新语言。", "语言"),
("Body language can show kindness too.", "肢体语言也能表达善意。", "语言"),
("Practice language games during recess.", "课间玩语言小游戏。", "语言"),
],
"fellow": [
("My fellow students clapped loudly.", "同学们热烈鼓掌。", "家伙"),
("She greeted each fellow camper warmly.", "她热情招呼每个营友。", "家伙"),
("A fellow hiker shared trail mix.", "一位同伴分享徒步零食。", "家伙"),
],
"several": [
("Several ducks crossed the pond.", "好几只鸭游过池塘。", "几个的"),
("We tried several flavors of ice cream.", "我们试了好几种冰淇淋。", "几个的"),
("Several buses arrived at once.", "好几辆公交同时到站。", "几个的"),
],
"leader": [
("Our team leader counts warm-up laps.", "队长数热身圈数。", "领导者"),
("A good leader listens before speaking.", "好领导先听再说。", "领导者"),
("She became club leader this year.", "她今年成了俱乐部负责人。", "领导者"),
],
"restaurant": [
("The restaurant smells like fresh bread.", "餐馆里飘着面包香。", "餐馆"),
("We met grandparents at the restaurant.", "我们在餐馆见祖父母。", "餐馆"),
("The restaurant closed after ten tonight.", "餐馆今晚十点关门。", "餐馆"),
],
"east": [
("The sun rises in the east.", "太阳从东方升起。", "东方"),
("East winds brought cold air down.", "东风把冷空气吹来。", "东方"),
("Map east points toward the sunrise.", "地图东向指向日出。", "东方"),
],
"blind": [
("Close your eyes and feel blind.", "闭眼感受看不见。", "盲目的"),
("Blind corners need slow careful steps.", "盲弯要慢步小心。", "盲目的"),
("Guide dogs help blind people travel.", "导盲犬帮盲人出行。", "盲目的"),
],
"tight": [
("The lid fits tight on jar.", "盖子盖得很紧。", "紧的"),
("My shoes feel tight after hiking.", "徒步后鞋有点紧。", "紧的"),
("Hold the rope tight during climb.", "攀爬时抓紧绳子。", "紧的"),
],
"conversation": [
("Our conversation stayed polite and calm.", "我们的交谈礼貌平静。", "交谈，会话"),
("Quiet conversation works best in library.", "图书馆里轻声交谈最好。", "交谈，会话"),
("A short conversation solved the mix-up.", "简短交谈解决了误会。", "交谈，会话"),
],
"nor": [
("Neither snow nor rain stopped runners.", "雨雪都没拦住跑步者。", "也不"),
("She neither sang nor danced today.", "她今天既没唱也没跳。", "也不"),
("Nor did he forget his promise.", "他也没忘记承诺。", "也不"),
],
"speed": [
("Slow your speed near the playground.", "游乐场附近减速。", "超速，加速"),
("The train speed increased after tunnel.", "火车出隧道后加速。", "超速，加速"),
("Watch your speed on wet roads.", "湿滑路上注意车速。", "超速，加速"),
],
"health": [
("Fresh food helps your health.", "新鲜食物有益健康。", "健康"),
("Sleep and play boost good health.", "睡眠和玩耍促健康。", "健康"),
("Wash hands to protect public health.", "洗手保护公众健康。", "健康"),
],
"advice": [
("Grandpa gave advice about saving money.", "爷爷给了存钱建议。", "建议"),
("Follow doctor advice after checkups.", "体检后听医生建议。", "建议"),
("Good advice often sounds simple.", "好建议常常很简单。", "建议"),
],
"beyond": [
("Stars shine beyond the dark hills.", "星星亮在远山之外。", "超过"),
("Do not wander beyond the camp fence.", "别走到营地围栏外。", "超过"),
("Help others beyond your own team.", "也要帮助队外的人。", "超过"),
],
}

B028 = {
"rule": [
("One rule says walk in halls.", "一条规定说走廊里走路。", "统治"),
("Fair rules help every player.", "公平规则帮助每位选手。", "统治"),
("The teacher will rule the quiz fair.", "老师会公正主持测验。", "统治"),
],
"hardly": [
("I hardly heard the soft knock.", "我几乎没听见轻敲声。", "几乎不，简直不"),
("We hardly ever miss our dawn walks.", "我们很少错过清晨散步。", "几乎不，简直不"),
("She could hardly lift the box.", "她几乎抬不动那箱子。", "几乎不，简直不"),
],
"possibly": [
("We can possibly finish before lunch.", "我们可能午饭前做完。", "大概， 也许"),
("Could you possibly help me carry?", "你能也许帮我搬一下吗？", "大概， 也许"),
("Rain will possibly stop by noon.", "雨也许中午前停。", "大概， 也许"),
],
"cousin": [
("My cousin visits every summer break.", "我表亲每个暑假来访。", "同辈表亲"),
("My cousin taught me to skate.", "表哥教我滑轮滑。", "同辈表亲"),
("We camped with cousin last year.", "去年我们和表亲露营。", "同辈表亲"),
],
"trial": [
("The science trial used two plants.", "科学试验用了两株植物。", "试验"),
("Free trial lets you test apps.", "免费试用让你测应用。", "试验"),
("Trial runs fixed the robot code.", "试跑修正了机器人程序。", "试验"),
],
"emergency": [
("Dial emergency numbers only for danger.", "只有危险才拨紧急电话。", "紧急情况"),
("The kit holds emergency bandages inside.", "包里放着急救绷带。", "紧急情况"),
("Fire drills teach emergency exits.", "消防演练教紧急出口。", "紧急情况"),
],
"ought": [
("You ought to wear a helmet biking.", "骑车你该戴头盔。", "应该，应当"),
("We ought to thank the volunteers.", "我们该感谢志愿者。", "应该，应当"),
("Kids ought to rest after fevers.", "发烧后孩子们该休息。", "应该，应当"),
],
"somehow": [
("Somehow the kite landed in tree.", "风筝不知怎么挂树上了。", "以某种方式"),
("We somehow finished the puzzle fast.", "我们不知怎么很快拼完拼图。", "以某种方式"),
("Somehow everyone arrived on time.", "大家不知怎的都准时到了。", "以某种方式"),
],
"hearing": [
("Soft hearing tests use headphones.", "听力测试用耳机。", "听力"),
("Protect your hearing at loud concerts.", "嘈杂音乐会要保护听力。", "听力"),
("Grandpa's hearing works better with aids.", "爷爷戴助听器听更清。", "听力"),
],
"account": [
("Open a savings account with parents.", "和父母开储蓄账户。", "账户"),
("Each account needs a strong password.", "每个账户要强密码。", "账户"),
("Check your library account for holds.", "查图书馆账户的预约。", "账户"),
],
"file": [
("Save the file before you close.", "关闭前先保存文件。", "文件"),
("Sort papers into each labeled file.", "把纸放进标好标签的文件夹。", "文件"),
("Keep each file label easy to read.", "每个文件夹标签要清楚。", "文件"),
],
"tape": [
("Use tape to fix torn pages.", "用胶带补撕破的页。", "胶带"),
("Masking tape held the poster straight.", "美纹纸胶带固定海报。", "胶带"),
("Measure twice, then cut the tape.", "量两次再剪胶带。", "胶带"),
],
"powerful": [
("A powerful storm shook the windows.", "强风暴摇得窗户响。", "强大的"),
("Kind words are powerful after falls.", "摔倒后暖心话很有力。", "强大的"),
("The engine is powerful but loud.", "引擎很有力但吵。", "强大的"),
],
"practice": [
("Daily practice makes piano easier.", "每天练钢琴更容易。", "实践"),
("Soccer practice starts at four.", "足球训练四点开始。", "实践"),
("Practice kindness like any skill.", "像练技能一样练善意。", "实践"),
],
"manager": [
("The store manager fixed our receipt.", "店长修正了我们的收据。", "经理"),
("Ask the manager about lost coats.", "问经理失物的事。", "经理"),
("Our team manager keeps score fairly.", "队经理公正记分。", "经理"),
],
"pardon": [
("Pardon me, I stepped on your foot.", "对不起，我踩到你脚了。", "原谅"),
("May I pardon the noisy mistake?", "能原谅这吵闹失误吗？", "原谅"),
("She said pardon and moved aside.", "她说抱歉并让开。", "原谅"),
],
"vote": [
("Each class may vote for captain.", "每班可投票选队长。", "投票，选举"),
("Vote by raising your colored card.", "举色卡来投票。", "投票，选举"),
("They vote on the field trip spot.", "他们投票选郊游地点。", "投票，选举"),
],
"national": [
("The national flag flew at school.", "国旗在学校飘扬。", "国家的"),
("We sang a national anthem together.", "我们一起唱国歌。", "国家的"),
("National parks protect wild rivers.", "国家公园保护野河。", "国家的"),
],
"minister": [
("The minister spoke about helping neighbors.", "牧师讲要帮助邻居。", "部长"),
("A youth minister led camp songs.", "青年牧师带领营歌。", "部长"),
("The prime minister visited our town.", "首相访问了我们镇。", "部长"),
],
"super": [
("You did a super job cleaning up.", "你收拾得超级棒。", "极好的， 上等的"),
("That super slide scared me first.", "那个超棒滑梯起初吓我。", "极好的， 上等的"),
("Super glue fixed the broken wing.", "强力胶修好了断翼。", "极好的， 上等的"),
],
"natural": [
("Honey is a natural sweet treat.", "蜂蜜是天然甜食。", "自然的"),
("Use natural light when you draw.", "画画时用自然光。", "自然的"),
("Her smile looks warm and natural.", "她的笑温暖自然。", "自然的"),
],
"copy": [
("Make one copy for your partner.", "给搭档复印一份。", "复制"),
("Do not copy answers from friends.", "别抄朋友的答案。", "复制"),
("Copy the poem into your notebook.", "把诗抄进笔记本。", "复制"),
],
"plus": [
("Two plus two equals four.", "二加二等于四。", "正号，加号"),
("Chips plus dip make great snacks.", "薯片加蘸酱是好零食。", "正号，加号"),
("Rain boots plus coat keep you dry.", "雨靴加外套让你干爽。", "正号，加号"),
],
"freedom": [
("Birds love freedom in open sky.", "鸟爱广阔天空的自由。", "自由，自主"),
("Freedom to read helps curious minds.", "阅读自由帮助好奇的心。", "自由，自主"),
("Rules and freedom can work together.", "规则与自由可以并存。", "自由，自主"),
],
"among": [
("Hide among the tall sunflowers.", "躲在高向日葵中间。", "在…中间"),
("Peace spread among the tired campers.", "疲惫营员中蔓延着平静。", "在…中间"),
("Share toys among the whole group.", "把玩具分给全组。", "在…中间"),
],
"breath": [
("Take a deep breath before speaking.", "说话前深吸一口气。", "呼吸"),
("Cold air froze each quick breath.", "冷空气冻住每次快呼吸。", "呼吸"),
("Hold your breath under gentle waves.", "轻浪下可以屏息。", "呼吸"),
],
"operation": [
("The robot operation needs two switches.", "机器人操作要两个开关。", "操作"),
("Smooth operation kept the ferry on time.", "顺畅运作让渡轮准时。", "操作"),
("Learn safe operation of lab tools.", "学习实验室工具安全操作。", "操作"),
],
"crew": [
("The film crew set up lights.", "摄制组架好了灯。", "队，组"),
("Boat crew rowed in steady rhythm.", "船员稳定节奏划桨。", "队，组"),
("Ground crew cleared ice from runway.", "地勤组清理跑道冰。", "队，组"),
],
"challenge": [
("Climb day was our biggest challenge.", "登山日是我们最大挑战。", "向…挑战"),
("I challenge you to a chess rematch.", "我向你挑战棋局再战。", "向…挑战"),
("New words challenge young readers daily.", "新词每天挑战小读者。", "向…挑战"),
],
"market": [
("We bought apples at the market.", "我们在市场买了苹果。", "市场"),
("The night market glows with lanterns.", "夜市灯笼闪亮。", "市场"),
("Farmers market opens on Saturdays.", "农夫市场周六开。", "市场"),
],
"towards": [
("Walk towards the blue ticket gate.", "朝蓝色检票口走。", "向， 朝， 面对"),
("Clouds moved towards us slowly.", "云慢慢朝我们移来。", "向， 朝， 面对"),
("She leaned towards the warm fire.", "她朝暖火靠近。", "向， 朝， 面对"),
],
"student": [
("Every student raised a quiet hand.", "每位学生静静举手。", "学生"),
("The new student joined our table.", "新生坐到我们桌。", "学生"),
("A student helper stacked library books.", "学生助手堆好图书馆的书。", "学生"),
],
"strength": [
("Teamwork adds strength to small groups.", "团队合作给小队加力量。", "力量"),
("Core strength helps you sit straight.", "核心力量帮你坐直。", "力量"),
("Kindness is quiet inner strength.", "善意是内在的力量。", "力量"),
],
"size": [
("Check the shoe size before buying.", "买前看鞋码。", "尺码"),
("Size the hat to fit your head.", "试帽子大小合头。", "尺码"),
("Wrong size shirts feel too tight.", "尺码不对衬衫会紧。", "尺码"),
],
"breathe": [
("Breathe in slowly through your nose.", "用鼻子慢慢吸气。", "呼吸"),
("Plants help us breathe cleaner air.", "植物帮我们呼吸更净空气。", "呼吸"),
("Stop and breathe when you feel mad.", "生气时停下来呼吸。", "呼吸"),
],
"color": [
("Pick one color for your poster.", "给海报选一种颜色。", "颜色"),
("Fall color painted the maple leaves.", "秋色染红枫叶。", "颜色"),
("Mix blue color into white paint.", "把蓝色混进白颜料。", "颜色"),
],
"monster": [
("The story monster was huge and kind.", "故事里的怪兽巨大又善良。", "巨大的， 庞大的"),
("A monster truck jumped over cars.", "巨型卡车跃过小车。", "巨大的， 庞大的"),
("Kids drew a friendly monster face.", "孩子们画了一张友善怪兽脸。", "巨大的， 庞大的"),
],
"loud": [
("The loud thunder made us jump.", "响雷把我们吓一跳。", "大声的"),
("Do not be loud in the hospital.", "医院别大声喧哗。", "大声的"),
("Loud music hurts young ears sometimes.", "有时太响的音乐会伤耳朵。", "大声的"),
],
"photo": [
("Grandma kept a photo in wallet.", "奶奶钱包里留着照片。", "照片"),
("We took a photo by the fountain.", "我们在喷泉边拍照。", "照片"),
("The class photo hangs in hall.", "班级照挂在大厅。", "照片"),
],
"nearly": [
("We nearly missed the last bus.", "我们差点错过末班车。", "差不多，几乎"),
("It is nearly time for bed.", "差不多该睡觉了。", "差不多，几乎"),
("She nearly finished the long puzzle.", "她几乎拼完长拼图。", "差不多，几乎"),
],
}

B029 = {
"sight": [
("Her sight is sharp with new glasses.", "新眼镜让她视力清晰。", "视力"),
("The tower came into sight slowly.", "塔慢慢映入眼帘。", "视力"),
("Lose sight of friends on busy streets.", "繁忙街上别跟丢朋友。", "视力"),
],
"bridge": [
("We crossed the wooden bridge together.", "我们一起过了木桥。", "桥"),
("A stone bridge arches over creek.", "石桥拱跨小溪。", "桥"),
("Drawbridge workers raised the bridge.", "吊桥工人升起桥面。", "桥"),
],
"horrible": [
("The horrible smell came from trash.", "难闻气味从垃圾来。", "可怕的"),
("We had horrible traffic after concert.", "音乐会后交通糟透了。", "可怕的"),
("That horrible dream woke me early.", "噩梦早早把我惊醒。", "可怕的"),
],
"coach": [
("Our coach taught us fair play.", "教练教我们公平竞赛。", "教练"),
("The bus coach stopped at school.", "长途汽车停在门口。", "教练"),
("Our coach clapped after hard drills.", "教练在苦练后鼓掌。", "教练"),
],
"fantastic": [
("Your fantastic map won first prize.", "你精彩的地图得第一。", "奇异的"),
("We saw fantastic lights at festival.", "节日里看到奇妙灯光。", "奇异的"),
("That fantastic catch saved the game.", "那记精彩接球救了比赛。", "奇异的"),
],
"serve": [
("Volunteers serve soup at the shelter.", "志愿者在收容所盛汤。", "为…服务"),
("Rules serve to keep games fair.", "规则为保比赛公平。", "为…服务"),
("May I serve you some iced tea?", "我给你倒冰茶好吗？", "为…服务"),
],
"center": [
("Stand at the center of circle.", "站在圆圈中央。", "集中于"),
("The toy top spins around its center.", "陀螺绕中心旋转。", "集中于"),
("Community center hosts art classes.", "社区中心办美术班。", "集中于"),
],
"pack": [
("Pack snacks before the long hike.", "长途徒步前装零食。", "收拾"),
("Wolves travel in a tight pack.", "狼成群结队走。", "收拾"),
("Pack books flat inside your bag.", "把书平放进书包。", "收拾"),
],
"project": [
("Our science project used solar cells.", "我们的科学项目用太阳能。", "投射， 发射"),
("They project stars onto the dome.", "他们把星星投影到穹顶。", "投射， 发射"),
("Finish the art project by Friday.", "周五前完成艺术项目。", "投射， 发射"),
],
"training": [
("Puppy training needs patience and treats.", "训小狗要耐心和小奖励。", "训练"),
("Firefighter training looks very tough.", "消防员训练看起来很苦。", "训练"),
("Daily training built stronger legs.", "日常训练练出更强腿。", "训练"),
],
"example": [
("Set a good example for younger kids.", "给弟弟妹妹做好榜样。", "例子"),
("This example shows how fractions work.", "这个例子说明分数怎么用。", "例子"),
("Follow the example on the board.", "照着黑板上的例子做。", "例子"),
],
"trick": [
("The magic trick surprised the class.", "魔术把戏让全班惊喜。", "诡计"),
("One tricky math trick uses fingers.", "一个数学窍门用手指。", "诡计"),
("Do not trick friends on April day.", "愚人节别骗朋友。", "诡计"),
],
"science": [
("Science class grew beans in jars.", "科学课在罐里种豆子。", "科学"),
("We love science books about space.", "我们爱太空科学书。", "科学"),
("Science fairs show clever kid projects.", "科学展展示聪明项目。", "科学"),
],
"travel": [
("We travel by train on holidays.", "假期我们坐火车旅行。", "旅行"),
("Birds travel south before winter.", "鸟在冬天前南飞。", "旅行"),
("Travel light with one small bag.", "轻装旅行只带小包。", "旅行"),
],
"character": [
("Kind character matters more than grades.", "品格比分数更重要。", "性格"),
("Draw a cartoon character with hats.", "画个戴帽的卡通人物。", "性格"),
("Her character shines when helping others.", "她助人时品格发光。", "性格"),
],
"chinese": [
("Chinese class writes strokes in order.", "中文课按顺序写笔画。", "中文，汉语"),
("Grandma speaks Chinese at home.", "奶奶在家说中文。", "中文，汉语"),
("We ordered Chinese noodles for lunch.", "午餐我们点了中式面。", "中文，汉语"),
],
"truly": [
("I truly enjoyed the museum trip.", "我真的很喜欢博物馆之行。", "真实地，不假"),
("She truly meant her thank-you note.", "她的感谢信是真心的。", "真实地，不假"),
("Truly cold winds blew last night.", "昨晚风真的很冷。", "真实地，不假"),
],
"survive": [
("Seeds survive winter under snow.", "种子在雪下过冬存活。", "幸存"),
("Fish survive in deep cold lakes.", "鱼在深冷湖里存活。", "幸存"),
("Plants survive drought with deep roots.", "深根让植物熬过干旱。", "幸存"),
],
"target": [
("Aim at the target with calm hands.", "冷静瞄准靶子。", "目标"),
("Our target is ten books this month.", "本月目标是十本书。", "目标"),
("Missed target means try again tomorrow.", "没中靶明天再试。", "目标"),
],
"feed": [
("Hens feed chicks at dawn.", "母鸡黎明喂小鸡。", "喂， 为…提供食物"),
("Cafeteria workers feed many students daily.", "食堂员工每天供餐。", "喂， 为…提供食物"),
("Rivers feed lakes with fresh water.", "河流把淡水送入湖泊。", "喂， 为…提供食物"),
],
"nurse": [
("The nurse checked my temperature gently.", "护士轻轻量我体温。", "护士"),
("A school nurse keeps bandages ready.", "校医备好绷带。", "护士"),
("Nurse Lin smiled after the shot.", "林护士打针后微笑。", "护士"),
],
"oil": [
("A little oil stops squeaky hinges.", "一点油止住门铰吱呀声。", "油"),
("Olive oil dresses the fresh salad.", "橄榄油拌新鲜沙拉。", "油"),
("Paint and oil do not mix well.", "颜料和油不易混合。", "油"),
],
"belong": [
("These boots belong in the mud room.", "这些靴子该放泥房。", "属于， 应归入"),
("You belong on our friendly team.", "你属于我们友好队。", "属于， 应归入"),
("Books belong back on library shelves.", "书应放回图书馆架。", "属于， 应归入"),
],
"remain": [
("Please remain seated until wheels stop.", "车轮停前请坐好。", "保持"),
("Only three cookies remain in jar.", "罐里只剩三块饼干。", "保持"),
("Remain calm if you get lost.", "迷路时保持冷静。", "保持"),
],
"original": [
("Keep the original drawing for contest.", "保留原画参赛。", "最初的，原始的"),
("This original song uses ukulele chords.", "这首原创歌用尤克里里。", "最初的，原始的"),
("Copy the plan from the original map.", "按原地图复制路线。", "最初的，原始的"),
],
"onto": [
("Step onto the bus one at time.", "一次一人上公交。", "在…之上"),
("Cat jumped onto the warm roof.", "猫跳到暖屋顶上。", "在…之上"),
("Hold onto the rail going upstairs.", "上楼抓紧扶手。", "在…之上"),
],
"credit": [
("Give credit to teammates who helped.", "感谢帮你的队友。", "信用，信誉"),
("Good credit takes years to build.", "好信用要多年建立。", "信用，信誉"),
("Photo credit lists the young artist.", "图片署名列出小画家。", "信用，信誉"),
],
"discuss": [
("Let us discuss the field trip plan.", "我们讨论郊游计划吧。", "讨论"),
("Discuss ideas before you build prototypes.", "做模型前先讨论想法。", "讨论"),
("Parents discuss rules at open house.", "家长会在开放日讨论规则。", "讨论"),
],
"research": [
("Library research helped my bird report.", "图书馆研究帮了鸟类报告。", "研究"),
("We research safe plants for gardens.", "我们研究适合花园的安全植物。", "研究"),
("Team research found three frog species.", "小组研究找到三种蛙。", "研究"),
],
"view": [
("The hill view stretches over valleys.", "山丘视野延绵过山谷。", "考虑， 认为"),
("I view honesty as very important.", "我认为诚实很重要。", "考虑， 认为"),
("Window view showed pink sunset clouds.", "窗景映出粉色晚霞。", "考虑， 认为"),
],
"strike": [
("Lightning may strike tall lonely trees.", "闪电可能击中高树。", "打，打击"),
("Workers strike the drum for rhythm.", "工人击鼓打节拍。", "打，打击"),
("Do not strike others in anger.", "生气时不要打人。", "打，打击"),
],
"fill": [
("Fill the bottle with clean water.", "瓶里装满清水。", "装满，使充满"),
("Colors fill the sky at dusk.", "黄昏色彩填满天空。", "装满，使充满"),
("Fill each box before moving day.", "搬家前装满每个箱子。", "装满，使充满"),
],
"condition": [
("Ice made the road bad condition.", "冰让路状况很差。", "条件"),
("Keep books in dry cool condition.", "书要放在干燥阴凉处。", "条件"),
("One condition is finish homework first.", "一个条件是先完成作业。", "条件"),
],
"nowhere": [
("My keys were nowhere in bag.", "钥匙在包里哪儿都没有。", "无处"),
("We had nowhere to sit inside.", "室内没地方坐。", "无处"),
("Nowhere else smells like fresh bread.", "别处没有新鲜面包香。", "无处"),
],
"turning": [
("Keep turning the knob until click.", "继续拧旋钮直到咔哒响。", "转向"),
("The path keeps turning through pines.", "小路在松林间不断转弯。", "转向"),
("Turning pages, she found the map.", "翻页时她找到了地图。", "转向"),
],
"recognize": [
("I recognize that tune from camp.", "我认出营里听过的曲子。", "认出"),
("Birds recognize feeders they trust.", "鸟认出它们信任的食槽。", "认出"),
("Can you recognize this old photo?", "你能认出这张旧照片吗？", "认出"),
],
"audience": [
("The audience clapped after the play.", "戏后观众鼓掌。", "观众"),
("Our audience sat on gym bleachers.", "观众坐在体育馆看台上。", "观众"),
("Quiet audience helps actors hear lines.", "安静观众帮演员听台词。", "观众"),
],
"pretend": [
("Kids pretend the floor is lava.", "孩子们假装地板是熔岩。", "假装， 佯作"),
("Do not pretend you forgot homework.", "别假装忘了作业。", "假装， 佯作"),
("We pretend to be explorers outside.", "我们在外面假装探险家。", "假装， 佯作"),
],
"society": [
("Kindness helps any society stay strong.", "善意让社会更稳固。", "社会"),
("Bee society works like a team.", "蜜蜂社会像团队合作。", "社会"),
("Our school society planted trees together.", "学校社团一起植树。", "社会"),
],
"shirt": [
("His blue shirt matched his socks.", "蓝衬衫和袜子很配。", "衬衫"),
("Iron the shirt before picture day.", "拍照日前烫衬衫。", "衬衫"),
("Grass stains covered my white shirt.", "白衬衫沾满草渍。", "衬衫"),
],
}

B030 = {
"comfortable": [
("This chair feels comfortable after hiking.", "徒步后这椅子很舒服。", "舒适的，舒服的"),
("Wear comfortable shoes on field trips.", "郊游穿舒服的鞋。", "舒适的，舒服的"),
("The room stayed comfortable with fans.", "有风扇房间很舒适。", "舒适的，舒服的"),
],
"meaning": [
("Learn the meaning of new words.", "学新词的意思。", "意义"),
("Colors can carry special meaning.", "颜色可有特别含义。", "意义"),
("What is the meaning of this sign?", "这标志是什么意思？", "意义"),
],
"guest": [
("Each guest signed the welcome board.", "每位客人在欢迎板签名。", "客人，宾客"),
("Our guest brought warm homemade cookies.", "客人带了热乎乎的自制饼干。", "客人，宾客"),
("Treat every guest with warm smiles.", "用微笑招待每位客人。", "客人，宾客"),
],
"dry": [
("Hang wet coats until they dry.", "湿外套挂到干。", "干的"),
("Dry sand slipped through my fingers.", "干沙从指缝滑落。", "干的"),
("Use a dry towel after swimming.", "游泳后用干毛巾。", "干的"),
],
"female": [
("The female duck led the ducklings.", "母鸭带着小鸭子。", "女性的"),
("Female athletes broke school records.", "女运动员打破校纪录。", "女性的"),
("A female voice sang the chorus.", "女声唱了副歌。", "女性的"),
],
"pray": [
("Families pray quietly in many temples.", "许多寺庙里家人安静祈祷。", "祈祷"),
("We pray for rain during drought.", "干旱时我们祈雨。", "祈祷"),
("Some people pray before big games.", "有些人大赛前祈祷。", "祈祷"),
],
"unfortunately": [
("Unfortunately, rain canceled our picnic.", "可惜，雨取消了野餐。", "不幸地"),
("Unfortunately, the bus arrived late.", "不幸的是公交来晚了。", "不幸地"),
("Unfortunately, I lost my bus pass.", "不幸的是我丢了公交卡。", "不幸地"),
],
"universe": [
("Stars fill the wide universe.", "星星布满广阔宇宙。", "宇宙"),
("Telescopes show deep universe pictures.", "望远镜展示深空宇宙图。", "宇宙"),
("Stories imagine life across the universe.", "故事想象宇宙中的生命。", "宇宙"),
],
"prepare": [
("Prepare your bag the night before.", "前一晚准备好书包。", "准备"),
("Chefs prepare meals with fresh herbs.", "厨师用新鲜香草备餐。", "准备"),
("Prepare questions for the guest speaker.", "为嘉宾准备问题。", "准备"),
],
"opinion": [
("Share your opinion after the debate.", "辩论后分享你的观点。", "意见， 主张"),
("In my opinion, rain beats snow.", "我觉得雨比雪好。", "意见， 主张"),
("Respect opinion even when you disagree.", "不同意也要尊重观点。", "意见， 主张"),
],
"program": [
("The school program lists concert songs.", "校节目单列出音乐会歌曲。", "节目单"),
("We program robots to follow lines.", "我们给机器人编程沿线走。", "节目单"),
("Tonight's program starts with drums.", "今晚节目以鼓声开场。", "节目单"),
],
"heat": [
("Summer heat made us seek shade.", "夏日高温让我们找阴凉。", "高温"),
("Turn down heat before you leave.", "离开前调低暖气。", "高温"),
("Metal holds heat in sunshine.", "金属在阳光下蓄热。", "高温"),
],
"usual": [
("We took our usual path home.", "我们走平常回家的路。", "通常的，惯例的"),
("Is this your usual seat, Maya?", "玛雅，这是你常坐的位置吗？", "通常的，惯例的"),
("Usual bedtime is eight on school nights.", "上学日晚上通常八点睡。", "通常的，惯例的"),
],
"ticket": [
("Show your ticket at the gate.", "门口出示票。", "加标签于"),
("I bought a ticket for the zoo.", "我买了动物园票。", "加标签于"),
("The ticket says row four, seat B.", "票上写着第四排座位。", "加标签于"),
],
"prefer": [
("I prefer apples over sweet candy.", "我更喜欢苹果而不是糖。", "更喜欢， 宁愿"),
("Do you prefer sun or snow trips?", "你更喜欢阳光还是雪天旅行？", "更喜欢， 宁愿"),
("Many kids prefer games after homework.", "许多孩子喜欢先做功课再玩。", "更喜欢， 宁愿"),
],
"aware": [
("Stay aware near busy street corners.", "繁忙路口要保持警觉。", "意识到的"),
("Be aware of wet floor signs.", "注意湿滑地面标志。", "意识到的"),
("She became aware of the time.", "她意识到时间了。", "意识到的"),
],
"male": [
("The male lion rested in shade.", "雄狮在阴凉处休息。", "男性的"),
("Male choir voices sang the low part.", "男声合唱唱低音部。", "男性的"),
("A male cardinal is bright red.", "雄红雀颜色鲜红。", "男性的"),
],
"base": [
("First base is near the fence.", "一垒靠近围栏。", "基础"),
("Build on a strong math base.", "在扎实数学基础上搭建。", "基础"),
("The lamp base wobbled on desk.", "台灯底座在桌上晃。", "基础"),
],
"lift": [
("Can you lift this light crate?", "你能抬这轻箱子吗？", "举起"),
("Clouds lift after morning rain.", "晨雨后云散去。", "举起"),
("Use legs to lift, not back.", "用腿抬，别用腰。", "举起"),
],
"lab": [
("Science lab rules forbid running inside.", "科学实验室禁止奔跑。", "实验室，研究室"),
("We mixed colors in the art lab.", "我们在美术实验室调颜色。", "实验室，研究室"),
("The lab mouse ran through tubes.", "实验小鼠跑过管道。", "实验室，研究室"),
],
"command": [
("Your command starts the robot parade.", "你的指令启动机器人游行。", "命令，指挥"),
("Dogs learn each command with treats.", "狗用零食学每个口令。", "命令，指挥"),
("Follow the captain command on deck.", "在甲板上听船长命令。", "命令，指挥"),
],
"cream": [
("Whipped cream topped the hot cocoa.", "热可可上挤了奶油。", "奶油色的"),
("Her dress was soft cream color.", "她的裙子是柔和奶油色。", "奶油色的"),
("Cream soup warmed us after skating.", "奶油汤滑冰后暖身。", "奶油色的"),
],
"create": [
("Create a comic about space cats.", "创作一部太空猫漫画。", "创造，创作"),
("Teams create bridges from spaghetti.", "小组用意大利面搭桥。", "创造，创作"),
("Rain and sun create rainbows.", "雨水和阳光造彩虹。", "创造，创作"),
],
"afford": [
("Can we afford two museum tickets?", "我们买得起两张博物馆票吗？", "给予，提供"),
("Save coins to afford a new book.", "存钱买本新书。", "给予，提供"),
("Not every family can afford camps.", "不是家家都负担得起营地。", "给予，提供"),
],
"sunday": [
("Sunday pancakes fill our kitchen.", "周日煎饼香满厨房。", "星期日"),
("We rest more on quiet Sunday.", "安静周日我们多休息。", "星期日"),
("Choir meets every Sunday morning.", "合唱团每周日上午练习。", "星期日"),
],
"total": [
("The total score reached one hundred.", "总分达到一百分。", "全部的"),
("Count the total stars you earned.", "数你得到的星总数。", "全部的"),
("Total silence fell after the bell.", "铃后全场静悄悄。", "全部的"),
],
"france": [
("France is famous for croissants.", "法国以可颂闻名。", "法国"),
("We pinned France on the map.", "我们在地图上标出法国。", "法国"),
("French class sang songs from France.", "法语课唱法国歌曲。", "法国"),
],
"birth": [
("The puppy birth happened at dawn.", "小狗在黎明出生。", "出生"),
("Hospital staff celebrate each safe birth.", "医院庆祝每次平安出生。", "出生"),
("Her birth month is cool October.", "她出生月份是凉爽十月。", "出生"),
],
"british": [
("British tea time includes small sandwiches.", "英式下午茶有小三明治。", "英国的"),
("We read a British folk tale.", "我们读英国民间故事。", "英国的"),
("British gardens often have rose paths.", "英国花园常有玫瑰小径。", "英国的"),
],
"noise": [
("Street noise faded after midnight.", "午夜后街声渐弱。", "噪音"),
("Too much noise hurts studying ears.", "太吵会伤学习时的耳朵。", "噪音"),
("Thunder noise shook the windows.", "雷声震得窗户响。", "噪音"),
],
"social": [
("Social games teach sharing and turns.", "社交游戏教分享和轮流。", "社会的，社交的"),
("Be social but kind online too.", "上网也要友善社交。", "社会的，社交的"),
("Our social club meets on Wednesdays.", "社交俱乐部周三聚。", "社会的，社交的"),
],
"brilliant": [
("Brilliant fireworks lit the river.", "灿烂烟花照亮河面。", "灿烂的，闪耀的"),
("Her brilliant idea saved rehearsal time.", "她绝妙主意省了排练时间。", "灿烂的，闪耀的"),
("Stars looked brilliant after the storm.", "暴风雨后星星特别亮。", "灿烂的，闪耀的"),
],
"tie": [
("Tie your shoes before running.", "跑前先系鞋带。", "系"),
("The game ended in a tie.", "比赛以平局结束。", "系"),
("Tie a ribbon on the gift.", "在礼物上系丝带。", "系"),
],
"ours": [
("This corner table is ours today.", "这张角落桌今天是我们的。", "我们的"),
("The victory felt sweet because it was ours.", "胜利甜美因为它是我们的。", "我们的"),
("Take care of what is ours together.", "一起照管属于我们的东西。", "我们的"),
],
"ugly": [
("The ugly sweater contest made us laugh.", "丑毛衣比赛逗笑我们。", "丑陋的"),
("Never call classmates ugly names.", "别给同学起难听外号。", "丑陋的"),
("Storm clouds looked ugly but passed.", "暴云虽丑但很快散了。", "丑陋的"),
],
"focus": [
("Focus on one task at time.", "一次专注一件事。", "焦点"),
("Camera focus sharpened the butterfly.", "相机对焦让蝴蝶清晰。", "焦点"),
("Quiet rooms help students focus better.", "安静房间帮学生更专注。", "焦点"),
],
"exist": [
("Do dragons exist only in stories?", "龙只存在于故事吗？", "存在"),
("Many fish exist in deep lakes.", "深湖里生活着许多鱼。", "存在"),
("Problems exist when we skip steps.", "跳步骤就会出问题。", "存在"),
],
"england": [
("England shares an island with Scotland.", "英格兰与苏格兰同岛。", "英格兰"),
("We read about England in class.", "我们在课上读英格兰。", "英格兰"),
("Rain is common in southern England.", "英格兰南部常下雨。", "英格兰"),
],
"purpose": [
("State the purpose of your experiment.", "说明实验的目的。", "目的， 意图"),
("Every tool has a clear purpose.", "每件工具用途明确。", "目的， 意图"),
("She wrote with purpose and care.", "她有目标又认真地写。", "目的， 意图"),
],
"opening": [
("Store opening drew a long line.", "商店开张排了长队。", "开始"),
("The opening song set happy mood.", "开场曲定下欢乐气氛。", "开始"),
("An opening in clouds showed blue.", "云开处露出蓝天。", "开始"),
],
}

B031 = {
"season": [
("Autumn is my favorite cool season.", "秋天是我最爱的凉爽季节。", "季节"),
("Soccer season starts after summer.", "足球赛季夏后开始。", "季节"),
("Each season brings different birds.", "每季带来不同鸟类。", "季节"),
],
"suggest": [
("Doctors suggest rest when you cough.", "咳嗽时医生建议休息。", "提议，建议"),
("I suggest we walk instead today.", "我建议今天改走路。", "提议，建议"),
("Maps suggest a safer river path.", "地图建议更安全的河边小路。", "提议，建议"),
],
"joy": [
("Shared joy doubled after the win.", "胜利后共享的喜悦加倍。", "欢乐，快乐"),
("Small joys hide in daily walks.", "日常散步里藏着小快乐。", "欢乐，快乐"),
("Music filled the room with joy.", "音乐让房间充满欢乐。", "欢乐，快乐"),
],
"distance": [
("Keep a safe distance from bears.", "与熊保持安全距离。", "距离， 间距"),
("Distance running builds strong legs.", "长跑练出结实腿。", "距离， 间距"),
("Measure the distance between two trees.", "量两棵树之间的距离。", "距离， 间距"),
],
"responsibility": [
("Feeding pets is big responsibility.", "喂宠物责任很大。", "责任，职责"),
("Class jobs teach shared responsibility.", "班级职务教共同责任。", "责任，职责"),
("With freedom comes responsibility too.", "自由也伴随责任。", "责任，职责"),
],
"whenever": [
("Call whenever you need a ride.", "需要搭车随时打电话。", "每当"),
("Whenever it snows, we sled outside.", "每当下雪我们就去外面滑雪橇。", "每当"),
("Smile whenever you meet the librarian.", "见到图书管理员就微笑。", "每当"),
],
"process": [
("Follow each step in the process.", "按流程走每一步。", "处理"),
("Cheese process takes time and patience.", "奶酪制作过程费时耐心。", "处理"),
("We process forms at the desk.", "我们在服务台处理表格。", "处理"),
],
"sword": [
("The museum sword stayed behind glass.", "博物馆剑在玻璃后。", "刀，剑"),
("Knights in tales carry shiny swords.", "故事里的骑士持亮剑。", "刀，剑"),
("Foam sword battles are safe fun.", "泡沫剑对战安全又有趣。", "刀，剑"),
],
"shower": [
("A quick shower washed off sand.", "快淋浴冲掉沙子。", "淋浴"),
("April brings gentle rain showers.", "四月常有轻柔的阵雨。", "淋浴"),
("Save water during short showers.", "短淋浴省水。", "淋浴"),
],
"weak": [
("The weak branch broke under snow.", "细枝被雪压断。", "疲软的"),
("Feel weak after skipping breakfast.", "不吃早餐会发虚。", "疲软的"),
("Weak tea suits bedtime best.", "淡茶最适合睡前喝。", "疲软的"),
],
"lonely": [
("The lonely bench waited in fog.", "雾中孤零零的长椅空等。", "寂寞的"),
("Pets feel lonely when left alone.", "宠物独处会感到孤单。", "寂寞的"),
("A friendly wave helps lonely newcomers.", "友善挥手帮孤单的新生。", "寂寞的"),
],
"happiness": [
("Shared happiness grew at the picnic.", "野餐时共享的幸福增长。", "幸福"),
("Small gifts brought quiet happiness.", "小礼物带来静静的幸福。", "幸福"),
("Kind words spread happiness in hall.", "大厅里善意传播幸福。", "幸福"),
],
"tiny": [
("A tiny ant carried a crumb.", "小蚂蚁搬着碎屑。", "微小的"),
("Tiny seeds became tall sunflowers.", "小种子长成高向日葵。", "微小的"),
("Hold the tiny frog very gently.", "非常轻地托住小青蛙。", "微小的"),
],
"pool": [
("Kids splashed in the shallow pool.", "孩子在浅水池戏水。", "联营"),
("Leaves formed a pool after rain.", "雨后叶面积了一洼水。", "联营"),
("Car pool saves gas for families.", "拼车帮家庭省油。", "联营"),
],
"settle": [
("Let dust settle before you sweep.", "扫地前让灰尘落下。", "解决"),
("Birds settle on wires at dusk.", "黄昏鸟停电线上。", "解决"),
("We settle fights with calm talk.", "我们用平静交谈化解争执。", "解决"),
],
"weight": [
("Check the weight before you lift.", "抬前先看重量。", "重量，重力"),
("Feathers have little weight in hand.", "羽毛在手里几乎没重量。", "重量，重力"),
("Extra weight slowed the small cart.", "额外重量拖慢小车。", "重量，重力"),
],
"bite": [
("One mosquito bite itched all day.", "一个蚊包痒了一整天。", "咬"),
("Take a small bite and chew slowly.", "小咬一口慢慢嚼。", "咬"),
("Dog bite wounds need doctor care.", "狗咬伤要看医生。", "咬"),
],
"friday": [
("Friday means pizza night at home.", "周五意味着在家披萨夜。", "星期五"),
("Our test is due this Friday.", "测验这周五交。", "星期五"),
("Friday assembly honors student helpers.", "周五集会表彰学生助手。", "星期五"),
],
"interview": [
("The interview lasted ten friendly minutes.", "采访持续了十分钟很友好。", "接见，采访"),
("Prepare questions for the author interview.", "为作者采访准备问题。", "接见，采访"),
("Radio interview shared storm safety tips.", "电台采访分享暴风雨安全提示。", "接见，采访"),
],
"ancient": [
("Ancient walls still stand in Rome.", "古罗马墙仍矗立。", "古代的"),
("We studied ancient Egypt in class.", "我们在课上学古埃及。", "古代的"),
("Ancient trees shade the old path.", "古树遮着旧小路。", "古代的"),
],
"handsome": [
("The handsome clock tower chimes noon.", "精美的钟塔正午报时。", "英俊的"),
("A handsome map hung in hall.", "大厅里挂着精美地图。", "英俊的"),
("Grandpa looked handsome in his suit.", "爷爷穿西装很精神。", "英俊的"),
],
"saturday": [
("Saturday markets sell fresh berries.", "周六市场卖新鲜浆果。", "星期六"),
("We sleep late on rainy Saturday.", "雨天周六我们睡懒觉。", "星期六"),
("Saturday soccer starts at nine.", "周六足球九点开。", "星期六"),
],
"staff": [
("Office staff sorted mail by class.", "办公室员工按班级分拣邮件。", "为…配备人员， 任职于"),
("Hospital staff wear colorful badges.", "医院员工戴彩色胸牌。", "为…配备人员， 任职于"),
("Camp staff led songs after dinner.", "营地工作人员晚饭后领唱。", "为…配备人员， 任职于"),
],
"unit": [
("Measure each unit in centimeters.", "以厘米测量每个单位。", "单位，单元"),
("Our math unit covers fractions now.", "我们数学单元正在学分数。", "单位，单元"),
("One housing unit faces the park.", "一套住房朝公园。", "单位，单元"),
],
"fan": [
("The ceiling fan cooled the room.", "吊扇让房间凉快。", "风扇"),
("She is a fan of jazz.", "她是爵士乐迷。", "风扇"),
("Hand fan fluttered in hot parade.", "游行中手扇轻轻摇动。", "风扇"),
],
"gentleman": [
("The gentleman held the door open.", "那位先生扶着门。", "先生"),
("A true gentleman listens with patience.", "真绅士耐心倾听。", "先生"),
("The old gentleman fed park pigeons.", "老先生喂公园鸽子。", "先生"),
],
"introduce": [
("Let me introduce my lab partner.", "让我介绍实验搭档。", "介绍"),
("Teachers introduce new words each week.", "老师每周介绍新词。", "介绍"),
("May I introduce our guest speaker?", "我可以介绍嘉宾吗？", "介绍"),
],
"split": [
("Split the bill evenly among friends.", "朋友间平均分账。", "分离"),
("Lightning split the dark sky wide.", "闪电划开夜空。", "分离"),
("Split logs carefully with adult help.", "在大人帮助下劈柴。", "分离"),
],
"add": [
("Add two plus three on paper.", "在纸上算二加三。", "加"),
("Add blue paint to make purple.", "加蓝颜料变紫色。", "加"),
("Please add your name to list.", "请在名单上加名字。", "加"),
],
"alarm": [
("Set the alarm for six tomorrow.", "明早六点设闹钟。", "闹钟"),
("Fire alarm drills happen each month.", "每月有火警演练。", "闹钟"),
("The alarm beeped until I woke.", "闹钟响到我醒来。", "闹钟"),
],
"member": [
("Each club member signed the pledge.", "每位社团成员签了承诺书。", "成员"),
("Family member stories filled the album.", "家人故事填满相册。", "成员"),
("Become a library member for free.", "免费成为图书馆会员。", "成员"),
],
"enter": [
("Enter the code to open gate.", "输入密码打开大门。", "进入"),
("Do not enter when lights flash red.", "红灯闪时不要进入。", "进入"),
("Enter quietly during the concert.", "音乐会期间安静入场。", "进入"),
],
"spanish": [
("Spanish class counts to twenty.", "西班牙语课数到二十。", "西班牙的"),
("We tried Spanish rice at lunch.", "午餐我们尝了西班牙饭。", "西班牙的"),
("Spanish guitars sound warm and bright.", "西班牙吉他声温暖明亮。", "西班牙的"),
],
"garden": [
("Bees buzzed around the herb garden.", "蜜蜂在香草花园嗡嗡飞。", "花园"),
("Kids weed the school garden weekly.", "孩子每周给校花园除草。", "花园"),
("Garden paths glow under string lights.", "花园小路串灯闪亮。", "花园"),
],
"brave": [
("Brave firefighters ran toward smoke.", "勇敢消防员朝烟跑去。", "勇敢的"),
("It is brave to say sorry first.", "先道歉需要勇气。", "勇敢的"),
("The brave pup barked at strangers.", "勇敢小狗对陌生人吠叫。", "勇敢的"),
],
"model": [
("Build a model plane from kits.", "用套件做模型飞机。", "模型"),
("She is a role model at school.", "她是学校榜样。", "模型"),
("Clay model dried in the sun.", "粘土模型在阳光下干。", "模型"),
],
"medicine": [
("Take medicine with water after meals.", "饭后用水服药。", "药"),
("Honey soothes sore throats like medicine.", "蜂蜜像药一样润喉。", "药"),
("Keep medicine locked away from toddlers.", "药要锁好远离幼儿。", "药"),
],
"access": [
("Students gain access with library cards.", "学生用借书证进入。", "使用"),
("Wheelchair access uses the side ramp.", "轮椅通道走侧面坡道。", "使用"),
("Online access helps with homework research.", "上网权限帮助作业查阅。", "使用"),
],
"flat": [
("The tire went flat on highway.", "公路上轮胎瘪了。", "平的"),
("Roll dough flat with a pin.", "用擀面杖擀平面团。", "平的"),
("Flat land suits long bike rides.", "平坦地适合长途骑车。", "平的"),
],
"easily": [
("She easily solved the crossword clue.", "她轻松解出填字线索。", "容易地， 不费力地"),
("Doors open easily after oiling hinges.", "铰链上油后门容易开。", "容易地， 不费力地"),
("We easily found seats near front.", "我们轻松找到前排座位。", "容易地， 不费力地"),
],
}

BATCHES = {24: B024, 25: B025, 26: B026, 27: B027, 28: B028, 29: B029, 30: B030, 31: B031}
# fmt: on


def main() -> None:
    totals: list[str] = []
    for num in range(24, 32):
        data = BATCHES[num]
        pending = json.loads((HERE / f"pending_{num:03d}.json").read_text(encoding="utf-8"))
        want = {x["word"].lower() for x in pending}
        have = {k.lower() for k in data}
        if want != have:
            missing = sorted(want - have)
            extra = sorted(have - want)
            raise SystemExit(f"pending_{num:03d} mismatch missing={missing} extra={extra}")
        payload = pack(data)
        path = HERE / f"done_{num:03d}.json"
        path.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        n = len(payload)
        ex = sum(len(v["examples"]) for v in payload.values())
        totals.append(f"done_{num:03d}.json words={n} examples={ex}")
    print("\n".join(totals))
    tw = sum(int(t.split("words=")[1].split()[0]) for t in totals)
    te = sum(int(t.split("examples=")[1]) for t in totals)
    print(f"TOTAL words={tw} examples={te}")


if __name__ == "__main__":
    main()
