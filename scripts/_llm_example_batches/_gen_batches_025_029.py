#!/usr/bin/env python3
"""One-off generator for done_025..029 from embedded example tables."""
from __future__ import annotations

import json
import re
from pathlib import Path

BATCH_DIR = Path(__file__).resolve().parent

# fmt: off
EX: dict[str, list[dict[str, str]]] = {}

def _add(word: str, *rows: tuple[str, str, str]) -> None:
    EX[word.lower()] = [{"en": e, "cn": c, "sense": s} for e, c, s in rows]

# --- batch 025 ---
_add("treasure",
     ("We found a small treasure in the attic.", "我们在阁楼里发现了一小笔财宝。", "财富，财产"),
     ("The map leads to hidden treasure.", "地图指向隐藏的财宝。", "财富，财产"),
     ("Health is a treasure we should keep.", "健康是我们该守住的财富。", "财富，财产"),
)
_add("rescue",
     ("The lifeguard came to the rescue.", "救生员赶来营救。", "营救"),
     ("Firefighters made a brave rescue.", "消防员进行了一次勇敢的营救。", "营救"),
     ("The dog rescue saved three puppies.", "这次营救救了三只小狗。", "营救"),
)
_add("result",
     ("The result of the race made us cheer.", "比赛结果让我们欢呼。", "结果"),
     ("Wait for the test result tomorrow.", "等明天测验结果。", "结果"),
     ("Hard work brought a good result.", "努力带来了好结果。", "结果"),
)
_add("suffering",
     ("The story shows people helping end suffering.", "故事讲人们如何帮助结束苦难。", "受难"),
     ("Kind words can ease someone's suffering.", "善意的话能减轻别人的痛苦。", "受难"),
     ("We donate food to reduce suffering.", "我们捐食物来减少困苦。", "受难"),
)
_add("text",
     ("Read the text on page ten.", "读第十页上的文本。", "文本"),
     ("I sent a short text to Mum.", "我给妈妈发了一条短信。", "文本"),
     ("Highlight the key text in yellow.", "用黄色标出重点文本。", "文本"),
)
_add("remove",
     ("Please remove your muddy shoes.", "请脱掉你的泥鞋。", "移动，迁移"),
     ("Remove the sticker from the book.", "把贴纸从书上撕下来。", "移动，迁移"),
     ("Workers will remove the old sign.", "工人会移走旧牌子。", "移动，迁移"),
)
_add("performance",
     ("The school performance starts at six.", "学校演出六点开始。", "性能"),
     ("Her piano performance was wonderful.", "她的钢琴表演很棒。", "性能"),
     ("The car's performance is smooth on hills.", "这辆车在山上性能很顺。", "性能"),
)
_add("rate",
     ("The heart rate slowed after rest.", "休息后心率慢下来。", "比率，率"),
     ("Check the success rate on the chart.", "看图表上的成功率。", "比率，率"),
     ("Rain fell at a steady rate.", "雨以稳定的速率落下。", "比率，率"),
)
_add("deeply",
     ("I deeply thank you for helping.", "我深深感谢你帮忙。", "深刻地"),
     ("She breathed deeply before the race.", "比赛前她深深地吸气。", "深刻地"),
     ("We deeply care about our friends.", "我们非常在乎朋友。", "深刻地"),
)
_add("scream",
     ("A loud scream came from the roller coaster.", "过山车传来一声尖叫。", "尖叫"),
     ("Do not scream inside the library.", "别在图书馆里尖叫。", "尖叫"),
     ("Her happy scream filled the playground.", "她开心的尖叫声传遍操场。", "尖叫"),
)
_add("desert",
     ("Camels walk across the hot desert.", "骆驼走过炎热的沙漠。", "遗弃"),
     ("We saw stars in the quiet desert.", "我们在寂静的沙漠里看星星。", "遗弃"),
     ("Plants bloom after desert rain.", "沙漠雨后植物会开花。", "遗弃"),
)
_add("vehicle",
     ("The red vehicle stopped at the light.", "红色车辆在红灯前停下。", "车辆"),
     ("Each vehicle must park in a line.", "每辆车都要排成一队停好。", "车辆"),
     ("Our vehicle crossed the bridge safely.", "我们的车安全过了桥。", "车辆"),
)
_add("illegal",
     ("It is illegal to cross on a red light.", "红灯过马路是违法的。", "非法的"),
     ("The sign warns about illegal parking.", "牌子警告非法停车。", "非法的"),
     ("Tell an adult if you see illegal graffiti.", "看见非法涂鸦要告诉大人。", "非法的"),
)
_add("unbelievable",
     ("Your magic trick was unbelievable!", "你的魔术太难以置信了！", "难以置信的"),
     ("The view from the hill is unbelievable.", "山上的景色妙不可言。", "难以置信的"),
     ("She made an unbelievable catch in netball.", "她在无挡板篮球里接了个不可思议的球。", "难以置信的"),
)
_add("zero",
     ("The score stayed at zero for a while.", "比分一度停在零。", "零点，零度 num. 零"),
     ("Water freezes at zero degrees.", "水在零度结冰。", "零点，零度 num. 零"),
     ("I wrote a zero on the blank line.", "我在空行上写了个零。", "零点，零度 num. 零"),
)
_add("curious",
     ("The curious kitten peeked in the box.", "好奇的小猫往盒子里看。", "好奇的，有求知欲的"),
     ("I am curious about how bees dance.", "我好奇蜜蜂怎么跳舞。", "好奇的，有求知欲的"),
     ("Curious students asked many questions.", "有求知欲的学生问了很多问题。", "好奇的，有求知欲的"),
)
_add("candy",
     ("She shared her candy with a friend.", "她把糖果分给朋友。", "糖果"),
     ("Too much candy can hurt your teeth.", "糖果太多会伤牙。", "糖果"),
     ("We made candy apples for the fair.", "我们为集市做了糖苹果。", "糖果"),
)
_add("bone",
     ("The dog buried a bone in the yard.", "狗在院子里埋了根骨头。", "骨"),
     ("Fish have a tiny ear bone inside.", "鱼体内有一小块耳骨。", "骨"),
     ("The museum showed a dinosaur bone.", "博物馆展出了一块恐龙骨。", "骨"),
)
_add("edge",
     ("Stand back from the pool edge.", "离泳池边远一点。", "边缘"),
     ("The cup sat on the table edge.", "杯子放在桌边。", "边缘"),
     ("We walked along the cliff edge carefully.", "我们小心沿着崖边行走。", "边缘"),
)
_add("load",
     ("Help me load the bags into the car.", "帮我把包装进车里。", "负载"),
     ("The truck carried a heavy load.", "卡车装着很重的货物。", "负荷"),
     ("One load of laundry is almost done.", "一批要洗的衣服快洗好了。", "负荷"),
)
_add("boom",
     ("We heard a boom during the fireworks.", "烟花时我们听到一声轰响。", "使兴旺"),
     ("Business began to boom after the fair.", "集市过后生意开始兴旺。", "使兴旺"),
     ("A loud boom echoed in the valley.", "山谷里回荡一声巨响。", "使兴旺"),
)
_add("former",
     ("The former captain now coaches kids.", "前任队长现在教小朋友。", "从前的，前者的"),
     ("This is our former classroom.", "这是我们以前的教室。", "从前的，前者的"),
     ("The former park is now a garden.", "原来的公园现在是花园。", "从前的，前者的"),
)
_add("holiday",
     ("We visit Grandma on every holiday.", "每个节日我们都去看奶奶。", "节日"),
     ("School closes for the spring holiday.", "学校春假放假。", "节日"),
     ("They lit lanterns for the holiday.", "他们为节日点了灯笼。", "节日"),
)
_add("arrive",
     ("Our bus will arrive at nine.", "我们的巴士九点到达。", "到达"),
     ("Did the package arrive today?", "包裹今天到了吗？", "到达"),
     ("Guests arrive with flowers and smiles.", "客人带着花和笑容到达。", "到达"),
)
_add("tip",
     ("Leave a kind tip for good service.", "服务好可以留点小费。", "给小费"),
     ("The tip of the pencil broke.", "铅笔尖断了。", "给小费"),
     ("Here is a tip: read the sign first.", "小贴士：先看标志。", "给小费"),
)
_add("fail",
     ("I fail when I give up too soon.", "太早放弃就会失败。", "失败，不及格"),
     ("He did not fail the spelling test.", "拼写测验他没有不及格。", "失败，不及格"),
     ("Study so you will not fail the quiz.", "复习好就不会测验不及格。", "失败，不及格"),
)
_add("bride",
     ("The bride wore a white dress.", "新娘穿着白礼服。", "新娘"),
     ("Everyone smiled at the happy bride.", "大家都对幸福的新娘微笑。", "新娘"),
     ("The bride tossed flowers to her friends.", "新娘把花抛给朋友们。", "新娘"),
)
_add("penny",
     ("I found a shiny penny on the path.", "我在小路上捡到一枚便士。", "便士， 分"),
     ("A penny saved can buy a sticker.", "省下的零钱能买贴纸。", "便士， 分"),
     ("He gave each kid a penny for the jar.", "他给每个孩子一分钱放进罐子。", "便士， 分"),
)
_add("friendship",
     ("Our friendship grew on the camping trip.", "露营时我们的友谊加深了。", "友谊"),
     ("Kindness keeps friendship strong.", "友善让友谊牢固。", "友谊"),
     ("They wrote a song about friendship.", "他们写了一首关于友谊的歌。", "友谊"),
)
_add("desperate",
     ("The thirsty hikers were desperate for water.", "口渴的徒步者急需要水。", "不顾一切的"),
     ("She made a desperate call for help.", "她急切地打电话求助。", "不顾一切的"),
     ("Do not make desperate choices; ask an adult.", "别做鲁莽决定，问大人。", "不顾一切的"),
)
_add("refuse",
     ("I refuse to litter in the park.", "我拒绝在公园乱扔垃圾。", "垃圾"),
     ("Please refuse extra plastic bags.", "请拒绝多余的塑料袋。", "垃圾"),
     ("Bins hold refuse from the kitchen.", "垃圾桶装着厨余垃圾。", "垃圾"),
)
_add("solve",
     ("Let's solve this puzzle together.", "我们一起解这个谜题。", "解决， 处理"),
     ("She can solve hard math problems.", "她能解难题。", "解决， 处理"),
     ("We solve problems by talking calmly.", "我们冷静交谈来处理问题。", "解决， 处理"),
)
_add("theme",
     ("The party theme is outer space.", "派对主题是外太空。", "主题， 题目"),
     ("Our art theme is friendly animals.", "美术课题目是友善的动物。", "主题， 题目"),
     ("Pick a theme for your story book.", "给你的故事书选一个题目。", "主题， 题目"),
)
_add("loving",
     ("Her loving hug made me feel safe.", "她充满爱的拥抱让我安心。", "爱的"),
     ("The loving family cooked soup together.", "这有爱的一家人一起煮汤。", "爱的"),
     ("A loving note was tucked in my lunch.", "午餐里塞了张充满爱的小纸条。", "爱的"),
)
_add("properly",
     ("Wash your hands properly before eating.", "吃饭前好好洗手。", "适当地"),
     ("Stack the books properly on the shelf.", "把书好好摆在书架上。", "适当地"),
     ("Tie your shoes properly so you won't trip.", "把鞋带系好以免绊倒。", "适当地"),
)
_add("surface",
     ("Ice covered the pond surface.", "冰盖住了池面。", "表面"),
     ("Clean the table surface after craft time.", "手工后擦干净桌面。", "表面"),
     ("Smooth stones lay on the river surface.", "光滑的石头漂在水面上。", "表面"),
)
_add("false",
     ("That rumor is false; ask the teacher.", "那个传闻是假的，去问老师。", "错误的"),
     ("A false alarm made us laugh later.", "一次误报后来让我们笑了。", "错误的"),
     ("Tell the truth, not a false story.", "要说真话，别编假话。", "错误的"),
)
_add("cast",
     ("Fishermen cast their lines at dawn.", "渔夫黎明时抛下鱼线。", "投，抛"),
     ("She cast a shadow on the wall.", "她在墙上投下影子。", "投，抛"),
     ("We cast votes for class president.", "我们投票选班长。", "投，抛"),
)
_add("junior",
     ("The junior team played their best game.", "少年队打出了最好一场。", "年少的"),
     ("My junior buddy showed me the library.", "低年级小伙伴带我参观图书馆。", "年少的"),
     ("Junior campers learned to build a tent.", "小营员学会了搭帐篷。", "年少的"),
)
_add("silent",
     ("The forest was silent at sunrise.", "日出时森林一片寂静。", "沉默的"),
     ("We kept silent during the museum tour.", "参观博物馆时我们保持安静。", "沉默的"),
     ("A silent moment passed before the song.", "唱歌前安静了一小会儿。", "沉默的"),
)
_add("germany",
     ("Germany is famous for fairytale castles.", "德国以童话城堡闻名。", "德国"),
     ("We marked Germany on our world map.", "我们在世界地图上标出德国。", "德国"),
     ("My pen pal lives in Germany.", "我的笔友住在德国。", "德国"),
)
_add("africa",
     ("Africa has wide grasslands and elephants.", "非洲有广阔草原和大象。", "非洲"),
     ("We learned songs from Africa in music class.", "音乐课我们学了非洲的歌。", "非洲"),
     ("The globe shows Africa south of Europe.", "地球仪上非洲在欧洲南边。", "非洲"),
)
_add("intelligence",
     ("Birds show intelligence when they use tools.", "鸟类会用工具，很有智力。", "智力"),
     ("Practice builds intelligence over time.", "练习会慢慢提高智力。", "智力"),
     ("Curiosity is part of intelligence.", "好奇心是智力的一部分。", "智力"),
)
_add("borrow",
     ("May I borrow your ruler?", "可以借你的尺子吗？", "借"),
     ("Libraries let you borrow books for free.", "图书馆可以免费借书。", "借"),
     ("Return what you borrow on time.", "借的东西要按时还。", "借"),
)
_add("popular",
     ("This game is popular at recess.", "这个游戏课间很流行。", "流行的，通俗的"),
     ("Pizza is a popular lunch choice.", "披萨是受欢迎的午餐。", "流行的，通俗的"),
     ("The popular song made everyone clap.", "这首通俗的歌让大家拍手。", "流行的，通俗的"),
)
_add("warn",
     ("Signs warn us about wet floors.", "标志提醒地面湿滑。", "警告，提醒"),
     ("Teachers warn students to walk, not run.", "老师警告学生别跑。", "警告，提醒"),
     ("I warn you: the soup is hot.", "提醒你：汤很烫。", "警告，提醒"),
)
_add("dust",
     ("Dust the shelf with a soft cloth.", "用软布掸去架子上的灰尘。", "灰尘"),
     ("Sunlight showed dust in the air.", "阳光照见空气中的灰尘。", "灰尘"),
     ("We vacuum dust under the bed.", "我们吸床底下的灰。", "灰尘"),
)
_add("stranger",
     ("Do not follow a stranger away from school.", "别跟陌生人离开学校。", "陌生人"),
     ("Tell an adult if a stranger asks for help.", "陌生人求助要告诉大人。", "陌生人"),
     ("The friendly stranger returned my lost hat.", "好心的陌生人还了我丢的帽子。", "陌生人"),
)
_add("tear",
     ("Be careful not to tear the paper.", "小心别把纸撕开。", "扯破， 撕开"),
     ("A tear rolled down her cheek.", "一滴眼泪滑过她的脸颊。", "扯破， 撕开"),
     ("Wind can tear the kite string loose.", "风会把风筝线扯松。", "扯破， 撕开"),
)
_add("internet",
     ("We use the internet for homework research.", "我们用互联网查作业资料。", "互联网"),
     ("The internet helps us video-call Grandma.", "互联网帮我们和奶奶视频。", "互联网"),
     ("Stay safe on the internet; ask a grown-up.", "上网要安全，问大人。", "互联网"),
)
_add("therefore",
     ("It rained; therefore we stayed indoors.", "下雨了，因此我们待在室内。", "因此， 所以"),
     ("She studied hard and therefore passed.", "她努力复习，所以通过了。", "因此， 所以"),
     ("The path is icy; therefore walk slowly.", "路结冰了，所以要慢走。", "因此， 所以"),
)
_add("technology",
     ("New technology helps farmers grow food.", "新技术帮助农民种粮食。", "技术"),
     ("We learned how technology powers robots.", "我们学了技术如何让机器人动起来。", "技术"),
     ("Simple technology like wheels moves carts.", "像轮子这样的简单技术推动小车。", "技术"),
)
_add("toast",
     ("I like toast with a little honey.", "我喜欢涂点蜂蜜的烤面包。", "烘， 烤"),
     ("Mum will toast the bread for breakfast.", "妈妈早餐会烤面包。", "烘， 烤"),
     ("The campfire can toast marshmallows.", "营火可以烤棉花糖。", "烘， 烤"),
)
_add("wise",
     ("It is wise to wear a helmet.", "戴头盔是明智的。", "明智的"),
     ("Grandpa gave wise advice about sharing.", "爷爷给了关于分享的明智建议。", "明智的"),
     ("A wise owl watched from the tree.", "聪明的猫头鹰在树上看着。", "明智的"),
)
_add("april",
     ("April showers bring May flowers.", "四月雨带来五月花。", "四月"),
     ("My birthday is in April.", "我的生日在四月。", "四月"),
     ("We plant seeds every April.", "我们每年四月播种。", "四月"),
)
_add("wolf",
     ("The wolf in the story learned to share.", "故事里的狼学会了分享。", "狼"),
     ("A wolf howls to talk to its pack.", "狼嗥叫和同伴交流。", "狼"),
     ("We drew a wolf at art class.", "美术课我们画了一只狼。", "狼"),
)
_add("precious",
     ("Time with you is precious.", "和你在一起的时光很宝贵。", "宝贵的"),
     ("She keeps a precious shell from the beach.", "她留着海滩捡的宝贝贝壳。", "宝贵的"),
     ("Water is precious in dry places.", "干旱地方水很珍贵。", "宝贵的"),
)
_add("coast",
     ("We built sand castles on the coast.", "我们在海岸边堆沙堡。", "滑行"),
     ("Boats rest near the rocky coast.", "船停在岩石海岸附近。", "滑行"),
     ("Seagulls fly along the coast.", "海鸥沿着海岸飞。", "滑行"),
)
_add("material",
     ("Cotton is a soft material for shirts.", "棉是柔软的衣料。", "物质的， 实际的"),
     ("Choose recycled material for crafts.", "手工选再生材料。", "物质的， 实际的"),
     ("The bridge needs strong material.", "桥需要结实的材料。", "物质的， 实际的"),
)
_add("uniform",
     ("Students wear a blue school uniform.", "学生穿蓝色校服。", "相同的， 一致的"),
     ("His uniform has a neat badge.", "他的制服上有整洁的徽章。", "相同的， 一致的"),
     ("Teams look uniform in matching shirts.", "队穿同款衬衫看起来很统一。", "相同的， 一致的"),
)

# --- batch 026 ---
_add("exchange",
     ("We exchange books at the library swap.", "我们在图书馆换书。", "调换"),
     ("Can we exchange seats so you can see?", "能换座位让你看见吗？", "调换"),
     ("They exchange gifts on the holiday.", "节日里他们互赠礼物。", "调换"),
)
_add("convince",
     ("She tried to convince me to try squash.", "她劝我尝尝南瓜。", "说服"),
     ("Facts can convince people to recycle.", "事实能说服人们回收。", "说服"),
     ("I cannot convince the cat to bathe.", "我说服不了猫洗澡。", "说服"),
)
_add("beast",
     ("The story beast became a gentle friend.", "故事里的野兽成了温柔的朋友。", "野兽"),
     ("A furry beast slept in the cave tale.", "童话里毛茸茸的野兽睡在洞穴。", "野兽"),
     ("Paint a beast with kind eyes.", "画一只眼神友善的野兽。", "野兽"),
)
_add("drag",
     ("Do not drag your feet on the floor.", "别在地上拖着脚走。", "拖累"),
     ("We drag the sled up the small hill.", "我们把雪橇拖上小坡。", "拖累"),
     ("Heavy bags drag on your shoulders.", "重包会拖慢你的肩膀。", "拖累"),
)
_add("cab",
     ("The taxi cab stopped at our door.", "出租车在我们门口停下。", "驾驶室"),
     ("The farmer sat in the tractor cab.", "农夫坐在拖拉机驾驶室里。", "驾驶室"),
     ("A yellow cab crossed the bridge.", "一辆黄色出租车过了桥。", "驾驶室"),
)
_add("ordinary",
     ("It was an ordinary Tuesday until the parade.", "本是普通周二，直到游行开始。", "普通的"),
     ("Ordinary rocks can hold amazing fossils.", "普通石头里可能有化石。", "普通的"),
     ("Even ordinary days can feel special.", "普通日子也可以很特别。", "普通的"),
)
_add("successful",
     ("The bake sale was successful and fun.", "烘焙义卖很成功也很有趣。", "成功的"),
     ("She felt successful after learning to swim.", "学会游泳后她很有成就感。", "成功的"),
     ("Teamwork makes projects successful.", "团队合作让项目成功。", "成功的"),
)
_add("japan",
     ("Japan is an island nation in Asia.", "日本是亚洲的岛国。", "日本"),
     ("We tried origami from Japan.", "我们试了来自日本的折纸。", "日本"),
     ("Tokyo is a big city in Japan.", "东京是日本的大城市。", "日本"),
)
_add("creature",
     ("The tiny creature hid under a leaf.", "小生物躲在叶子下。", "生物， 动物， 人"),
     ("Sea creatures glow in the deep dark.", "深海生物会发光。", "生物， 动物， 人"),
     ("Every creature needs clean water.", "每种生物都需要干净的水。", "生物， 动物， 人"),
)
_add("fourth",
     ("I live on the fourth floor.", "我住在四楼。", "第四"),
     ("She finished fourth in the fun run.", "趣味跑她得了第四名。", "第四"),
     ("April is the fourth month.", "四月是第四个月。", "第四"),
)
_add("separate",
     ("Separate the colors before washing clothes.", "洗衣服前把颜色分开。", "使分离"),
     ("We separate paper and plastic to recycle.", "我们把纸和塑料分开回收。", "使分离"),
     ("Separate the twins' coats by name tags.", "用姓名牌分开双胞胎的外套。", "使分离"),
)
_add("exact",
     ("Give the exact time the bus arrives.", "说出巴士到达的准确时间。", "准确的，精密的"),
     ("Use the exact words on the sign.", "用标志上的精确文字。", "准确的，精密的"),
     ("Her drawing is an exact copy of the leaf.", "她的画是叶子的精确复制。", "准确的，精密的"),
)
_add("goal",
     ("Our goal is to read ten books.", "我们的目标是读十本书。", "射门"),
     ("She kicked the goal in the last minute.", "最后一分钟她射门得分。", "射门"),
     ("Write your goal on the classroom board.", "把目标写在教室黑板上。", "射门"),
)
_add("expert",
     ("Grandma is an expert at baking bread.", "奶奶是面包烘焙高手。", "熟练的"),
     ("Ask the chess expert for a tip.", "向国际象棋高手请教一招。", "熟练的"),
     ("The bird expert named every songbird.", "鸟类专家叫出了每只鸣鸟。", "熟练的"),
)
_add("direct",
     ("Take the direct path to the gate.", "走直路去大门。", "直接的"),
     ("Give direct answers when you are sure.", "确定时给直接的回答。", "直接的"),
     ("Sunlight takes a direct line through the window.", "阳光直线穿过窗户。", "直接的"),
)
_add("score",
     ("What is the score of the game?", "比赛比分是多少？", "分数"),
     ("She wrote her score at the top.", "她把分数写在最上面。", "分数"),
     ("Good teamwork raised our score.", "好配合提高了我们的分数。", "分数"),
)
_add("row",
     ("Sit in the front row if you can't see.", "看不清就坐前排。", "行，排"),
     ("Plants grow in a neat row.", "植物长成整齐一排。", "行，排"),
     ("We rowed the boat across the pond.", "我们划船过池塘。", "行，排"),
)
_add("twenty",
     ("I counted twenty stars in the sky.", "我数了天上二十颗星。", "二十"),
     ("Twenty kids joined the choir.", "二十个孩子加入了合唱团。", "二十"),
     ("The puzzle has twenty pieces.", "拼图有二十块。", "二十"),
)
_add("receive",
     ("I receive a postcard from my cousin.", "我收到表兄的明信片。", "收到"),
     ("Did you receive the invite to the party?", "你收到派对邀请了吗？", "收到"),
     ("Plants receive sunlight through the leaves.", "植物通过叶子接收阳光。", "收到"),
)
_add("section",
     ("Find the dinosaur section in the museum.", "在博物馆找恐龙展区。", "截面"),
     ("This section of the trail is shady.", "这段小路有树荫。", "截面"),
     ("Read the sports section in the newspaper.", "读报纸的体育版。", "截面"),
)
_add("pilot",
     ("The pilot waved before takeoff.", "飞行员起飞前挥了挥手。", "飞行员"),
     ("A pilot checks the plane carefully.", "飞行员仔细检查飞机。", "飞行员"),
     ("My uncle trains to be a pilot.", "我叔叔在训练当飞行员。", "飞行员"),
)
_add("darkness",
     ("Fireflies shine in the summer darkness.", "夏夜黑暗里萤火虫发光。", "黑暗"),
     ("We used a flashlight in the darkness.", "我们在黑暗里用手电筒。", "黑暗"),
     ("The darkness faded as the sun rose.", "太阳升起，黑暗退去。", "黑暗"),
)
_add("sale",
     ("The toy store has a big sale today.", "玩具店今天大特价。", "特价销售"),
     ("We bought crayons on sale.", "我们特价买了蜡笔。", "特价销售"),
     ("The bake sale helps our school library.", "烘焙义卖帮助学校图书馆。", "特价销售"),
)
_add("cure",
     ("Rest and soup help cure a cold.", "休息和汤有助于治感冒。", "治疗"),
     ("Doctors work to cure sick pets.", "医生努力治好生病的宠物。", "治疗"),
     ("Kindness cannot cure a broken toy.", "善意修不好坏玩具。", "治疗"),
)
_add("spoken",
     ("English is a spoken language worldwide.", "英语是全球的口语语言。", "口头的"),
     ("We practiced spoken words in drama class.", "戏剧课我们练口语。", "口语的"),
     ("Her spoken story made everyone laugh.", "她口头讲的故事逗笑了大家。", "口语的"),
)
_add("rare",
     ("Snow is rare in our city.", "我们城市很少下雪。", "稀有的"),
     ("We saw a rare butterfly in the garden.", "我们在花园看见稀有蝴蝶。", "稀有的"),
     ("Kindness should not be rare.", "友善不该少见。", "稀有的"),
)
_add("grade",
     ("I am in the third grade.", "我读三年级。", "年级"),
     ("She got a good grade on the quiz.", "小测她得了好分数。", "年级"),
     ("Our grade planted a tree together.", "我们年级一起种了一棵树。", "年级"),
)
_add("wide",
     ("The river is wide near the bridge.", "桥附近河面很宽。", "广泛的"),
     ("Open the window wide for fresh air.", "把窗开大透气。", "广泛的"),
     ("She has a wide smile today.", "她今天笑得很灿烂。", "广泛的"),
)
_add("tower",
     ("The clock tower chimes every hour.", "钟楼每小时敲钟。", "塔"),
     ("We built a block tower to the ceiling.", "我们用积木搭到天花板。", "塔"),
     ("Birds nested on the old stone tower.", "鸟在旧石塔上筑巢。", "塔"),
)
_add("solution",
     ("Water is the best solution for thirst.", "渴了喝水最好。", "解决， 解答， 解决办法"),
     ("We found a solution to the puzzle.", "我们找到了谜题答案。", "解决， 解答， 解决办法"),
     ("Talking helped find a fair solution.", "交谈找到了公平办法。", "解决， 解答， 解决办法"),
)
_add("schedule",
     ("Check the schedule for gym class.", "查课表看体育课时间。", "工作计划"),
     ("Our train schedule says five fifteen.", "火车时刻表写五点十五。", "工作计划"),
     ("Make a schedule for homework time.", "给作业时间做个计划。", "工作计划"),
)
_add("wheel",
     ("The wagon wheel squeaked on the path.", " wagon 轮子在路上吱呀响。", "车轮"),
     ("A broken wheel stopped the toy car.", "坏轮子让玩具车停了。", "车轮"),
     ("Spin the wheel to pick a game.", "转轮盘选游戏。", "车轮"),
)
_add("fruit",
     ("Fresh fruit tastes sweet in summer.", "夏天新鲜水果很甜。", "水果"),
     ("We packed fruit for the picnic.", "野餐我们带了水果。", "水果"),
     ("Smoothies blend fruit with yogurt.", "思慕雪把水果和酸奶打碎。", "水果"),
)
_add("sacrifice",
     ("She made a sacrifice to help her team.", "她为帮队伍做了牺牲。", "牺牲"),
     ("Sleeping early is a small sacrifice for health.", "早睡是为健康的小牺牲。", "牺牲"),
     ("Heroes sacrifice comfort to help others.", "英雄牺牲舒适去帮人。", "牺牲"),
)
_add("range",
     ("Mountains range across the horizon.", "山脉绵延在地平线上。", "范围"),
     ("The price range fits our budget.", "价格范围符合预算。", "范围"),
     ("Deer range in the forest at dawn.", "鹿在黎明时在森林活动。", "范围"),
)
_add("button",
     ("Press the red button to start.", "按红按钮开始。", "按钮"),
     ("A missing button fell on the floor.", "缺的一颗扣子掉在地上。", "按钮"),
     ("Sew a button on my coat, please.", "请在我外套上缝颗扣子。", "按钮"),
)
_add("pie",
     ("Grandma baked an apple pie.", "奶奶烤了苹果派。", "馅饼"),
     ("We shared pie after the recital.", "演奏会后我们分了派。", "馅饼"),
     ("The pie cooled on the window sill.", "派在窗台上晾凉。", "馅饼"),
)
_add("effort",
     ("Your effort in practice shows.", "你练习的努力看得出来。", "努力"),
     ("Small effort every day adds up.", "每天小努力会积累。", "努力"),
     ("Team effort won the relay race.", "团队努力赢了接力赛。", "努力"),
)
_add("youth",
     ("The youth club meets on Fridays.", "青年俱乐部周五聚会。", "青年"),
     ("She joined a youth choir downtown.", "她加入了市里的青年合唱团。", "青年"),
     ("Sports keep youth active and happy.", "运动让年轻人活跃快乐。", "青年"),
)
_add("garage",
     ("Dad parked the bike in the garage.", "爸爸把自行车停在车库。", "车库"),
     ("We paint signs in the garage.", "我们在车库画标志。", "车库"),
     ("The garage door opened with a click.", "车库门咔哒一声开了。", "车库"),
)
_add("parking",
     ("Parking is full near the stadium.", "体育场附近停车位满了。", "停车"),
     ("Follow the arrows for parking.", "跟着箭头找停车位。", "停车"),
     ("Kind parking leaves space for others.", "友善停车给别人留位。", "停车"),
)
_add("ambulance",
     ("The ambulance rushed with lights on.", "救护车闪着灯疾驰。", "救护车"),
     ("Call an ambulance if someone is hurt.", "有人受伤要叫救护车。", "救护车"),
     ("Paramedics in the ambulance helped quickly.", "救护车里的医护很快帮忙。", "救护车"),
)
_add("progress",
     ("I see progress in my reading.", "我阅读有进步。", "进步，发展"),
     ("The tower shows progress each week.", "塔每周都在进展。", "进步，发展"),
     ("Slow progress is still progress.", "慢进步也是进步。", "进步，发展"),
)
_add("unusual",
     ("We saw an unusual cloud shaped like a ship.", "我们看见形状像船的云。", "不平常的， 少有的"),
     ("That bird's song is unusual but pretty.", "那只鸟的歌声少见但好听。", "不平常的， 少有的"),
     ("An unusual flower bloomed in the shade.", "阴凉处开了一朵少见的花。", "不平常的， 少有的"),
)
_add("stairs",
     ("Hold the rail on the stairs.", "上楼梯要扶栏杆。", "楼梯"),
     ("Our stairs creak when we tiptoe.", "我们踮脚上楼梯会吱呀响。", "楼梯"),
     ("Count the stairs to the attic.", "数到阁楼的楼梯级数。", "楼梯"),
)
_add("campaign",
     ("Our class campaign collected coats for kids.", "我们班活动为孩子们收外套。", "作战"),
     ("The reading campaign lasts all month.", "读书活动持续整月。", "作战"),
     ("They led a campaign to plant trees.", "他们发起种树活动。", "作战"),
)
_add("reporter",
     ("The reporter asked about our science fair.", "记者问我们的科学展。", "记者"),
     ("A reporter wrote about the charity run.", "记者写了慈善跑的报道。", "记者"),
     ("Student reporters film the school play.", "学生记者拍摄学校剧。", "记者"),
)
_add("equipment",
     ("Pack your camping equipment early.", "早点收拾好露营装备。", "装备， 配备"),
     ("The lab equipment must stay clean.", "实验室设备要保持清洁。", "装备， 配备"),
     ("Safety equipment includes helmets and pads.", "安全装备包括头盔和护具。", "装备， 配备"),
)
_add("mass",
     ("A mass of balloons floated up.", "一大团气球飘起来。", "块"),
     ("Clouds formed a gray mass overhead.", "头顶聚成一大团灰云。", "团"),
     ("We measured the mass of the rock.", "我们称了石头的质量。", "块"),
)
_add("alien",
     ("The story alien loves Earth music.", "故事里的外星人爱地球音乐。", "外国的"),
     ("An alien costume won the parade.", "外星人服装赢了游行最佳。", "外国的"),
     ("Draw an alien with three friendly eyes.", "画一个有三只友善眼睛的外星人。", "外国的"),
)
_add("route",
     ("Our bus route passes the library.", "校车路线经过图书馆。", "路线， 路程"),
     ("Pick the safest route to school.", "选最安全的上学路线。", "路线， 路程"),
     ("The hiking route follows the river.", "徒步路线沿河而行。", "路线， 路程"),
)
_add("defend",
     ("Goalkeepers defend the net in soccer.", "足球守门员防守球门。", "辩护"),
     ("Friends defend each other with kind words.", "朋友用善意的话维护彼此。", "辩护"),
     ("Lawyers defend people in court stories.", "故事里律师在法庭辩护。", "辩护"),
)
_add("magazine",
     ("I read a nature magazine at the dentist.", "在牙医处我读自然杂志。", "杂志"),
     ("The magazine has photos of space.", "杂志里有太空照片。", "杂志"),
     ("We recycled old magazines for art.", "我们把旧杂志回收做手工。", "杂志"),
)
_add("rude",
     ("It is rude to interrupt someone.", "打断别人很无礼。", "粗鲁的， 无礼的"),
     ("Never use rude words in class.", "上课别用无礼的话。", "粗鲁的， 无礼的"),
     ("Apologize if you were rude by mistake.", "若失礼了要道歉。", "粗鲁的， 无礼的"),
)
_add("merry",
     ("We sang merry songs at the party.", "派对上我们唱欢快的歌。", "愉快的"),
     ("The merry bells rang on the float.", "花车上欢快的铃响。", "愉快的"),
     ("Wish you a merry and bright day.", "祝你愉快明亮的一天。", "愉快的"),
)
_add("zone",
     ("Stay in the quiet zone in the library.", "图书馆里待在安静区。", "地带"),
     ("The play zone has soft mats.", "游戏区有软垫。", "地带"),
     ("Crosswalks mark the safe walking zone.", "斑马线标出安全步行区。", "地带"),
)
_add("senior",
     ("Senior students helped us find classes.", "高年级学生帮我们找教室。", "高级的"),
     ("She joined the senior swim team.", "她加入了高级游泳队。", "高级的"),
     ("Senior campers lead the morning songs.", "大营员领唱晨歌。", "高级的"),
)
_add("freeze",
     ("Puddles freeze on cold nights.", "寒夜水坑会结冰。", "结冰"),
     ("Freeze juice into yummy popsicles.", "把果汁冻成冰棒。", "冻结"),
     ("Do not freeze when you forget a line.", "忘词别僵住。", "冻结"),
)
_add("emperor",
     ("The emperor in the play wore a golden hat.", "剧里的皇帝戴金冠。", "皇帝"),
     ("Stories tell of a wise emperor.", "故事里有明智的皇帝。", "君主"),
     ("The museum showed an emperor's robe.", "博物馆展了皇帝的袍。", "君主"),
)
_add("incident",
     ("The small incident was fixed quickly.", "小事件很快解决了。", "事件，事变"),
     ("Report any incident to the teacher.", "有事报告老师。", "事件，事变"),
     ("We learned from the playground incident.", "我们从操场上的事吸取教训。", "事件，事变"),
)

import sys

sys.path.insert(0, str(BATCH_DIR))
from _gen_batches_025_029_p2 import EX as EX_P2  # noqa: E402

EX.update(EX_P2)

# fmt: on


def split_senses(meaning: str) -> list[str]:
    parts = re.split(r"[；;]", meaning)
    out = [p.strip() for p in parts if p.strip()]
    return out or [meaning.strip() or ""]


def word_in_en(word: str, en: str) -> bool:
    w = word.lower()
    el = en.lower()
    if w in el or word.capitalize() in en:
        return True
    stems = {w}
    if w.endswith("e"):
        stems.add(w[:-1])
    if w.endswith("y"):
        stems.add(w[:-1] + "i")
    if w.endswith("f"):
        stems.add(w[:-1] + "v")
    for s in stems:
        for suf in ("", "s", "es", "ed", "ing", "ly", "er", "est", "ies", "ied", "ves"):
            if s + suf in el:
                return True
    return False


def validate_word(word: str, meaning: str, examples: list[dict[str, str]]) -> None:
    w = word.lower()
    if not examples:
        raise ValueError(f"{w}: no examples")
    if len(examples) > 6:
        raise ValueError(f"{w}: too many examples")
    senses = split_senses(meaning)
    if len(senses) == 1 and len(examples) != 3:
        raise ValueError(f"{w}: single sense needs 3 examples, got {len(examples)}")
    if len(senses) > 1 and len(examples) < len(senses):
        raise ValueError(f"{w}: need >=1 per sense")
    if len(senses) > 1 and len(examples) > 6:
        raise ValueError(f"{w}: too many examples for senses")
    ens = " | ".join(e["en"] for e in examples)
    if "I see" in ens and "This is my" in ens and "I like" in ens:
        raise ValueError(f"{w}: forbidden trio template")
    for ex in examples:
        if not word_in_en(w, ex["en"]):
            raise ValueError(f"{w}: word missing in: {ex['en']}")
        if not ex.get("cn") or not ex.get("sense"):
            raise ValueError(f"{w}: missing cn/sense")


def write_batch(num: int) -> tuple[int, int]:
    pending_path = BATCH_DIR / f"pending_{num:03d}.json"
    pending = json.loads(pending_path.read_text(encoding="utf-8"))
    out: dict = {}
    ex_count = 0
    for item in pending:
        w = item["word"].lower()
        meaning = item.get("meaningCn") or ""
        if w not in EX:
            raise KeyError(f"missing examples for {w} in batch {num}")
        examples = EX[w]
        validate_word(w, meaning, examples)
        out[w] = {"examples": examples}
        ex_count += len(examples)
    done_path = BATCH_DIR / f"done_{num:03d}.json"
    done_path.write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return len(out), ex_count


def main() -> None:
    totals = []
    for n in range(25, 30):
        wc, ec = write_batch(n)
        totals.append((n, wc, ec))
        print(f"done_{n:03d}.json words={wc} examples={ec}")
    print("TOTAL words", sum(t[1] for t in totals), "examples", sum(t[2] for t in totals))


if __name__ == "__main__":
    main()
