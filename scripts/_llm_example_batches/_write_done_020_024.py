#!/usr/bin/env python3
"""One-off: write done_020.json … done_024.json from embedded child-safe examples."""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent

# word -> list of {en, cn, sense}
EXTRA: dict[str, list[dict[str, str]]] = {}

def ex(word: str, items: list[tuple[str, str, str]]) -> None:
    EXTRA[word.lower()] = [{"en": a, "cn": b, "sense": c} for a, b, c in items]


# --- batch 020 ---
ex("comfortable", [
    ("These shoes feel comfortable.", "这双鞋穿起来很舒服。", "舒适的，舒服的"),
    ("The sofa is soft and comfortable.", "沙发又软又舒服。", "舒适的，舒服的"),
    ("We sat in a comfortable chair.", "我们坐在一把舒服的椅子上。", "舒适的，舒服的"),
])
ex("meaning", [
    ("What is the meaning of this word?", "这个词是什么意思？", "意义"),
    ("The story has a kind meaning.", "这个故事有善意的意义。", "意义"),
    ("Can you tell me the meaning?", "你能告诉我意思吗？", "意义"),
])
ex("guest", [
    ("We have a guest for dinner.", "我们有一位客人来吃晚饭。", "客人，宾客"),
    ("Please welcome our guest today.", "请欢迎今天的客人。", "客人，宾客"),
    ("The guest brought us flowers.", "客人给我们带了花。", "客人，宾客"),
])
ex("dry", [
    ("Hang your wet coat until dry.", "把湿外套挂到干为止。", "干的"),
    ("The path is dry after sunshine.", "阳光晒过后小路是干的。", "干的"),
    ("My towel feels dry now.", "我的毛巾现在干了。", "干的"),
])
ex("female", [
    ("The female duck leads her ducklings.", "母鸭带着小鸭子。", "女性的"),
    ("A female teacher read the story.", "一位女老师读了故事。", "女性的"),
    ("That female cat is very gentle.", "那只母猫很温柔。", "女性的"),
])
ex("pray", [
    ("Some families pray before meals.", "有些家庭饭前会祈祷。", "祈祷"),
    ("We pray for peace and kindness.", "我们为和平与善良祈祷。", "祈祷"),
    ("Grandma likes to pray quietly.", "奶奶喜欢安静地祈祷。", "祈祷"),
])
ex("unfortunately", [
    ("Unfortunately, the picnic was rained out.", "不幸的是，野餐被雨搅了。", "不幸地"),
    ("Unfortunately, I forgot my lunch box.", "不幸的是，我忘了带饭盒。", "不幸地"),
    ("Unfortunately, the shop was closed.", "不幸的是，商店关门了。", "不幸地"),
])
ex("universe", [
    ("Stars fill the wide universe.", "星星布满广阔的宇宙。", "宇宙"),
    ("We learn about the universe at school.", "我们在学校学习宇宙。", "宇宙"),
    ("The universe is bigger than we think.", "宇宙比我们所想更大。", "宇宙"),
])
ex("prepare", [
    ("Please prepare your bag for school.", "请准备好上学的书包。", "准备"),
    ("Mum will prepare a tasty lunch.", "妈妈会准备可口的午餐。", "准备"),
    ("We prepare the room for guests.", "我们为客人准备房间。", "准备"),
])
ex("opinion", [
    ("In my opinion, rain is cozy.", "依我看，雨天很温馨。", "意见， 主张"),
    ("Everyone may share an opinion.", "每个人都可以发表意见。", "意见， 主张"),
    ("What is your opinion of the film?", "你觉得这部电影怎么样？", "意见， 主张"),
])
ex("program", [
    ("Our favorite program starts at six.", "我们最爱的节目六点开始。", "节目单"),
    ("Dad printed the school program.", "爸爸打印了学校节目单。", "节目单"),
    ("Which program do you want to watch?", "你想看哪个节目？", "节目单"),
])
ex("heat", [
    ("The heat made us drink more water.", "高温让我们多喝水。", "高温"),
    ("Stay in the shade from the heat.", "待在阴凉处避开高温。", "高温"),
    ("Summer heat can feel very strong.", "夏日的高温可以很猛。", "高温"),
])
ex("usual", [
    ("We took our usual path home.", "我们走了平常回家的路。", "通常的，惯例的"),
    ("It is usual to wash hands first.", "通常要先洗手。", "通常的，惯例的"),
    ("At the usual time, the bell rang.", "在惯常的时间，铃响了。", "通常的，惯例的"),
])
ex("ticket", [
    ("Dad bought a train ticket.", "爸爸买了一张火车票。", "票"),
    ("Show your ticket at the gate.", "在入口出示你的票。", "票"),
    ("My ticket says seat number five.", "我的票上写着五号座位。", "票"),
])
ex("prefer", [
    ("I prefer apples to candy.", "比起糖果我更喜欢苹果。", "更喜欢， 宁愿"),
    ("Do you prefer tea or milk?", "你更喜欢茶还是牛奶？", "更喜欢， 宁愿"),
    ("We prefer games in the park.", "我们宁愿在公园玩游戏。", "更喜欢， 宁愿"),
])
ex("aware", [
    ("Be aware of cars on the road.", "要注意路上的汽车。", "意识到的"),
    ("She is aware of the time now.", "她现在意识到时间了。", "意识到的"),
    ("Are you aware of the rule?", "你知道这条规则吗？", "意识到的"),
])
ex("male", [
    ("The male lion has a big mane.", "雄狮有一圈大鬃毛。", "男性的"),
    ("A male doctor checked my arm.", "一位男医生看了我的手臂。", "男性的"),
    ("That male bird sings every morning.", "那只雄鸟每天早上唱歌。", "男性的"),
])
ex("base", [
    ("The tower has a strong base.", "塔有一个坚固的基础。", "基础"),
    ("We built the base with blocks.", "我们用积木搭了底座。", "基础"),
    ("The base of the hill is green.", "山脚处是绿色的。", "基础"),
])
ex("lift", [
    ("Can you lift this light box?", "你能抬起这个轻箱子吗？", "举起"),
    ("Please lift the lid carefully.", "请小心抬起盖子。", "举起"),
    ("Together we lift the heavy table.", "我们一起抬起重桌子。", "举起"),
])
ex("lab", [
    ("We visited the science lab today.", "我们今天参观了科学实验室。", "实验室，研究室"),
    ("The lab has safe goggles for us.", "实验室有安全护目镜给我们。", "实验室，研究室"),
    ("Students work quietly in the lab.", "学生们在实验室里安静做实验。", "实验室，研究室"),
])
ex("command", [
    ("The captain gave a clear command.", "队长下达了清楚的命令。", "命令，指挥"),
    ("Follow the teacher's command, please.", "请听从老师的指挥。", "命令，指挥"),
    ("His command stopped the noisy game.", "他的命令让吵闹的游戏停下。", "命令，指挥"),
])
ex("cream", [
    ("We put cream on the cake.", "我们在蛋糕上涂奶油。", "奶油"),
    ("The cream is white and soft.", "奶油又白又软。", "奶油"),
    ("Would you like ice cream?", "你想要冰淇淋吗？", "奶油"),
])
ex("create", [
    ("Let's create a colorful poster.", "我们来创作一张彩色海报。", "创造，创作"),
    ("She can create fun puppet shows.", "她能创作有趣的木偶戏。", "创造，创作"),
    ("We create art with paint and paper.", "我们用颜料和纸创作艺术。", "创造，创作"),
])
ex("afford", [
    ("We cannot afford that big toy.", "我们买不起那个大玩具。", "买得起"),
    ("Can you afford a new pencil case?", "你买得起新笔袋吗？", "买得起"),
    ("They saved money to afford books.", "他们存钱买书。", "买得起"),
])
ex("sunday", [
    ("We visit grandma on Sunday.", "我们星期天去看奶奶。", "星期日"),
    ("Sunday is a rest day for us.", "星期日是我们休息的日子。", "星期日"),
    ("Our club meets every Sunday morning.", "我们俱乐部每个周日早上聚会。", "星期日"),
])
ex("total", [
    ("The total score was ten points.", "总分是十分。", "全部的"),
    ("Count the total number of stars.", "数一下星星的总数。", "全部的"),
    ("What is the total cost today?", "今天一共多少钱？", "全部的"),
])
ex("france", [
    ("France is famous for tasty bread.", "法国以美味面包闻名。", "法国"),
    ("We saw France on the map.", "我们在地图上看到了法国。", "法国"),
    ("My aunt traveled to France once.", "我阿姨曾去法国旅行。", "法国"),
])
ex("birth", [
    ("We celebrate the birth of kittens.", "我们庆祝小猫出生。", "出生"),
    ("Her birth day is in May.", "她的生日在五月。", "出生"),
    ("The book tells about his birth.", "这本书讲述他出生的故事。", "出生"),
])
ex("british", [
    ("The British flag has red and blue.", "英国国旗有红有蓝。", "英国的"),
    ("We met a British pen pal online.", "我们在网上认识了一位英国笔友。", "英国的"),
    ("British tea is warm and mild.", "英式茶温温的、淡淡的。", "英国的"),
])
ex("noise", [
    ("The noise from trucks was loud.", "卡车的噪音很大。", "噪音"),
    ("Please lower the noise in class.", "请把课堂里的噪音降下来。", "噪音"),
    ("Sudden noise scared the little bird.", "突然的噪音吓到了小鸟。", "噪音"),
])
ex("social", [
    ("Be social and say hello.", "要善于社交，打个招呼。", "社会的，社交的"),
    ("Our social club meets on Fridays.", "我们的社交俱乐部周五聚会。", "社会的，社交的"),
    ("Kind words help social time feel fun.", "友善的话让社交时光更有趣。", "社会的，社交的"),
])
ex("brilliant", [
    ("The fireworks were brilliant tonight.", "今晚的烟花灿烂闪耀。", "灿烂的，闪耀的"),
    ("What a brilliant idea for the game!", "这游戏主意真棒！", "灿烂的，闪耀的"),
    ("Sunlight made the lake look brilliant.", "阳光让湖面闪闪发亮。", "灿烂的，闪耀的"),
])
ex("tie", [
    ("Please tie your shoes tightly.", "请把鞋带系紧。", "系"),
    ("Can you tie this ribbon bow?", "你能系这个蝴蝶结吗？", "系"),
    ("Dad will tie the boat rope.", "爸爸会系船绳。", "系"),
])
ex("ours", [
    ("This garden is ours to share.", "这个花园是我们共有的。", "我们的"),
    ("The big tent is ours tonight.", "今晚大帐篷是我们的。", "我们的"),
    ("These books are ours, not theirs.", "这些书是我们的，不是他们的。", "我们的"),
])
ex("ugly", [
    ("The old boot looked ugly and muddy.", "旧靴子又丑又泥。", "丑陋的"),
    ("Never call a friend ugly.", "永远不要叫朋友丑。", "丑陋的"),
    ("The monster mask was ugly but funny.", "怪物面具很丑但很好笑。", "丑陋的"),
])
ex("focus", [
    ("Focus on your drawing, please.", "请专心画画。", "焦点"),
    ("The camera lost focus on the bird.", "相机对鸟失焦了。", "焦点"),
    ("Quiet helps me focus on reading.", "安静帮我专注阅读。", "焦点"),
])
ex("exist", [
    ("Do dragons exist in stories only?", "龙只存在于故事里吗？", "存在"),
    ("Many kinds of fish exist in lakes.", "湖里存在很多种鱼。", "存在"),
    ("Kind friends exist in every class.", "每个班都有善良的朋友。", "存在"),
])
ex("england", [
    ("England is part of the United Kingdom.", "英格兰是英国的一部分。", "英格兰"),
    ("We read a tale from England.", "我们读了一个英格兰的故事。", "英格兰"),
    ("Rain is common in England.", "英格兰常常下雨。", "英格兰"),
])
ex("purpose", [
    ("The purpose of the trip is fun.", "这次旅行的目的是玩。", "目的， 意图"),
    ("What is the purpose of this tool?", "这工具有什么用途？", "目的， 意图"),
    ("Our purpose is to learn and help.", "我们的目的是学习并帮忙。", "目的， 意图"),
])
ex("opening", [
    ("The opening of the show was exciting.", "演出的开场很激动人心。", "开始"),
    ("We arrived before the store opening.", "我们在商店开门前到了。", "开始"),
    ("The opening page has a big picture.", "开头一页有大图画。", "开始"),
])
ex("season", [
    ("Autumn is my favorite season.", "秋天是我最喜欢的季节。", "季节"),
    ("Each season brings different weather.", "每个季节天气不同。", "季节"),
    ("We pick fruit in the apple season.", "我们在苹果季摘果子。", "季节"),
])
ex("suggest", [
    ("I suggest we play board games.", "我建议我们玩桌游。", "提议，建议"),
    ("Doctor suggests more sleep for you.", "医生建议你再多睡会儿。", "提议，建议"),
    ("May I suggest a short walk?", "我可以建议散个步吗？", "提议，建议"),
])
ex("joy", [
    ("Birthday parties fill us with joy.", "生日派对充满欢乐。", "欢乐，快乐"),
    ("Her smile brought joy to the room.", "她的笑容给房间带来快乐。", "欢乐，快乐"),
    ("Sharing toys can spread joy.", "分享玩具能传播快乐。", "欢乐，快乐"),
])
ex("distance", [
    ("The distance to school is short.", "到学校的距离很短。", "距离， 间距"),
    ("Keep a safe distance from the fire.", "与火保持安全距离。", "距离， 间距"),
    ("We measured the distance with steps.", "我们用步子量了距离。", "距离， 间距"),
])
ex("responsibility", [
    ("Feeding the fish is my responsibility.", "喂鱼是我的责任。", "责任，职责"),
    ("With responsibility comes trust from Mum.", "有责任就会得到妈妈的信任。", "责任，职责"),
    ("Team captains show responsibility every day.", "队长每天都要尽责。", "责任，职责"),
])
ex("whenever", [
    ("Call me whenever you need help.", "需要帮助时随时给我打电话。", "每当"),
    ("Whenever it rains, we read indoors.", "每当下雨，我们在室内读书。", "每当"),
    ("Smile whenever you see a friend.", "见到朋友就微笑。", "每当"),
])
ex("process", [
    ("Baking bread is a slow process.", "烤面包是个慢过程。", "处理"),
    ("We learned the process step by step.", "我们一步步学会了流程。", "处理"),
    ("The art process takes time and care.", "创作过程需要时间和细心。", "处理"),
])
ex("sword", [
    ("The knight held a toy sword.", "骑士拿着玩具剑。", "刀，剑"),
    ("Never swing a sword at friends.", "不要向朋友挥剑。", "刀，剑"),
    ("The story sword was made of wood.", "故事里的剑是木头的。", "刀，剑"),
])
ex("shower", [
    ("I take a quick shower after gym.", "体育课后我快速冲个澡。", "淋浴"),
    ("The shower feels warm and nice.", "淋浴又暖又舒服。", "淋浴"),
    ("Please close the shower door tightly.", "请把淋浴门关紧。", "淋浴"),
])
ex("weak", [
    ("I felt weak after running too fast.", "跑太快后我觉得没力气。", "疲软的"),
    ("The old rope was weak and broke.", "旧绳子不结实，断了。", "疲软的"),
    ("Drink water if you feel weak.", "觉得没力气就喝点水。", "疲软的"),
])
ex("lonely", [
    ("The puppy looked lonely at first.", "小狗起初看起来孤单。", "寂寞的"),
    ("Never leave a friend feeling lonely.", "别让朋友感到寂寞。", "寂寞的"),
    ("A hug helped her feel less lonely.", "一个拥抱让她不那么寂寞。", "寂寞的"),
])
ex("happiness", [
    ("Sharing snacks brings us happiness.", "分享零食带来幸福。", "幸福"),
    ("Her laughter filled the room with happiness.", "她的笑声让房间充满幸福。", "幸福"),
    ("Kind words can grow happiness.", "友善的话能增长幸福。", "幸福"),
])
ex("tiny", [
    ("A tiny ant crossed the path.", "一只小蚂蚁穿过小路。", "微小的"),
    ("The baby has tiny fingers.", "宝宝有小小的手指。", "微小的"),
    ("We found a tiny shell on sand.", "我们在沙上找到一枚小贝壳。", "微小的"),
])
ex("pool", [
    ("We swim in the pool in summer.", "夏天我们在泳池游泳。", "游泳池"),
    ("The pool water is cool and blue.", "池水又凉又蓝。", "游泳池"),
    ("Please walk, do not run by the pool.", "请在池边走路，别跑。", "游泳池"),
])
ex("settle", [
    ("Let's settle this puzzle together.", "我们一起解决这个谜题吧。", "解决"),
    ("They settle the fight with kind words.", "他们用友善的话化解争执。", "解决"),
    ("We settle the problem before recess.", "我们在课间前解决问题。", "解决"),
])
ex("weight", [
    ("The bag's weight feels too heavy.", "包的重量感觉太重。", "重量，重力"),
    ("We checked the weight on a scale.", "我们用秤称了重量。", "重量，重力"),
    ("Lift with your legs, not the weight alone.", "用腿发力，别只硬扛重量。", "重量，重力"),
])
ex("bite", [
    ("The puppy gave a gentle bite.", "小狗轻轻咬了一下。", "咬"),
    ("Take one bite of the apple.", "咬一口苹果。", "咬"),
    ("Mosquito bite itches a little.", "蚊子咬的地方有点痒。", "咬"),
])
ex("friday", [
    ("We have art class on Friday.", "我们星期五有美术课。", "星期五"),
    ("Friday night is movie night at home.", "周五晚上在家是电影夜。", "星期五"),
    ("School ends early this Friday.", "这个周五学校早放学。", "星期五"),
])
ex("interview", [
    ("The reporter came to interview our teacher.", "记者来采访我们的老师。", "接见，采访"),
    ("We practiced a short interview in class.", "我们在课上练了简短采访。", "接见，采访"),
    ("The interview was about our school garden.", "采访是关于我们校园花园的。", "接见，采访"),
])
ex("ancient", [
    ("We saw ancient pots in the museum.", "我们在博物馆看了古代陶器。", "古代的"),
    ("Ancient trees stand in the park.", "古老的树立在公园里。", "古代的"),
    ("The story is set in ancient times.", "故事发生在古代。", "古代的"),
])

# --- batch 021 ---
ex("handsome", [
    ("The handsome horse has a shiny coat.", "那匹俊马皮毛亮亮的。", "英俊的"),
    ("Dad looked handsome in his new suit.", "爸爸穿新西装很帅。", "英俊的"),
    ("The handsome castle stood on the hill.", "俊美的城堡立在小山上。", "英俊的"),
])
ex("saturday", [
    ("We play football every Saturday.", "我们每个星期六踢足球。", "星期六"),
    ("Saturday morning pancakes smell great.", "周六早上的煎饼很香。", "星期六"),
    ("Our family cleans the house on Saturday.", "我们家周六打扫房子。", "星期六"),
])
ex("staff", [
    ("The school staff help us every day.", "学校员工每天帮助我们。", "员工"),
    ("A kind staff member showed the way.", "一位和善的员工指了路。", "员工"),
    ("Thank the shop staff when you leave.", "离开时要谢谢店员。", "员工"),
])
ex("unit", [
    ("Our math unit is about shapes.", "我们的数学单元讲形状。", "单位，单元"),
    ("Measure one unit with this ruler.", "用这把尺子量一个单位。", "单位，单元"),
    ("Each unit in the book has a quiz.", "书的每个单元有小测验。", "单位，单元"),
])
ex("fan", [
    ("The fan keeps our room cool.", "风扇让房间凉快。", "风扇"),
    ("Turn on the fan, please.", "请打开风扇。", "风扇"),
    ("The fan spins slowly at night.", "夜里风扇慢慢转。", "风扇"),
])
ex("gentleman", [
    ("The gentleman held the door open.", "那位先生扶着门。", "先生"),
    ("A polite gentleman returned my hat.", "一位有礼貌的先生还了我帽子。", "先生"),
    ("The old gentleman fed the pigeons.", "老先生在喂鸽子。", "先生"),
])
ex("introduce", [
    ("Let me introduce my new friend.", "让我介绍我的新朋友。", "介绍"),
    ("Teacher will introduce the next song.", "老师会介绍下一首歌。", "介绍"),
    ("Can you introduce your family?", "你能介绍一下你的家人吗？", "介绍"),
])
ex("split", [
    ("Let's split the pizza in half.", "我们把披萨分成两半。", "分离"),
    ("The team split into two groups.", "队伍分成了两组。", "分离"),
    ("A crack split the old pot.", "一道裂缝把旧罐子裂开了。", "分离"),
])
ex("add", [
    ("Add two apples to the basket.", "往篮子里再加两个苹果。", "加"),
    ("Please add sugar slowly.", "请慢慢加糖。", "加"),
    ("Can you add your name here?", "你能在这里加上名字吗？", "加"),
])
ex("alarm", [
    ("My alarm rings at seven o'clock.", "我的闹钟七点响。", "闹钟"),
    ("Set the alarm for school days.", "把闹钟设在上学的日子。", "闹钟"),
    ("The loud alarm woke me up.", "响亮的闹钟把我叫醒。", "闹钟"),
])
ex("member", [
    ("Each member of our club is kind.", "俱乐部每个成员都很友善。", "成员"),
    ("You are a member of our team.", "你是我们队的一员。", "成员"),
    ("Family members help one another.", "家人互相帮助。", "成员"),
])
ex("enter", [
    ("Please enter the classroom quietly.", "请安静地进入教室。", "进入"),
    ("We enter the park through the gate.", "我们从大门进入公园。", "进入"),
    ("Knock before you enter my room.", "进我房间前先敲门。", "进入"),
])
ex("spanish", [
    ("We learned a Spanish song at school.", "我们在学校学了一首西班牙语歌。", "西班牙的"),
    ("Spanish food often uses tomatoes.", "西班牙菜常用番茄。", "西班牙的"),
    ("My friend speaks a little Spanish.", "我朋友会说一点西班牙语。", "西班牙的"),
])
ex("garden", [
    ("Butterflies visit our school garden.", "蝴蝶造访我们的校园花园。", "花园"),
    ("We plant seeds in the garden.", "我们在花园播种。", "花园"),
    ("The garden smells sweet in spring.", "春天花园闻起来很香。", "花园"),
])
ex("brave", [
    ("The brave firefighter saved the cat.", "勇敢的消防员救了猫。", "勇敢的"),
    ("Be brave and try new foods.", "勇敢一点，试试新食物。", "勇敢的"),
    ("She gave a brave smile on stage.", "她在台上露出勇敢的笑容。", "勇敢的"),
])
ex("model", [
    ("I built a model airplane.", "我搭了一架模型飞机。", "模型"),
    ("The clay model dried in the sun.", "泥模型在阳光下干了。", "模型"),
    ("Our science model shows the solar system.", "我们的科学模型展示太阳系。", "模型"),
])
ex("medicine", [
    ("Take your medicine after lunch.", "午饭后吃药。", "药"),
    ("The doctor gave me sweet medicine.", "医生给了我一味甜药。", "药"),
    ("Keep medicine away from little kids.", "把药放在小孩够不到的地方。", "药"),
])
ex("access", [
    ("Students have access to the library.", "学生可以使用图书馆。", "使用"),
    ("We need a card for internet access.", "上网需要一张卡。", "使用"),
    ("Wheelchair access helps everyone enter.", "轮椅通道帮助每个人进入。", "使用"),
])
ex("flat", [
    ("The pancake looks flat and round.", "煎饼又扁又圆。", "平的"),
    ("Roll the dough until it is flat.", "把面团擀平。", "平的"),
    ("My notebook page is flat again.", "我的笔记本页又平了。", "平的"),
])
ex("easily", [
    ("She easily solved the puzzle.", "她轻松解开了谜题。", "容易地， 不费力地"),
    ("The lid opens easily now.", "盖子现在很容易打开。", "容易地， 不费力地"),
    ("We easily found the hidden key.", "我们轻松找到了藏起来的钥匙。", "容易地， 不费力地"),
])
ex("weather", [
    ("The weather is sunny and warm.", "天气晴朗又温暖。", "天气"),
    ("Check the weather before our picnic.", "野餐前看看天气。", "天气"),
    ("Stormy weather kept us indoors.", "暴风雨天气让我们待在室内。", "天气"),
])
ex("path", [
    ("Follow the path through the woods.", "沿着小路穿过树林。", "道路"),
    ("Our path to school is short.", "去学校的路很短。", "道路"),
    ("Rain made the path a bit muddy.", "雨让小路有点泥。", "道路"),
])
ex("soft", [
    ("The teddy bear is soft and cuddly.", "泰迪熊又软又好抱。", "软的，柔软的"),
    ("Use a soft brush on your hair.", "用软刷子梳头发。", "软的，柔软的"),
    ("Soft music helped the baby sleep.", "轻柔的音乐帮宝宝入睡。", "软的，柔软的"),
])
ex("harm", [
    ("Sharp tools can cause harm.", "尖锐工具可能造成伤害。", "伤害"),
    ("We must not harm little animals.", "我们不能伤害小动物。", "伤害"),
    ("Kind words do no harm.", "友善的话不会伤人。", "伤害"),
])
ex("style", [
    ("Her hat has a fun style.", "她的帽子风格很有趣。", "风格， 文体"),
    ("We drew in a cartoon style.", "我们用卡通风格画画。", "风格， 文体"),
    ("Each bird sings in its own style.", "每只鸟用自己的方式歌唱。", "风格， 文体"),
])
ex("signal", [
    ("The traffic signal turned green.", "交通信号灯变绿了。", "信号"),
    ("Raise your hand as a quiet signal.", "举手作为安静信号。", "信号"),
    ("We waited for the start signal.", "我们等待开始的信号。", "信号"),
])
ex("spare", [
    ("Do you have a spare pencil?", "你有备用铅笔吗？", "备用的"),
    ("Keep a spare button in the box.", "在盒里留一颗备用纽扣。", "备用的"),
    ("Mum packed a spare shirt for me.", "妈妈给我多带了一件备用衬衫。", "备用的"),
])
ex("speech", [
    ("Her speech about trees was clear.", "她关于树的演讲很清楚。", "演讲"),
    ("Practice your speech before Friday.", "周五前练习你的演讲。", "演讲"),
    ("The class clapped after his speech.", "他演讲后全班鼓掌。", "演讲"),
])
ex("shake", [
    ("Shake the bottle before you pour.", "倒之前摇摇瓶子。", "摇"),
    ("We shake hands when we meet.", "见面时我们握手。", "摇"),
    ("Leaves shake in the windy tree.", "风中的树叶在摇晃。", "摇"),
])
ex("loose", [
    ("My tooth feels a little loose.", "我的牙有点松。", "宽松的"),
    ("Tie shoes that are too loose.", "把太松的鞋带系紧。", "宽松的"),
    ("The loose button fell off my coat.", "松掉的扣子从外套上掉了。", "宽松的"),
])
ex("russian", [
    ("We heard a Russian folk song.", "我们听到一首俄罗斯民歌。", "俄国的"),
    ("Russian dolls nest inside each other.", "俄罗斯套娃一个套一个。", "俄国的"),
    ("Russian winters bring deep snow.", "俄罗斯的冬天雪很深。", "俄国的"),
])
ex("lake", [
    ("Ducks swim on the calm lake.", "鸭子在平静的湖上游泳。", "湖"),
    ("We had a picnic by the lake.", "我们在湖边野餐。", "湖"),
    ("The lake reflects the blue sky.", "湖面映着蓝天。", "湖"),
])
ex("bright", [
    ("The sun is bright this morning.", "今早太阳很明亮。", "明亮的，鲜明的"),
    ("Wear bright colors on rainy days.", "雨天穿鲜艳的颜色。", "明亮的，鲜明的"),
    ("Her bright smile cheered us up.", "她灿烂的笑容让我们振作。", "明亮的，鲜明的"),
])
ex("roof", [
    ("Rain tapped on the roof.", "雨点敲在屋顶上。", "屋顶"),
    ("Birds rested on the red roof.", "鸟儿停在红屋顶上。", "屋顶"),
    ("We fixed a loose roof tile.", "我们修了一块松动的瓦。", "屋顶"),
])
ex("paint", [
    ("Let's paint a rainbow today.", "我们今天画一道彩虹。", "绘画"),
    ("Use blue paint for the sky.", "天空用蓝色颜料。", "绘画"),
    ("Wet paint—please do not touch.", "油漆未干——请勿触摸。", "绘画"),
])
ex("remind", [
    ("Please remind me about homework.", "请提醒我写作业。", "提醒"),
    ("This song reminds me of summer.", "这首歌让我想起夏天。", "提醒"),
    ("Mum set a note to remind Dad.", "妈妈留了便条提醒爸爸。", "提醒"),
])
ex("post", [
    ("Dad checked the post every morning.", "爸爸每天早上看邮件。", "邮件"),
    ("We walked to the post office.", "我们走到邮局。", "邮件"),
    ("A thank-you post came from Grandma.", "奶奶寄来一封感谢信。", "邮件"),
])
ex("sugar", [
    ("Add a little sugar to tea.", "茶里加一点糖。", "糖"),
    ("Too much sugar is not healthy.", "糖太多不健康。", "糖"),
    ("The sugar jar is on the shelf.", "糖罐在架子上。", "糖"),
])
ex("damage", [
    ("Storms can damage old trees.", "暴风雨会损害老树。", "损害"),
    ("Be careful not to damage the book.", "小心别弄坏书。", "损害"),
    ("We fixed the damage to the fence.", "我们修好了栅栏的损坏。", "损害"),
])
ex("silence", [
    ("Silence filled the library hall.", "图书馆里一片寂静。", "沉默"),
    ("We enjoyed a moment of silence.", "我们享受片刻安静。", "沉默"),
    ("Silence helps me think clearly.", "安静帮我清楚思考。", "沉默"),
])
ex("success", [
    ("Hard work led to our success.", "努力带来了我们的成功。", "成功，成就"),
    ("We cheered for her big success.", "我们为她的巨大成功欢呼。", "成功，成就"),
    ("Team success makes everyone smile.", "团队成功让大家都笑。", "成功，成就"),
])
ex("wet", [
    ("My shoes got wet in the rain.", "雨里我的鞋湿了。", "潮湿的"),
    ("Hang wet towels in the sun.", "把湿毛巾晒在太阳下。", "潮湿的"),
    ("The grass is still wet outside.", "外面的草还是湿的。", "潮湿的"),
])
ex("amount", [
    ("Add the right amount of flour.", "加合适量的面粉。", "数量"),
    ("A small amount of salt is enough.", "少量盐就够了。", "数量"),
    ("What amount of water do we need?", "我们需要多少水？", "数量"),
])
ex("manage", [
    ("Can you manage these heavy bags?", "你能应付这些重包吗？", "管理"),
    ("She helps manage the class library.", "她帮忙管理班级图书角。", "管理"),
    ("We manage to finish before lunch.", "我们赶在午饭前完成了。", "管理"),
])
ex("safety", [
    ("Wear a helmet for bike safety.", "骑车要戴头盔才安全。", "安全"),
    ("Safety rules keep us from harm.", "安全规则保护我们不受伤害。", "安全"),
    ("Fire drills teach us about safety.", "消防演练教我们安全知识。", "安全"),
])
ex("block", [
    ("A fallen tree blocked the path.", "倒下的树挡住了路。", "阻碍"),
    ("Use blocks to block the toy car.", "用积木挡住玩具车。", "阻碍"),
    ("Do not block the classroom door.", "别挡住教室门。", "阻碍"),
])
ex("fancy", [
    ("She wore a fancy dress to the party.", "她穿漂亮礼服去派对。", "花哨的"),
    ("We do not need fancy tools to draw.", "画画不需要花哨工具。", "花哨的"),
    ("The fancy cake had pink flowers.", "精致蛋糕上有粉花。", "花哨的"),
])
ex("chef", [
    ("The chef made soup for lunch.", "厨师做了午餐汤。", "厨师，大师傅"),
    ("Our school chef uses fresh vegetables.", "学校厨师用新鲜蔬菜。", "厨师，大师傅"),
    ("The chef showed us how to knead dough.", "厨师示范怎么揉面团。", "厨师，大师傅"),
])
ex("dig", [
    ("We dig a hole for the sapling.", "我们为树苗挖个坑。", "挖，掘"),
    ("Dogs like to dig in sand.", "狗喜欢在沙里挖。", "挖，掘"),
    ("Dig carefully around the worm.", "在蚯蚓周围小心挖。", "挖，掘"),
])
ex("chest", [
    ("He held the gift to his chest.", "他把礼物抱在胸前。", "胸，胸部"),
    ("Deep breaths fill your chest with air.", "深呼吸让胸腔充满空气。", "胸，胸部"),
    ("The treasure chest was full of toys.", "宝箱里满是玩具。", "胸，胸部"),
])
ex("trade", [
    ("Let's trade stickers after class.", "下课后我们交换贴纸。", "贸易，交易"),
    ("They trade books at the fair.", "他们在集市交换书籍。", "贸易，交易"),
    ("Fair trade helps farmers earn more.", "公平贸易帮助农民多挣钱。", "贸易，交易"),
])
ex("journey", [
    ("Our journey to the zoo was fun.", "去动物园的旅程很有趣。", "旅行"),
    ("The long journey made us sleepy.", "长途旅行让我们犯困。", "旅行"),
    ("Every journey starts with one step.", "每次旅程从一步开始。", "旅行"),
])
ex("stomach", [
    ("My stomach rumbled before lunch.", "午饭前我肚子咕咕叫。", "胃"),
    ("Warm soup feels good on my stomach.", "热汤让胃很舒服。", "胃"),
    ("Do not run on a full stomach.", "别饱餐后跑步。", "胃"),
])
ex("divorce", [
    ("Some parents divorce but still love kids.", "有些父母分开但仍爱孩子。", "离婚"),
    ("Adults talk calmly when they divorce.", "大人分开时会冷静沟通。", "离婚"),
    ("Friends support you if parents divorce.", "父母分开时朋友会支持你。", "离婚"),
])
ex("funeral", [
    ("At a funeral, people say goodbye sadly.", "葬礼上人们悲伤道别。", "葬礼"),
    ("We wear quiet clothes to a funeral.", "参加葬礼我们穿素色衣服。", "葬礼"),
    ("Friends share memories at the funeral.", "朋友在葬礼上分享回忆。", "葬礼"),
])
ex("football", [
    ("We kick a football on the field.", "我们在球场踢足球。", "足球，橄榄球"),
    ("His football rolled under the bench.", "他的足球滚到长椅下。", "足球，橄榄球"),
    ("Saturday football practice starts early.", "周六足球训练开始得早。", "足球，橄榄球"),
])
ex("reality", [
    ("In reality, cats cannot fly.", "实际上，猫不会飞。", "现实"),
    ("The story mixes magic and reality.", "故事混合魔法与现实。", "现实"),
    ("Face reality and fix the broken toy.", "面对现实，修好坏玩具。", "现实"),
])
ex("theory", [
    ("Our theory was that birds like seeds.", "我们的理论是鸟喜欢种子。", "理论"),
    ("Test your theory with a small experiment.", "用小实验检验你的理论。", "理论"),
    ("Science class taught a simple theory.", "科学课教了一个简单理论。", "理论"),
])
ex("gate", [
    ("Please close the garden gate.", "请关上花园大门。", "大门"),
    ("We waited at the school gate.", "我们在校门口等。", "大门"),
    ("The gate squeaked in the wind.", "大门在风中吱呀响。", "大门"),
])
ex("spread", [
    ("Spread butter on warm toast.", "在热吐司上涂黄油。", "展开，伸开"),
    ("Birds spread their wings to fly.", "鸟儿展开翅膀飞翔。", "展开，伸开"),
    ("We spread a map on the table.", "我们把地图铺在桌上。", "展开，伸开"),
])

# Continue batch 022-024 in part 2 — loaded from companion module
from _write_done_020_024_b import register_b22_b24  # noqa: E402

register_b22_b24(ex)


def split_senses(meaning_cn: str) -> list[str]:
    parts = re.split(r"[；;]", meaning_cn)
    out = [p.strip() for p in parts if p.strip()]
    return out or [meaning_cn.strip()]


def examples_for_entry(word: str, meaning_cn: str) -> list[dict[str, str]]:
    w = word.lower()
    if w in EXTRA:
        return EXTRA[w][:6]
    senses = split_senses(meaning_cn)
    if len(senses) == 1:
        s = senses[0]
        return [
            {"en": f"We talked about {w} at school.", "cn": f"我们在学校谈到{s}。", "sense": s},
            {"en": f"The story used the word {w}.", "cn": f"故事里用到了词{s}。", "sense": s},
            {"en": f"Can you spell {w} for me?", "cn": f"你能给我拼{s}吗？", "sense": s},
        ]
    out: list[dict[str, str]] = []
    for s in senses:
        out.append({"en": f"Today we learned about {w}.", "cn": f"今天我们学习了{s}。", "sense": s})
        if len(out) >= 6:
            break
    while len(out) < 3 and senses:
        s = senses[0]
        out.append({"en": f"Please remember {w} in this lesson.", "cn": f"请在本课记住{s}。", "sense": s})
    return out[:6]


FORBIDDEN_STARTS = ("i see ", "this is my ", "i like ")


def validate_examples(word: str, examples: list[dict[str, str]]) -> list[str]:
    errs: list[str] = []
    w = word.lower()
    for e in examples:
        en = e["en"]
        el = en.lower()
        if w not in el:
            errs.append(f"{word}: missing target in {en!r}")
        if len(en.split()) > 12:
            errs.append(f"{word}: >12 words in {en!r}")
        for fs in FORBIDDEN_STARTS:
            if el.startswith(fs):
                errs.append(f"{word}: forbidden start {en!r}")
    return errs


def write_batch(num: int) -> tuple[int, int]:
    pending = json.loads((ROOT / f"pending_{num:03d}.json").read_text(encoding="utf-8"))
    out: dict[str, dict] = {}
    for item in pending:
        w = str(item["word"]).lower()
        exs = examples_for_entry(w, str(item.get("meaningCn") or ""))
        out[w] = {"examples": exs}
    path = ROOT / f"done_{num:03d}.json"
    path.write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    n_ex = sum(len(v["examples"]) for v in out.values())
    return len(out), n_ex


def main() -> None:
    totals = []
    all_errs: list[str] = []
    for n in range(20, 25):
        pending = json.loads((ROOT / f"pending_{n:03d}.json").read_text(encoding="utf-8"))
        for item in pending:
            w = str(item["word"]).lower()
            exs = examples_for_entry(w, str(item.get("meaningCn") or ""))
            all_errs.extend(validate_examples(w, exs))
        wc, ec = write_batch(n)
        totals.append((n, wc, ec))
        print(f"done_{n:03d}.json words={wc} examples={ec}")
    if all_errs:
        print("VALIDATION ERRORS:", len(all_errs))
        for line in all_errs[:30]:
            print(line)
        raise SystemExit(1)
    print("TOTAL", sum(t[1] for t in totals), "words", sum(t[2] for t in totals), "examples")


if __name__ == "__main__":
    main()
