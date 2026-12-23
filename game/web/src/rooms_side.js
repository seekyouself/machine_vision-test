// The places off the main road that have to be searched: where the keys are. Pictures: tools/rooms_side.py; colliders measured off the
// same sets by tools/cover.py.
import { PI, H, D, look, type, chest, tube } from './kitroom.js';
import SOLIDS from './solids.json';

const box = (k, id) => SOLIDS[id].forEach((c) => k.solid(...c));
const cam = (plate, ...zone) => (zone.length ? { plate, zone } : { plate });

export const SIDE = {
  // ------------------------------------------------------------ Cannery Street
  diner: {
    name: '马洛餐馆', area: 0, amb: 'inside', surface: 'stone', map: [19.4, 6.0, 2.9, 1.5], bounds: [-5, -3.5, 5, 3.5],
    cams: [cam('diner1', -5, -3.5, 1.6, 3.5), cam('diner2', 0.8, -3.5, 5, 3.5), cam('diner3')], catchers: [[-5, -3.5, 5, 3.5, 0.006]],
    build(k) {
      box(k, 'diner'); k.ambient('#7a7468', '#33241a', 0.72); k.lamp(-1.2, 2.3, 0.4, '#ffb46a', 24, { shadow: true, spot: [-1.2, 0, 0.4], angle: 1.4, dist: 10 }); k.lamp(-2.9, 2.0, -1.4, '#ffb46a', 8, { dist: 6 }); k.lamp(2.35, 1.9, 2.5, '#ffb46a', 9, { dist: 6 }); k.lamp(3.7, 2.8, -0.4, '#d8f0d0', 12, { shadow: true, spot: [3.7, 0, -0.4], angle: 1.4, dist: 8, flicker: true }); k.lamp(4.3, 0.9, 2.2, '#ff5a2a', 6, { dist: 5 }); k.lamp(-4.6, 1.9, -1.1, '#4a78ff', 9, { dist: 6 });
    },
    doors: [{ id: 'di1', at: [-4.75, 1.5], style: 'glass', to: { room: 'street', pos: [5.55, -4.87], yaw: -H } }, { id: 'di2', at: [3.9, -3.25], to: { room: 'kitchen', pos: [2.5, 2.35], yaw: PI } }],
    items: [{ id: 'd_key', item: 'carKey', pos: [3.0, 0.004, 0.75], at: [2.9, 0.7], ry: 0.8, scale: 1.6 }, { id: 'd_ammo', item: 'ammo9', n: 12, pos: [2.32, 0.75, 2.62], at: [2.32, 2.1] }, { id: 'd_herb', item: 'herbG', pos: [-4.5, 0, -0.55], at: [-4.3, -0.4] }, { id: 'd_note', file: 'order', pos: [0.75, 1.06, -1.42], at: [0.8, -0.8], ry: 0.3 }],
    spots: [look('cop', 3.75, 0.0, 0.6, '一名巡警，脸朝下趴着。胸牌上写着：“布兰特”。', '墙上那一排弹孔和人差不多高。他打中了，可是它们没有停。'), look('juke', 4.2, 2.4, 0.95, '点唱机还亮着，放完一首就自己换下一首。', '今晚点得最多的是《带我回港湾》。'), look('counter', -1.4, -0.75, 0.5, '柜台上摆着六只盘子。鸡蛋已经干了。', '没有人付账。'), look('till', 1.4, -0.9, 0.4, '收银机的抽屉弹开着。钱一张都没少。'), look('booth', -2.7, 2.1, 0.5, '卡座里的牛奶杯底下压着一张字条：', '“我去打个电话。别乱跑。——爸爸”'), look('mirror', -2.4, -2.3, 0.5, '酒架后面的镜子碎了。', '每一块碎片里都有一个你。'), look('side', 4.7, -2.0, 0.5, '侧门通往隔壁。门缝里塞着湿毛巾。', '有人想把烟挡在外面，或者把声音挡在里面。'), look('dead', -1.7, 0.2, 0.45, '他手里还攥着餐刀，刀尖弯了。')],
    enemies: [{ id: 'e1', kind: 'shambler', pos: [-2.2, -0.1], yaw: H }, { id: 'e2', kind: 'worker', pos: [3.9, -2.7], yaw: 0, hidden: true }],
    onTake: async (g, it) => { if (it.id !== 'd_key' || g.flag('dinerWoke')) return; g.setFlag('dinerWoke'); g.audio.play('slam'); g.shake(0.3); await g.ui.say(['厨房的弹簧门自己开了。']); g.audio.play('groan'); g.spawn('e2'); },
  },
  kitchen: {
    name: '餐馆 后厨', area: 0, amb: 'inside', surface: 'stone', map: [22.6, 6.0, 1.9, 1.5], bounds: [-4, -3, 4, 3],
    cams: [cam('kitchen1', -1.1, -3, 4, 3), cam('kitchen2', -4, -0.6, 0.2, 3), cam('kitchen3', -4, -3, -1.1, -0.6)], catchers: [[-4, -3, 4, 3, 0.006]],
    build(k) { box(k, 'kitchen'); k.ambient('#7c8478', '#2c2822', 0.72); tube(k, 1.2, 0.3, 2.6, 26); tube(k, -2.4, 1.4, 2.6, 9, { flicker: true }); k.lamp(1.35, 1.7, -2.4, '#ffbe78', 9, { dist: 5 }); k.lamp(-2.6, 2.2, -1.9, '#9ac8ff', 10, { dist: 5 }); },
    doors: [{ id: 'ki1', at: [2.5, 2.75], to: { room: 'diner', pos: [3.9, -2.75], yaw: 0 } }],
    items: [{ id: 'k_shell', item: 'shells', n: 6, pos: [1.96, 0.895, -0.18], at: [2.35, -0.1] }, { id: 'k_spray', item: 'spray', pos: [-1.65, 0.004, -2.6], at: [-1.75, -2.4] }, { id: 'k_blue', item: 'herbB', pos: [-3.45, 0, -1.55], at: [-3.2, -1.5] }, { id: 'k_ammo', item: 'ammo9', n: 10, pos: [3.6, 0.004, 1.2], at: [3.4, 1.2] }],
    spots: [look('stove', 1.35, -2.1, 0.6, '炉子还开着小火。锅里的东西已经烧成了炭。', '……闻起来不像牛肉。'), look('yard', 3.7, -2.0, 0.75, '通往后院的铁门。门把手烫得没法碰。', '外面着火了。'), look('cook', 0.15, -1.9, 0.5, '洗碗工靠着灶台。围裙口袋里有一张船票。', '是今晚的。'), look('cold', -2.6, -2.0, 0.5, '钩子上挂着三个麻袋。', '中间那个，在往下滴水。'), look('plates', 0.6, 1.2, 0.5, '满地都是碎盘子。', '最后几只码得好好的，像是有人摔到一半，忽然不生气了。'), look('shelf', -3.2, 1.2, 0.5, '罐头一个不剩。架子上贴着：“每人限拿一个”。')],
    enemies: [{ id: 'e1', kind: 'crawler', pos: [-2.7, -1.3], yaw: 0.4 }, { id: 'e2', kind: 'shambler', pos: [-0.6, 1.0], yaw: H, mode: 'eat' }],
  },
  drug: {
    name: '科尔文药店', area: 0, amb: 'inside', surface: 'wood', map: [12.4, 4.5, 2.3, 1.7], bounds: [-4, -3.25, 4, 3.25],
    cams: [cam('drug1', -4, -3.25, 1.4, 3.25), cam('drug2', 0.4, -3.25, 4, 3.25)], catchers: [[-4, -3.25, 4, 3.25, 0.006]],
    build(k) { box(k, 'drug'); k.ambient('#74826f', '#2c241c', 0.70); tube(k, -2.1, 0.2, 2.7, 22); tube(k, -1.0, -2.4, 2.7, 11); k.lamp(3.4, 1.9, -0.6, '#30ff80', 12, { dist: 7 }); k.lamp(-2.15, 1.4, -1.5, '#ffd8a0', 4, { dist: 4 }); k.lamp(2.4, 2.4, 1.6, '#cfe0d0', 9, { shadow: true, spot: [2.4, 0, 1.2], angle: 1.35, dist: 7 }); },
    doors: [{ id: 'dr1', at: [3.75, 1.6], style: 'glass', to: { room: 'street', pos: [-5.5, -11.13], yaw: H } }],
    items: [{ id: 'dr_key', item: 'key203', pos: [0.3, 0.955, -2.99], at: [0.3, -2.5], ry: 0.5, scale: 1.5 }, { id: 'dr_note', file: 'closed', pos: [-0.25, 1.075, -1.45], at: [-0.25, -0.95], ry: -0.25 }, { id: 'dr_spray', item: 'spray', pos: [-2.7, 0.955, -3.0], at: [-2.7, -2.4] }, { id: 'dr_red', item: 'herbR', pos: [-0.6, 0, 2.85], at: [-0.6, 2.7] }, { id: 'dr_green', item: 'herbG', pos: [-3.3, 0, -0.75], at: [-3.0, -0.7] }],
    spots: [look('shelves', -1.8, -2.5, 0.5, '药瓶码得很整齐，标签全都朝外。', '止痛药那一格空了。整整一格。'), look('micro', -3.3, -1.0, 0.45, '柜台上摆着显微镜。载玻片标着“河水，三号渠，周二”。', '里面的东西很小，动得很快。'), look('back', 2.9, -2.9, 0.55, '通往后面配药间的门。钥匙断在了锁孔里。'), look('queue', 0.1, 1.5, 0.45, '她手里攥着一张处方：儿童退烧药，一瓶。', '药就掉在离她两步远的地方。'), look('sit', -3.1, 0.75, 0.5, '他坐在墙边等叫号。', '手里的号码是 88。墙上的叫号牌停在 41。'), look('wall', -3.6, 0.2, 0.5, '墙上写着：“不会有人来帮忙”。'), look('rack', 1.4, 0.9, 0.6, '货架倒了。底下压着的人往门口伸着手。')],
    enemies: [{ id: 'e1', kind: 'nurse', pos: [2.3, -2.2], yaw: -H }, { id: 'e2', kind: 'shambler', pos: [-2.6, 2.2], yaw: H }],
  },
  upper: {
    name: '旅馆 二楼走廊', area: 0, amb: 'inside', surface: 'wood', map: [15.4, 0.2, 7.0, 0.95], bounds: [-6, -1.2, 6, 1.2],
    cams: [cam('upper1', -6, -1.2, 0.4, 1.2), cam('upper2', -0.4, -1.2, 6, 1.2), cam('upper3')], catchers: [[-6, -1.2, 6, 1.2, 0.010]],
    build(k) { box(k, 'upper'); k.ambient('#7d6a58', '#33201a', 0.76); k.lamp(-4.8, 2.3, 0, '#ffb870', 12, { shadow: true, spot: [-4.8, 0, 0], angle: 1.35 }); k.lamp(-2.9, 2.6, 0.1, '#86a4ff', 14, { shadow: true, spot: [-2.9, 0, 0.1], angle: 0.8 }); k.lamp(1.0, 2.3, 0, '#ffb870', 14, { shadow: true, spot: [1.0, 0, 0], angle: 1.35 }); k.lamp(4.9, 1.9, 0, '#8fa6d8', 8, { dist: 5 }); k.lamp(-5.4, 0.4, -0.8, '#ff9a48', 3, { dist: 3, flicker: true }); },
    doors: [{ id: 'up1', at: [-5.75, 0], style: 'metal', to: { room: 'hotel', pos: [4.6, 0.55], yaw: -H } }, { id: 'up2', at: [-1.1, -0.95], key: 'key203', lockMsg: ['203 室。门锁着。', '门上挂着“请勿打扰”，背面写着：“科尔文药店，R.科尔文”。'], to: { room: 'r203a', pos: [1.9, 1.95], yaw: PI } }, { id: 'up3', at: [3.6, -0.95], to: { room: 'r206a', pos: [1.9, 1.95], yaw: PI } }],
    items: [{ id: 'up_ammo', item: 'ammo9', n: 14, pos: [2.5, 0.012, -0.75], at: [2.5, -0.55] }, { id: 'up_herb', item: 'herbG', pos: [-4.9, 0, 0.9], at: [-4.8, 0.7] }],
    spots: [look('d201', -4.0, -0.75, 0.5, '201 室。门里有流水声。', '水从门缝底下漫出来，是温的。'), look('d202', -3.8, 0.75, 0.5, '202 室。门上贴着字条：“我们去码头了，别等我们。”'), look('d204', 0.35, 0.8, 0.45, '204 室的门开了一条缝，被里面的床顶住了。', '床在慢慢地动。'), look('d207', 3.6, 0.8, 0.5, '207 室。木板是从外面钉的。', '有人用粉笔写着：“一家四口，勿开。”'), look('wall', -2.4, -0.7, 0.4, '墙上写着：“它们听得见”。'), look('stairs', 5.0, 0, 0.6, '楼梯口堆满了家具。整层楼的衣柜都在这儿了。'), look('maid', -0.3, 0.55, 0.4, '客房部的人。推车倒在走廊那头。', '毛巾叠成了天鹅的样子。'), look('cand', -5.3, -0.6, 0.4, '电梯口点着五支蜡烛。', '他们在等电梯。电梯一直没有来。')],
    enemies: [{ id: 'e1', kind: 'shambler', pos: [2.2, 0.1], yaw: -H }, { id: 'r1', kind: 'runner', pos: [4.4, 0.1], yaw: -H, hidden: true }],
    onEnter: async (g) => { if (!g.flag('safe') || g.flag('upWoke')) return; g.setFlag('upWoke'); g.audio.play('slam'); await g.ui.say(['207 室的木板掉了一块。']); g.audio.play('scream'); g.spawn('r1'); },
  },
  r203a: {
    name: '旅馆 203 室', safe: true, area: 0, amb: 'safe', surface: 'wood', map: [16.6, -1.1, 2.3, 1.15], bounds: [-3.2, -2.5, 3.2, 2.5],
    cams: [cam('r203a1', -3.2, -2.5, 1.2, 2.5), cam('r203a2', 0.4, -2.5, 3.2, 2.5)], catchers: [[-3.2, -2.5, 3.2, 2.5, 0.010]],
    build(k) { box(k, 'r203a'); k.trunk(-0.15, 2.12, PI + 0.05); k.ambient('#7a7462', '#33261a', 0.76); k.lamp(0.4, 2.4, 0.9, '#ffc080', 22, { shadow: true, spot: [0.4, 0, 0.6], angle: 1.4, dist: 8 }); k.lamp(-2.8, 1.7, -0.4, '#ffb870', 6, { dist: 5 }); k.lamp(2.4, 1.6, -0.8, '#ffc88a', 6, { dist: 4 }); k.lamp(-0.2, 2.0, -2.2, '#86a4ff', 10, { dist: 6 }); },
    doors: [{ id: 'ra1', at: [1.9, 2.25], to: { room: 'upper', pos: [-1.1, -0.5], yaw: 0 } }],
    items: [{ id: 'r3_note', file: 'corvin', pos: [2.58, 0.67, -0.42], at: [2.35, 0.15], ry: 1.2 }, { id: 'r3_ribbon', item: 'ribbon', n: 2, pos: [0.5, 0.012, -1.9], at: [0.5, -1.7], scale: 1.8 }, { id: 'r3_green', item: 'herbG', pos: [1.2, 0, -2.2], at: [1.2, -2.0] }, { id: 'r3_shell', item: 'shells', n: 6, pos: [-2.9, 0.004, 0.35], at: [-2.6, 0.4] }],
    spots: [type([-0.4, 1.5], 0.5), chest([0.15, 1.5], 0.5), look('corvin', -1.5, -1.0, 0.6, '药剂师科尔文。他把被子拉到了胸口，眼镜叠好放在枕边。', '左手腕上绑着自己写的标签：“如果我动了，请开枪。”', '他没有动。'), look('sorry', -2.8, 0.55, 0.45, '墙上写着：“对不起”。', '写字的手很稳。'), look('photos', 2.8, -1.4, 0.65, '桌边钉着病历的复印件。每一份都来自圣艾格尼丝，每一份都写着“已转院”。'), look('clock', -1.2, -1.6, 0.4, '床头的钟走得很准。', '药瓶是空的。他数着时间吃的。'), look('bath', 2.35, -2.1, 0.45, '浴室。浴缸里堆满了书和仪器。')],
    enemies: [],
  },
  r206a: {
    name: '旅馆 经理室', area: 0, amb: 'inside', surface: 'wood', map: [20.0, -1.1, 2.3, 1.15], bounds: [-3.2, -2.5, 3.2, 2.5],
    cams: [cam('r206a1', -3.2, -2.5, 1.2, 2.5), cam('r206a2', 0.4, -2.5, 3.2, 2.5)], catchers: [[-3.2, -2.5, 3.2, 2.5, 0.010]],
    build(k) { box(k, 'r206a'); k.ambient('#7d6a58', '#33201a', 0.76); k.lamp(0.6, 2.4, 0.8, '#ffba78', 22, { shadow: true, spot: [0.6, 0, 0.5], angle: 1.4, dist: 8 }); k.lamp(-1.4, 1.3, -1.1, '#c8ffd0', 4, { dist: 4 }); k.lamp(2.8, 1.8, 1.1, '#ffb870', 6, { dist: 5 }); k.lamp(-0.2, 2.0, -2.2, '#86a4ff', 9, { dist: 6 }); },
    doors: [{ id: 'rb1', at: [1.9, 2.25], to: { room: 'upper', pos: [3.6, -0.5], yaw: 0 } }],
    items: [{ id: 'r6_note', file: 'manager', pos: [-0.2, 0.80, -0.78], at: [-0.2, -0.3], ry: -0.2 }, { id: 'r6_ammo', item: 'ammo9', n: 12, pos: [-2.55, 0.004, -0.55], at: [-2.3, -0.6] }, { id: 'r6_red', item: 'herbR', pos: [1.6, 0, -2.2], at: [1.6, -2.0] }],
    spots: [{ id: 'safe', at: [2.75, -0.75], r: 0.65, run: async (g) => {
      if (g.flag('safe')) return g.ui.say(['保险箱开着。里面空了。']); g.setFlag('sawSafe'); await g.ui.say(['墙上的保险箱。转盘要拨三个数。']); const c = await g.ui.code('保险箱密码（三位）', 3); if (c == null) return; if (c !== '346') { g.audio.play('deny'); return g.ui.say(['拉不开。', '药剂师科尔文好像替经理记过密码。他住在 203 室。']); }
      g.audio.play('unlock'); if (!(await g.ui.pickup('serviceKey', 1)) || !(await g.give('serviceKey', 1))) return; g.setFlag('safe'); if (!(await g.give('ammo44', 6))) g.s.box.push({ id: 'ammo44', n: 6 }); await g.ui.say(['里面还有一盒点四四子弹，和一叠没寄出去的退房账单。', '走廊里有什么东西在撞门。']); g.audio.play('slam'); } },
      { id: 'hooks', at: [2.0, -2.05], r: 0.6, run: async (g) => { await g.ui.say(['钥匙柜。二楼那一排，每间房一只钩子。', '201、202、205、207 的钥匙都挂着。', '203、204、206 的钩子是空的。']); } },
      look('boss', -0.75, -0.4, 0.68, '经理坐在自己的椅子上。桌上的账算完了最后一笔。', '手枪掉在脚边。'), look('box', -2.2, 1.7, 0.5, '录音机里的磁带转到了头，发出嗒、嗒的声音。'), look('paint', 2.7, 0.4, 0.45, '画挂歪了。它原来是挂在保险箱前面的。'), look('floor', 0.4, 0.7, 0.45, '地上全是登记卡。每一张的“退房日期”都空着。')],
    enemies: [{ id: 'e1', kind: 'patient', pos: [-1.6, 1.5], yaw: H }],
  },
  // ------------------------------------------------------------ Customs Avenue
  flat: {
    name: '301 室', area: 1, amb: 'inside', surface: 'wood', map: [0.4, 0.3, 3.2, 2.2], bounds: [-3.4, -2.7, 3.4, 2.7],
    cams: [cam('flat1', -0.6, -2.7, 3.4, 2.7), cam('flat2', -3.4, -2.7, 0.4, 2.7)], catchers: [[-3.4, -2.7, 3.4, 2.7, 0.006]],
    build(k) { box(k, 'flat'); k.ambient('#7a7056', '#33261a', 0.74); k.lamp(0.75, 2.0, 0.35, '#ffc080', 20, { shadow: true, spot: [0.75, 0, 0.35], angle: 1.4, dist: 8 }); k.lamp(-2.3, 2.0, 0.4, '#ffc080', 9, { dist: 5 }); k.lamp(-1.3, 2.1, 1.4, '#ffc080', 9, { dist: 6 }); k.lamp(-1.7, 1.8, -2.4, '#86a4ff', 8, { dist: 5 }); },
    doors: [{ id: 'fl1', at: [3.15, 1.6], to: { room: 'astair', pos: [-2.4, 1.9], yaw: H } }],
    items: [{ id: 'fl_key', item: 'chiefKey', pos: [-2.72, 0.765, 0.42], at: [-2.4, 0.85], ry: 0.7, scale: 1.5 }, { id: 'fl_note', file: 'captain', pos: [-2.72, 0.765, -0.35], at: [-2.3, -0.75], ry: 1.4 }, { id: 'fl_44', item: 'ammo44', n: 6, pos: [2.85, 0.004, -1.35], at: [2.6, -1.4] }, { id: 'fl_green', item: 'herbG', pos: [-3.0, 0, 1.35], at: [-2.8, 1.3] }],
    spots: [look('wall', -2.9, -0.95, 0.8, '一整面墙都是照片和红线。中间是一张城市地图。', '所有的线都穿过同一个地方：三号渠。'), look('table', 0.75, 1.05, 0.52, '桌上摆着两副餐具。只有一副用过。'), look('photo', 2.45, -0.7, 0.5, '照片上，局长搂着一个穿病号服的小女孩。', '背面写着：“第 5 号。她叫小满。”'), look('bowl', 2.3, 2.2, 0.5, '狗食盆。上面写着“中士”。', '盆是空的，舔得很干净。'), look('tape', -0.7, 0.75, 0.5, '录音带：“……我签了字。每个星期二我都签字。他们说那只是运药的车……”'), look('uniform', 0.75, -0.95, 0.4, '制服叠在椅子上。肩章被剪了下来。'), look('north', 2.2, -2.35, 0.5, '卧室门锁着。床单从门缝里拖出来一角。'), look('win', -1.7, -2.3, 0.5, '窗户钉死了。从木板缝里能看见分局大厅的灯。')],
    enemies: [{ id: 'd1', kind: 'dog', pos: [1.8, -1.6], yaw: 0.6 }],
  },
  chief: {
    name: '局长办公室', area: 1, amb: 'inside', surface: 'wood', map: [16.6, 0.2, 2.9, 2.1], bounds: [-3.7, -2.9, 3.7, 2.9],
    cams: [cam('chief1', -0.8, -2.9, 3.7, 2.9), cam('chief2', -3.7, -2.9, 0.6, 2.9)], catchers: [[-3.7, -2.9, 3.7, 2.9, 0.010]],
    build(k) { box(k, 'chief'); k.ambient('#76785e', '#33241a', 0.76); k.lamp(0.6, 2.7, 1.0, '#ffc080', 26, { shadow: true, spot: [0.6, 0, 0.8], angle: 1.4, dist: 9 }); k.lamp(-2.4, 2.5, 0.4, '#ffc080', 13, { shadow: true, spot: [-2.4, 0, 0.4], angle: 1.35, dist: 8 }); k.lamp(0.2, 1.6, -1.0, '#ffd8a0', 5, { dist: 4 }); k.lamp(1.7, 2.0, -2.5, '#9ab4ff', 9, { dist: 6 }); k.lamp(-1.7, 2.0, -2.5, '#9ab4ff', 9, { dist: 6 }); },
    doors: [{ id: 'cf1', at: [-3.45, 1.4], to: { room: 'police', pos: [6.2, -1.6], yaw: -H } }],
    items: [{ id: 'ch_memo', file: 'evidence', pos: [0.38, 0.815, -0.78], at: [0.38, -0.25], ry: 0.3 }, { id: 'ch_44', item: 'ammo44', n: 6, pos: [1.0, 0.012, -2.3], at: [1.2, -2.1] }, { id: 'ch_spray', item: 'spray', pos: [2.9, 0.006, 1.25], at: [2.7, 1.2] }, { id: 'ch_shell', item: 'shells', n: 8, pos: [-3.3, 0.006, -0.9], at: [-3.0, -0.8] }],
    spots: [look('captain', -1.7, -0.75, 0.55, '局长。门是从里面反锁的。', '他把最后一颗子弹留到了最后，可是没有用上。'), look('desk', -0.4, -0.35, 0.5, '桌上铺着辖区地图。圣艾格尼丝医院被他反复涂黑，纸都磨破了。'), look('radio', 1.05, -0.35, 0.4, '电台调在州警察局的频道。', '对面有人在说话，每一句都是：“请等待指示。”'), look('clock', 2.85, 2.05, 0.5, '落地钟。这一座还在走。', '大厅那座要是也走着，现在大概没有人能进侦探室。'), look('door', -3.0, 0.6, 0.45, '门的内侧全是抓痕。', '敲门的声音，原来是从这里传出来的。'), look('shelf', 3.0, 0.1, 0.45, '年度最佳分局。连续九年。', '最后一座奖杯是绿道制药捐的。'), look('board', -2.3, 2.3, 0.5, '黑板上写着：“周二 23:00 三号渠 —— 别派人去”。', '签名是他自己的。')],
    enemies: [{ id: 'e1', kind: 'cop', pos: [2.3, 0.1], yaw: -H }],
  },
  // ------------------------------------------------------------ St. Agnes
  records: {
    name: '病案室', area: 2, amb: 'inside', surface: 'stone', map: [2.6, 1.0, 3.6, 2.35], bounds: [-4, -3, 4, 3],
    cams: [cam('records1', 0.2, -3, 4, 3), cam('records2', -4, -0.3, 0.6, 3), cam('records3', -4, -3, 0.6, -0.1)], catchers: [[-4, -3, 4, 3, 0.006]],
    build(k) { box(k, 'records'); k.ambient('#7a8a78', '#2a2c28', 0.72); tube(k, -1.9, 0.5, 2.6, 22); tube(k, 1.7, 0.7, 2.6, 15); k.lamp(-2.85, 2.4, -1.2, '#dff4d8', 8, { dist: 5 }); k.lamp(-1.0, 2.4, -1.2, '#dff4d8', 6, { dist: 5, flicker: true }); k.lamp(2.7, 1.3, -0.6, '#60ffb0', 4, { dist: 4 }); },
    doors: [{ id: 'rc1', at: [3.75, 1.5], style: 'metal', to: { room: 'hospital', pos: [-1.38, -2.4], yaw: 0 } }],
    items: [{ id: 'rc_file', file: 'transfer', pos: [2.58, 0.775, -0.35], at: [2.55, 0.72], ry: 0.9 }, { id: 'rc_crank', item: 'crank', pos: [-1.95, 0.004, -2.45], at: [-1.95, -2.25], ry: 0.7, scale: 1.4 }, { id: 'rc_ammo', item: 'ammo9', n: 14, pos: [-0.35, 0.004, -2.5], at: [-0.35, -2.25] }, { id: 'rc_blue', item: 'herbB', pos: [3.5, 0, -2.0], at: [3.3, -1.9] }, { id: 'rc_44', item: 'ammo44', n: 4, pos: [-3.3, 0.004, 2.65], at: [-3.0, 2.5] }],
    spots: [look('screen', 2.4, 0.6, 0.5, '缩微胶片机停在同一页：“转院目的地：——”', '后面是空的。四十一份，全是空的。'), look('racks', -1.95, -0.9, 0.45, 'A 到 H。每一份病历都薄得不像话。', '里面只有一张签名页。'), look('racks2', -0.35, -0.9, 0.45, 'S 到 Z。V 那一格被整个抽走了。', '“沃斯，丹尼尔”——标签还在。'), look('medic', -1.7, 1.2, 0.5, '他倒在一地的病历上。', '手里抓着的那份写着自己的名字。'), look('floors', -3.5, 1.2, 0.5, '楼层图。地下一层旁边有人用铅笔补了一行：“再往下，泵房。通三号渠。”'), look('lied', 3.5, 0.6, 0.45, '墙上写着：“他们撒谎”。'), look('chest', -3.1, 0.45, 0.4, '工具箱。盖子里贴着：“冷柜摇把用完请归位。它会自己打开的那几格除外。”')],
    enemies: [{ id: 'e1', kind: 'nurse', pos: [-0.35, -1.3], yaw: 0 }, { id: 'e2', kind: 'crawler', pos: [0.6, 1.9], yaw: H }],
  },
  // ------------------------------------------------------------ below
  pump: {
    name: '泵房', area: 3, amb: 'inside', surface: 'wet', map: [16.4, -2.0, 3.4, 1.9], bounds: [-3.8, -2.8, 3.8, 2.8],
    cams: [cam('pump1', -3.8, -2.8, 0.8, 2.8), cam('pump2', 0, -2.8, 3.8, 2.8)], catchers: [[-3.8, -2.8, 3.8, 2.8, 0.006]],
    build(k) { box(k, 'pump'); k.ambient('#66746c', '#28241a', 0.72); k.lamp(-0.9, 3.0, 0.2, '#ffc070', 26, { shadow: true, spot: [-0.9, 0, 0.2], angle: 1.4, dist: 9 }); k.lamp(2.2, 3.0, 0.2, '#ffc070', 20, { shadow: true, spot: [2.2, 0, 0.2], angle: 1.4, dist: 9 }); k.lamp(0.2, 2.2, -2.5, '#ff2c1c', 5, { dist: 5 }); k.lamp(-3.2, 2.6, 2.2, '#88a8ff', 7, { dist: 6 }); },
    doors: [{ id: 'pu1', at: [-2.3, -2.5], style: 'metal', to: { room: 'tunnel', pos: [-1.0, 0.85], yaw: PI } }, { id: 'pu2', at: [3.5, -1.3], style: 'metal', bolt: 'hatch', boltMsg: ['门闩锈死了。你用肩膀顶了三下，它才让开。', '门那边是停尸间。以后可以从这里抄近路。'], to: { room: 'morgue', pos: [2.9, 0.8], yaw: -H } }],
    items: [{ id: 'pu_wheel', item: 'valveWheel', pos: [-0.75, 0.02, 1.95], at: [-0.75, 1.75], ry: 0.4, scale: 1.1 }, { id: 'pu_44', item: 'ammo44', n: 6, pos: [3.3, 0.004, 1.1], at: [3.0, 1.0] }, { id: 'pu_green', item: 'herbG', pos: [-3.4, 0, -2.3], at: [-3.2, -2.1] }, { id: 'pu_shell', item: 'shells', n: 8, pos: [0.8, 0.004, -2.55], at: [0.8, -2.45] }],
    spots: [look('bench', -3.0, 1.3, 0.55, '墙上有三个挂手轮的钩子。红色和白色的还在。', '中间那只空着，下面写着“黄——借给三号渠，记得还！”'), look('board', 2.1, -2.1, 0.55, '控制板。三只压力表，三种说法。', '红灯旁边写着：“池子满了。它也饱了。”'), look('hazmat', 0.4, 1.1, 0.45, '绿道的防护服。他是从水沟里爬上来的。', '手套上有黄色的漆。'), look('worker', 3.0, 0.35, 0.45, '维修工坐着睡着了。', '……不是睡着了。'), look('water', 1.55, 0.3, 0.4, '格栅下面的水在往上顶。一下，一下，像心跳。'), look('down', 3.4, -0.4, 0.4, '墙上写着：“它在下面”，箭头朝着地板。')],
    enemies: [{ id: 'e1', kind: 'worker', pos: [2.4, 0.6], yaw: -H }, { id: 'e2', kind: 'crawler', pos: [-2.9, 0.2], yaw: 0 }],
  },
  voss: {
    name: '沃斯的办公室', safe: true, area: 3, amb: 'inside', surface: 'stone', map: [3.9, 6.3, 2.6, 1.5], bounds: [-3, -2.4, 3, 2.4],
    cams: [cam('voss1', -3, -2.4, 0.9, 2.4), cam('voss2', 0, -2.4, 3, 2.4)], catchers: [[-3, -2.4, 3, 2.4, 0.006]],
    build(k) { box(k, 'voss'); k.ambient('#78887f', '#2a2a28', 0.74); tube(k, -0.6, 0.3, 2.6, 22); k.lamp(1.9, 2.4, 0.3, '#dff4e8', 9, { dist: 6 }); k.lamp(-0.6, 1.3, -1.1, '#60ffb0', 5, { dist: 4 }); k.lamp(-2.0, 2.0, 1.9, '#ff2418', 5, { dist: 5 }); },
    doors: [{ id: 'vo1', at: [-0.9, 2.15], style: 'metal', to: { room: 'lab', pos: [-1.0, 4.4], yaw: PI } }],
    items: [{ id: 'vo_note', file: 'vossPass', pos: [-0.15, 0.765, -1.35], at: [-0.15, -0.8], ry: 0.2 }, { id: 'vo_44', item: 'ammo44', n: 6, pos: [-2.4, 0.004, 0.55], at: [-2.2, 0.5] }, { id: 'vo_spray', item: 'spray', pos: [1.5, 0.004, -2.0], at: [1.3, -1.8] }, { id: 'vo_red', item: 'herbR', pos: [2.6, 0, 1.5], at: [2.4, 1.4] }, { id: 'vo_green', item: 'herbG', pos: [2.2, 0, 1.6], at: [2.1, 1.5] }],
    spots: [look('kids', 2.35, 0.15, 0.65, '床头贴着四张蜡笔画。', '最上面那张写着：“10 月 4 日，我 17 岁了！姐姐给我做了蛋糕。”', '画上的两个人都在笑。'), look('bed', 1.7, -0.8, 0.5, '实验室里摆着一张病床，铺着卡通床单。', '他在这里住了三个星期。'), look('term', -0.7, -0.9, 0.6, '屏幕上反复跳出同一行字：“撤销同意书：权限不足。”'), look('board', -2.6, -0.2, 0.5, '软木板上是渡轮时刻表，和两张撕下来的码头地图。', '她早就想带他走。'), look('medic', 1.0, 1.5, 0.45, '一个研究员靠在墙边。胸口别着的卡片写着：“04 号项目 负责人”。', '有人朝他开了一枪，只开了一枪。'), look('writ', -1.9, 1.9, 0.5, '墙上写着：“沃斯知道”。', '下面是另一个人的字：“我知道。”')],
    enemies: [],
  },
};
