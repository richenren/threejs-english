# Batch 027-029 example tables for _gen_batches_025_029.py
from __future__ import annotations

EX: dict[str, list[dict[str, str]]] = {}

def _add(word: str, *rows: tuple[str, str, str]) -> None:
    EX[word.lower()] = [{"en": e, "cn": c, "sense": s} for e, c, s in rows]

# --- batch 027 ---
_add("snake",
     ("The snake in the book was harmless.", "书里的蛇没有毒。", "蛇"),
     ("We saw a snake slide into the grass.", "我们看见一条蛇滑进草丛。", "蛇"),
     ("Do not touch a wild snake.", "别碰野外的蛇。", "蛇"),
)
_add("mexico",
     ("Mexico is south of the United States.", "墨西哥在美国南边。", "墨西哥"),
     ("We tried tacos from Mexico for lunch.", "午餐我们试了墨西哥塔可。", "墨西哥"),
     ("My map shows Mexico in bright colors.", "我的地图用亮色标出墨西哥。", "墨西哥"),
)
_add("actor",
     ("The actor bowed after the play.", "演完戏男演员鞠躬。", "男演员"),
     ("She wants to be an actor someday.", "她有一天想当演员。", "男演员"),
     ("The actor wore a funny hat on stage.", "演员在台上戴了顶滑稽帽子。", "男演员"),
)
_add("newspaper",
     ("Dad reads the newspaper at breakfast.", "爸爸早餐看报纸。", "报纸"),
     ("We made hats from old newspaper.", "我们用旧报纸做帽子。", "报纸"),
     ("The newspaper has comics on Sunday.", "周日报纸有漫画。", "报纸"),
)
_add("sentence",
     ("Write one sentence about your pet.", "写一句关于你宠物的话。", "句子"),
     ("Each sentence starts with a capital.", "每个句子以大写字母开头。", "命题"),
     ("Read the sentence aloud, please.", "请把句子大声读出来。", "命题"),
)
_add("leading",
     ("She is the leading singer in the choir.", "她是合唱团的主唱。", "领导的"),
     ("The leading horse won by a nose.", "领先的马以微弱优势获胜。", "领导的"),
     ("Follow the leading duck across the pond.", "跟着领头的鸭子过池塘。", "领导的"),
)
_add("friendly",
     ("Our neighbor is very friendly.", "邻居非常友好。", "友好的"),
     ("The friendly dog wagged its tail.", "友善的狗摇尾巴。", "友好的"),
     ("Give a friendly wave to the bus driver.", "向司机友好地挥挥手。", "友好的"),
)
_add("anger",
     ("Take a breath when anger rises.", "生气时先深呼吸。", "怒"),
     ("Talking helps calm anger.", "说话有助于平息愤怒。", "愤怒"),
     ("Never let anger hurt your friends.", "别让愤怒伤害朋友。", "愤怒"),
)
_add("spy",
     ("The spy in the story wore a disguise.", "故事里的侦察员化了装。", "侦察"),
     ("Birds spy for worms in the lawn.", "鸟在草坪上找虫子。", "侦察"),
     ("We spy a rainbow after the rain.", "雨后我们看见一道彩虹。", "侦察"),
)
_add("sharp",
     ("Use sharp scissors with an adult nearby.", "用锋利的剪刀时大人在旁。", "急剧的"),
     ("The hawk has sharp eyes.", "鹰有锐利的眼睛。", "急剧的"),
     ("A sharp turn slowed our bikes.", "急转弯让我们慢下来。", "急剧的"),
)
_add("shadow",
     ("My shadow grows long at sunset.", "日落时我的影子变长。", "影子"),
     ("The tree cast a cool shadow.", "树投下一片凉影。", "影子"),
     ("Puppets made shadow shapes on the wall.", "木偶在墙上映出影子。", "影子"),
)
_add("elevator",
     ("We took the elevator to the fifth floor.", "我们乘电梯到五楼。", "电梯"),
     ("Hold the elevator door for Grandma.", "帮奶奶扶住电梯门。", "电梯"),
     ("The elevator dinged when we arrived.", "到了电梯叮一声。", "电梯"),
)
_add("kingdom",
     ("The story kingdom had kind rulers.", "故事里的王国有善良的统治者。", "王国"),
     ("Butterflies belong to the insect kingdom.", "蝴蝶属于昆虫王国。", "王国"),
     ("They built a sand kingdom at the beach.", "他们在沙滩堆了座沙王国。", "王国"),
)
_add("wave",
     ("Wave goodbye to the bus.", "向巴士挥手告别。", "挥手示意"),
     ("Ocean waves splashed our toes.", "海浪拍在我们脚趾上。", "挥手示意"),
     ("She gave a little wave from the stage.", "她在台上轻轻挥了挥手。", "挥手示意"),
)
_add("attitude",
     ("A positive attitude helps you learn.", "积极态度有助于学习。", "态度"),
     ("Change your attitude and try again.", "换种态度再试一次。", "态度"),
     ("Kind attitude makes teams stronger.", "友善态度让队伍更强。", "态度"),
)
_add("negative",
     ("Do not use negative words about yourself.", "别用否定的话说自己。", "否定的"),
     ("Two minus three is a negative number.", "二减三是负数。", "否定的"),
     ("Turn negative thoughts into a plan.", "把消极想法变成计划。", "否定的"),
)
_add("screen",
     ("The movie screen lit up in the dark.", "电影幕布在暗处亮起来。", "屏"),
     ("Clean the screen with a soft cloth.", "用软布擦屏幕。", "幕"),
     ("Fireflies looked like stars on the screen.", "萤火虫在幕布上像星星。", "幕"),
)
_add("bored",
     ("I felt bored until we started the game.", "开始游戏前我觉得无聊。", "无聊的"),
     ("Reading stops me from feeling bored.", "读书让我不无聊。", "无趣的"),
     ("Bored kids find trouble; find a hobby.", "无聊的孩子易闯祸，找个爱好吧。", "无趣的"),
)
_add("similar",
     ("Our drawings look similar but not the same.", "我们的画很像但不相同。", "相似的"),
     ("Cats and tigers are similar animals.", "猫和虎是相似的动物。", "相似的"),
     ("Pick a similar color for the border.", "边框选相似的颜色。", "相似的"),
)
_add("understanding",
     ("Thank you for your understanding.", "谢谢你的谅解。", "谅解"),
     ("Understanding grows when we listen.", "倾听会增进理解。", "理解"),
     ("Show understanding when a friend is sad.", "朋友难过时要体谅。", "理解"),
)
_add("chain",
     ("The bike chain needs a little oil.", "自行车链条需要上点油。", "链"),
     ("Paper clips form a long chain.", "回形针连成一条链。", "链"),
     ("We made a human chain around the tree.", "我们手拉手围成链包住树。", "链"),
)
_add("collect",
     ("I collect smooth stones from the beach.", "我收集海滩上的光滑石头。", "收集"),
     ("We collect cans to recycle.", "我们收集罐子回收。", "收集"),
     ("Bees collect nectar from flowers.", "蜜蜂从花里采集花蜜。", "收集"),
)
_add("writer",
     ("The writer signed my favorite book.", "作家在我最爱的书上签名。", "作者"),
     ("I want to be a writer of adventure tales.", "我想当冒险故事的作家。", "作家"),
     ("Every writer starts with one sentence.", "每个作家都从一句话开始。", "作家"),
)
_add("empire",
     ("The story empire built long roads.", "故事里的帝国修了很长的路。", "帝国"),
     ("Birds built a tiny stick empire in the bush.", "鸟在灌木里搭了小帝国。", "帝国"),
     ("History class showed a map of the empire.", "历史课展示了帝国地图。", "帝国"),
)
_add("international",
     ("We joined an international pen pal club.", "我们加入了国际笔友俱乐部。", "国际组织"),
     ("The airport has international signs.", "机场有国际通用标志。", "国际组织"),
     ("International games bring countries together.", "国际比赛让各国相聚。", "国际组织"),
)
_add("hire",
     ("The farm will hire helpers for harvest.", "农场收获季会雇帮手。", "雇用"),
     ("They hire a coach for our soccer team.", "他们为我们足球队雇教练。", "租用"),
     ("You can hire bikes at the park gate.", "公园门口可以租自行车。", "租用"),
)
_add("hug",
     ("Give your friend a warm hug.", "给朋友一个温暖的拥抱。", "拥抱"),
     ("A hug can cheer someone up.", "拥抱能让人振作。", "拥抱"),
     ("Grandma's hug smelled like cookies.", "奶奶的拥抱有饼干香。", "拥抱"),
)
_add("design",
     ("We design posters for the book fair.", "我们为书展设计海报。", "设计"),
     ("Her dress design has bright stars.", "她的裙子设计有亮星星。", "设计"),
     ("Teams design bridges from spaghetti.", "小组用意大利面设计桥。", "设计"),
)
_add("movement",
     ("The dance movement was slow and graceful.", "这个舞蹈动作缓慢优美。", "运动"),
     ("Watch the clock's tiny movement.", "看钟表细微的运转。", "运动"),
     ("The environmental movement plants trees.", "环保运动在种树。", "运动"),
)
_add("thunder",
     ("Thunder rumbled after the lightning flash.", "闪电后雷声隆隆。", "雷"),
     ("Our dog hides when thunder starts.", "打雷时我们的狗会躲起来。", "雷"),
     ("Thunder sounds like a drum in the sky.", "雷声像天上的鼓。", "雷"),
)
_add("object",
     ("Name one object on your desk.", "说出桌上一件物品的名字。", "目标"),
     ("Our object is to finish the puzzle.", "我们的目标是完成拼图。", "目标"),
     ("Do not throw a hard object indoors.", "室内别扔硬物。", "目标"),
)
_add("politics",
     ("Politics can be about helping schools.", "政治也可以关于帮助学校。", "政治"),
     ("We learned politics means making group choices.", "我们学了政治就是集体做决定。", "政治学"),
     ("Kids' council is politics on a small scale.", "儿童委员会是小规模的政治。", "政治学"),
)
_add("climb",
     ("We climb the hill to see the view.", "我们爬山看风景。", "爬"),
     ("Monkeys climb trees with ease.", "猴子轻松爬树。", "爬"),
     ("Climb the ladder carefully, please.", "请小心爬梯子。", "爬"),
)
_add("conference",
     ("Parents joined a school conference online.", "家长在线参加了学校会议。", "会议"),
     ("The science conference showed kid projects.", "科学会议展示了儿童项目。", "会议"),
     ("Our class held a peace conference.", "我们班开了和平会议。", "会议"),
)
_add("provide",
     ("Schools provide books and lunches.", "学校提供书本和午餐。", "提供"),
     ("Trees provide shade on hot days.", "热天树提供阴凉。", "提供"),
     ("We provide water for the marathon runners.", "我们为马拉松选手提供水。", "提供"),
)
_add("seek",
     ("Seek help if you are lost.", "迷路了要寻求帮助。", "寻找"),
     ("Birds seek seeds in the snow.", "鸟在雪里找种子。", "追求"),
     ("Seek the truth by asking questions.", "通过提问追求真相。", "追求"),
)
_add("earn",
     ("You earn trust by keeping promises.", "守诺才能赢得信任。", "赚"),
     ("I earn stickers for reading.", "我读书赚贴纸。", "赚得"),
     ("Teams earn points with fair play.", "公平比赛才能得分。", "赚得"),
)
_add("trash",
     ("Put trash in the bin, please.", "请把垃圾扔进桶里。", "垃圾"),
     ("We pick up trash at the park.", "我们在公园捡垃圾。", "废物"),
     ("Recycle trash when you can.", "能回收的垃圾要回收。", "废物"),
)
_add("valley",
     ("Mist filled the valley at dawn.", "黎明时谷里满是雾。", "山谷"),
     ("Our valley has a winding river.", "我们的山谷有弯弯曲曲的河。", "山谷"),
     ("Hikers rested in the green valley.", "徒步者在绿谷里休息。", "山谷"),
)
_add("fashion",
     ("Hats come back in fashion every summer.", "帽子每年夏天又流行。", "流行款式"),
     ("She drew fashion sketches for fun.", "她画时装草图玩。", "时兴式样"),
     ("Comfort beats fancy fashion at camp.", "露营时舒适比时髦重要。", "时兴式样"),
)
_add("prize",
     ("I won a prize for the best kite.", "最佳风筝奖我赢了。", "奖品"),
     ("The prize was a book about space.", "奖品是一本太空书。", "奖品"),
     ("Everyone gets a prize for trying.", "努力尝试人人都有奖。", "奖品"),
)
_add("debt",
     ("Pay back a debt with kindness.", "用善意回报人情。", "债务"),
     ("He owed a small debt to the library.", "他欠图书馆一点书。", "债务"),
     ("Do not let debt worry you; ask adults.", "别为债务发愁，问大人。", "债务"),
)
_add("wire",
     ("A wire carries power to the lamp.", "电线给灯供电。", "电线"),
     ("The fence wire kept the goats in.", "铁丝网把山羊围在里面。", "电线"),
     ("Be careful near loose wire.", "离松动的电线远点。", "电线"),
)
_add("approach",
     ("Our approach to the cave was slow.", "我们慢慢接近山洞。", "方法"),
     ("Try a new approach to the puzzle.", "换种方法解谜题。", "方法"),
     ("The duck's approach made us laugh.", "鸭子靠近的样子逗笑我们。", "方法"),
)
_add("percent",
     ("Ten percent of the class wore hats.", "班上有百分之十戴帽子。", "百分比"),
     ("Rain is at fifty percent today.", "今天降雨概率百分之五十。", "百分率"),
     ("Learn what percent means in math.", "数学里学百分数的意思。", "百分率"),
)
_add("tail",
     ("The puppy wagged its tail.", "小狗摇尾巴。", "尾巴"),
     ("Comets have a bright tail in the sky.", "彗星在空中有亮尾巴。", "尾巴"),
     ("Birds use tail feathers to steer.", "鸟用尾羽控制方向。", "尾巴"),
)
_add("education",
     ("Education opens doors to new jobs.", "教育打开新工作的大门。", "教育"),
     ("Free education helps every child.", "免费教育帮助每个孩子。", "教育"),
     ("We value education in our family.", "我们家重视教育。", "教育"),
)
_add("library",
     ("The library is quiet and cool.", "图书馆安静又凉快。", "图书馆"),
     ("I borrowed myths from the library.", "我从图书馆借了神话书。", "图书馆"),
     ("Volunteers read at the library.", "志愿者在图书馆读书。", "图书馆"),
)
_add("tank",
     ("Fish swim in the glass tank.", "鱼在玻璃鱼缸里游。", "坦克"),
     ("The army tank was only in the museum.", "坦克只在博物馆里。", "坦克"),
     ("We filled the water tank for camping.", "露营我们装满了水箱。", "坦克"),
)
_add("authority",
     ("Bus drivers have authority to keep us safe.", "司机有权保障我们安全。", "权力"),
     ("Respect the authority of crossing guards.", "尊重护学岗的管辖权。", "管辖权"),
     ("Teachers use authority to guide learning.", "老师用权威引导学习。", "管辖权"),
)
_add("failure",
     ("Failure teaches us to try new ways.", "失败教我们用新方法。", "失败"),
     ("One failure does not define you.", "一次失败不能定义你。", "失败"),
     ("Share failure stories to help others.", "分享失败经历帮助别人。", "失败"),
)
_add("glory",
     ("The team sang in glory after the win.", "获胜后队伍光荣地歌唱。", "光荣"),
     ("Morning glory flowers opened at dawn.", "牵牛花黎明开放。", "荣誉"),
     ("Hard work matters more than glory.", "努力比荣誉更重要。", "荣誉"),
)
_add("agency",
     ("The travel agency planned our trip.", "旅行社规划了我们的旅行。", "代理"),
     ("A news agency sent photos of the storm.", "通讯社发了暴风雨照片。", "中介"),
     ("The help agency gave warm coats.", "援助机构发了保暖外套。", "中介"),
)
_add("border",
     ("Flowers border the school path.", "学校小路两边镶着花。", "给…加上边"),
     ("We crossed the border into the next state.", "我们越过州界。", "围"),
     ("Stickers border my notebook page.", "贴纸围在我笔记本页边。", "围"),
)
_add("rope",
     ("Tie the box with strong rope.", "用结实绳子绑箱子。", "绳"),
     ("We skipped with a long rope.", "我们用长绳跳绳。", "绳索"),
     ("Climbers checked the rope twice.", "登山者检查了两次绳索。", "绳索"),
)
_add("reputation",
     ("Our class has a reputation for kindness.", "我们班以友善闻名。", "名声"),
     ("Good work builds a strong reputation.", "好作品建立好名誉。", "名誉"),
     ("Protect your reputation by being honest.", "诚实维护你的名声。", "名誉"),
)
_add("yard",
     ("Kids play tag in the yard.", "孩子在院子里玩抓人。", "院子"),
     ("Snow covered the yard overnight.", "一夜雪盖满了院子。", "院子"),
     ("We rake leaves in the front yard.", "我们在前院耙落叶。", "院子"),
)
_add("lack",
     ("Plants die from lack of water.", "缺水植物会枯。", "缺乏"),
     ("There is no lack of books here.", "这里从不缺书。", "缺乏"),
     ("Lack of sleep makes me yawn.", "缺觉让我打哈欠。", "缺乏"),
)
_add("actual",
     ("The actual size surprised us.", "实际大小让我们惊讶。", "真实的"),
     ("Show the actual photo, not the drawing.", "看真实照片，不是画。", "实际的"),
     ("What is the actual answer on the key?", "答案键上的实际答案是什么？", "实际的"),
)
_add("mental",
     ("Take a mental break after studying.", "学习后让大脑休息一下。", "精神的"),
     ("Chess is a mental game.", "国际象棋是脑力游戏。", "精神的"),
     ("Kind words help mental health.", "善意的话有益心理健康。", "精神的"),
)

# --- batch 028 ---
_add("salt",
     ("Add a pinch of salt to the soup.", "汤里加一小撮盐。", "盐"),
     ("Salt keeps roads safe in icy weather.", "盐让结冰的路更安全。", "盐"),
     ("We tested salt water in science class.", "科学课我们试了盐水。", "盐"),
)
_add("flesh",
     ("Peaches have soft flesh inside.", "桃子里面有软果肉。", "肉"),
     ("The story spoke of kind flesh and blood.", "故事提到血肉之亲。", "肉"),
     ("Avoid touching raw flesh without washing.", "摸生肉前要洗手。", "肉"),
)
_add("secure",
     ("Buckle up to stay secure in the car.", "系安全带才能在车里安全。", "安全的"),
     ("Lock the gate to keep the yard secure.", "锁门让院子安全。", "安全的"),
     ("We feel secure with friends nearby.", "朋友在旁我们感到安全。", "安全的"),
)
_add("federal",
     ("Federal parks protect wild animals.", "国家公园保护野生动物。", "联邦的"),
     ("We learned about federal holidays.", "我们学了联邦节日。", "联邦的"),
     ("Federal laws help keep air clean.", "联邦法律帮助净化空气。", "联邦的"),
)
_add("sand",
     ("Sand stuck to our wet feet.", "沙粘在我们湿脚上。", "沙"),
     ("Castles of sand washed away at high tide.", "沙堡涨潮时被冲走。", "沙"),
     ("We sifted sand for shells.", "我们筛沙找贝壳。", "沙"),
)
_add("reward",
     ("Hard work brings its own reward.", "努力自有回报。", "报酬"),
     ("She got a reward sticker for helping.", "帮忙得了奖励贴纸。", "报酬"),
     ("The reward was an extra story at bedtime.", "奖励是睡前多讲一个故事。", "报酬"),
)
_add("theater",
     ("We whisper in the theater during the show.", "看演出时在剧院里轻声说话。", "戏院"),
     ("The theater lights dimmed slowly.", "剧场灯光慢慢暗下来。", "剧场"),
     ("Our school theater needs new curtains.", "学校剧场需要新幕布。", "剧场"),
)
_add("commit",
     ("Commit to doing homework before play.", "承诺先做作业再玩。", "犯罪"),
     ("Teams commit to fair rules.", "队伍承诺遵守公平规则。", "做错事"),
     ("Do not commit mean pranks.", "别做恶劣恶作剧。", "做错事"),
)
_add("extraordinary",
     ("An extraordinary rainbow arched twice.", "一道非凡的彩虹弯了两道。", "非凡的"),
     ("Your kindness is extraordinary.", "你的善良非同寻常。", "非凡的"),
     ("We saw extraordinary fossils at the museum.", "博物馆里见了非凡的化石。", "非凡的"),
)
_add("opposite",
     ("Sit opposite your partner.", "坐在搭档对面。", "对面的"),
     ("Hot is the opposite of cold.", "热是冷的反义词。", "对立的"),
     ("They walked in opposite directions.", "他们朝相反方向走。", "相反的"),
)
_add("chat",
     ("We chat about books at lunch.", "午餐我们聊书。", "n&"),
     ("Chat quietly in the hallway.", "走廊里轻声聊天。", "n&"),
     ("Grandma loves to chat on the phone.", "奶奶爱在电话里聊天。", "n&"),
)
_add("bay",
     ("Boats rest in the calm bay.", "船停在平静的海湾。", "海湾"),
     ("We collected shells along the bay.", "我们沿海湾捡贝壳。", "海湾"),
     ("The bay glowed orange at sunset.", "日落时海湾呈橙色。", "海湾"),
)
_add("slip",
     ("Do not slip on the wet floor.", "别在湿地上滑倒。", "滑动"),
     ("I slip the note into your locker.", "我把纸条塞进你的储物柜。", "滑动"),
     ("Ice made the path slippery.", "冰让路滑。", "滑动"),
)
_add("disappointed",
     ("I felt disappointed when the picnic was canceled.", "野餐取消我很失望。", "失望的"),
     ("Do not stay disappointed; make a new plan.", "别一直失望，做新计划。", "失望的"),
     ("She looked disappointed but smiled anyway.", "她看起来失望但还是笑了。", "失望的"),
)
_add("background",
     ("Mountains form the background in the photo.", "照片里山作背景。", "背景"),
     ("Paint a blue background first.", "先涂蓝色背景。", "背景"),
     ("Know the background of the story.", "了解故事的背景。", "背景"),
)
_add("garbage",
     ("Take the garbage out after dinner.", "晚饭后倒垃圾。", "垃圾"),
     ("Sort garbage into recycle bins.", "把垃圾分类进回收桶。", "垃圾"),
     ("Garbage trucks rumble on Monday.", "周一垃圾车轰隆隆来。", "垃圾"),
)
_add("panic",
     ("Do not panic; follow the teacher.", "别慌，听老师的。", "恐慌"),
     ("Deep breaths stop panic feelings.", "深呼吸止住惊慌。", "惊慌"),
     ("We stayed calm instead of panic.", "我们保持冷静没有恐慌。", "惊慌"),
)
_add("belt",
     ("Wear your seat belt in the car.", "坐车要系安全带。", "地带"),
     ("The corn belt grows tall stalks.", "玉米带长出高秆。", "地区"),
     ("A brown belt holds up my jeans.", "棕色皮带吊住牛仔裤。", "地区"),
)
_add("agreement",
     ("We signed an agreement to share toys.", "我们签协议分享玩具。", "协议"),
     ("Nodding showed agreement with the plan.", "点头表示同意计划。", "协议"),
     ("Peace needs an agreement to listen.", "和平需要倾听的共识。", "协议"),
)
_add("ability",
     ("Her ability to paint amazes us.", "她画画的能力让我们惊叹。", "能力"),
     ("Practice improves your ability to spell.", "练习提高拼写能力。", "能耐"),
     ("Every kid has a special ability.", "每个孩子都有特别的能力。", "能耐"),
)
_add("culture",
     ("We tasted food from many cultures.", "我们尝了许多文化的食物。", "文化"),
     ("Music class explores world culture.", "音乐课探索世界文明。", "文明"),
     ("Respect culture different from yours.", "尊重与你不同的文化。", "文化"),
)
_add("task",
     ("My task is to feed the hamster.", "我的任务是喂仓鼠。", "分派任务"),
     ("Finish one task before starting another.", "完成一项任务再开始下一项。", "分派任务"),
     ("Team tasks go faster with help.", "团队任务有人帮更快。", "分派任务"),
)
_add("solid",
     ("Ice is solid water.", "冰是固态的水。", "固体的"),
     ("Build a solid tower with blocks.", "用积木搭稳固的塔。", "固体的"),
     ("The bridge looks solid and safe.", "桥看起来结实安全。", "固体的"),
)
_add("doll",
     ("She dressed her doll in a red coat.", "她给洋娃娃穿上红外套。", "洋娃娃"),
     ("The doll sits on the shelf.", "娃娃坐在架子上。", "洋娃娃"),
     ("We sewed clothes for the doll.", "我们给娃娃缝了衣服。", "洋娃娃"),
)
_add("intend",
     ("I intend to finish my book tonight.", "我打算今晚读完书。", "想要"),
     ("We intend to plant beans in spring.", "我们打算春天种豆子。", "打算"),
     ("Do you intend to join the choir?", "你打算加入合唱团吗？", "打算"),
)
_add("district",
     ("Our school district has five libraries.", "我们学区有五所图书馆。", "地区"),
     ("The art district has bright murals.", "艺术区有鲜艳壁画。", "区域"),
     ("Maps show each district in color.", "地图用颜色标各区域。", "区域"),
)
_add("ignore",
     ("Do not ignore a friend who is sad.", "别忽视难过的朋友。", "驳回诉讼"),
     ("Ignore the loud distraction and focus.", "忽略吵闹分心，专注。", "驳回诉讼"),
     ("It is rude to ignore a hello.", "不理打招呼很无礼。", "驳回诉讼"),
)
_add("useful",
     ("A map is useful on a hike.", "徒步时地图很有用。", "有用的"),
     ("Flashlights are useful during storms.", "暴风雨时手电筒有用。", "有益的"),
     ("Kind notes are useful for cheering up.", "善意纸条有助于振作。", "有益的"),
)
_add("attempt",
     ("My first attempt at juggling failed.", "我第一次试抛接失败了。", "n&"),
     ("Every attempt teaches something new.", "每次尝试都学到新东西。", "n&"),
     ("Give the puzzle one more attempt.", "再试一次这个谜题。", "n&"),
)
_add("guarantee",
     ("I cannot guarantee sunny weather.", "我不能保证晴天。", "vt&"),
     ("Shops guarantee toys for thirty days.", "商店保证玩具三十天。", "vt&"),
     ("Hard work does not guarantee wins.", "努力不保证赢。", "vt&"),
)
_add("gather",
     ("Gather leaves for the art project.", "收集落叶做手工。", "收集"),
     ("Families gather for dinner on Sundays.", "周日家人聚在一起吃饭。", "收集"),
     ("Bees gather pollen all day.", "蜜蜂整天采花粉。", "收集"),
)
_add("policy",
     ("School policy says hats off indoors.", "校规说室内脱帽。", "政策"),
     ("Our class policy is kindness first.", "班规是友善第一。", "方针"),
     ("Read the park policy on dogs.", "读公园关于狗的规定。", "方针"),
)
_add("maid",
     ("The maid in the story was kind and fair.", "故事里的女仆善良公正。", "女仆"),
     ("Hotel maids leave fresh towels.", "酒店女仆留下干净毛巾。", "女仆"),
     ("She played the maid in the school play.", "她在校剧里演女仆。", "女仆"),
)
_add("childhood",
     ("Photos show my childhood at the beach.", "照片里是我在海滩的童年。", "童年时期"),
     ("Childhood friends still write to me.", "童年好友仍给我写信。", "童年时期"),
     ("Save childhood drawings in a box.", "把童年画作收进盒子。", "童年时期"),
)
_add("bow",
     ("Bow after the music recital.", "音乐会后鞠躬。", "n&"),
     ("Tie a bow on the gift box.", "礼物盒上系蝴蝶结。", "n&"),
     ("The archer's bow was made of wood.", "弓是木头做的。", "n&"),
)
_add("chick",
     ("A yellow chick peeped in the barn.", " barn 里小黄鸡叽叽叫。", "小鸡"),
     ("We drew a chick hatching from an egg.", "我们画小鸡破壳。", "小鸡"),
     ("The chick followed the hen around.", "小鸡跟着母鸡转。", "小鸡"),
)
_add("disaster",
     ("The camping disaster became a funny story.", "露营小灾难成了趣事。", "灾难"),
     ("Prepare so a storm is not a disaster.", "做好准备风暴就不成灾。", "灾祸"),
     ("Help neighbors after any disaster.", "灾难后帮助邻居。", "灾祸"),
)
_add("revolution",
     ("The wheel started a quiet revolution in travel.", "轮子带来了出行上的悄然革命。", "革命"),
     ("We read about a peaceful revolution.", "我们读了和平革命。", "革命"),
     ("Ideas can start a revolution in art.", "想法能引发艺术革命。", "革命"),
)
_add("online",
     ("We meet online for chess club.", "国际象棋俱乐部在线见面。", "在线的"),
     ("Online books are free at the library site.", "图书馆网站有免费在线书。", "在线的"),
     ("Stay safe when you play online.", "在线玩要安全。", "在线的"),
)
_add("heavily",
     ("Snow fell heavily all night.", "雪整夜下得很大。", "沉重地"),
     ("He breathed heavily after the race.", "赛后他喘得很厉害。", "沉重地"),
     ("Rain heavily watered the garden.", "大雨充分浇灌了花园。", "沉重地"),
)
_add("coincidence",
     ("What a coincidence to meet at the zoo!", "在动物园遇见真是巧合！", "巧合"),
     ("It is no coincidence we both wore blue.", "都穿蓝不是巧合。", "巧合"),
     ("Coincidence made us partners again.", "巧合让我们又成搭档。", "巧合"),
)
_add("perform",
     ("Birds perform dances to find mates.", "鸟跳舞求偶。", "做"),
     ("We perform a song at assembly.", "集会上我们表演一首歌。", "履行"),
     ("Doctors perform checkups at the clinic.", "医生在诊所做检查。", "完成"),
)
_add("thin",
     ("Ice looks thin near the edge.", "边缘的冰看起来很薄。", "瘦的"),
     ("She wore a thin jacket on the windy day.", "刮风天她穿了薄外套。", "瘦的"),
     ("Spread the butter thin on the toast.", "黄油在吐司上涂薄一点。", "瘦的"),
)
_add("identity",
     ("Masks hide identity at the costume party.", "化装舞会上面具藏身份。", "身份"),
     ("Your name is part of your identity.", "名字是你身份的一部分。", "身份"),
     ("Badges show identity at the science fair.", "科学展上徽章表明身份。", "身份"),
)
_add("potential",
     ("Every seed has potential to grow.", "每颗种子都有生长潜能。", "潜能"),
     ("Coaches see potential in young runners.", "教练看出年轻选手的潜力。", "潜能"),
     ("Study unlocks your learning potential.", "学习释放你的学习潜能。", "潜能"),
)
_add("committee",
     ("The committee planned the spring fair.", "委员会策划春集。", "委员会"),
     ("Kids joined the safety committee.", "孩子加入了安全委员会。", "委员会"),
     ("The committee voted on new rules.", "委员会投票新规则。", "委员会"),
)
_add("dozen",
     ("A dozen eggs fit in the carton.", "一打鸡蛋装进盒里。", "十二个"),
     ("She baked a dozen cookies.", "她烤了一打曲奇。", "一打"),
     ("We need a dozen chairs for guests.", "客人需要十二把椅子。", "一打"),
)
_add("advance",
     ("Technology advance helps doctors.", "技术进步帮助医生。", "发展"),
     ("Scouts advance after learning skills.", "童子军学会技能后晋级。", "发展"),
     ("Rain will advance toward us tonight.", "雨今晚将向我们来。", "发展"),
)
_add("hunter",
     ("The hunter in the tale saved the lost child.", "故事里的猎人救了迷路孩子。", "猎人"),
     ("Owl hunters of mice keep fields healthy.", "捕鼠的猫头鹰让田野健康。", "猎人"),
     ("A hunter never goes alone in the woods.", "猎人不会独自进森林。", "猎人"),
)
_add("latest",
     ("Read the latest news on the board.", "看布告栏最新消息。", "最近的"),
     ("Her latest drawing has a dragon.", "她最近的画里有龙。", "最近的"),
     ("The latest bus is at six ten.", "最晚一班巴士六点十分。", "最近的"),
)
_add("swing",
     ("Push me on the swing, please.", "请推我荡秋千。", "摇摆"),
     ("Branches swing in the wind.", "树枝在风中摇摆。", "摇摆"),
     ("The gate swing squeaked open.", "门摇摆着吱呀打开。", "摇摆"),
)
_add("capital",
     ("Paris is the capital of France.", "巴黎是法国首都。", "首都"),
     ("Ottawa is the capital of Canada.", "渥太华是加拿大首都。", "省会"),
     ("We marked each capital on the map.", "我们在地图上标各省会。", "省会"),
)
_add("dirt",
     ("Wash the dirt off your hands.", "把手上的泥土洗掉。", "污垢"),
     ("Plants grow in rich dirt.", "植物在肥沃泥土里生长。", "泥土"),
     ("Bike wheels sprayed dirt on my shirt.", "车轮把泥溅到我衬衫上。", "泥土"),
)
_add("whistle",
     ("The coach blew a sharp whistle.", "教练吹了声尖哨。", "口哨"),
     ("Birds whistle cheerful morning songs.", "鸟儿吹般唱晨歌。", "口哨"),
     ("I lost my silver whistle at camp.", "露营我把银哨子弄丢了。", "口哨"),
)
_add("urgent",
     ("It is urgent to find the lost keys.", "找丢失的钥匙很紧急。", "紧急的"),
     ("An urgent message came from the office.", "办公室来了紧急消息。", "紧急的"),
     ("Help with urgent chores before play.", "玩之前先做紧急家务。", "紧急的"),
)
_add("explanation",
     ("Thanks for the clear explanation.", "谢谢清楚的解释。", "说明"),
     ("Write an explanation for your answer.", "为你的答案写说明。", "解释"),
     ("Her explanation helped us understand.", "她的解释帮我们懂了。", "解释"),
)
_add("unique",
     ("Each snowflake is unique.", "每片雪花都独特。", "独特的"),
     ("Your voice is unique and special.", "你的声音独特又特别。", "稀罕的"),
     ("We found a unique shell on the beach.", "海滩上捡到稀罕的贝壳。", "稀罕的"),
)
_add("billion",
     ("Stars number more than a billion.", "星星数量超过十亿。", "十亿"),
     ("A billion grains of sand fill the jar.", "十亿粒沙装满罐子。", "十亿"),
     ("It takes a billion seconds for big changes.", "大变化要很久很久。", "十亿"),
)
_add("production",
     ("Our class production was a pirate play.", "我们班的作品是海盗剧。", "成果"),
     ("Factory production of toys slowed down.", "玩具厂产量慢下来。", "成果"),
     ("The art production hung in the hall.", "艺术成果挂在走廊。", "成果"),
)
_add("slave",
     ("Stories teach that no one should be a slave.", "故事教人人不该为奴。", "奴隶"),
     ("History class learned about freeing slaves.", "历史课学了解放奴隶。", "奴隶"),
     ("Being kind beats being a slave to anger.", "友善胜过被愤怒奴役。", "奴隶"),
)

# --- batch 029 ---
_add("cruel",
     ("Cruel words can hurt feelings.", "刻薄的话会伤人。", "残酷的"),
     ("Do not be cruel to animals.", "别对动物残忍。", "残忍的"),
     ("Stand up to cruel teasing.", "抵制残忍的取笑。", "残忍的"),
)
_add("mask",
     ("Wear a mask at the costume party.", "化装舞会戴面具。", "面具"),
     ("The doctor's mask keeps germs away.", "医生的口罩挡病菌。", "面具"),
     ("We painted a mask for the play.", "我们为剧画面具。", "面具"),
)
_add("behave",
     ("Please behave during the assembly.", "集会时请守规矩。", "表现"),
     ("Pets behave better with gentle voices.", "温柔说话宠物更乖。", "表现"),
     ("How will you behave on the field trip?", "郊游你会怎么表现？", "表现"),
)
_add("bury",
     ("Bury the time capsule in the garden.", "把时光胶囊埋在花园。", "埋葬"),
     ("Dogs bury bones to save for later.", "狗把骨头埋起来留着。", "埋葬"),
     ("We bury seeds in spring soil.", "春天我们把种子埋进土。", "埋葬"),
)
_add("struggle",
     ("Fish struggle upstream in the stream.", "鱼在溪里逆流而上。", "奋斗"),
     ("Do not struggle alone; ask for help.", "别独自硬撑，求助。", "努力"),
     ("We struggle with hard words then learn.", "难词我们努力然后学会。", "努力"),
)
_add("dish",
     ("Pass the dish of fruit, please.", "请递那盘水果。", "盘"),
     ("Wash each dish after dinner.", "晚饭后洗每个盘子。", "盘"),
     ("This dish holds warm soup.", "这盘盛热汤。", "盘"),
)
_add("channel",
     ("Change the TV channel to cartoons.", "电视换到卡通频道。", "引导"),
     ("Rain filled the channel by the road.", "雨填满了路边水渠。", "开导"),
     ("Channel your energy into drawing.", "把精力用到画画上。", "开导"),
)
_add("swimming",
     ("Swimming keeps me cool in summer.", "夏天游泳让我凉快。", "游泳"),
     ("Our swimming class meets on Tuesdays.", "游泳课周二上。", "游泳"),
     ("Fish love swimming in the clear lake.", "鱼爱在清湖游泳。", "游泳"),
)
_add("daily",
     ("Brush your teeth daily.", "每天要刷牙。", "日常的"),
     ("We take a daily walk after school.", "放学后我们日常散步。", "日常的"),
     ("Daily practice makes piano easier.", "每天练钢琴更容易。", "日常的"),
)
_add("basement",
     ("We store bikes in the basement.", "我们把自行车放地下室。", "地下室"),
     ("The basement stays cool in heat.", "热天地下室很凉。", "地下室"),
     ("Thunder sounds loud in the basement.", "地下室里雷声很响。", "地下室"),
)
_add("quarter",
     ("A quarter is twenty-five cents.", "四分之一美元是二十五美分。", "四分之一"),
     ("Cut the apple into four quarters.", "把苹果切成四块。", "四分之一"),
     ("We lived here for a quarter year.", "我们在这儿住了三个月。", "四分之一"),
)
_add("bound",
     ("You are bound to succeed if you try.", "努力你一定会成功。", "有义务的"),
     ("Packages bound for school arrived early.", "寄往学校的包裹早到了。", "有义务的"),
     ("We felt bound to help our neighbor.", "我们觉得有义务帮邻居。", "有义务的"),
)
_add("navy",
     ("The navy ship visited our harbor.", "海军船访问了我们的港。", "海军"),
     ("Sailors in navy uniforms waved.", "穿海军制服的水手挥手。", "海军"),
     ("We learned navy songs in music class.", "音乐课我们学了海军歌。", "海军"),
)
_add("article",
     ("I read an article about dolphins.", "我读了一篇关于海豚的文章。", "文章"),
     ("Write an article for the school paper.", "给校报写篇文章。", "文章"),
     ("Each article needs a clear title.", "每篇文章要清楚标题。", "文章"),
)
_add("guide",
     ("The museum guide showed us fossils.", "博物馆向导带我们看化石。", "指南"),
     ("Use the map as your guide.", "用地图当指南。", "指南"),
     ("A kind guide led us on the trail.", "友善的向导带路。", "指南"),
)
_add("quality",
     ("This blanket has soft quality.", "这条毯子质量很好很软。", "优良的"),
     ("Quality time with family matters.", "和家人优质时光很重要。", "优质的"),
     ("Check the quality before you buy.", "买前检查质量。", "优质的"),
)
_add("cheer",
     ("We cheer for both teams.", "我们为两队加油。", "欢呼"),
     ("Her cheer filled the whole gym.", "她的欢呼声响彻体育馆。", "欢呼"),
     ("A little cheer helps on rainy days.", "雨天一点欢呼有帮助。", "欢呼"),
)
_add("shoe",
     ("Tie your shoe before you run.", "跑前系好鞋。", "鞋"),
     ("My shoe got muddy in the puddle.", "鞋在泥水坑里脏了。", "鞋"),
     ("One shoe was lost in the sand.", "一只鞋丢在沙里。", "鞋"),
)
_add("title",
     ("The book title is on the cover.", "书名在封面上。", "冠军"),
     ("What title fits your story best?", "什么题目最适合你的故事？", "冠军"),
     ("Our team won the league title.", "我们队赢了联赛冠军。", "冠军"),
)
_add("shy",
     ("The shy kitten hid under the couch.", "害羞的小猫躲沙发下。", "羞怯的"),
     ("Do not be shy to ask questions.", "别羞于提问。", "羞怯的"),
     ("He felt shy on the first day.", "第一天他觉得害羞。", "羞怯的"),
)
_add("punishment",
     ("Fair punishment teaches better choices.", "公正惩罚教更好选择。", "惩罚"),
     ("Losing screen time was my punishment.", "不能玩屏幕是我的惩罚。", "惩罚"),
     ("Kind teachers avoid harsh punishment.", "和善老师避免严厉惩罚。", "惩罚"),
)
_add("fever",
     ("Rest in bed when you have a fever.", "发烧要卧床休息。", "发烧"),
     ("Mum checked my fever with a thermometer.", "妈妈用体温计量我是否发烧。", "发热"),
     ("Drink water if a fever makes you thirsty.", "发烧渴了就喝水。", "发热"),
)
_add("flash",
     ("Lightning flash lit the sky.", "闪电照亮天空。", "使闪光"),
     ("Cameras flash during the show.", "演出时相机闪光。", "使闪光"),
     ("A flash of color flew past the window.", "一抹色彩闪过窗。", "使闪光"),
)
_add("supply",
     ("Shops supply food for the town.", "商店给镇上供应食物。", "供给"),
     ("We supply crayons for art class.", "我们为美术课提供蜡笔。", "补给"),
     ("Rain supply filled the barrels.", "雨水补给灌满了桶。", "补给"),
)
_add("sensitive",
     ("She is sensitive to loud noises.", "她对大声敏感。", "敏感的"),
     ("Use sensitive words when friends are sad.", "朋友难过时说话要体贴。", "敏感的"),
     ("Sensitive skin needs gentle soap.", "敏感皮肤要用温和肥皂。", "敏感的"),
)
_add("dollar",
     ("I saved a dollar for the book fair.", "我为书展存了一美元。", "元"),
     ("Each dollar buys two stickers.", "一美元买两张贴纸。", "元"),
     ("Grandpa gave me a shiny dollar.", "爷爷给了我一亮美元。", "元"),
)
_add("demand",
     ("Plants demand sunlight to grow.", "植物生长需要阳光。", "要求"),
     ("Do not demand toys; ask politely.", "别硬要玩具，礼貌请求。", "要求"),
     ("The teacher's demand for quiet was fair.", "老师要求安静是合理的。", "要求"),
)
_add("museum",
     ("The museum has dinosaur bones.", "博物馆有恐龙骨。", "博物馆"),
     ("We whisper in the museum halls.", "博物馆走廊里轻声说话。", "博物馆"),
     ("Free day at the museum is Saturday.", "博物馆免费日是周六。", "博物馆"),
)
_add("unknown",
     ("Unknown sounds came from the attic.", "阁楼传来未知声响。", "未知的"),
     ("Explore the unknown with a friend.", "和朋友一起探索未知。", "未知的"),
     ("The unknown star had no name yet.", "那颗未知星星还没名字。", "未知的"),
)
_add("adult",
     ("Ask an adult before crossing the busy road.", "过繁忙马路前问大人。", "发育成熟的"),
     ("Every adult was once a child.", "每个大人都曾是孩子。", "发育成熟的"),
     ("An adult eagle soared overhead.", "成年鹰在头顶翱翔。", "发育成熟的"),
)
_add("steady",
     ("Hold the ladder steady, please.", "请扶稳梯子。", "稳定的"),
     ("Her steady voice calmed the class.", "她平稳的声音让班静下来。", "稳定的"),
     ("Take steady steps on the ice.", "在冰上走稳当步子。", "稳定的"),
)
_add("package",
     ("A package arrived with my name on it.", "包裹到了，上有我名字。", "包"),
     ("Wrap the package with recycled paper.", "用再生纸包包裹。", "包裹"),
     ("The package rattled like marbles.", "包裹里像弹珠一样响。", "包裹"),
)
_add("thursday",
     ("We have art on Thursday.", "周四有美术课。", "星期四"),
     ("Thursday comes after Wednesday.", "星期四在星期三后。", "星期四"),
     ("Rain is forecast for Thursday.", "预报周四有雨。", "星期四"),
)
_add("possibility",
     ("There is a possibility of snow.", "有可能下雪。", "可能性"),
     ("Dream big; every idea is a possibility.", "大胆想，每个主意都可能。", "可能性"),
     ("We checked the possibility of a picnic.", "我们看看野餐有没有可能。", "可能性"),
)
_add("civil",
     ("Be civil even when you disagree.", "不同意也要文明。", "公民的"),
     ("Civil engineers build safe bridges.", "土木工程师建安全桥。", "公民的"),
     ("Civil talk solves problems faster.", "文明交谈更快解决问题。", "公民的"),
)
_add("june",
     ("School ends in June.", "六月放学。", "六月"),
     ("June roses bloom in the garden.", "六月玫瑰在花园开。", "六月"),
     ("We camp every June by the lake.", "我们每年六月湖边露营。", "六月"),
)
_add("baseball",
     ("We play baseball after school.", "放学后我们打棒球。", "棒球"),
     ("Baseball needs a bat and glove.", "棒球要球棒和手套。", "棒球"),
     ("The baseball flew over the fence.", "棒球飞过围栏。", "棒球"),
)
_add("express",
     ("Trains express speed across the land.", "快车飞速穿越大地。", "表达"),
     ("Use words to express your feelings.", "用语言表达感受。", "表达"),
     ("Art helps me express joy.", "艺术帮我表达快乐。", "表达"),
)
_add("tuesday",
     ("Library day is Tuesday.", "周二图书馆日。", "星期二"),
     ("Tuesday follows Monday.", "星期二在星期一后。", "星期二"),
     ("We bake bread each Tuesday.", "我们每个周二烤面包。", "星期二"),
)
_add("shine",
     ("Stars shine at night.", "星星夜里闪耀。", "照耀"),
     ("Polish the apple till it shines.", "把苹果擦到发亮。", "照耀"),
     ("Your smile can shine on gloomy days.", "你的笑能在阴日发光。", "照耀"),
)
_add("argue",
     ("Do not argue; talk calmly instead.", "别争吵，冷静说。", "争论"),
     ("Friends argue but can still hug.", "朋友会吵但仍能拥抱。", "争吵"),
     ("We argue about rules then vote.", "我们争辩规则然后投票。", "争辩"),
)
_add("collection",
     ("My rock collection fills two jars.", "我的石头收藏装满两罐。", "采集"),
     ("The library has a poetry collection.", "图书馆有诗歌集。", "聚集"),
     ("Our stamp collection needs labels.", "邮票集需要标签。", "聚集"),
)
_add("accent",
     ("Her accent sounds musical.", "她的口音听起来像音乐。", "口音"),
     ("Practice the French accent in class.", "课上练法语口音。", "口音"),
     ("Every accent tells a home story.", "每种口音都有家乡故事。", "口音"),
)
_add("embarrassed",
     ("I felt embarrassed when I tripped.", "绊倒时我尴尬。", "尴尬的"),
     ("Laugh with friends if you feel embarrassed.", "尴尬就和朋友一起笑。", "为难的"),
     ("Embarrassed faces turned red quickly.", "尴尬的脸很快红了。", "为难的"),
)
_add("mobile",
     ("The mobile above the crib spun slowly.", "婴儿床上 Mobile 慢慢转。", "可移动的"),
     ("Mobile phones stay off in class.", "上课手机要关。", "可移动的"),
     ("We built a mobile from paper birds.", "我们用纸鸟做了悬挂装饰。", "可移动的"),
)
_add("customer",
     ("The customer ordered hot cocoa.", "顾客点了热可可。", "顾客"),
     ("Smile at every customer in the shop.", "店里对每个顾客微笑。", "顾客"),
     ("A happy customer left a kind note.", "满意的顾客留了感谢条。", "顾客"),
)
_add("charity",
     ("Our charity run raised books for kids.", "慈善跑为孩子筹书。", "慈善"),
     ("Give to charity with parent help.", "在大人帮助下做慈善。", "施舍"),
     ("Charity begins with sharing time.", "慈善从分享时间开始。", "施舍"),
)
_add("flag",
     ("The flag waved in the breeze.", "旗在微风中飘扬。", "标记"),
     ("Raise the flag at camp each morning.", "露营每天早上升旗。", "标记"),
     ("Red flags mark the trail turns.", "红旗标记弯道。", "标记"),
)
_add("italy",
     ("Italy is shaped like a boot on the map.", "地图上意大利像靴子。", "意大利"),
     ("We tasted pasta from Italy.", "我们尝了意大利面。", "意大利"),
     ("Venice in Italy has canals.", "意大利威尼斯有运河。", "意大利"),
)
_add("balance",
     ("Balance the book on your head.", "把书顶在头上保持平衡。", "使平衡"),
     ("Yoga helps me balance better.", "瑜伽帮我更好平衡。", "使均衡"),
     ("Balance work and play each day.", "每天平衡学习和玩。", "使均衡"),
)
_add("nuclear",
     ("Nuclear power plants need careful safety.", "核电站需要严格安全。", "原子能的"),
     ("We learned nuclear power uses tiny atoms.", "我们学了核能利用微小的原子。", "原子能的"),
     ("Stories avoid scary nuclear scenes for kids.", "儿童故事避免吓人核场景。", "原子能的"),
)
_add("wallet",
     ("I keep bus money in my wallet.", "公交钱放皮夹里。", "皮夹子"),
     ("Dad's wallet has family photos.", "爸爸皮夹有家人照。", "皮夹子"),
     ("Return the lost wallet to the office.", "丢失的钱包交到办公室。", "皮夹子"),
)
_add("shout",
     ("Do not shout in the library.", "别在图书馆喊。", "呼喊"),
     ("We shout cheers at the game.", "比赛我们大声加油。", "呼喊"),
     ("A shout of joy echoed in the hall.", " hall 里回荡一声欢呼。", "呼喊"),
)
_add("impression",
     ("First impressions matter at new schools.", "新学校第一印象重要。", "印象"),
     ("Footprints left an impression in mud.", "脚印在泥里留下印。", "印象"),
     ("The magic show made a big impression.", "魔术表演印象很深。", "印象"),
)
_add("favour",
     ("Could you do me a favour?", "能帮我个忙吗？", "偏爱"),
     ("I favour chocolate ice cream.", "我偏爱巧克力冰淇淋。", "偏爱"),
     ("Return a favour with kindness.", "用善意回报帮忙。", "偏爱"),
)
_add("network",
     ("Our class built a network of pen pals.", "班建立了笔友网。", "网络"),
     ("Spider webs form a sticky network.", "蛛网形成粘网。", "网络"),
     ("The train network connects cities.", "铁路网连接城市。", "网络"),
)
_add("version",
     ("This version of the song is faster.", "这版歌更快。", "版本"),
     ("Try a shorter version of the story.", "试故事短版本。", "版本"),
     ("My version has a happy ending.", "我的版本结局很圆满。", "版本"),
)
_add("concert",
     ("The school concert starts at seven.", "学校音乐会七点开始。", "音乐会"),
     ("We clapped at the end of the concert.", "音乐会结束我们鼓掌。", "音乐会"),
     ("Rain moved the concert indoors.", "雨把音乐会移到室内。", "音乐会"),
)
_add("singer",
     ("The singer hit every high note.", "歌手每个高音都唱到。", "歌手"),
     ("A young singer practiced in the hall.", "小歌手在 hall 练习。", "歌手"),
     ("The singer thanked the audience.", "歌手感谢观众。", "歌手"),
)
_add("diamond",
     ("Diamond sparkles under the light.", "钻石在灯下闪光。", "钻石"),
     ("Baseball fields have a diamond shape.", "棒球场呈菱形。", "金刚石"),
     ("Draw a diamond on the kite.", "在风筝上画菱形。", "金刚石"),
)
