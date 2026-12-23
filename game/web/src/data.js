// Item, weapon and enemy tables. Tuning lives here.
export const ITEMS = {
  knife: { name: '战斗匕首', type: 'weapon', desc: '不需要弹药。距离很近才打得到，朝下可以刺倒地或爬行的敌人。' },
  handgun: { name: '9mm 手枪', type: 'weapon', desc: '警用自动手枪，装弹 12 发。威力一般，但弹药最好找。' },
  shotgun: { name: '泵动霰弹枪', type: 'weapon', desc: '装弹 6 发。近距离朝上打，可以一枪轰掉脑袋。' },
  magnum: { name: '.44 左轮', type: 'weapon', desc: '装弹 6 发。威力巨大，能贯穿一条直线上的敌人。' },
  ammo9: { name: '手枪子弹', type: 'ammo', stack: 60, desc: '9mm 手枪弹。与手枪组合可以装填。' },
  shells: { name: '霰弹', type: 'ammo', stack: 24, desc: '12 号霰弹。与霰弹枪组合可以装填。' },
  ammo44: { name: '.44 子弹', type: 'ammo', stack: 18, desc: '大口径左轮弹。与左轮组合可以装填。' },
  herbG: { name: '绿色药草', type: 'heal', heal: 30, desc: '恢复少量体力。可以和其他药草混合。' },
  herbR: { name: '红色药草', type: 'misc', desc: '单独使用没有效果。和绿色药草混合后药效大增。' },
  herbB: { name: '蓝色药草', type: 'heal', heal: 0, cure: true, desc: '可以解毒。' },
  herbGG: { name: '混合药草（绿绿）', type: 'heal', heal: 65, desc: '恢复中等体力。' },
  herbGR: { name: '混合药草（绿红）', type: 'heal', heal: 100, desc: '完全恢复体力。' },
  herbGB: { name: '混合药草（绿蓝）', type: 'heal', heal: 30, cure: true, desc: '恢复少量体力，并且解毒。' },
  herbGRB: { name: '混合药草（绿红蓝）', type: 'heal', heal: 100, cure: true, desc: '完全恢复体力，并且解毒。' },
  spray: { name: '急救喷雾', type: 'heal', heal: 100, desc: '完全恢复体力。' },
  ribbon: { name: '打字机色带', type: 'misc', stack: 9, desc: '在打字机上记录进度时，每次消耗一个。' },
  storageKey: { name: '仓库钥匙', type: 'key', desc: '黄铜钥匙，标签上写着“仓库”。', examine: '标签背面有一行小字：“保险丝在工作台上，用完放回去！——管理员”' },
  fuse: { name: '工业保险丝', type: 'key', desc: '大号陶瓷保险丝，还能用。', examine: '侧面印着“街道配电 / 60A”。' },
  boltCutter: { name: '断线钳', type: 'key', desc: '长柄断线钳，能剪断铁链。', examine: '钳口上缠着几根长头发。' },
  staffCard: { name: '绿道职员卡', type: 'key', desc: '绿道制药的门禁卡，写着“B4”。', examine: '艾琳·沃斯，医学联络员。背面写着：“C 病区 → B4，每周二，走三号渠。”' },
  parkKey: { name: '公园钥匙', type: 'key', desc: '挂着红绳的铁钥匙，证物标签写着“公园铁门”。', examine: '标签背面：“3-1012 号案。墓地里挖出来的人比埋进去的少。——布兰特”' },
  theatreKey: { name: '手术室钥匙', type: 'key', desc: '不锈钢钥匙，柄上刻着“OR”。', examine: '钥匙圈上挂着一个很小的塑料奶嘴。' },
  serum: { name: '抑制血清', type: 'key', desc: '按配方调出的乳白色针剂。标签上写着“04”。', examine: '配方上写着：“阻断组织再生。只够一个成年样本使用一次。”' },
  carKey: { name: '17 号车钥匙', type: 'key', desc: '海港分局的车钥匙，蓝色塑料牌上写着“17”。', examine: '钥匙圈上挂着一枚小小的铜船锚。背面刻着：“B.布兰特”。' },
  key203: { name: '203 室钥匙', type: 'key', desc: '奥尔德旅馆的房间钥匙，红色的牌子。', examine: '牌子背面贴着胶布：“备用。药剂师先生又把自己锁在外面了。”' },
  serviceKey: { name: '员工通道钥匙', type: 'key', desc: '旅馆侧门铁栅栏的钥匙。', examine: '柄上缠着黑胶布。上面写着：“天黑以后不要开。”' },
  key301: { name: '301 室钥匙', type: 'key', desc: '老公寓的门钥匙，用橡皮筋和一张字条绑在一起。', examine: '字条上写着：“局长家的备用钥匙。他要是三天不来，去喂一下‘中士’。”' },
  chiefKey: { name: '局长室钥匙', type: 'key', desc: '镀镍的钥匙，深蓝色的牌子。', examine: '牌子上的金字几乎磨平了。背面有一滴干掉的蜡。' },
  recordsKey: { name: '病案室钥匙', type: 'key', desc: '圣艾格尼丝医院病案室的钥匙。', examine: '牌子背面：“霍尔特护士长专用。绿道的人来借，一律说丢了。”' },
  crank: { name: '冷柜摇把', type: 'key', desc: '停尸间冷柜用的六角摇把。', examine: '铁柄上刻着“ST. AGNES M-4”。红漆的把手已经被握得发亮。' },
  pumpKey: { name: '泵房钥匙', type: 'key', desc: '黄牌子的铁钥匙，写着“泵房 H”。', examine: '背面：“进门先看水沟。水要是往上冒，就别进了。”' },
  valveWheel: { name: '黄色手轮', type: 'key', desc: '铸铁手轮，中间是方孔。能装在缺了手轮的阀门上。', examine: '轮圈内侧刻着：“三号渠·黄。永远最后。”' },
  radio: { name: '警用对讲机', type: 'key', desc: '电量只剩一格，但还能听见微弱的呼叫声。' },
};
export const COMBINE = { 'herbG+herbG': 'herbGG', 'herbG+herbR': 'herbGR', 'herbB+herbG': 'herbGB', 'herbB+herbGR': 'herbGRB', 'herbGB+herbR': 'herbGRB' };
export const combineKey = (a, b) => [a, b].sort().join('+');

export const WEAPONS = {
  knife: { dmg: 14, range: 1.45, arc: 0.75, rate: 0.55, melee: true, hitAt: 0.22 },
  handgun: { ammo: 'ammo9', mag: 12, dmg: 19, range: 16, rate: 0.36, reload: 1.3, recoil: 1.0, noise: 13, poise: 14 },
  shotgun: { ammo: 'shells', mag: 6, dmg: 15, pellets: 7, spread: 0.13, range: 8, rate: 1.0, reload: 2.2, recoil: 1.7, noise: 17, poise: 22, falloff: 2.2 },
  magnum: { ammo: 'ammo44', mag: 6, dmg: 160, range: 18, rate: 0.95, reload: 1.9, recoil: 2.0, noise: 18, poise: 130, pierce: true },
};

/** speed m/s, sight m, poise = damage taken before staggering */
export const ENEMIES = {
  shambler: { name: '蹒跚者', voice: 'groan', hp: 105, speed: 0.72, wander: 0.35, turn: 1.7, radius: 0.27, sight: 7, reach: 0.80, grab: true, bite: 7, poise: 30, knock: 0.22, legs: true },
  worker: { name: '独臂工人', voice: 'groan', hp: 130, speed: 0.62, wander: 0.3, turn: 1.6, radius: 0.28, sight: 6.5, reach: 0.80, grab: true, bite: 9, poise: 38, knock: 0.15 },
  cop: { name: '海港分局警员', voice: 'groan', hp: 145, speed: 0.74, wander: 0.35, turn: 1.8, radius: 0.28, sight: 7.5, reach: 0.80, grab: true, bite: 8, poise: 42, knock: 0.16, legs: true },
  nurse: { name: '护士', voice: 'groan', hp: 90, speed: 0.88, wander: 0.4, turn: 2.1, radius: 0.25, sight: 7, reach: 0.80, grab: true, bite: 7, poise: 26, knock: 0.26, legs: true },
  patient: { name: 'C 病区病人', voice: 'groan', hp: 80, speed: 0.98, wander: 0.4, turn: 2.2, radius: 0.24, sight: 6.5, reach: 0.80, grab: true, bite: 6, poise: 22, knock: 0.30, legs: true },
  runner: { name: '疾行者', voice: 'scream', mutter: 'groan', hp: 75, speed: 2.75, wander: 0.6, turn: 4.2, radius: 0.25, sight: 10, reach: 1.05, swipe: 11, swipeTime: 0.62, cool: 1.4, leap: [1.7, 3.4], leapDmg: 14, poise: 24, knock: 0.3 },
  bloater: { name: '肿胀者', voice: 'gurgle', hp: 300, speed: 0.55, wander: 0.25, turn: 1.3, radius: 0.40, sight: 8, reach: 1.10, swipe: 15, swipeTime: 1.0, cool: 1.6, vomit: 5.0, poise: 90, knock: 0, gas: true },
  crawler: { name: '爬行者', voice: 'groan', hp: 60, speed: 0.55, wander: 0.2, turn: 1.8, radius: 0.30, sight: 5, reach: 0.95, swipe: 8, swipeTime: 0.7, cool: 1.8, poise: 40, knock: 0, low: true },
  dog: { name: '丧尸犬', voice: 'growl', hp: 48, speed: 3.9, wander: 0.8, turn: 6.0, radius: 0.27, sight: 11, reach: 0.95, swipe: 7, swipeTime: 0.55, cool: 1.8, leap: [1.2, 2.9], leapDmg: 11, poise: 18, knock: 0, short: true },
  brute: { name: '追猎者', voice: 'roar', mutter: 'gurgle', hp: 780, speed: 1.35, wander: 0.5, turn: 2.2, radius: 0.42, sight: 20, reach: 1.65, swipe: 27, swipeTime: 1.15, cool: 1.1, charge: 3.7, poise: 150, knock: 0, boss: true },
  // blind: goes to what it last heard. Walk and she loses you; run, shoot or reload and she comes.
  matron: { name: '护士长', voice: 'scream', mutter: 'hum', hp: 1150, speed: 1.45, wander: 0.5, turn: 2.6, radius: 0.32, sight: 30, reach: 1.70, swipe: 22, swipeTime: 1.0, cool: 0.9, poise: 160, knock: 0, boss: true, blind: true, rage: {} },
  leech: { name: '沉渠者', voice: 'roar', mutter: 'gurgle', hp: 1150, speed: 0, wander: 0, turn: 2.4, radius: 0.62, sight: 30, reach: 3.0, swipe: 24, poise: 330, knock: 0, boss: true, pool: true, gas: false },
  tyrant: { name: '04 号', voice: 'roar', mutter: 'gurgle', hp: 2300, speed: 1.55, wander: 0.5, turn: 2.4, radius: 0.46, sight: 30, reach: 1.85, swipe: 28, swipeTime: 1.05, cool: 1.0, charge: 4.3, leap: [3.0, 5.0], leapDmg: 26, poise: 190, knock: 0, boss: true, regen: 18, rage: { spawn: ['r1', 'r2'] } },
};

export const PLAYER = { hp: 100, walk: 1.4, run: 3.15, back: 0.95, turn: 2.7, radius: 0.24, slots: 8 };
export const condition = (hp) => (hp > 66 ? { name: '良好', c: '#4fd46a', k: 0 } : hp > 33 ? { name: '注意', c: '#e3b23a', k: 0.45 } : { name: '危险', c: '#e2452f', k: 1 });

export const FILES = {
  mother: { title: '304 室的字条', pages: ['安娜：\n\n你昨晚说手腕不疼了。你的手是冷的。\n\n我把孩子们托给隔壁带走了，他们以为你也会去公园。', '我把浴室门钉上了。你一开始还在喊我，后来开始唱歌，唱的是哄孩子睡觉的那首。\n\n断线钳我放在水槽旁边。停车场的坡道，还有医院的 C 病区，都是用铁链锁的，谁要用就拿走。\n\n我摆了三个人的盘子。对不起。'] },
  triage: { title: '圣艾格尼丝医院 分诊日志', pages: ['十月十一日\n收治咬伤 9 人。\n\n十月十二日\n收治咬伤 61 人。没有床了。走廊上摆满了。\n死亡 14 人。\n起来走动 14 人。', '绿道派来的联络员说 C 病区由他们接管。每周二晚上，他们从下面的水渠把病人运走，说是“转院”。\n\n我查过。没有一个病人到过别的医院。\n\n今晚我用铁链把 C 病区锁上了。联络员的门禁卡在护士长身上，护士长在里面。'] },
  digger: { title: '掘墓人的记录', pages: ['第一天，九个。我给每个人都做了十字架，写了名字。\n\n第二天，二十二个。有的没人认识。\n\n第三天，他们直接把车开进来倒。', '汤姆昨天晚上回来了。\n\n我亲手埋的。他坐在自己的坑边上，满手是泥，看着我。\n\n我不挖了。'] },
  station: { title: '坎纳里街站 广播稿', pages: ['（每十分钟播报一次）\n\n乘客们请注意：末班列车即将发往渡轮码头。\n\n请未受伤的乘客站在红线右侧。\n被咬伤的乘客请站在红线左侧，医护人员很快就到。', '（手写）\n\n没有医护人员。\n\n22:50 车厢里有人倒下了。站长让我从外面锁上车门。\n\n他们一直在敲玻璃。我把广播开到了最大。'] },
  driver: { title: '司机的留言', pages: ['我把车停在了站里，没有开。前面的隧道塌了。\n\n车厢北侧的门可以手动打开，外面是检修隧道，走到头就是污水厂的三号渠。\n\n我听见下面有电梯的声音。这么晚了，谁还在用电梯？'] },
  plant: { title: '三号渠 值班表', pages: ['升闸顺序（贴在头盔里，别再忘了！）\n\n一、先开靠隧道口那一侧的红阀。\n二、再开另一只红阀。\n三、黄阀永远最后。\n\n（注：面对阀门时，隧道口在右手边。）', '绿道的人又来倒桶了。我问里面是什么，他们说是“肥料”。\n\n昨天渠里漂下来一只手，手指还在动。\n\n我已经打了三次电话给市政厅。接电话的人每次都问我叫什么名字。'] },
  labLog: { title: 'B4 观察记录', pages: ['样本 01–03：来源 C 病区。心跳停止后 40 分钟恢复活动。不认识家属。\n\n样本 04：来源 C 病区。右臂异常生长。对声音有反应。\n\n它在玻璃上敲了一整夜，节奏和我的心跳一样。', '04 号打碎了培养槽，顺着三号渠出去了。\n\n总部的意见是：不要通知市政府，再观察七十二小时。\n\n我们观察了七十二小时。\n\n如果它回来，它会从这里回来。它在这里出生。'] },
  neighbour: { title: '贴在门上的字条', pages: ['给 304 的安娜一家：\n\n孩子们在我这里，睡着了。我们从停车场走，去公园的集合点。\n\n钥匙在老地方。', '坡道外面就是海关大街，往东走到头是公园铁门，分局的人在那里查证件。\n\n要是铁门锁了，就去找分局的布兰特。他要是不在，局长就住在 301，敲门试试。\n\n——303 室'] },
  medic: { title: '救护车出车单', pages: ['21:52　坎纳里街，咬伤一人。\n22:15　同上，咬伤四人。\n22:40　同上，不再计数。', '圣艾格尼丝正门已经顶死，改走停车场那边的急诊入口。\n\nC 病区用铁链锁了。值班医生说，不管里面怎么喊，都别剪。\n\n可是我的搭档在里面。'] },
  duty: { title: '前台交接本', pages: ['00:40　侦探室的卷帘放下来了。拘留室里那几个人已经不是人了。\n\n密码谁都记不住，所以布兰特定了个规矩：\n\n“大钟停在几点，密码就是几点。四位数，二十四小时制。”', '那座钟从凌晨那次爆炸以后就再也没走过。\n\n孩子们问我为什么不修。我说这样大家就不会忘了。\n\n——霍尔'] },
  evidence: { title: '米罗的备忘：C 号证物柜', pages: ['公园的钥匙我锁进 C 柜了。别再问密码，我换了一个不会忘的：\n\n前两位，是一直没有回来的那辆车。\n\n最后一位，是大厅墙上还在等的人。', '（铅笔，字很轻）\n\n我每天上班都数一遍。\n\n希望哪天数出来能少一个。'] },
  milo: { title: '米罗留在桌上的字条', pages: ['给接班的人：\n\nC 柜的密码我又换了。备忘写好交给局长了，在他桌上。\n\n他把自己锁在办公室里，谁叫都不开门。', '他家的备用钥匙在我桌上。老公寓，301。\n\n他办公室的钥匙总是乱放，多半就在家里那张写字台上。\n\n去的时候小心“中士”。它从昨天起就没有叫过了。'] },
  order: { title: '马洛餐馆 点单本', pages: ['3 桌　咖啡两杯，热可可一杯\n5 桌　蛋饼。说吃不下，退了\n吧台　布兰特警官，老样子，黑咖啡', '（最后一页）\n\n吧台那位先生一直在咳嗽。\n\n我问他要不要叫医生，他说他就是从医院出来的。\n\n厨房的门我先锁上了。'] },
  closed: { title: '科尔文药店 歇业启事', pages: ['各位街坊：\n\n退烧药、绷带、碘酒，全都没有了。\n\n别再来买退烧药了。那不是发烧。', '（背面，写给店员）\n\n我搬到奥尔德旅馆去了，203 室。那里有水，门也结实。\n\n备用钥匙放在柜台后面的抽屉柜上。\n\n要是我三天没有回来，就进去看看我。\n\n——R.科尔文'] },
  corvin: { title: '药剂师科尔文的日记', pages: ['十月九日\n三号渠的水样里全是那种东西。我寄给了市政厅，他们寄回来一张感谢信。\n\n十月十日\n绿道的人来店里，把显微镜旁边的玻片都收走了。只漏了一片。', '十月十二日\n经理求我帮他记保险箱的密码。他说自己手抖得厉害，怕忘。\n\n“看我房间里的钥匙柜就知道了。”他说，“二楼今晚没有退房的那几间，从小到大，只念最后一位。”', '我也被咬了。左手腕。\n\n我给自己配了药，按时吃，按时记。\n\n如果这本日记没有下一页，说明药没有用。'] },
  manager: { title: '旅馆经理的账本', pages: ['十月十二日 晚\n\n前台的人都走了。员工通道我锁上了，钥匙放进保险箱。\n\n它在通道里。它会模仿敲门。', '每次有人住进来，我都亲手把钥匙从柜子里取下来。\n\n今晚还有三间没有退房。\n\n我自己也算一间。'] },
  captain: { title: '局长的案情笔记', pages: ['他们九月找到我，说绿道要借三号渠运药。每周二，晚上十一点。\n\n我签了字。\n\n分局的新屋顶是他们出的钱。', '沃斯来过一次。她说箱子里装的不是药，是人。她弟弟就在里面。\n\n我让她回家等消息。', '办公室的钥匙我留在家里。\n\n我进去以后会把门反锁。要是我还能走路，就别让我走出来。'] },
  vossPass: { title: '艾琳·沃斯的工作日志', pages: ['九月二十日\n丹尼尔搬进来了。我把办公室让给他，贴上他的画。他说这里像潜水艇。\n\n十月五日\n他昨天过了生日。他许愿说想看海。', '十月十一日\n他不认识我了。可是我唱歌的时候，他会停下来听。\n\n十月十二日\n我把中控台的密码改成了他的生日，四位数。\n\n总部的人永远不会想到要去记一个病人的生日。'] },
  transfer: { title: 'C 病区 转移记录', pages: ['每周二 23:00，绿道来人接收。\n\n第 1–3 号：已转院。\n第 4 号：D·沃斯，男，17 岁。已转院。\n（家属艾琳·沃斯为绿道职员，已签字。）', '护士长霍尔特拒绝交出第 5 号。\n\n她说那是个孩子。\n\n十月十二日，霍尔特被宣布死亡。遗物存放：停尸间 B 排 4 号。手术室钥匙在制服口袋里。', '（潦草）\n\n她没有死。她在手术室里。\n\n她的眼睛没有了，可是她听得见。在她面前别跑，别开枪。走。慢慢走。'] },
  formula: { title: '抑制血清 配制方法', pages: ['原液只剩八份，全在大瓶里。\n\n离心机一次只收一份。多一滴少一滴都会炸。\n\n五份瓶里正好剩下一份的时候，按下离心机。', '量瓶上的刻度都磨没了，只剩整瓶可以相信：八、五、二。\n\n倒的时候，要么倒空，要么倒满。\n\n这一支是给 04 号准备的。它的伤口合得太快，打多少枪都没有用。打了这个，它就会像人一样流血。'] },
  autopsy: { title: '停尸间看守的笔记', pages: ['十二日。白天收了四十一个。\n\n半夜我数了三遍，只有二十六个。门是锁着的。', '柜子会自己响。我给每一个都贴了胶带，早上胶带全断了。\n\n要找人的话先看清楚编号再拉。拉错了，里面的人会醒。'] },
  matron: { title: '护士长霍尔特的日记', pages: ['他们说这叫治疗。\n\n孩子疼的时候我就唱歌。唱到第三句他就不哭了。', '他们把孩子带走了，把我的眼睛也带走了。\n\n没有关系。我还听得见。\n\n只要他再哭一声，我就能找到他。'] },
  tunneler: { title: '检修工的录音整理', pages: ['沉淀池里有东西。绿道倒进去的那些桶，喂大了它。\n\n它不上岸，只贴着池边走。谁靠近水，它就从谁面前钻出来。', '子弹有用，但是它一疼就沉下去。\n\n配电柜的电缆掉进池子里了。等它冒头的时候拉总闸，它会僵住好几秒。\n\n电容充满要一会儿，别乱拉。'] },
  basin: { title: '沉淀池 操作守则', pages: ['一、池内有活动物体时，货运电梯自动锁定。\n二、严禁带电作业。\n三、严禁在池边单独停留。', '（第三条下面有人加了一句）\n\n四、两个人也不行。'] },
  voss: { title: '艾琳·沃斯的信', pages: ['如果你能走到码头，说明它也快到了。\n\n04 号是我弟弟丹尼尔。同意书是我签的。他们说能治好他。', '我把卡留在了医院，把门都打开了。不是为了让他出来。是为了让总得有人进去看看。\n\n渡轮只等到天亮。\n\n别替我道歉。活着的人才需要道歉。'] },
  janitor: { title: '管理员的便条', pages: ['十月十二日\n\n警方叫所有人留在屋里。楼上三户已经两天没动静了，但我夜里听得见他们在走。\n\n一直在走。', '仓库钥匙让巡警拿走了，说要“征用”霰弹枪。他的车就停在后巷外面的斑马线上。\n\n他没有回来。'] },
  hotelMemo: { title: '旅馆停电通知', pages: ['致各位住客：\n\n街道配电箱的保险丝烧断，前门电子锁失灵。请暂走员工通道。\n\n——奥尔德旅馆 前台', '（背面，手写）\n\n别走员工通道。\n它在里面。'] },
  policeLog: { title: '17 号车执勤记录', pages: ['21:40　坎纳里街发生车祸，一名伤者咬伤急救员。\n21:58　伤者没有脉搏。伤者站起来了。\n22:10　普通射击没用。瞄准头部，或者打腿让它们倒下。', '22:31　有个大家伙，右手像一把镰刀。九毫米子弹打上去它连停都不停。\n\n22:33　旅馆前台有一部对讲机。如果谁看到这个，用它呼叫渡轮。\n\n22:35　仓库的霰弹枪我征用了，钥匙放在后备箱。先去马洛餐馆看看里面还有没有人。——布兰特，17 号车'] },
};
