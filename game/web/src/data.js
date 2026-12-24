// Item, weapon and enemy tables. Tuning lives here. `ring`: opens a door, hangs on the key ring and takes no slot.
export const ITEMS = {
  knife: { name: '战斗匕首', type: 'weapon', desc: '不需要弹药。距离很近才打得到，朝下可以刺倒地或爬行的敌人。' },
  handgun: { name: '9mm 手枪', type: 'weapon', desc: '警用自动手枪，装弹 12 发。威力一般，但弹药最好找。' },
  shotgun: { name: '泵动霰弹枪', type: 'weapon', desc: '装弹 6 发。近距离朝上打，可以一枪轰掉脑袋。能打掉盾牌。' },
  magnum: { name: '.44 左轮', type: 'weapon', desc: '装弹 6 发。威力巨大，能贯穿一条直线上的敌人。' },
  smg: { name: '冲锋枪', type: 'weapon', desc: '装弹 30 发，用手枪子弹。按住连射，容易打出硬直，也很费子弹。' },
  spear: { name: '鱼叉枪', type: 'weapon', desc: '兽医打麻醉用的。一次一支，没有声音。鱼叉有一半能捡回来。' },
  ammo9: { name: '手枪子弹', type: 'ammo', stack: 60, desc: '9mm 手枪弹。手枪和冲锋枪都能用。' },
  shells: { name: '霰弹', type: 'ammo', stack: 24, desc: '12 号霰弹。与霰弹枪组合可以装填。' },
  ammo44: { name: '.44 子弹', type: 'ammo', stack: 18, desc: '大口径左轮弹。与左轮组合可以装填。' },
  spears: { name: '鱼叉', type: 'ammo', stack: 12, desc: '不锈钢鱼叉。与鱼叉枪组合可以装填。' },
  herbG: { name: '绷带', type: 'heal', stack: 3, heal: 30, desc: '恢复少量体力。和消毒药水或另一卷绷带组合，效果更好。' },
  herbR: { name: '消毒药水', type: 'misc', stack: 3, desc: '单独用没有效果。和绷带组合成清创包。' },
  herbB: { name: '解毒片', type: 'heal', stack: 3, heal: 0, cure: true, desc: '可以解毒。' },
  herbGG: { name: '加压绷带', type: 'heal', heal: 65, desc: '恢复中等体力。' },
  herbGR: { name: '清创包', type: 'heal', heal: 100, desc: '完全恢复体力。' },
  herbGB: { name: '解毒绷带', type: 'heal', heal: 30, cure: true, desc: '恢复少量体力，并且解毒。' },
  herbGRB: { name: '全效包', type: 'heal', heal: 100, cure: true, desc: '完全恢复体力，并且解毒。' },
  spray: { name: '急救针', type: 'heal', heal: 100, desc: '完全恢复体力。' },
  ribbon: { name: '空白磁带', type: 'misc', stack: 9, desc: '在录音机上录口供、记录进度时，每次用掉一盘。' },
  flash: { name: '强光弹', type: 'misc', stack: 3, desc: '前方五米内的敌人会停住三秒。被抓住时会自动用掉一枚脱身。' },
  pouch: { name: '腰包', type: 'worn', desc: '百货大厅的样品。系在腰上，能多带两样东西。' },
  landlord: { name: '住户钥匙', type: 'key', ring: true, desc: '管理员的备用钥匙，能开 301 室和一楼仓库。', examine: '牌子背面：“借了要还。——管理员”' },
  crowbar: { name: '撬棍', type: 'key', desc: '一头扁一头弯，刚磨过。能撬开钉死的东西。', examine: '柄上缠着胶布，写着“仓库专用”。' },
  hotelKey: { name: '旅馆钥匙', type: 'key', ring: true, desc: '两把拴在一起：203，经理室。', examine: '药剂师替经理保管的。牌子上写着：“睡不着就来拿药，别敲门。”' },
  boltCutter: { name: '断线钳', type: 'key', desc: '长柄断线钳，能剪断铁链。', examine: '钳口已经有了裂纹，大概还能用一次。' },
  guardKey: { name: '保安钥匙', type: 'key', ring: true, desc: '韦恩·布里格斯的钥匙串：五金店、经理办公室、地下工具间。', examine: '钥匙扣是一只小火车头，背面刻着“给哥哥”。' },
  fuse: { name: '工业保险丝', type: 'key', desc: '大号陶瓷保险丝，还能用。', examine: '侧面印着“60A”。' },
  staffCard: { name: '员工卡', type: 'key', ring: true, desc: '购物中心经理的门禁卡，美食广场、隔离间、放映室、压缩站都能刷。', examine: '背面贴着一张便条：“九月二十八日八点，配合克洛诺斯进场，不必通知市政。”' },
  chipA: { name: '电子密钥 A', type: 'key', desc: '连廊控制面板用的密钥，一套两把。', examine: '塑料壳上印着 A。' },
  chipB: { name: '电子密钥 B', type: 'key', desc: '连廊控制面板用的密钥，一套两把。冰凉的。', examine: '塑料壳上印着 B，边上有几道指甲印。' },
  pressKey: { name: '采访部钥匙', type: 'key', ring: true, desc: '莉迪亚·肖的钥匙，能开录像带资料库和台长办公室。', examine: '钥匙圈上挂着一枚旧硬币，正反两面都是人头。' },
  tape: { name: '二十四日的录像带', type: 'key', desc: '盒子上写着天气，里面不是天气。要在导播室放。', examine: '标签下面还有一行铅笔字：“A.K.”' },
  towerKey: { name: '塔楼钥匙', type: 'key', ring: true, desc: '通往钟室和屋顶信号塔。', examine: '台长把它锁在自己的抽屉里，和一份没有播的稿子放在一起。' },
  gateTape: { name: '正门的素材带', type: 'key', ring: true, keep: true, desc: '昨晚七点二十分，购物中心正门。杰森说：这段也放出去。', examine: '标签上只有一个时间：19:20。' },
  gardenKey: { name: '花园钥匙', type: 'key', ring: true, desc: '公园温室的钥匙。', examine: '挂牌上画着一朵很用心的小花。' },
  codeCard: { name: '译码卡', type: 'key', ring: true, desc: '一张三十行的词表。电报上的数字要对着它读。', examine: '最下面一行：“30　HEARTH”。' },
  wireCutter: { name: '军用剪', type: 'key', desc: '绝缘手柄。能剪开营地通河堤的铁网，前提是网上没有电。', examine: '手柄上刻着三个人的名字，两个划掉了。' },
  aquaKey: { name: '馆务钥匙', type: 'key', ring: true, desc: '水族馆兽医室和维生控制室的钥匙。', examine: '标签上是萨拉斯的字：“夜里也请进，它们不睡觉。”' },
  valve: { name: '阀门手轮', type: 'key', desc: '铸铁手轮，中间是方孔。维生控制室的闸门缺一只。', examine: '轮圈内侧刻着“维生 2”。' },
  medCard: { name: '医院门禁卡', type: 'key', ring: true, desc: '有人把它吞了下去。药房和化验室都认它。', examine: '照片被胃酸泡花了，只剩一条蓝色的边。' },
  reagentA: { name: '底液', type: 'key', desc: '从冷柜里取出来的淡黄色液体。配疫苗要用。', examine: '标签：“底液。别冻，别晒，别喝。”' },
  reagentB: { name: '稳定剂', type: 'key', desc: '棕色小瓶。配疫苗要用。', examine: '标签：“稳定剂。比底液多一滴，就一滴。”' },
  reagentC: { name: '抗体', type: 'key', desc: '一管透明的血清，来自一个蓝腕带的病人。', examine: '标签上没有名字，只有编号：0372。' },
  mixed: { name: '混合液', type: 'key', desc: '九滴，一滴不差。要放进化验室的离心机。', examine: '对着光看，里面有很细的丝。' },
  sedative: { name: '镇静剂', type: 'key', use: true, desc: '只有一支。给别人用能让人睡着；自己用，烧会退下去，体力也会回来。', examine: '标签：“三楼长期病人专用。N.哈斯克尔。”' },
  ring: { name: '婚戒', type: 'key', ring: true, keep: true, desc: '诺拉的戒指。艾琳把它戴在自己手上，免得丢了。', examine: '内圈刻着：“R 与 N，1971”。' },
  vaccine2: { name: '第二支疫苗', type: 'key', desc: '一人一次。标签上没有写给谁。', examine: '玻璃管上还留着诺拉的指纹。' },
  blue: { name: '蓝卡', type: 'key', ring: true, keep: true, desc: '实验室的门禁卡，最低一级。', examine: '照片是阿瑟·克莱因，笑得很勉强。' },
  red: { name: '红卡', type: 'key', ring: true, keep: true, desc: '实验室的门禁卡，第二级。蓝色的门也认它。', examine: '卡面还是热的，刚打印出来。' },
  gold: { name: '金卡', type: 'key', ring: true, keep: true, desc: '实验室的门禁卡，最高一级。哪扇门都认它。', examine: '背面印着：“持卡人离开时请归还本人。”' },
  kstock: { name: 'K 原液', type: 'key', desc: '九月二十日那一批。装在冷藏罐里，不能晃。', examine: '罐子上写着：“每人一生只需一滴。”' },
  film: { name: '莉迪亚的胶卷', type: 'key', ring: true, keep: true, desc: '一卷没有冲洗的胶卷。是最硬的证据。', examine: '暗盒上写着：“谁都行，带出去。”' },
};
export const COMBINE = { 'herbG+herbG': 'herbGG', 'herbG+herbR': 'herbGR', 'herbB+herbG': 'herbGB', 'herbB+herbGR': 'herbGRB', 'herbGB+herbR': 'herbGRB' };
export const combineKey = (a, b) => [a, b].sort().join('+');

export const WEAPONS = {
  knife: { dmg: 14, range: 1.45, arc: 0.75, rate: 0.55, melee: true, hitAt: 0.22 },
  handgun: { ammo: 'ammo9', mag: 12, dmg: 19, range: 16, rate: 0.36, reload: 1.3, recoil: 1.0, noise: 13, poise: 14 },
  shotgun: { ammo: 'shells', mag: 6, dmg: 15, pellets: 7, spread: 0.13, range: 8, rate: 1.0, reload: 2.2, recoil: 1.7, noise: 17, poise: 22, falloff: 2.2 },
  magnum: { ammo: 'ammo44', mag: 6, dmg: 160, range: 18, rate: 0.95, reload: 1.9, recoil: 2.0, noise: 18, poise: 130, pierce: true },
  smg: { ammo: 'ammo9', mag: 30, dmg: 12, range: 13, rate: 0.09, reload: 1.8, recoil: 0.5, noise: 15, poise: 11, auto: true },
  spear: { ammo: 'spears', mag: 1, dmg: 120, range: 14, rate: 0.5, reload: 1.6, recoil: 0.7, noise: 0, poise: 110, pierce: true, silent: true },
};

/** What the big ones can do. wind: how long it can be seen coming; hit: how long it is dangerous; rest: how long it is paid for. from/to: distance it is used at; reach, arc: what it catches; step: metres a second forward while it lands;
 *  rush: runs at that speed until something stops it (wall: how long a wall does); cool: seconds before the same again; only: fights it belongs to; late: only when he is badly hurt. */
export const MOVES = {
  fist: { act: 'fist', wind: 1.1, hit: 1.6, rest: 1.3, dmg: 30, rush: 4.6, from: 2.6, to: 9, cool: 8, wall: 2.4, voice: 'roar' },
  grab: { act: 'grab', wind: 0.9, hit: 0.3, rest: 1.5, dmg: 15, from: 0, to: 1.7, reach: 1.45, arc: 0.6, step: 1.6, cool: 12, hold: true, voice: 'growl' },
  needle: { act: 'needle', wind: 1.0, hit: 0.2, rest: 1.4, dmg: 20, from: 0.6, to: 2.4, reach: 1.9, arc: 0.40, step: 3.0, cool: 9, only: ['sky', 'rail'], voice: 'gurgle' },
  slam: { act: 'slam', wind: 1.1, hit: 0.25, rest: 1.6, dmg: 30, from: 0, to: 2.6, reach: 1.8, arc: 1.3, step: 2.6, cool: 4, floor: true, voice: 'roar' },
  drag: { act: 'drag', wind: 0.9, hit: 0.3, rest: 1.1, dmg: 24, from: 0, to: 2.5, reach: 2.2, arc: 1.25, step: 0.6, cool: 3, voice: 'growl' },
  plough: { act: 'plough', wind: 1.2, hit: 1.5, rest: 1.0, dmg: 32, rush: 5.2, from: 3.2, to: 12, cool: 10, wall: 2.4, voice: 'roar' },
};

/** speed m/s, sight m, poise = damage taken before staggering */
export const ENEMIES = {
  shambler: { name: '蹒跚者', voice: 'groan', hp: 105, speed: 0.72, wander: 0.35, turn: 1.7, radius: 0.27, sight: 7, reach: 0.80, grab: true, bite: 7, poise: 30, knock: 0.22, legs: true },
  worker: { name: '独臂工人', voice: 'groan', hp: 130, speed: 0.62, wander: 0.3, turn: 1.6, radius: 0.28, sight: 6.5, reach: 0.80, grab: true, bite: 9, poise: 38, knock: 0.15 },
  cop: { name: '警员', voice: 'groan', hp: 145, speed: 0.74, wander: 0.35, turn: 1.8, radius: 0.28, sight: 7.5, reach: 0.80, grab: true, bite: 8, poise: 42, knock: 0.16, legs: true },
  nurse: { name: '护士', voice: 'groan', hp: 90, speed: 0.88, wander: 0.4, turn: 2.1, radius: 0.25, sight: 7, reach: 0.80, grab: true, bite: 7, poise: 26, knock: 0.26, legs: true },
  patient: { name: '病人', voice: 'groan', hp: 80, speed: 0.98, wander: 0.4, turn: 2.2, radius: 0.24, sight: 6.5, reach: 0.80, grab: true, bite: 6, poise: 22, knock: 0.30, legs: true },
  runner: { name: '疾行者', voice: 'scream', mutter: 'groan', hp: 75, speed: 2.75, wander: 0.6, turn: 4.2, radius: 0.25, sight: 10, reach: 1.05, swipe: 11, swipeTime: 0.62, cool: 1.4, leap: [1.7, 3.4], leapDmg: 14, poise: 24, knock: 0.3 },
  bloater: { name: '肿胀者', voice: 'gurgle', hp: 300, speed: 0.55, wander: 0.25, turn: 1.3, radius: 0.40, sight: 8, reach: 1.10, swipe: 15, swipeTime: 1.0, cool: 1.6, vomit: 5.0, poise: 90, knock: 0, gas: true },
  crawler: { name: '爬行者', voice: 'groan', hp: 60, speed: 0.55, wander: 0.2, turn: 1.8, radius: 0.30, sight: 5, reach: 0.95, swipe: 8, swipeTime: 0.7, cool: 1.8, poise: 40, knock: 0, low: true },
  dog: { name: '丧尸犬', voice: 'growl', hp: 48, speed: 3.9, wander: 0.8, turn: 6.0, radius: 0.27, sight: 11, reach: 0.95, swipe: 7, swipeTime: 0.55, cool: 1.8, leap: [1.2, 2.9], leapDmg: 11, poise: 18, knock: 0, short: true, pack: true },
  // behind a shield: go for the legs, get round it, or break it with a shotgun.
  riot: { name: '盾警', voice: 'groan', hp: 190, speed: 0.66, wander: 0.3, turn: 1.3, radius: 0.30, sight: 8, reach: 0.80, grab: true, bite: 8, poise: 60, knock: 0.10, legs: true, shield: true },
  // people with guns: gun.aim is the time there is to get out of the line.
  cleaner: { name: '清理队员', voice: 'hurt', hp: 150, speed: 1.5, wander: 0, turn: 3.2, radius: 0.28, sight: 12, reach: 0, poise: 30, knock: 0.1, gun: { model: 'smg', range: 9, near: 2.5, aim: 0.9, burst: 3, gap: 0.14, dmg: 6, mag: 9, cool: 1.8, reload: 2.4 } },
  kane: { name: '凯恩', voice: 'hurt', hp: 420, speed: 1.6, wander: 0, turn: 3.4, radius: 0.28, sight: 20, reach: 0, poise: 60, knock: 0, boss: true, next: 'kane2', gun: { roll: 6, toss: 18, model: 'handgun', range: 12, near: 3, aim: 0.9, burst: 2, gap: 0.22, dmg: 10, mag: 6, cool: 1.5, reload: 2.0 } },
  kane2: { name: '凯恩', voice: 'roar', mutter: 'growl', hp: 1150, speed: 1.55, wander: 0.5, turn: 2.6, radius: 0.36, sight: 30, reach: 1.6, swipe: 22, swipeTime: 1.35, cool: 1.0, moves: ['slam', 'drag'], regen: 5, poise: 150, knock: 0, boss: true, next: 'kane3' },
  kane3: { name: '凯恩', voice: 'roar', mutter: 'scream', hp: 900, speed: 1.85, wander: 0.5, turn: 2.8, radius: 0.36, sight: 30, reach: 1.6, swipe: 22, swipeTime: 1.25, cool: 0.8, moves: ['slam', 'drag'], regen: 5, leap: [3.0, 5.0], leapDmg: 22, poise: 150, knock: 0, boss: true },
  // does not die: enough of it and he goes down on one knee for a while.
  reaper: { name: '收割者', voice: 'roar', mutter: 'growl', hp: 420, speed: 1.35, wander: 0.5, turn: 2.2, radius: 0.42, sight: 30, reach: 1.65, swipe: 24, swipeTime: 1.35, cool: 1.0, moves: ['sweep', 'fist', 'grab'], poise: 190, knock: 0, boss: true, undying: true, kneel: 6 },
  reaper2: { name: '收割者', voice: 'roar', mutter: 'growl', hp: 420, speed: 1.45, wander: 0.5, turn: 2.3, radius: 0.42, sight: 30, reach: 1.65, swipe: 24, swipeTime: 1.35, cool: 0.9, moves: ['sweep', 'fist', 'grab', 'needle'], poise: 190, knock: 0, boss: true, undying: true, kneel: 5 },
  reaper3: { name: '收割者', voice: 'roar', mutter: 'gurgle', hp: 700, speed: 1.45, wander: 0.5, turn: 2.4, radius: 0.46, sight: 30, reach: 1.85, swipe: 24, swipeTime: 1.35, cool: 1.4, moves: ['sweep', 'fist', 'plough', 'needle'], leap: [3.0, 5.0], leapDmg: 28, poise: 190, knock: 0, boss: true, undying: true, last: true },
  // leads the pack; soft in the chest only while it howls.
  alpha: { name: '低吼的那只', voice: 'growl', mutter: 'roar', hp: 900, speed: 3.6, wander: 0.8, turn: 4.6, radius: 0.36, sight: 20, reach: 1.15, swipe: 14, swipeTime: 0.6, cool: 2.0, leap: [1.6, 3.6], leapDmg: 18, poise: 120, knock: 0, short: true, pack: true, size: 1.4 },
  // blind: goes to what she last heard. Walk and she loses you; run, shoot or reload and she comes.
  nora: { name: '诺拉', voice: 'scream', mutter: 'hum', hp: 900, speed: 1.35, wander: 0.5, turn: 2.6, radius: 0.32, sight: 30, reach: 1.60, swipe: 20, swipeTime: 1.3, cool: 0.9, poise: 160, knock: 0, boss: true, blind: true, rage: {} },
  sturgeon: { name: '古斯塔夫', voice: 'roar', mutter: 'gurgle', hp: 1200, speed: 0, wander: 0, turn: 2.4, radius: 0.62, sight: 30, reach: 3.6, swipe: 22, poise: 330, knock: 0, boss: true, pool: true, rush: true, gas: false },
};

export const PLAYER = { hp: 100, walk: 1.4, run: 3.15, back: 0.95, turn: 2.7, radius: 0.24, slots: 6, pouch: 8 };
export const condition = (hp) => (hp > 66 ? { name: '良好', c: '#4fd46a', k: 0 } : hp > 33 ? { name: '注意', c: '#e3b23a', k: 0.45 } : { name: '危险', c: '#e2452f', k: 1 });

export { FILES } from './files.js';
