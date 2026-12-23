#!/usr/bin/env python3
"""Build done_037..039 with validated examples."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).parent


def ex(en, cn, sense):
    return {"en": en, "cn": cn, "sense": sense}


def word(w, *triples):
    return w, {"examples": [ex(*t) for t in triples]}


def save(n: int, items):
    out = dict(items)
    path = ROOT / f"done_{n:03d}.json"
    path.write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("wrote", path, "words", len(out))


B37 = [
    word(
        "factory",
        ("Factory whistles marked the morning shift.", "工厂汽笛标志着早班开始。", "工厂"),
        ("Smoke rose gently from the brick factory.", "砖厂轻轻升起烟。", "工厂"),
        ("Guides explained the toy factory lines.", "导游讲解玩具工厂生产线。", "工厂"),
    ),
    word(
        "value",
        ("Honest friends hold great value.", "诚实的朋友很有价值。", "值；价值"),
        ("Check the value printed on the tag.", "看看标签上印的价格。", "值；价值"),
        ("Practice adds value to every lesson.", "练习给每节课增添价值。", "值；价值"),
    ),
    word(
        "central",
        ("Central park hosts summer music nights.", "中心公园举办夏夜音乐会。", "中心的"),
        ("Central heating warmed the whole dorm.", "中央供暖暖了整栋宿舍。", "中心的"),
        ("Map pin marks central city square.", "地图针标出市中心广场。", "中心的"),
    ),
    word(
        "union",
        ("Worker union fought for safer rules.", "工会争取更安全的规定。", "联盟；协会"),
        ("Union of clubs planned a joint fair.", "社团联合会策划联合集市。", "联盟；协会"),
        ("Stars form union patterns in sky.", "星星在天空组成组合图案。", "联盟；协会"),
    ),
    word(
        "studio",
        ("Art studio smelled like fresh paint.", "画室闻起来像新漆。", "工作室"),
        ("Radio studio lights blinked red recording.", "录音室红灯闪烁正在录制。", "工作室"),
        ("Dance studio mirrors lined the wall.", "舞蹈工作室镜子贴满墙。", "工作室"),
    ),
    word(
        "media",
        ("Social media buzzed about the eclipse.", "社交媒体热议日食。", "媒体"),
        ("Media trucks parked near the stadium.", "媒体车停在体育场旁。", "媒体"),
        ("Class media project filmed local birds.", "班级媒体项目拍摄了当地鸟类。", "媒体"),
    ),
    word(
        "taxi",
        ("Yellow taxi honked in the rain.", "黄色出租车在雨中按喇叭。", "出租汽车"),
        ("We hailed taxi after the late show.", "晚场结束后我们拦了出租车。", "出租汽车"),
        ("Taxi meter ticked during traffic jam.", "堵车时出租车计价器跳动。", "出租汽车"),
    ),
    word(
        "iron",
        ("Hot iron smoothed wrinkled scout uniforms.", "热熨斗烫平皱的童子军制服。", "熨斗；铁"),
        ("Gate made of iron resisted the rust.", "铁门抗住了锈蚀。", "熨斗；铁"),
        ("Mom irons shirts before picture day.", "拍照日前妈妈熨衬衫。", "熨斗；铁"),
    ),
    word(
        "desire",
        ("Strong desire pushed her up the hill.", "强烈愿望推着她爬上山。", "欲望；渴望"),
        ("Desire for fairness guided the vote.", "对公平的渴望引导了投票。", "欲望；渴望"),
        ("Hidden desire surfaced in her diary.", "隐藏的愿望在日记里浮现。", "欲望；渴望"),
    ),
    word(
        "rob",
        ("Thieves rob shops when guards sleep.", "守卫睡着时小偷抢商店。", "抢劫"),
        ("Never rob birds of their nests.", "绝不要抢走鸟巢。", "抢劫"),
        ("Storm clouds rob sky of blue.", "暴云夺走了天空的蓝色。", "抢劫"),
    ),
    word(
        "pride",
        ("Quiet pride filled the graduation hall.", "安静的自豪充满毕业典礼厅。", "自豪；狮群"),
        ("Take pride in honest hard work.", "为诚实努力感到自豪。", "自豪；狮群"),
        ("Lion pride rested under acacia trees.", "狮群在金合欢树下休息。", "自豪；狮群"),
    ),
    word(
        "swim",
        ("Ducks swim circles in the pond.", "鸭子在池塘里游圈。", "游泳"),
        ("We swim laps before breakfast camp.", "营地早餐前我们游几圈。", "游泳"),
        ("Fish swim upstream against cold current.", "鱼逆流而上游。", "游泳"),
    ),
    word(
        "christian",
        ("Christian choir sang at the festival.", "基督徒 choir 在节日歌唱。", "基督徒；信徒"),
        ("Ancient Christian symbols carved in stone.", "古代 Christian 符号刻在石上。", "基督徒；信徒"),
        ("Christian holiday lights lined the street.", "基督教节日灯串排满街道。", "基督徒；信徒"),
    ),
]

# fix christian cn in loop below
for i, (w, d) in enumerate(B37):
    if w == "christian":
        d["examples"][0]["cn"] = "基督徒合唱队在节日歌唱。"
        d["examples"][1]["cn"] = "古代基督教符号刻在石上。"

B37 += [
    word(
        "hook",
        ("Coat hook bent under heavy backpacks.", "衣帽钩在重书包下弯了。", "挂钩；吊钩"),
        ("Fishermen bait each sharp metal hook.", "渔民给每个锋利的金属钩上饵。", "挂钩；吊钩"),
        ("Story hook grabbed readers on page one.", "故事开篇钩子抓住读者。", "挂钩；吊钩"),
    ),
    word(
        "protection",
        ("Helmets offer head protection on bikes.", "头盔在骑车时保护头部。", "保护"),
        ("Sunscreen gives skin protection at beach.", "防晒霜在海滩保护皮肤。", "保护"),
        ("Rainforest trees give animal protection.", "雨林树为动物提供庇护。", "保护"),
    ),
    word(
        "treatment",
        ("Warm treatment soothed the sprained ankle.", "热敷缓解了扭伤的脚踝。", "治疗；疗法；对待"),
        ("Fair treatment matters in every classroom.", "公平对待在每间教室都很重要。", "治疗；疗法；对待"),
        ("Doctor planned treatment after the x-ray.", "医生在拍片后制定治疗方案。", "治疗；疗法；对待"),
    ),
    word(
        "metal",
        ("Metal swings creaked in the playground.", "金属秋千在操场吱呀响。", "金属"),
        ("Magnet picked up tiny metal shavings.", "磁铁吸起细小金属屑。", "金属"),
        ("Metal bridge shimmered over the river.", "金属桥在河上闪光。", "金属"),
    ),
    word(
        "disappear",
        ("Cookies disappear whenever cousins visit.", "表亲来访时饼干就消失。", "消失"),
        ("Fog made the lighthouse disappear.", "雾让灯塔消失了。", "消失"),
        ("Magic trick made coins disappear fast.", "魔术让硬币快速消失。", "消失"),
    ),
    word(
        "grateful",
        ("Grateful notes covered the nurse desk.", "感谢卡堆满护士台。", "感谢的"),
        ("We felt grateful for dry shelter.", "我们对干燥遮处心怀感激。", "感谢的"),
        ("Grateful smiles followed the surprise gift.", "惊喜礼物后是感激的笑容。", "感谢的"),
    ),
    word(
        "extremely",
        ("Wind was extremely strong on the ridge.", "山脊上风极其猛烈。", "非常；极其"),
        ("She was extremely careful with glass.", "她拿玻璃极其小心。", "非常；极其"),
        ("Puzzle proved extremely hard for beginners.", "拼图对新手极其难。", "非常；极其"),
    ),
    word(
        "treasure",
        ("Pirates drew maps to hidden treasure.", "海盗画地图找 hidden 宝藏。", "财富；财产；珍宝"),
        ("Family treasure includes grandma's ring.", "家族财宝包括奶奶的戒指。", "财富；财产；珍宝"),
        ("Kids treasure bedtime stories from dad.", "孩子们珍藏爸爸讲的睡前故事。", "财富；财产；珍宝"),
    ),
]

B37[-1][1]["examples"][0]["cn"] = "海盗画地图找隐藏的宝藏。"

B37 += [
    word(
        "rescue",
        ("Fire crew rescue cat from tall tree.", "消防队从高树救下猫。", "营救"),
        ("Coast guard rescue boat cut through waves.", "海岸警卫营救艇破浪前行。", "营救"),
        ("Neighbors rescue packages from pouring rain.", "邻居从大雨中抢救包裹。", "营救"),
    ),
    word(
        "result",
        ("Test result arrived in sealed envelope.", "测试结果装在密封信封里。", "结果"),
        ("Hard practice brought a better result.", "刻苦练习带来更好结果。", "结果"),
        ("Experiment result surprised the whole class.", "实验结果让全班惊讶。", "结果"),
    ),
    word(
        "suffering",
        ("Drought brought suffering to farm towns.", "干旱给农场小镇带来苦难。", "受难；痛苦"),
        ("Kind words ease someone's quiet suffering.", "善意的话能减轻旁人的痛苦。", "受难；痛苦"),
        ("Nurses ease suffering with gentle care.", "护士用温柔护理减轻痛苦。", "受难；痛苦"),
    ),
    word(
        "text",
        ("Ancient text carved into temple stone.", "古代文字刻在庙石上。", "文本；短信"),
        ("She sent text about the bus delay.", "她发了关于公交延误的短信。", "文本；短信"),
        ("Highlight key text before the quiz.", "小测前标出关键文本。", "文本；短信"),
    ),
    word(
        "remove",
        ("Remove muddy shoes before entering hall.", "进大厅前脱掉泥鞋。", "移动；迁移；移除"),
        ("Workers remove old posters from walls.", "工人从墙上移除旧海报。", "移动；迁移；移除"),
        ("Please remove hats during the anthem.", "唱国歌时请摘下帽子。", "移动；迁移；移除"),
    ),
    word(
        "performance",
        ("School performance ended with loud applause.", "学校表演在热烈掌声中结束。", "表演；性能"),
        ("Engine performance improved after the tune-up.", "调校后引擎性能 improved。", "表演；性能"),
        ("Her piano performance moved the audience.", "她的钢琴表演打动了观众。", "表演；性能"),
    ),
    word(
        "rate",
        ("Heart rate monitor beeped during jogging.", "慢跑时心率 monitor 嘀嘀响。", "比率；率；速度"),
        ("Exchange rate changed before our trip.", "旅行前汇率变了。", "比率；率；速度"),
        ("Growth rate of bamboo amazed scientists.", "竹子生长速度让科学家惊叹。", "比率；率；速度"),
    ),
    word(
        "deeply",
        ("Snow deeply covered the hiking trail.", "雪深深覆盖了徒步小径。", "深刻地；深深地"),
        ("She breathed deeply before the speech.", "演讲前她深深呼吸。", "深刻地；深深地"),
        ("Story deeply moved even tough coaches.", "故事深深打动了严厉的教练。", "深刻地；深深地"),
    ),
    word(
        "scream",
        ("Roller coaster scream echoed over park.", "过山车尖叫响彻公园。", "尖叫"),
        ("Do not scream inside the library.", "图书馆里不要尖叫。", "尖叫"),
        ("Sudden scream came from the dark alley.", "黑暗小巷突然传来尖叫。", "尖叫"),
    ),
    word(
        "desert",
        ("Camels cross hot desert under stars.", "骆驼在星空下穿越 hot  desert。", "沙漠；遗弃"),
        ("Never desert friends when they struggle.", "朋友 struggle 时不要抛弃他们。", "沙漠；遗弃"),
        ("Abandoned town looked like a desert.", "废弃小镇看起来像沙漠。", "沙漠；遗弃"),
    ),
    word(
        "vehicle",
        ("Emergency vehicle sped through red lights.", "紧急车辆闯红灯疾驰。", "车辆"),
        ("Each vehicle stopped at the checkpoint.", "每辆车在检查站停下。", "车辆"),
        ("Electric vehicle charged behind the school.", "电动车在学校后面充电。", "车辆"),
    ),
    word(
        "illegal",
        ("Illegal fireworks shook the quiet block.", "非法烟花惊动安静的街区。", "非法的"),
        ("Copying tests is illegal and unfair.", "抄袭测验非法又不公平。", "非法的"),
        ("Signs warn about illegal parking spots.", "标牌警告非法停车点。", "非法的"),
    ),
    word(
        "unbelievable",
        ("Unbelievable catch saved the whole game.", "难以置信的接球拯救了整场比赛。", "难以置信的"),
        ("Magic show tricks looked unbelievable tonight.", "今晚魔术看起来难以置信。", "难以置信的"),
        ("Unbelievable luck found our lost keys.", "难以置信的好运找到了丢失的钥匙。", "难以置信的"),
    ),
    word(
        "zero",
        ("Thermometer hit zero during the blizzard.", "暴风雪时温度计到零度。", "零点；零度；零"),
        ("Score stayed at zero until halftime.", "比分半场前一直是零。", "零点；零度；零"),
        ("Subtract until the answer reaches zero.", "一直减到答案变成零。", "零点；零度；零"),
    ),
    word(
        "curious",
        ("Curious kitten pawed at the yarn.", "好奇的小猫拨弄毛线。", "好奇的；有求知欲的"),
        ("Curious students asked about black holes.", "好奇的学生问黑洞的事。", "好奇的；有求知欲的"),
        ("Stay curious when experiments fail.", "实验失败时保持好奇心。", "好奇的；有求知欲的"),
    ),
    word(
        "candy",
        ("Sticky candy glued my teeth together.", "黏糖把我的牙粘在一起。", "糖果"),
        ("Halloween candy filled three plastic buckets.", "万圣节糖果装满三个塑料桶。", "糖果"),
        ("Share candy evenly among the team.", "把糖果平均分给小队。", "糖果"),
    ),
    word(
        "bone",
        ("Dog buried bone under the porch.", "狗把骨头埋在门廊下。", "骨"),
        ("Fossil bone rested in museum glass.", "化石骨头放在博物馆玻璃柜里。", "骨"),
        ("Fish bone stuck between my teeth.", "鱼刺卡在我牙缝里。", "骨"),
    ),
    word(
        "edge",
        ("Stand back from cliff edge winds.", "远离悬崖边的风。", "边缘"),
        ("Knife edge must stay away from fingers.", "刀刃必须远离手指。", "边缘"),
        ("Paper edge cut my thumb slightly.", "纸边稍微划破了我的拇指。", "边缘"),
    ),
    word(
        "load",
        ("Truck load of hay blocked the lane.", "一卡车干草堵住了小路。", "负载；负荷；装载"),
        ("Heavy load made the rope snap.", "过重负载让绳子断了。", "负载；负荷；装载"),
        ("Load dishes carefully into the washer.", "小心把碗碟装进洗碗机。", "负载；负荷；装载"),
    ),
]

assert len(dict(B37)) == 40
save(37, B37)
