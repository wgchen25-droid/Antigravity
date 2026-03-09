import json
import codecs

destinations = [
    # ---- 9月 ----
    {
        "name": "Tiger & Turtle - Magic Mountain",
        "location": "Duisburg",
        "months": ["Sep", "Oct"],
        "type": "本地/周边",
        "reason": "可步行登上的过山车雕塑。秋高气爽时全家出游，既能拍照也能稍作运动，周边空地大。",
        "howToGo": "自驾 25 分钟",
        "cost": "免费",
        "budgetLevel": "低预算",
        "weather": "只需秋天无大风少雨",
        "toddlerFit": "需要抱上去或者让孩子牵着慢慢走，虽然不算彻底的儿童景点，但足够新奇且不耗时",
        "difficulty": 1,
        "tags": ["室外", "半日游"]
    },
    {
        "name": "Schloss Broich & MüGa-Park",
        "location": "Mülheim an der Ruhr (距 Essen 15 分钟)",
        "months": ["Apr", "May", "Sep", "Oct"],
        "type": "本地/周边",
        "reason": "初秋看红叶和城堡最好的去处。MüGa 园区内有非常棒的儿童游乐区与水滑梯。",
        "howToGo": "自驾极近",
        "cost": "免费 (除城堡内部临展)",
        "budgetLevel": "低预算",
        "weather": "晴阴皆宜",
        "toddlerFit": "极适合滑步车、看花草、城堡外乱跑",
        "difficulty": 1,
        "tags": ["室外", "半日游", "推车友好"]
    },
    {
        "name": "Domburg (荷兰泽兰沿海)",
        "location": "荷兰 Domburg (距 Essen 3 小时)",
        "months": ["Sep", "Oct"],
        "type": "全德短途",
        "reason": "淡季的荷兰贵族海边小镇，风筝、沙丘和最优质海滩，9月的海水虽冷但特别安逸。",
        "howToGo": "自驾 3 小时直达",
        "cost": "住宿 150-250€/晚",
        "budgetLevel": "中预算",
        "weather": "秋高气爽，避开风暴期即可",
        "toddlerFit": "沙质好，海滨长廊极其平坦；推推车吃海鲜极为松弛",
        "difficulty": 2,
        "tags": ["室外", "海边", "周末游", "推车友好"]
    },
    {
        "name": "Kreta (希腊克里特岛)",
        "location": "希腊",
        "months": ["Sep", "Oct"],
        "type": "欧洲飞机",
        "reason": "欧洲人9-10月最爱的延夏胜地，甚至还能下海。长假或中长假带低龄躺平全包酒店最优选择。",
        "howToGo": "DUS 直飞 Heraklion 或 Chania，约 3-3.5小时。",
        "cost": "机票住宿在中等左右，淡季性价比较高",
        "budgetLevel": "中预算",
        "weather": "25度+阳光明媚，水温在可下水边缘，泳池无碍",
        "toddlerFit": "建议必须住大型 Family Resort (如 TUI 旗下)。内部水上乐园、Mini-Disco 让大人彻底解放",
        "difficulty": 3,
        "flyNotes": "3个多小时飞行，可以借助孩子一次午觉度过",
        "tags": ["室外", "海边", "躺平", "躲避阴冷", "温馨飞行"]
    },

    # ---- 10月 ----
    {
        "name": "Movie Park (尼克儿童频道区)",
        "location": "Bottrop (距 Essen 20 分钟)",
        "months": ["Oct"],
        "type": "本地/周边",
        "reason": "对2.5岁来说，这里有汪汪队 (Paw Patrol) 真人互动和一些极缓的低龄设施，虽然主体是刺激乐园，但儿童区足够玩半天。",
        "howToGo": "自驾直达",
        "cost": "门票略贵，多找折扣或下午票",
        "budgetLevel": "中预算",
        "weather": "不要下大雨",
        "toddlerFit": "Paw Patrol 迷专属基地，可以和阿奇/毛毛合影，周边游乐也是儿童主题",
        "difficulty": 2,
        "tags": ["室外", "放电", "推车友好"]
    },
    {
        "name": "AquApark Oberhausen",
        "location": "Oberhausen (距 Essen 15 分钟)",
        "months": ["Jan", "Feb", "Oct", "Nov", "Dec"],
        "type": "本地/周边",
        "reason": "矿区复古风设计的室内恒温水上乐园，阴冷秋季极佳的周末室内选择。",
        "howToGo": "自驾前往",
        "cost": "15-20€ 家庭门票性价比很高",
        "budgetLevel": "低预算",
        "weather": "恶劣天气保底点",
        "toddlerFit": "有浅水游艺区，适合穿游泳尿不湿带大量戏水玩具",
        "difficulty": 1,
        "tags": ["室内", "放电", "雨天备选"]
    },
    {
        "name": "Cochem 城堡及摩泽尔河畔小镇",
        "location": "Cochem (距 Essen 2.5 小时)",
        "months": ["Sep", "Oct"],
        "type": "全德短途",
        "reason": "深秋看金色葡萄园梯田的极致短途游。",
        "howToGo": "走 A3/A61",
        "cost": "民宿约 100€/晚",
        "budgetLevel": "低预算",
        "weather": "晴/少云",
        "toddlerFit": "Cochem 城里路面推车相对容易；爬城堡对大人推车有轻度难度，但换背带可行。带孩子沿河漫步体验满分",
        "difficulty": 3,
        "tags": ["室外", "推车走山路稍累", "周末游"]
    },
    {
        "name": "Antalya (土耳其安塔利亚)",
        "location": "土耳其",
        "months": ["Oct"],
        "type": "欧洲飞机",
        "reason": "秋水微凉时，安塔利亚仍有极为成熟奢华且廉价的五星全包亲子酒店群，气候极舒适。",
        "howToGo": "DUS / CGN 飞 3.5 小时。",
        "cost": "性价比高到离谱",
        "budgetLevel": "低预算",
        "weather": "极其温润，不晒不冷",
        "toddlerFit": "完全专为带娃摆烂设计。满街猫猫，巨大的 Kids Club 和儿童友好自助餐",
        "difficulty": 3,
        "flyNotes": "注意土耳其不在申根区，需确认家长签证。航班可能受红眼影响，选择白班机最佳",
        "tags": ["极度躺平", "海边度假村", "温馨飞行"]
    },

    # ---- 11月 ----
    {
        "name": "Grugapark (Parkleuchten 极光之夜 / 灯光展)",
        "location": "Essen",
        "months": ["Nov", "Feb", "Mar"],
        "type": "本地/周边",
        "reason": "进入冬令时天黑极早，Gruga 的特色或者动物园的灯光秀能在下午4-6点填补无聊时间。",
        "howToGo": "就在市里",
        "cost": "几欧",
        "budgetLevel": "低预算",
        "weather": "虽然冷，但非常吸引眼球",
        "toddlerFit": "孩子看到变色的树木和发光模型会跑来跑去，消耗极好体能以备晚安早睡。",
        "difficulty": 1,
        "tags": ["室外", "半日游", "推车友好"]
    },
    {
        "name": "Essen 圣诞市场",
        "location": "Essen 市中心",
        "months": ["Nov", "Dec"],
        "type": "本地/周边",
        "reason": "北威州最好的圣诞市场之一，点灯、摩天轮和发光的驯鹿，也是对幼儿很好的视觉刺激。",
        "howToGo": "步行或公交最佳（市中心停车麻烦）",
        "cost": "自由控制",
        "budgetLevel": "低预算",
        "weather": "干燥即可",
        "toddlerFit": "极需注意防寒。推车可进，但如果人多建议周中下午去。买些儿童无酒精潘趣酒(Kinderpunsch)即可开心",
        "difficulty": 2,
        "tags": ["室外", "半日游"]
    },
    {
        "name": "Eifel 森林温泉小镇 (Bad Münstereifel)",
        "location": "Eifel (距 Essen 1.5小时)",
        "months": ["Nov", "Jan", "Feb"],
        "type": "全德短途",
        "reason": "阴冷天最需要温泉或者泡澡放松，找个带私人 Sauna 或者靠近温水馆的林中住宿。",
        "howToGo": "自驾最佳",
        "cost": "中低",
        "budgetLevel": "中预算",
        "weather": "完全不看天气，阴雨天泡热水更舒服",
        "toddlerFit": "可以找针对家庭的水乐园 Eifel-Therme Zikkurat，短途躺平和在小镇散步兼顾",
        "difficulty": 2,
        "tags": ["大雪雨季友好", "室内", "周末游"]
    },
    {
        "name": "Gran Canaria (大加那利岛)",
        "location": "西班牙 (加那利)",
        "months": ["Nov", "Dec", "Jan"],
        "type": "欧洲飞机",
        "reason": "北半球冬季最成熟稳定的躲避极寒去处。11-12月也能维持22度以上。南线海滩极为发达。",
        "howToGo": "直飞 4.5 小时。南部 Maspalomas 租车极易。",
        "cost": "虽然长航线贵一些，但值回温暖。",
        "budgetLevel": "稍高预算",
        "weather": "阳光充沛",
        "toddlerFit": "南部超大型沙丘可以去边缘踩沙，找一家带温水泳池的公寓，带孩子慢节奏过冬。",
        "difficulty": 4,
        "flyNotes": "相比其他航线较长，是带 2.5 岁出行的分叉点，如果孩子能接受，可以把此地当做长假首选。",
        "tags": ["海边", "大长假", "极度温暖"]
    },

    # ---- 12月 ----
    {
        "name": "Limbecker Platz 室内放电",
        "location": "Essen",
        "months": ["Nov", "Dec", "Jan", "Feb"],
        "type": "本地/周边",
        "reason": "12月的连续大阴谋雨是致命的。大型 Shopping Center 里面环境温暖，推车无碍，买杯咖啡慢慢逛。",
        "howToGo": "随时去，随时停",
        "cost": "完全取决于你买不买东西",
        "budgetLevel": "低预算",
        "weather": "极恶劣天气庇护所",
        "toddlerFit": "商场有微型推车、滑滑梯或小火车，绝对舒适的母婴室及换尿布台",
        "difficulty": 1,
        "tags": ["室内雨天", "半日游", "推车无敌友好"]
    },
    {
        "name": "Zeche Zollverein 冰雪体验 (Ice Rink)",
        "location": "Essen",
        "months": ["Dec", "Jan"],
        "type": "本地/周边",
        "reason": "世界自然遗产下的复古溜冰场。虽然2岁的孩子滑不好，但可以坐在冰上的雪橇椅上让大人推着跑。",
        "howToGo": "自驾最方便",
        "cost": "几欧",
        "budgetLevel": "低预算",
        "weather": "无雨之日",
        "toddlerFit": "防寒需做足。主要由大人推，孩子感受冰面刺激",
        "difficulty": 2,
        "tags": ["室外", "半日游"]
    },
    {
        "name": "Arnsberg / Winterberg (温特贝格戏雪季初)",
        "location": "Sauerland (距 Essen 1.5 - 2 小时)",
        "months": ["Dec", "Jan", "Feb"],
        "type": "全德短途",
        "reason": "去北威州自己的雪乡看雪，甚至坐轮胎滑雪 (Snow-Tubing)。",
        "howToGo": "自驾必须换雪地胎，如遇大雪可能堵车。车程 1.5-2小时。",
        "cost": "周末住宿较贵",
        "budgetLevel": "中预算",
        "weather": "需看实际是否有雪",
        "toddlerFit": "买个塑料滑雪盆(Rutschteller)，不用去专业滑雪道，找个缓坡溜娃；如果不带娃滑正规雪，可直接去小镇玩沙玩雪",
        "difficulty": 3,
        "tags": ["室外", "山地大雪", "放电", "自驾周末"]
    },
    {
        "name": "Fuerteventura (富埃特文图拉岛海岛瘫)",
        "location": "西班牙 (加那利群岛)",
        "months": ["Dec", "Jan", "Feb"],
        "type": "欧洲飞机",
        "reason": "如果一定要在12月深冬逃离抑郁且追求终极沙滩，此岛拥有加那利最佳白沙滩和平坦地形。",
        "howToGo": "DUS 直飞 4.5 小时。",
        "cost": "机票住宿成本相对偏高",
        "budgetLevel": "稍高预算",
        "weather": "温润，微风，阳光灿烂",
        "toddlerFit": "Corralejo 巨大的沙丘对孩子而言如同天然大沙坑；租车环岛毫无压迫感，路况神级。",
        "difficulty": 3,
        "flyNotes": "飞这么久主要为躲避圣诞的雨水。酒店有充足空间安放游离的推车和行李",
        "tags": ["海边", "温暖避寒", "极度适合推车"]
    }
]

import json

premium_destinations = [
    {
        "name": "荷兰 Zeeland / Texel 地区 (家庭农场海滨度假村)",
        "location": "荷兰沿海 (包括 Texel 岛)",
        "scenario": "追求高频短途出境、吃海鲜吹海风、零爬升带娃完全躺平，且能在几天内自由控制做饭比例。",
        "driveTime": "3 到 4 小时 (直达，几乎全程高速)",
        "driveDiff": 1,
        "toddlerFriendliness": 5,
        "cost": "中偏高，住宿为主",
        "bestMonths": "4月 到 9月",
        "reason": "荷兰对于幼童基础设施的完美设计全球罕有比肩，极其平坦的道路对推车无比友好。可以在 Landal 租独栋有院子甚至附带桑拿房和小羊圈的屋子，极大减轻大人焦虑度。"
    },
    {
        "name": "Allgäu / 阿尔高地区 (家庭农场与阿尔卑斯前渊)",
        "location": "德国南部巴伐利亚山区边缘",
        "scenario": "夏天想避暑、热爱大自然但又不想重装徒步的家庭；孩子极度喜欢牛羊。住真正的农庄(Bauernhof)。",
        "driveTime": "约 6 到 7 小时 (强烈建议中转法兰克福/斯图加特周边住一晚以消除宝宝疲劳)",
        "driveDiff": 3,
        "toddlerFriendliness": 5,
        "cost": "中等",
        "bestMonths": "5月 到 10月",
        "reason": "体验真正的德国高端乡村带娃生活。农场主人会教孩子喂牛、挖泥巴。周边无数缓坡缆车可以将推车直接运上山顶看雪山和吃野餐，对家长来说不仅解压还能获得极其深度的喘息感。"
    },
    {
        "name": "Schwarzwald (黑森林 Titisee / Schluchsee)",
        "location": "德国西南部黑森林湖区",
        "scenario": "想兼具体力释放与湖边休整的家庭。一半时间带娃看瀑布、布谷鸟钟，一半时间坐船游湖。",
        "driveTime": "约 5 到 6 小时 (通常沿 A3/A5 走，避开周五下午高峰期即可直达)",
        "driveDiff": 2,
        "toddlerFriendliness": 4,
        "cost": "中低",
        "bestMonths": "5月 到 9月 或 冬季玩初雪",
        "reason": "这片区域非常成熟，空气清新含氧量高，无数林间小道被刻意修整到甚至轮椅与双胞胎推车都能轻易走完，路况对带 2.5 岁孩子且携带过量装备的家庭极具安全感。"
    },
    {
        "name": "Lago di Garda 北部 (加尔达湖/特伦蒂诺)",
        "location": "意大利北部边界",
        "scenario": "可以忍受跨国自驾，且渴望带孩子体验极其正宗的意式冰淇淋和阳光，一半雪山一半海洋既视感。",
        "driveTime": "约 10 到 12 小时 (极其建议在南德或奥地利 Innsbruck 住 1-2 晚，作为中继站游玩后再翻越阿尔卑斯)",
        "driveDiff": 4,
        "toddlerFriendliness": 4,
        "cost": "较高 (高速费、奥地利Vignette，意大利食宿累加)",
        "bestMonths": "5月、6月、9月 (必须避开8月德意全员放假高峰)",
        "reason": "风景绝美，这是德国家庭开车能触及的“夏日天堂”顶点。湖北部地带(Riva del Garda)被禁绝大动力游艇，有白沙/碎石滩涂，极浅极静，幼儿戏水安全。披萨和 Pasta 天生就是安抚两岁半儿童的神器。"
    },
    {
        "name": "丹麦日德兰半岛 (Billund / 乐高乐园腹地)",
        "location": "丹麦南部 (距不来梅以北 3 小时)",
        "scenario": "准备向北欧探索且孩子对于积木、童话及自然极其感兴趣。想带娃体验什么叫真正的北欧式育儿松弛感。",
        "driveTime": "约 6 到 7 小时 (沿 A1 高速直达，途经汉堡。若怕耗时可中转汉堡住一晚顺便看港口)",
        "driveDiff": 2,
        "toddlerFriendliness": 5,
        "cost": "较高 (丹麦物价偏贵)",
        "bestMonths": "6月 到 8月 (极其阴凉不热)",
        "reason": "不仅是为了去朝圣原点版的最友善的 Legoland。整个日德兰南部的森林、浅滩甚至收费高速服务区的洗手间，都流露着对小童家庭的究极关怀。这里的 Lalandia 巨型度假区能给在北威州呆腻的你极深震撼。"
    }
]

with open('data_part3.json', 'w', encoding='utf-8') as f:
    json.dump({'p3': destinations, 'premium': premium_destinations}, f, ensure_ascii=False, indent=2)
