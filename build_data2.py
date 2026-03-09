import json
import codecs

destinations = [
    # ---- 5月 ----
    {
        "name": "Wuppertal Schwebebahn & 动物园",
        "location": "Wuppertal (距 Essen 40 分钟)",
        "months": ["May", "Jun", "Jul", "Aug", "Sep"],
        "type": "本地/周边",
        "reason": "世界上独一无二的悬挂式单轨电车，2.5岁男孩的车迷狂欢，结合沿坡而建的动物园是一日游绝配。",
        "howToGo": "从 Essen 坐火车 40 分钟直接到 Wuppertal Hbf，无缝换乘悬挂列车。比自驾更有体验感。",
        "cost": "只需买车票及动物园门票 (成人 18.5€)",
        "budgetLevel": "中预算",
        "weather": "晴天最佳，阴天也不错",
        "toddlerFit": "极速放电。悬挂电车体验满分，动物园虽然有坡度但推车友好。",
        "difficulty": 2,
        "tags": ["室外", "半日游", "动物相关", "放电", "推车友好"]
    },
    {
        "name": "Revierpark Nienhausen / Gysenberg",
        "location": "Gelsenkirchen / Herne",
        "months": ["May", "Jun", "Jul", "Aug", "Sep"],
        "type": "本地/周边",
        "reason": "如果不想出远门，鲁尔区的老牌休闲公园到了5月非常舒服，有免费的 Wasserspielplatz。",
        "howToGo": "自驾 15 分钟，停车不要钱或很低",
        "cost": "几近免费",
        "budgetLevel": "低预算",
        "weather": "只需温暖晴天",
        "toddlerFit": "带上换洗衣物毛巾玩泥池和水滑梯，周边大草坪可野餐",
        "difficulty": 1,
        "tags": ["室外", "半日游", "放电", "推车友好"]
    },
    {
        "name": "De Efteling (艾夫特琳童话乐园)",
        "location": "荷兰 Kaatsheuvel (距 Essen 1.5-2 小时)",
        "months": ["May", "Jun", "Sep", "Oct"],
        "type": "全德短途",
        "reason": "欧洲最棒的童话主题乐园，比迪士尼更梦幻且适合低龄儿童，物价也比迪士尼人道。",
        "howToGo": "自驾直达",
        "cost": "门票 40-50€/人，园内餐饮合理",
        "budgetLevel": "中预算",
        "weather": "一定要晴天或多云去，避免大雨",
        "toddlerFit": "童话森林 (Sprookjesbos) 是神作，推车走在森林里看各种真实会动的童话场景，大量慢速低龄游乐设施",
        "difficulty": 3,
        "tags": ["室外", "一日游", "周末游", "推车友好"]
    },
    {
        "name": "Burgas / Varna (保加利亚黑海边)",
        "location": "保加利亚 (黑海之滨)",
        "months": ["May", "Jun", "Sep"],
        "type": "欧洲飞机",
        "reason": "性价比极高的 All-Inclusive (全包度假村) 目的地。不用做饭，彻底躺平。",
        "howToGo": "距 DTM/DUS 约 2.5 小时直飞。非常推荐机场大巴直达度假区。",
        "cost": "相比西班牙/希腊，只需半价即可享受 4星级全包家庭酒店。",
        "budgetLevel": "低预算",
        "weather": "初夏 25度 刚刚好",
        "toddlerFit": "选择有 Kinder-pool 和游乐场的星级酒店，饿了随时去餐吧吃东西，简直是带娃天堂",
        "difficulty": 2,
        "flyNotes": "飞行短，落地基本纯躺，极大避免带娃路途崩溃",
        "tags": ["室外", "海边", "躲避阴冷", "躺平", "飞行友好"]
    },

    # ---- 6月 ----
    {
        "name": "Sea Life Oberhausen & Centro",
        "location": "Oberhausen (距 Essen 15 分钟)",
        "months": ["Jun", "Jul", "Aug", "Jan", "Nov", "Dec"],
        "type": "本地/周边",
        "reason": "室内水族馆 + 超大型室内游乐场 Legoland Discovery/Centro 综合体。无论下雨还是烈日都完美适配。",
        "howToGo": "自驾 15 分钟，Centro 海量免费停车位",
        "cost": "门票稍贵 (网上联票)，可考虑充值年卡",
        "budgetLevel": "中预算",
        "weather": "全天候（躲避暴雨绝佳）",
        "toddlerFit": "光影隧道和玻璃水族箱对视觉吸引极大；周边配套餐馆、母婴室极度完善；累了随时撤退",
        "difficulty": 1,
        "tags": ["室内", "动物相关", "推车友好", "半日游"]
    },
    {
        "name": "Schloss Beck 亲子游乐园",
        "location": "Bottrop (与 Movie Park 紧邻)",
        "months": ["Jun", "Jul", "Aug"],
        "type": "本地/周边",
        "reason": "专门针对低龄 (3-8岁) 的老派游乐场，没有Movie Park的喧闹，但有无死角的低龄设施。",
        "howToGo": "自驾 20 分钟",
        "cost": "15€左右",
        "budgetLevel": "低预算",
        "weather": "需要晴天",
        "toddlerFit": "各种投币式骑乘玩具(已含门票内)、旋转木马、温和过山车、树林里的木头滑梯",
        "difficulty": 1,
        "tags": ["室外", "放电", "一日游", "推车友好"]
    },
    {
        "name": "Trier & Mosel 特里尔摩泽尔河谷",
        "location": "Trier/Mosel (距 Essen 2.5 小时)",
        "months": ["Jun", "Jul", "Aug", "Sep"],
        "type": "全德短途",
        "reason": "带娃的轻旅行，沿河风景优美，可以坐游船，不用爬山。",
        "howToGo": "自驾走 A1，沿途路况不错",
        "cost": "中等 (当地酒庄、民宿众多)",
        "budgetLevel": "中预算",
        "weather": "晴天或薄云最佳",
        "toddlerFit": "特里尔市中心黑化门附近步行街推车散步；坐摩泽尔河平稳游船吹风，孩子通常很喜欢水面",
        "difficulty": 2,
        "tags": ["室外", "周末游", "推车友好", "躺平"]
    },
    {
        "name": "Sardinien 撒丁岛 (Alghero 或 Olbia)",
        "location": "意大利",
        "months": ["Jun", "Sep"],
        "type": "欧洲飞机",
        "reason": "被称为欧洲的加勒比，拥有果冻海。6月海水已暖但不至于太晒太挤。",
        "howToGo": "CGN 或 DUS 飞往 Olbia/Cagliari，约 2 小时",
        "cost": "机票中等，租车+住宿略高",
        "budgetLevel": "稍高预算",
        "weather": "地中海初夏，舒适且水温刚好",
        "toddlerFit": "极浅的海滩对幼儿游泳/涉水极度友好，必须租车，找一个固定住宿，减少搬迁",
        "difficulty": 3,
        "flyNotes": "撒丁岛基建较欧洲大陆略旧，必须带安全座椅并且尽量减少跑景点，以单海滩躺平为主",
        "tags": ["室外", "海边", "躺平", "飞行友好"]
    },

    # ---- 7月 ----
    {
        "name": "Landschaftspark Duisburg-Nord",
        "location": "Duisburg",
        "months": ["Jul", "Aug"],
        "type": "本地/周边",
        "reason": "夏天傍晚去钢铁公园非常凉快，有给孩子玩沙玩的滑梯，或者晚上看灯光。",
        "howToGo": "自驾 25 分钟，停车免费且好找",
        "cost": "免费入园",
        "budgetLevel": "低预算",
        "weather": "傍晚凉爽去最佳，白天会比较晒",
        "toddlerFit": "推车友好，工业风废土可以激起巨大好奇心，适合半躺平乱逛",
        "difficulty": 1,
        "tags": ["室外", "半日游", "推车友好"]
    },
    {
        "name": "Kemnader See 划船与环湖小火车",
        "location": "Bochum边界",
        "months": ["May", "Jun", "Jul", "Aug"],
        "type": "本地/周边",
        "reason": "夏天很舒服的近水休闲地，有大量家庭踩脚踏船",
        "howToGo": "自驾 25 分钟",
        "cost": "仅需租船费",
        "budgetLevel": "低预算",
        "weather": "夏季晴天",
        "toddlerFit": "让孩子穿救生衣坐在脚踏船(Tretboot)里，家长踩，孩子喂鸭子。",
        "difficulty": 1,
        "tags": ["室外", "湖区", "半日游"]
    },
    {
        "name": "Eifel Nationalpark",
        "location": "Aachen南部 (距 Essen 1.5 - 2 小时)",
        "months": ["Jul", "Aug", "Sep"],
        "type": "全德短途",
        "reason": "夏季避暑的森林秘境，短途亲子轻徒步和看野生鹿的好去处。",
        "howToGo": "强推自驾，只有自驾方便",
        "cost": "住林中小屋/特色木屋约 150€/晚",
        "budgetLevel": "中预算",
        "weather": "晴天进山最佳，树荫多极凉快",
        "toddlerFit": "挑极其平缓的环湖步道 (如 Rursee)，用推车或背带，呼吸新鲜空气，带孩子接近纯自然",
        "difficulty": 3,
        "tags": ["室外", "山地", "自驾友好", "推车友好", "周末游"]
    },
    {
        "name": "Norwegen (奥斯陆/卑尔根)",
        "location": "挪威",
        "months": ["Jul", "Aug"],
        "type": "欧洲飞机",
        "reason": "在北威州夏季最热的一周前往挪威避暑，空气绝佳，峡湾游船极稳。",
        "howToGo": "DUS 飞 Oslo 约 2 小时",
        "cost": "挪威整体物价极高，去超市采购可以节约",
        "budgetLevel": "稍高预算",
        "weather": "凉爽，最高 20度，需带春秋装",
        "toddlerFit": "北欧的母婴设施 (包括火车上的家庭车厢、无处不在的推车坡道、母婴室) 是全球顶尖级别，带娃绝不崩溃。",
        "difficulty": 2,
        "flyNotes": "极度舒适，北欧的机场设施是对背带和推车家长最大的安慰。",
        "tags": ["室外", "躲避阴冷", "山地", "海边", "温馨飞行"]
    },

    # ---- 8月 ----
    {
        "name": "Wasserski Wedau (Blue Beach)",
        "location": "Duisburg 湖边 沙滩人造浴场",
        "months": ["Jul", "Aug"],
        "type": "本地/周边",
        "reason": "如果没有去海边，可以在 Duisburg 六湖区找到人工白沙滩的 Beach Club，极具度假风。",
        "howToGo": "自驾 30 分钟",
        "cost": "需要付少量入场费或饮品",
        "budgetLevel": "中预算",
        "weather": "艳阳天去最好，当做海边平替",
        "toddlerFit": "大人喝咖啡，小孩挖沙玩水，注意防晒即可。",
        "difficulty": 1,
        "tags": ["室外", "半日游", "海边", "躺平"]
    },
    {
        "name": "Tierpark Bochum",
        "location": "Bochum (距 Essen 15 分钟)",
        "months": ["May", "Jun", "Jul", "Aug", "Sep", "Oct"],
        "type": "本地/周边",
        "reason": "除了Zoom，Bochum这个小型动物园极大程度上弥补了Zoom耗时长的缺点，可以2小时刷完",
        "howToGo": "自驾或火车极近",
        "cost": "极低",
        "budgetLevel": "低预算",
        "weather": "晴天阴天皆可",
        "toddlerFit": "对幼童非常友好，没有过大高低落差，小型游乐场和企鹅馆极赞",
        "difficulty": 1,
        "tags": ["室外", "半日游", "动物相关", "推车友好"]
    },
    {
        "name": "Münster & Allwetterzoo",
        "location": "明斯特 (距 Essen 1小时)",
        "months": ["Jul", "Aug", "Sep"],
        "type": "全德短途",
        "reason": "号称全天候动物园，长廊遮阳挡雨。古城骑自行车氛围极大，非常适合家庭周末轻度游。",
        "howToGo": "火车直达非常方便 (区域快车)，或自驾 1 小时。",
        "cost": "可高可低",
        "budgetLevel": "中预算",
        "weather": "夏季无论晴天或突然雷阵雨都能应付。",
        "toddlerFit": "动物园里的长廊很绝；周边有超大湖面可作为散步基地。明斯特租个带拖车的自行车 (Fahrradanhänger) 带娃非常安逸",
        "difficulty": 1,
        "tags": ["室外", "动物相关", "周末游", "推车友好"]
    },
    {
        "name": "Kopenhagen 哥本哈根",
        "location": "丹麦",
        "months": ["Jul", "Aug"],
        "type": "欧洲飞机",
        "reason": "夏天的哥本哈根是神一样的存在，极其松弛，且拥有历史悠久的趣伏里游乐园。",
        "howToGo": "DUS 飞 CPH 约 1.5 小时，地铁从机场进城极方便",
        "cost": "物价偏高，机票极近极便宜",
        "budgetLevel": "稍高预算",
        "weather": "20-22度黄金体感，夏天很舒服",
        "toddlerFit": "童话王国的基建无敌友好。坐观光游船不累；到处是水和绿地，治安极好。",
        "difficulty": 2,
        "flyNotes": "极短途飞行，出入机场动线顺滑，推车全程通畅。",
        "tags": ["室外", "躲避阴冷", "周末游", "温馨飞行"]
    }
]

with open('data_part2.json', 'w', encoding='utf-8') as f:
    json.dump(destinations, f, ensure_ascii=False, indent=2)
