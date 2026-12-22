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
  radio: { name: '警用对讲机', type: 'key', desc: '电量只剩一格，但还能听见微弱的呼叫声。' },
};
export const COMBINE = { 'herbG+herbG': 'herbGG', 'herbG+herbR': 'herbGR', 'herbB+herbG': 'herbGB', 'herbB+herbGR': 'herbGRB', 'herbGB+herbR': 'herbGRB' };
export const combineKey = (a, b) => [a, b].sort().join('+');

export const WEAPONS = {
  knife: { dmg: 14, range: 1.45, arc: 0.75, rate: 0.55, melee: true, hitAt: 0.22 },
  handgun: { ammo: 'ammo9', mag: 12, dmg: 19, range: 16, rate: 0.36, reload: 1.3, recoil: 0.7, noise: 13, poise: 14 },
  shotgun: { ammo: 'shells', mag: 6, dmg: 15, pellets: 7, spread: 0.13, range: 8, rate: 1.0, reload: 2.2, recoil: 1.2, noise: 17, poise: 22, falloff: 2.2 },
  magnum: { ammo: 'ammo44', mag: 6, dmg: 160, range: 18, rate: 0.95, reload: 1.9, recoil: 1.5, noise: 18, poise: 130, pierce: true },
};

/** speed m/s, sight m, poise = damage taken before staggering */
export const ENEMIES = {
  shambler: { name: '蹒跚者', hp: 105, speed: 0.72, wander: 0.35, turn: 1.7, radius: 0.27, sight: 7, reach: 0.80, grab: true, bite: 7, poise: 30, knock: 0.22, legs: true },
  worker: { name: '独臂工人', hp: 130, speed: 0.62, wander: 0.3, turn: 1.6, radius: 0.28, sight: 6.5, reach: 0.80, grab: true, bite: 9, poise: 38, knock: 0.15 },
  runner: { name: '疾行者', hp: 75, speed: 2.75, wander: 0.6, turn: 4.2, radius: 0.25, sight: 10, reach: 1.05, swipe: 11, swipeTime: 0.62, cool: 0.9, leap: [1.7, 3.4], leapDmg: 14, poise: 24, knock: 0.3 },
  bloater: { name: '肿胀者', hp: 300, speed: 0.55, wander: 0.25, turn: 1.3, radius: 0.40, sight: 8, reach: 1.10, swipe: 15, swipeTime: 1.0, cool: 1.6, vomit: 5.0, poise: 90, knock: 0, gas: true },
  crawler: { name: '爬行者', hp: 60, speed: 0.55, wander: 0.2, turn: 1.8, radius: 0.30, sight: 5, reach: 0.95, swipe: 8, swipeTime: 0.7, cool: 1.3, poise: 40, knock: 0, low: true },
  dog: { name: '丧尸犬', hp: 48, speed: 3.9, wander: 0.8, turn: 6.0, radius: 0.27, sight: 11, reach: 0.95, swipe: 7, swipeTime: 0.55, cool: 1.1, leap: [1.2, 2.9], leapDmg: 11, poise: 18, knock: 0, short: true },
  brute: { name: '追猎者', hp: 780, speed: 1.35, wander: 0.5, turn: 2.2, radius: 0.42, sight: 20, reach: 1.65, swipe: 27, swipeTime: 1.15, cool: 1.1, charge: 3.7, poise: 150, knock: 0, boss: true },
};

export const PLAYER = { hp: 100, walk: 1.4, run: 3.15, back: 0.95, turn: 2.7, radius: 0.24, slots: 8 };
export const condition = (hp) => (hp > 66 ? { name: '良好', c: '#4fd46a', k: 0 } : hp > 33 ? { name: '注意', c: '#e3b23a', k: 0.45 } : { name: '危险', c: '#e2452f', k: 1 });

export const FILES = {
  mother: { title: '304 室的字条', pages: ['安娜：\n\n你昨晚说手腕不疼了。你的手是冷的。\n\n我把孩子们托给隔壁带走了，他们以为你也会去公园。', '我把浴室门钉上了。你一开始还在喊我，后来开始唱歌，唱的是哄孩子睡觉的那首。\n\n断线钳我放在水槽旁边，停车场的坡道锁着，谁要用就拿走。\n\n我摆了三个人的盘子。对不起。'] },
  triage: { title: '圣艾格尼丝医院 分诊日志', pages: ['十月十一日\n收治咬伤 9 人。\n\n十月十二日\n收治咬伤 61 人。没有床了。走廊上摆满了。\n死亡 14 人。\n起来走动 14 人。', '绿道派来的联络员说 C 病区由他们接管。每周二晚上，他们从下面的水渠把病人运走，说是“转院”。\n\n我查过。没有一个病人到过别的医院。\n\n今晚我把 C 病区锁上了。她的卡我留下了，放在分诊台上。'] },
  digger: { title: '掘墓人的记录', pages: ['第一天，九个。我给每个人都做了十字架，写了名字。\n\n第二天，二十二个。有的没人认识。\n\n第三天，他们直接把车开进来倒。', '汤姆昨天晚上回来了。\n\n我亲手埋的。他坐在自己的坑边上，满手是泥，看着我。\n\n我不挖了。'] },
  station: { title: '坎纳里街站 广播稿', pages: ['（每十分钟播报一次）\n\n乘客们请注意：末班列车即将发往渡轮码头。\n\n请未受伤的乘客站在红线右侧。\n被咬伤的乘客请站在红线左侧，医护人员很快就到。', '（手写）\n\n没有医护人员。\n\n22:50 车厢里有人倒下了。站长让我从外面锁上车门。\n\n他们一直在敲玻璃。我把广播开到了最大。'] },
  driver: { title: '司机的留言', pages: ['我把车停在了站里，没有开。前面的隧道塌了。\n\n车厢北侧的门可以手动打开，外面有检修梯，下去就是污水厂的三号渠。\n\n我听见下面有电梯的声音。这么晚了，谁还在用电梯？'] },
  plant: { title: '三号渠 值班表', pages: ['升闸顺序（贴在头盔里，别再忘了！）\n\n一、先开靠隧道口那一侧的红阀。\n二、再开另一只红阀。\n三、黄阀永远最后。\n\n（注：面对阀门时，隧道口在右手边。）', '绿道的人又来倒桶了。我问里面是什么，他们说是“肥料”。\n\n昨天渠里漂下来一只手，手指还在动。\n\n我已经打了三次电话给市政厅。接电话的人每次都问我叫什么名字。'] },
  labLog: { title: 'B4 观察记录', pages: ['样本 01–03：来源 C 病区。心跳停止后 40 分钟恢复活动。不认识家属。\n\n样本 04：来源 C 病区。右臂异常生长。对声音有反应。\n\n它在玻璃上敲了一整夜，节奏和我的心跳一样。', '04 号打碎了培养槽，顺着三号渠出去了。\n\n总部的意见是：不要通知市政府，再观察七十二小时。\n\n我们观察了七十二小时。\n\n如果它回来，它会从这里回来。它在这里出生。'] },
  janitor: { title: '管理员的便条', pages: ['十月十二日\n\n警方叫所有人留在屋里。楼上三户已经两天没动静了，但我夜里听得见他们在走。\n\n一直在走。', '仓库钥匙让巡警拿走了，说要“征用”霰弹枪。他的车就停在后巷外面的斑马线上。\n\n他没有回来。'] },
  hotelMemo: { title: '旅馆停电通知', pages: ['致各位住客：\n\n街道配电箱的保险丝烧断，前门电子锁失灵。请暂走员工通道。\n\n——奥尔德旅馆 前台', '（背面，手写）\n\n别走员工通道。\n它在里面。'] },
  policeLog: { title: '17 号车执勤记录', pages: ['21:40　坎纳里街发生车祸，一名伤者咬伤急救员。\n21:58　伤者没有脉搏。伤者站起来了。\n22:10　普通射击没用。瞄准头部，或者打腿让它们倒下。', '22:31　有个大家伙，右手像一把镰刀。九毫米子弹打上去它连停都不停。\n\n22:33　旅馆前台有一部对讲机。如果谁看到这个，用它呼叫渡轮。'] },
};
