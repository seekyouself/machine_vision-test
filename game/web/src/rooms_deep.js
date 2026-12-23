// St. Agnes above and below, the service tunnel, the settling basin and Pier 3. Pictures: tools/rooms_deep.py.
import { PI, H, D, solids, look, type, chest, tube, outdoors } from './kitroom.js';

const ROW = ['A 排（上层）', 'B 排（中层）', 'C 排（下层）'];
/** The basin's water, for whatever lives in it: x0, z0, x1, z1. */
export const POOL = [-4.8, -2.4, 4.8, 2.0];

export const DEEP = {
  ward: {
    name: 'C 隔离病区', calm: (g) => (g.flag('matron') ? 'inside' : 'lullaby'), area: 2, amb: 'inside', surface: 'stone', map: [11.4, 3.6, 6.4, 2.7], bounds: [-6.8, -3.4, 6.8, 3.4],
    cams: [{ plate: 'ward1', zone: [-6.8, -3.4, 0.7, 3.4] }, { plate: 'ward2', zone: [-0.6, -3.4, 6.8, 3.4] }, { plate: 'ward3' }], catchers: [[-6.8, -3.4, 6.8, 3.4, 0.006]],
    build(k) {
      const bed = (x, z) => k.solid(x, z, 0.98, 2.05, 0.7); for (const x of [-5.4, -3.3, -1.5, 3.0, 4.9]) bed(x, -2.2); bed(-4.6, 2.25); bed(-2.3, 2.25);
      solids(k, [[1.0, 2.05, 1.95, 0.75, 1], [4.2, 2.3, 2.95, 0.9, 1.1], [2.4, 2.55, 0.6, 0.6, 0.8], [5.6, -0.1, 0.75, 0.75, 0.9], [1.9, -0.6, 0.8, 0.6, 0.5], [1.75, -1.35, 1.2, 0.3, 0.25, -20 * D], [6.25, -2.95, 0.6, 0.4, 1.3]]);
      k.ambient('#76867a', '#2a2e2a', 0.72); tube(k, -4.8, 0.3, 2.7, 20); tube(k, 1.4, 0.3, 2.7, 24); tube(k, 4.6, 0.3, 2.7, 13, { flicker: true }); k.lamp(2.2, 2.4, -3.0, '#ff2418', 8, { dist: 6 }); k.lamp(4.2, 1.5, 1.5, '#60ffc0', 4, { dist: 4 }); k.lamp(-1.6, 2.4, 0.4, '#b8d0c8', 5, { dist: 6 }); k.lamp(-6.2, 2.4, 2.4, '#88a8ff', 8, { dist: 7 });
    },
    doors: [{ id: 'wa1', at: [-6.55, 0], style: 'metal', to: { room: 'hstair', pos: [-1.0, 1.4], yaw: 0.6 } }, { id: 'wa2', at: [6.55, 1.2], style: 'metal', to: { room: 'pharm', pos: [-2.4, 1.3], yaw: H } }, { id: 'wa3', at: [0.8, -3.15], r: 0.8, style: 'metal', key: 'theatreKey', lockMsg: '手术室。门锁着。里面有人在哼摇篮曲。', useMsg: '用手术室的钥匙打开了门锁。', to: { room: 'theatre', pos: [0, 3.9], yaw: PI } }],
    items: [{ id: 'wa_key', item: 'recordsKey', pos: [3.5, 1.085, 2.1], at: [3.5, 1.55], ry: 0.3, scale: 1.5 }, { id: 'wa_red', item: 'herbR', pos: [-6.4, 0, -3.0], at: [-6.2, -2.4] }, { id: 'wa_shell', item: 'shells', n: 8, pos: [-3.3, 0.49, -1.6], at: [-3.3, -0.9] }, { id: 'wa_ribbon', item: 'ribbon', n: 1, pos: [5.3, 1.08, 2.3], at: [5.3, 1.6], scale: 1.6 }],
    spots: [look('tape', 4.5, 1.55, 0.4, '录音机里的带子还在转。', '一个女人在哼摇篮曲。哼到第三句，总是停下来，像在听有没有人哭。'), look('mon', 4.0, 1.6, 0.35, '监护仪上还有心跳。', '可是导线另一头，什么也没有连。'), look('bed1', -5.4, -0.95, 0.5, '病人的手腕绑在床栏上。床头卡写着：“已转院”。', '转院日期是下个星期二。'), look('wall', -3.2, 0.6, 0.5, '墙上刻着计数的道子。每五道一组，一共四十一组。'), look('bed3', 3.0, -0.95, 0.5, '她蜷在床上，脸朝着墙。', '后颈上有一排整齐的针孔。'), look('hazmat', -2.3, 1.0, 0.5, '穿防护服的人躺在病床上，也系着束缚带。', '他们连自己人也留下了。'), look('quiet', -0.4, -2.7, 0.5, '门边写着：“安静。她在听。”', '手术室的门缝里透出光来。'), look('sit', 2.4, 1.9, 0.4, '值班护士把所有的门卡都剪碎了，除了一张。', '那一张在护士长手里。'), look('cart', 1.6, 0.1, 0.4, '镇静剂的空瓶滚了一地。剂量够放倒一匹马。'), look('nurse', -5.35, 1.2, 0.4, '白大褂的口袋里有一双儿童手套。')],
    enemies: [{ id: 'e1', kind: 'patient', pos: [-0.5, 0.7], yaw: -H }, { id: 'e2', kind: 'nurse', pos: [3.4, 0.5], yaw: -H }, { id: 'e3', kind: 'crawler', pos: [-3.9, 0.4], yaw: H }],
  },
  pharm: {
    name: '配药室', safe: true, area: 2, amb: 'inside', surface: 'stone', map: [18.1, 3.8, 3.4, 2.4], bounds: [-3.1, -2.6, 3.1, 2.6],
    cams: [{ plate: 'pharm1', zone: [-3.1, -2.6, 3.1, 2.6] }, { plate: 'pharm2' }], catchers: [[-3.1, -2.6, 3.1, 2.6, 0.006]],
    build(k) {
      k.trunk(-2.55, -0.55, Math.PI / 2 - 0.08);
      solids(k, [[0.1, -0.35, 2.7, 1.0, 1], [-1.0, -2.42, 4.0, 0.4, 2.3], [2.92, -0.8, 0.4, 3.5, 2.3], [2.8, 1.85, 0.7, 1.0, 1.9], [2.15, 1.95, 0.7, 0.9, 0.9], [-1.75, 2.2, 0.6, 0.6, 0.8], [0.95, 2.2, 0.6, 0.6, 0.6], [1.4, 1.95, 0.4, 0.4, 0.4], [-2.8, 2.3, 0.35, 0.35, 1.3]]);
      k.ambient('#80907f', '#2e302a', 0.75); tube(k, -0.4, -0.2, 2.7, 26); tube(k, 1.6, 1.9, 2.7, 10); k.lamp(0.5, 1.3, -0.7, '#60ffc8', 4, { dist: 4 }); k.lamp(-2.4, 2.4, 2.0, '#88a8ff', 8, { dist: 6 }); k.lamp(2.4, 1.6, 1.8, '#c8e4ff', 5, { dist: 4 });
    },
    doors: [{ id: 'ph1', at: [-2.85, 1.4], style: 'metal', to: { room: 'ward', pos: [6.0, 1.2], yaw: -H } }],
    items: [{ id: 'ph_note', file: 'formula', pos: [-0.35, 0.94, -0.05], at: [-0.35, 0.45], ry: -0.3 }, { id: 'ph_spray', item: 'spray', pos: [1.6, 0.0, 0.92], at: [1.6, 0.9] }, { id: 'ph_blue', item: 'herbB', pos: [-2.8, 0, -1.8], at: [-2.6, -1.6] }],
    spots: [type([-1.95, -0.25], 0.5), chest([-1.95, -0.95], 0.5), { id: 'mix', at: [0.45, 0.4], r: 0.7, run: async (g) => {
      if (g.flag('serum')) return g.ui.say(['三只量瓶都空了。']); await g.ui.say(['三只量瓶：八份、五份、两份。', '只有八份的瓶子里装着原液。瓶身上没有别的刻度。']); if (await g.ui.choice('动手配药？', ['动手', '算了']) !== 0) return;
      if (!(await g.ui.flasks([8, 5, 2], [8, 0, 0], (v) => v[1] === 1))) return; g.audio.play('power'); await g.ui.say(['把剩下的一份倒进离心机。', '机器嗡嗡地转了一分钟，吐出一支乳白色的针剂。']); if (!(await g.ui.pickup('serum', 1)) || !(await g.give('serum', 1))) return; g.setFlag('serum'); } },
      look('shelf', -1.2, -1.6, 0.6, '架子上的药从下往上被搬空了。', '够得着的都拿走了。最上面一排是维生素，没有人要。'), look('fridge', 1.9, 0.83, 0.5, '冷藏柜还在运转。里面只剩一排空试管架。', '标签：“04 —— 每周二补充”。'), look('doc', -1.6, 1.6, 0.5, '药剂师靠在墙边。左臂上是自己扎的针孔，从手腕一直排到肩膀。', '他在自己身上试药。最后一针旁边写着：“有效？”'), look('forgive', 0.6, 1.8, 0.5, '墙上写着：“原谅我们”。', '字迹很工整，像开处方一样。'), look('scope', 1.5, 0.5, 0.35, '显微镜下的东西还在动。', '……正在往光的方向动。')],
    enemies: [],
  },
  morgue: {
    name: '停尸间', area: 2, amb: 'inside', surface: 'stone', map: [7.0, 0.4, 4.2, 2.6], bounds: [-3.8, -3.1, 3.8, 3.1],
    cams: [{ plate: 'morgue1', zone: [-3.8, -3.1, 3.8, 3.1] }, { plate: 'morgue2' }], catchers: [[-3.8, -3.1, 3.8, 3.1, 0.006]],
    build(k) {
      solids(k, [[-1.3, 0.1, 0.9, 2.12, 0.95, 4 * D], [1.5, 0.1, 0.9, 2.12, 0.95, -3 * D], [1.43, -2.25, 0.78, 1.85, 0.35], [-1.39, -2.85, 0.78, 0.6, 1.2], [0.35, -1.2, 0.3, 0.3, 1.6], [3.35, -0.75, 0.6, 0.8, 0.8], [3.35, -1.9, 0.7, 1.35, 0.75], [-2.45, 2.5, 1.95, 0.95, 0.4], [-0.4, 2.7, 1.9, 0.5, 0.3], [1.7, 2.75, 1.9, 0.5, 0.3], [3.4, 2.4, 0.6, 0.6, 0.8]]);
      k.ambient('#7c8a80', '#262a28', 0.74); tube(k, -1.3, 0.1, 2.7, 26); tube(k, 1.5, 0.1, 2.7, 14); k.lamp(-3.5, 2.4, 1.5, '#ffd890', 8, { dist: 5 }); k.lamp(3.2, 2.5, 2.6, '#88a8ff', 8, { dist: 6 }); k.lamp(0.6, 0.6, -2.0, '#b0d8ff', 4, { dist: 4 });
    },
    doors: [{ id: 'mo1', at: [-3.55, 1.5], style: 'stairs', to: { room: 'hstair', pos: [1.2, 1.2], yaw: -H } }, { id: 'mo2', at: [3.5, 0.8], style: 'metal', flag: 'hatch', lockMsg: ['铁门上写着“泵房”。', '门闩在另一边。'], to: { room: 'pump', pos: [3.0, -1.3], yaw: -H } }],
    items: [{ id: 'mo_note', file: 'autopsy', pos: [3.3, 0.70, -2.1], at: [2.7, -2.0], ry: 0.3 }, { id: 'mo_44', item: 'ammo44', n: 6, pos: [3.3, 0.70, -1.55], at: [2.7, -1.5] }, { id: 'mo_green', item: 'herbG', pos: [-3.45, 0, -0.6], at: [-3.2, -0.6] }],
    spots: [{ id: 'drawer', at: [-0.2, -2.3], r: 0.85, run: async (g) => {
      await g.ui.say(['三排六列的冷柜。标签从 A1 排到 C6，大多数都写着“无名氏”。']); if (!g.flag('crank')) { if (!g.has('crank')) return g.ui.say(['柜门没有把手，只有一排六角形的孔。', '墙上写着：“摇把已收回病案室。拉手都拆了，免得它们自己出来。”']); g.take('crank'); g.setFlag('crank'); g.audio.play('unlock'); await g.ui.say(['摇把插进去，正好。']); } if (await g.ui.choice('拉开一个冷柜？', ['拉开', '算了']) !== 0) return; const r = await g.ui.choice('哪一排？', [...ROW, '算了']); if (r > 2) return; const c = await g.ui.choice(`${'ABC'[r]} 排，第几格？`, ['1', '2', '3', '4', '5', '6', '算了']); if (c > 5) return; const id = 'ABC'[r] + (c + 1); g.audio.play('door');
      if (['B2', 'C5', 'A6'].includes(id)) return g.ui.say([`${id} 本来就是开着的。里面空了。`, '柜门内侧全是抓痕。']);
      if (id === 'B4') { if (g.flag('drawer')) return g.ui.say(['她安静地躺着。你把柜门推了回去。']); await g.ui.say(['一位年长的护士。标签上写着：“护士长 M·霍尔特 随身物品”。', '白布下面没有人。只有一套叠好的制服，和口袋里的一把钥匙。']); if (!(await g.ui.pickup('theatreKey', 1)) || !(await g.give('theatreKey', 1))) return; g.setFlag('drawer'); g.audio.play('slam'); await g.ui.say(['身后的裹尸袋动了一下。']); g.audio.play('groan'); g.spawn('b1'); return; }
      if (!g.flag('d_' + id) && !g.flag('morgueWoke')) { g.setFlag('morgueWoke'); await g.ui.say([`${id}。白布下面的脚趾动了一下。`]); g.audio.play('scream'); g.spawn('b2'); return; } g.setFlag('d_' + id); return g.ui.say([[`${id}。空的。标签上写着：“已转院”。`, `${id}。一个很瘦的男人。胸口缝着一排黑线。`, `${id}。白布下面是另外几个人的一部分。你把它推了回去。`][(r * 6 + c) % 3]]); } },
      look('slab', -1.3, 1.5, 0.5, '台上的人盖着白布。白布贴着脸的地方，正在一起一伏。', '……没有。看错了。'), look('slab2', 1.5, 1.5, 0.5, '这一张台子是空的。血一直拖到门口。'), look('drawerC5', 1.9, -1.2, 0.5, 'C5 拉得很长。上面的人侧躺着，像在睡觉。'), look('wall', -1.0, 2.1, 0.4, '墙上写着：“他们不睡觉”。'), look('drain', 0.1, 0.9, 0.35, '排水口堵住了。堵住它的是头发。')],
    enemies: [{ id: 'e1', kind: 'patient', pos: [0.2, 1.8], yaw: PI }, { id: 'b1', kind: 'shambler', pos: [1.7, 1.9], yaw: PI, hidden: true }, { id: 'b2', kind: 'runner', pos: [-0.1, -1.9], yaw: 0, hidden: true }],
  },
  theatre: {
    name: '手术室', area: 2, amb: 'inside', surface: 'stone', map: [12.2, 0.2, 5, 3.1], bounds: [-5.6, -4.6, 5.6, 4.6],
    cams: [{ plate: 'theatre1', zone: [-5.6, -4.6, 0.5, 4.6] }, { plate: 'theatre2', zone: [-0.5, -4.6, 5.6, 4.6] }], catchers: [[-5.6, -4.6, 5.6, 4.6, 0.006]],
    build(k) {
      solids(k, [[0, -0.6, 0.85, 2.0, 0.95, 12 * D], [-4.95, -1.2, 0.62, 1.9, 0.95], [4.98, -0.9, 0.62, 1.9, 0.95], [-1.5, -2.6, 0.7, 0.6, 0.9], [2.0, 1.9, 0.9, 0.7, 0.5], [3.9, -3.9, 1.0, 0.7, 1], [1.4, -2.45, 0.5, 0.5, 1.3], [5.2, 0.9, 0.6, 0.6, 0.8]]);
      k.ambient('#7e9088', '#2c302e', 0.80); k.lamp(0, 2.65, -0.6, '#eafff0', 60, { shadow: true, spot: [0, 0, -0.5], angle: 1.35, dist: 13 }); k.lamp(0, 3.9, 2.6, '#cfe8ee', 22, { dist: 11 }); k.lamp(-3.8, 3.8, 2.4, '#dff4d8', 12, { dist: 8 }); k.lamp(3.8, 3.8, 2.4, '#dff4d8', 14, { dist: 8 }); k.lamp(0, 3.6, -4.2, '#ffc07a', 8, { dist: 7 }); k.lamp(1.7, 2.6, 4.3, '#ff2418', 7, { dist: 6 });
    },
    props: [{ id: 'ox1', kind: 'oxygen', pos: [-4.85, 2.9] }, { id: 'ox2', kind: 'oxygen', pos: [4.8, 3.0] }, { id: 'ox3', kind: 'oxygen', pos: [4.6, -2.9] }, { id: 'ox4', kind: 'oxygen', pos: [-4.5, -3.6] }],
    doors: [{ id: 'th1', at: [0, 4.35], r: 0.8, style: 'metal', flag: 'matron', lockMsg: '门把手转不动。有人从外面锁上了它。', to: { room: 'ward', pos: [0.8, -2.4], yaw: 0 } }],
    items: [{ id: 'th_shell', item: 'shells', n: 6, pos: [-1.5, 0.80, -2.6], at: [-1.6, -2.0] }, { id: 'th_ammo', item: 'ammo9', n: 15, pos: [3.8, 0.0, 2.9], at: [3.7, 2.8] }, { id: 'th_spray', item: 'spray', pos: [-4.7, 0.92, -0.7], at: [-4.2, -0.7] }, { id: 'th_note', file: 'matron', pos: [1.9, 0.01, -1.4], at: [1.9, -1.4], ry: 0.5 }],
    spots: [{ id: 'table', at: [0, 0.75], r: 0.7, run: async (g) => { if (g.flag('matron')) return g.ui.say(['手术灯还亮着。台子上空了。']); if (g.flag('matronUp')) return g.ui.say(['现在不是看这个的时候。']); await g.ui.say(['手术台上有一个襁褓。', '里面裹着一只洋娃娃，脸上缠满了纱布。', '你碰到它的时候，歌声停了。']); g.setFlag('matronUp'); g.audio.play('scream'); g.shake(0.6); g.spawn('boss'); g.audio.ambience('boss'); await g.ui.say(['她没有眼睛。', '她在听。']); } },
      look('gallery', 2.6, -3.7, 0.7, '看台的玻璃后面坐满了人。', '学生、医生、穿西装的人。没有一个人动。'), look('sink', -4.2, -1.6, 0.5, '洗手池里泡着一排手术器械，摆得一丝不苟。'), look('monitor', 1.2, -1.9, 0.4, '监护仪上一条直线。', '隔很久，才跳一下。'), look('exitw', -3.4, 3.9, 0.6, '墙上写着：“放我出去”。', '是孩子的高度。')],
    enemies: [{ id: 'boss', kind: 'matron', pos: [-3.6, -3.4], yaw: 0.7, hidden: true }],
    calm: (g) => (g.flag('matron') ? 'inside' : 'lullaby'),
    onEnter: async (g) => { if (!g.flag('matron') && !g.flag('matronUp')) { g.audio.play('unlock'); await g.ui.say(['门在身后自己锁上了。', '手术灯下面有人在哼歌。']); } },
    onKill: async (g, e) => { if (e.id !== 'boss') return; g.audio.ambience('inside'); await g.wait(2.2); g.setFlag('matron'); g.audio.play('unlock'); await g.ui.say(['歌声停了。这一次没有再响起来。', '她的手里攥着一张门禁卡。']); await g.ui.pickup('staffCard', 1); if (!(await g.give('staffCard', 1))) { g.s.box.push({ id: 'staffCard', n: 1 }); await g.ui.say(['身上放不下了。你把卡放进了道具箱里。']); } await g.ui.say(['绿道制药，B4。', '门锁弹开了。']); },
  },
  tunnel: {
    name: '检修隧道', area: 3, amb: 'inside', surface: 'wet', map: [15.1, 0.5, 8.2, 1.2], bounds: [-8.5, -1.7, 5.9, 1.5],
    cams: [{ plate: 'tunnel1', zone: [-8.5, -1.7, 7.4, 1.5] }, { plate: 'tunnel2' }], catchers: [[-8.5, -1.7, 7.4, 1.5, 0.006]],
    build(k) {
      k.trunk(3.35, 1.14, Math.PI + 0.06);
      solids(k, [[-3.0, 0, 2.0, 1.05, 0.6], [-6.8, -1.2, 0.8, 0.7, 0.7], [4.75, 1.15, 0.8, 0.6, 0.6], [5.6, -1.25, 0.62, 0.62, 0.9], [1.0, -1.4, 0.5, 0.6, 0.8], [-5.8, 1.15, 0.5, 0.6, 0.8], [1.8, -1.25, 0.5, 0.35, 0.3], [-7.4, 1.25, 0.6, 0.4, 2], [-5.0, 0.9, 0.6, 0.5, 0.25]]);
      k.ambient('#687068', '#2a241a', 0.72); for (const x of [-7, -3, 1, 5]) k.lamp(x, 2.3, -0.5, '#ffc070', 13, { shadow: x === 1 || x === -3, spot: [x, 0, -0.2], angle: 1.35, dist: 8 }); for (const x of [-7, -3, 1, 5]) k.lamp(x, 2.2, -0.3, '#ffc070', 4, { dist: 6 }); k.lamp(-3.8, 0.7, 0.25, '#ff9a48', 5, { dist: 4, flicker: true });
    },
    doors: [{ id: 'tu1', at: [-8.2, 0], style: 'metal', to: { room: 'train', pos: [4.4, -0.7], yaw: 0 } }, { id: 'tu2', at: [4.2, -1.45], style: 'metal', to: { room: 'sewer', pos: [7.2, 3.4], yaw: -H } }, { id: 'tu3', at: [-1.0, 1.25], style: 'metal', key: 'pumpKey', lockMsg: '泵房。门锁着，锁孔里塞着一团湿棉花。', to: { room: 'pump', pos: [-2.3, -1.95], yaw: 0 } }],
    items: [{ id: 'tu_note', file: 'tunneler', pos: [0.4, 0.012, 0.7], at: [0.4, 0.6], ry: 0.8 }, { id: 'tu_ammo', item: 'ammo9', n: 12, pos: [-6.7, 0, 0.9], at: [-6.7, 0.7] }, { id: 'tu_shell', item: 'shells', n: 6, pos: [3.1, 0, 1.15], at: [3.1, 0.9] }],
    spots: [type([3.65, 0.55], 0.45), chest([3.0, 0.55], 0.45), look('trolley', -3.0, -0.85, 0.55, '检修平车上躺着一个人，盖着自己的外套。', '有人推着他走了很远。推车的人不见了。'), look('sit1', 1.0, -0.85, 0.4, '维修工的头灯还亮着，照着对面的墙。', '墙上写着：“它在水里。”'), look('sit2', -5.8, 0.6, 0.4, '防护服里面灌满了水。'), look('volt', -1.9, -1.35, 0.5, '配电箱。标着“沉淀池 主回路”。', '里面只有一张字条：“开关在下面。先把它引到水里。”'), look('tick', -0.8, 0.65, 0.35, '天花板上有个通风口。', '月光照进来，刚好照出地上的一只手印。朝着这边。'), look('rat', 0.2, 1.2, 0.3, '老鼠没有跑。它在盯着水沟看。')],
    enemies: [{ id: 'e1', kind: 'worker', pos: [-0.8, 0.0], yaw: -H }, { id: 'e2', kind: 'crawler', pos: [3.0, 0.2], yaw: -H }],
  },
  basin: {
    name: '沉淀池', area: 3, amb: 'inside', surface: 'wet', map: [8.6, 2.3, 7.2, 2.7], bounds: [-8.6, -5.6, 8.6, 5.6],
    cams: [{ plate: 'basin1', zone: [-8.6, -5.6, 0.7, 5.6] }, { plate: 'basin2', zone: [-0.7, -5.6, 8.6, 5.6] }], catchers: [[-8.6, 2.0, 8.6, 5.6, 0.006], [-8.6, -5.6, 8.6, -2.4, 0.006], [-8.6, -2.4, -4.8, 2.0, 0.006], [4.8, -2.4, 8.6, 2.0, 0.006]],
    build(k) {
      k.solid(0, -0.2, 9.75, 4.55, 0.3); for (const x of [-5.6, 0, 5.6]) { k.solid(x, 5.35, 0.66, 0.5, 4); if (x) k.solid(x, -5.35, 0.66, 0.5, 4); }
      solids(k, [[0, -5.35, 3.3, 0.55, 2.2], [-3.3, 2.2, 2.9, 0.12, 0.9], [3.65, -2.6, 2.2, 0.12, 0.9], [-5.0, -1.4, 0.12, 2.0, 0.9], [-7.5, 4.85, 1.3, 0.9, 0.9], [6.9, 4.8, 0.62, 0.62, 0.9], [7.6, -4.7, 0.62, 0.62, 0.9], [5.6, 4.4, 0.95, 0.65, 0.6], [-3.0, 4.9, 0.5, 0.4, 0.3], [-7.9, -4.8, 0.9, 0.8, 0.7], [8.1, 4.9, 0.4, 0.4, 0.8], [-4.6, -4.4, 0.8, 0.8, 0.4], [7.95, 3.4, 0.6, 0.5, 0.8]]);
      k.ambient('#5e7068', '#262a1c', 0.78); for (const [x, z, i] of [[-6, -5.2, 18], [4.6, -5.2, 17], [-3.2, 5.2, 16], [-8.2, 1, 12], [8.2, -0.6, 13]]) k.lamp(x, 3.0, z, '#ffc070', i, { dist: 10 }); k.lamp(0, 5.8, 0, '#a8d0d8', 40, { shadow: true, spot: [0, 0, 0], angle: 1.3, dist: 16 }); k.lamp(0, 0.2, -0.2, '#60ff50', 5, { dist: 7 }); k.lamp(-3.4, 3.4, 3.2, '#ffdcae', 34, { dist: 11 }); k.lamp(3.6, 3.2, 3.4, '#cfe4dc', 34, { dist: 11 }); k.lamp(0, 3.6, -4.2, '#9fc4d8', 18, { dist: 9 }); k.lamp(8.3, 2.7, 2, '#ff2418', 8, { dist: 6 }); this.arc = k.lamp(0, 0.4, -0.2, '#9ad8ff', 0, { dist: 14 });
    },
    tick(w, dt, t) { this.arc.intensity = w.live > 0 ? 40 + Math.random() * 90 : 0; if (w.live > 0) w.live -= dt; },
    doors: [{ id: 'ba1', at: [8.35, 2.0], r: 0.8, style: 'metal', to: { room: 'sewer', pos: [-4.9, -4.5], yaw: 0 } }, { id: 'ba2', at: [-6.0, -5.35], r: 0.8, style: 'metal', flag: 'leech', lockMsg: '货运电梯。面板上写着：“检测到池内有活动物体，电梯锁定。”', key: 'staffCard', keyMsg: '货运电梯。读卡器要求刷绿道的职员卡。', useMsg: '刷了艾琳·沃斯的职员卡。绿灯亮了：“B4”。', to: { room: 'lab', pos: [-6.5, 1.8], yaw: H } }],
    items: [{ id: 'ba_note', file: 'basin', pos: [6.3, 0.012, 3.0], at: [6.2, 3.0], ry: 0.4 }, { id: 'ba_44', item: 'ammo44', n: 6, pos: [4.0, 0, 4.7], at: [3.8, 4.4] }, { id: 'ba_shell', item: 'shells', n: 10, pos: [-6.9, 0, 3.9], at: [-6.7, 3.9] }, { id: 'ba_green', item: 'herbG', pos: [2.4, 0, -5.0], at: [2.4, -4.7] }, { id: 'ba_red', item: 'herbR', pos: [-7.9, 0, -3.8], at: [-7.7, -3.8] }, { id: 'ba_spray', item: 'spray', pos: [-1.2, 0, 4.9], at: [-1.2, 4.6] }],
    spots: [{ id: 'lever', at: [1.2, -4.7], r: 0.7, run: async (g) => {
      if (g.flag('leech')) return g.ui.say(['总闸已经跳了。水面上漂着一层白沫。']); const e = g.enemies.find((q) => q.id === 'boss'); if (!e) return g.ui.say(['配电柜的总闸。几根粗电缆从柜子里一直垂进水里。', '指示灯是绿的。随时可以合闸。', '……水里好像有什么东西翻了个身。']);
      if ((g.volt ?? 0) > 0) { g.audio.play('deny'); return g.ui.hint('电容还没有充满'); } g.volt = 16; g.world.live = 1.4; g.audio.play('power'); g.audio.play('zap'); g.shake(0.8); e.shock(); } },
      look('cable', -0.6, -3.1, 0.6, '电缆泡在水里，胶皮已经烂了。', '合闸的时候，最好别碰到水。'), look('pipe', -2.6, -4.6, 0.5, '进水管。管口的铁栅栏被从里面撑开了。', '撑开它的东西，现在在池子里。'), look('body', -6.2, 2.7, 0.5, '防护服的胸口印着绿道的标志。', '下半身不见了。'), look('worker', 7.4, 3.8, 0.4, '他的安全绳还系在栏杆上。绳子的另一头是空的。'), look('wall', -0.4, 4.7, 0.5, '墙上写着：“不会有人来了”。'), look('drums', -7.0, 4.4, 0.6, '绿色铁桶，全都空了。二十三只。', '全倒进了这个池子。'), look('swim', 4.0, -4.7, 0.6, '牌子上写着：“沉淀池。禁止游泳，禁止吸烟。”', '下面是一双脱得整整齐齐的雨靴。')],
    enemies: [{ id: 'boss', kind: 'leech', pos: [0, -0.2], yaw: PI, hidden: true }],
    onStep: (g) => { if (g.flag('leech') || g.flag('leechUp') || g.player.pos.x > 3.6) return; g.setFlag('leechUp'); g.spawn('boss'); g.audio.ambience('boss'); g.audio.play('roar'); g.shake(0.6); g.ui.hint('水里有东西'); },
    onKill: async (g, e) => { if (e.id !== 'boss') return; g.audio.ambience('inside'); await g.wait(2.4); g.setFlag('leech'); g.audio.play('unlock'); await g.ui.say(['它慢慢沉了下去。', '池水冒了一会儿泡，然后平静了。', '“货运电梯：已解锁。”']); },
  },
  pier: {
    name: '三号码头', area: 3, amb: 'street', surface: 'stone', map: [9.2, 5.3, 10, 2.1], bounds: [-10.8, -3.25, 9.6, 4.2],
    cams: [{ plate: 'pier2', zone: [0.3, -3.3, 9.7, 4.3] }, { plate: 'pier1', zone: [-10.9, -3.3, 1.4, 4.3] }], catchers: [[-11, -1.0, 10, 4.5, 0.006], [-11, -3.5, 10, -1.0, 0.062]],
    floorY: (x, z) => (z < -1.0 ? 0.058 : 0),
    build(k) {
      for (const x of [-10, -5.6, -0.2, 6.2]) k.solid(x, -3.05, 0.46, 0.46, 0.5); solids(k, [[5.6, -2.55, 0.25, 0.25, 3], [-2.6, -2.7, 0.25, 0.25, 3], [-6.9, -2.7, 0.25, 0.25, 3], [7.6, -2.7, 0.25, 0.25, 3], [3.4, 1.45, 0.12, 2.75, 0.9], [-3.4, 2.8, 0.12, 2.45, 0.9], [2.4, 3.9, 1.4, 0.4, 1], [-2.0, 0.6, 0.9, 0.7, 0.4], [4.9, 1.6, 0.9, 0.7, 0.4], [-5.4, 2.3, 0.8, 0.7, 0.4], [1.7, 1.4, 0.75, 0.75, 0.9], [-8.6, -1.6, 0.8, 0.8, 0.8], [-8.0, -0.75, 0.75, 0.75, 0.7], [8.9, -1.7, 0.6, 1.0, 0.5], [8.7, 0.9, 1.9, 1.9, 0.35], [-8.7, 3.4, 1.9, 0.6, 0.3], [-7.0, -2.35, 0.5, 0.5, 0.8], [3.0, -2.5, 0.5, 0.5, 0.8]]);
      k.ambient('#5c6c88', '#33291f', 1.05); k.lamp(5.6, 3.4, -2.5, '#ffb468', 44, { dist: 13 }); k.lamp(-2.6, 3.4, -2.6, '#ffb468', 44, { dist: 13 }); k.lamp(0.2, 5.2, -4.6, '#ffeccc', 60, { shadow: true, spot: [0.4, 0, 0.2], angle: 0.75, dist: 14 }); k.lamp(12, 2, -11, '#ff6a28', 30, { dist: 16, flicker: true }); k.lamp(-12, 2, -10, '#ff6a28', 26, { dist: 16, flicker: true }); k.lamp(-9.5, 3, 0, '#8fa6d8', 10, { dist: 8 }); this.sky = outdoors(k, 0.8, 500);
    },
    tick(w, dt) { this.sky(w, dt); },
    props: [{ id: 'gs1', kind: 'gas', pos: [6.6, -1.4] }, { id: 'gs2', kind: 'gas', pos: [-6.0, -0.2] }, { id: 'gs3', kind: 'gas', pos: [4.2, -2.4] }, { id: 'gs4', kind: 'gas', pos: [-3.9, -2.3] }, { id: 'gs5', kind: 'gas', pos: [0.4, 3.4] }],
    doors: [{ id: 'pi1', at: [-10.5, -1], r: 0.8, style: 'metal', flag: 'never', lockMsg: '电梯停在下面，不动了。', to: { room: 'lab', pos: [6.4, 1.75], yaw: -H } }, { id: 'pi2', at: [-0.42, -2.95], r: 0.8, style: 'metal', flag: 'free', lockMsg: '跳板。渡轮的汽笛响了一声。', end: true }],
    items: [{ id: 'pi_note', file: 'voss', pos: [-8.0, 0.012, 0.6], at: [-8.0, 0.5], ry: 0.6 }, { id: 'pi_44', item: 'ammo44', n: 12, pos: [-7.3, 0.06, -1.7], at: [-7.2, -1.7] }, { id: 'pi_shell', item: 'shells', n: 10, pos: [8.3, 0.06, -2.4], at: [8.1, -2.3] }, { id: 'pi_spray', item: 'spray', pos: [-9.4, 0.0, 2.6], at: [-9.2, 2.5] }, { id: 'pi_ammo', item: 'ammo9', n: 24, pos: [6.0, 0, 3.4], at: [5.9, 3.3] }, { id: 'pi_green', item: 'herbG', pos: [-0.8, 0, 3.9], at: [-0.8, 3.6] }, { id: 'pi_red', item: 'herbR', pos: [8.9, 0, 3.2], at: [8.7, 3.0] }],
    spots: [look('sign', -6.9, -2.1, 0.65, '“三号码头 霍林湾渡轮公司”。', '时刻表上最后一班是：天亮。'), look('evac', 7.6, -2.1, 0.5, '“撤离点。妇女和儿童先上船。每人一件行李。”', '“被咬者不得登船。没有例外。”'), look('queue', -2.0, 1.4, 0.6, '行李排成一条长队，从仓库一直排到跳板前。', '人不在了。队还在。'), look('godleft', -10.2, -3.0, 0.7, '墙上写着：“上帝坐渡轮走了”。'), look('dawn', -10.2, 2.4, 0.6, '粉笔写的字：“天亮开船”。', '下面有几十个人的签名。'), look('line', 3.0, 3.3, 0.5, '有人在地上画了一条线，写着“活人站这边”。', '线的两边都躺着人。'), look('wheel', 1.7, 2.1, 0.4, '轮椅上放着一张船票和一双毛线袜。'), look('water', 8.2, -3.0, 0.4, '水面在烧。漂着的油顺着潮水往城里流。')],
    enemies: [{ id: 'z1', kind: 'shambler', pos: [4.6, 0.4], yaw: -H }, { id: 'z2', kind: 'cop', pos: [2.2, -1.2], yaw: -H }, { id: 'boss', kind: 'tyrant', pos: [3.2, -0.4], yaw: -H, hidden: true }, { id: 'r1', kind: 'runner', pos: [9.0, 2.6], yaw: -H, hidden: true }, { id: 'r2', kind: 'runner', pos: [8.6, -0.6], yaw: -H, hidden: true }],
    onStep: async (g) => {
      if (g.flag('final') || g.player.pos.x < -4.6) return; g.setFlag('final'); g.lock++; try { g.audio.play('radio'); await g.ui.say(['“看见你了！快上船，我们马上解缆！”', '仓库的屋顶塌了下来。']); g.audio.play('roar'); g.audio.play('slam'); g.shake(1); await g.ui.say(['它又长大了。', '04 号。艾琳·沃斯的弟弟。']); } finally { g.lock--; }
      g.spawn('boss'); g.audio.ambience('boss'); const e = g.enemies.find((q) => q.id === 'boss'); if (g.has('serum') && (await g.ui.choice('把血清装进左轮，打进它的身体？', ['打进去', '算了'])) === 0) { g.take('serum'); g.setFlag('dosed'); e.hp *= 0.62; e.regen = 0; e.set('stagger'); g.audio.shot('magnum'); g.audio.play('roar'); g.ui.hint('它的伤口不再愈合了'); }
    },
    onKill: async (g, e) => { if (e.id !== 'boss') return; for (const q of g.enemies) if (!q.dead) q.kill({ dir: { x: 0, z: 1 } }); g.audio.ambience('street'); await g.wait(2.6); g.setFlag('free'); g.audio.play('radio'); await g.ui.say(['它跪了下去，伸出那只还像人的手。', '然后不动了。', '“快！上跳板！”']); },
  },
};
