import json
import codecs

destinations = [
    # ---- 1月 ----
    {
        "name": "Zoom Erlebniswelt Gelsenkirchen (室内温室区)",
        "location": "Gelsenkirchen (距 Essen 约 20 分钟)",
        "months": ["Jan", "Feb", "Dec"],
        "type": "本地/周边",
        "reason": "冬季最佳室内备选。拥有巨大的亚洲热带温室馆，恒温舒适，躲避北威州冬季阴雨。",
        "howToGo": "自驾 20 分钟非常方便，停车场就在正门；公交可乘火车换电车。",
        "cost": "成人约 15-20€ (冬季票便宜)，2.5岁免费",
        "budgetLevel": "低预算",
        "weather": "阴冷下雨天的完美救星（主攻室内）",
        "toddlerFit": "有假山、小河、各种猿猴鸟类，推车完全无障碍，非常适合2.5岁看动物和跑动",
        "difficulty": 1,
        "tags": ["室内", "动物相关", "推车友好", "半日游", "放电", "雨天备选"]
    },
    {
        "name": "Phänomania Erfahrungsfeld",
        "location": "Essen Zollverein",
        "months": ["Jan", "Feb", "Mar", "Nov", "Dec"],
        "type": "本地/周边",
        "reason": "室内感官体验馆，就在 Zollverein 园区，虽然2.5岁不懂原理但可以到处摸和敲击发声。",
        "howToGo": "Essen市内，自驾或地铁/电车均极方便，停车容易。",
        "cost": "成人10€左右，儿童偏小可能免费或极低。",
        "budgetLevel": "低预算",
        "weather": "全天候友好，下雨绝佳备选。",
        "toddlerFit": "光影、声音、触摸等感官实验装置非常吸引低龄小童",
        "difficulty": 2,
        "tags": ["室内", "半日游", "雨天备选"]
    },
    {
        "name": "Center Parcs Park Hochsauerland",
        "location": "Medebach (距 Essen 约 1.5-2小时)",
        "months": ["Jan", "Feb", "Nov", "Dec"],
        "type": "全德短途",
        "reason": "冬季 NRW 内非常经典的家庭躺平短途游，拥有大型恒温水上乐园和大量室内儿童设施。",
        "howToGo": "强推自驾（约 1.5-2 小时），直接开到别墅门口卸行李。",
        "cost": "住宿 200-400€/周末（视房型），带厨房可自炊节省餐饮",
        "budgetLevel": "中预算",
        "weather": "全天候，外面下雪里面28度玩水。",
        "toddlerFit": "极度适合！有浅水区儿童沙滩、室内外大型软包游乐区，饿了直接回小木屋做饭+午睡",
        "difficulty": 2,
        "tags": ["室内", "需要过夜", "放电", "躺平", "推车友好"]
    },
    {
        "name": "Tenerife (特内里费岛南线)",
        "location": "西班牙（加那利群岛）",
        "months": ["Jan", "Feb", "Nov", "Dec"],
        "type": "欧洲飞机",
        "reason": "欧洲冬季避寒天花板，1月气温20-25度阳光明媚，适合想带孩子体验夏日的海滩躺平家庭。",
        "howToGo": "从 DUS 或 CGN 机场直飞，飞行时长 4.5 小时。建议到达后租车直接开到南部度假村 (20 分钟)。",
        "cost": "机票往返 150-300€/人，家庭酒店 100-200€/晚",
        "budgetLevel": "稍高预算",
        "weather": "晴朗温暖避寒",
        "toddlerFit": "南部海浪平缓有沙滩，带娃挖沙子看海，极度适合躺平家庭。",
        "difficulty": 4,
        "flyNotes": "4.5小时飞行有点长，是2.5岁可以忍受的极限，需准备足量零食和新玩具。建议住 Aparthotel",
        "tags": ["室外", "海边", "温暖避寒", "躺平", "飞行友好"]
    },

    # ---- 2月 ----
    {
        "name": "Gruga Park (早春温室散步)",
        "location": "Essen",
        "months": ["Feb", "Mar", "Apr", "Oct"],
        "type": "本地/周边",
        "reason": "早春如果是晴天，Grugapark 的温室和大型儿童游乐场是最好溜娃放电的地方。",
        "howToGo": "家门口，U-Bahn U11 可达，或自驾。",
        "cost": "门票几欧元，年卡极推荐",
        "budgetLevel": "低预算",
        "weather": "适合晴天阴天，微冷无妨（随时可躲入热带植物馆）",
        "toddlerFit": "巨型草坪、动物围栏（羊、羊驼、猫头鹰）、微型火车（季节开放）、大量沙坑秋千，必去。",
        "difficulty": 1,
        "tags": ["室外", "半日游", "动物相关", "放电", "推车友好"]
    },
    {
        "name": "Baldeneysee 湖边喂鸭子",
        "location": "Essen 南部",
        "months": ["Feb", "Mar", "Apr", "May", "Sep", "Oct"],
        "type": "本地/周边",
        "reason": "带娃贴近自然、练习骑滑步车(Laufrad)的绝佳平坦路段。",
        "howToGo": "自驾 15 分钟，或 S-Bahn 到 Essen-Hügel",
        "cost": "免费",
        "budgetLevel": "低预算",
        "weather": "适合无风的晴天/阴天。",
        "toddlerFit": "极适合滑步车新手，沿湖平坦；看船看水鸟，累了沿湖有咖啡馆可以补充体力",
        "difficulty": 1,
        "tags": ["室外", "湖区", "半日游", "推车友好"]
    },
    {
        "name": "Naturzoo Rheine",
        "location": "Rheine (距 Essen 1小时 15分)",
        "months": ["Feb", "Mar", "Apr", "Sep", "Oct"],
        "type": "全德短途",
        "reason": "德国最好的自然动物园之一，猴林（猴子就在身边跑）和白鹳聚集地对幼童非常震撼。",
        "howToGo": "推荐自驾",
        "cost": "成人门票 12€ 左右",
        "budgetLevel": "低预算",
        "weather": "阴天晴天皆可，轻度户外。",
        "toddlerFit": "规模适中不累，极多互动环节，看猴子不需要隔着玻璃，2岁半孩子会极其兴奋",
        "difficulty": 2,
        "tags": ["室外", "动物相关", "放电", "推车友好", "一日游"]
    },
    {
        "name": "Mallorca (马略卡岛淡季)",
        "location": "西班牙",
        "months": ["Feb", "Mar", "Apr", "Oct"],
        "type": "欧洲飞机",
        "reason": "避开暑假人潮，初春的马略卡气温 15-20度，机票白菜价，非常适合沿海边推车散步晒太阳。",
        "howToGo": "DUS / DTM 大量直飞航班，仅需 2.5 小时。机场提车非常成熟。",
        "cost": "淡季机酒极便宜，预算控制极佳",
        "budgetLevel": "中预算",
        "weather": "温暖舒适，虽不能下海但适合晒太阳喝咖啡",
        "toddlerFit": "租个带厨房的家庭酒店，每天去没人的沙滩挖沙",
        "difficulty": 3,
        "flyNotes": "2.5小时飞行极度舒适，对于第一次带幼童坐飞机的家庭来说是最佳演练场地。",
        "tags": ["室外", "海边", "躺平", "温暖避寒", "飞行友好"]
    },

    # ---- 3月 ----
    {
        "name": "Irrland 农场游乐园",
        "location": "Kevelaer (荷德边境，距 Essen 约 45 分钟)",
        "months": ["Mar", "Apr", "May", "Aug", "Sep", "Oct"],
        "type": "本地/周边",
        "reason": "性价比之神，规模巨大的草堆、拖拉机、滑梯、水垫子农场主题乐园，春季开园必去。",
        "howToGo": "强推自驾",
        "cost": "门票仅 8-10€",
        "budgetLevel": "低预算",
        "weather": "晴天阴天，注意防泥巴",
        "toddlerFit": "就是为了低龄儿童设计的，跳草垛，坐塑料车跑，玩沙子，可以耗掉无限体力",
        "difficulty": 2,
        "tags": ["室外", "放电", "农场", "一日游"]
    },
    {
        "name": "Gittis Streichelzoo & Gelsenkirchen Nordsternpark",
        "location": "Gelsenkirchen",
        "months": ["Mar", "Apr", "May", "Jun", "Jul"],
        "type": "本地/周边",
        "reason": "春天天气回暖，去免费的北极星公园走过大桥看船，再顺路在小型儿童农场喂羊。",
        "howToGo": "自驾 15 分钟",
        "cost": "免费",
        "budgetLevel": "低预算",
        "weather": "晴天室外",
        "toddlerFit": "有很大的儿童游乐区可以玩水和沙，宽阔的平地适合推车和滑步车",
        "difficulty": 1,
        "tags": ["室外", "动物相关", "半日游", "推车友好"]
    },
    {
        "name": "Zeeland (荷兰海兰省)",
        "location": "荷兰西南部沿海",
        "months": ["Mar", "Apr", "May"],
        "type": "全德短途",
        "reason": "极度适合初春吹海风吃海鲜，荷兰的基础设施对推车和家庭极为友好。",
        "howToGo": "从 Essen 自驾约 3 小时直达",
        "cost": "荷兰住宿稍贵，超市采购回度假屋做饭最佳",
        "budgetLevel": "中预算",
        "weather": "海风大，注意防风保暖；有阳光时非常舒服",
        "toddlerFit": "荷兰海边极其平坦，推Stroller完全无压力，大量家庭度假村(Roompot/Landal)设施完善",
        "difficulty": 2,
        "tags": ["室外", "海边", "自驾友好", "推车友好", "需要过夜"]
    },

    # ---- 4月 ----
    {
        "name": "Ketteler Hof",
        "location": "Haltern am See (距 Essen 40 分钟)",
        "months": ["Apr", "May", "Jun", "Jul", "Aug", "Sep"],
        "type": "本地/周边",
        "reason": "北威州最强的体力放电游乐场，巨大的户外木制攀爬网和室内大型乐园。",
        "howToGo": "自驾直达",
        "cost": "门票 16€",
        "budgetLevel": "低预算",
        "weather": "全天候 (有极大的室内馆作为保底)",
        "toddlerFit": "2岁半可以玩低龄沙区、水区、小火车和部分室内馆",
        "difficulty": 2,
        "tags": ["室外", "室内", "放电", "一日游"]
    },
    {
        "name": "Dortmund Westfalenpark",
        "location": "Dortmund",
        "months": ["Apr", "May", "Oct"],
        "type": "本地/周边",
        "reason": "春天看花，缆车和观光小火车绝对是2岁半的最爱。",
        "howToGo": "自驾 30 分钟 或 火车直达 Dortmund。",
        "cost": "门票极便宜",
        "budgetLevel": "低预算",
        "weather": "晴天/阴天",
        "toddlerFit": "坐小火车、玩儿童游乐区，路面宽阔",
        "difficulty": 1,
        "tags": ["室外", "日游", "推车友好"]
    },
    {
        "name": "Keukenhof 库肯霍夫公园 (郁金香季)",
        "location": "荷兰 Lisse (距 Essen 2.5 小时)",
        "months": ["Apr"],
        "type": "全德短途",
        "reason": "每年只有 4月 左右开园，大面积郁金香花海，极其适合拍照记录宝宝成长。",
        "howToGo": "建议自驾或跟团，车程约2.5小时",
        "cost": "门票 20€左右 + 停车费",
        "budgetLevel": "中预算",
        "weather": "晴天最佳",
        "toddlerFit": "推车友好度 100%，花色彩鲜艳刺激视觉，还有个小动物农场和风车",
        "difficulty": 3,
        "tags": ["室外", "推车友好", "一日游", "周末游"]
    },
    {
        "name": "Faro / Algarve (葡萄牙阿尔加维)",
        "location": "葡萄牙南部",
        "months": ["Apr", "May", "Sep", "Oct"],
        "type": "欧洲飞机",
        "reason": "欧洲最佳家庭海滩之一，4月微温避开旺季，物价亲民。",
        "howToGo": "DUS 飞 Faro 约 3 小时。机场提车非常方便。",
        "cost": "物价较低，海鲜和在外就餐不心疼",
        "budgetLevel": "中预算",
        "weather": "20-24度，温和多阳光",
        "toddlerFit": "沙质细腻，租个带泳池的 Airbnb 或 resort，每天节奏就是睡觉-沙滩挖沙-吃海鲜",
        "difficulty": 3,
        "flyNotes": "3小时飞行适中，气候极为宜人，不需要适应时差",
        "tags": ["室外", "海边", "躺平", "温暖避寒", "飞行友好"]
    }
]

with open('data_part1.json', 'w', encoding='utf-8') as f:
    json.dump(destinations, f, ensure_ascii=False, indent=2)
