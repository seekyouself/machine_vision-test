"""Chinese lettering for the city areas: every sign, board, label, note and wall writing of the rooms registered through rooms_bw_city.reg.
The rooms keep short English keys in their code; the words painted in the pictures come from the table below. Unknown keys are written to pv/zh_missing.txt."""
import math
import re
import sys
from pathlib import Path

import bpy
import interiors as I
import kit
from kit import MATS, new_mat
from mathutils import Matrix

HEI = "/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc"
ZH = {
    # city hospital
    "WARD 1 EMERGENCY": "一病区  急诊", "WAITING HALL": "候诊大厅", "NURSES": "护士值班室", "RECORDS": "病案室", "OUTPATIENTS": "门诊大厅", "CHAPEL": "祈祷室", "DISPENSARY": "发药处", "ELEVATOR": "电梯", "LINEN": "被服间", "BATH": "浴室", "STAFF": "工作人员专用", "TOILET": "卫生间", "AMBULANCES": "救护车入口",
    "SOILED UTILITY": "污物间", "RESUSCITATION": "抢救区", "OPERATING THEATRE": "手术室", "WARD 2": "二病区", "WARD 3 CLOSED": "三病区  封闭", "PHARMACY": "药房", "COMPOUNDING": "配药间", "LABORATORY": "化验室", "X-RAY": "X 光室", "STERILIZING": "消毒室", "ISOLATION": "隔离病房", "DIRECTOR": "院长室", "MORGUE": "太平间", "STORES": "库房", "COLD ROOM": "冷藏间", "GOODS LIFT": "货梯", "SWITCH ROOM": "配电间",
    "< EMERGENCY": "←  急诊", "< STAIR A WARDS": "←  西楼梯   病房", "OUTPATIENTS >": "门诊大厅  →", "WAITING HALL <": "←  候诊大厅", "STAIR B CLOSED": "东楼梯   停用",
    "QUIET": "静", "THE PATIENT IN THE\nNEXT ROOM IS\nLISTENING": "隔壁的病人\n听得见你\n说的每一句话", "Blackwater City Hospital": "黑水市市立医院", "WASH YOUR HANDS": "请 洗 手", "30 SECONDS. EVERY PATIENT.": "每看一位病人，洗满三十秒", "ASK FOR YOUR FREE": "本月免费接种", "AUTUMN SHOT": "秋季针剂", "KRONOS PHARMACEUTICALS": "克洛诺斯制药",
    "IN CASE OF FIRE": "火警疏散示意图", "you are here": "您在这里", "NIGHT DUTY 27 SEP": "夜班表   9 月 27 日", "Ward 1 May, Ruth": "一病区    梅、露丝", "Ward 2 Ivy": "二病区    艾薇", "Ward 3 Joan - sick": "三病区    琼（病了）", "Theatre Dr. Lind": "手术室    林德医生", "X-ray closed": "X 光室    停诊", "Records nobody": "病案室    没人", "Stair B KEEP SHUT": "东楼梯    别开门", "Bodies corridor E": "遗体      停东走廊",
    "TRIAGE": "分诊标签", "GREEN walk": "绿  自己能走", "YELLOW wait": "黄  可以等", "RED now": "红  立刻处理", "BLUE call Kronos": "蓝  打给克洛诺斯",
    "EMERGENCY 27 SEP": "急诊   9 月 27 日", "1 Linden bitten arm": "1 床  林登    手臂咬伤", "2 no name fever 42": "2 床  无名氏  高烧 42 度", "3 Okafor BLUE - collected": "3 床  奥卡福  蓝  已被接走", "4 Ruth bitten 23:10": "4 床  露丝    23:10 被咬", "5 -----": "5 床  ————", "morgue full, use corridor E": "太平间满了，停东走廊", "no ambulances after 02:00": "两点以后没有救护车", "WHO IS LEFT?": "还剩谁？",
    "BLACKWATER CITY HOSPITAL": "黑水市市立医院", "BUILT WITH THE GENEROSITY OF": "本院承蒙以下单位捐建", "KRONOS": "克洛诺斯", "PHARMACEUTICALS - 1991": "制药公司   一九九一年", "HEALTHY WATER HEALTHY CITY": "好水   好城   好身体",
    "3 ISOLATION THEATRE DIRECTOR": "3 楼   隔离病房   手术室   院长室", "2 WARDS LABORATORY DISPENSARY": "2 楼   病房   化验室   药房   X 光室", "1 EMERGENCY RECORDS X-RAY": "1 楼   急诊   门诊   候诊大厅   病案室", "B MORGUE COLD STORE": "地下   太平间   冷库   库房",
    "FREE HEALTH CHECK": "免费体检", "DRINK TWO GLASSES\nBEFORE YOU COME": "来之前\n请先喝两杯自来水", "BLOOD TEST: FREE": "抽血化验：免费", "KRONOS CARES": "克洛诺斯关心您", "every Saturday": "每周六",
    "SPINNING": "正在离心", "8 minutes.\nIt sings on E flat.\nWhen it stops,\nSO DO YOU.": "要八分钟。\n它会一直叫。\n它一停，\n你也停下别动。", "she is above us - May": "她就在我们头顶上   梅",
    "FOR THE CURE": "解药的配法", "all three together: 9 drops": "三样加起来：9 滴", "base is ALWAYS the smallest": "底液永远最少", "stabiliser = base + ?": "稳定剂 ＝ 底液 ＋ ？", "antibody = the rest": "抗体 ＝ 剩下的",
    "To whoever comes next": "给下一个走到这里的人", "you have hours, not minutes.": "你还有几个钟头，别慌。", "base - records, cold box\nstabiliser - dispensary\nantibody - the wards": "底液    病案室的冷柜\n稳定剂  药房\n抗体    病房", "3rd floor hears a pin drop.\nWalk. Don't run.": "三楼连针掉地上都听得见。\n慢慢走，别跑。", "- May": "梅",
    "MRS. HASKELL 301": "哈斯克尔太太   301", "blind. hears everything.": "看不见。什么都听得见。", "soft shoes only after 9 pm": "晚上九点以后只穿软底鞋", "husband visits every night 10:15": "丈夫每晚 10:15 来",
    "CITY HOSPITAL 1991": "市立医院   一九九一", "COLD STORE": "冷库", "GOODS LIFT 20 T": "货梯   载重 20 吨", "KRONOS STAFF ONLY - BLUE CARD": "仅限克洛诺斯员工   刷蓝卡", "SUSPENSION": "停职单", "Officer E. WALKER": "警员   艾琳·沃克", "Reason:": "事由：", "make her leave town": "让她离开这座城", "disobeyed orders": "不服从命令",
    "BLOOD BANK": "血库", "CALLS": "病房呼叫", "CENTRIFUGE": "离心机", "MAY": "梅", "RUTH": "露丝", "IVY": "艾薇", "JOAN": "琼", "SEDATIVES": "镇静剂", "TRANSFER": "转院", "NOW SERVING": "正在就诊", "TICKETS": "取号", "TAKE A NUMBER": "请 取 号", "FRI 27 SEPT": "9 月 27 日", "LINDEN 27 SEP 98": "林登  98.9.27", "OKAFOR 27 SEP 98": "奥卡福  98.9.27", "NO NAME 27 SEP 98": "无名氏  98.9.27",
    "FRIDAY": "今日流食", "broth\nbread\ntap water\n(two glasses)": "清汤\n面包\n自来水\n（两杯）", "nil by mouth: 301": "301 床：禁食", "EMERGENCY": "急诊", "HALL": "大厅", "INFORMATION": "问讯处", "NIGHT NURSES": "护士值班室", "REGISTRATION": "挂号处", "TO AQUARIUM": "通往水族馆", "TO THE AQUARIUM": "通往水族馆", "WARDS": "病房", "B MORGUE": "地下  太平间", "STAIRS": "楼梯", "MIXING": "配药间", "LEVEL": "层压",
    # city, street, hotel block
    "8th free blood test\nbefore October 1": "第八次免费抽血\n请在 10 月 1 日前完成", "CONGRATULATIONS!": "恭喜！", "DELIVERIES": "送货入口", "FOUNDERS ARCADE": "奠基人拱廊", "KEEP CLEAR": "禁止停放", "KRONOS PHARMA": "克洛诺斯制药", "MARLOWE'S": "马洛餐馆", "Your family of FOUR\nhas completed 2 years\nof the Drinking Water\nWellness Programme": "您全家四口\n已坚持参加\n饮水健康计划\n满两年", "we drink with you": "我们和您喝同一杯水",
    "BLACKWATER POLICE": "黑水市警察局", "BLACKWATER POST": "黑水邮报", "HARBOR POST": "黑水邮报", "BLACKWATER TRANSIT": "黑水市公交", "HOLLIN BAY TRANSIT": "黑水市公交", "CHANNEL 6": "第六频道", "CITY HOSPITAL": "市立医院", "HEALTHIER BLACKWATER": "更健康的黑水市", "HEALTHIER HOLLIN BAY": "更健康的黑水市", "RIVER MUTUAL": "河岸互助银行", "HARBOR MUTUAL": "河岸互助银行", "RIVER LAUNDRY": "河岸洗衣店", "BAY LAUNDRY": "河岸洗衣店", "RIVERSIDE PARK": "河滨公园", "ALDER PARK": "河滨公园", "GREENWAY": "克洛诺斯", "HOLLIN BAY": "黑水市", "BLACKWATER": "黑水市", "ON THE AIR SINCE 1951": "一九五一年开播", "KITCHEN": "厨房", "NORTH SHORE": "北岸", "COLD HARBOR": "冷港", "A. KLEIN": "克莱因", "TO SERVE THE HARBOR": "为黑水市服务", "HARBOR PRECINCT": "河岸分局",
    "HOTEL": "旅馆", "ADLER": "阿德勒", "ADLER HOTEL": "阿德勒旅馆", "DINER": "餐馆", "DRUGS": "药店", "DRUG STORE": "药店", "OPEN": "营业", "CLOSED": "停业", "BAR": "酒吧", "ROOMS": "客房", "VACANCY": "有空房", "NO VACANCY": "客满", "RECEPTION": "前台", "SUBWAY": "地铁", "EXIT": "出口", "POLICE": "警察", "TAXI": "出租车", "BUS": "公交车", "PIZZA": "披萨", "LIQUOR": "酒铺", "LAUNDRY": "洗衣店", "BANK": "银行", "CINEMA": "影院", "NEWS": "新闻", "BOOKS": "书店", "TV": "电视", "RADIO": "收音机", "STREET": "街道", "OFFICE": "办公室", "PRIVATE": "闲人免进", "NO ENTRY": "禁止入内", "NO EXIT": "此路不通", "MAIL": "信件",
    # subway
    "CANNERY STREET": "罐头街", "CANNERY STREET - LINE 2": "罐头街   二号线", "DISPATCHER": "调度室", "EDDIE": "埃迪", "LOIS": "洛伊丝", "SAM": "萨姆", "EMERGENCY EXIT": "紧急出口", "EXIT 16 M": "出口  16 米", "NO ENTRY - STAIRS CLOSED": "禁止通行   楼梯封闭", "NO PASSENGERS": "不载客", "NOT IN SERVICE": "暂停服务", "R. HADDAD - RADIO REPAIR": "哈达德   修理收音机", "STABLING": "存车线", "THE RIVER FEEDS US": "这条河养活了我们", "THIRD RAIL": "第三轨", "TO RIVERSIDE PARK": "往河滨公园", "TRACTION": "牵引供电", "TURNOUTS": "道岔", "platform 1 is GONE. car won't stop by itself!": "一号站台没了。车自己停不下来！", "PLATFORM": "站台", "TUNNEL": "隧道",
    "10 s ON - 15 s OFF": "通电 10 秒   断电 15 秒", "A LEFT STABLING TRACK RIGHT MAIN": "A   左  存车线      右  正线", "B LEFT PLATFORM 1 RIGHT PLATFORM 2": "B   左  一号站台    右  二号站台", "C LEFT END WALL RIGHT LOOP": "C   左  尽头墙      右  环线", "CAR": "车厢",
    # park
    "ALL - 0600": "全体   0600", "ALL UNITS NORTH OF THE RIVER": "河北岸所有部队", "AQUARIUM": "水族馆", "ARMY AREA": "军事区", "BRING WATER": "请自带饮水", "CAMP POWER": "营地供电", "COMMAND": "指挥所", "FENCE": "电网", "FENCE IS LIVE": "电网带电", "GARDEN KEYS": "园林钥匙", "PRIORITY - CIPHER": "特急   密电", "RELIEF 7": "第七救援队", "SWITCH IN COMMAND TENT": "开关在指挥帐篷", "TAPS": "自来水总闸", "WAIT HERE FOR EVACUATION": "在此等候撤离",
    # television
    "- Doris": "多丽丝", "...YOUR WATER IS SAFE.": "……您的饮水是安全的。", "2 ANCHOR DESK": "2 主播台", "3 TAPE MACHINE": "3 磁带机", "3 takes the bottom row.\nLIGHTS NEVER NEXT TO IT.": "3 插最下面一排。\n灯光绝不能挨着它。", "AUTHORIZED STAFF": "员工通道", "BLACKWATER TONIGHT": "今晚黑水市", "BROUGHT TO YOU BY": "本节目由以下单位赞助", "CAM 2": "2 号机", "CH 6": "六频道", "Do not let them wind it\nagain, I will forget.": "别让人再上发条，\n我会忘了的。", "FRONT DESK / HANDOVER": "前台   交班", "FRONT HALL": "前厅", "GALLERY": "导播室", "GREEN ROOM": "嘉宾休息室", "H. MOSER - STATION MANAGER": "莫泽   台长", "HELP": "救命", "HELP IS ON THE WAY.": "救援正在路上。", "LEGAL": "法务", "LINES: 1 LIGHTS": "线路：1 灯光", "LOW": "低", "MID": "中", "TOP": "高", "MAKE-UP": "化妆间", "NEWSROOM": "编辑部", "NO SIGNAL": "无信号", "NO! - H.M.": "不行！   莫泽", "ON AIR": "直播中", "PATCH CARD": "接线卡", "PLEASE STAND BY": "请稍候", "PROPS": "道具间", "QUIET PLEASE": "请安静", "RED LIGHT = LIVE": "红灯亮  正在直播", "RUNDOWN - LATE NEWS": "晚间新闻   播出单", "SALES": "广告部", "SCENE LIFT - 2 TONS": "布景电梯   2 吨", "SEPT": "9 月", "SEPTEMBER / RECORD": "九月   留底", "SKYWALK TO ARCADE": "空中走廊  通往拱廊", "STAY HOME. STAY CALM.": "待在家里。保持冷静。", "Shutter code: the minute\nthe big clock stopped.": "卷帘门密码：\n大钟停下的那一刻。", "THIS STATION IS": "本台由以下单位", "TOWER": "发射塔", "TUNNEL - SIGNAL DEPT": "地道   信号科", "WARDROBE": "服装间", "WEATHER": "天气", "CLOCK": "大钟", "CLOUD": "多云", "RAIN": "有雨", "COAST": "沿岸", "CAPITAL": "首都", "LONDON": "伦敦", "BOILER": "锅炉房", "CELLAR": "地下室", "CONTROL": "控制室", "STUDIO": "演播室", "STUDIO 1": "一号演播室", "TAPES": "资料库", "LYDIA SHAW": "莉迪亚·肖", "WEEKNIGHTS AT 6 AND 11": "每晚六点和十一点", "HERE": "这里", "SHE ASKS.": "由她来问。", "SECURITY": "保安室", "ARCHIVE": "档案室", "LIFT": "电梯", "SQUAD ROOM": "刑警队", "CHIEF": "局长室", "RECRUITING": "征兵处", "BREAK ROOM": "休息室",
    # upper laboratory
    "1 CLOSE\n2 SHOWER\n3 DRAIN\n4 OPEN": "1   关门\n2   喷淋\n3   排水\n4   开门", "23:12 over the limit.\n shall we tell the waterworks?": "23:12   超标了。\n        要不要通知自来水厂？", "23:31 DO NOT TELL.\n data of this size cannot be\n had twice. watch 72 hours.": "23:31   不要通知。\n        这么大的样本不会有第二次。\n        观察 72 小时。", "23:33 can the families leave first?": "23:33   能不能先让家属走？", "23:58 WHICH FAMILIES?": "23:58   谁的家属？", "28 SEP 98 05:12": "98 年 9 月 28 日  05:12",
    "AIR GOES IN, NEVER OUT": "空气只进不出", "AIRLOCK": "气闸", "CANTEEN - YOUR OPINION": "食堂   意见簿", "CARD": "刷卡", "CLASS III": "三级", "DAYS WITHOUT ACCIDENT 0": "安全生产   0 天", "HEAD OFFICE 28 SEP 98": "总公司      98 年 9 月 28 日", "If a colleague could not finish the shower,\nplease do not open for them.": "如果同事没能洗完喷淋，\n请不要替他们开门。", "LYDIA SHAW\nBLACKWATER POST": "莉迪亚·肖\n黑水邮报", "Miss one and the door will not know you.": "漏掉一步，门就不认你。", "NEWSPAPER": "报纸", "OUTFALL 3 27 SEPTEMBER 1998": "三号排口   1998 年 9 月 27 日", "OUTFALL 3 RIVER READING": "三号排口   河水读数", "PRESS": "记者证", "SHAW, L.": "肖", "STEAM": "蒸汽", "STOCK": "毒株", "THIS HOUR. THE PASSWORD.": "这个时刻，就是密码。", "The coffee is bad.\n We changed the beans.": "咖啡很难喝。\n        我们换了咖啡豆。", "USED GLOVES": "废手套", "WELCOME TO KRONOS": "欢迎来到克洛诺斯", "Why does Dr. Klein bring his own water?\n Personal habit.": "克莱因博士为什么自己带水？\n        个人习惯。", "Why does everybody bring\ntheir own water now?": "为什么现在大家\n都自己带水了？", "corridor > anteroom > chamber": "走廊  →  缓冲间  →  舱室", "effects on table 2": "随身物品在 2 号桌", "every door: 25 lower": "每过一道门：低 25", "peak 1:": "峰 1：", "so I see it every time.": "这样我每次都看得见。", "the corridor starts at 25": "走廊从 25 起算",
    "ANTEROOM": "缓冲间", "ANTEROOM -50": "缓冲间   -50", "ATRIUM": "中庭", "CANTEEN": "食堂", "STAFF CANTEEN": "员工食堂", "CHAMBER": "舱室", "CHAMBER -75": "舱室   -75", "CHEMICAL SHOWER 7 MINUTES": "化学喷淋   7 分钟", "CORRIDOR": "走廊", "CRYO": "低温库", "CRYO WING": "低温区", "DR. KLEIN": "克莱因博士", "DRAIN": "排水", "EVACUATION LIST": "撤离名单", "EXIT TO ATRIUM": "出口   通往中庭", "FEEL LIKE YOURSELF AGAIN.": "找回原来的自己。", "FOUR DIGITS": "四位数字", "GLASSHOUSE": "温室", "GOLD CARD WILL BE ISSUED": "将发给金卡", "GOODS INTAKE": "收货处", "HIGH CONTAINMENT": "高等级隔离区", "INNER DOOR LOCKED": "内门已锁", "INSERT ORIGINAL STOCK": "请放入原始毒株", "K-SERIES ANALYSER": "K 系列分析仪", "KANE CLEAN-UP TEAM": "凯恩   清理组", "KRONOS RESEARCH": "克洛诺斯研究所", "KRONOS B2": "克洛诺斯   地下二层", "GREENWAY B4": "克洛诺斯   地下四层", "KRONOS PHARMACEUTICALS 1991": "克洛诺斯制药   一九九一", "LEVEL 3 - GOLD CARD": "三级   金卡", "LOBBY": "大堂", "NOT TO BE COLLECTED": "不得收回", "PATIENTS ONLY": "仅限受试者", "PIER LIFT": "码头电梯", "PROJECT LIAISON": "项目联络人", "S U B M A R I N E": "潜 艇", "SERVICE": "检修通道", "SHAFT": "竖井", "SHOWER": "喷淋间", "SPECIMEN HALL": "标本厅", "SPECIMENS": "标本", "STAFF LIFT": "员工电梯", "STOCK K": "K 毒株", "SUBJECTS ONLY": "仅限受试者", "SUIT AIR": "防护服供气", "SUIT ROOM": "防护服更衣室", "SUITS": "防护服", "TANK 2": "2 号罐", "TANK HALL": "培养罐大厅", "THE FIRST CONSENT WAS TYPED ON THIS MACHINE": "第一份同意书就是用这台机器打的", "VOLUNTARY REGISTRATION": "志愿者登记处", "WARD": "病房", "WATER IS FREE": "饮水免费", "WE GO HOME HEALTHY.": "健健康康回家。", "YOUR NAME IS ENOUGH": "签个名字就行", "CLOSE": "关门", "LEVEL -60": "压力  -60",
}
_key = lambda s: "\n".join(re.sub(r"\s+", " ", q).strip() for q in s.split("\n"))
ZH = {_key(k): v for k, v in ZH.items()}
PARTS = sorted((k for k in ZH if len(k) > 3 and "\n" not in k), key=len, reverse=True)
KEEP = re.compile(r"[A-Z]{1,2}|[A-Z]-[A-Z]|[a-z]|ICU|BSL|USB")
_missing = set()


def tr(s):
    """Chinese for a key; longer strings are put together from the parts that are known."""
    if not re.search(r"[A-Za-z]{2}", s):
        return s
    k = _key(s)
    if k in ZH:
        return ZH[k]
    for lead in re.findall(r"^[\s\d.:<>-]+", k):
        if k[len(lead):] in ZH:
            return lead + ZH[k[len(lead):]]
    for p in PARTS:
        if p in k:
            k = k.replace(p, ZH[p])
    if re.search(r"[A-Za-z]{3}", k) and s not in _missing:
        _missing.add(s)
        try:
            with open(Path(kit.ASSETS).parent / "pv" / "zh_missing.txt", "a") as f:
                f.write(repr(s) + "\n")
        except OSError:
            pass
    return k


# ---------------------------------------------------------------- flat prints
def pil(kind, size):
    from PIL import ImageFont
    p = kit.ASSETS.parent / "fonts" / "ttf" / "serif_sc.ttf"
    return ImageFont.truetype(str(p) if kind in ("serif", "type") and p.exists() else HEI, size)


class Draw:
    """ImageDraw that writes the Chinese words in the space the English ones would take."""

    def __init__(self, d):
        self._d = d

    def __getattr__(self, n):
        return getattr(self._d, n)

    def _put(self, xy, s, font=None, **k):
        z = tr(s)
        if z != s and font is not None:
            kind = "serif" if re.search(r"serif|type", str(getattr(font, "path", ""))) and not re.search("[←→]", z) else "sans"
            old = max(self._d.textlength(q, font=font) for q in s.split("\n"))
            size = round(font.size * 1.06)
            f = pil(kind, size)
            new = max(self._d.textlength(q, font=f) for q in z.split("\n"))
            if new > old * 1.04:
                size = max(round(size * old * 1.04 / new), round(font.size * .62))
            font = pil(kind, size)
            if "spacing" in k:
                k["spacing"] = round(k["spacing"] * 1.1)
            if kind == "sans" and size > 24:
                k.setdefault("stroke_width", max(1, size // 34)), k.setdefault("stroke_fill", k.get("fill"))
        (self._d.multiline_text if "\n" in z else self._d.text)(xy, z, font=font, **{a: b for a, b in k.items() if "\n" in z or a not in ("spacing", "align")})

    def text(self, xy, s, *a, **k):
        self._put(xy, s, **k)

    def multiline_text(self, xy, s, *a, **k):
        self._put(xy, s, **k)


# ---------------------------------------------------------------- raised letters
_font = []


def text(F, s, size, mat, neon=False, depth=0.03):
    z = tr(s)
    if z == s:
        return kit.text(F, s, size, mat, neon, depth)
    if not _font:
        _font.append(bpy.data.fonts.load(HEI, check_existing=True))
    en = max(len(q) for q in s.split("\n")) * .66
    zh = max(sum(1.0 if ord(c) > 0x2000 else .5 for c in q) for q in z.split("\n"))
    c = bpy.data.curves.new("text", "FONT")
    c.body, c.size, c.align_x, c.align_y, c.font = z, size * min(1.25, max(.62, en / max(zh, .5))), "CENTER", "CENTER", _font[0]
    if neon:
        c.fill_mode, c.bevel_depth, c.bevel_resolution = "NONE", .013, 2
    else:
        c.extrude, c.offset = depth, size * .012
    return kit.add("text", c, F @ Matrix.Rotation(math.pi / 2, 4, "X"), mat)


# ---------------------------------------------------------------- the common signs and wall writings, in our own words
INK, CR, RD, BL = "#1a1c1c", "#e8e0c8", "#94221a", "#1a3460"
SIGNS = {                                                                      # name: size, ground, rows (x, y, text, kind, size, colour)
    "sg_volt": ((520, 620), "#be942a", ((260, 150, "电", "sans", 170, INK), (260, 380, "高压危险", "sans", 104, INK), (260, 520, "闲人勿近", "sans", 62, INK))),
    "sg_pharmacy": ((900, 240), "#d8d4bf", ((450, 120, "药  房", "sans", 150, "#24604c"),)),
    "sg_theatre": ((1100, 280), "#94221a", ((550, 100, "手 术 室", "sans", 120, CR), (550, 218, "手术中  请勿入内", "sans", 52, CR))),
    "sg_triage": ((520, 700), "#ddd6be", ((260, 80, "分诊处", "sans", 84, INK), (260, 320, "红    没床了\n黄    睡走廊\n绿    回家去\n黑    送祈祷室", "serif", 44, INK), (260, 580, "祈祷室也满了", "sans", 58, RD))),
    "sg_floors": ((640, 860), "#24403c", ((320, 90, "楼层索引", "sans", 72, CR), (320, 280, "3  隔离  手术  院长", "sans", 46, CR), (320, 420, "2  病房  化验  药房", "sans", 46, CR), (320, 560, "1  急诊  门诊  候诊", "sans", 46, CR), (320, 700, "地下  太平间  冷库", "sans", 46, CR))),
    "sg_duty": ((900, 640), "#e0d8c2", ((450, 70, "夜班   9 月 27 日", "serif", 58, INK), (450, 330, "黑尔        前台\n奥尔蒂斯    拘留室\n布兰特      17 号车\n米罗        证物室\n科瓦奇      医院", "serif", 46, INK), (450, 575, "没有人来接班", "serif", 54, RD))),
    "sg_exit": ((700, 240), "#141416", ((350, 120, "←  往河滨公园", "sans", 82, CR),)),
    "sg_evac": ((620, 860), "#ddd6be", ((310, 130, "撤离点", "sans", 120, RD), (310, 520, "妇女儿童先上车\n\n每人限带一个包\n\n被咬的不收\n没有例外", "serif", 52, INK))),
    "sg_park": ((900, 360), "#263828", ((450, 135, "河滨公园", "serif", 140, "#c4ac6e"), (450, 280, "日落闭园", "serif", 56, "#c4ac6e"))),
    "sg_routemap": ((1500, 180), "#ddd6be", ((750, 36, "二号线", "sans", 40, INK), *(t for i, n in enumerate(("码头", "罐头街", "河滨公园", "市立医院", "自来水厂", "北岸")) for t in ((150 + i * 240, 94, "●", "sans", 44, BL), (150 + i * 240, 148, n, "sans", 32, INK))))),
    "sg_ad": ((1100, 620), "#34544a", ((400, 230, "找回\n原来的自己。", "serif", 100, CR), (550, 540, "克洛诺斯   为了更健康的黑水市", "sans", 44, CR))),
    "sg_ad2": ((1100, 620), "#6c4626", ((550, 220, "阿德勒旅馆", "serif", 140, CR), (550, 400, "间间客房都看得见河", "serif", 60, CR))),
    "sg_line": ((1500, 260), "#1a3460", ((140, 128, "②", "sans", 170, "#c49628"), (820, 128, "罐 头 街", "sans", 140, CR))),
    "sg_subway": ((900, 260), "#1a3460", ((140, 128, "②", "sans", 170, "#c49628"), (560, 128, "地  铁", "sans", 140, CR))),
    "sg_wanted": ((620, 860), "#d8cfb2", ((310, 90, "通  缉", "sans", 110, RD), (310, 480, "若见此人\n请勿靠近\n\n立即拨打\n黑水市警察局", "serif", 60, INK))),
    "sg_ward": ((900, 260), "#325c5c", ((450, 90, "三病区", "sans", 110, CR), (450, 200, "隔离   谢绝探视", "sans", 50, CR))),
    "sg_emergency": ((1100, 220), "#94221a", ((550, 110, "急  诊  →", "sans", 130, CR),)),
    "sg_quarantine": ((760, 540), "#bc9222", ((380, 160, "▲", "sans", 200, INK), (380, 340, "隔离封锁", "sans", 100, INK), (380, 450, "禁止入内", "sans", 66, INK))),
    "sg_morgue": ((700, 240), "#20262a", ((350, 120, "太平间", "sans", 130, CR),)),
    "sg_ambul": ((900, 170), "#94221a", ((450, 85, "救护车入口", "sans", 100, CR),)),
    "sg_agnes": ((1500, 260), "#16302e", ((750, 130, "黑水市市立医院", "serif", 150, "#e8d9ae"),)),
    "sg_records": ((800, 200), "#221e1c", ((400, 100, "刑警队   拘留室", "serif", 76, CR),)),
    "sg_parking": ((900, 260), "#1a3460", ((130, 128, "P", "sans", 170, CR), (560, 128, "停车场", "sans", 140, CR))),
    "sg_level": ((520, 620), "#be942a", ((260, 250, "P2", "sans", 300, INK), (260, 520, "出口坡道封闭", "sans", 52, INK))),
    "sg_greenway": ((1100, 300), "#124232", ((550, 115, "克洛诺斯", "serif", 150, CR), (550, 240, "制药研究所   地下四层", "sans", 48, CR))),
    "sg_bio": ((560, 640), "#be942a", ((280, 200, "危", "sans", 220, INK), (280, 450, "四级防护区", "sans", 84, INK), (280, 560, "必须穿防护服", "sans", 50, INK))),
    "sg_sewer": ((760, 300), "#aaa492", ((380, 100, "3 号渠", "sans", 110, INK), (380, 220, "闲人免进", "sans", 52, RD))),
    "sg_basin": ((1000, 260), "#aaa492", ((500, 90, "沉淀池", "sans", 110, INK), (500, 200, "禁止游泳   禁止吸烟", "sans", 50, RD))),
    "sg_pier": ((1300, 340), "#18304e", ((290, 170, "3 号码头", "sans", 120, CR), (910, 170, "黑水市\n渡轮公司", "serif", 76, CR))),
}
NOTES = {"doc0": "处方笺\n\n每日三次\n每次一片\n多喝自来水\n\n\n医师签名", "doc1": "通  知\n\n夜间停水\n请提前接好\n饮用水\n\n市政厅", "doc2": "化验报告\n\n白细胞   偏高\n体温     偏高\n心率     偏高\n\n建议：转院", "doc3": "交接记录\n\n三点  安静\n四点  安静\n五点  有响动\n六点"}
WALL = {"w_dontopen": "别开门\n里面是死人", "w_help": "救命\n还有六个活人", "w_nobeds": "没有床位了", "w_god": "神已经\n坐车走了", "w_theyhear": "它们听得见", "w_sorry": "对不起\n安娜", "w_lied": "他们骗了我们", "w_down": "别往\n下走", "w_notsleep": "它们\n不睡觉", "w_bitten": "被咬的 →", "w_clear": "28/9\n已搜\n0 人", "w_let": "放我出去", "w_mom": "妈  我们去\n公园了", "w_ran": "他们把我们锁在里面", "w_quiet": "别出声\n她在听",
        "w_hold": "顶住\n这扇门", "w_boat": "天亮有船", "w_voss": "沃斯早就知道", "w_nohelp": "不会有人\n来救了", "w_water": "在水里", "w_forgive": "饶恕我们"}


def _fresh(p):
    return p.exists() and p.stat().st_mtime > Path(__file__).stat().st_mtime


def _sign(name, size, bg, rows):
    from PIL import Image, ImageDraw
    p = I.PRINTS / f"zh_{name}.jpg"
    if not _fresh(p):
        im = Image.new("RGB", size, bg)
        d = ImageDraw.Draw(im)
        d.rectangle((9, 9, size[0] - 10, size[1] - 10), outline=rows[-1][5], width=5)
        for x, y, s, k, z, c in rows:
            d.multiline_text((x, y), s, font=pil(k, z), fill=c, anchor="mm", align="center", spacing=int(z * .3), stroke_width=z // 36 if k == "sans" else 0, stroke_fill=c)
        im.save(p, quality=90)
    MATS.pop(name, None)
    I.printed(name, p.name, rough=.55, dirt=.4)


def _note(name, s):
    from PIL import Image, ImageDraw
    src, p = I.PRINTS / f"{name}.jpg", I.PRINTS / f"zh_{name}.jpg"
    if not src.exists():
        return
    if not _fresh(p):
        w, h = Image.open(src).size
        im = Image.new("RGB", (w, h), "#d9d2ba")
        d, z = ImageDraw.Draw(im), h // 15
        for i in range(3, 13):
            d.line((w * .1, h * i / 14, w * .9, h * i / 14), fill="#b8b09a", width=1)
        d.multiline_text((w / 2, h * .46), s, font=pil("serif", z), fill="#23262c", anchor="mm", align="left", spacing=int(z * .42))
        im.save(p, quality=90)
    MATS.pop(name, None)
    I.printed(name, p.name, rough=.85, dirt=.3)


def _wall(name, s):
    """Wall writing with a broad brush: uneven strokes, runs, dry patches."""
    import random

    import numpy as np
    from PIL import Image, ImageDraw, ImageFilter
    src = I.PRINTS / f"bw_{name}.png"                                           # the city set wins over the old print
    if not src.exists():
        src = I.PRINTS / f"{name}.png"
    p = I.PRINTS / f"zh_{name}.png"
    if not src.exists():
        return
    if not _fresh(p):
        old = Image.open(src).convert("RGBA")
        a = np.asarray(old).astype(float)
        col = tuple(int(v) for v in (a[..., :3] * a[..., 3:]).sum((0, 1)) / max(a[..., 3].sum(), 1))
        W, H = old.size
        r, rows = random.Random(name), s.split("\n")
        z = int(min((W * .92) / max(sum(1 if ord(c) > 0x2000 else .55 for c in q) for q in rows), H * .80 / len(rows) / 1.05))
        m = Image.new("L", (W, H), 0)
        for j, q in enumerate(rows):
            x = (W - sum(z if ord(c) > 0x2000 else z * .55 for c in q)) / 2
            for c in q:
                g = Image.new("L", (int(z * 1.5),) * 2, 0)
                ImageDraw.Draw(g).text((z * .75, z * .75), c, font=pil("sans", int(z * r.uniform(.90, 1.06))), fill=255, anchor="mm", stroke_width=max(2, z // 26), stroke_fill=255)
                g = g.rotate(r.uniform(-7, 7), Image.BICUBIC)
                m.paste(255, (int(x - z * .25), int(H * .06 + j * z * 1.06 - z * .22 + r.uniform(-.03, .03) * z)), g)
                x += z if ord(c) > 0x2000 else z * .55
        d = ImageDraw.Draw(m)
        px = np.asarray(m)
        for _ in range(9 * len(rows)):                                       # runs
            x = r.randrange(W)
            ys = np.nonzero(px[:, x] > 200)[0]
            if len(ys):
                y, n, w = int(ys[-1]), r.randrange(10, max(12, H // 5)), r.uniform(2, 5)
                d.line((x, y - 4, x, min(H - 4, y + n)), fill=230, width=int(w)), d.ellipse((x - w, min(H - 8, y + n) - w, x + w, min(H - 8, y + n) + w), fill=230)
        rng = np.random.default_rng(len(s) * 7 + W)
        n1 = np.asarray(Image.fromarray((rng.random((H // 6, W // 40)) * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC)).astype(float) / 255
        n2 = np.asarray(Image.fromarray((rng.random((H // 3, W // 3)) * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC)).astype(float) / 255
        k = np.asarray(m.filter(ImageFilter.GaussianBlur(2.2))).astype(float) / 255
        k = np.clip((k - .32 - .30 * (n2 - .5) - .34 * np.clip(n1 - .55, 0, 1)) * 5, 0, 1)
        shade = .75 + .5 * n1
        Image.fromarray(np.dstack([np.clip(np.full((H, W), c) * shade, 0, 255) for c in col] + [k * 235]).astype(np.uint8), "RGBA").save(p)
    m, n = new_mat("mk_" + name)
    im = n.new("ShaderNodeTexImage", {"Vector": n.new("ShaderNodeTexCoord").outputs["UV"]}, image=bpy.data.images.load(str(p), check_existing=True), extension="CLIP")
    b = n.new("ShaderNodeBsdfPrincipled", {"Base Color": n.mix(1.0, im.outputs[0], (.7, .66, .66, 1), "MULTIPLY"), "Roughness": .4})
    n.surface(n.new("ShaderNodeMixShader", {0: im.outputs[1], 1: n.new("ShaderNodeBsdfTransparent").outputs[0], 2: b.outputs[0]}))
    MATS["mk_" + name] = MATS["mk_bw_" + name] = m


def on():
    """Called when one of our rooms is about to be built."""
    for k, v in SIGNS.items():
        _sign(k, *v)
    for k, v in NOTES.items():
        _note(k, v)
    for k, v in WALL.items():
        _wall(k, v)
    old = kit.text
    for m in list(sys.modules.values()):
        if m not in (kit, sys.modules[__name__]) and getattr(m, "text", None) is old and getattr(m, "__file__", "").endswith(".py"):
            m.text = text


def room(fn):
    """Room function that writes Chinese."""
    if fn is None or getattr(fn, "zh", False):
        return fn

    def build():
        on()
        return fn()
    build.zh, build.look2 = True, getattr(fn, "look2", False)
    return build
