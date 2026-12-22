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
  janitor: { title: '管理员的便条', pages: ['十月十二日\n\n警方叫所有人留在屋里。楼上三户已经两天没动静了，但我夜里听得见他们在走。\n\n一直在走。', '仓库钥匙让巡警拿走了，说要“征用”霰弹枪。他的车就停在后巷外面的斑马线上。\n\n他没有回来。'] },
  hotelMemo: { title: '旅馆停电通知', pages: ['致各位住客：\n\n街道配电箱的保险丝烧断，前门电子锁失灵。请暂走员工通道。\n\n——奥尔德旅馆 前台', '（背面，手写）\n\n别走员工通道。\n它在里面。'] },
  policeLog: { title: '17 号车执勤记录', pages: ['21:40　坎纳里街发生车祸，一名伤者咬伤急救员。\n21:58　伤者没有脉搏。伤者站起来了。\n22:10　普通射击没用。瞄准头部，或者打腿让它们倒下。', '22:31　有个大家伙，右手像一把镰刀。九毫米子弹打上去它连停都不停。\n\n22:33　旅馆前台有一部对讲机。如果谁看到这个，用它呼叫渡轮。'] },
};
