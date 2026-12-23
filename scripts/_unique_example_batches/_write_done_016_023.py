#!/usr/bin/env python3
"""Write done_016..023.json for unique example batches."""
from __future__ import annotations
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
EXTRA: dict[str, list[dict[str, str]]] = {}

def ex(word: str, items: list[tuple[str, str, str]]) -> None:
    EXTRA[word.lower()] = [{"en": a, "cn": b, "sense": c} for a, b, c in items]

# --- batch 016 ---
ex("street", [
    ("Our house is on Maple Street.", "我们的家在枫树大街。", "大街"),
    ("Look both ways on the street.", "过马路要看两边。", "大街"),
    ("Kids drew chalk art on the street.", "孩子们在大街上用粉笔画。", "大街"),
])
ex("hang", [
    ("Hang your coat on the hook.", "把外套挂在钩子上。", "悬挂， 吊"),
    ("We hang pictures in the hall.", "我们在门厅挂画。", "悬挂， 吊"),
    ("Lanterns hang above the table.", "灯笼吊在桌子上方。", "悬挂， 吊"),
])
ex("meeting", [
    ("The class meeting starts soon.", "班会很快就要开始。", "会议"),
    ("Dad has a meeting at work.", "爸爸工作上有个会议。", "会议"),
    ("We planned games at the meeting.", "我们在会上安排了游戏。", "会议"),
])
ex("till", [
    ("Wait till the light turns green.", "等到绿灯亮了再走。", "直到"),
    ("We played till the sun set.", "我们一直玩到太阳落山。", "直到"),
    ("Stay here till I come back.", "待在这里直到我回来。", "直到"),
])
ex("catch", [
    ("Try to catch the soft ball.", "试着接住软球。", "抓住， 接住"),
    ("The dog can catch a stick.", "这只狗能接住木棍。", "抓住， 接住"),
    ("Catch the butterfly gently, please.", "请轻轻抓住蝴蝶。", "抓住， 接住"),
])
ex("follow", [
    ("Follow the leader on the path.", "在小路上跟着领头的人。", "跟随"),
    ("Puppies follow their mom home.", "小狗跟着妈妈回家。", "跟随"),
    ("Follow the signs to the park.", "跟着路牌去公园。", "跟随"),
])
ex("sense", [
    ("I sense rain in the air.", "我感觉到要下雨了。", "感觉"),
    ("Dogs have a strong sense of smell.", "狗嗅觉功能很灵敏。", "功能"),
    ("Use your sense of touch gently.", "轻轻用触觉去感受。", "功能"),
])
ex("lie", [
    ("Lie down and rest a bit.", "躺下来休息一会儿。", "躺"),
    ("The cat likes to lie in sun.", "猫喜欢躺在阳光里。", "躺"),
    ("Lie on the rug and read.", "躺在地毯上读书吧。", "躺"),
])
ex("evening", [
    ("We walk after evening dinner.", "晚饭后我们去散步。", "晚上"),
    ("Stars shine in the evening sky.", "星星在夜晚的天空闪烁。", "晚上"),
    ("Story time is every evening.", "每天晚上都有故事时间。", "晚上"),
])
ex("master", [
    ("Practice helps you master spelling.", "练习帮你掌握拼写。", "控制"),
    ("She wants to master the piano.", "她想掌握钢琴。", "控制"),
    ("Slow steps master a hard song.", "慢慢来才能掌握难歌。", "控制"),
])
ex("dream", [
    ("I had a funny dream last night.", "昨晚我做了一个有趣的梦。", "梦"),
    ("Her dream was about flying kites.", "她的梦是关于放风筝。", "梦"),
    ("Tell me your dream at breakfast.", "早餐时告诉我你的梦。", "梦"),
])
ex("million", [
    ("A million stars filled the sky.", "天空中有百万颗星星。", "num. 百万"),
    ("That joke made a million laughs.", "那个笑话引来无数笑声。", "num. 百万"),
    ("Not a million people live here.", "这里没有百万人居住。", "num. 百万"),
])
ex("voice", [
    ("Use a quiet voice in class.", "上课要用轻轻的声音。", "声音"),
    ("Her voice sounds warm and kind.", "她的声音温暖又亲切。", "声音"),
    ("I heard a voice from the hall.", "我听见门厅传来声音。", "声音"),
])
ex("sweet", [
    ("This peach tastes very sweet.", "这个桃子很甜。", "甜的"),
    ("Honey is sweet on toast.", "吐司上的蜂蜜很甜。", "甜的"),
    ("The sweet smell came from cookies.", "甜香来自饼干。", "甜的"),
])
ex("rather", [
    ("I would rather read than watch TV.", "我宁可读书也不看电视。", "宁可，宁愿"),
    ("She would rather walk home slowly.", "她宁愿慢慢走回家。", "宁可，宁愿"),
    ("We would rather play outside today.", "我们今天宁愿在外面玩。", "宁可，宁愿"),
])
ex("sign", [
    ("The red sign says stop.", "红牌子上写着停。", "签"),
    ("Sign your name in pencil.", "用铅笔签你的名字。", "签"),
    ("We saw a zoo sign today.", "今天我们看到了动物园路牌。", "签"),
])
ex("lucky", [
    ("We felt lucky to see a rainbow.", "看到彩虹我们觉得很幸运。", "幸运的"),
    ("You are lucky to have good friends.", "有好朋友你很幸运。", "幸运的"),
    ("A lucky penny was in my pocket.", "我口袋里有枚幸运硬币。", "幸运的"),
])
ex("somewhere", [
    ("My toy is somewhere under the bed.", "我的玩具在床底下某处。", "在某处"),
    ("Birds hide somewhere in the trees.", "鸟儿藏在树里的某处。", "在某处"),
    ("We will picnic somewhere near the lake.", "我们会在湖边某处野餐。", "在某处"),
])
ex("quiet", [
    ("The library stays quiet all day.", "图书馆整天都很安静。", "安静的"),
    ("Please be quiet during the story.", "讲故事时请保持安静。", "安静的"),
    ("A quiet room helps me sleep.", "安静的房间助我入睡。", "安静的"),
])
ex("less", [
    ("Eat less candy before bed.", "睡前少吃糖果。", "更少地， 更小地"),
    ("Talk less and listen more, please.", "请少说多听。", "更少地， 更小地"),
    ("Use less paint on the paper.", "纸上少用一些颜料。", "更少地， 更小地"),
])
ex("pull", [
    ("Pull the door open gently.", "轻轻把门拉开。", "拉"),
    ("Can you pull the wagon?", "你能拉这个小车吗？", "拉"),
    ("Pull the rope to ring the bell.", "拉绳子敲钟。", "拉"),
])
ex("beat", [
    ("We beat the drum softly.", "我们轻轻打鼓。", "打， 击， 敲"),
    ("Rain beats on the window.", "雨点敲打着窗户。", "打， 击， 敲"),
    ("Beat the rhythm with your hands.", "用手拍出节奏。", "打， 击， 敲"),
])
ex("careful", [
    ("Be careful with the glass cup.", "拿玻璃杯要小心。", "仔细的，小心的"),
    ("Careful steps keep you safe.", "小心走路才安全。", "仔细的，小心的"),
    ("She is careful when she paints.", "她画画时很仔细。", "仔细的，小心的"),
])
ex("coffee", [
    ("Dad drinks coffee in the morning.", "爸爸早上喝咖啡。", "咖啡"),
    ("The coffee shop smells warm.", "咖啡店闻起来很温暖。", "咖啡"),
    ("Mum poured hot coffee for guests.", "妈妈给客人倒了热咖啡。", "咖啡"),
])
ex("return", [
    ("Please return the library book.", "请把图书馆的书还回去。", "返回"),
    ("We will return home before dark.", "天黑前我们会回家。", "返回"),
    ("Birds return to the nest at dusk.", "鸟儿黄昏时回巢。", "返回"),
])
ex("secret", [
    ("She told me a small secret.", "她告诉了我一个小秘密。", "秘密"),
    ("Keep the surprise a secret, please.", "请把这个惊喜当秘密。", "秘密"),
    ("Our secret handshake makes us laugh.", "我们的秘密握手让我们笑。", "秘密"),
])
ex("date", [
    ("Circle the date on the calendar.", "在日历上圈出日期。", "日期"),
    ("What is the date today?", "今天的日期是什么？", "日期"),
    ("The party date is next Friday.", "派对日期是下周五。", "日期"),
])
ex("fall", [
    ("Leaves fall in autumn.", "秋天叶子会落下。", "落下"),
    ("Don't fall on wet grass.", "别在湿草地上摔倒。", "落下"),
    ("Raindrops fall on the roof.", "雨点落在屋顶上。", "落下"),
])
ex("fault", [
    ("The toy stopped because of a fault.", "玩具因故障停下来了。", "故障"),
    ("Dad fixed a fault in the lamp.", "爸爸修好了灯的故障。", "故障"),
    ("A small fault made the clock slow.", "小故障让钟变慢了。", "故障"),
])
ex("straight", [
    ("Draw a straight line with a ruler.", "用尺子画一条直线。", "笔直的"),
    ("Walk straight to the crosswalk.", "直走到人行横道。", "笔直的"),
    ("Her hair hangs straight and shiny.", "她的头发又直又亮。", "笔直的"),
])
ex("song", [
    ("We sang a happy song together.", "我们一起唱了一首快乐的歌。", "歌曲"),
    ("That song makes me dance.", "那首歌让我想跳舞。", "歌曲"),
    ("Learn the new song at school.", "在学校学新歌。", "歌曲"),
])
ex("future", [
    ("Plant a tree for the future.", "为未来种一棵树。", "未来"),
    ("What do you want in the future?", "你未来想要什么？", "未来"),
    ("Kind acts help our future world.", "善举帮助我们的未来世界。", "未来"),
])
ex("road", [
    ("The road leads to the school.", "这条路通向学校。", "公路，马路"),
    ("Look both ways on the road.", "过马路要看两边。", "公路，马路"),
    ("We crossed the road with Dad.", "我们和爸爸一起过了马路。", "公路，马路"),
])
ex("calm", [
    ("Take a breath and stay calm.", "深呼吸，保持镇静。", "镇静的，镇定的"),
    ("The lake looked calm this morning.", "今早湖面很平静。", "镇静的，镇定的"),
    ("A calm voice helps scared pets.", "平静的声音安抚受惊的宠物。", "镇静的，镇定的"),
])
ex("wonderful", [
    ("We had a wonderful day at the zoo.", "我们在动物园度过了极好的一天。", "极好的"),
    ("Your picture looks wonderful!", "你的画看起来棒极了！", "极好的"),
    ("What a wonderful surprise party!", "多么棒的惊喜派对！", "极好的"),
])
ex("mad", [
    ("He felt mad when toys broke.", "玩具坏了时他很生气。", "疯狂的"),
    ("Do not go mad over small spills.", "别为一点洒漏就发火。", "疯狂的"),
    ("The mad wind shook the trees.", "狂风吹动了树。", "疯狂的"),
])
ex("drop", [
    ("A drop of rain hit my nose.", "一滴雨点打在我鼻子上。", "滴"),
    ("Add one drop of blue paint.", "加一滴蓝色颜料。", "滴"),
    ("Each drop makes the puddle grow.", "每一滴水都让水洼变大。", "滴"),
])
ex("learn", [
    ("We learn new words every week.", "我们每周学新单词。", "学习"),
    ("Birds learn songs from their parents.", "小鸟向父母学唱歌。", "学习"),
    ("I want to learn to swim.", "我想学游泳。", "学习"),
])
ex("step", [
    ("Take one step at a time.", "一步一步来。", "步，脚步"),
    ("Her step was quiet on the stairs.", "她在楼梯上脚步很轻。", "步，脚步"),
    ("Watch your step on wet grass.", "湿草上要当心脚下。", "步，脚步"),
])
ex("early", [
    ("We arrived early for the show.", "我们早到了看表演。", "早到的"),
    ("Early birds sing at dawn.", "早到的鸟儿在黎明歌唱。", "早到的"),
    ("Finish homework early if you can.", "可以的话早点完成作业。", "早到的"),
])

# --- batch 017 ---
ex("explain", [
    ("Can you explain this math problem?", "你能讲解这道数学题吗？", "说明"),
    ("Teacher will explain the rules again.", "老师会再说明规则。", "说明"),
    ("Let me explain how seeds grow.", "让我说明种子怎么生长。", "说明"),
])
ex("clean", [
    ("Please clean your desk after class.", "下课后请打扫你的课桌。", "打扫"),
    ("We clean the room on Saturdays.", "我们周六打扫房间。", "打扫"),
    ("Help me clean the toy box.", "帮我打扫玩具箱。", "打扫"),
])
ex("piece", [
    ("May I have a piece of cake?", "我可以来一块蛋糕吗？", "块"),
    ("One piece of the puzzle is missing.", "拼图少了一块。", "块"),
    ("Share a piece of bread with me.", "和我分享一块面包。", "块"),
])
ex("yesterday", [
    ("We visited the farm yesterday.", "我们昨天去了农场。", "昨天"),
    ("Yesterday was sunny and warm.", "昨天阳光温暖。", "昨天"),
    ("I finished the book yesterday night.", "我昨晚读完了那本书。", "昨天"),
])
ex("throw", [
    ("Throw the ball to your friend.", "把球扔给你的朋友。", "投， 扔， 抛"),
    ("Do not throw food at the table.", "吃饭时别扔食物。", "投， 扔， 抛"),
    ("Throw the frisbee across the grass.", "把飞盘抛过草地。", "投， 扔， 抛"),
])
ex("picture", [
    ("She drew a picture of our dog.", "她画了我们家的狗。", "图画"),
    ("Hang the picture on the wall.", "把图画挂在墙上。", "图画"),
    ("This picture shows our class trip.", "这张图画记录了班级旅行。", "图画"),
])
ex("land", [
    ("Our land has hills and rivers.", "我们的国土有山丘和河流。", "国土"),
    ("Farmers grow food on this land.", "农民在这片土地上种粮食。", "国土"),
    ("Green land stretched before us.", "绿色的土地在我们面前延伸。", "国土"),
])
ex("wonder", [
    ("Kids wonder about the moon.", "孩子们对月亮感到惊奇。", "惊奇"),
    ("I wonder what is inside the box.", "我好奇盒子里有什么。", "惊奇"),
    ("We wonder at the bright rainbow.", "我们对亮彩虹感到惊奇。", "惊奇"),
])
ex("worth", [
    ("This book is worth reading again.", "这本书值得再读一遍。", "值…的"),
    ("Kind words are worth a lot.", "善意的话很值钱。", "值…的"),
    ("The long hike was worth it.", "长途徒步是值得的。", "值…的"),
])
ex("president", [
    ("The president spoke on the news.", "总统在新闻里讲话。", "总统"),
    ("Our class president planned the party.", "我们班长策划了派对。", "总统"),
    ("People vote for a new president.", "人们投票选新总统。", "总统"),
])
ex("quick", [
    ("Take a quick look at the map.", "快速看一下地图。", "核心"),
    ("She gave a quick answer in class.", "她在课上很快回答了。", "核心"),
    ("A quick snack helps before practice.", "练习前吃点快餐有帮助。", "核心"),
])
ex("figure", [
    ("Write the figure eight on paper.", "在纸上写数字八。", "数字"),
    ("The figure shows how many apples.", "这个数字显示有多少苹果。", "数字"),
    ("Can you read this big figure?", "你能读这个大数字吗？", "数字"),
])
ex("state", [
    ("Our state has many lakes.", "我们的国家有许多湖泊。", "国家"),
    ("We traveled to another state.", "我们去了另一个州。", "国家"),
    ("The state flag flies at school.", "州旗在学校飘扬。", "国家"),
])
ex("strong", [
    ("The bridge is strong and safe.", "这座桥又坚固又安全。", "强壮的"),
    ("Strong winds shook the trees.", "强风吹动了树。", "强壮的"),
    ("Exercise keeps your muscles strong.", "锻炼让肌肉更强壮。", "强壮的"),
])
ex("none", [
    ("None of the cookies are left.", "饼干一个也不剩了。", "没有人"),
    ("None of us knew the answer.", "我们谁也不知道答案。", "没有人"),
    ("There are none in the box now.", "盒子里现在一个也没有。", "没有人"),
])
ex("amazing", [
    ("The magic trick was amazing!", "那个魔术令人惊奇！", "令人惊奇的"),
    ("An amazing view waited at the top.", "山顶有惊人的景色。", "令人惊奇的"),
    ("Your garden looks amazing this year.", "你今年的花园美极了。", "令人惊奇的"),
])
ex("works", [
    ("We read Shakespeare's works in class.", "我们在课上读莎士比亚的作品。", "作品"),
    ("The art works hang in the hall.", "艺术作品挂在门厅。", "作品"),
    ("Her short works tell funny tales.", "她的短篇作品讲有趣故事。", "作品"),
])
ex("act", [
    ("Kids act like pirates on stage.", "孩子们在台上扮演海盗。", "扮演"),
    ("She will act the queen in play.", "她将在戏里扮演女王。", "扮演"),
    ("We act out the story together.", "我们一起把故事演出来。", "扮演"),
])
ex("law", [
    ("The law says wear seat belts.", "法律规定要系安全带。", "法律"),
    ("Drivers must follow the traffic law.", "司机必须遵守交通法。", "法律"),
    ("School rules follow city law too.", "校规也遵循城市法律。", "法律"),
])
ex("worried", [
    ("Mom looked worried in the rain.", "妈妈在雨里看起来很担心。", "担心的"),
    ("Do not be worried about the test.", "别为测验担心。", "担心的"),
    ("He felt worried when Pup was lost.", "小狗走丢时他很担心。", "担心的"),
])
ex("report", [
    ("I wrote a report about frogs.", "我写了一篇关于青蛙的报告。", "报告"),
    ("Please read your book report aloud.", "请大声读你的读书报告。", "报告"),
    ("The weather report says sunshine.", "天气预报说会有阳光。", "报告"),
])
ex("choice", [
    ("You have a choice of two snacks.", "你可以在两种点心里选择。", "选择"),
    ("Make a kind choice, please.", "请做出善良的选择。", "选择"),
    ("My choice is the blue balloon.", "我选蓝色气球。", "选择"),
])
ex("chief", [
    ("The fire chief visited our school.", "消防队长来我们学校了。", "首领"),
    ("The tribe chief told an old story.", "部落首领讲了一个古老故事。", "首领"),
    ("Our team chief leads the warm-up.", "我们队的首领带热身。", "首领"),
])
ex("wedding", [
    ("We danced at Aunt's wedding.", "我们在阿姨的婚礼上跳舞。", "婚礼，婚宴"),
    ("The wedding cake had pink flowers.", "婚礼蛋糕上有粉花。", "婚礼，婚宴"),
    ("Many photos were taken at the wedding.", "婚礼上拍了很多照片。", "婚礼，婚宴"),
])
ex("strange", [
    ("A strange sound came from the attic.", "阁楼传来奇怪的声音。", "奇怪的"),
    ("That cloud looks strange today.", "那朵云今天看起来很怪。", "奇怪的"),
    ("We found a strange shell on beach.", "我们在海滩发现奇怪的贝壳。", "奇怪的"),
])
ex("general", [
    ("In general, cats sleep a lot.", "一般来说，猫睡很多。", "一般的，普通的"),
    ("This is a general rule at school.", "这是学校的一般规定。", "一般的，普通的"),
    ("The talk was about general safety.", "讲座讲的是普通安全知识。", "一般的，普通的"),
])
ex("pain", [
    ("A small pain stopped my run.", "一点疼痛让我停下跑步。", "使痛苦"),
    ("Ice can ease the pain quickly.", "冰能很快减轻痛苦。", "使痛苦"),
    ("Tell a grown-up if you feel pain.", "如果疼就告诉大人。", "使痛苦"),
])
ex("pass", [
    ("Pass the salt, please.", "请把盐递过来。", "给"),
    ("Can you pass me the crayons?", "你能把蜡笔递给我吗？", "给"),
    ("Pass the ball to your teammate.", "把球传给队友。", "给"),
])
ex("tired", [
    ("We felt tired after the hike.", "徒步后我们感到疲倦。", "疲倦的"),
    ("The puppy looks tired and sleepy.", "小狗看起来又累又困。", "疲倦的"),
    ("Rest when your legs feel tired.", "腿累时就休息。", "疲倦的"),
])
ex("class", [
    ("Our class planted seeds today.", "我们班今天种了种子。", "班级"),
    ("Class starts after the bell rings.", "铃响后开始上课。", "班级"),
    ("The whole class sang together.", "全班一起唱歌。", "班级"),
])
ex("officer", [
    ("The police officer waved at us.", "警察向我们挥手。", "军官，警官"),
    ("An officer helped us find the way.", "一位警官帮我们找路。", "军官，警官"),
    ("The officer gave us safety tips.", "警官给了我们安全提示。", "军官，警官"),
])
ex("worse", [
    ("The storm got worse at night.", "夜里风暴变得更糟。", "更坏的"),
    ("My cold feels worse today.", "今天感冒更严重了。", "更坏的"),
    ("Nothing could be worse than losing maps.", "没什么比丢地图更糟了。", "更坏的"),
])
ex("busy", [
    ("The kitchen is busy before dinner.", "晚饭前厨房很忙。", "忙的"),
    ("Bees stay busy in the garden.", "蜜蜂在花园里很忙。", "忙的"),
    ("Dad is busy with work today.", "爸爸今天工作很忙。", "忙的"),
])
ex("mistake", [
    ("Everyone makes a mistake sometimes.", "人人有时都会犯错。", "〔行为、看法、言辞等上的〕错误"),
    ("Fix the mistake with an eraser.", "用橡皮改正错误。", "〔行为、看法、言辞等上的〕错误"),
    ("Learn from each small mistake.", "从每个小错误中学习。", "〔行为、看法、言辞等上的〕错误"),
])
ex("kiss", [
    ("Grandma gave me a goodnight kiss.", "奶奶给了我一个晚安吻。", "吻"),
    ("A gentle kiss on the cheek.", "脸颊上轻轻的一吻。", "吻"),
    ("The puppy kiss made us laugh.", "小狗舔脸像吻一样逗笑我们。", "吻"),
])
ex("court", [
    ("He tried to court her with flowers.", "他想用花向她献殷勤。", "献殷勤"),
    ("Kind words court a new friend.", "好话能向新朋友献殷勤。", "献殷勤"),
    ("Do not court trouble at school.", "别在学校招惹麻烦。", "献殷勤"),
])
ex("building", [
    ("That tall building is our library.", "那栋高楼是我们的图书馆。", "建筑"),
    ("Workers are building a new school.", "工人们在建一所新学校。", "建筑"),
    ("Lights glow in the building at night.", "夜里楼里亮着灯。", "建筑"),
])
ex("finish", [
    ("Finish your soup before playtime.", "玩之前把汤喝完。", "完成"),
    ("We finish the puzzle together.", "我们一起完成拼图。", "完成"),
    ("Try to finish homework on time.", "尽量按时完成作业。", "完成"),
])
ex("during", [
    ("Be quiet during the movie, please.", "看电影期间请安静。", "在……期间"),
    ("It rained during our picnic.", "野餐期间下雨了。", "在……期间"),
    ("No phones during class time.", "上课期间不能用手机。", "在……期间"),
])
ex("age", [
    ("What age are you now?", "你现在几岁？", "年龄"),
    ("Kids my age love dinosaurs.", "我这个年龄的孩子喜欢恐龙。", "年龄"),
    ("Age six is fun at school.", "六岁在学校很好玩。", "年龄"),
])

# --- batch 018 ---
ex("ship", [
    ("A big ship crossed the bay.", "大船穿过了海湾。", "船"),
    ("Toy ships float in the tub.", "玩具船在浴缸里漂。", "船"),
    ("We waved at the ship.", "我们朝那艘船挥手。", "船"),
])
ex("marry", [
    ("They will marry in the spring.", "他们春天会结婚。", "嫁"),
    ("A princess may marry a kind prince.", "公主可能嫁给善良的王子。", "嫁"),
    ("Uncle Jim will marry Aunt Sue.", "吉姆叔叔要娶苏阿姨。", "嫁"),
])
ex("sell", [
    ("We sell lemonade at the fair.", "我们在集市卖柠檬水。", "卖， 出售"),
    ("They sell fresh bread on Main Street.", "他们在主街卖新鲜面包。", "卖， 出售"),
    ("Do not sell toys without asking Mum.", "别不问妈妈就把玩具卖掉。", "卖， 出售"),
])
ex("dark", [
    ("The room got dark at night.", "夜里房间变暗了。", "黑暗的，深色的"),
    ("She wore a dark blue coat.", "她穿了一件深蓝色外套。", "黑暗的，深色的"),
    ("Use a lamp when it is dark.", "天黑时开灯。", "黑暗的，深色的"),
])
ex("system", [
    ("Our school has a bus system.", "我们学校有校车制度。", "制度，体制"),
    ("The library system shares many books.", "图书馆体系共享许多书。", "制度，体制"),
    ("A fair system helps every student.", "公平的制度帮助每位学生。", "制度，体制"),
])
ex("suppose", [
    ("I suppose it might rain later.", "我想待会儿可能会下雨。", "假设"),
    ("Suppose you found a magic key.", "假设你找到一把魔法钥匙。", "假设"),
    ("Let us suppose the cat is lost.", "我们假设猫走丢了。", "假设"),
])
ex("evidence", [
    ("Footprints were evidence of a dog.", "脚印是狗来过证据。", "证据，证明"),
    ("We found evidence near the tree.", "我们在树旁找到了证据。", "证据，证明"),
    ("Photos can be good evidence.", "照片可以是很好的证明。", "证据，证明"),
])
ex("movie", [
    ("We watched a funny movie tonight.", "今晚我们看了一部有趣的电影。", "电影"),
    ("The movie hero saved the town.", "电影里的英雄救了小镇。", "电影"),
    ("Popcorn makes movie night special.", "爆米花让电影之夜很特别。", "电影"),
])
ex("ride", [
    ("Can I ride my bike today?", "我今天能骑自行车吗？", "骑"),
    ("We ride horses at the farm.", "我们在农场骑马。", "骑"),
    ("Let us ride the bus together.", "我们一起坐公交吧。", "骑"),
])
ex("totally", [
    ("I totally forgot my hat inside.", "我完全忘了帽子在里面。", "完全地"),
    ("The puzzle is totally finished now.", "拼图现在完全拼好了。", "完全地"),
    ("We totally agree on the plan.", "我们完全同意这个计划。", "完全地"),
])
ex("birthday", [
    ("Today is my little sister's birthday.", "今天是我妹妹的生日。", "生日，诞辰"),
    ("We sang at Grandpa's birthday party.", "我们在爷爷生日派对上唱歌。", "生日，诞辰"),
    ("Birthday candles glow on the cake.", "生日蜡烛在蛋糕上闪亮。", "生日，诞辰"),
])
ex("tv", [
    ("We watch TV after homework.", "做完作业后我们看电视。", "电视"),
    ("Turn off the TV at bedtime.", "睡觉时间关掉电视。", "电视"),
    ("The TV show taught us about whales.", "电视节目教我们认识鲸鱼。", "电视"),
])
ex("forgive", [
    ("Please forgive me for spilling juice.", "请原谅我把果汁洒了。", "原谅"),
    ("Friends forgive small mistakes.", "朋友会原谅小错误。", "原谅"),
    ("It is kind to forgive and hug.", "原谅并拥抱是友善的。", "原谅"),
])
ex("born", [
    ("I was born in a snowy month.", "我出生在一个下雪的月份。", "出世"),
    ("Kittens are born with closed eyes.", "小猫出世时眼睛闭着。", "出世"),
    ("Where were you born, Grandpa?", "爷爷，您在哪里出世？", "出世"),
])
ex("imagine", [
    ("Imagine a castle in the clouds.", "想像云里有一座城堡。", "想像"),
    ("Can you imagine flying like birds?", "你能想像像鸟一样飞吗？", "想像"),
    ("Close your eyes and imagine the sea.", "闭上眼想像大海。", "想像"),
])
ex("information", [
    ("The sign gives useful information.", "标牌提供了有用的信息。", "信息，资料"),
    ("We read information about pandas.", "我们读了关于熊猫的资料。", "信息，资料"),
    ("Ask the librarian for more information.", "向图书管理员要更多资料。", "信息，资料"),
])
ex("instead", [
    ("Eat fruit instead of too much candy.", "吃水果，不要太多糖。", "代替"),
    ("Walk instead of running in the hall.", "在走廊里走路，别跑。", "代替"),
    ("Use a fork instead of your fingers.", "用刀叉，别用手指。", "代替"),
])
ex("security", [
    ("Seat belts give us road security.", "安全带给我们路上安全。", "安全"),
    ("The guard helps keep school security.", "保安帮助维护学校安全。", "安全"),
    ("Locks add security to our door.", "锁给门增加了安全保障。", "安全"),
])
ex("certainly", [
    ("You may certainly try again.", "你当然可以再试一次。", "当然"),
    ("I will certainly bring my book.", "我一定会带上书。", "当然"),
    ("We can certainly help you clean.", "我们当然能帮你打扫。", "当然"),
])
ex("film", [
    ("We saw a short film at school.", "我们在学校看了一部短片。", "电影"),
    ("The film showed baby turtles hatching.", "电影展示了小海龟孵化。", "电影"),
    ("Lights go down before the film starts.", "电影开始前灯光变暗。", "电影"),
])
ex("month", [
    ("Next month we visit the museum.", "下个月我们去博物馆。", "月，一个月的时间"),
    ("A month has about four weeks.", "一个月大约有四个星期。", "月，一个月的时间"),
    ("Rain fell all month long.", "整个月都在下雨。", "月，一个月的时间"),
])
ex("unless", [
    ("Do not swim unless a grown-up is near.", "除非大人在旁，否则别游泳。", "除非，如果不"),
    ("We stay inside unless the sun shines.", "除非出太阳，否则我们待在室内。", "除非，如果不"),
    ("You cannot go unless shoes are tied.", "除非系好鞋带，否则不能走。", "除非，如果不"),
])
ex("train", [
    ("Our train leaves at nine.", "我们的火车九点出发。", "火车"),
    ("The toy train goes round.", "玩具火车转着圈跑。", "火车"),
    ("We board the train together.", "我们一起上火车。", "火车"),
])
ex("seven", [
    ("Seven ducks swam in a row.", "七只鸭子排成一行游。", "七"),
    ("I am seven years old today.", "我今天七岁了。", "七"),
    ("Count seven stars in the sky.", "数天空中的七颗星。", "七"),
])
ex("wear", [
    ("Wear a hat in the sun.", "阳光下要戴帽子。", "戴"),
    ("I wear glasses when I read.", "读书时我戴眼镜。", "戴"),
    ("Wear boots on muddy days.", "泥泞天穿靴子。", "戴"),
])
ex("clothes", [
    ("Fold your clean clothes neatly.", "把干净衣服叠整齐。", "服装"),
    ("Warm clothes help on cold days.", "冷天穿暖服装有帮助。", "服装"),
    ("Pack extra clothes for the trip.", "旅行多带些衣服。", "服装"),
])
ex("hotel", [
    ("We slept at a cozy hotel.", "我们在一家舒适的旅馆过夜。", "旅馆"),
    ("The hotel pool closes at nine.", "旅馆泳池九点关门。", "旅馆"),
    ("Breakfast at the hotel was tasty.", "旅馆的早餐很好吃。", "旅馆"),
])
ex("christmas", [
    ("We decorate the tree at Christmas.", "圣诞节我们装饰圣诞树。", "圣诞节"),
    ("Christmas lights shine on our street.", "圣诞灯在我们街上闪亮。", "圣诞节"),
    ("Grandma visits every Christmas morning.", "奶奶每个圣诞早上都来。", "圣诞节"),
])
ex("round", [
    ("The moon looks round tonight.", "今晚月亮看起来圆圆的。", "圆"),
    ("Roll the round ball to me.", "把圆球滚给我。", "圆"),
    ("We sat in a round circle.", "我们围成一圈坐。", "圆"),
])
ex("expect", [
    ("We expect snow this weekend.", "我们期望这周末下雪。", "期望"),
    ("I expect a letter from Grandma.", "我期待奶奶的来信。", "期望"),
    ("Do not expect perfect weather every day.", "别指望每天都完美天气。", "期望"),
])
ex("terrible", [
    ("The storm made a terrible mess.", "风暴弄得一团糟，真可怕。", "可怕的"),
    ("I had a terrible dream last night.", "昨晚我做了一个可怕的梦。", "可怕的"),
    ("That loud crash sounded terrible.", "那声巨响听起来很吓人。", "可怕的"),
])
ex("bag", [
    ("Pack your lunch in this bag.", "把午餐装进这个包。", "包"),
    ("The bag is heavy with books.", "包里书很多，很重。", "包"),
    ("Hang the wet bag to dry.", "把湿包挂起来晾干。", "包"),
])
ex("history", [
    ("We learn history from old photos.", "我们从老照片学历史。", "历史，历史学"),
    ("The museum tells city history.", "博物馆讲述城市历史。", "历史，历史学"),
    ("History class starts after lunch.", "历史课午饭后开始。", "历史，历史学"),
])
ex("near", [
    ("The park is near our house.", "公园离我们家很近。", "距离近"),
    ("Stay near me in the crowd.", "在人群里离我近一点。", "距离近"),
    ("Winter feels near when leaves fall.", "叶子落下时冬天似乎近了。", "距离近"),
])
ex("station", [
    ("We waited at the train station.", "我们在火车站等候。", "车站"),
    ("The bus station is across the street.", "公交站在街对面。", "车站"),
    ("Maps hang inside the station.", "车站里有地图。", "车站"),
])
ex("forever", [
    ("Good friends can last forever.", "好朋友可以永远在一起。", "永远"),
    ("That memory will stay forever.", "那段记忆会永远留下。", "永远"),
    ("Stars seem to shine forever.", "星星似乎永远闪耀。", "永远"),
])
ex("except", [
    ("Everyone came except my cousin.", "除了我表弟，大家都来了。", "不计"),
    ("All days are sunny except Monday.", "除周一外都是晴天。", "不计"),
    ("I like all fruits except olives.", "除橄榄外我都喜欢。", "不计"),
])
ex("message", [
    ("Dad left a message on the fridge.", "爸爸在冰箱上留了消息。", "消息"),
    ("I got a message from my teacher.", "我收到老师的消息。", "消息"),
    ("Write a kind message in the card.", "在卡片里写句温馨的话。", "消息"),
])
ex("entire", [
    ("The entire class clapped loudly.", "全班大声鼓掌。", "全部的，整个的"),
    ("We ate the entire pizza together.", "我们一起吃完整张披萨。", "全部的，整个的"),
    ("Snow covered the entire yard.", "雪盖满了整个院子。", "全部的，整个的"),
])
ex("across", [
    ("Walk across the street with me.", "和我一起穿过马路。", "穿过"),
    ("A bridge goes across the river.", "一座桥横跨河流。", "穿过"),
    ("Roll the ball across the floor.", "把球滚过地板。", "穿过"),
])

# --- batch 019 ---
ex("rock", [
    ("We sat on a flat rock.", "我们坐在一块平平的岩石上。", "岩石"),
    ("Gray rock lined the creek.", "小溪边都是灰色岩石。", "岩石"),
    ("Climb the low rock carefully.", "小心爬上那块矮岩石。", "岩石"),
])
ex("lovely", [
    ("What a lovely butterfly!", "多么可爱的蝴蝶！", "可爱的"),
    ("We had a lovely picnic today.", "我们今天野餐很愉快。", "可爱的"),
    ("Grandma sent a lovely card.", "奶奶寄来一张可爱的卡片。", "可爱的"),
])
ex("handle", [
    ("Hold the cup by the handle.", "握住杯子的把手。", "把手"),
    ("The door handle feels cold today.", "今天门把手摸起来很冷。", "把手"),
    ("Fix the loose handle on the drawer.", "修好抽屉上松动的把手。", "把手"),
])
ex("middle", [
    ("Sit in the middle of the row.", "坐在这一排的中间。", "中间的，中部的"),
    ("The middle cookie has extra chips.", "中间的饼干巧克力更多。", "中间的，中部的"),
    ("We paused in the middle of the song.", "我们在歌的中部停了一下。", "中间的，中部的"),
])
ex("protect", [
    ("Helmets protect your head when biking.", "骑车时头盔保护你的头。", "保护，防卫"),
    ("Umbrellas protect us from rain.", "雨伞保护我们不被雨淋。", "保护，防卫"),
    ("Bees protect their hive together.", "蜜蜂一起防卫蜂巢。", "保护，防卫"),
])
ex("floor", [
    ("Toys belong on the floor mat.", "玩具应放在地板垫上。", "地板"),
    ("We danced on the shiny floor.", "我们在亮地板上跳舞。", "地板"),
    ("Sweep crumbs off the kitchen floor.", "把厨房地板上的碎屑扫掉。", "地板"),
])
ex("swear", [
    ("I swear to tell the truth.", "我发誓要说实话。", "发誓"),
    ("Scouts swear to help others.", "童子军发誓要帮助他人。", "发誓"),
    ("Friends swear to keep a secret.", "朋友发誓保守秘密。", "发誓"),
])
ex("spend", [
    ("We spend time reading each night.", "我们每晚花时间读书。", "花费， 用"),
    ("Do not spend all your coins at once.", "别一次花光所有硬币。", "花费， 用"),
    ("Spend sunny hours in the garden.", "把阳光时光用在花园里。", "花费， 用"),
])
ex("situation", [
    ("Stay calm in a tricky situation.", "在棘手情况下保持冷静。", "情况"),
    ("The fire drill was a new situation.", "消防演习是新情况。", "情况"),
    ("Ask for help in any bad situation.", "任何糟糕情况都要求助。", "情况"),
])
ex("ring", [
    ("She wears a silver ring.", "她戴着一枚银戒指。", "戒指"),
    ("A loud ring came from the bell.", "铃响得很大声。", "戒指"),
    ("Draw a ring around Mars.", "在火星周围画一个圈。", "戒指"),
])
ex("anywhere", [
    ("You can read anywhere quiet.", "安静的地方哪儿都能读书。", "在任何地方"),
    ("Do not run anywhere near the road.", "别在马路附近乱跑。", "在任何地方"),
    ("Hide and seek works anywhere outside.", "捉迷藏在外面哪儿都能玩。", "在任何地方"),
])
ex("dangerous", [
    ("Sharp tools are dangerous for kids.", "尖锐工具对孩子很危险。", "危险的"),
    ("Climbing wet rocks is dangerous.", "爬湿岩石很危险。", "危险的"),
    ("Never play near dangerous traffic.", "别在危险车流旁玩。", "危险的"),
])
ex("bill", [
    ("Congress passed a new bill.", "国会通过了一项新法案。", "法案"),
    ("The bill helps keep parks clean.", "这项法案帮助保持公园清洁。", "法案"),
    ("We learned about a recycling bill.", "我们了解了一项回收法案。", "法案"),
])
ex("lead", [
    ("She will lead our team today.", "她今天将领导我们队。", "领导"),
    ("Good leaders lead with kindness.", "好领导用善意带领。", "领导"),
    ("Captains lead ships across the sea.", "船长领导船只渡海。", "领导"),
])
ex("fair", [
    ("That split feels fair to me.", "那样分我觉得公平。", "公平的"),
    ("We want a fair game.", "我们想要一场公平的比赛。", "公平的"),
    ("Pick fair teams by counting.", "数人数来分公平两队。", "公平的"),
])
ex("letter", [
    ("I wrote a letter to Grandma.", "我给奶奶写了一封信。", "信"),
    ("Letter B is for ball.", "字母 B 代表 ball。", "信"),
    ("Post the letter in the box.", "把信投进邮筒。", "信"),
])
ex("fool", [
    ("Only a fool ignores safety rules.", "只有蠢人才忽视安全规则。", "蠢人"),
    ("The jester played the fool in story.", "故事里小丑扮演愚人。", "蠢人"),
    ("Do not call anyone a fool.", "别叫别人蠢人。", "蠢人"),
])
ex("attention", [
    ("Pay attention when crossing streets.", "过马路时要注意。", "注意"),
    ("The puppy wants our attention.", "小狗想要我们注意它。", "注意"),
    ("Listen with full attention in class.", "上课要全神贯注地听。", "注意"),
])
ex("club", [
    ("I joined the reading club.", "我加入了阅读俱乐部。", "俱乐部"),
    ("Our club meets on Wednesdays.", "我们俱乐部周三见面。", "俱乐部"),
    ("The chess club welcomes new kids.", "国际象棋俱乐部欢迎新孩子。", "俱乐部"),
])
ex("simple", [
    ("The recipe is simple to follow.", "这个食谱很简单。", "简单的"),
    ("Use simple words when you explain.", "解释时用简单的词。", "简单的"),
    ("A simple smile can help someone.", "一个简单的微笑能帮人。", "简单的"),
])
ex("interesting", [
    ("That book looks very interesting.", "那本书看起来很有趣。", "有趣的"),
    ("We heard an interesting fact about bees.", "我们听到关于蜜蜂的有趣事实。", "有趣的"),
    ("The museum has interesting dinosaur bones.", "博物馆有有趣的恐龙骨头。", "有趣的"),
])
ex("space", [
    ("Stars fill dark space.", "星星布满黑暗的太空。", "太空"),
    ("Make space for the new kid.", "给新同学腾出空间。", "太空"),
    ("Rockets travel through space.", "火箭在太空中飞行。", "太空"),
])
ex("test", [
    ("We have a spelling test Friday.", "周五我们有拼写测验。", "试验"),
    ("The science test used simple questions.", "科学测验用了简单问题。", "试验"),
    ("Study a little before the test.", "测验前稍微复习一下。", "试验"),
])
ex("box", [
    ("Put the toys back in the box.", "把玩具放回盒里。", "盒"),
    ("The box was wrapped with a bow.", "盒子系着蝴蝶结。", "盒"),
    ("Open the box carefully, please.", "请小心打开盒子。", "盒"),
])
ex("group", [
    ("Our group built a tall tower.", "我们组搭了高塔。", "组"),
    ("Work with your group on the map.", "和小组一起完成地图。", "组"),
    ("Each group picked a team name.", "每组选了一个队名。", "组"),
])
ex("single", [
    ("A single star shone above us.", "一颗星星在我们上方闪耀。", "单一的"),
    ("Use a single sheet of paper.", "用一张纸就好。", "单一的"),
    ("Not a single cookie was left.", "一块饼干也没剩下。", "单一的"),
])
ex("marriage", [
    ("Their marriage was a happy party.", "他们的婚礼是一场快乐的聚会。", "结婚"),
    ("We danced at the marriage celebration.", "我们在结婚庆典上跳舞。", "结婚"),
    ("Photos showed their marriage day smiles.", "照片记录了结婚日的笑容。", "结婚"),
])
ex("join", [
    ("Would you join our game?", "你愿意加入我们的游戏吗？", "加入"),
    ("Join hands and make a circle.", "手拉手围成圈。", "加入"),
    ("I will join the art club.", "我要加入美术俱乐部。", "加入"),
])
ex("fear", [
    ("Do not fear the friendly dog.", "别害怕那只友善的狗。", "害怕"),
    ("Night fear fades with a night-light.", "有小夜灯，夜里的害怕会消失。", "害怕"),
    ("Talk about your fear with Mum.", "把你的害怕告诉妈妈。", "害怕"),
])
ex("peace", [
    ("We wish for peace on earth.", "我们祝愿世界和平。", "和平"),
    ("Quiet rooms bring a feeling of peace.", "安静的房间带来和平感。", "和平"),
    ("Friends made peace after the argument.", "争吵后朋友们和解了。", "和平"),
])
ex("force", [
    ("Wind has the force to move kites.", "风有力量推动风筝。", "力量"),
    ("Use gentle force when you hug.", "拥抱时用温柔的力量。", "力量"),
    ("Teamwork adds force to our pull.", "团队合作给我们的拉力加力量。", "力量"),
])
ex("short", [
    ("The grass is short after mowing.", "割草后草很矮。", "矮的"),
    ("He is short but runs very fast.", "他个子矮但跑得很快。", "矮的"),
    ("Write a short note to Grandma.", "给奶奶写张短便条。", "矮的"),
])
ex("normal", [
    ("Rainy days are normal in spring.", "春天雨天很正常。", "正常的"),
    ("It is normal to feel nervous sometimes.", "有时紧张是正常的。", "正常的"),
    ("Our normal lunch is soup and bread.", "我们平常的午餐是汤和面包。", "正常的"),
])
ex("present", [
    ("I got a birthday present.", "我收到一份生日礼物。", "礼物"),
    ("She is present today.", "她今天出席了。", "出席"),
    ("We live in the present.", "我们活在现在。", "现在"),
])
ex("enjoy", [
    ("We enjoy picnics in the park.", "我们喜欢在公园野餐。", "享受⋯⋯的乐趣"),
    ("I enjoy drawing animals after school.", "放学后我喜欢画动物。", "享受⋯⋯的乐趣"),
    ("Did you enjoy the magic show?", "你喜欢那场魔术表演吗？", "享受⋯⋯的乐趣"),
])
ex("ground", [
    ("Leaves cover the ground in autumn.", "秋天叶子盖满地面。", "地面"),
    ("Sit on the ground and rest.", "坐在地上休息吧。", "地面"),
    ("The ball rolled along the ground.", "球沿着地面滚。", "地面"),
])
ex("american", [
    ("She read an American folk tale.", "她读了一个美国民间故事。", "美国的"),
    ("American eagles live in big nests.", "美国鹰住在巨大的巢里。", "美国的"),
    ("We tried American pancakes for breakfast.", "早餐我们试了美式薄饼。", "美国的"),
])
ex("count", [
    ("Let us count the red apples.", "我们来数红苹果。", "数数"),
    ("Can you count to twenty?", "你能数到二十吗？", "数数"),
    ("Help me count the blue marbles.", "帮我数蓝色弹珠。", "数数"),
])
ex("area", [
    ("Play in the grassy area only.", "只在草地区域玩。", "区域，地区"),
    ("This area of the map is lakes.", "地图这一区域是湖泊。", "区域，地区"),
    ("Keep the picnic area clean, please.", "请保持野餐区清洁。", "区域，地区"),
])
ex("charge", [
    ("There is no charge for kids today.", "今天儿童免费用。", "费用"),
    ("The ticket charge is five dollars.", "票的费用是五美元。", "费用"),
    ("Ask about the lunch charge first.", "先问午餐费用。", "费用"),
])

# --- batch 020 ---
ex("honor", [
    ("We honor brave helpers in town.", "我们尊敬镇上的勇敢帮手。", "尊敬"),
    ("It is an honor to help others.", "帮助他人是一种荣誉。", "尊敬"),
    ("Flags honor soldiers on special days.", "特殊日子旗帜向士兵致敬。", "尊敬"),
])
ex("lunch", [
    ("Pack fruit in your lunch box.", "午餐盒里装些水果。", "午饭"),
    ("We eat lunch at twelve o'clock.", "我们十二点吃午饭。", "午饭"),
    ("School lunch had warm soup today.", "今天学校午餐有热汤。", "午饭"),
])
ex("radio", [
    ("Grandpa listens to the radio news.", "爷爷听收音机新闻。", "收音机"),
    ("The radio played our favorite song.", "收音机放了最爱的歌。", "收音机"),
    ("Turn the radio down at bedtime.", "睡觉时把收音机调小声。", "收音机"),
])
ex("ball", [
    ("Kick the ball to your friend.", "把球踢给朋友。", "球"),
    ("The red ball bounced high.", "红球弹得很高。", "球"),
    ("Catch the soft ball with both hands.", "用双手接住软球。", "球"),
])
ex("surprise", [
    ("The surprise party made her gasp.", "惊喜派对让她惊叹。", "惊奇，诧异"),
    ("What a happy surprise in the box!", "盒子里真是惊喜！", "惊奇，诧异"),
    ("Grandma's visit was a sweet surprise.", "奶奶来访是个甜蜜惊喜。", "惊奇，诧异"),
])
ex("key", [
    ("The key opens our front door.", "钥匙开前门。", "钥匙"),
    ("Do not lose the small silver key.", "别弄丢小银钥匙。", "钥匙"),
    ("Hang the key on the hook.", "把钥匙挂在钩子上。", "钥匙"),
])
ex("boat", [
    ("We rowed a boat on the lake.", "我们在湖上划船。", "小船"),
    ("The little boat bobbed on waves.", "小船在波浪上晃动。", "小船"),
    ("Paint your toy boat bright blue.", "把玩具小船涂成亮蓝色。", "小船"),
])
ex("gold", [
    ("The ring is made of gold.", "戒指是黄金做的。", "金，黄金"),
    ("Leaves turned gold in autumn.", "秋天叶子变成金色。", "金，黄金"),
    ("Treasure chests shine with fake gold.", "宝箱里假金子闪闪发亮。", "金，黄金"),
])
ex("bar", [
    ("He ate a chocolate bar slowly.", "他慢慢吃了一根巧克力棒。", "条，棒"),
    ("Slide on the monkey bar carefully.", "小心在单杠上玩。", "条，棒"),
    ("A metal bar holds the gate shut.", "一根金属条把门闩住。", "条，棒"),
])
ex("mark", [
    ("Put a mark where you stopped.", "在你停下的地方做标记。", "标志"),
    ("The trail mark is a red ribbon.", "小路标志是红丝带。", "标志"),
    ("Teachers mark answers with a star.", "老师用星星标记答案。", "标志"),
])
ex("accident", [
    ("He fell, but it was an accident.", "他摔倒了，但那是意外。", "事故"),
    ("Call for help after any accident.", "任何事故后都要求助。", "事故"),
    ("Slow down to avoid an accident.", "慢下来避免发生事故。", "事故"),
])
ex("government", [
    ("The government keeps our parks open.", "政府让我们的公园开放。", "政府"),
    ("We learned how government helps cities.", "我们学习了政府如何帮助城市。", "政府"),
    ("Leaders in government make big plans.", "政府里的领导制定大计划。", "政府"),
])
ex("eight", [
    ("There are eight crayons in the box.", "盒里有八支蜡笔。", "八"),
    ("I will be eight next month.", "下个月我就八岁了。", "八"),
    ("Count eight ducks on the pond.", "数池塘里的八只鸭。", "八"),
])
ex("cover", [
    ("Our trip plans cover three parks.", "我们的旅行计划包括三个公园。", "包括"),
    ("The book cover shows a dragon.", "书的封面包括一条龙图。", "包括"),
    ("Books cover many fun topics.", "书籍包括许多有趣主题。", "包括"),
])
ex("certain", [
    ("A certain bird sings every morning.", "某一只鸟每天清晨歌唱。", "某一"),
    ("Meet me at a certain tree.", "在某棵树下见我。", "某一"),
    ("Only a certain key fits this lock.", "只有某一把钥匙能开这把锁。", "某一"),
])
ex("deep", [
    ("The pool has a deep end.", "泳池有一端很深。", "深的"),
    ("We heard a deep frog croak.", "我们听到深沉的蛙鸣。", "深的"),
    ("Dig a deep hole for the tree.", "为树挖一个深坑。", "深的"),
])
ex("agree", [
    ("We all agree to share toys.", "我们都同意分享玩具。", "同意，赞成"),
    ("Do you agree with this plan?", "你赞成这个计划吗？", "同意，赞成"),
    ("Friends agree to take turns.", "朋友们赞成轮流玩。", "同意，赞成"),
])
ex("detective", [
    ("The detective looked for tiny clues.", "侦探寻找小线索。", "侦探的"),
    ("We played detective in the library.", "我们在图书馆扮演侦探。", "侦探的"),
    ("A detective notebook holds our notes.", "侦探笔记本记下我们的发现。", "侦探的"),
])
ex("major", [
    ("A major storm stayed far away.", "一场大风暴留在远处。", "较大的"),
    ("That was a major win for us.", "那是我们较大的胜利。", "较大的"),
    ("Major roads lead to the city.", "较大的道路通向城市。", "较大的"),
])
ex("stick", [
    ("Stick the label on straight.", "把标签贴正。", "粘，贴"),
    ("Use a stick to draw lines.", "用木棍画线。", "粘，贴"),
    ("Glue will stick paper fast.", "胶水会把纸粘牢。", "粘，贴"),
])
ex("offer", [
    ("May I offer you some water?", "我可以给你提供些水吗？", "提供"),
    ("Shops offer free stickers today.", "商店今天提供免费贴纸。", "提供"),
    ("Teachers offer help after class.", "老师课后提供帮助。", "提供"),
])
ex("difficult", [
    ("This puzzle is difficult but fun.", "这个拼图难但好玩。", "困难的"),
    ("Climbing the hill felt difficult today.", "今天爬山感觉很困难。", "困难的"),
    ("Ask for help with difficult words.", "难词可以求助。", "困难的"),
])
ex("smart", [
    ("Owls look smart and wise.", "猫头鹰看起来聪明又智慧。", "聪明的"),
    ("She made a smart plan for games.", "她为游戏做了聪明计划。", "聪明的"),
    ("Reading makes you smart over time.", "读书让你渐渐变聪明。", "聪明的"),
])
ex("personal", [
    ("Keep personal notes private.", "私人笔记要保密。", "个人的"),
    ("I keep a personal diary.", "我写私人日记。", "个人的"),
    ("Ask before reading personal mail.", "看私人邮件前先问。", "个人的"),
])
ex("record", [
    ("We record the weather each morning.", "我们每天早晨记录天气。", "记录，记载"),
    ("Dad will record our school play.", "爸爸会录下我们的校园剧。", "记录，记载"),
    ("Keep a record of books you read.", "记载你读过的书。", "记录，记载"),
])
ex("hide", [
    ("Hide the gift behind the couch.", "把礼物藏在沙发后面。", "把…藏起来，隐藏"),
    ("Cats hide when they feel shy.", "猫害羞时会藏起来。", "把…藏起来，隐藏"),
    ("Do not hide important school papers.", "别把重要的学校文件藏起来。", "把…藏起来，隐藏"),
])
ex("whether", [
    ("I wonder whether it will snow.", "我想知道是否会下雪。", "是否"),
    ("Ask whether the park is open.", "问问公园是否开放。", "是否"),
    ("We must decide whether to go.", "我们必须决定是否要去。", "是否"),
])
ex("bank", [
    ("We picnic on the river bank.", "我们在河岸野餐。", "银行"),
    ("Dad went to the bank today.", "爸爸今天去了银行。", "银行"),
    ("Coins roll down the bank.", "硬币滚下坡岸。", "银行"),
])
ex("trip", [
    ("Our school trip was fun.", "我们的郊游很好玩。", "旅行"),
    ("Pack snacks for the trip.", "为旅行装好零食。", "旅行"),
    ("I tripped on the rug.", "我在地毯上绊了一下。", "旅行"),
])
ex("relax", [
    ("Relax on the rug after play.", "玩后在地毯上放松。", "放松，休息"),
    ("Deep breaths help you relax.", "深呼吸帮你放松。", "放松，休息"),
    ("We relax with quiet music sometimes.", "有时我们用轻音乐休息。", "放松，休息"),
])
ex("america", [
    ("America has many big national parks.", "美洲有许多大型国家公园。", "美洲"),
    ("We studied maps of North America.", "我们学习了北美洲地图。", "美洲"),
    ("Birds fly across America each spring.", "每年春天鸟儿飞越美洲。", "美洲"),
])
ex("public", [
    ("The public library welcomes everyone.", "公共图书馆欢迎所有人。", "公众的"),
    ("Use quiet voices in public places.", "在公共场所要轻声。", "公众的"),
    ("Public buses stop near our school.", "公交停在离我们学校近的地方。", "公众的"),
])
ex("list", [
    ("Make a list of things to pack.", "列一张要带的物品清单。", "列表"),
    ("Check each name on the class list.", "核对班级名单上的每个名字。", "列表"),
    ("Our list includes milk and eggs.", "我们的列表包括牛奶和鸡蛋。", "列表"),
])
ex("afternoon", [
    ("We swim on hot afternoons.", "炎热的下午我们去游泳。", "午后，下午"),
    ("Afternoon sun feels warm and gold.", "下午的阳光温暖金黄。", "午后，下午"),
    ("Story time is every afternoon.", "每天下午都有故事时间。", "午后，下午"),
])
ex("brain", [
    ("Your brain helps you learn new things.", "你的头脑帮你学习新事物。", "头脑，智力"),
    ("Sleep gives your brain a rest.", "睡眠让大脑休息。", "头脑，智力"),
    ("Puzzles exercise your brain a little.", "拼图稍微锻炼智力。", "头脑，智力"),
])
ex("fix", [
    ("Dad can fix the broken chair.", "爸爸能修好破椅子。", "使固定"),
    ("Use tape to fix the poster.", "用胶带把海报固定好。", "使固定"),
    ("We fix the sign on the wall.", "我们把标牌固定在墙上。", "使固定"),
])
ex("proud", [
    ("Mum felt proud of your kindness.", "妈妈为你的善良感到自豪。", "自豪的"),
    ("Be proud when you try hard.", "努力时要为自己骄傲。", "自豪的"),
    ("We are proud of our clean room.", "我们为整洁的房间自豪。", "自豪的"),
])
ex("tea", [
    ("Grandma poured warm tea for us.", "奶奶给我们倒了温茶。", "茶"),
    ("Honey makes the tea taste sweet.", "蜂蜜让茶变甜。", "茶"),
    ("We had tea and cookies together.", "我们一起喝茶吃饼干。", "茶"),
])
ex("service", [
    ("The bus service runs every hour.", "公交服务每小时一班。", "服务，服侍"),
    ("Thank you for your kind service.", "谢谢你的周到服务。", "服务，服侍"),
    ("Library service is free for kids.", "图书馆服务对儿童免费。", "服务，服侍"),
])
ex("forward", [
    ("Step forward when your name is called.", "叫到你名字时向前一步。", "向前的"),
    ("Look forward to the field trip.", "期待这次实地考察。", "向前的"),
    ("Move forward slowly in the line.", "在队伍里慢慢向前走。", "向前的"),
])

# --- batch 021 ---
ex("angry", [
    ("He felt angry when toys broke.", "玩具坏了时他很生气。", "生气的"),
    ("Take breaths if you feel angry.", "生气时先深呼吸。", "生气的"),
    ("Kind words calm an angry friend.", "好话能安抚生气的朋友。", "生气的"),
])
ex("park", [
    ("We play in the park.", "我们在公园玩。", "公园"),
    ("Park your bike by the gate.", "把自行车停在门边。", "公园"),
    ("Ducks swim in the park pond.", "鸭子在公园池塘游。", "公园"),
])
ex("soul", [
    ("Music can touch the happy soul.", "音乐能触动快乐的灵魂。", "灵魂"),
    ("Kind acts feed a gentle soul.", "善举滋养温柔的灵魂。", "灵魂"),
    ("Stories speak to the curious soul.", "故事诉诸好奇的心灵。", "灵魂"),
])
ex("rich", [
    ("Soil rich with worms helps plants.", "富含虫子的土壤帮植物生长。", "富有的"),
    ("The rich colors glow at sunset.", "日落时浓郁的颜色发光。", "富有的"),
    ("Not all rich people share toys.", "并非所有富人都分享玩具。", "富有的"),
])
ex("agent", [
    ("The travel agent planned our trip.", "旅行代理人为我们规划行程。", "代理人， 代理商， 经纪人"),
    ("An agent helped Dad buy tickets.", "经纪人帮爸爸买了票。", "代理人， 代理商， 经纪人"),
    ("Ask the agent about train times.", "向代理人询问火车时间。", "代理人， 代理商， 经纪人"),
])
ex("blow", [
    ("Wind will blow the leaves away.", "风会把叶子吹走。", "〔风〕吹，刮"),
    ("Gentle breezes blow on the lake.", "轻风在湖面上吹拂。", "〔风〕吹，刮"),
    ("Cold air can blow through the door.", "冷空气能从门缝吹进来。", "〔风〕吹，刮"),
])
ex("dress", [
    ("She wore a red dress today.", "她今天穿了红连衣裙。", "连衣裙"),
    ("The dress has tiny white dots.", "连衣裙上有小白点。", "连衣裙"),
    ("Hang the dress on the hook.", "把连衣裙挂在钩子上。", "连衣裙"),
])
ex("scene", [
    ("The play had a forest scene.", "剧里有一场森林镜头。", "一场， 一个镜头， 一节"),
    ("Paint a snowy scene on paper.", "在纸上画一个雪景镜头。", "一场， 一个镜头， 一节"),
    ("Our favorite scene had dancing bears.", "我们最爱的一节有跳舞的熊。", "一场， 一个镜头， 一节"),
])
ex("mm", [
    ("Mm, this soup smells warm.", "嗯，这汤闻起来很暖。", "缅甸的域名"),
    ("Mm, I like these crunchy apples.", "嗯，我喜欢这些脆苹果。", "缅甸的域名"),
    ("Mm, let me think a second.", "嗯，让我想一下。", "缅甸的域名"),
])
ex("respect", [
    ("Show respect to older neighbors.", "对年长邻居要表示尊敬。", "尊敬，尊重"),
    ("We respect the library rules.", "我们尊重图书馆规定。", "尊敬，尊重"),
    ("Bow your head as a sign of respect.", "低头是尊重的表示。", "尊敬，尊重"),
])
ex("ice", [
    ("Ice cubes clink in the glass.", "冰块在杯里叮当响。", "冰"),
    ("The pond has thin ice today.", "今天池塘有薄冰。", "冰"),
    ("Put ice on a small bump.", "在小肿块上敷冰。", "冰"),
])
ex("mess", [
    ("What a mess in the playroom!", "游戏房好乱啊！", "凌乱的状态， 脏乱的状态"),
    ("Toys made a mess everywhere.", "玩具弄得满地都是。", "凌乱的状态， 脏乱的状态"),
    ("We cleaned the mess together.", "我们一起收拾脏乱。", "凌乱的状态， 脏乱的状态"),
])
ex("tough", [
    ("The hike was tough but fun.", "徒步很艰苦但有趣。", "艰苦的，困难的"),
    ("This math problem feels tough today.", "今天这道数学题很难。", "艰苦的，困难的"),
    ("Stay tough when puzzles get hard.", "拼图变难时要坚持。", "艰苦的，困难的"),
])
ex("church", [
    ("Bells ring at the old church.", "老教堂的钟在响。", "教堂"),
    ("We visited a quiet stone church.", "我们参观了一座安静的石教堂。", "教堂"),
    ("Flowers decorate the church steps.", "鲜花装饰教堂台阶。", "教堂"),
])
ex("sad", [
    ("She felt sad when Pup left.", "小狗离开时她很难过。", "难过的"),
    ("A hug helps when you feel sad.", "难过时拥抱有帮助。", "难过的"),
    ("Rainy days can make me sad.", "雨天会让我有点难过。", "难过的"),
])
ex("cell", [
    ("A tiny cell lives in pond water.", "池塘水里住着微小细胞。", "细胞"),
    ("We drew a plant cell in class.", "我们在课上画植物细胞。", "细胞"),
    ("Microscopes show each small cell.", "显微镜显示每个小细胞。", "细胞"),
])
ex("drunk", [
    ("She has drunk all her milk.", "她把牛奶都喝完了。", "喝酒"),
    ("Have you drunk enough water today?", "你今天喝够水了吗？", "喝酒"),
    ("The kitten has drunk its water.", "小猫把水喝完了。", "喝酒"),
])
ex("share", [
    ("Let's share the big puzzle.", "我们一起拼这个大拼图。", "分享"),
    ("Share your idea with us.", "把你的想法告诉我们。", "分享"),
    ("We share markers in art.", "美术课共用彩笔。", "分享"),
])
ex("camera", [
    ("Dad used a camera at the zoo.", "爸爸在动物园用照相机。", "照相机"),
    ("Smile for the camera, please.", "请对着相机笑一笑。", "照相机"),
    ("The camera captured our jump photo.", "相机拍下了我们跳跃的照片。", "照相机"),
])
ex("within", [
    ("Finish the puzzle within ten minutes.", "十分钟内完成拼图。", "在……之内"),
    ("Stay within the fence at recess.", "课间休息时待在围栏内。", "在……之内"),
    ("The cat hid within the box.", "猫藏在盒子里面。", "在……之内"),
])
ex("card", [
    ("I made a card for Grandma.", "我给奶奶做了一张卡片。", "卡片"),
    ("The card had a shiny star.", "卡片上有一颗闪星。", "卡片"),
    ("Sign your name on the card.", "在卡片上签你的名字。", "卡片"),
])
ex("fly", [
    ("Birds fly over the lake.", "鸟飞过湖面。", "放"),
    ("Kites fly high in wind.", "风筝在风中飞得很高。", "放"),
    ("We fly paper planes outside.", "我们在外面放飞纸飞机。", "放"),
])
ex("girlfriend", [
    ("Tom brought his girlfriend to play.", "汤姆带女朋友来玩。", "女朋友"),
    ("She is my girlfriend and classmate.", "她是我的女朋友兼同学。", "女朋友"),
    ("His girlfriend shared lunch with us.", "他的女朋友和我们分享午餐。", "女朋友"),
])
ex("laugh", [
    ("We laugh at the silly puppet.", "我们对傻木偶大笑。", "笑"),
    ("Her joke made everyone laugh.", "她的笑话让大家笑。", "笑"),
    ("It is okay to laugh with friends.", "和朋友一起笑没关系。", "笑"),
])
ex("smell", [
    ("The smell of bread filled the kitchen.", "面包的气味充满厨房。", "气味"),
    ("I love the smell of rain.", "我喜欢雨后的气味。", "气味"),
    ("Flowers give a sweet smell.", "花儿发出甜香。", "气味"),
])
ex("broken", [
    ("The broken toy car needs glue.", "破损的玩具车需要胶水。", "破损的"),
    ("Mind the broken step on stairs.", "小心楼梯上破损的台阶。", "破损的"),
    ("We fixed the broken crayon box.", "我们修好了破损的蜡笔盒。", "破损的"),
])
ex("honest", [
    ("Be honest when you spill juice.", "洒了果汁要诚实说。", "诚实的，实在的"),
    ("An honest answer helps everyone.", "诚实的回答对大家有帮助。", "诚实的，实在的"),
    ("She gave an honest sorry hug.", "她真诚地道歉并拥抱。", "诚实的，实在的"),
])
ex("often", [
    ("We often walk to the library.", "我们经常步行去图书馆。", "时常"),
    ("Birds often sing at dawn.", "鸟儿常在黎明歌唱。", "时常"),
    ("Grandma often bakes banana bread.", "奶奶时常烤香蕉面包。", "时常"),
])
ex("third", [
    ("I finished third in the race.", "我在比赛中得第三。", "第三"),
    ("The third cookie has extra chips.", "第三块饼干巧克力更多。", "第三"),
    ("Read the third page aloud, please.", "请朗读第三页。", "第三"),
])
ex("english", [
    ("We read an English fairy tale.", "我们读了一个英国童话。", "英国人的"),
    ("English gardens have many roses.", "英国人的花园有许多玫瑰。", "英国人的"),
    ("An English flag flew at the fair.", "集市上飘着英国旗。", "英国人的"),
])
ex("visit", [
    ("We will visit Grandma on Sunday.", "我们周日去拜访奶奶。", "拜访"),
    ("Classmates visit the fire station.", "同学们参观消防站。", "拜访"),
    ("Owls visit our yard at night.", "猫头鹰夜里来我们院子。", "拜访"),
])
ex("judge", [
    ("Do not judge a book by cover.", "别以封面判断一本书。", "判断"),
    ("Let the teacher judge the contest.", "让老师来评判比赛。", "判断"),
    ("Try to judge fairly in games.", "游戏中要尽量公平判断。", "判断"),
])
ex("hungry", [
    ("We felt hungry after the hike.", "徒步后我们饿了。", "饥饿的"),
    ("The puppy looks hungry again.", "小狗又看起来饿了。", "饥饿的"),
    ("Eat a snack if you are hungry.", "饿了就吃点心。", "饥饿的"),
])
ex("dare", [
    ("I dare you to hop on one foot.", "我挑战你单脚跳。", "挑战"),
    ("Do you dare to touch the slug?", "你敢摸那条鼻涕虫吗？", "挑战"),
    ("Friends dare each other gently.", "朋友之间温和地挑战。", "挑战"),
])
ex("relationship", [
    ("Kindness helps any friendship relationship.", "友善帮助任何朋友关系。", "关系"),
    ("We learned about family relationships.", "我们学习了家庭关系。", "关系"),
    ("Trust builds a strong relationship.", "信任建立牢固的关系。", "关系"),
])
ex("prove", [
    ("Practice will prove you can swim.", "练习会证明你能游泳。", "证明"),
    ("Photos prove the bird visited us.", "照片证明鸟儿来过。", "证明"),
    ("Kind acts prove you care.", "善举证明你在乎。", "证明"),
])
ex("private", [
    ("Keep private notes in your desk.", "私人笔记放在课桌里。", "私人的"),
    ("This is a private family photo.", "这是私人家庭照片。", "私人的"),
    ("Respect private spaces in class.", "尊重课上的私人空间。", "私人的"),
])
ex("wall", [
    ("Hang the map on the wall.", "把地图挂在墙上。", "墙壁"),
    ("Paint a rainbow on the wall.", "在墙上画彩虹。", "墙壁"),
    ("The wall keeps the wind out.", "墙壁挡住风。", "墙壁"),
])
ex("seat", [
    ("Please take a seat near me.", "请坐在我旁边的座位。", "座位"),
    ("My seat is by the window.", "我的座位靠窗。", "座位"),
    ("Save a seat for your friend.", "给朋友留个座位。", "座位"),
])
ex("position", [
    ("Stand in your spot position, please.", "请站在你的位置。", "位置，方位"),
    ("The sun changed position in sky.", "太阳在天空变了位置。", "位置，方位"),
    ("Mark the position of each tree.", "标出每棵树的位置。", "位置，方位"),
])

# --- batch 022 ---
ex("realize", [
    ("I realize I forgot my hat.", "我意识到我忘了帽子。", "认识到"),
    ("She realized how tall she grew.", "她认识到自己长高了。", "认识到"),
    ("We realize sharing feels good.", "我们认识到分享感觉很好。", "认识到"),
])
ex("especially", [
    ("I love berries, especially strawberries.", "我爱浆果，特别是草莓。", "特别"),
    ("Be quiet, especially during tests.", "要安静，考试时尤其如此。", "特别"),
    ("Grandma hugs especially tight today.", "奶奶今天抱得特别紧。", "特别"),
])
ex("machine", [
    ("The washing machine hums softly.", "洗衣机轻轻嗡嗡响。", "机械，机器"),
    ("This machine prints our tickets.", "这台机器打印我们的票。", "机械，机器"),
    ("Do not touch the hot machine.", "别碰发热的机器。", "机械，机器"),
])
ex("art", [
    ("We made art with colored paper.", "我们用彩纸做艺术。", "艺术"),
    ("The museum hall shows modern art.", "博物馆展厅展示现代艺术。", "艺术"),
    ("Art class starts after recess.", "课间休息后开始美术课。", "艺术"),
])
ex("pleasure", [
    ("It is a pleasure to help you.", "帮助你是一种快乐。", "快乐"),
    ("Reading gives me quiet pleasure.", "阅读给我安静的快乐。", "快乐"),
    ("We take pleasure in small walks.", "我们从小散步中获得快乐。", "快乐"),
])
ex("college", [
    ("My sister will start college soon.", "我姐姐很快要上大学。", "大学"),
    ("The college campus has big trees.", "大学校园里有大树。", "大学"),
    ("We visited a college science lab.", "我们参观了大学科学实验室。", "大学"),
])
ex("french", [
    ("We met a friendly French family.", "我们遇到友好的法国家庭。", "法国人"),
    ("A French baker sold warm bread.", "一位法国面包师卖热面包。", "法国人"),
    ("French songs played at the fair.", "集市上播放法国歌曲。", "法国人"),
])
ex("cry", [
    ("Do not cry over spilled milk.", "别为洒了的牛奶哭喊。", "叫喊"),
    ("Baby birds cry for their mum.", "雏鸟叫喊找妈妈。", "叫喊"),
    ("A loud cry came from upstairs.", "楼上传来一声叫喊。", "叫喊"),
])
ex("impossible", [
    ("Climbing that wall is impossible alone.", "独自爬那墙是不可能的。", "不可能的， 办不到的"),
    ("Nothing is impossible with teamwork.", "有团队合作没什么不可能。", "不可能的， 办不到的"),
    ("It seems impossible until you try.", "试过前似乎办不到。", "不可能的， 办不到的"),
])
ex("neither", [
    ("Neither cat wants a bath today.", "两只猫今天都不想洗澡。", "也不"),
    ("I like neither olives nor pickles.", "我既不喜欢橄榄也不喜欢腌菜。", "也不"),
    ("Neither answer looks correct to me.", "两个答案对我来说都不对。", "也不"),
])
ex("accept", [
    ("Please accept this thank-you card.", "请接受这张感谢卡。", "接受"),
    ("I accept your kind apology.", "我接受你真诚的道歉。", "接受"),
    ("Will you accept help with bags?", "你愿意接受帮忙拿包吗？", "接受"),
])
ex("besides", [
    ("Besides apples, we packed pears.", "除了苹果，我们还带了梨。", "此外"),
    ("Besides homework, I read comics.", "此外我还看了漫画。", "此外"),
    ("Besides rain, wind blew hard too.", "此外风也吹得很猛。", "此外"),
])
ex("queen", [
    ("The queen waved from the carriage.", "女王从马车里挥手。", "女王，王后"),
    ("A story queen wore a gold crown.", "故事里的王后戴金冠。", "女王，王后"),
    ("Bees have one queen in hive.", "蜂巢里有一只蜂后。", "女王，王后"),
])
ex("carry", [
    ("Can you carry the light bag?", "你能拿这个轻包吗？", "拿，扛"),
    ("Ants carry crumbs to their nest.", "蚂蚁把碎屑扛回巢。", "拿，扛"),
    ("Dad will carry the picnic basket.", "爸爸会扛野餐篮。", "拿，扛"),
])
ex("teach", [
    ("Teachers teach us to read.", "老师教我们阅读。", "教"),
    ("Grandpa will teach me chess.", "爷爷会教我下棋。", "教"),
    ("Big kids teach games at recess.", "大孩子在课间教游戏。", "教"),
])
ex("apartment", [
    ("We live in a small apartment.", "我们住在一间小公寓。", "公寓"),
    ("Their apartment has a sunny balcony.", "他们的公寓有阳光阳台。", "公寓"),
    ("Elevators help in tall apartments.", "高层公寓里有电梯帮忙。", "公寓"),
])
ex("upset", [
    ("She felt upset when plans changed.", "计划变了她心烦。", "心烦的， 苦恼的"),
    ("Talk if you feel upset, okay?", "心烦了要说出来，好吗？", "心烦的， 苦恼的"),
    ("A hug calmed the upset puppy.", "拥抱安抚了苦恼的小狗。", "心烦的， 苦恼的"),
])
ex("cute", [
    ("The kitten is so cute!", "这只小猫好可爱！", "可爱的"),
    ("What a cute drawing of ducks!", "多么可爱的鸭子画！", "可爱的"),
    ("Baby smiles look extra cute.", "婴儿的笑容特别可爱。", "可爱的"),
])
ex("professor", [
    ("The professor showed us star maps.", "教授给我们看星图。", "教授"),
    ("A kind professor answered our questions.", "一位和善的教授回答了问题。", "教授"),
    ("We met a professor at the museum.", "我们在博物馆遇见一位教授。", "教授"),
])
ex("joke", [
    ("Tom told a silly joke.", "汤姆讲了个傻笑话。", "玩笑，笑话"),
    ("Do not joke about safety rules.", "别拿安全规则开玩笑。", "玩笑，笑话"),
    ("Her joke made the bus giggles.", "她的笑话让公车上咯咯笑。", "玩笑，笑话"),
])
ex("huge", [
    ("The elephant is huge.", "大象非常大。", "巨大的"),
    ("We read about a huge whale.", "我们读到了一头巨大的鲸鱼。", "巨大的"),
    ("A huge rainbow crossed the sky.", "一道巨大的彩虹跨过天空。", "巨大的"),
])
ex("holy", [
    ("The quiet church is a holy place.", "安静的教堂是圣洁的地方。", "圣洁的"),
    ("Please walk softly in this holy room.", "请在这神圣的房间轻轻走路。", "神圣的"),
    ("Monks keep the books holy and clean.", "僧侣们让书籍保持圣洁干净。", "圣洁的"),
])
ex("store", [
    ("Dad works at a store.", "爸爸在一家商店工作。", "商店"),
    ("We store toys in bins.", "我们把玩具收进箱里。", "商店"),
    ("The store opens at ten.", "商店十点开门。", "商店"),
])
ex("lawyer", [
    ("My uncle is a lawyer.", "我叔叔是一名律师。", "律师"),
    ("A lawyer helps people understand laws.", "律师帮助人们理解法律。", "律师"),
    ("The lawyer read the papers carefully.", "律师仔细读了文件。", "律师"),
])
ex("doubt", [
    ("I have no doubt you can do it.", "我毫不怀疑你能做到。", "怀疑"),
    ("He answered without any doubt.", "他毫无怀疑地回答。", "怀疑"),
    ("A little doubt made her think again.", "一点怀疑让她又想了想。", "怀疑"),
])
ex("continue", [
    ("Please continue reading the story.", "请继续读故事。", "继续"),
    ("We will continue the game after lunch.", "午饭后我们会继续游戏。", "继续"),
    ("The path continues through the forest.", "小路延续穿过森林。", "延续"),
])
ex("appreciate", [
    ("I appreciate your kind help.", "我很感谢你的帮助。", "欣赏"),
    ("We appreciate the beautiful music.", "我们欣赏美妙的音乐。", "欣赏"),
    ("Teachers appreciate neat homework.", "老师欣赏整洁的作业。", "欣赏"),
])
ex("shop", [
    ("Mum will shop for fruit today.", "妈妈今天要去买水果。", "购物"),
    ("We shop together on Saturday.", "我们周六一起购物。", "购物"),
    ("Let's shop for a birthday gift.", "我们去买生日礼物吧。", "购物"),
])
ex("village", [
    ("My grandparents live in a small village.", "祖父母住在一个小村庄。", "村庄"),
    ("The village has a pretty pond.", "村里有一个漂亮的池塘。", "村庄"),
    ("Kids play safely in the village square.", "孩子们在村广场上安全地玩。", "村庄"),
])
ex("quit", [
    ("Please do not quit when it gets hard.", "难的时候请不要放弃离开。", "离开"),
    ("He quit the noisy game and rested.", "他离开了吵闹的游戏去休息。", "离开"),
    ("We quit the path and went home.", "我们离开小路回了家。", "离开"),
])
ex("field", [
    ("Farmers grow wheat in the field.", "农民在田里种小麦。", "领域"),
    ("Soccer players run across the green field.", "球员在绿茵场上奔跑。", "领域"),
    ("She works in the field of science.", "她在科学领域工作。", "领域"),
])
ex("decision", [
    ("It was a hard decision for me.", "这对我来说是个艰难的决定。", "决定"),
    ("We made a decision to share toys.", "我们决定分享玩具。", "决定"),
    ("With a brave decision, she tried again.", "凭着决心，她又试了一次。", "决心"),
])
ex("south", [
    ("Birds fly south in autumn.", "秋天鸟儿飞向南方。", "南方"),
    ("Our town is in the south of the country.", "我们的城镇在这个国家的南部。", "南边"),
    ("The map shows south at the bottom.", "地图下方标着南方。", "南方"),
])
ex("slow", [
    ("The turtle is slow but steady.", "乌龟慢但稳。", "慢的"),
    ("Please speak slow and clear.", "请慢慢清楚地说。", "慢的"),
    ("Traffic was slow on the rainy road.", "雨天王路很慢。", "慢的"),
])
ex("laughter", [
    ("Laughter filled the classroom.", "笑声充满了教室。", "笑"),
    ("We heard laughter from the playground.", "我们听到操场上的笑声。", "笑"),
    ("Her joke brought happy laughter.", "她的笑话带来了开心的笑。", "笑"),
])
ex("island", [
    ("We took a boat to the island.", "我们乘船去了那座岛。", "岛"),
    ("Palm trees grow on the island.", "岛上有棕榈树。", "岛"),
    ("The island looks tiny on the map.", "岛在地图上看起来很小。", "岛"),
])
ex("beginning", [
    ("This is the beginning of our trip.", "这是我们旅行的开始。", "开始"),
    ("At the beginning, read the title.", "一开始，先读标题。", "开始"),
    ("A rainbow marked the beginning of spring.", "彩虹标志着春天的开始。", "开始"),
])
ex("cash", [
    ("Dad paid with cash at the market.", "爸爸在市场用现金付款。", "现款，现金"),
    ("Keep your cash in a safe wallet.", "把现金放在安全的钱包里。", "现款，现金"),
    ("The shop gives change for cash.", "商店会给现金找零。", "现款，现金"),
])
ex("hundred", [
    ("There are a hundred stars in the chart.", "图上有百颗星星。", "一百"),
    ("A hundred ducks crossed the pond.", "一百只鸭子穿过池塘。", "一百"),
    ("We counted to a hundred together.", "我们一起数到了一百。", "一百"),
])
ex("whose", [
    ("Whose backpack is on the chair?", "椅子上的书包是谁的？", "谁的"),
    ("Whose turn is it to read?", "轮到谁读了？", "谁的"),
    ("Whose pencil did you borrow?", "你借的是谁的铅笔？", "谁的"),
])

# --- batch 023 ---
ex("difference", [
    ("What is the difference between cats and dogs?", "猫和狗有什么不同？", "差异"),
    ("Small changes make a big difference.", "小变化会带来大不同。", "差异"),
    ("Can you spot the difference in the pictures?", "你能找出两图的不同吗？", "差异"),
])
ex("plane", [
    ("The plane flew above the clouds.", "飞机在云层上方飞行。", "飞机"),
    ("We waited for our plane at the gate.", "我们在登机口等飞机。", "飞机"),
    ("A paper plane glided across the room.", "纸飞机滑过房间。", "飞机"),
])
ex("push", [
    ("Push the door gently, please.", "请轻轻推门。", "推动"),
    ("Give the swing a little push.", "给秋千轻轻推一下。", "推动"),
    ("Teamwork can push our project forward.", "团队合作能推动我们的项目前进。", "增加"),
])
ex("north", [
    ("Compass needles point north.", "指南针指向北方。", "北，北方"),
    ("Cold winds blow from north.", "冷风从北边吹来。", "北，北方"),
    ("North is up on the map.", "地图上北边在上。", "北，北方"),
])
ex("madam", [
    ("Good morning, madam.", "早上好，夫人。", "夫人"),
    ("The shopkeeper said, \"Can I help you, madam?\"", "店员说：“夫人，需要帮忙吗？”", "夫人"),
    ("Excuse me, madam, you dropped this.", "打扰一下夫人，您掉了这个。", "夫人"),
])
ex("gift", [
    ("She gave me a birthday gift.", "她给了我一份生日礼物。", "礼物"),
    ("Wrap the gift with blue paper.", "用蓝纸包装礼物。", "礼物"),
    ("Thank you for the kind gift.", "谢谢这份贴心的礼物。", "礼物"),
])
ex("truck", [
    ("A red truck carried the boxes.", "一辆红色卡车运着箱子。", "卡车"),
    ("The truck stopped at the crossing.", "卡车在路口停下。", "卡车"),
    ("We waved at the friendly truck driver.", "我们向友好的卡车司机挥手。", "卡车"),
])
ex("board", [
    ("Write the date on the board.", "在黑板上写下日期。", "董事会"),
    ("Our class board shows star students.", "班级公告板展示明星学生。", "董事会"),
    ("Leaders meet around the board table.", "领导们在会议桌旁开会。", "董事会"),
])
ex("magic", [
    ("The magician showed us magic tricks.", "魔术师给我们表演魔术。", "巫术"),
    ("Sparkles looked like magic in the story.", "故事里闪光像魔法一样。", "巫术"),
    ("Books can feel like magic when you read.", "读书时书籍像有魔法一样。", "巫术"),
])
ex("support", [
    ("Poles support the tent in wind.", "风中有杆子支撑帐篷。", "支撑"),
    ("Friends support each other at school.", "朋友在学校互相扶持。", "扶持"),
    ("We support our team with cheers.", "我们用欢呼拥护队伍。", "拥护"),
])
ex("partner", [
    ("Choose a partner for the dance.", "选一位搭档一起跳舞。", "做…的搭档"),
    ("My partner and I built the tower.", "我和搭档搭了塔。", "做…的搭档"),
    ("Good partners listen to each other.", "好搭档会互相倾听。", "做…的搭档"),
])
ex("reach", [
    ("Can you reach the top shelf?", "你能够到顶层架子吗？", "达到"),
    ("We reach the park before noon.", "我们在中午前到达公园。", "达到"),
    ("Stretch to reach the apple.", "伸伸手够苹果。", "达到"),
])
ex("immediately", [
    ("Come inside immediately when it rains.", "下雨时立刻进来。", "立即，立刻"),
    ("She immediately said sorry.", "她立刻说了对不起。", "立即，立刻"),
    ("Call for help immediately if you are lost.", "迷路了要马上求助。", "立即，立刻"),
])
ex("thousand", [
    ("A thousand lights lit the festival.", "一千盏灯点亮了节日。", "一千"),
    ("We read about a thousand years ago.", "我们读到一千年前的事。", "一千"),
    ("Almost a thousand birds flew overhead.", "将近一千只鸟从头顶飞过。", "一千"),
])
ex("experience", [
    ("Camp was a fun new experience.", "露营是一次有趣的新经历。", "经验"),
    ("She shared her travel experience.", "她分享了旅行经验。", "经验"),
    ("Every game gives you more experience.", "每个游戏都会让你更有经验。", "经验"),
])
ex("cheers", [
    ("Cheers rang out after the goal.", "进球后响起欢呼感谢。", "感谢"),
    ("Three cheers for the helpers!", "为帮手们欢呼三声！", "感谢"),
    ("We shouted cheers for our friends.", "我们为朋友大声加油。", "感谢"),
])
ex("victim", [
    ("The story hero helped the victim stand up.", "故事里的英雄扶起受伤的人。", "受害人"),
    ("No one should laugh at a victim.", "不该嘲笑受害人。", "受害人"),
    ("Kind neighbors helped the victim feel safe.", "友善的邻居让受害人感到安全。", "受害人"),
])
ex("upon", [
    ("Once upon a time, a fox ran fast.", "从前，有只狐狸跑得很快。", "在…之上"),
    ("Birds landed upon the roof.", "鸟儿落在屋顶上。", "在…之上"),
    ("Place the book upon the desk.", "把书放在书桌上面。", "在…之上"),
])
ex("computer", [
    ("We type homework on the computer.", "我们在电脑上写作业。", "计算机"),
    ("The computer screen shows a map.", "电脑屏幕显示地图。", "计算机"),
    ("Save your drawing on the computer.", "把画保存在电脑上。", "计算机"),
])
ex("planet", [
    ("Earth is our home planet.", "地球是我们的家园行星。", "行星"),
    ("We learned names of each planet.", "我们学了各行星的名字。", "行星"),
    ("Mars is a red planet in books.", "书里火星是颗红色行星。", "行星"),
])
ex("bus", [
    ("We ride the bus to school.", "我们坐公共汽车上学。", "公共汽车"),
    ("The yellow bus waits at the corner.", "黄色公交在拐角等候。", "公共汽车"),
    ("Please line up for the bus.", "请排队上公交。", "公共汽车"),
])
ex("dirty", [
    ("Muddy boots got dirty.", "泥靴子弄脏了。", "肮脏的"),
    ("Wash dirty hands with soap.", "用肥皂洗脏手。", "肮脏的"),
    ("The dirty puddle splashed us.", "脏水坑溅了我们一身。", "肮脏的"),
])
ex("search", [
    ("We search for shells on the beach.", "我们在海滩搜寻贝壳。", "搜寻"),
    ("Dogs search with their noses.", "狗用鼻子搜寻。", "搜寻"),
    ("Help me search for my lost hat.", "帮我找丢掉的帽子。", "搜寻"),
])
ex("arrest", [
    ("Police arrest thieves in the story.", "故事里警察逮捕小偷。", "逮捕"),
    ("The hero helped arrest the bad fox.", "英雄帮忙抓住了坏狐狸。", "逮捕"),
    ("Officers arrest rule breakers in games.", "游戏中警官抓住犯规者。", "逮捕"),
])
ex("usually", [
    ("We usually walk to school.", "我们通常走路上学。", "通常地"),
    ("Bears usually sleep in winter.", "熊通常冬天睡觉。", "通常地"),
    ("It usually rains in April here.", "这里通常四月下雨。", "通常地"),
])
ex("rid", [
    ("We rid the desk of old papers.", "我们清理桌上的旧纸。", "使摆脱"),
    ("Soap helps rid germs from hands.", "肥皂帮助摆脱手上的细菌。", "使摆脱"),
    ("Wind rid the sky of dark clouds.", "风驱散了乌云。", "使摆脱"),
])
ex("knock", [
    ("Knock on the door before you enter.", "进来前先敲门。", "敲"),
    ("I heard a knock at midnight in the tale.", "故事里午夜有敲门声。", "敲"),
    ("Give a gentle knock with your knuckles.", "用指关节轻轻敲一下。", "敲"),
])
ex("owe", [
    ("I owe you a thank-you note.", "我欠你一张感谢卡。", "欠"),
    ("We owe the library two books.", "我们欠图书馆两本书。", "欠"),
    ("Do not owe more than you can return.", "别借超过能还的东西。", "欠"),
])
ex("grow", [
    ("Seeds grow into tall plants.", "种子长成高植物。", "发展"),
    ("Children grow taller every year.", "孩子每年都长高。", "发展"),
    ("Our town will grow with the new park.", "新公园会让城镇发展。", "发展"),
])
ex("worst", [
    ("That was the worst storm this year.", "那是今年最糟的暴风雨。", "adv&"),
    ("He felt worst when he lost the map.", "丢地图时他感觉最糟。", "adv&"),
    ("Pick the worst apple for the pie joke.", "把最差的苹果挑去做派玩笑。", "adv&"),
])
ex("aunt", [
    ("My aunt sends funny postcards.", "阿姨寄来有趣的明信片。", "阿姨"),
    ("We baked cookies with Aunt May.", "我们和梅阿姨烤饼干。", "阿姨"),
    ("Aunt Li reads stories at bedtime.", "李阿姨睡前读故事。", "阿姨"),
])
ex("patient", [
    ("Be patient while the paint dries.", "等油漆干时要耐心。", "有耐心的，能容忍的"),
    ("The patient nurse waited calmly.", "有耐心的护士平静等待。", "有耐心的，能容忍的"),
    ("A patient teacher explains again.", "有耐心的老师会再讲一遍。", "有耐心的，能容忍的"),
])
ex("fat", [
    ("The fat cat sleeps on the sofa.", "胖猫睡在沙发上。", "胖的"),
    ("Too much candy can make us fat.", "太多糖会让我们变胖。", "胖的"),
    ("Bears store fat before winter.", "熊过冬前储存脂肪。", "胖的"),
])
ex("final", [
    ("This is the final page of the book.", "这是书的最后一页。", "最终的"),
    ("The final bell rings at three.", "最后的铃三点响。", "最终的"),
    ("We took a final bow on stage.", "我们在舞台上最后鞠了一躬。", "最终的"),
])
ex("summer", [
    ("We swim a lot in summer.", "夏天我们常游泳。", "夏天"),
    ("Summer nights are warm and bright.", "夏夜温暖明亮。", "夏天"),
    ("Our summer camp starts in July.", "夏令营七月开始。", "夏天"),
])
ex("escape", [
    ("The rabbit escaped from the garden fence.", "兔子从花园围栏逃脱。", "逃脱"),
    ("Open the window to let air escape.", "开窗让空气逃走。", "逃走"),
    ("Heroes help friends escape danger in tales.", "故事里英雄帮朋友逃离危险。", "逃脱"),
])
ex("everywhere", [
    ("Flowers are everywhere in spring.", "春天处处是花。", "处处"),
    ("We looked everywhere for the key.", "我们到处找钥匙。", "处处"),
    ("Smiles were everywhere at the party.", "派对上处处是笑容。", "处处"),
])
ex("address", [
    ("The mayor gave a short address.", "市长做了简短演说。", "演说"),
    ("Students wrote an address for the assembly.", "学生为集会写了演说稿。", "演说"),
    ("Her address thanked the volunteers.", "她的演说感谢志愿者。", "演说"),
])
ex("match", [
    ("Socks should match each other.", "袜子要成双配对。", "使比赛"),
    ("We lit a safe match.", "我们划了一根安全火柴。", "使比赛"),
    ("Your shirt matches your hat.", "你的衬衫和帽子很配。", "使比赛"),
])
ex("grand", [
    ("We stayed in a grand old hotel.", "我们住在宏伟的老酒店。", "宏伟的"),
    ("The grand hall had tall windows.", "大厅有高大的窗户。", "宏伟的"),
    ("Fireworks made a grand ending.", "烟花做了盛大的结尾。", "宏伟的"),
])

def main() -> int:
    for n in range(16, 24):
        pending = json.loads((ROOT / f"pending_{n:03d}.json").read_text(encoding="utf-8"))
        out = {}
        for item in pending:
            w = item["word"].lower()
            if w not in EXTRA:
                raise SystemExit(f"missing examples for {w}")
            out[w] = {"examples": EXTRA[w][:6]}
        path = ROOT / f"done_{n:03d}.json"
        path.write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(path.name, len(out))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
