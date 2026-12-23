#!/usr/bin/env python3
"""One-off writer for done_009..done_015."""
from __future__ import annotations

import json
from pathlib import Path

BATCH = Path(__file__).resolve().parent


def w(word: str, items: list[tuple[str, str, str]]) -> tuple[str, dict]:
    return word, {"examples": [{"en": a, "cn": b, "sense": c} for a, b, c in items]}


BATCHES: dict[int, list[tuple[str, list[tuple[str, str, str]]]]] = {
    9: [
        w(
            "old",
            [
                ("This coat is too old for rain.", "这件外套太旧，不防雨。", "旧的"),
                ("My old friend moved away.", "我的老朋友搬走了。", "老的"),
                ("Grandpa told an old village story.", "爷爷讲了一个古老的故事。", "老的"),
            ],
        ),
        w(
            "which",
            [
                ("Which cup is yours on the table?", "桌上哪个杯子是你的？", "哪一个"),
                ("Which path leads to the park?", "哪条路通向公园？", "哪一个"),
                ("Which book did you pick today?", "你今天选了哪本书？", "哪一个"),
            ],
        ),
        w(
            "big",
            [
                ("A big wave soaked our shoes.", "一个大浪打湿了我们的鞋。", "大的"),
                ("They live in a big yellow house.", "他们住在一栋大黄房子里。", "大的"),
                ("That big truck honked once loudly.", "那辆大卡车大声按了喇叭。", "大的"),
            ],
        ),
        w(
            "lot",
            [
                ("We learned a lot at science camp.", "我们在科学营学到了很多。", "很多"),
                ("A lot of kids came skating today.", "今天很多孩子来滑冰。", "很多"),
                ("Thanks a lot for the warm ride.", "非常感谢你载我们一程。", "很多"),
            ],
        ),
        w(
            "hello",
            [
                ("Hello, we are new in town.", "你好，我们刚搬来。", "你好"),
                ("She waved hello from the gate.", "她在门口挥手问好。", "你好"),
                ("Say hello to your art teacher.", "向美术老师问好。", "你好"),
            ],
        ),
        w(
            "nice",
            [
                ("What nice weather for kite flying!", "放风筝的天气真好！", "好的"),
                ("He gave a nice smile to us.", "他朝我们友好地笑了笑。", "友好的"),
                ("That was nice of you to help.", "你来帮忙真好。", "友好的"),
            ],
        ),
        w(
            "believe",
            [
                ("I believe you can climb higher.", "我相信你能爬得更高。", "相信"),
                ("Hard to believe it snowed in April.", "很难相信四月会下雪。", "相信"),
                ("Do you believe in friendly ghosts?", "你相信友好的幽灵吗？", "相信"),
            ],
        ),
        w(
            "girl",
            [
                ("The girl drew a green dragon.", "女孩画了一条绿龙。", "女孩"),
                ("A girl won the relay race.", "一个女孩赢了接力赛。", "女孩"),
                ("That girl plays the flute well.", "那个女孩长笛吹得很好。", "女孩"),
            ],
        ),
        w(
            "someone",
            [
                ("Someone left these red gloves.", "有人落下了这副红手套。", "某人"),
                ("Someone knocked on our front door.", "有人敲了我们前门。", "某人"),
                ("Did someone call my name outside?", "外面有人叫我的名字吗？", "某人"),
            ],
        ),
        w(
            "fine",
            [
                ("I feel fine after a short rest.", "休息一会儿我就好了。", "很好"),
                ("The soup tastes fine now, thanks.", "汤现在味道不错，谢谢。", "很好"),
                ("Everything is fine at home today.", "今天家里一切都好。", "很好"),
            ],
        ),
        w(
            "kind",
            [
                ("A kind nurse helped my mom.", "一位好心的护士帮了妈妈。", "体贴的"),
                ("It was kind to share your seat.", "分享座位很体贴。", "体贴的"),
                ("What a kind thing to say!", "说这话真体贴！", "体贴的"),
            ],
        ),
        w(
            "every",
            [
                ("Every child got a blue balloon.", "每个孩子拿到一个蓝气球。", "每一个"),
                ("Water every plant on Tuesdays.", "每周二给每盆植物浇水。", "每一个"),
                ("Every star seems to twinkle tonight.", "今晚每颗星都在闪。", "每一个"),
            ],
        ),
        w(
            "ok",
            [
                ("Is it ok to open the window?", "开窗可以吗？", "好"),
                ("I am ok after the small fall.", "轻轻摔了一下我没事。", "行"),
                ("Your idea sounds ok to me.", "我觉得你的主意行。", "好"),
            ],
        ),
        w(
            "through",
            [
                ("We walked through the dark tunnel.", "我们穿过了黑暗的隧道。", "穿过"),
                ("Sunlight shines through the glass door.", "阳光透过玻璃门照进来。", "穿过"),
                ("Read through page ten for homework.", "作业读到第十页。", "穿过"),
            ],
        ),
        w(
            "being",
            [
                ("Being quiet helps us think clearly.", "安静有助于我们思考。", "正在"),
                ("Thank you for being brave today.", "谢谢你今天这么勇敢。", "正在"),
                ("Being late makes me rush a lot.", "迟到让我总是很赶。", "存在"),
            ],
        ),
        w(
            "course",
            [
                ("Of course I will help you.", "我当然会帮你。", "当然"),
                ("We take art course on Fridays.", "我们周五上美术课。", "课程"),
                ("The course ends at three o'clock.", "课程三点结束。", "课程"),
            ],
        ),
        w(
            "stay",
            [
                ("Stay with the group on trails.", "在小路上要和队伍待在一起。", "留下"),
                ("Stay calm during the fire drill.", "消防演练时保持冷静。", "保持"),
                ("Can you stay for hot cocoa?", "你能留下来喝热可可吗？", "留下"),
            ],
        ),
        w(
            "left",
            [
                ("Turn left at the small bakery.", "在小面包店处左转。", "左边"),
                ("My left shoe has mud on it.", "我左脚的鞋上有泥。", "左边"),
                ("The left path goes uphill slowly.", "左边的小路慢慢上坡。", "左边"),
            ],
        ),
        w(
            "dad",
            [
                ("Dad fixes bikes on quiet Sundays.", "爸爸在安静的周日修自行车。", "爸爸"),
                ("My dad cooks tasty tomato soup.", "爸爸做美味的番茄汤。", "爸爸"),
                ("Dad drives us to school early.", "爸爸早早开车送我们上学。", "爸爸"),
            ],
        ),
        w(
            "enough",
            [
                ("We have enough chairs for guests.", "我们有足够的椅子给客人。", "足够"),
                ("That is enough sugar in tea.", "茶里糖已经够了。", "足够"),
                ("Warm coats are enough for today.", "今天穿暖外套就够了。", "足够"),
            ],
        ),
        w(
            "may",
            [
                ("May I borrow your red pen?", "我可以借你的红笔吗？", "可以"),
                ("It may snow again this week.", "这周可能再下雪。", "可能"),
                ("You may sit by the window.", "你可以坐在窗边。", "可以"),
            ],
        ),
        w(
            "wrong",
            [
                ("That math answer is wrong, retry.", "那道数学题错了，再试。", "错的"),
                ("Something smells wrong in the fridge.", "冰箱里有什么味道不对。", "错的"),
                ("We took the wrong turn near school.", "我们在学校附近拐错了弯。", "错的"),
            ],
        ),
        w(
            "world",
            [
                ("Maps show our big round world.", "地图展示我们圆大的世界。", "世界"),
                ("Children around the world love games.", "世界各地的孩子都爱游戏。", "世界"),
                ("The world looks blue from space.", "从太空看世界是蓝色的。", "世界"),
            ],
        ),
        w(
            "bad",
            [
                ("Too much candy is bad for teeth.", "糖太多对牙齿不好。", "坏的"),
                ("We had bad luck with the rain.", "下雨让我们运气不好。", "坏的"),
                ("A bad storm passed last night.", "昨晚过了一阵坏风暴。", "坏的"),
            ],
        ),
        w(
            "might",
            [
                ("We might visit the city zoo.", "我们可能会去城市动物园。", "可能"),
                ("It might get windy this afternoon.", "今天下午可能会刮风。", "可能"),
                ("You might like this folk song.", "你可能会喜欢这首民歌。", "可能"),
            ],
        ),
        w(
            "three",
            [
                ("Three ducks swam in a row.", "三只鸭子排成一行游。", "三"),
                ("Count to three before you jump.", "跳之前数到三。", "三"),
                ("She has three tiny gray kittens.", "她有三只小灰猫。", "三"),
            ],
        ),
        w(
            "today",
            [
                ("Today we plant tomato seeds outside.", "今天我们在外面种番茄籽。", "今天"),
                ("What day is it today, Mom?", "妈妈，今天星期几？", "今天"),
                ("Rain today kept us reading indoors.", "今天下雨我们待在室内读书。", "今天"),
            ],
        ),
        w(
            "another",
            [
                ("Can I have another apple slice?", "我能再要一片苹果吗？", "另一个"),
                ("Let us try another route home.", "我们换另一条路回家吧。", "另一个"),
                ("Another bus comes in five minutes.", "五分钟后还有一班车。", "另一个"),
            ],
        ),
        w(
            "understand",
            [
                ("I understand the game rules now.", "我现在懂游戏规则了。", "理解"),
                ("Do you understand the math question?", "你懂这道数学题吗？", "理解"),
                ("Kids understand more than we guess.", "孩子懂得比我们想的多。", "理解"),
            ],
        ),
        w(
            "hear",
            [
                ("I hear birds outside my window.", "我听到窗外有鸟叫。", "听见"),
                ("Did you hear the school bell ring?", "你听到校铃响了吗？", "听见"),
                ("Speak up so I can hear you.", "大声点我才能听见。", "听见"),
            ],
        ),
        w(
            "remember",
            [
                ("Remember to lock the back door.", "记得锁后门。", "记得"),
                ("I remember our trip to the sea.", "我记得我们去海边的旅行。", "记得"),
                ("Try to remember each classmate name.", "尽量记住每个同学的名字。", "记得"),
            ],
        ),
        w(
            "ask",
            [
                ("Ask if you need extra help.", "需要帮助就问。", "问"),
                ("May I ask one quick question?", "我可以问个快问题吗？", "问"),
                ("Do not ask mean things in class.", "上课别问刻薄的话。", "问"),
            ],
        ),
        w(
            "own",
            [
                ("She has her own desk at school.", "她在学校有自己的课桌。", "自己的"),
                ("I grew my own tomatoes this summer.", "今年夏天我种了自己的番茄。", "自己的"),
                ("Build your own card tower carefully.", "小心搭你自己的纸牌塔。", "自己的"),
            ],
        ),
        w(
            "same",
            [
                ("We wore the same team shirts.", "我们穿了同样的队服。", "相同的"),
                ("It is the same book as mine.", "这书和我的一样。", "相同的"),
                ("They picked the same ice flavor.", "他们选了同样的冰淇淋口味。", "相同的"),
            ],
        ),
        w(
            "show",
            [
                ("Our class show starts at six.", "我们班演出六点开始。", "展示"),
                ("Let us show Grandpa the map.", "我们把地图给爷爷看。", "展示"),
                ("Will you show how knots work?", "你能演示打结吗？", "展示"),
            ],
        ),
        w(
            "else",
            [
                ("What else is in your backpack?", "你背包里还有什么？", "另外"),
                ("Anyone else want grape juice?", "还有谁要葡萄汁吗？", "另外"),
                ("Hurry, or else we miss the bus.", "快点，不然赶不上公交。", "另外"),
            ],
        ),
        w(
            "found",
            [
                ("We found a feather on the trail.", "我们在小径上找到一根羽毛。", "找到了"),
                ("She found her ring in the sand.", "她在沙子里找到了戒指。", "找到了"),
                ("They found smooth rocks by the stream.", "他们在溪边找到光滑的石头。", "找到了"),
            ],
        ),
        w(
            "next",
            [
                ("Next, we mix flour and eggs.", "接下来我们混合面粉和鸡蛋。", "下一个"),
                ("Who is next in the lunch line?", "午餐队下一个是谁？", "下一个"),
                ("See you next Monday after school.", "下周一放学后见。", "下一个"),
            ],
        ),
        w(
            "care",
            [
                ("Take care on the icy steps.", "结冰台阶上小心。", "照料"),
                ("I care about my close friends.", "我关心我的好朋友。", "关心"),
                ("Plants need daily care and water.", "植物需要每天照料和浇水。", "照料"),
            ],
        ),
        w(
            "car",
            [
                ("The red car stopped very quickly.", "红色汽车停得很快。", "小汽车"),
                ("We washed the car in the driveway.", "我们在车道上洗了车。", "小汽车"),
                ("Their car has a bike rack.", "他们的车有自行车架。", "小汽车"),
            ],
        ),
    ],
    10: [
        w("son", [("Their son learns piano after school.", "他们的儿子放学后学钢琴。", "儿子"), ("The son helped carry grocery bags.", "儿子帮忙提食品袋。", "儿子"), ("Our son draws maps of parks.", "我们的儿子画公园地图。", "儿子")]),
        w("try", [("Try to tie your shoes alone.", "试着自己系鞋带。", "尝试"), ("I will try a new sport.", "我要尝试一项新运动。", "尝试"), ("Let us try again after lunch.", "午饭后我们再试。", "尝试")]),
        w("woman", [("A woman sold us fresh bread.", "一位女士卖给我们新鲜面包。", "女人"), ("The woman reads stories to toddlers.", "那位女士给幼儿读故事。", "女人"), ("That woman runs the small library.", "那位女士管理小图书馆。", "女人")]),
        w("hi", [("Hi, is this seat free?", "嗨，这个座位空吗？", "嗨"), ("He said hi with a big wave.", "他大幅挥手说嗨。", "嗨"), ("We shouted hi to the hikers.", "我们向徒步者喊你好。", "你好")]),
        w("many", [("Many birds rested on the wire.", "许多鸟停在电线上。", "许多"), ("How many stars can you count?", "你能数多少颗星？", "许多"), ("Many hands make light work.", "人多好办事。", "许多")]),
        w("mind", [("Do you mind if I sit here?", "你介意我坐这儿吗？", "介意"), ("Keep an open mind in class.", "上课保持开放头脑。", "头脑"), ("My mind feels tired after tests.", "考试后我觉得脑子累。", "头脑")]),
        w("best", [("She is my best friend ever.", "她是我最好的朋友。", "最好的"), ("Try your best on the quiz.", "测验尽你最大努力。", "最好的"), ("This is the best view here.", "这是这里最好的风景。", "最好的")]),
        w("mom", [("Mom packs fruit in my lunch.", "妈妈在我午餐里装水果。", "妈妈"), ("My mom teaches me to cook.", "妈妈教我做饭。", "妈妈"), ("Mom reads aloud before bedtime.", "妈妈睡前朗读。", "妈妈")]),
        w("morning", [("Morning light fills the kitchen.", "晨光洒满厨房。", "早晨"), ("We jog every cool morning.", "每个凉爽早晨我们慢跑。", "早晨"), ("What a busy morning at school!", "学校早晨真忙！", "早晨")]),
        w("boy", [("The boy built a tall sand tower.", "男孩堆了高沙塔。", "男孩"), ("A boy shared his umbrella today.", "一个男孩今天分享了伞。", "男孩"), ("That boy collects shiny pebbles.", "那个男孩收集亮石子。", "男孩")]),
        w("together", [("We sang together on the stage.", "我们在舞台上一起唱。", "一起"), ("Mix the colors together slowly.", "慢慢把颜色混在一起。", "一起"), ("Family ate dinner together tonight.", "今晚全家一起吃饭。", "一起")]),
        w("yourself", [("Believe in yourself during races.", "比赛时要相信自己。", "你自己"), ("Help yourself to some crackers.", "请自己拿些饼干。", "你自己"), ("Did you hurt yourself on the slide?", "你在滑梯上伤到自己了吗？", "你自己")]),
        w("job", [("Her job is to guide tours.", "她的工作是当导游。", "工作"), ("Good job cleaning the art room!", "美术室打扫得好！", "工作"), ("Dad got a new job downtown.", "爸爸在市中心有了新工作。", "工作")]),
        w("family", [("Our family hikes every spring.", "我们家每年春天去徒步。", "家庭"), ("Family game night is on Fridays.", "家庭游戏之夜在周五。", "家庭"), ("The whole family cheered at goals.", "全家进球时都在欢呼。", "家庭")]),
        w("real", [("Is that a real owl outside?", "外面那是真猫头鹰吗？", "真正的"), ("We saw real snow for once.", "我们难得见到真雪。", "真正的"), ("Her smile felt warm and real.", "她的笑容温暖又真诚。", "真正的")]),
        w("without", [("I cannot sleep without my book.", "没有书我睡不着。", "没有"), ("Run without shoes on hot sand.", "别在热沙上光脚跑。", "不带"), ("Tea tastes bitter without honey.", "茶不加蜜很苦。", "没有")]),
        w("room", [("My room has a blue lamp.", "我房间有盏蓝灯。", "房间"), ("Make room for the wheelchair.", "给轮椅腾出空间。", "房间"), ("There is room for one more.", "还能再坐一个人。", "房间")]),
        w("already", [("I already finished my spelling list.", "我已经完成拼写单了。", "已经"), ("The bus already left the stop.", "公交车已经离开车站了。", "已经"), ("Are you already awake this early?", "你这么早就醒了吗？", "已经")]),
        w("move", [("Please move your chair forward.", "请把椅子往前挪。", "移动"), ("Clouds move fast before storms.", "暴风雨前云移动很快。", "移动"), ("We move to a new town soon.", "我们很快搬到新城镇。", "移动")]),
        w("most", [("Most kids like the science lab.", "大多数孩子喜欢科学实验室。", "大多数"), ("Who ate the most berries?", "谁吃的浆果最多？", "大多数"), ("Most days we walk to school.", "大多数时候我们走路上学。", "大多数")]),
        w("live", [("We live near the river bank.", "我们住在河岸附近。", "居住"), ("Fish live deep in cold lakes.", "鱼生活在冷湖深处。", "居住"), ("They live a busy city life.", "他们过着忙碌的城市生活。", "生活")]),
        w("miss", [("I miss Grandma when she travels.", "奶奶旅行时我想念她。", "想念"), ("Do not miss the last train.", "别错过末班车。", "错过"), ("We miss one puzzle piece still.", "我们还缺一块拼图。", "错过")]),
        w("both", [("Both twins wear green scarves.", "双胞胎都戴绿围巾。", "两者都"), ("I like both flavors of ice cream.", "两种冰淇淋口味我都喜欢。", "两者都"), ("Both teams shook hands politely.", "两队礼貌地握手。", "两者都")]),
        w("once", [("Once I saw a shooting star.", "我曾经见过流星。", "曾经"), ("Read the note at least once.", "至少读一遍便条。", "一次"), ("We met once at the fair.", "我们在集市见过一次。", "一次")]),
        w("ready", [("Are you ready for the hike?", "你准备好徒步了吗？", "准备好"), ("Lunch is ready on the table.", "午饭在桌上准备好了。", "准备好"), ("Get ready before the bell rings.", "铃响前准备好。", "准备好")]),
        w("used", [("I used to fear loud thunder.", "我过去怕大声打雷。", "习惯"), ("This coat is gently used.", "这件外套是二手的。", "用过的"), ("We used maps before phones existed.", "有手机前我们用地图。", "用过的")]),
        w("idea", [("That is a clever recycling idea.", "这是个巧妙的回收主意。", "主意"), ("Share your idea with the group.", "把你的主意告诉小组。", "主意"), ("Great idea to bring extra water.", "带额外水是个好主意。", "主意")]),
        w("hold", [("Hold the ladder while I climb.", "我爬时扶住梯子。", "握住"), ("Hold my hand near the street.", "在马路边牵我的手。", "握住"), ("Can you hold this tray steady?", "你能端稳这个托盘吗？", "握住")]),
        w("happy", [("Happy kids ran through sprinklers.", "开心的孩子穿过喷淋器跑。", "高兴的"), ("I am happy you came early.", "你早来我很开心。", "高兴的"), ("A happy tune played on radio.", "收音机放着欢快的曲子。", "高兴的")]),
        w("such", [("It was such a long queue.", "队伍排得真长。", "这样的"), ("I have never seen such colors.", "我从没见过这样的颜色。", "这样的"), ("Such noise came from the gym.", "体育馆传来这样的喧闹。", "这样的")]),
        w("also", [("I also like drawing comics.", "我也喜欢画漫画。", "也"), ("She also plays the cello.", "她也拉大提琴。", "也"), ("We also need two more chairs.", "我们还需要两把椅子。", "也")]),
        w("pretty", [("The garden looks pretty in May.", "五月花园很漂亮。", "漂亮的"), ("That pretty bowl holds oranges.", "那个漂亮的碗装橙子。", "漂亮的"), ("Pretty lights hung over the street.", "街上挂着漂亮的灯。", "漂亮的")]),
        w("bit", [("Wait a bit before you dive.", "跳水前等一会儿。", "一点"), ("I am a bit tired tonight.", "今晚我有点累。", "一点"), ("Add a bit of salt, please.", "请加一点点盐。", "一点")]),
        w("yet", [("Are you done yet with homework?", "作业做完了吗？", "还"), ("Not yet, I need five minutes.", "还没，我还要五分钟。", "尚未"), ("The best part is yet to come.", "精彩部分还没来。", "尚未")]),
        w("whole", [("We ate the whole melon together.", "我们一起吃完了整个瓜。", "整个"), ("The whole class clapped loudly.", "全班大声鼓掌。", "整个"), ("Pack the whole kit in back.", "把整个工具包装后面。", "整个")]),
        w("start", [("Start the timer when I nod.", "我点头就开始计时。", "开始"), ("School will start after holidays.", "假期后开学。", "开始"), ("Let us start with warm ups.", "我们先热身吧。", "开始")]),
        w("use", [("Use a ruler to draw lines.", "用尺子画线。", "使用"), ("May I use your glue stick?", "我能用你的胶棒吗？", "使用"), ("We use bins for recycling paper.", "我们用箱子回收纸。", "使用")]),
        w("while", [("Read while you wait for bus.", "等公交时看书。", "当……时"), ("Nap for a short while, okay?", "小睡一会儿，好吗？", "一会儿"), ("While it rains, we play indoors.", "下雨时我们在室内玩。", "当……时")]),
        w("since", [("Since Monday, I practice drums.", "从周一开始我练鼓。", "自从"), ("Since you asked, here is help.", "既然你问了，我来帮忙。", "因为"), ("It has been quiet since noon.", "中午以来一直很安静。", "自从")]),
        w("wife", [("His wife grows herbs on balcony.", "他的妻子在阳台种香草。", "妻子"), ("The wife planned a surprise party.", "妻子策划了惊喜派对。", "妻子"), ("My uncle and his wife visited.", "叔叔和婶婶来拜访了。", "妻子")]),
    ],
    11: [
        w("guess", [("Guess how many marbles I hid.", "猜我藏了多少弹珠。", "猜"), ("I guess it will stay sunny.", "我猜会一直晴天。", "猜"), ("Take a guess before you peek.", "偷看前先猜一下。", "猜")]),
        w("tomorrow", [("Tomorrow we visit the science museum.", "明天我们去科学博物馆。", "明天"), ("Pack your bag for tomorrow early.", "早点为明天收拾包。", "明天"), ("Rain tomorrow may cancel the match.", "明天下雨可能取消比赛。", "明天")]),
        w("matter", [("Does it matter which pen I use?", "用哪支笔重要吗？", "要紧"), ("That is a small matter now.", "那是件小事了。", "事情"), ("Tell me what the matter is.", "告诉我出什么事了。", "事情")]),
        w("meet", [("Let us meet by the fountain.", "我们在喷泉边见面吧。", "见面"), ("Nice to meet your cousin!", "很高兴见到你表弟！", "见面"), ("We meet every Tuesday after school.", "我们每周二放学后见面。", "见面")]),
        w("bring", [("Bring a towel to the pool.", "去泳池带条毛巾。", "带来"), ("Who will bring the picnic blanket?", "谁带野餐毯？", "带来"), ("Bring your sketchbook to the park.", "带素描本去公园。", "带来")]),
        w("tonight", [("Tonight we watch the meteor shower.", "今晚我们看流星雨。", "今晚"), ("Homework is due tonight at eight.", "作业今晚八点前要交。", "今晚"), ("Will it freeze tonight outside?", "今晚外面会结冰吗？", "今晚")]),
        w("everyone", [("Everyone clapped after the song.", "歌后大家都鼓掌。", "每个人"), ("Everyone needs a turn to speak.", "每个人都要轮流发言。", "每个人"), ("Did everyone get a name tag?", "每个人都拿到姓名牌了吗？", "每个人")]),
        w("hard", [("This puzzle is hard but fun.", "这个拼图难但好玩。", "困难的"), ("The ground feels hard and dry.", "地面又硬又干。", "硬的"), ("Study hard before the small test.", "小测前要努力学。", "困难的")]),
        w("alone", [("She read alone under the tree.", "她独自在树下读书。", "独自"), ("Never walk home alone at night.", "晚上别独自走回家。", "独自"), ("I like quiet time alone sometimes.", "我有时喜欢独处安静。", "独自")]),
        w("myself", [("I made this kite myself.", "这风筝是我自己做的。", "我自己"), ("I hurt myself on a thorn.", "我被刺扎到了。", "我自己"), ("I talk to myself while drawing.", "画画时我会自言自语。", "我自己")]),
        w("school", [("School starts with morning songs.", "学校以晨歌开始。", "学校"), ("Our school has a big garden.", "我们学校有个大花园。", "学校"), ("Walk to school with your buddy.", "和同学一起走路上学。", "学校")]),
        w("end", [("The film end made us cheer.", "电影结尾让我们欢呼。", "结束"), ("We reached the trail end together.", "我们一起走到小径尽头。", "尽头"), ("End the game when it rains.", "下雨就结束游戏。", "结束")]),
        w("saying", [("He keeps saying funny rhymes.", "他不停说有趣的顺口溜。", "说"), ("That old saying warns about pride.", "那句老话提醒别骄傲。", "谚语"), ("Stop saying mean words, please.", "请别说刻薄的话。", "说")]),
        w("phone", [("My phone buzzed with a reminder.", "手机震动提醒我了。", "电话"), ("Answer the phone on the second ring.", "第二声铃响接电话。", "电话"), ("We share one phone at home.", "家里共用一部手机。", "电话")]),
        w("problem", [("We solved the math problem together.", "我们一起解出数学题。", "问题"), ("No problem, I can wait longer.", "没问题，我可以多等。", "问题"), ("Tell a grown-up about the problem.", "把问题告诉大人。", "问题")]),
        w("few", [("Only a few clouds remain now.", "现在只剩几朵云。", "几个"), ("Few birds sing in winter.", "冬天很少有鸟唱歌。", "很少"), ("Take a few deep breaths, calm down.", "深吸几口气，冷静下来。", "几个")]),
        w("ago", [("Two years ago we moved here.", "两年前我们搬来这儿。", "以前"), ("Long ago people used horse carts.", "很久以前人们用马车。", "以前"), ("I met her a week ago.", "我一周前见过她。", "以前")]),
        w("anyone", [("Anyone may join the chess club.", "任何人都能加入象棋社。", "任何人"), ("Did anyone see my green scarf?", "有人看见我的绿围巾吗？", "任何人"), ("Ask anyone for directions downtown.", "去市中心可向任何人问路。", "任何人")]),
        w("hope", [("I hope we win the relay.", "我希望接力赛我们能赢。", "希望"), ("Never lose hope during hard times.", "困难时别失去希望。", "希望"), ("Our hope is a safe trip.", "我们希望旅途平安。", "希望")]),
        w("until", [("Wait until the light turns green.", "等到灯变绿再走。", "直到"), ("Play outside until dinner time.", "在外面玩到晚饭时间。", "直到"), ("I stayed up until ten reading.", "我读书到十点才睡。", "直到")]),
        w("lost", [("We got lost near the old bridge.", "我们在老桥附近迷路了。", "迷路的"), ("I lost my ticket in the crowd.", "我在人群里丢了票。", "丢失的"), ("The lost puppy found its home.", "走丢的小狗找到了家。", "迷路的")]),
        w("police", [("Police helped traffic move smoothly.", "警察帮忙疏导交通。", "警察"), ("Call the police if you feel unsafe.", "觉得不安全就报警。", "警察"), ("The police dog found the keys.", "警犬找到了钥匙。", "警察")]),
        w("excuse", [("Excuse me, may I pass through?", "借过一下，我可以过去吗？", "原谅"), ("That is no excuse for rudeness.", "那不是无礼的借口。", "借口"), ("Please excuse my messy handwriting.", "请原谅我的字写得乱。", "原谅")]),
        w("turn", [("Take the next turn to left.", "下一个弯口向左转。", "转"), ("It is your turn to roll dice.", "轮到你掷骰子了。", "轮到"), ("Leaves turn gold in autumn.", "秋天叶子变金黄。", "转")]),
        w("business", [("Dad runs a small bike business.", "爸爸经营小自行车生意。", "生意"), ("Mind your own business, please.", "请别管闲事。", "事务"), ("Business hours end at six.", "营业六点结束。", "生意")]),
        w("case", [("In that case, we stay home.", "那样的话我们待在家。", "情况"), ("Pack pencils in a sturdy case.", "把铅笔装进坚固的盒子。", "箱子"), ("Each case needs a clear label.", "每个箱子要贴清楚标签。", "箱子")]),
        w("true", [("Is it true that owls hoot?", "猫头鹰会咕咕叫是真的吗？", "真的"), ("Her story sounded true to me.", "我觉得她的故事是真的。", "真的"), ("Stay true to your kind promise.", "要守着你友善的承诺。", "真的")]),
        w("soon", [("Summer break starts very soon.", "暑假很快开始。", "很快"), ("See you soon after the trip.", "旅行后很快见。", "很快"), ("Rain will stop soon, I think.", "我想雨很快会停。", "很快")]),
        w("each", [("Each student got a seed packet.", "每个学生拿到一包种子。", "每个"), ("We gave each bird some crumbs.", "我们给每只鸟一些碎屑。", "每个"), ("Read each sign before you enter.", "进去前读每个标志。", "每个")]),
        w("worry", [("Do not worry about the quiz.", "别担心小测验。", "担心"), ("Mom felt worry during the storm.", "暴风雨时妈妈很担心。", "担心"), ("Worry makes sleep hard sometimes.", "担心有时让人难入睡。", "担心")]),
        w("later", [("We can bake cookies later.", "我们可以待会儿烤饼干。", "稍后"), ("See you later at the gate.", "待会儿门口见。", "稍后"), ("Years later, they still write.", "多年后他们仍通信。", "后来")]),
        w("year", [("This year we learn to swim.", "今年我们学游泳。", "年"), ("Happy new year to you all!", "祝大家新年快乐！", "年"), ("One year has four fun seasons.", "一年有四个有趣的季节。", "年")]),
        w("watch", [("I watch clouds from the porch.", "我在门廊看云。", "观看"), ("My watch beeps at seven sharp.", "我的手表七点整响。", "手表"), ("Watch the pot so it won't boil over.", "看着锅别溢出来。", "观看")]),
        w("music", [("Soft music played during art class.", "美术课时放着轻音乐。", "音乐"), ("She writes music on weekends.", "她周末写音乐。", "音乐"), ("Turn down the music after ten.", "十点后把音乐关小。", "音乐")]),
        w("probably", [("It will probably snow on hills.", "山上可能会下雪。", "大概"), ("She is probably at the library.", "她大概在图书馆。", "大概"), ("We will probably finish before dark.", "我们大概天黑前能完成。", "大概")]),
        w("beautiful", [("The valley looked beautiful at dawn.", "黎明时山谷很美。", "美丽的"), ("What a beautiful melody that was!", "那旋律多美啊！", "美丽的"), ("Beautiful shells lined the wet shore.", "湿岸边排着美丽的贝壳。", "美丽的")]),
        w("doctor", [("The doctor checked my sore throat.", "医生检查了我喉咙痛。", "医生"), ("Call the doctor if fever stays.", "若发烧不退就叫医生。", "医生"), ("Our doctor wears bright green shoes.", "我们的医生穿亮绿鞋。", "医生")]),
        w("thinking", [("Quiet thinking helps me solve puzzles.", "安静思考帮我解谜。", "思考"), ("What are you thinking about now?", "你现在在想什么？", "思考"), ("Deep thinking takes time and patience.", "深入思考要时间和耐心。", "思考")]),
        w("young", [("Young trees need water every week.", "小树每周要浇水。", "年轻的"), ("She is still young but brave.", "她还年轻但很勇敢。", "年轻的"), ("Young pups learn tricks quickly.", "小狗学把戏很快。", "年轻的")]),
        w("second", [("Wait one second before you answer.", "回答前等一秒。", "秒"), ("She finished second in the race.", "她赛跑得了第二名。", "第二"), ("Give me a second to think.", "给我一秒钟想想。", "秒")]),
    ],
    12: [
        w("person", [("That person wears a red hat.", "那个人戴着红帽子。", "人"), ("Each person needs a name tag.", "每个人都需要姓名牌。", "人"), ("A helpful person fixed our flat tire.", "一位热心人帮我们补了胎。", "人")]),
        w("part", [("This part of the map tore.", "地图这部分撕了。", "部分"), ("Take part in the school choir.", "参加学校合唱团。", "部分"), ("Which part goes on top first?", "哪部分先放上面？", "部分")]),
        w("late", [("Sorry, I am late for class.", "对不起，我上课迟到了。", "晚的"), ("We stayed up too late reading.", "我们读书睡得太晚。", "晚的"), ("The train was late in rain.", "下雨时火车晚点了。", "晚的")]),
        w("exactly", [("That is exactly what I meant.", "那正是我的意思。", "确切地"), ("Measure exactly ten centimeters here.", "在这儿正好量十厘米。", "正好"), ("We arrived exactly at noon.", "我们正好中午到。", "正好")]),
        w("under", [("The cat sleeps under the bench.", "猫睡在长椅下。", "在……下面"), ("Hide under the blanket during drills.", "演练时躲在毯子下。", "在……下面"), ("Roots grow under the dark soil.", "根长在黑土下面。", "在……下面")]),
        w("minute", [("Wait one minute before stirring soup.", "搅汤前等一分钟。", "分钟"), ("We were late by five minutes.", "我们晚了五分钟。", "分钟"), ("Every minute counts in relays.", "接力赛每一分钟都重要。", "分钟")]),
        w("pay", [("I will pay for the tickets.", "我来付票钱。", "付钱"), ("Did you pay the library fine?", "你付图书馆罚款了吗？", "付钱"), ("Mom will pay at the counter.", "妈妈要在柜台付款。", "付钱")]),
        w("crazy", [("That crazy wind flipped our hats.", "那阵怪风掀翻了我们的帽子。", "疯狂的"), ("Am I crazy to love winter?", "我喜欢冬天很疯狂吗？", "疯狂的"), ("A crazy idea became our best game.", "一个疯狂主意成了最好游戏。", "疯狂的")]),
        w("forget", [("Do not forget your lunch box.", "别忘了你的午餐盒。", "忘记"), ("I forget names when I am nervous.", "紧张时我会忘名字。", "忘记"), ("Never forget to say thank you.", "别忘了说谢谢。", "忘记")]),
        w("everybody", [("Everybody sang the birthday song.", "大家唱了生日歌。", "每个人"), ("Everybody wash hands before eating.", "吃饭前大家洗手。", "每个人"), ("Did everybody get a fair turn?", "每个人都公平轮到了吗？", "每个人")]),
        w("kid", [("The kid built a cardboard robot.", "小孩用纸板做了机器人。", "小孩"), ("Every kid drew a self portrait.", "每个小孩画了自画像。", "小孩"), ("That kid jumps rope very fast.", "那个小孩跳绳很快。", "小孩")]),
        w("change", [("Weather can change quickly in mountains.", "山里天气变得很快。", "改变"), ("Let us change seats after break.", "休息后我们换座位吧。", "改变"), ("Colors change when we mix paint.", "混合颜料时颜色会改变。", "改变")]),
        w("happen", [("What will happen if we wait?", "要是等我们会发生什么？", "发生"), ("Accidents happen when we rush.", "赶时间时容易出事。", "发生"), ("Did anything fun happen today?", "今天发生什么有趣的事了吗？", "发生")]),
        w("five", [("Five frogs jumped into the pond.", "五只青蛙跳进池塘。", "五"), ("Count to five before hiding.", "躲之前数到五。", "五"), ("She scored five goals in practice.", "她练习进了五个球。", "五")]),
        w("far", [("The farm is far from town.", "农场离城镇很远。", "远的"), ("How far can you throw the ball?", "你能把球扔多远？", "远的"), ("We walked far along the beach.", "我们沿海滩走了很远。", "远的")]),
        w("its", [("The bird built its nest high.", "鸟把巢筑得很高。", "它的"), ("The robot lost its left wheel.", "机器人丢了左轮子。", "它的"), ("Winter lost its icy grip slowly.", "冬天慢慢失去寒意。", "它的")]),
        w("whatever", [("Take whatever snack you prefer.", "你想吃什么零食就拿什么。", "无论什么"), ("Whatever happens, stay with friends.", "无论发生什么都要和朋友在一起。", "无论什么"), ("Choose whatever color you like best.", "选你最喜欢的颜色。", "无论什么")]),
        w("shut", [("Shut the gate so goats stay in.", "关上门让山羊别出去。", "关闭"), ("Please shut the window; rain comes.", "请关窗，要下雨了。", "关闭"), ("The shop will shut at dusk.", "商店黄昏关门。", "关闭")]),
        w("hit", [("The ball hit the fence softly.", "球轻轻打在围栏上。", "击中"), ("Do not hit your drum so hard.", "别那么用力敲鼓。", "打"), ("Lightning hit a tree far away.", "闪电击中了远处的树。", "击中")]),
        w("easy", [("This recipe is easy to follow.", "这食谱很容易做。", "容易的"), ("Take it easy after the long run.", "长跑后放松一下。", "容易的"), ("An easy path leads to the lake.", "一条好走的路通向湖边。", "容易的")]),
        w("check", [("Check your answers one more time.", "再检查一遍答案。", "检查"), ("I will check the weather app.", "我会查天气应用。", "检查"), ("Check that the door is locked.", "确认门已锁好。", "检查")]),
        w("deal", [("We made a fair trade deal.", "我们做了公平交换。", "处理"), ("I can deal with spilled paint.", "洒了的颜料我能处理。", "处理"), ("Big deal, we can fix it.", "没什么大不了，我们能修好。", "处理")]),
        w("different", [("Each leaf looks different in fall.", "秋天每片叶子都不一样。", "不同的"), ("We tried three different routes home.", "我们试了三条不同的回家路。", "不同的"), ("Different drums make different sounds.", "不同的鼓发出不同的声音。", "不同的")]),
        w("means", [("Walking is a safe means of travel.", "步行是一种安全的出行方式。", "手段"), ("We tried other means to fix it.", "我们试了别的办法来修。", "手段"), ("Maps are useful means for hikers.", "地图对徒步者很有用。", "手段")]),
        w("point", [("What is the main point here?", "这里的要点是什么？", "要点"), ("Point to the country on the map.", "在地图上指出那个国家。", "要点"), ("At this point, we need water.", "到这时候我们需要水。", "要点")]),
        w("inside", [("Stay inside during the thunder.", "打雷时待在室内。", "里面"), ("Cookies hide inside the blue tin.", "饼干藏在蓝铁盒里。", "里面"), ("Look inside before you close it.", "关上之前先看看里面。", "里面")]),
        w("somebody", [("Somebody famous opened the fair.", "有位名人来为集市剪彩。", "大人物"), ("Somebody left a note on desk.", "有人在课桌上留了便条。", "大人物"), ("Somebody should help carry boxes.", "应该有人帮忙搬箱子。", "大人物")]),
        w("mine", [("That blue bike is mine.", "那辆蓝自行车是我的。", "我的"), ("The last cookie is mine, sorry.", "最后一块饼干是我的，抱歉。", "我的"), ("This seat is mine, thanks.", "这个座位是我的，谢谢。", "我的")]),
        w("body", [("Stretch your body after long sitting.", "久坐后伸展身体。", "身体"), ("Exercise keeps the body strong.", "运动让身体更强壮。", "身体"), ("Water helps your body stay cool.", "水帮助身体保持凉爽。", "身体")]),
        w("afraid", [("I am afraid of loud thunder.", "我怕大声的雷。", "害怕"), ("Do not be afraid to ask help.", "别害怕求助。", "害怕"), ("She felt afraid on the dark stairs.", "她在黑楼梯上感到害怕。", "害怕")]),
        w("chance", [("Give everyone a chance to speak.", "给每个人说话的机会。", "机会"), ("We had a chance to see whales.", "我们有机会看到鲸鱼。", "机会"), ("Take a chance and try diving.", "抓住机会试试跳水。", "机会")]),
        w("dear", [("Dear friend, thanks for visiting.", "亲爱的朋友，谢谢来访。", "亲爱的"), ("Write dear at the letter start.", "信开头写亲爱的。", "亲爱的"), ("My dear aunt sends warm hugs.", "亲爱的阿姨送来拥抱。", "亲爱的")]),
        w("quite", [("The soup is quite hot still.", "汤还挺烫。", "很"), ("I am quite ready to leave.", "我相当准备好出发了。", "很"), ("That hill is quite steep today.", "今天那座山很陡。", "很")]),
        w("four", [("Four chairs circle the small table.", "四把椅子围着小桌。", "四"), ("We need four eggs for pancakes.", "做薄饼要四个鸡蛋。", "四"), ("Four seasons change the whole year.", "四季改变一整年。", "四")]),
        w("anyway", [("It is raining; let us play anyway.", "下雨了，我们还是玩吧。", "无论如何"), ("Anyway, thanks for the warm ride.", "不管怎样，谢谢载我们。", "无论如何"), ("I lost, but I tried anyway.", "我输了，但我尽力了。", "无论如何")]),
        w("party", [("Our party had games and music.", "我们的聚会有游戏和音乐。", "聚会"), ("Birthday party starts after lunch.", "生日派对午饭后开始。", "聚会"), ("They planned a surprise party quietly.", "他们悄悄策划惊喜派对。", "聚会")]),
        w("fun", [("We had fun building a fort.", "搭堡垒我们玩得很开心。", "乐趣"), ("Math games make learning more fun.", "数学游戏让学习更有趣。", "乐趣"), ("It is fun to skate on ice.", "在冰上滑冰很有趣。", "乐趣")]),
        w("against", [("We voted against the noisy plan.", "我们投票反对吵闹的计划。", "反对"), ("Do not go against safety rules.", "别违反安全规则。", "反对"), ("They spoke against staying out late.", "他们反对太晚待在外面。", "反对")]),
        w("word", [("Learn one new word each day.", "每天学一个新单词。", "单词"), ("Spell the word slowly and clearly.", "慢慢清楚地拼这个单词。", "单词"), ("That kind word cheered her up.", "那句友善的话让她开心。", "单词")]),
        w("important", [("Sleep is important for growing kids.", "睡眠对成长中的孩子很重要。", "重要的"), ("It is important to tell the truth.", "说实话很重要。", "重要的"), ("An important meeting starts at nine.", "重要会议九点开始。", "重要的")]),
    ],
}


def main() -> None:
    for num, entries in BATCHES.items():
        data = dict(entries)
        path = BATCH / f"done_{num:03d}.json"
        path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"wrote {path.name} words={len(data)}")


if __name__ == "__main__":
    main()
