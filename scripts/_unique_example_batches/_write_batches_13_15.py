#!/usr/bin/env python3
"""Writer for done_013..done_015."""
from __future__ import annotations

import json
from pathlib import Path

BATCH = Path(__file__).resolve().parent


def w(word: str, items: list[tuple[str, str, str]]) -> tuple[str, dict]:
    return word, {"examples": [{"en": a, "cn": b, "sense": c} for a, b, c in items]}


BATCHES: dict[int, list[tuple[str, dict]]] = {
    13: [
        w("set", [("Set the bowl on the mat.", "把碗放在垫子上。", "放置"), ("Set the timer for ten minutes.", "定时器设十分钟。", "放置"), ("We set goals for the new term.", "我们为新学期定目标。", "放置")]),
        w("shall", [("Shall we walk to the lake?", "我们走去湖边好吗？", "将"), ("I shall bring extra blankets tonight.", "今晚我会多带毯子。", "将"), ("Shall I read the next chapter?", "我来读下一章好吗？", "将")]),
        w("story", [("Grandpa told a funny pirate story.", "爷爷讲了一个有趣的海盗故事。", "故事"), ("Her story won the school contest.", "她的故事赢了校内比赛。", "故事"), ("Write a short story about robots.", "写一个关于机器人的短故事。", "故事")]),
        w("number", [("What number comes after nine?", "九后面是什么数？", "数"), ("Dial the number on the card.", "拨打卡片上的号码。", "数"), ("A large number of ducks landed.", "大量鸭子降落了。", "数")]),
        w("daughter", [("Their daughter plays violin well.", "他们的女儿小提琴拉得好。", "女儿"), ("The daughter helped bake muffins.", "女儿帮忙烤松饼。", "女儿"), ("Our daughter draws maps of stars.", "我们的女儿画星图。", "女儿")]),
        w("least", [("At least bring a rain coat.", "至少带件雨衣。", "最小的"), ("Who ate the least soup today?", "今天谁汤喝得最少？", "最小的"), ("Try to spill the least water.", "尽量少洒水。", "最小的")]),
        w("hurt", [("Did you hurt your knee on rocks?", "你在石头上伤膝盖了吗？", "受伤"), ("Loud words can hurt feelings too.", "刻薄话也会伤人感情。", "受伤"), ("My toe hurt after the long hike.", "长途徒步后脚趾疼。", "受伤")]),
        w("wish", [("I wish for clear skies tomorrow.", "我希望明天晴空。", "希望"), ("Make a wish before blowing candles.", "吹蜡烛前许个愿。", "希望"), ("They wish you a safe journey.", "他们祝你旅途平安。", "希望")]),
        w("moment", [("Wait a moment before crossing.", "过马路前等一下。", "片刻"), ("That was a proud moment for us.", "那是我们骄傲的时刻。", "时刻"), ("Capture the moment with a photo.", "用照片留住这一刻。", "瞬间")]),
        w("week", [("Next week we start art class.", "下周我们开始美术课。", "周"), ("One week has seven busy days.", "一周有七个忙碌的日子。", "周"), ("We camped for a whole week.", "我们露营整整一周。", "周")]),
        w("husband", [("Her husband fixes bikes after work.", "她丈夫下班后修自行车。", "丈夫"), ("The husband cooked soup tonight.", "丈夫今晚做了汤。", "丈夫"), ("My aunt and her husband visited.", "姑姑和姑父来拜访了。", "丈夫")]),
        w("rest", [("Rest your legs after the run.", "跑完后让腿休息一下。", "使休息"), ("The cat rests in warm sun.", "猫在暖阳里休息。", "使休息"), ("We rest under the oak tree.", "我们在橡树下休息。", "使休息")]),
        w("married", [("They got married in spring flowers.", "他们在春花中结婚了。", "已婚的"), ("My married cousins live nearby.", "已婚的表兄妹住在附近。", "已婚的"), ("Married birds build nests together.", "成对的鸟一起筑巢。", "已婚的")]),
        w("fire", [("We roast corn near the fire.", "我们在火边烤玉米。", "火"), ("Fire keeps campers warm at night.", "火让露营者夜里暖和。", "火"), ("Never play with fire indoors.", "别在室内玩火。", "火")]),
        w("game", [("Our game ended in a tie.", "我们的比赛平局结束。", "游戏"), ("Board game night is on Wednesdays.", "桌游之夜在周三。", "游戏"), ("Learn the game rules before playing.", "玩前先学游戏规则。", "游戏")]),
        w("nobody", [("Nobody knew the hidden path.", "没人知道那条隐藏小路。", "无人"), ("Nobody answered the doorbell twice.", "门铃响两次都没人应。", "无人"), ("Nobody likes soggy sandwiches.", "没人喜欢湿软的三明治。", "无人")]),
        w("side", [("Stand on the safe side of road.", "站在路的安全一侧。", "方面"), ("Which side of the river is shallow?", "河哪边比较浅？", "方面"), ("Write your name on one side.", "在一面上写下名字。", "方面")]),
        w("though", [("Cold wind blew; we laughed though.", "冷风刮着，但我们仍笑。", "虽然"), ("Though tired, she finished the race.", "虽然累，她跑完了比赛。", "虽然"), ("It looks hard, though we can try.", "看起来难，不过我们可以试。", "可是")]),
        w("between", [("Sit between me and your brother.", "坐在我和你哥哥中间。", "在……之间"), ("Choose between soup or salad.", "在汤和沙拉之间选。", "在……之间"), ("The shop is between two bakeries.", "店在两间面包店之间。", "在……之间")]),
        w("speak", [("Please speak slowly in class.", "上课请慢慢说。", "会说"), ("Do you speak any other language?", "你会说别的语言吗？", "会说"), ("Speak up so everyone can hear.", "大声说让大家听见。", "会说")]),
        w("behind", [("The cat hides behind the curtain.", "猫躲在窗帘后面。", "在⋯⋯后面"), ("Fall leaves piled behind the shed.", "秋叶堆在棚屋后面。", "在⋯⋯后面"), ("We lined up behind the leader.", "我们排在领队后面。", "在⋯⋯后面")]),
        w("almost", [("I almost caught the fast bus.", "我差点赶上快车。", "差不多"), ("We are almost at the top hill.", "我们快到山顶了。", "差不多"), ("It is almost time for bed.", "差不多该睡觉了。", "差不多")]),
        w("truth", [("Tell the truth about the vase.", "把花瓶的事说实话。", "真理"), ("Science helps us seek truth.", "科学帮我们寻找真相。", "真理"), ("Her smile showed honest truth.", "她的笑容很真诚。", "真理")]),
        w("able", [("I am able to swim now.", "我现在会游泳了。", "能"), ("She is able to read chapter books.", "她能读章节书了。", "能"), ("We were able to fix the kite.", "我们修好了风筝。", "能")]),
        w("lady", [("The lady helped us cross safely.", "那位女士帮我们安全过马路。", "女士"), ("A friendly lady sold us tulips.", "一位友善的女士卖给我们郁金香。", "女士"), ("That lady reads at the library.", "那位女士在图书馆读书。", "女士")]),
        w("anymore", [("I do not stay up late anymore.", "我不再熬夜了。", "再"), ("We do not use that map anymore.", "我们不再用那张地图了。", "再"), ("It does not hurt anymore, thanks.", "已经不疼了，谢谢。", "再")]),
        w("shot", [("He shot the ball into net.", "他把球投进网里。", "发射"), ("The photographer shot our class photo.", "摄影师拍了我们的班照。", "发射"), ("One lucky shot won the game.", "一次幸运投篮赢了比赛。", "发射")]),
        w("reason", [("What is the reason for delay?", "延误的原因是什么？", "推断"), ("Give one reason you like math.", "说一个你喜欢数学的理由。", "推断"), ("There is no reason to panic.", "没必要慌张。", "推断")]),
        w("trouble", [("We had trouble starting the stove.", "我们启动炉子遇到了麻烦。", "麻烦"), ("Tell an adult if trouble comes.", "有麻烦就告诉大人。", "麻烦"), ("Sharing helps avoid big trouble.", "分享能避免大麻烦。", "麻烦")]),
        w("break", [("Do not break the thin glass jar.", "别打破薄玻璃罐。", "打破"), ("Let us break for a snack.", "我们休息吃点心吧。", "打破"), ("Waves break softly on the shore.", "浪轻轻拍岸。", "打破")]),
        w("city", [("The city lights glow at dusk.", "城市灯光在黄昏亮起。", "城市"), ("We took a train to the city.", "我们坐火车去城市。", "城市"), ("Our city has a river festival.", "我们城市有河流节。", "城市")]),
        w("town", [("Our town has one small cinema.", "我们镇里有一家小电影院。", "城镇"), ("Walk around the town square slowly.", "慢慢绕镇广场走。", "城镇"), ("The town bell rings at noon.", "镇上的钟中午响。", "城镇")]),
        w("trust", [("I trust you to lock up.", "我相信你会锁好门。", "信任"), ("Build trust by keeping promises.", "守承诺能建立信任。", "信任"), ("Pets trust kind gentle hands.", "宠物信任温柔的手。", "信任")]),
        w("office", [("Dad works in a bright office.", "爸爸在明亮的办公室工作。", "办公室"), ("The school office called my mom.", "学校办公室给妈妈打了电话。", "办公室"), ("Meet me at the doctor office.", "在诊所门口见我。", "办公室")]),
        w("question", [("Raise your hand to ask question.", "举手提问。", "问题"), ("That question made us think hard.", "那个问题让我们认真想。", "问题"), ("Answer each question with full sentences.", "用完整句子回答每个问题。", "问题")]),
        w("yours", [("Is this blue notebook yours?", "这本蓝笔记本是你的吗？", "你的"), ("The window seat is yours today.", "今天靠窗座位是你的。", "你的"), ("A friend of yours called earlier.", "你的一个朋友早先来过电话。", "你的")]),
        w("welcome", [("You are welcome to join us.", "欢迎你加入我们。", "受欢迎的"), ("They gave a welcome speech today.", "他们今天致了欢迎词。", "受欢迎的"), ("Warm welcome signs hung at gate.", "门口挂着欢迎标语。", "受欢迎的")]),
        w("high", [("The kite flew very high today.", "风筝今天飞得很高。", "高的"), ("Birds nested high in the pine.", "鸟在高松树上筑巢。", "高的"), ("Water rose high during the storm.", "暴风雨时水位涨得很高。", "高的")]),
        w("couple", [("A couple of ducks swam by.", "一对鸭子游过。", "对"), ("They saved a couple more cookies.", "他们又留了几块饼干。", "对"), ("We waited a couple of minutes.", "我们等了几分钟。", "对")]),
        w("half", [("Cut the melon in half carefully.", "小心把瓜切成两半。", "一半"), ("Half the class chose violin.", "一半同学选了小提琴。", "一半"), ("I ate half my sandwich already.", "我已经吃了一半三明治。", "一半")]),
    ],
    14: [
        w("cool", [("Cool breeze blew through the pines.", "凉风吹过松树林。", "凉的"), ("Stay cool by drinking water often.", "多喝水保持凉爽。", "凉的"), ("The cave feels cool in summer.", "夏天洞穴里很凉快。", "凉的")]),
        w("free", [("These seeds are free at the fair.", "集市上这些种子免费。", "免费的"), ("The museum day is free today.", "今天博物馆日免费。", "免费的"), ("Admission is free for young kids.", "小孩入场免费。", "免费的")]),
        w("either", [("You may pick either red or blue.", "你可以选红色或蓝色。", "两者之中任一的"), ("Either path leads to the pond.", "两条路都能到池塘。", "两者之中任一的"), ("I do not like either flavor much.", "两种口味我都不太喜欢。", "两者之中任一的")]),
        w("power", [("Wind power spins the tall mills.", "风能转动高大的风车。", "力量"), ("Kind words have great power too.", "善意的话也有很大力量。", "力量"), ("The storm cut power for an hour.", "暴风雨断电一小时。", "能力")]),
        w("bye", [("Bye, see you after the holiday!", "再见，假期后见！", "再见"), ("She waved bye from the bus window.", "她在公交窗户口挥手再见。", "再见"), ("Say bye before you leave camp.", "离开营地前说再见。", "再见")]),
        w("buy", [("We buy fresh bread on Saturdays.", "我们周六买新鲜面包。", "买"), ("I will buy a gift for Dad.", "我要给爸爸买礼物。", "买"), ("Buy tickets early for the show.", "演出票要早买。", "买")]),
        w("honey", [("Bees make honey in the hive.", "蜜蜂在蜂巢里酿蜜。", "蜂蜜"), ("Honey sweetens tea without sugar.", "蜂蜜不加糖也能让茶变甜。", "蜂蜜"), ("Drizzle honey on warm toast.", "在热吐司上淋点蜂蜜。", "蜂蜜")]),
        w("front", [("Stand at the front of line.", "站在队伍前面。", "正面"), ("Front door needs a new bell.", "前门需要新门铃。", "正面"), ("Write your name on the front page.", "在首页写上名字。", "正面")]),
        w("team", [("Our team practiced after school.", "我们队放学后训练。", "队"), ("Every team member passed the ball.", "每个队员都传球了。", "队"), ("The team cheered for fair play.", "队伍为公平竞赛欢呼。", "队")]),
        w("answer", [("Write your answer in pencil.", "用铅笔写答案。", "回答"), ("Her answer solved the tricky riddle.", "她的回答解开了难题。", "回答"), ("Wait for the teacher answer key.", "等老师的答案。", "回答")]),
        w("line", [("Draw a straight line with ruler.", "用尺子画直线。", "路线"), ("We stood in line for tickets.", "我们排队买票。", "路线"), ("Follow the dotted line carefully.", "仔细沿虚线走。", "路线")]),
        w("send", [("Send a postcard from the lake.", "从湖边寄张明信片。", "邮寄"), ("I will send the file by email.", "我会用邮件发文件。", "邮寄"), ("Send help if the path looks unsafe.", "路看起来不安全就求助。", "邮寄")]),
        w("news", [("Good news came from Grandma today.", "今天奶奶带来好消息。", "新闻"), ("We heard news about the fair.", "我们听到集市的消息。", "消息"), ("Share happy news with the class.", "把好消息告诉班级。", "消息")]),
        w("stupid", [("Calling names is stupid and mean.", "起外号又蠢又刻薄。", "愚蠢的"), ("That stupid mistake wasted paint.", "那个愚蠢错误浪费了颜料。", "愚蠢的"), ("Do not make stupid jokes at lunch.", "午餐别讲蠢笑话。", "愚蠢的")]),
        w("hurry", [("Do not hurry on the wet steps.", "湿台阶上别赶。", "匆忙"), ("We hurry to catch the sunrise.", "我们赶去迎日出。", "匆忙"), ("In a hurry, I forgot my hat.", "一着急我忘了帽子。", "匆忙")]),
        w("full", [("The moon looks full tonight.", "今晚月亮很圆。", "完全的"), ("My backpack is full of books.", "背包装满了书。", "完全的"), ("Eat until you feel comfortably full.", "吃到舒服饱就行。", "完全的")]),
        w("save", [("Save your coins for the trip.", "把钱存起来去旅行。", "节省"), ("Save water when you brush teeth.", "刷牙时节约用水。", "节省"), ("This coupon will save us money.", "这张券能帮我们省钱。", "节省")]),
        w("sometimes", [("Sometimes we bike instead of walk.", "有时我们骑车不走路。", "有时"), ("Clouds sometimes hide the bright moon.", "云有时遮住明亮的月亮。", "有时"), ("Sometimes I read before breakfast.", "有时我早饭前读书。", "有时")]),
        w("become", [("Leaves become red in autumn.", "秋天叶子变红。", "变成"), ("She wants to become a pilot.", "她想成为飞行员。", "变成"), ("Water can become ice when cold.", "水冷时会变成冰。", "变成")]),
        w("along", [("Walk along the river with me.", "和我一起沿河走。", "一起"), ("Flowers grew along the fence line.", "花沿着篱笆生长。", "一起"), ("Sing along with the chorus part.", "跟着合唱部分唱。", "一起")]),
        w("hate", [("I hate stepping on wet socks.", "我讨厌踩湿袜子。", "憎恨"), ("Do not hate losing; learn instead.", "别恨输，要从中学习。", "憎恨"), ("They hate loud noise at night.", "他们讨厌夜里大声吵闹。", "憎恨")]),
        w("food", [("Fresh food tastes best at markets.", "集市里新鲜食物最好吃。", "食物"), ("Pack food for the long hike.", "长途徒步要带食物。", "食物"), ("Share food with hungry classmates.", "和饿的同学分享食物。", "食物")]),
        w("outside", [("Play outside when the sky clears.", "天晴了去外面玩。", "在户外"), ("Shoes stay outside on the mat.", "鞋放在门垫外面的。", "在户外"), ("We ate lunch outside under trees.", "我们在树下外面吃午饭。", "在户外")]),
        w("light", [("Turn on the light when reading.", "读书时开灯。", "电灯"), ("The light flickered during the storm.", "暴风雨中灯闪了一下。", "电灯"), ("Switch off the light after class.", "下课后把灯关掉。", "电灯")]),
        w("country", [("Our country has many tall mountains.", "我们国家有很多高山。", "国家"), ("They traveled across the whole country.", "他们游遍全国。", "国家"), ("Learn one country flag each week.", "每周学一面国旗。", "国家")]),
        w("clear", [("The sky is clear after rain.", "雨后天空很晴朗。", "清楚的"), ("Speak in a clear loud voice.", "用清楚响亮的声音说。", "清楚的"), ("Her answer was clear and short.", "她的回答清楚简短。", "清楚的")]),
        w("order", [("Follow the order on the recipe.", "按食谱顺序做。", "命令"), ("The captain gave a short order.", "队长下了简短命令。", "命令"), ("The teacher ordered us to line up.", "老师命令我们排队。", "命令")]),
        w("fact", [("It is a fact that ice melts.", "冰会融化是事实。", "事实"), ("Share one fun fact about bees.", "分享一个关于蜜蜂的趣闻。", "事实"), ("Check the fact before you tell.", "说之前先核实事实。", "事实")]),
        w("captain", [("The captain led the warm up.", "队长带领热身。", "队长"), ("Our captain passed to open players.", "队长传给空位队友。", "队长"), ("Captain of the ship waved hello.", "船长挥手问好。", "队长")]),
        w("six", [("Six chairs fit around the table.", "六把椅子围桌而坐。", "六"), ("Count to six before you serve.", "上菜前数到六。", "六"), ("She turned six on Tuesday.", "她周二满六岁了。", "六")]),
        w("hot", [("Hot soup warms cold fingers.", "热汤暖冰冷的手指。", "热的"), ("Avoid hot sand without shoes.", "别光脚踩热沙。", "热的"), ("The hot day made us swim.", "炎热的日子让我们去游泳。", "热的")]),
        w("funny", [("He told a funny joke at lunch.", "午餐他讲了个滑稽笑话。", "滑稽的"), ("Funny faces made the baby giggle.", "鬼脸把宝宝逗笑了。", "滑稽的"), ("That funny hat won the contest.", "那顶滑稽帽子赢了比赛。", "滑稽的")]),
        w("alive", [("The plant is still alive, water it.", "植物还活着，给它浇水。", "活着的"), ("Fish must stay alive in water.", "鱼必须在水中活着。", "活着的"), ("Stories keep heroes alive in memory.", "故事让英雄活在记忆里。", "活着的")]),
        w("pick", [("Pick apples from the lower branches.", "从低枝上摘苹果。", "摘"), ("Pick ripe tomatoes before rain.", "下雨前摘熟番茄。", "摘"), ("We pick daisies for the vase.", "我们摘雏菊插瓶。", "摘")]),
        w("feeling", [("I have a happy feeling today.", "今天我有开心的感觉。", "感觉"), ("That feeling passed after we talked.", "聊过后那种感觉过去了。", "感觉"), ("Trust your feeling and tell adults.", "相信感觉并告诉大人。", "感觉")]),
        w("living", [("Living plants need sun and water.", "活的植物需要阳光和水。", "活的"), ("We visited a living history farm.", "我们参观了活历史农场。", "活的"), ("The living fish swam in circles.", "活鱼绕圈游。", "活的")]),
        w("cause", [("Rain can cause muddy paths.", "雨会让小路变泥。", "原因"), ("What was the cause of delay?", "延误的原因是什么？", "原因"), ("Kind acts cause smiles everywhere.", "善举到处带来笑容。", "原因")]),
        w("ahead", [("Look ahead before you cross.", "过马路前看前方。", "向前"), ("Go straight ahead to the bridge.", "一直往前走到桥。", "向前"), ("Plan ahead for rainy camp days.", "为下雨露营日提前计划。", "向前")]),
        w("lose", [("Do not lose your bus pass.", "别弄丢公交卡。", "失去"), ("We might lose the game today.", "我们今天可能会输。", "损失"), ("Trees lose leaves every autumn.", "树每年秋天落叶。", "失去")]),
        w("king", [("The king waved from the float.", "国王在花车上挥手。", "国王"), ("Chess king moves one square only.", "国际象棋国王只能走一格。", "国王"), ("Stories tell of a wise old king.", "故事里有位智慧的老国王。", "国王")]),
    ],
    15: [
        w("plan", [("Our plan includes a picnic lunch.", "我们的计划包括野餐午餐。", "计划"), ("Plan your route on the map.", "在地图上规划路线。", "计划"), ("What is your plan for rain?", "下雨你有什么计划？", "计划")]),
        w("dinner", [("Dinner smells like fresh bread tonight.", "今晚晚餐有新鲜面包味。", "正餐"), ("We set the table for dinner.", "我们为晚餐摆桌。", "正餐"), ("Early dinner helps us sleep well.", "早点吃晚饭睡得好。", "正餐")]),
        w("sort", [("Sort the blocks by bright color.", "按亮色给积木分类。", "种类"), ("What sort of bird is that?", "那是哪种鸟？", "种类"), ("Sort recycling into blue and green bins.", "把回收物分进蓝绿箱。", "种类")]),
        w("running", [("Running in hallways is not safe.", "在走廊跑不安全。", "运转"), ("The faucet keeps running; turn it off.", "水龙头一直流，关掉它。", "运转"), ("She loves running at track practice.", "她喜欢在跑道练习跑步。", "运转")]),
        w("boss", [("The boss thanked us for helping.", "老板感谢我们的帮助。", "老板"), ("Our team boss sets fair schedules.", "我们队负责人排公平日程。", "老板"), ("Ask the boss before changing plans.", "改计划前先问负责人。", "老板")]),
        w("alright", [("It is alright to ask questions.", "提问是可以的。", "好"), ("Are you alright after the fall?", "摔了没事吧？", "好吧"), ("Alright, let us start the game.", "好吧，我们开始游戏。", "好吧")]),
        w("promise", [("I promise to return your book.", "我保证还你的书。", "许诺"), ("Keep every promise you make.", "守住你许的每个承诺。", "许诺"), ("They made a promise to share chores.", "他们承诺分担家务。", "许诺")]),
        w("safe", [("Stay safe by wearing a helmet.", "戴头盔才安全。", "安全的"), ("This bridge looks safe to cross.", "这座桥看起来能安全过。", "安全的"), ("Keep scissors in a safe drawer.", "把剪刀放在安全抽屉里。", "安全的")]),
        w("hour", [("Wait one hour before swimming.", "游泳前等一小时。", "小时"), ("The trip takes about an hour.", "旅程大约一小时。", "小时"), ("Study for an hour after lunch.", "午饭后学习一小时。", "小时")]),
        w("anybody", [("Anybody can join the choir.", "任何人都能加入合唱团。", "任何人"), ("Did anybody see my red kite?", "有人看见我的红风筝吗？", "任何人"), ("Anybody hungry for warm soup?", "有人想喝热汤吗？", "任何人")]),
        w("small", [("A small frog jumped into grass.", "小青蛙跳进草丛。", "小的"), ("Small steps still move you forward.", "小步也能前进。", "小的"), ("We live in a small cozy house.", "我们住在一间小暖房。", "小的")]),
        w("perfect", [("No score is perfect every time.", "不是每次分数都完美。", "完美的"), ("Perfect timing saved our picnic.", "完美时机救了我们的野餐。", "完美的"), ("Practice makes your throw more perfect.", "练习让投掷更完美。", "完美的")]),
        w("special", [("Today feels special because you came.", "今天因你来而特别。", "特殊的"), ("Grandma made a special birthday cake.", "奶奶做了特别的生日蛋糕。", "特殊的"), ("Wear your special scarf for photos.", "拍照戴你的特别围巾。", "特殊的")]),
        w("himself", [("He built the model himself.", "模型是他自己做的。", "他自己"), ("He hurt himself on the fence.", "他在围栏上伤到自己。", "他自己"), ("He laughed at himself kindly.", "他善意地笑了笑自己。", "他自己")]),
        w("perhaps", [("Perhaps we can camp next month.", "也许我们下月能露营。", "或许"), ("Perhaps it will clear by noon.", "也许中午前天会放晴。", "或许"), ("Perhaps she forgot the meeting time.", "也许她忘了会议时间。", "或许")]),
        w("serious", [("Be serious during the safety talk.", "安全讲解时要认真。", "严肃的"), ("A serious storm closed the schools.", "严重风暴停课了。", "严重的"), ("She gave a serious quiet nod.", "她认真安静地点头。", "严肃的")]),
        w("sick", [("I am sick of loud alarms.", "我厌恶大声闹钟。", "厌恶的"), ("She grew sick of the same joke.", "她听腻同一个笑话。", "厌恶的"), ("Too much candy makes me sick.", "糖太多我会恶心。", "厌恶的")]),
        w("company", [("Dad rides to company by train.", "爸爸坐火车去公司。", "公司"), ("Our company planted trees downtown.", "我们公司在市中心种树。", "公司"), ("The company picnic is on Friday.", "公司野餐在周五。", "公司")]),
        w("scared", [("I felt scared during loud thunder.", "大声打雷时我害怕。", "惊恐的"), ("Do not be scared to try diving.", "别害怕尝试跳水。", "惊恐的"), ("Scared mice hid under the shed.", "受惊的老鼠躲在棚下。", "惊恐的")]),
        w("uncle", [("Uncle taught me to fly kites.", "叔叔教我放风筝。", "叔叔"), ("My uncle sends funny postcards.", "叔叔寄来有趣的明信片。", "叔叔"), ("Uncle drives us to the lake.", "叔叔开车送我们去湖边。", "叔叔")]),
        w("poor", [("Poor soil needs extra compost.", "贫瘠土壤需要更多堆肥。", "贫穷的"), ("Help poor families with warm coats.", "用暖外套帮助贫困家庭。", "贫穷的"), ("They live in a poor village.", "他们住在贫穷的村庄。", "贫穷的")]),
        w("past", [("Walk past the bakery on left.", "走过左边面包店。", "过去"), ("Learn from mistakes in the past.", "从过去的错误中学习。", "过去"), ("The bus drove past our stop.", "公交开过了我们的站。", "过去")]),
        w("earth", [("Earth spins around the bright sun.", "地球绕着明亮的太阳转。", "地球"), ("Earth looks blue from space photos.", "从太空照片看地球是蓝的。", "地球"), ("Plant trees to care for earth.", "种树爱护地球。", "地球")]),
        w("possible", [("Is it possible to finish today?", "今天能完成吗？", "可能的"), ("Rain makes hiking less possible.", "下雨让徒步较难进行。", "可能的"), ("Anything is possible with teamwork.", "团队合作一切皆有可能。", "可能的")]),
        w("shoot", [("Do not shoot rubber bands indoors.", "别在室内射橡皮筋。", "射击"), ("Shoot the ball toward open space.", "把球投向空处。", "射击"), ("Cameras shoot photos of the parade.", "相机拍摄游行照片。", "射击")]),
        w("touch", [("Do not touch the hot pan.", "别碰热锅。", "接触"), ("Soft moss is nice to touch.", "软苔藓摸着舒服。", "接触"), ("Gentle touch calms the nervous cat.", "轻柔的触碰让紧张的猫平静。", "接触")]),
        w("sound", [("That sound came from the attic.", "那声音来自阁楼。", "听起来好像"), ("Does my plan sound good to you?", "我的计划你觉得行吗？", "听起来好像"), ("Sound travels far over water.", "声音在水面传得很远。", "听起来好像")]),
        w("top", [("Climb to the top step slowly.", "慢慢爬到最上一级台阶。", "顶部"), ("Put the lid on the top shelf.", "把盖子放顶层架子。", "顶部"), ("She reached the top of the hill.", "她到了山顶。", "顶部")]),
        w("win", [("We hope to win the relay.", "我们希望赢接力赛。", "获胜"), ("Kind teams win friends too.", "友善的队伍也赢朋友。", "获胜"), ("Did you win the chess match?", "你象棋比赛赢了吗？", "获胜")]),
        w("glad", [("I am glad you came early.", "你早来我很高兴。", "高兴的"), ("Glad news spread through the class.", "好消息在班里传开。", "高兴的"), ("She felt glad after helping others.", "帮完人她感到高兴。", "高兴的")]),
        w("control", [("Use the control to steer the car.", "用控制柄驾驶玩具车。", "控制"), ("Breathing helps control big feelings.", "呼吸帮助控制强烈情绪。", "控制"), ("Remote control needs new batteries.", "遥控器需要新电池。", "控制")]),
        w("human", [("Every human needs sleep and food.", "每个人都需要睡眠和食物。", "人的"), ("Human voices echoed in the hall.", "人的声音在大厅回响。", "人的"), ("Human kindness fixed the problem.", "人的善意解决了问题。", "人的")]),
        w("drive", [("Wind can drive clouds inland.", "风能把云吹向内陆。", "驱赶"), ("Rain drives us inside the hall.", "雨把我们赶进大厅。", "驱赶"), ("Noise drives birds from the nest.", "噪音把鸟从巢里惊走。", "驱赶")]),
        w("luck", [("Good luck on your piano test!", "钢琴测验祝好运！", "运气"), ("We had bad luck with flat tires.", "爆胎让我们运气不好。", "运气"), ("Luck smiled when we found seats.", "找到座位真是走运。", "运气")]),
        w("air", [("Fresh air feels good after rain.", "雨后新鲜空气很舒服。", "空气"), ("Birds glide on warm rising air.", "鸟在暖上升气流中滑翔。", "空气"), ("Open windows for clean air inside.", "开窗让室内空气清新。", "空气")]),
        w("ten", [("Ten fingers wave hello together.", "十根手指一起挥问好。", "十"), ("Count to ten when you are mad.", "生气时数到十。", "十"), ("She read ten pages before bed.", "她睡前读了十页。", "十")]),
        w("fast", [("Rabbits run fast across fields.", "兔子飞快跑过田野。", "快的"), ("Do not eat too fast at lunch.", "午餐别吃太快。", "快的"), ("Fast trains connect the two towns.", "快车连接两座城镇。", "快的")]),
        w("cold", [("Cold wind made us zip coats.", "冷风让我们拉上外套。", "冷的"), ("Cold juice tastes great after running.", "跑完喝冷果汁很棒。", "冷的"), ("My toes felt cold in the stream.", "脚趾在溪里觉得冷。", "冷的")]),
        w("seem", [("You seem tired after the hike.", "徒步后你好像很累。", "似乎"), ("Clouds seem darker than before.", "云似乎比以前更暗。", "似乎"), ("Does this seem fair to everyone?", "这对大家似乎公平吗？", "似乎")]),
        w("hospital", [("The hospital helped her broken arm.", "医院帮她处理骨折手臂。", "医院"), ("Visit hours at the hospital end at eight.", "医院探视八点结束。", "医院"), ("Ambulances reach the hospital quickly.", "救护车很快到达医院。", "医院")]),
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
