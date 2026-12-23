#!/usr/bin/env python3
"""Emit done_040.json … done_045.json from embedded example data."""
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
    "We buy ",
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
            if pat.format(w) in low:
                raise ValueError(f"{word}: skeleton {en!r}")


def pack(batch: dict[str, list[tuple[str, str, str]]]) -> dict:
    out = {}
    for word, ex in batch.items():
        validate(word, ex)
        out[word] = {"examples": [{"en": e, "cn": c, "sense": s} for e, c, s in ex]}
    return out


def load_pending(num: int) -> list[str]:
    rows = json.loads((HERE / f"pending_{num:03d}.json").read_text(encoding="utf-8"))
    return [r["word"] for r in rows]


def check_coverage(num: int, data: dict[str, list]) -> None:
    pending = load_pending(num)
    got = set(data.keys())
    missing = [w for w in pending if w not in got]
    extra = [w for w in got if w not in pending]
    if missing or extra:
        raise SystemExit(f"batch {num}: missing={missing} extra={extra}")


# fmt: off
B040 = {
"parking": [
("Dad paid for parking before lunch.", "午饭前爸爸付了停车费。", "停车"),
("Our car waits in the parking garage.", "我们的车在停车库里等。", "停车"),
("Signs show where parking is allowed.", "标志示哪里可以停车。", "停车"),
],
"ambulance": [
("An ambulance rushed past our bus.", "一辆救护车飞快地超过我们的公交车。", "救护车"),
("Lights flashed on the ambulance roof.", "救护车顶上灯在闪。", "救护车"),
("Nurses met the ambulance at the gate.", "护士在门口接应救护车。", "救护车"),
],
"progress": [
("I made progress on my puzzle today.", "今天我的拼图有进展了。", "进步"),
("Slow progress is still good progress.", "慢进步也是进步。", "进步"),
("The chart shows our reading progress.", "图表显示我们的阅读进步。", "进步"),
],
"unusual": [
("An unusual bird landed on the fence.", "一只不寻常的鸟落在栅栏上。", "不平常的"),
("Today felt unusual because school ended early.", "今天很不寻常因为放学很早。", "少有的"),
("Grandpa told an unusual story at dinner.", "爷爷晚饭讲了个少见的故事。", "不平常的"),
],
"stairs": [
("Hold the rail on the stairs.", "上楼梯要扶扶手。", "楼梯"),
("Boots echoed on the wooden stairs.", "靴子在木楼梯上咚咚响。", "楼梯"),
("Carry boxes carefully down the stairs.", "搬箱子下楼梯要小心。", "楼梯"),
],
"campaign": [
("Our class joined a recycling campaign.", "我们班参加了回收活动。", "活动"),
("Posters hung for the safety campaign.", "安全活动的海报挂好了。", "运动"),
("The campaign taught us to save water.", "这次活动教我们节水。", "活动"),
],
"reporter": [
("A reporter asked questions after the game.", "赛后记者采访提问。", "记者"),
("The reporter wrote about the school fair.", "记者写了学校义卖会的新闻。", "记者"),
("She wants to be a reporter someday.", "她有一天想当记者。", "记者"),
],
"equipment": [
("We cleaned sports equipment after gym.", "体育课后我们擦了器材。", "装备"),
("Camping equipment filled two big bags.", "露营装备装了两大袋。", "配备"),
("Lab equipment stays in the red box.", "实验器材放在红盒子里。", "装备"),
],
"mass": [
("A mass of clouds hid the sun.", "一大团云遮住了太阳。", "团"),
("Snow formed a mass by the door.", "门边堆了一大团雪。", "块"),
("Mix the dough into one soft mass.", "把面团揉成一团。", "团"),
],
"alien": [
("The hero met a friendly alien in space.", "英雄在太空遇到友善外星人。", "外星人"),
("An alien plant grew in the story.", "故事里长了一棵外来植物。", "外国的"),
("Alien words sounded strange to him.", "外语对他来说听起来很奇怪。", "外国的"),
],
"route": [
("Our bus route passes the lake.", "公交路线经过湖边。", "路线"),
("Dad marked the hiking route in blue.", "爸爸用蓝笔标了徒步路线。", "路程"),
("Take the shorter route home today.", "今天走更近的路回家。", "路线"),
],
"defend": [
("Goalies defend the net in hockey.", "冰球守门员防守球门。", "防守"),
("She spoke up to defend her friend.", "她站出来为朋友说话。", "辩护"),
("Tall walls defend the castle in tales.", "故事里高墙守护着城堡。", "保卫"),
],
"magazine": [
("I read a nature magazine at the library.", "我在图书馆读自然杂志。", "杂志"),
("Her photo appeared in the school magazine.", "她的照片上了校刊。", "杂志"),
("Dad flipped through a cooking magazine.", "爸爸翻看烹饪杂志。", "杂志"),
],
"rude": [
("Pointing at people is rude in class.", "课堂上指指点点很无礼。", "粗鲁的"),
("He apologized for his rude words.", "他为无礼的话道歉了。", "无礼的"),
("Whisper instead of rude shouts.", "别粗鲁大叫，轻轻说。", "粗鲁的"),
],
"merry": [
("Merry laughter filled the holiday room.", "节日房间里充满欢乐笑声。", "愉快的"),
("They sang a merry tune together.", "他们一起唱轻快的曲子。", "愉快的"),
("A merry crowd danced at the party.", "聚会上欢乐的人群在跳舞。", "愉快的"),
],
"zone": [
("Stay inside the safe play zone.", "待在安全游戏区内。", "地带"),
("The quiet zone is near the library.", "安静区在图书馆旁。", "区域"),
("Trucks cannot enter this pedestrian zone.", "卡车不能进步行区。", "地带"),
],
"senior": [
("A senior student helped us find rooms.", "高年级学生帮我们找教室。", "高年级的"),
("Senior classes start earlier on Mondays.", "毕业班周一开课更早。", "高级的"),
("She joined the senior choir this year.", "她今年加入了高年级合唱团。", "高年级"),
],
"freeze": [
("Puddles freeze on cold winter nights.", "冬夜水坑会结冰。", "结冰"),
("Water will freeze if it stays cold.", "一直冷的话水会结冰。", "冻结"),
("Cover pipes so they do not freeze.", "包住水管免得冻裂。", "结冰"),
],
"emperor": [
("The emperor wore a golden crown in art.", "画里皇帝戴着金冠。", "皇帝"),
("Stories describe an emperor and dragons.", "故事里有皇帝和龙。", "君主"),
("The museum showed an emperor's robe.", "博物馆展了龙袍。", "皇帝"),
],
"incident": [
("A small incident made us late.", "小意外让我们迟到了。", "事件"),
("Teachers handled the incident calmly.", "老师冷静处理了那件事。", "事变"),
("Report any incident to the office.", "有事要向办公室报告。", "事件"),
],
"snake": [
("A snake slid across the warm path.", "一条蛇滑过晒暖的小路。", "蛇"),
("Zookeepers give food to the snake weekly.", "饲养员每周喂蛇。", "蛇"),
("Draw a green snake in your notebook.", "在笔记本上画条绿蛇。", "蛇"),
],
"mexico": [
("Mexico lies south of the United States.", "墨西哥在美国南边。", "墨西哥"),
("We tried tacos from Mexico last week.", "上周我们吃了墨西哥塔可。", "墨西哥"),
("Maps show deserts in parts of Mexico.", "地图标出墨西哥的沙漠。", "墨西哥"),
],
"actor": [
("The actor bowed after the play ended.", "话剧结束演员鞠躬。", "男演员"),
("An actor learns many lines by heart.", "演员要背很多台词。", "男演员"),
("My uncle works as a movie actor.", "舅舅是电影演员。", "男演员"),
],
"newspaper": [
("Grandpa reads the newspaper every morning.", "爷爷每天早晨看报。", "报纸"),
("Fold the newspaper before recycling it.", "回收前先把报纸折好。", "报纸"),
("Headlines on the newspaper were huge today.", "今天报纸标题很大。", "报纸"),
],
"sentence": [
("Write one clear sentence about your day.", "写一句清楚的话说说今天。", "句子"),
("Each sentence starts with a capital letter.", "每个句子以大写字母开头。", "句子"),
("Read the last sentence again, please.", "请再读最后一句。", "句子"),
],
"leading": [
("She took a leading role in the play.", "她在戏里演主角。", "领导的"),
("The leading horse jumped the fence first.", "领头的马先跃过栅栏。", "领先的"),
("Our team holds a leading score now.", "我们队现在分数领先。", "领先的"),
],
"friendly": [
("A friendly dog wagged its tail.", "友好的狗摇着尾巴。", "友好的"),
("Friendly notes made her smile.", "友善的纸条让她笑了。", "友好的"),
("Be friendly to new classmates.", "对新同学要友好。", "友好的"),
],
"anger": [
("Deep breaths can calm your anger.", "深呼吸能平息怒气。", "愤怒"),
("He talked through his anger with Dad.", "他和爸爸聊开了心里的气。", "怒"),
("Anger faded after they said sorry.", "道歉后怒气消了。", "愤怒"),
],
"spy": [
("Binoculars help you spy birds far away.", "望远镜帮你看远处的鸟。", "侦察"),
("Hide and spy is our favorite game.", "躲藏侦察是我们爱玩的游戏。", "侦察"),
("Do not spy on private chats.", "别偷看别人的私聊。", "侦察"),
],
"sharp": [
("Use sharp scissors with adult help.", "用剪刀要有大人帮忙。", "锋利的"),
("The hawk has sharp eyes for mice.", "鹰为捕鼠眼睛很锐利。", "敏锐的"),
("A sharp turn slowed the cyclists.", "急转弯让骑车的人慢下来。", "急剧的"),
],
"shadow": [
("Your shadow stretches long at sunset.", "日落时影子拉得很长。", "影子"),
("Puppets danced in the lamp shadow.", "木偶在灯影里跳舞。", "影子"),
("Clouds made a shadow on the grass.", "云在草地上投下阴影。", "影子"),
],
"elevator": [
("Press the button to call the elevator.", "按按钮叫电梯。", "电梯"),
("The elevator dinged on the third floor.", "电梯在三楼叮一声到了。", "电梯"),
("Strollers fit fine inside the elevator.", "婴儿车进电梯没问题。", "电梯"),
],
"kingdom": [
("Fairy tales often mention a kingdom.", "童话里常提到王国。", "王国"),
("Maps show rivers across the kingdom.", "地图上有王国的河流。", "王国"),
("The king rules the tiny kingdom kindly.", "国王仁慈地统治小王国。", "王国"),
],
"wave": [
("She gave a quick wave goodbye.", "她快速挥手告别。", "挥手"),
("Huge waves crashed on the rocks.", "大浪拍在礁石上。", "波浪"),
("Wheat fields wave in the summer wind.", "麦浪在夏风中起伏。", "起伏"),
("Dad will wave from the station platform.", "爸爸会在站台挥手。", "挥手示意"),
],
"attitude": [
("A positive attitude helps hard homework.", "积极态度让难作业好做。", "态度"),
("Change your attitude and try again.", "换种态度再试一次。", "态度"),
("Coaches praise good attitude more than wins.", "教练更看重好态度。", "态度"),
],
"negative": [
("Do not use negative words about yourself.", "别用否定的话说自己。", "否定的"),
("His negative mood improved after a walk.", "散步后坏心情好了些。", "消极的"),
("Cross out the negative answer on the sheet.", "把卷子上错的选项划掉。", "否定的"),
],
"screen": [
("Birds flew across the movie screen.", "鸟飞过电影银幕。", "幕"),
("Lower the screen time before bed.", "睡前要少看屏幕。", "屏"),
("Fingerprints smudged the tablet screen.", "平板屏幕沾了指纹。", "屏"),
],
"bored": [
("I felt bored until friends arrived.", "朋友来之前我觉得无聊。", "无聊的"),
("Bored kids asked to play outside.", "无聊的孩子想出去玩。", "无趣的"),
("Books chase bored feelings away fast.", "书很快赶走无聊感。", "无聊的"),
],
"similar": [
("Our jackets look similar in color.", "我们的夹克颜色很像。", "相似的"),
("Similar shapes filled the math worksheet.", "数学卷上都是相似图形。", "相似的"),
("Twins have similar laughs.", "双胞胎笑声很像。", "相似的"),
],
"understanding": [
("Thank you for your understanding today.", "谢谢今天的体谅。", "谅解"),
("Deep understanding takes time and practice.", "深刻理解要花功夫。", "理解"),
("Her understanding smile calmed the room.", "她理解的微笑让教室安静了。", "理解"),
],
}

B041 = {
"chain": [
("A metal chain locked the old gate.", "金属链锁住了旧门。", "链"),
("Snow chains help tires grip ice.", "防滑链帮轮胎抓住冰面。", "链"),
("Paper clips form a tiny chain.", "回形针连成了小链子。", "链"),
],
"collect": [
("We collect stamps on rainy days.", "雨天我们集邮。", "收集"),
("Bins collect leaves each fall.", "桶秋天收集落叶。", "收集"),
("She will collect data for science.", "她要为科学收集数据。", "收集"),
],
"writer": [
("The writer signed books at the fair.", "作家在义卖会签书。", "作家"),
("A good writer reads every day.", "好作家每天都读书。", "作者"),
("Our guest writer visits Friday.", "客座作家周五来访。", "作家"),
],
"empire": [
("Rome built a huge ancient empire.", "罗马建了庞大古代帝国。", "帝国"),
("Maps show borders of the empire.", "地图标出帝国边界。", "帝国"),
("Stories describe life in the empire.", "故事描述帝国里的生活。", "帝国"),
],
"international": [
("Our school joined an international pen club.", "我们学校加入国际笔友社。", "国际的"),
("International flags hung in the hall.", "大厅挂了各国国旗。", "国际的"),
("They flew on an international flight.", "他们乘国际航班。", "国际的"),
],
"hire": [
("Dad will hire a truck for moving.", "搬家时爸爸租一辆卡车。", "租用"),
("Camps hire coaches each summer.", "夏令营每年雇教练。", "雇用"),
("We hire bikes by the river.", "我们在河边租自行车。", "租用"),
],
"hug": [
("Grandma gave me a warm hug.", "奶奶给了我温暖的拥抱。", "拥抱"),
("A quick hug cheered her up.", "一个拥抱让她开心了。", "拥抱"),
("Friends hug after winning games.", "赢了比赛朋友互相拥抱。", "拥抱"),
],
"design": [
("Her design uses bright bold lines.", "她的设计用明亮粗线。", "设计"),
("We design posters for the fair.", "我们为义卖设计海报。", "设计"),
("The bike design looks very sleek.", "这款自行车设计很流畅。", "设计"),
],
"movement": [
("Slow movement keeps the soup steady.", "慢慢动使汤不洒。", "移动"),
("Watch the clock movement tick softly.", "看钟表机芯轻轻滴答。", "机芯"),
("Dance class teaches smooth movement.", "舞蹈课教柔顺动作。", "运动"),
],
"thunder": [
("Thunder rumbled after the lightning.", "闪电后雷声隆隆。", "雷"),
("Dogs hide when thunder starts.", "打雷时狗会躲起来。", "雷"),
("Far thunder means rain is coming.", "远处雷声意味着要下雨。", "雷"),
],
"object": [
("Name one object in the bag.", "说出袋里的一样东西。", "物体"),
("The museum object sat behind glass.", "博物馆展品在玻璃后。", "物品"),
("Our team object is the red flag.", "我们队目标是红旗。", "目标"),
],
"politics": [
("Politics means how leaders make rules.", "政治指领导人如何定规则。", "政治"),
("We learned politics in social studies.", "社会课学了政治。", "政治"),
("Politics talks about fair laws.", "政治讨论公平的法律。", "政治"),
],
"climb": [
("Monkeys climb tall trees easily.", "猴子轻松爬高树。", "爬"),
("Climb three steps at a time.", "一次爬三级台阶。", "爬"),
("We climb hills on field trips.", "郊游时我们爬山。", "爬"),
],
"conference": [
("Teachers held a short conference today.", "老师今天开了短会。", "会议"),
("Our team joined a video conference.", "我们队参加视频会议。", "会议"),
("Parent conference night is next week.", "下周是家长会。", "会议"),
],
"provide": [
("Libraries provide free books for kids.", "图书馆为孩子们提供免费书。", "提供"),
("Cooks provide meals at camp.", "厨师在营地供餐。", "提供"),
("Trees provide shade in summer.", "夏天树提供荫凉。", "提供"),
],
"seek": [
("Owls seek mice at night.", "猫头鹰夜间找老鼠。", "寻找"),
("Seek help if you feel lost.", "迷路就求助。", "寻找"),
("Scientists seek answers through tests.", "科学家通过实验找答案。", "寻找"),
],
"earn": [
("You earn tokens for kind acts.", "善行可以赚代币。", "赚"),
("She will earn a badge soon.", "她快拿到徽章了。", "赚"),
("Bakers earn money selling bread.", "面包师靠卖面包赚钱。", "赚得"),
],
"trash": [
("Empty trash before raccoons visit.", "浣熊来前倒垃圾。", "垃圾"),
("Sort trash into blue and green bins.", "把垃圾分类进蓝绿桶。", "垃圾"),
("Wind blew trash across the yard.", "风把垃圾吹过院子。", "垃圾"),
],
"valley": [
("A river runs through the valley.", "河穿山谷而过。", "山谷"),
("Fog filled the valley at dawn.", "黎明时山谷满是雾。", "山谷"),
("Farmers grow corn in the valley.", "农民在山谷种玉米。", "山谷"),
],
"fashion": [
("Winter fashion includes thick scarves.", "冬季流行厚围巾。", "时装"),
("She drew fashion sketches in art.", "美术课她画时装图。", "流行款式"),
("Old fashion returns every decade.", "旧款式每十年又流行。", "时兴式样"),
],
"prize": [
("First prize was a shiny trophy.", "一等奖是闪亮奖杯。", "奖品"),
("She won a prize for poetry.", "她诗赛得了奖。", "奖品"),
("Grand prize tickets sold out fast.", "大奖券很快卖光。", "奖品"),
],
"debt": [
("Paying back debt takes patience.", "还债要有耐心。", "债务"),
("He cleared his small library debt.", "他还清了图书馆小欠款。", "债务"),
("Save coins to avoid big debt.", "存钱避免欠大笔债。", "债务"),
],
"wire": [
("A thin wire holds the picture.", "细线挂着画。", "电线"),
("Wire fences keep sheep together.", "铁丝网让羊待在一起。", "铁丝"),
("Strip the wire before recycling metal.", "回收金属前剥掉线皮。", "电线"),
],
"approach": [
("Our approach to math uses games.", "我们学数学用游戏法。", "方法"),
("Winter approach brings colder mornings.", "冬天临近早晨更冷。", "临近"),
("Take a gentle approach with shy kids.", "对害羞孩子要温和。", "方法"),
],
"percent": [
("Ten percent means one of ten.", "百分之十是十分之一。", "百分比"),
("Half is fifty percent in math class.", "数学课里一半是百分之五十。", "百分率"),
("Rain chance is thirty percent today.", "今天下雨概率百分之三十。", "百分比"),
],
"tail": [
("The dog wagged its tail happily.", "狗高兴摇尾巴。", "尾巴"),
("Comets have a long bright tail.", "彗星有明亮长尾。", "尾巴"),
("Tail feathers help birds steer.", "尾羽帮鸟转向。", "尾巴"),
],
"education": [
("Good education opens many doors.", "好教育打开许多门。", "教育"),
("Education starts with curious questions.", "教育从好奇提问开始。", "教育"),
("Free education helps every child.", "免费教育帮每个孩子。", "教育"),
],
"library": [
("Borrow books from the town library.", "从镇图书馆借书。", "图书馆"),
("Library cards are free for kids.", "儿童图书馆证免费。", "图书馆"),
("Quiet rules protect the library space.", "安静规则保护图书馆。", "图书馆"),
],
"tank": [
("Fish swim inside the glass tank.", "鱼在玻璃缸里游。", "鱼缸"),
("The army tank rolled in parade.", "坦克在游行中开动。", "坦克"),
("Water tank holds rain for plants.", "水箱存雨浇灌植物。", "水箱"),
],
"authority": [
("Bus drivers have road authority here.", "公交司机在这里有路权。", "权力"),
("Ask authority figures when unsure.", "不确定就问有权威的人。", "管辖权"),
("The mayor holds city authority.", "市长拥有城市管理权。", "权力"),
],
"failure": [
("Failure teaches us to try again.", "失败教我们再试。", "失败"),
("One failure does not end dreams.", "一次失败不会终结梦想。", "失败"),
("They learned from engine failure drills.", "他们从引擎故障演练学习。", "失败"),
],
"glory": [
("Team glory came after hard practice.", "刻苦训练后队伍获荣耀。", "光荣"),
("Medals represent glory for athletes.", "奖牌代表运动员荣誉。", "荣誉"),
("Sunset glory painted clouds gold.", "日落辉煌把云染金。", "光荣"),
],
"agency": [
("The travel agency booked our tickets.", "旅行社订了我们的票。", "代理"),
("A news agency sent the reporter.", "通讯社派来了记者。", "中介"),
("Rescue agency teams search mountains.", "救援机构搜山。", "代理"),
],
"border": [
("Flowers border the garden path.", "花镶在花园小路两边。", "边缘"),
("Passport checks happen at the border.", "边境要查护照。", "边界"),
("A blue border frames the poster.", "海报有蓝色边框。", "边"),
],
"rope": [
("Tug the rope on count three.", "数到三拉绳子。", "绳"),
("Thick rope tied the sail tight.", "粗绳把帆绑紧。", "绳索"),
("Climb the rope in gym class.", "体育课爬绳。", "绳"),
],
"reputation": [
("Kind acts build a good reputation.", "善行建立好名声。", "名誉"),
("The café has a sweet reputation.", "这家咖啡馆名气很好。", "名声"),
("Guard your reputation by telling truth.", "说实话维护名誉。", "名誉"),
],
"yard": [
("Kids play tag in the yard.", "孩子在院子玩捉人。", "院子"),
("Measure the yard before planting trees.", "种树前量院子。", "院子"),
("Snow covered the whole yard overnight.", "雪一夜盖满院子。", "院子"),
],
"lack": [
("Lack of sleep makes me yawn.", "缺觉让我打哈欠。", "缺乏"),
("There is no lack of books here.", "这里一点也不缺书。", "缺乏"),
("Lack of rain dried the pond.", "少雨让池塘干了。", "缺乏"),
],
"actual": [
("The actual size surprised us all.", "实际大小让我们惊讶。", "实际的"),
("Show actual photos, not cartoons.", "要真实照片不要卡通。", "真实的"),
("Actual snow fell in April once.", "四月曾下过真雪。", "实际的"),
],
"mental": [
("Mental math saves time in shops.", "心算在商店省时间。", "精神的"),
("Take mental breaks between hard tasks.", "难任务间做精神休息。", "心理的"),
("Puzzles give mental exercise daily.", "拼图每天锻炼脑力。", "精神的"),
],
}

B042 = {
"salt": [
("Sprinkle salt on hot popcorn.", "热爆米花撒点盐。", "盐"),
("Add salt slowly while stirring soup.", "搅汤时慢慢加盐。", "盐"),
("Too much salt makes chips salty.", "盐太多薯片会咸。", "盐"),
],
"flesh": [
("Peach flesh is soft and juicy.", "桃肉软嫩多汁。", "肉"),
("The hurt flesh healed after rest.", "休息后伤口长好。", "肉"),
("Orange flesh brightens the fruit salad.", "橙子肉让水果沙拉更亮。", "果肉"),
],
"secure": [
("Lock the door to stay secure.", "锁门才安全。", "安全的"),
("A secure knot held the package.", "牢结挂住了包裹。", "牢固的"),
("Secure your helmet before biking.", "骑车前系好头盔。", "使安全"),
],
"federal": [
("Federal parks protect wild animals.", "国家公园保护野生动物。", "联邦的"),
("Federal mail trucks are blue and white.", "联邦邮车蓝白相间。", "联邦的"),
("They studied federal holidays in class.", "课上学习了联邦假日。", "联邦的"),
],
"sand": [
("Sand stuck to our wet shoes.", "沙黏在湿鞋上。", "沙"),
("Build a castle from damp sand.", "用湿沙建城堡。", "沙"),
("Desert sand shifts in strong wind.", "沙漠沙被强风刮走。", "沙"),
],
"reward": [
("Her reward was extra story time.", "她的奖励是多讲故事。", "报酬"),
("Finish chores, then choose a reward.", "做完家务选奖励。", "奖赏"),
("Kindness is its own quiet reward.", "善良本身就是回报。", "回报"),
],
"theater": [
("We whisper inside the dark theater.", "黑暗剧院里要轻声。", "剧场"),
("Theater lights dim before the show.", "开演前剧场灯变暗。", "戏院"),
("School theater club meets on Tuesdays.", "学校戏剧社周二活动。", "剧场"),
],
"commit": [
("Commit to practice every morning.", "承诺每天早晨练习。", "承诺"),
("Teams commit to fair play rules.", "队伍承诺遵守公平规则。", "履行"),
("I commit ten minutes to reading.", "我每天读十分钟。", "致力于"),
],
"extraordinary": [
("An extraordinary rainbow arced over town.", "罕见的彩虹架在城市上。", "非凡的"),
("She has extraordinary patience with pups.", "她对小狗格外有耐心。", "非凡的"),
("Extraordinary fossils filled the museum hall.", "博物馆满厅非凡化石。", "非凡的"),
],
"opposite": [
("Sit opposite your partner at chess.", "下棋坐在对手对面。", "对面"),
("Hot and cold are opposite feelings.", "冷热是相反感觉。", "相反的"),
("Walk opposite traffic on narrow roads.", "窄路要迎向车流走。", "对面"),
],
"chat": [
("Let us chat after lunch outside.", "午饭后外面聊聊天。", "聊天"),
("They chat softly on the bus.", "他们在公车上轻声聊。", "闲谈"),
("Online chat ended at nine tonight.", "网上聊天今晚九点结束。", "聊天"),
],
"bay": [
("Boats rest in the quiet bay.", "船停在安静的海湾。", "海湾"),
("The bay water shimmered at noon.", "正午海湾水闪光。", "海湾"),
("Gulls circle above the sandy bay.", "海鸥在沙湾上空盘旋。", "海湾"),
],
"slip": [
("Do not slip on the wet floor.", "别在湿地上滑倒。", "滑倒"),
("One slip on ice hurts knees.", "在冰上滑倒会伤膝。", "滑倒"),
("Kids slip notes into lockers sometimes.", "孩子有时塞纸条进储物柜。", "悄悄放"),
],
"disappointed": [
("I felt disappointed when rain came.", "下雨时我有点失望。", "失望的"),
("Disappointed fans still clapped politely.", "失望的球迷仍礼貌鼓掌。", "失望的"),
("Do not stay disappointed for long.", "别失望太久。", "失望的"),
],
"background": [
("Mountains form background in the photo.", "照片背景是山。", "背景"),
("Quiet music played in the background.", "背景响起轻音乐。", "背景"),
("Check background colors before printing.", "打印前看背景色。", "背景"),
],
"garbage": [
("Garbage day is every Wednesday here.", "这里周三收垃圾。", "垃圾"),
("Seal garbage bags to stop smells.", "扎紧垃圾袋防味。", "垃圾"),
("Raccoons knock over garbage cans sometimes.", "浣熊有时推翻垃圾桶。", "垃圾"),
],
"panic": [
("Stay calm; do not panic in drills.", "演练时别惊慌。", "恐慌"),
("Sudden panic faded after deep breaths.", "深呼吸后突发惊慌消退。", "恐慌"),
("Loud bangs caused brief panic inside.", "巨响引起一阵恐慌。", "惊慌"),
],
"belt": [
("Tighten your seat belt before driving.", "开车前系紧安全带。", "安全带"),
("A leather belt held his shorts up.", "皮带提住他的短裤。", "皮带"),
("Corn belt farms stretch for miles.", "玉米带农场延绵数英里。", "地带"),
],
"agreement": [
("Both sides signed the agreement today.", "双方今天签了协议。", "协议"),
("Nodding shows agreement in our club.", "在我们俱乐部点头表示同意。", "一致"),
("The agreement ends the long debate.", "协议结束长期争论。", "协议"),
],
"ability": [
("Her ability to spell improved fast.", "她拼写能力提高很快。", "能力"),
("Testing shows reading ability each term.", "每学期测阅读能力。", "能力"),
("Practice builds ability over many weeks.", "多周练习培养能力。", "能耐"),
],
"culture": [
("Food tells stories about local culture.", "食物讲述当地文化。", "文化"),
("Learn culture through songs and dance.", "用歌舞了解文化。", "文明"),
("Respect culture when visiting new places.", "去新地方要尊重文化。", "文化"),
],
"task": [
("Today's task is labeling plant pots.", "今天任务是给花盆贴标。", "任务"),
("Finish one task before starting another.", "完成一项再开始下一项。", "任务"),
("Team tasks need clear shared goals.", "团队任务要有共同目标。", "任务"),
],
"solid": [
("Ice is solid water below zero.", "零下水是固态。", "固体的"),
("Build a solid tower from blocks.", "用积木搭稳固塔。", "坚实的"),
("Solid lines mean do not cross.", "实线表示不能越线。", "实心的"),
],
"doll": [
("The doll wore a tiny red hat.", "娃娃戴小红帽。", "洋娃娃"),
("She stitched clothes for her doll.", "她给娃娃缝衣服。", "洋娃娃"),
("Doll house furniture fit perfectly inside.", "娃娃家家具刚好合适。", "洋娃娃"),
],
"intend": [
("I intend to finish my comic.", "我打算画完漫画。", "打算"),
("They intend to plant trees Saturday.", "他们周六打算种树。", "想要"),
("What do you intend to cook tonight?", "今晚你打算做什么？", "打算"),
],
"district": [
("Our school district shares one bus.", "我们学区共用一辆校巴。", "地区"),
("The art district has bright murals.", "艺术区有鲜艳壁画。", "区域"),
("District maps hang in the office.", "办公室挂着区域地图。", "区域"),
],
"ignore": [
("Do not ignore smoke alarms ever.", "绝不能忽视烟雾报警。", "忽视"),
("He tried to ignore the noisy fly.", "他试着不理吵闹的苍蝇。", "不理会"),
("Do not ignore hints from sad friends.", "别忽视难过朋友的暗示。", "忽视"),
],
"useful": [
("A flashlight is useful during outages.", "停电时手电很有用。", "有用的"),
("Useful tips came from the coach.", "教练给了实用建议。", "有益的"),
("This map is useful for hiking trails.", "这地图对徒步很有用。", "有用的"),
],
"attempt": [
("First attempt missed; second try worked.", "第一次没中；第二次成功。", "尝试"),
("She will attempt the high jump tomorrow.", "她明天试跳高。", "试图"),
("Every attempt brings you closer success.", "每次尝试更接近成功。", "努力"),
],
"guarantee": [
("Labels guarantee eggs stay fresh weeks.", "标签保证鸡蛋数周新鲜。", "保证"),
("No one can guarantee perfect weather.", "没人能保证完美天气。", "保证"),
("Shops guarantee refunds with receipts.", "有收据商店保证退款。", "担保"),
],
"gather": [
("Gather leaves into brown paper bags.", "把叶子集进纸袋。", "收集"),
("Birds gather twigs for spring nests.", "鸟收集枝条筑巢。", "聚集"),
("Families gather for dinner on Sundays.", "周日家人聚餐。", "聚集"),
],
"policy": [
("School policy bans phones in class.", "校规上课禁手机。", "政策"),
("Read the library policy on fines.", "读图书馆罚款规定。", "方针"),
("New policy keeps halls quieter at lunch.", "新规让午餐走廊更静。", "政策"),
],
"maid": [
("The hotel maid changed our sheets.", "酒店服务员换了床单。", "女仆"),
("Kind maid stories appear in old tales.", "童话里有善良的侍女。", "女仆"),
("The hotel maid uses a small robot.", "酒店女仆用小机器人打扫。", "女仆"),
],
"childhood": [
("Childhood memories smell like fresh bread.", "童年记忆像新面包香。", "童年"),
("Photos show her happy childhood summers.", "照片里有快乐童年暑假。", "童年时期"),
("Save toys from your childhood carefully.", "小心收好童年玩具。", "童年"),
],
"bow": [
("Tie a bow on the gift box.", "礼物盒上打个蝴蝶结。", "蝴蝶结"),
("Violinists bow after each song ends.", "小提琴手每曲结束鞠躬。", "鞠躬"),
("The bow of the ship cut waves.", "船头劈开浪花。", "船头"),
],
"chick": [
("A chick pecked seeds beside the hen.", "小鸡在母鸡旁啄种子。", "小鸡"),
("Fluffy chicks huddled under the lamp.", "毛茸茸小鸡挤在灯下。", "小鸡"),
("Name each chick with a color tag.", "用色标给每只小鸡命名。", "小鸡"),
],
"disaster": [
("The drill practiced for fire disaster.", "演练练习火灾灾难应对。", "灾难"),
("A small spill is not a disaster.", "小洒漏不算灾难。", "灾难"),
("Disaster kits hold food and water.", "应急包装食物和水。", "灾祸"),
],
"revolution": [
("The story told of a quiet revolution.", "故事讲到一场悄悄变革。", "革命"),
("Wheels spin one full revolution slowly.", "轮子慢慢转一整圈。", "旋转"),
("Industrial revolution changed how cloth was made.", "工业革命改变了制衣方式。", "革命"),
],
"online": [
("We met our tutor online today.", "今天我们在网上见导师。", "在线"),
("Online games pause at dinner time.", "在线游戏晚饭时暂停。", "在线的"),
("Check online hours before visiting clinic.", "看诊前查网上营业时间。", "在线"),
],
"heavily": [
("Snow fell heavily through the night.", "雪整夜下得很大。", "大量地"),
("Rain heavily soaked the soccer field.", "大雨浸透了球场。", "猛烈地"),
("He breathed heavily after the race.", "赛后他喘得很厉害。", "沉重地"),
],
}

B043 = {
"coincidence": [
("What a coincidence to meet twice!", "一天遇见两次真巧！", "巧合"),
("By coincidence we chose the same book.", "碰巧我们选了同一本书。", "巧合"),
("Strange coincidence made us laugh.", "奇怪的巧合让我们笑了。", "巧合"),
],
"perform": [
("Puppets perform behind the small stage.", "木偶在小舞台后面表演。", "表演"),
("Birds perform dances to find mates.", "鸟跳舞来吸引伴侣。", "做"),
("Musicians perform songs at the fair.", "音乐家在义卖会演奏。", "履行"),
],
"thin": [
("Thin ice cracks under heavy boots.", "薄冰承不住重靴子。", "薄的"),
("She wore a thin jacket in spring.", "春天她穿薄夹克。", "瘦的"),
("Draw thin lines with a sharp pencil.", "用尖铅笔画细线。", "细的"),
],
"identity": [
("Your student identity card has a photo.", "学生证上有照片。", "身份"),
("Masks hide identity in the play.", "戏里面具隐藏身份。", "身份"),
("Be proud of your cultural identity.", "为你的文化身份自豪。", "身份"),
],
"potential": [
("Every seed holds growth potential.", "每颗种子都有生长潜能。", "潜能"),
("Coaches see potential in shy players.", "教练在害羞队员身上看到潜力。", "潜力"),
("Study unlocks your learning potential.", "学习释放你的学习潜力。", "潜能"),
],
"committee": [
("The safety committee meets after lunch.", "安全委员会午饭后开会。", "委员会"),
("Kids joined the green committee today.", "孩子今天加入环保委员会。", "委员会"),
("Committee members planned the spring fair.", "委员们策划春季义卖。", "委员会"),
],
"dozen": [
("A dozen eggs fit the carton.", "一打鸡蛋装进蛋盒。", "十二个"),
("She baked a dozen cookies yesterday.", "她昨天烤了一打饼干。", "一打"),
("Two dozen chairs lined the hall.", "两打椅子排在大厅。", "十二个"),
],
"advance": [
("Technology advance helps doctors treat faster.", "技术进步帮医生更快治疗。", "发展"),
("Scouts advance after passing tests.", "童子军考试通过后晋级。", "前进"),
("Advance tickets sold out by noon.", "预售票中午就卖光。", "预先"),
],
"hunter": [
("The hunter tracked deer in stories.", "故事里猎人追踪鹿。", "猎人"),
("Owls are night hunters of mice.", "猫头鹰夜间捕鼠。", "猎人"),
("The hunter returned before dark rain.", "猎人在黑雨前归来。", "猎人"),
],
"latest": [
("The latest comic arrived at the shop.", "最新漫画到了书店。", "最近的"),
("Check the latest weather on radio.", "听广播查最新天气。", "最新的"),
("Her latest drawing shows a blue whale.", "她最新画作是蓝鲸。", "最近的"),
],
"swing": [
("Kids line up for the playground swing.", "孩子排队玩秋千。", "秋千"),
("Branches swing in the windy storm.", "大风里树枝摇摆。", "摇摆"),
("Bats swing hard at baseball practice.", "棒球练习里球棒猛挥。", "挥动"),
],
"capital": [
("Beijing is the capital of China.", "北京是中国的首都。", "首都"),
("Use a capital letter at sentence start.", "句首用大写字母。", "大写"),
("They toured the old capital buildings.", "他们参观了旧都建筑。", "首都"),
],
"dirt": [
("Dirt clung to our soccer cleats.", "泥土沾在足球鞋上。", "泥土"),
("Wash dirt off hands before snacks.", "吃点心前洗掉污垢。", "污垢"),
("Worms live in soft garden dirt.", "蚯蚓住在松软的园土里。", "泥土"),
],
"whistle": [
("The coach blew a sharp whistle.", "教练吹了声尖哨。", "口哨"),
("Birds whistle sweet songs at dawn.", "鸟儿黎明吹出甜美哨音。", "哨声"),
("A tin whistle joined the folk band.", "锡哨加入了民间乐队。", "口哨"),
],
"urgent": [
("Urgent messages blink on the screen.", "紧急消息在屏幕上闪。", "紧急的"),
("An urgent knock came at midnight.", "午夜传来急促敲门声。", "紧急的"),
("Finish urgent homework before TV time.", "看电视前做完急作业。", "紧急的"),
],
"explanation": [
("Her explanation cleared up the puzzle.", "她的解释解开了谜题。", "解释"),
("Draw a diagram as your explanation.", "用图作说明。", "说明"),
("Thanks for the simple explanation, Dad.", "谢谢爸爸简单讲解。", "解释"),
],
"unique": [
("Each snowflake looks unique up close.", "近看每片雪花都独特。", "独特的"),
("Your voice is unique like a fingerprint.", "你的声音像指纹般独特。", "独特的"),
("We found a unique shell on shore.", "我们在岸边找到罕见贝壳。", "稀罕的"),
],
"billion": [
("A billion stars fill the night sky.", "夜空有十亿颗星星。", "十亿"),
("Counting to a billion takes years.", "数到十亿要好多年。", "十亿"),
("Earth holds more than seven billion people.", "地球有七十多亿人。", "十亿"),
],
"production": [
("The class production runs Friday night.", "班级演出周五晚上。", "成果"),
("Toy production uses molds and paint.", "玩具生产用模具和漆。", "生产"),
("Honey production slows in cold weather.", "天冷时产蜜变慢。", "生产"),
],
"slave": [
("History books explain the ancient slave trade.", "历史书讲古代奴隶贸易。", "奴隶"),
("No one should live as a slave.", "任何人都不该为奴。", "奴隶"),
("The story freed a kind slave hero.", "故事解放了善良的奴隶英雄。", "奴隶"),
],
"cruel": [
("Cruel words can hurt for days.", "刻薄话能伤人多日。", "残酷的"),
("Never be cruel to small animals.", "别对小动物残忍。", "残忍的"),
("The cruel storm broke many branches.", "残酷风暴折断许多树枝。", "残酷的"),
],
"mask": [
("Wear a mask during dusty cleanup.", "除尘时戴口罩。", "面具"),
("The fox mask looked funny on stage.", "狐狸面具在台上很好笑。", "面具"),
("Paint a mask for the costume party.", "为化装派对画面具。", "面具"),
],
"behave": [
("Please behave during the long assembly.", "冗长集会上请守规矩。", "表现"),
("Pets behave better with daily walks.", "每天散步宠物更乖。", "表现"),
("Stars behave oddly in science fiction.", "科幻里恒星表现怪异。", "表现"),
],
"bury": [
("Squirrels bury nuts for winter meals.", "松鼠埋坚果过冬。", "埋葬"),
("Bury banana peels in the compost bin.", "把香蕉皮埋进堆肥桶。", "埋藏"),
("Pirates bury treasure in old tales.", "海盗在故事里藏宝藏。", "埋葬"),
],
"struggle": [
("Fish struggle upstream in spring rivers.", "春天鱼逆流而上挣扎。", "奋斗"),
("She had a struggle opening the jar.", "她拧不开罐子很费劲。", "努力"),
("Team struggle ended with a shared win.", "队伍拼搏后共同获胜。", "奋斗"),
],
"dish": [
("Pass the dish of warm rice, please.", "请递那盘热饭。", "盘"),
("This dish needs more lemon juice.", "这道菜要多点柠檬汁。", "菜肴"),
("Stack each dish after washing gently.", "洗后轻轻叠好每只盘子。", "盘"),
],
"channel": [
("Boats use the narrow river channel.", "船走狭窄的河道。", "水道"),
("Change the TV channel after the news.", "新闻后换电视频道。", "频道"),
("Rain channelled into the street drains.", "雨水导入街道排水沟。", "引导"),
],
"swimming": [
("Swimming lessons start at seven AM.", "游泳课早上七点开始。", "游泳"),
("Ducks love swimming in the pond.", "鸭子爱在池塘游泳。", "游泳"),
("Swimming builds strong arms and lungs.", "游泳练强手臂和肺。", "游泳"),
],
"daily": [
("Daily walks keep our dog happy.", "每天散步让狗开心。", "日常的"),
("Write daily notes in your journal.", "日记里每天写几句。", "每日的"),
("Daily rain filled the garden barrels.", "每日雨水灌满花园桶。", "日常的"),
],
"basement": [
("Thunder echoed in the basement stairs.", "雷声在地下室楼梯回响。", "地下室"),
("We store bikes in the cool basement.", "我们把自行车放凉快的地下室。", "地下室"),
("Basement lights flicker during storms.", "暴风雨时地下室灯闪烁。", "地下室"),
],
"quarter": [
("A quarter moon hung over the lake.", "湖上挂着弦月。", "四分之一"),
("Pay a quarter for the gumball.", "投两毛五买口香糖球。", "二十五美分"),
("Cut the apple into four equal quarters.", "把苹果切成四等份。", "四分之一"),
],
"bound": [
("Books bound in blue leather shine.", "蓝皮装订的书很亮。", "装订"),
("We are bound to help our neighbors.", "我们理应帮助邻居。", "有义务的"),
("The dog was bound by a short leash.", "狗被短绳拴着。", "绑"),
],
"navy": [
("Navy ships sailed in the parade.", "海军舰艇参加游行。", "海军"),
("He wears navy blue socks today.", "他今天穿藏青袜子。", "海军"),
("The navy rescued sailors in storms.", "海军在风暴中救水手。", "海军"),
],
"article": [
("Read the short article about bees.", "读关于蜜蜂的短文。", "文章"),
("Each article needs a strong title.", "每篇文章要有好标题。", "文章"),
("She wrote an article for the zine.", "她为小杂志写了文章。", "文章"),
],
"guide": [
("The museum guide answered our questions.", "博物馆向导回答我们问题。", "向导"),
("Follow the trail guide markers carefully.", "小心跟着步道指引标。", "指南"),
("Stars guide travelers on clear nights.", "晴夜星星为旅人指路。", "引导"),
],
"quality": [
("Quality paper lasts many school years.", "好纸能用许多学年。", "质量"),
("Test the quality of tap water yearly.", "每年检测自来水质量。", "品质"),
("Her quality work earned extra praise.", "她优质作业获额外表扬。", "优良的"),
],
"cheer": [
("Fans cheer when the team scores.", "得分时球迷欢呼。", "欢呼"),
("Songs and balloons bring loud cheer.", "歌声和气球带来热烈欢呼。", "欢呼"),
("A cheer rose from the crowded stands.", "拥挤看台响起欢呼。", "欢呼"),
],
"shoe": [
("Tie your shoe before the race.", "比赛前系好鞋带。", "鞋"),
("Mud stained one shoe bright green.", "泥把一只鞋染成绿色。", "鞋"),
("New shoe boxes stacked by the door.", "新鞋盒堆在门口。", "鞋"),
],
"title": [
("The book title glows on the cover.", "书名在封面上闪光。", "标题"),
("She won the chess title last year.", "她去年赢得象棋冠军。", "冠军"),
("Pick a title that fits your poem.", "给诗选个合适的标题。", "标题"),
],
"shy": [
("The shy kitten hid under chairs.", "害羞小猫躲椅子下。", "羞怯的"),
("Do not shy away from new friends.", "别躲开新朋友。", "退缩"),
("A shy smile appeared on her face.", "她脸上露出羞怯微笑。", "羞怯的"),
],
}

B044 = {
"punishment": [
("Fair punishment follows clear class rules.", "公平惩罚依清楚班规。", "惩罚"),
("Extra chores were his small punishment.", "额外家务是他的小惩罚。", "惩罚"),
("Punishment should teach, not just scare.", "惩罚应教育而非只吓人。", "惩罚"),
],
"fever": [
("Rest in bed when fever runs high.", "发高烧时要卧床休息。", "发烧"),
("Fever made his cheeks feel hot.", "发烧让他脸颊发烫。", "发热"),
("Drink water if fever lasts all day.", "若整天发烧要多喝水。", "发烧"),
],
"flash": [
("Lightning flash lit the whole valley.", "闪电照亮整个山谷。", "闪光"),
("Cameras flash during the team photo.", "合影时相机闪光。", "闪光"),
("A flash of red darted through grass.", "一道红光闪过草丛。", "闪现"),
],
"supply": [
("Shops supply milk to our school.", "商店给学校供牛奶。", "供给"),
("Pack supply kits before camping trips.", "露营前装好补给包。", "补给"),
("Rain supply filled the empty barrels.", "雨水补给灌满空桶。", "供应"),
],
"sensitive": [
("Sensitive skin needs gentle soap.", "敏感皮肤要用温和皂。", "敏感的"),
("Be sensitive when friends feel sad.", "朋友难过时要体贴。", "敏感的"),
("Microphones are sensitive to loud claps.", "麦克风对掌声很敏感。", "敏感的"),
],
"dollar": [
("This toy costs five dollars only.", "这玩具只要五美元。", "元"),
("Save every dollar in the piggy bank.", "每块钱存进储蓄罐。", "元"),
("Dollar coins jingle in his pocket.", "一元硬币在兜里叮当响。", "元"),
],
"demand": [
("Plants demand sunlight and clean water.", "植物需要阳光和清水。", "需要"),
("Fans demand an encore after songs.", "歌迷要求加演。", "要求"),
("High demand emptied the cookie tray.", "需求高导致饼干盘空了。", "需求"),
],
"museum": [
("The dinosaur museum opens at ten.", "恐龙博物馆十点开门。", "博物馆"),
("Quiet voices rule inside the museum.", "博物馆内要保持轻声。", "博物馆"),
("Our class toured the art museum.", "我们班参观了艺术博物馆。", "博物馆"),
],
"unknown": [
("Unknown footprints crossed the wet sand.", "未知脚印穿过湿沙。", "未知的"),
("The unknown singer surprised the crowd.", "陌生歌手让观众惊喜。", "未知的"),
("Explore unknown trails with a buddy.", "和伙伴探索未知小路。", "未知的"),
],
"adult": [
("An adult must sign the field form.", "大人要签郊游表格。", "成年人"),
("Adult eagles teach chicks to fly.", "成年鹰教雏鹰飞翔。", "成年的"),
("Ask an adult before using scissors.", "用剪刀前问大人。", "成年人"),
],
"steady": [
("Keep a steady beat on the drum.", "鼓上保持稳定节拍。", "稳定的"),
("Steady rain fell all afternoon long.", "稳定雨下了一下午。", "稳定的"),
("Her steady hands built a tall tower.", "稳当的手搭了高塔。", "稳定的"),
],
"package": [
("A package arrived with my name.", "包裹上写着我的名字。", "包裹"),
("Wrap the package with brown paper.", "用牛皮纸包包裹。", "包"),
("The package rattled with loose parts.", "包裹里零件哗啦响。", "包裹"),
],
"thursday": [
("Library club meets every Thursday noon.", "图书馆社每周四中午活动。", "星期四"),
("Thursday rain cancelled our picnic.", "周四下雨取消了野餐。", "星期四"),
("We vote for games on Thursday.", "我们周四投票选游戏。", "星期四"),
],
"possibility": [
("Snow is a possibility this weekend.", "本周末可能下雪。", "可能性"),
("Every mistake holds learning possibility.", "每个错误都有学习可能。", "可能性"),
("Open the door to new possibility.", "为新可能打开门。", "可能性"),
],
"civil": [
("Civil talks solved the playground dispute.", "文明谈话解决了操场争执。", "文明的"),
("Civil engineers design safe bridges.", "土木工程师设计安全桥。", "公民的"),
("Stay civil even when you disagree.", "即使不同意也要礼貌。", "文明的"),
],
"june": [
("School ends in late June here.", "这里六月末放学。", "六月"),
("June roses bloom in the garden.", "六月玫瑰在花园开放。", "六月"),
("We camp every June by the lake.", "我们每年六月湖边露营。", "六月"),
],
"baseball": [
("Baseball practice starts after homework.", "做完作业开始棒球练习。", "棒球"),
("He caught a baseball with one glove.", "他用手套接住棒球。", "棒球"),
("Baseball cards filled his shoe box.", "鞋盒里装满棒球卡。", "棒球"),
],
"express": [
("Trains express mail across the country.", "快车运送全国邮件。", "快递"),
("Art helps kids express big feelings.", "艺术帮孩子表达情感。", "表达"),
("Express buses skip many small stops.", "快车跳过许多小站。", "快速"),
],
"tuesday": [
("Chess club meets on Tuesday nights.", "象棋社周二晚上活动。", "星期二"),
("Tuesday homework includes math pages.", "周二作业有数学页。", "星期二"),
("Rain on Tuesday soaked our tents.", "周二雨浸透了帐篷。", "星期二"),
],
"shine": [
("Polish shoes until they shine brightly.", "擦鞋直到发亮。", "照耀"),
("Stars shine clearer away from cities.", "远离城市星星更亮。", "发光"),
("Let your kindness shine every day.", "让善意每天闪耀。", "照耀"),
],
"argue": [
("Friends should not argue over toys.", "朋友别为玩具争吵。", "争论"),
("Lawyers argue cases in court dramas.", "律师在法庭剧里辩论。", "争辩"),
("Do not argue; take turns instead.", "别吵，轮流来。", "争吵"),
],
"collection": [
("Her stamp collection fills three albums.", "她的邮票集装满三本册。", "收藏"),
("The leaf collection dried between books.", "叶子标本夹在书里晾干。", "采集"),
("Museum collection includes old pottery.", "博物馆藏品有古陶器。", "聚集"),
],
"accent": [
("Grandma's accent sounds warm and musical.", "奶奶口音温暖悦耳。", "口音"),
("Practice the French accent in drama.", "戏剧课练法语口音。", "口音"),
("Accent marks change word stress in Spanish.", "西语重音符号改变重读。", "重音"),
],
"embarrassed": [
("I felt embarrassed after tripping publicly.", "当众绊倒我觉得尴尬。", "尴尬的"),
("Embarrassed cheeks turned pink quickly.", "尴尬的脸颊很快变粉。", "为难的"),
("Laugh together when embarrassed moments pass.", "尴尬过去一起笑。", "尴尬的"),
],
"mobile": [
("Mobile phones stay off during class.", "上课手机要关机。", "可移动的"),
("Mobile library trucks visit small towns.", "流动图书馆车访小镇。", "移动的"),
("Hang mobile stars above the crib.", "婴儿床挂活动星饰。", "活动的"),
],
"customer": [
("Each customer chooses one free sticker.", "每位顾客选一张免费贴纸。", "顾客"),
("The baker thanked every morning customer.", "面包师感谢每位早客。", "顾客"),
("Customer lines moved fast at noon.", "中午顾客队伍走得快。", "顾客"),
],
"charity": [
("Our charity drive collected warm coats.", "慈善活动收集了厚外套。", "慈善"),
("Charity bake sales help local shelters.", "慈善烘焙义卖帮助当地收容所。", "施舍"),
("Give charity with a cheerful heart.", "乐意地行善施舍。", "慈善"),
],
"flag": [
("Raise the flag at morning assembly.", "晨会上升旗。", "旗"),
("Red flag means strong beach currents.", "红旗表示海滩急流。", "标记"),
("Each country flag has special colors.", "各国国旗有特别颜色。", "旗帜"),
],
"italy": [
("Italy shaped like a boot on maps.", "地图上意大利像靴子。", "意大利"),
("Pizza traditions come from Italy.", "披萨传统来自意大利。", "意大利"),
("They dreamed of visiting Italy someday.", "他们梦想有一天去意大利。", "意大利"),
],
"balance": [
("Balance the spoon on your finger.", "把勺子在手指上平衡。", "平衡"),
("Yoga teaches calm body balance.", "瑜伽教平静的身体平衡。", "均衡"),
("Save balance between work and play.", "保存学与玩的平衡。", "平衡"),
],
"nuclear": [
("Nuclear plants make power for cities.", "核电站为城市发电。", "原子能的"),
("Scientists study nuclear energy safely.", "科学家安全研究核能。", "原子能的"),
("Nuclear science appears in our textbook.", "课本里有核科学内容。", "原子能的"),
],
"wallet": [
("His wallet holds bus cards and cash.", "钱包里有公交卡和现金。", "皮夹子"),
("A leather wallet slid from the coat.", "皮夹从外套滑出。", "钱包"),
("Check your wallet before leaving seats.", "离开座位前检查钱包。", "皮夹子"),
],
"shout": [
("Do not shout inside the echoing hall.", "别在回音大厅里喊。", "呼喊"),
("Fans shout team names at games.", "比赛时球迷喊队名。", "呼喊"),
("A shout of joy burst from campers.", "露营者突然欢呼。", "呼喊"),
],
"impression": [
("First impression matters when meeting teachers.", "见老师时第一印象很重要。", "印象"),
("Wet sand kept the footprint impression.", "湿沙留下脚印印痕。", "印象"),
("Her speech left a strong impression.", "她的演讲留下深刻印象。", "印象"),
],
"favour": [
("Could you do me a small favour?", "能帮我个小忙吗？", "帮助"),
("Rain favoured the thirsty garden plants.", "雨水偏帮了干渴的花园。", "偏爱"),
("Return the favour with a thank-you note.", "写感谢信回报帮忙。", "恩惠"),
],
"network": [
("Bee networks spread pollen between flowers.", "蜜蜂网络在花间传粉。", "网络"),
("School network blocks games at noon.", "校园网中午屏蔽游戏。", "网络"),
("Build a network of kind classmates.", "建立友善同学网络。", "网络"),
],
"version": [
("Try the newer version of the app.", "试试应用的新版本。", "版本"),
("Her version of the story differs slightly.", "她讲的故事版本略有不同。", "版本"),
("Print version costs less than hardcover.", "平装版比精装便宜。", "版本"),
],
"concert": [
("The school concert starts at six.", "学校音乐会六点开始。", "音乐会"),
("Concert tickets sold out in minutes.", "音乐会票几分钟卖光。", "音乐会"),
("Rain drummed during the outdoor concert.", "户外音乐会时雨敲鼓般下。", "音乐会"),
],
"singer": [
("The singer hit a high clear note.", "歌手唱出高亢清亮音。", "歌手"),
("A young singer practiced by the piano.", "年轻歌手在钢琴旁练声。", "歌手"),
("Crowds clapped for the guest singer.", "人群为客座歌手鼓掌。", "歌手"),
],
"diamond": [
("Diamond dust sparkled on the ice.", "冰上有钻石般闪光尘。", "钻石"),
("She drew a diamond shape in math.", "数学课她画了菱形。", "菱形"),
("A diamond ring gleamed in the case.", "钻戒在盒里闪亮。", "钻石"),
],
}

B045 = {
"defeat": [
("Our team avoided defeat with one goal.", "我们队一球避免失败。", "击败"),
("Learn from defeat and train again.", "从失败中学习再训练。", "失败"),
("The hero helped defeat the dragon.", "英雄帮忙打败恶龙。", "战胜"),
],
"wounded": [
("The wounded bird rested in a box.", "受伤的鸟在盒里休息。", "受伤的"),
("Nurses cared for wounded soldiers in tales.", "故事里护士照顾伤兵。", "受伤的"),
("A wounded knee needed ice and rest.", "伤膝需要冰敷和休息。", "受伤的"),
],
"ceremony": [
("Graduation ceremony filled the big gym.", "毕业典礼占满大体育馆。", "典礼"),
("A short ceremony honored the volunteers.", "简短仪式表彰志愿者。", "仪式"),
("Flags waved during the opening ceremony.", "开幕式上旗帜飘扬。", "典礼"),
],
"league": [
("Our soccer league plays on Saturdays.", "足球联赛周六比赛。", "联盟"),
("Bird leagues migrate south each autumn.", "鸟群每年秋天南迁。", "联盟"),
("Join a reading league at the library.", "在图书馆加入阅读联盟。", "联盟"),
],
"specific": [
("Give specific directions to the nurse.", "给护士具体指引。", "特定的"),
("This specific puzzle has twelve pieces.", "这个特定拼图有十二块。", "特有的"),
("Ask specific questions during science lab.", "实验课上问具体问题。", "具体的"),
],
"plastic": [
("Plastic bottles go in the blue bin.", "塑料瓶进蓝桶。", "塑料的"),
("A plastic sled slides on snow.", "塑料雪橇在雪上滑。", "塑料的"),
("Reduce plastic waste by reusing cups.", "重用杯子减少塑料垃圾。", "塑料的"),
],
"fifth": [
("She lives on the fifth floor upstairs.", "她住在楼上第五层。", "第五"),
("Take the fifth cookie from the left.", "从左数拿第五块饼干。", "第五"),
("May fifth is a spring holiday here.", "五月五日是这里的春假。", "第五"),
],
"term": [
("Learn the term photosynthesis in biology.", "生物课学光合作用这个术语。", "术语"),
("School term ends with a fun fair.", "学期以趣味义卖结束。", "学期"),
("Use the term gently with new friends.", "和新朋友说话要温和。", "措辞"),
],
"self": [
("Believe in your self during hard tests.", "难考试时相信自己。", "自己"),
("Self portraits hung in the art hall.", "自画像挂在艺术走廊。", "自我"),
("Build self confidence with daily practice.", "每天练习建立自信。", "自身"),
],
"mysterious": [
("A mysterious package sat on the porch.", "门廊上有神秘包裹。", "神秘的"),
("Mysterious lights blinked beyond the hill.", "山后神秘灯光闪烁。", "难以理解的"),
("The mysterious riddle stumped our club.", "神秘谜语难住我们俱乐部。", "神秘的"),
],
"entrance": [
("Flowers framed the school entrance gate.", "鲜花镶在学校入口。", "入口"),
("Tickets check happens at the entrance.", "入口检票。", "入口"),
("Keep the entrance clear for wheelchairs.", "入口要为轮椅留空。", "入口"),
],
"neighbor": [
("Our neighbor watered plants while traveling.", "邻居旅行时帮我们浇花。", "邻居"),
("Wave hello to every friendly neighbor.", "向每个友善邻居问好。", "邻居"),
("The neighbor dog barks at mail trucks.", "邻居的狗对邮车叫。", "邻居"),
],
"aboard": [
("All passengers climbed aboard the ferry.", "乘客都上了渡轮。", "在船上"),
("Welcome aboard our class space trip!", "欢迎登上我们班太空之旅！", "在飞机上"),
("Stow bags safely aboard the train.", "把包安全放上火车。", "在车上"),
],
"sweat": [
("Hard games make athletes sweat freely.", "激烈比赛让运动员出汗。", "出汗"),
("Sweat dripped after the long hike.", "长途徒步后汗滴下来。", "汗水"),
("Wipe sweat before adjusting your glasses.", "擦汗再戴眼镜。", "出汗"),
],
"afterwards": [
("We ate ice cream afterwards at home.", "之后在家吃了冰淇淋。", "后来"),
("Afterwards the sky turned soft pink.", "后来天空变成柔粉色。", "随后"),
("Clean brushes afterwards in warm water.", "之后用温水洗画笔。", "后来"),
],
"comfort": [
("Soft blankets bring comfort on cold nights.", "冷夜软毯带来安慰。", "安慰"),
("Kind words comfort sad friends quickly.", "暖心话很快安慰难过朋友。", "安慰"),
("Hot soup comforted him after the game.", "赛后热汤让他舒服。", "安慰"),
],
"gym": [
("Gym class starts with jumping jacks.", "体育课以开合跳开始。", "体育馆"),
("We shoot baskets in the school gym.", "在学校体育馆投篮。", "体育馆"),
("The gym echoes during dodgeball games.", "躲避球时体育馆回声很大。", "体育馆"),
],
"stress": [
("Deep breaths lower stress before tests.", "考试前深呼吸减压。", "压力"),
("Too much stress hurts sleep at night.", "压力太大影响睡眠。", "压力"),
("Teachers stress safety on field trips.", "老师强调郊游安全。", "强调"),
],
"cave": [
("Bats sleep inside the dark cave.", "蝙蝠在黑暗洞穴里睡觉。", "山洞"),
("Explore the cave with helmets and lights.", "戴头盔带灯探洞。", "山洞"),
("Drawings covered walls in the ancient cave.", "古洞壁画满墙。", "洞穴"),
],
"wing": [
("The left wing of the plane rattled.", "飞机左翼轻微震动。", "翼"),
("Chicken wing sizzled on the grill.", "鸡翅在烤架上滋滋响。", "翅膀"),
("Butterfly wing colors glow under sun.", "蝶翅颜色在阳光下闪亮。", "翼"),
],
"arrange": [
("Arrange books from tall to short.", "把书从高到低排好。", "安排"),
("Flowers arrange nicely in glass vases.", "花在玻璃花瓶里很好看。", "排列"),
("We arrange chairs before the concert.", "音乐会前我们摆椅子。", "安排"),
],
"comrade": [
("Old comrade stories filled the campfire.", "营火旁讲老战友故事。", "同志"),
("She called her teammate a true comrade.", "她把队友称为真同志。", "战友"),
("Comrade ants carried crumbs together.", "蚂蚁同伴一起搬碎屑。", "同伴"),
],
"noble": [
("Noble knights protect villages in tales.", "故事里高尚骑士守护村庄。", "高尚的"),
("A noble deed earns quiet respect.", "高尚行为赢得默默尊敬。", "高尚的"),
("The noble eagle soared above clouds.", "高贵的鹰在云上方翱翔。", "高贵的"),
],
"legend": [
("Campfire legend scared us just enough.", "营火传说把我们吓够。", "传说"),
("He became a legend on our team.", "他在队里成了传奇。", "传奇"),
("Map legends explain symbols and paths.", "图例解释符号和路径。", "图例"),
],
"golf": [
("Mini golf windmills spin beside holes.", "迷你高尔夫风车洞旁转。", "高尔夫球"),
("He practiced golf swings in the yard.", "他在院子练高尔夫挥杆。", "高尔夫球"),
("Golf balls sank in the pond once.", "高尔夫球曾掉进池塘。", "高尔夫球"),
],
"fox": [
("A red fox crossed the snowy field.", "红狐穿过雪地。", "狐狸"),
("Fox tracks dotted the morning mud.", "晨泥上布满狐狸脚印。", "狐狸"),
("Clever fox stories warn about tricks.", "狡猾狐狸故事提醒别上当。", "欺骗"),
],
"tax": [
("Shops add sales tax at checkout.", "结账时商店加销售税。", "税"),
("Tax money builds roads and schools.", "税款用于修路建学校。", "税收"),
("Learn how tax helps the community.", "了解税如何帮社区。", "课税"),
],
"insist": [
("Doctors insist on rest after fevers.", "医生坚持发烧后要休息。", "坚持"),
("I insist you take the bigger slice.", "我坚持你拿大块。", "强调"),
("Parents insist on helmets while biking.", "父母坚持骑车戴头盔。", "强调"),
],
"classic": [
("Classic tales never grow old.", "经典故事永不过时。", "经典的"),
("She wore a classic blue dress.", "她穿经典蓝裙子。", "经典的"),
("Classic cars rolled in the parade.", "经典老爷车参加游行。", "经典的"),
],
"selfish": [
("Selfish hoarding leaves none for friends.", "自私囤积朋友没份。", "自私的"),
("Do not be selfish with shared crayons.", "别自私地独占蜡笔。", "自私的"),
("Selfish acts break trust in teams.", "自私行为破坏团队信任。", "自私的"),
],
"bat": [
("A bat fluttered out at dusk.", "黄昏时蝙蝠飞出。", "蝙蝠"),
("Swing the bat after the pitch.", "投球后挥棒。", "球棒"),
("Bat caves stay dark all day.", "蝙蝠洞整天黑暗。", "蝙蝠"),
],
"print": [
("Print your name at the top.", "在顶部印上姓名。", "印刷"),
("Fresh print smell comes from books.", "新书有印刷墨香。", "印刷业"),
("Footprints print patterns in wet sand.", "脚印在湿沙印出图案。", "印"),
],
"champion": [
("She became chess champion last spring.", "去年春天她成象棋冠军。", "冠军"),
("Champion swimmers train before sunrise.", "冠军泳将日出前训练。", "冠军"),
("We champion kindness in our class.", "我们班倡导友善。", "拥护"),
],
"lifetime": [
("Some turtles live a long lifetime.", "有些龟寿命很长。", "一生"),
("That view stays in my lifetime memory.", "那景色一生难忘。", "终身"),
("Lifetime passes faster when having fun.", "玩得开心一生过得快。", "一生"),
],
"throughout": [
("Rain fell throughout the long afternoon.", "整个下午都在下雨。", "自始至终"),
("Smiles spread throughout the crowded hall.", "笑容传遍拥挤大厅。", "到处"),
("Birdsong echoed throughout the green valley.", "鸟鸣响彻绿色山谷。", "到处"),
],
"toward": [
("Walk toward the bright lighthouse beam.", "朝明亮灯塔光走。", "向"),
("Attitude shifted toward hope after talks.", "谈话后态度转向希望。", "朝"),
("Sail toward calm water near shore.", "朝近岸平静水面航行。", "面对"),
],
"sauce": [
("Tomato sauce bubbled on the stove.", "番茄酱在炉上冒泡。", "沙司"),
("Dip fries in spicy sauce carefully.", "小心把薯条蘸辣酱。", "沙司"),
("Grandma's sauce recipe stays a secret.", "奶奶的酱汁配方是秘密。", "调味汁"),
],
"experiment": [
("Our experiment turned water bright blue.", "实验把水变成亮蓝。", "实验"),
("Safety goggles guard every lab experiment.", "护目镜保护每次实验。", "尝试"),
("Experiment with colors in art class.", "美术课试各种颜色。", "尝试"),
],
"describe": [
("Describe the storm using five adjectives.", "用五个形容词描述这场暴风雨。", "描述"),
("Can you describe your dream house?", "你能描述梦想中的房子吗？", "形容"),
("Witnesses describe the lost cat clearly.", "目击者清楚描述走失猫。", "描述"),
],
"cheat": [
("Do not cheat on math quizzes.", "数学小测别作弊。", "欺骗"),
("Hidden cards cheat fair card games.", "藏牌在牌戏里作弊。", "作弊"),
("Honest teams never cheat for wins.", "诚实队伍不为赢作弊。", "欺骗"),
],
}

BATCHES: dict[int, dict] = {40: B040, 41: B041, 42: B042, 43: B043, 44: B044, 45: B045}
# fmt: on


def main() -> None:
    for num, data in sorted(BATCHES.items()):
        check_coverage(num, data)
        payload = pack(data)
        path = HERE / f"done_{num:03d}.json"
        path.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        n = len(payload)
        ex = sum(len(v["examples"]) for v in payload.values())
        print(f"done_{num:03d}.json words={n} examples={ex}")


if __name__ == "__main__":
    main()
