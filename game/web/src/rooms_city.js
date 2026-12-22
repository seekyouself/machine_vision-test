// The second half of the night: under the hotel, across the park and down. Pictures come from tools/rooms_city.py and
// rooms_under.py; what stands here is the part the player can touch.
const PI = Math.PI, H = PI / 2, D = PI / 180;
const solids = (k, list) => list.forEach((c) => k.solid(...c));
const say = (...t) => async (g) => g.ui.say(t);
const type = (at, r = 0.7) => ({ id: 'type', at, r, run: (g) => g.typewriter() }), chest = (at, r = 0.7) => ({ id: 'box', at, r, run: (g) => g.itemBox() });

/** Greenway's three intake valves, turned in the order the shift sheet gives. */
const ORDER = 'RLY', VALVES = { L: '左边的红色阀门', Y: '中间的黄色阀门', R: '右边的红色阀门' };
const valve = (c, x) => ({ id: 'valve' + c, at: [x, -4.0], r: 0.6, run: async (g) => {
  if (g.flag('drain')) return g.ui.say(['闸门已经升起来了。']); if (await g.ui.choice(`转动${VALVES[c]}？`, ['转动', '算了']) !== 0) return;
  const s = (g.s.flags.valves ?? '') + c; g.audio.play('unlock'); g.audio.play('door');
  if (!ORDER.startsWith(s)) { g.s.flags.valves = ''; g.audio.play('deny'); return g.ui.say(['水管剧烈地抖了几下，压力表的指针掉回零。', '顺序不对，得从头来。']); }
  g.s.flags.valves = s; if (s !== ORDER) return g.ui.say(['阀门转动了。水声变了一点。']);
  g.setFlag('drain'); g.audio.play('power'); g.shake(0.4); await g.ui.say(['脚下传来沉重的震动，水位开始下降。', '货运电梯的指示灯亮了。']);
} });

export const CITY = {
  garage: {
    name: '地下停车场 P2', area: 1, amb: 'inside', surface: 'stone', map: [6.6, 3.2, 7, 4.1], bounds: [-8, -5.6, 8, 5.2],
    cams: [{ plate: 'garage1', zone: [-8, -5.6, 0.6, 5.2] }, { plate: 'garage2', zone: [-0.4, -5.6, 8, 5.2] }], catchers: [[-8, -5.6, 8, 5.2, 0.006]],
    build(k) {
      for (const x of [-4.6, 0, 4.6]) k.solid(x, -0.9, 0.56, 0.56, 3);
      k.solid(-3.45, -3.55, 1.85, 4.5, 1.3, 4 * D); k.solid(1.15, 0.35, 1.85, 4.5, 1.3, 28 * D); k.solid(2.45, -3.75, 1.85, 4.4, 1.3, -4 * D); k.solid(5.75, -3.65, 1.9, 4.3, 1.4, 4 * D);
      solids(k, [[-1.9, -2.0, 0.6, 0.5, 0.4], [-7.55, 1.05, 0.7, 0.6, 0.8], [-5.7, 3.0, 0.45, 1.4, 1, -28 * D], [-4.3, 3.9, 1.4, 0.45, 1, 15 * D], [-7.3, 4.45, 0.7, 0.9, 0.8], [7.45, 4.6, 0.7, 0.7, 0.9], [-7.3, -4.9, 0.7, 0.7, 0.5], [7.3, -5.1, 0.6, 0.6, 0.6], [4.35, 3.35, 1.7, 0.5, 0.3, 45 * D], [6.95, 2.4, 0.4, 0.4, 0.3]]);
      k.ambient('#75806f', '#2a2a24', 0.62); k.lamp(-5.6, 2.6, 0.9, '#d8f0c8', 26, { shadow: true, spot: [-5.6, 0, 0.9], angle: 1.4, dist: 11 }); k.lamp(4.9, 2.6, 1.2, '#d8f0c8', 24, { shadow: true, spot: [4.9, 0, 1.2], angle: 1.4, dist: 11 }); k.lamp(-3.4, 2.5, -3.4, '#c8e0c0', 8, { dist: 7 }); k.lamp(-0.6, 0.9, -1.8, '#ffd29a', 7, { dist: 5 }); k.lamp(8.4, 2.2, -3.2, '#7a9cff', 9, { dist: 7 }); k.lamp(-0.9, 3.0, 0.4, '#88a8ff', 5, { dist: 6 });
    },
    doors: [{ id: 'g1', at: [-7.7, -1.2], style: 'metal', to: { room: 'hotel', pos: [4.7, -1.2], yaw: -H } }, { id: 'g2', at: [-5.4, -5.3], style: 'metal', to: { room: 'apartment', pos: [-1.4, 2.1], yaw: PI } }, { id: 'g3', at: [7.7, 2.75], style: 'metal', to: { room: 'hospital', pos: [-4, 2.4], yaw: PI } },
      { id: 'g4', at: [7.6, -3.4], style: 'metal', key: 'boltCutter', useMsg: '用断线钳剪断了卷帘上的铁链。', lockMsg: '出车坡道的铁栅栏被铁链缠了三圈。没有工具弄不开。', to: { room: 'park', pos: [-5.5, 1.4], yaw: H } }],
    items: [{ id: 'g_shell', item: 'shells', n: 8, pos: [-6.6, 0, 1.55], at: [-6.6, 1.5] }, { id: 'g_ammo', item: 'ammo9', n: 15, pos: [-1.4, 0, -2.6], at: [-1.3, -2.6] }, { id: 'g_herb', item: 'herbG', pos: [6.7, 0, 4.7], at: [6.6, 4.4] }],
    spots: [{ id: 'mom', at: [-2.0, -4.9], r: 0.8, run: say('墙上用粉笔写着：“妈妈，我们去公园了。”', '后备箱敞着，车门也敞着。小孩的鞋掉了一只。') }, { id: 'red', at: [-0.4, 1.6], r: 0.7, run: say('车头撞在 B 柱上，大灯还亮着。', '司机爬出来了几步。') }, { id: 'burnt', at: [3.9, -2.2], r: 0.6, run: say('烧得只剩车架。车门是从里面锁上的。') }, { id: 'cop', at: [-6.9, 1.0], r: 0.6, run: say('一名巡警，背靠着墙。脚边全是弹壳。', '最后一发他留给了自己。') }, { id: 'lift', at: [-6.4, 4.4], r: 0.5, run: say('墙上刷着：“被咬的人走这边 →”。箭头指向医院。') }],
    enemies: [{ id: 'e1', kind: 'shambler', pos: [-2.4, 2.4], yaw: -H }, { id: 'e2', kind: 'crawler', pos: [4.2, -2.6], yaw: 0 }, { id: 'e3', kind: 'dog', pos: [6.1, 0.4], yaw: PI, mode: 'eat' }],
  },
  apartment: {
    name: '304 室', safe: true, area: 1, amb: 'inside', surface: 'wood', map: [7, 0.7, 3.9, 2.2], bounds: [-4.2, -2.9, 4.2, 2.9],
    cams: [{ plate: 'apartment1', zone: [-4.2, -2.9, 0.9, 2.9] }, { plate: 'apartment2', zone: [0.2, -2.9, 4.2, 2.9] }], catchers: [[-4.2, -2.9, 4.2, 2.9, 0.006]],
    build(k) {
      solids(k, [[-0.35, 0.35, 1.5, 0.95, 0.85], [-1.42, 0.4, 0.6, 0.55, 1.2], [-0.3, -0.5, 0.5, 0.5, 0.9], [0.85, 0.75, 0.75, 0.6, 0.5], [-3.55, -2.45, 0.9, 0.6, 1.6], [-3.62, -1.62, 0.75, 0.6, 1.0], [-3.75, 1.25, 0.75, 1.7, 0.8], [0.05, 2.5, 1.0, 0.6, 1.8], [3.86, -1.0, 0.68, 0.6, 0.9], [3.86, 0.55, 0.7, 2.15, 0.9], [3.75, 2.25, 0.8, 0.7, 1.6], [3.1, 2.5, 0.35, 0.6, 1.6], [2.1, 2.52, 1.0, 0.6, 0.5], [1.25, -2.5, 0.6, 0.55, 0.6], [1.95, -2.55, 0.5, 0.45, 0.4]]);
      k.ambient('#6f6a5c', '#2c2018', 0.60); k.lamp(-0.35, 2.0, 0.35, '#ffbe7a', 16, { shadow: true, spot: [-0.35, 0, 0.35], angle: 1.4, dist: 8 }); k.lamp(-0.4, 1.3, 0.3, '#ff9a48', 4, { dist: 5, flicker: true }); k.lamp(-3.2, 0.9, -1.3, '#9ab8ff', 4, { dist: 4, flicker: true }); k.lamp(-1.9, 1.5, -1.6, '#7a9cff', 6, { dist: 5 }); k.lamp(2.2, 2.2, 1.2, '#dfe8ff', 7, { dist: 6 }); k.lamp(2.7, 2.0, -1.7, '#ffc084', 6, { dist: 5 });
    },
    doors: [{ id: 'a1', at: [-1.4, 2.65], to: { room: 'garage', pos: [-5.4, -4.7], yaw: 0 } }],
    items: [{ id: 'a_bolt', item: 'boltCutter', pos: [3.82, 0.90, -0.12], at: [3.2, -0.12], ry: H, scale: 1 }, { id: 'a_note', file: 'mother', pos: [0.22, 0.88, 0.18], at: [0.75, -0.05], ry: 0.4 }, { id: 'a_spray', item: 'spray', pos: [3.8, 0.895, 0.98], at: [3.2, 0.95] }, { id: 'a_ribbon', item: 'ribbon', n: 2, pos: [3.62, 0.895, 1.55], at: [3.2, 1.5], scale: 1.6 }],
    spots: [type([3.2, 1.35], 0.5), chest([2.1, 1.9], 0.6),
      { id: 'bath', at: [3.25, -2.45], r: 0.6, run: async (g) => g.ui.say(g.flag('mom') ? ['浴室里空了。门板内侧全是抓痕。'] : ['浴室门从外面钉死了四块木板。', '里面有人在哼歌。']) },
      { id: 'dad', at: [-1.6, -0.1], r: 0.5, run: say('他坐在自己的位置上，盘子里的东西一口没动。', '墙上写着：“对不起，安娜。”') }, { id: 'tv', at: [-2.9, -1.3], r: 0.6, run: say('没有信号。电视一直没有人关。') }, { id: 'kid', at: [-3.0, 1.9], r: 0.6, run: say('孩子的画。第一张是全家四个人。', '最后一张上，妈妈涂成了红色。') }],
    enemies: [{ id: 'mom', kind: 'shambler', pos: [3.25, -2.2], yaw: 0, hidden: true }],
    onTake: async (g, it) => { if (it.id !== 'a_bolt' || g.flag('mom')) return; g.setFlag('mom'); g.audio.play('slam'); g.shake(0.4); await g.ui.say(['哼歌的声音停了。', '木板从里面被撞断了。']); g.spawn('mom'); g.audio.play('groan'); },
  },
  hospital: {
    name: '圣艾格尼丝医院 急诊', area: 1, amb: 'inside', surface: 'stone', map: [14.4, 4.7, 5.4, 2.6], bounds: [-6, -3.2, 6, 3.2],
    cams: [{ plate: 'hospital1', zone: [-6, -3.2, 0.9, 3.2] }, { plate: 'hospital2', zone: [-0.2, -3.2, 6, 3.2] }], catchers: [[-6, -3.2, 6, 3.2, 0.006]],
    build(k) {
      solids(k, [[-4.35, -1.75, 2.75, 0.85, 1.05], [-2.75, -1.75, 0.5, 0.6, 0.8], [0.35, -2.1, 0.95, 2.0, 0.7], [2.35, -2.1, 0.95, 2.0, 0.7], [3.0, -2.9, 0.45, 0.45, 1.3], [5.35, -0.85, 0.5, 1.9, 1.0], [4.75, -2.45, 0.8, 0.6, 0.5], [-1.9, 0.15, 2.0, 0.9, 0.7, -16 * D], [0.67, 2.45, 2.6, 1.6, 0.3], [2.65, 2.45, 1.7, 0.9, 0.4], [-5.65, 1.1, 0.6, 1.8, 0.8], [-3.3, 1.75, 0.8, 0.7, 0.6], [4.9, 2.35, 0.8, 0.8, 0.9], [-5.6, -0.35, 0.5, 0.5, 0.5], [-0.42, -2.75, 0.3, 0.3, 1.6]]);
      k.ambient('#7c8a7c', '#2c302a', 0.70); k.lamp(-4.2, 2.6, 0.4, '#dff4d8', 24, { shadow: true, spot: [-4.2, 0, 0.4], angle: 1.4, dist: 9 }); k.lamp(1.9, 2.6, 0.4, '#dff4d8', 11, { shadow: true, spot: [1.9, 0, 0.4], angle: 1.4, dist: 9 }); k.lamp(4.6, 2.4, 0.6, '#cfe4cc', 5, { dist: 5, flicker: true }); k.lamp(5.7, 2.3, 0.1, '#ff2a1c', 9, { dist: 6 }); k.lamp(-4.4, 2.0, -2.4, '#ffc284', 6, { dist: 5 });
    },
    doors: [{ id: 'h1', at: [-4, 2.95], style: 'metal', to: { room: 'garage', pos: [7.2, 3.3], yaw: -H } }],
    items: [{ id: 'm_card', item: 'staffCard', pos: [-3.75, 1.065, -1.52], at: [-3.7, -1.0], ry: 0.3 }, { id: 'm_log', file: 'triage', pos: [-4.85, 1.065, -1.55], at: [-4.8, -1.0] }, { id: 'm_blue', item: 'herbB', pos: [-5.5, 0, 2.7], at: [-5.3, 2.5] }, { id: 'm_spray', item: 'spray', pos: [3.0, 1.06, -2.85], at: [3.2, -2.3] }, { id: 'm_ammo', item: 'ammo9', n: 15, pos: [3.9, 0, 2.7], at: [3.9, 2.6] }],
    spots: [{ id: 'ward', at: [5.6, 1.2], r: 0.7, run: async (g) => g.ui.say(g.flag('ward') ? ['铁链断了。里面一张床都不剩，全堆在门后。'] : ['C 病区。门把手上缠着铁链，是从外面锁的。', '门上写着：“别开门。它们听得见。”']) }, { id: 'medic', at: [-2.75, -1.1], r: 0.45, run: say('分诊医生。胸牌被扯掉了一半。', '她把束缚带系在了自己手腕上。') }, { id: 'bags', at: [0.6, 1.4], r: 0.7, run: say('走廊当成了停尸间。有一个袋子的拉链是从里面拉开的。') }, { id: 'bed', at: [0.35, -0.9], r: 0.5, run: say('病人被绑在床上。绑得很紧。') }],
    enemies: [{ id: 'e1', kind: 'shambler', pos: [-0.6, 1.1], yaw: -H }, { id: 'e2', kind: 'bloater', pos: [3.6, 0.3], yaw: PI }, { id: 'r1', kind: 'runner', pos: [5.2, 1.2], yaw: -H, hidden: true }],
    onTake: async (g, it) => { if (it.id !== 'm_card' || g.flag('ward')) return; g.setFlag('ward'); g.audio.play('slam'); g.shake(0.5); await g.ui.say(['走廊尽头传来铁链绷断的声音。']); g.audio.play('scream'); g.spawn('r1'); },
  },
  park: {
    name: '奥尔德公园', area: 1, amb: 'street', surface: 'stone', map: [14.4, 0.7, 8, 3.6], bounds: [-6.7, -7.6, 8.5, 4.4],
    cams: [{ plate: 'park1', zone: [-6.7, -7.6, 1.6, 4.4] }, { plate: 'park2', zone: [0.6, -7.6, 8.5, 4.4] }], catchers: [[-6.7, -7.6, 8.5, 4.4, 0.02]],
    build(k) {
      for (const a of [0, 45, 90, 135]) k.solid(0, -0.9, 3.2, 1.3, 0.45, a * D); k.solid(0, -0.9, 0.7, 0.7, 2.6);
      for (let i = 0; i < 9; i++) if (i !== 2) k.solid(-5.9 + (i % 5) * 1.32, -4.2 - ((i / 5) | 0) * 2.35, 0.8, 1.7, 0.3); else k.solid(-3.26, -4.3, 0.8, 1.5, 0.2);
      solids(k, [[1.15, -5.0, 1.2, 1.6, 0.6], [1.8, -4.3, 0.6, 0.7, 0.8], [3.1, -5.8, 1.9, 1.9, 0.4], [-6.35, 0.35, 0.25, 0.25, 3], [3.6, 2.6, 0.25, 0.25, 3], [3.4, -3.6, 0.25, 0.25, 3], [-3.6, 3.0, 1.9, 0.7, 0.9, -4 * D], [3.05, 1.35, 1.9, 0.7, 0.9, 30 * D], [-2.35, 3.1, 0.5, 0.5, 0.8], [0.8, 4.4, 1.4, 0.4, 1], [2.7, 4.6, 1.4, 0.4, 1], [6.6, -0.6, 3.4, 1.3, 2, 18 * D], [6.9, -6.4, 2.9, 3.2, 1, -8 * D], [-7.0, -2.0, 0.9, 0.6, 3]]);
      k.ambient('#5a6a88', '#33261c', 0.95); k.lamp(-6.35, 2.9, 0.35, '#ffb060', 34, { dist: 12 }); k.lamp(0, 0.6, 1.1, '#ff8a38', 6, { dist: 4, flicker: true }); k.lamp(5.3, 3.1, -4.2, '#ffc890', 14, { dist: 7 }); k.lamp(-9, 5, -9, '#ff6a28', 40, { dist: 18 }); k.lamp(6.7, 2.4, -3.6, '#dfe8ff', 5, { dist: 5 }); k.lamp(0.5, 7, 2, '#8fa6d8', 34, { shadow: true, spot: [0.5, 0, -1.5], angle: 1.1, dist: 16 });
    },
    doors: [{ id: 'p1', at: [-6.4, 1.4], r: 0.8, style: 'metal', to: { room: 'garage', pos: [7.4, -1.0], yaw: 0 } }, { id: 'p2', at: [6.55, -4.4], r: 0.8, style: 'metal', to: { room: 'subway', pos: [-9.4, 2.1], yaw: H } }],
    items: [{ id: 'p_note', file: 'digger', pos: [2.0, 0.02, -3.6], at: [2.0, -3.4], ry: 0.5 }, { id: 'p_herb', item: 'herbG', pos: [-1.6, 0.02, 2.2], at: [-1.6, 2.1] }, { id: 'p_red', item: 'herbR', pos: [5.3, 0.02, 1.5], at: [5.2, 1.4] }, { id: 'p_shell', item: 'shells', n: 8, pos: [4.2, 0.02, -1.6], at: [4.2, -1.6] }],
    spots: [{ id: 'grave', at: [-3.26, -3.1], r: 0.7, run: say('这个坑是从里面刨开的。', '十字架上写着：“汤姆”。') }, { id: 'names', at: [0, 1.0], r: 0.8, run: say('喷泉边上摆满了照片和蜡烛。', '还有几支是刚刚点上的。') }, { id: 'bench', at: [-3.7, 2.3], r: 0.6, run: say('她坐在这里，面朝那排坟。', '手里攥着一张字条：“妈妈，我们在公园等你。”') }, { id: 'line', at: [1.2, 3.8], r: 0.5, run: say('隔离线。牌子上写着“禁止通行”，字朝着里面。') }],
    enemies: [{ id: 'e1', kind: 'shambler', pos: [-3.0, -1.9], yaw: 0 }, { id: 'e2', kind: 'worker', pos: [2.6, -2.4], yaw: -H }, { id: 'd1', kind: 'dog', pos: [5.2, -2.4], yaw: 0, mode: 'eat' }, { id: 'd2', kind: 'dog', pos: [6.0, 3.4], yaw: PI }],
  },
  subway: {
    name: '坎纳里街站', safe: true, area: 2, amb: 'inside', surface: 'stone', map: [0.4, 1.0, 9.4, 2.8], bounds: [-10.4, -2.45, 10.4, 3.95],
    cams: [{ plate: 'subway1', zone: [-10.4, -2.45, 1.2, 3.95] }, { plate: 'subway2', zone: [0.2, -2.45, 10.4, 3.95] }], catchers: [[-10.4, -2.45, 10.4, 3.95, 0.006]],
    build(k) {
      for (const x of [-7, -2.4, 2.4, 7]) k.solid(x, -0.75, 0.56, 0.48, 4);
      solids(k, [[4.2, 3.3, 2.2, 0.8, 0.8], [2.25, 3.5, 0.8, 0.7, 1.0], [-1.75, 3.5, 1.1, 0.7, 0.5], [2.9, 1.5, 0.7, 0.6, 0.4], [6.1, 1.0, 0.6, 0.6, 0.4], [6.9, 2.8, 0.7, 0.8, 0.9], [6.2, 3.55, 0.5, 0.5, 0.8], [8.3, 3.55, 2.2, 0.6, 0.8], [-0.2, 2.6, 1.6, 0.6, 0.5], [0.35, 3.5, 0.6, 0.7, 0.8], [-3.35, 3.05, 0.65, 0.3, 1.7, 38 * D], [-5.7, 2.75, 3.2, 1.5, 0.3], [-6.95, -0.1, 0.6, 0.6, 0.8]]);
      k.ambient('#74807c', '#2a2c2a', 0.70); k.lamp(-5, 3.4, 1.3, '#d4ecd2', 34, { shadow: true, spot: [-5, 0, 1.3], angle: 1.4, dist: 11 }); k.lamp(4.6, 3.4, 1.3, '#d4ecd2', 34, { shadow: true, spot: [4.6, 0, 1.3], angle: 1.4, dist: 11 }); k.lamp(8.8, 3.2, 1.3, '#c8e0c8', 7, { dist: 7, flicker: true }); k.lamp(-9.8, 3, -0.75, '#ff2c1c', 8, { dist: 7 }); k.lamp(-9.8, 2.6, 2.1, '#7a9cff', 8, { dist: 6 }); for (const x of [-7, 0, 6]) k.lamp(x, 1.7, -3.2, '#cfeac8', 5, { dist: 5 });
    },
    doors: [{ id: 'u1', at: [-10.1, 2.1], style: 'metal', to: { room: 'park', pos: [6.35, -3.4], yaw: 0 } }, { id: 'u2', at: [1.4, -2.25], style: 'metal', to: { room: 'train', pos: [0, 0.75], yaw: PI } }],
    items: [{ id: 'u_note', file: 'station', pos: [-3.9, 0.01, 1.2], at: [-3.9, 1.2], ry: 0.7 }, { id: 'u_44', item: 'ammo44', n: 6, pos: [-6.3, 0, 0.35], at: [-6.2, 0.4] }, { id: 'u_ribbon', item: 'ribbon', n: 2, pos: [1.2, 0, 3.1], at: [1.3, 2.9], scale: 2 }, { id: 'u_herb', item: 'herbG', pos: [9.7, 0, -1.6], at: [9.5, -1.5] }],
    spots: [type([2.25, 2.95], 0.55), chest([-1.75, 2.95], 0.6), { id: 'sign', at: [-4.2, 1.9], r: 0.45, run: say('红线左边是被咬过的人。尸袋整整齐齐。', '红线右边的人在等最后一班车。') }, { id: 'wall', at: [6.6, 2.0], r: 0.5, run: say('墙上贴着寻人照片。大多数人就躺在这个站台上。') }, { id: 'train', at: [-3.3, -2.2], r: 0.7, run: say('车窗内侧全是手印。', '车门是从外面锁上的。') }],
    enemies: [{ id: 'e1', kind: 'shambler', pos: [-1.2, 1.2], yaw: 0.8 }, { id: 'e2', kind: 'shambler', pos: [7.8, 0.4], yaw: -H }, { id: 'e3', kind: 'crawler', pos: [-7.8, 1.2], yaw: H }],
  },
  train: {
    name: '末班列车', area: 2, amb: 'inside', surface: 'stone', map: [10.6, 1.2, 6.6, 1.7], bounds: [-7.2, -1.3, 7.2, 1.3],
    cams: [{ plate: 'train1', zone: [-7.2, -1.3, 1.4, 1.3] }, { plate: 'train2', zone: [0.6, -1.3, 7.2, 1.3] }], catchers: [[-7.2, -1.3, 7.2, 1.3, 0.006]],
    build(k) {
      for (const [a, b] of [[-7.4, -5.06], [-3.74, -0.66], [0.66, 3.74], [5.06, 7.4]]) for (const z of [-1.15, 1.15]) k.solid((a + b) / 2, z, b - a, 0.46, 0.5);
      solids(k, [[-5.6, 0, 1.1, 2.6, 1.0]]);
      k.ambient('#7a8070', '#30241c', 0.68); k.lamp(-5.5, 2.0, 0, '#d8f4d8', 10, { dist: 6 }); k.lamp(4.3, 2.05, 0, '#d8f4d8', 12, { shadow: true, spot: [4.3, 0, 0], angle: 1.4, dist: 7 }); k.lamp(-4.0, 2.05, 0, '#d8f4d8', 10, { shadow: true, spot: [-4.0, 0, 0], angle: 1.4, dist: 7, flicker: true }); k.lamp(0.1, 2.0, 0, '#ff3a28', 3.5, { dist: 5 }); k.lamp(-6.8, 2.0, 0, '#ff2a1c', 8, { dist: 5 }); k.lamp(6.8, 2.0, 0, '#ff2a1c', 1.5, { dist: 4 });
    },
    doors: [{ id: 'v1', at: [0, 1.15], style: 'metal', to: { room: 'subway', pos: [1.4, -1.7], yaw: 0 } }, { id: 'v2', at: [4.4, -1.15], style: 'metal', to: { room: 'sewer', pos: [7.2, 3.4], yaw: -H } }],
    items: [{ id: 'v_note', file: 'driver', pos: [-3.6, 0.01, 0.35], at: [-3.6, 0.3], ry: 1 }, { id: 'v_shell', item: 'shells', n: 10, pos: [-4.5, 0, -0.75], at: [-4.4, -0.6] }, { id: 'v_red', item: 'herbR', pos: [6.8, 0, 0.35], at: [6.6, 0.3] }],
    spots: [{ id: 'pile', at: [-4.8, 0], r: 0.5, run: say('他们用行李和坐垫堆了一堵墙。', '墙这边没有活人。墙那边也没有。') }, { id: 'sit', at: [2.05, -0.8], r: 0.4, run: say('她还抱着包。包里是两张去渡轮码头的票。') }],
    enemies: [{ id: 'e1', kind: 'runner', pos: [-3.2, 0], yaw: H, mode: 'eat' }, { id: 'e2', kind: 'shambler', pos: [3.6, 0.1], yaw: -H }],
  },
  sewer: {
    name: '污水处理厂 三号渠', area: 2, amb: 'inside', surface: 'wet', map: [10.6, 3.4, 6.6, 3.6], bounds: [-8.4, -5.3, 8.4, 5.3],
    cams: [{ plate: 'sewer1', zone: [-8.4, -5.3, 1.0, 5.3] }, { plate: 'sewer2', zone: [0, -5.3, 8.4, 5.3] }], catchers: [[-8.4, 1.6, 8.4, 5.3, 0.006], [-8.4, -5.3, 8.4, -2.2, 0.006], [1.45, -2.2, 2.75, 1.6, 0.08]],
    floorY: (x, z) => (z < 1.65 && z > -2.25 ? 0.075 : 0),
    build(k) {
      k.solid(-3.53, -0.3, 9.95, 3.65, 0.3); k.solid(5.63, -0.3, 5.75, 3.65, 0.3);
      for (const x of [-5.8, -0.6, 5.6]) k.solid(x, -5.2, 0.6, 0.5, 4); k.solid(-0.6, 5.2, 0.6, 0.5, 4);
      solids(k, [[5.6, -4.95, 3.5, 0.95, 1.3], [-5.3, 4.5, 2.0, 1.4, 0.9], [-6.4, 3.75, 0.62, 0.62, 0.9], [-3.55, 3.7, 0.95, 0.65, 0.6], [-2.35, 2.55, 0.95, 0.65, 0.6], [2.7, 3.15, 0.8, 0.7, 0.3], [3.7, 4.9, 0.7, 0.8, 0.8], [2.7, 4.8, 0.5, 0.4, 0.3], [7.9, 4.9, 0.5, 0.5, 1], [7.55, -4.6, 0.7, 1.0, 0.8], [-7.9, 4.4, 0.8, 1.6, 0.7], [-7.4, -4.8, 0.8, 0.8, 0.8], [-1.4, -4.5, 0.7, 0.7, 0.3], [8.25, 3.4, 0.2, 0.6, 3]]);
      k.ambient('#5c6a66', '#2a2618', 0.70); for (const [x, y, z, i] of [[-6.8, 2.1, -4.9, 13], [0.6, 2.1, -4.9, 13], [-2.2, 2.3, 4.9, 12], [4.6, 2.3, 4.9, 11]]) k.lamp(x, y, z, '#ffc070', i, { dist: 8 }); k.lamp(2.7, 4.2, 3, '#88a8ff', 22, { shadow: true, spot: [2.6, 0, 3.0], angle: 0.9, dist: 9 }); k.lamp(-2.8, 0.6, 2.2, '#80ff30', 5, { dist: 5 }); k.lamp(-4.9, 2.5, -5, '#ff2c1c', 5, { dist: 5 }); k.lamp(0, 4.1, 0, '#a8c8d0', 12, { shadow: true, spot: [0, 0, 0], angle: 1.35, dist: 12 }); k.lamp(-8, 1.5, -0.3, '#6a90e0', 8, { dist: 6 });
    },
    doors: [{ id: 'w1', at: [7.9, 3.4], r: 0.8, style: 'metal', to: { room: 'train', pos: [4.4, -0.7], yaw: 0 } }, { id: 'w2', at: [-4.9, -5.05], style: 'metal', flag: 'drain', lockMsg: '货运电梯。面板上写着：“水位过高，电梯井已封闭。”', key: 'staffCard', keyMsg: '货运电梯。水位降了，但读卡器要求刷绿道的职员卡。', useMsg: '刷了艾琳·沃斯的职员卡。绿灯亮了：“B4”。', to: { room: 'lab', pos: [-6.5, 1.8], yaw: H } }],
    items: [{ id: 'w_note', file: 'plant', pos: [-0.2, 0.01, 2.6], at: [-0.2, 2.6], ry: 0.6 }, { id: 'w_shell', item: 'shells', n: 8, pos: [4.6, 0, 4.7], at: [4.6, 4.4] }, { id: 'w_44', item: 'ammo44', n: 6, pos: [-6.6, 0, -4.3], at: [-6.6, -4.2] }, { id: 'w_blue', item: 'herbB', pos: [-3.2, 0, -4.9], at: [-3.2, -4.6] }, { id: 'w_green', item: 'herbG', pos: [-2.8, 0, -4.9], at: [-2.7, -4.6] }],
    spots: [valve('L', 4.2), valve('Y', 5.6), valve('R', 7.0), { id: 'drums', at: [-4.5, 3.3], r: 0.5, run: say('绿色铁桶，印着“绿道制药”。有几只已经烂穿了。', '墙上写着：“他们撒谎。”') }, { id: 'hazmat', at: [-0.6, 3.7], r: 0.5, run: say('防护服从里面被撕开了。') }],
    enemies: [{ id: 'e1', kind: 'worker', pos: [1.0, 4.0], yaw: H }, { id: 'e2', kind: 'bloater', pos: [-3.6, -3.4], yaw: H }, { id: 'e3', kind: 'crawler', pos: [-6.6, 2.6], yaw: H }],
  },
  lab: {
    name: '绿道制药 地下四层', area: 2, amb: 'inside', surface: 'stone', map: [18.2, 2.6, 6, 4.2], bounds: [-7.4, -5.2, 7.4, 5.2],
    cams: [{ plate: 'lab1', zone: [-7.4, -5.2, 0.9, 5.2] }, { plate: 'lab2', zone: [-0.1, -5.2, 7.4, 5.2] }], catchers: [[-7.4, -5.2, 7.4, 5.2, 0.006]],
    build(k) {
      for (const x of [-5.6, -3.35, -1.1, 1.15, 3.4]) k.solid(x, -4.05, 1.6, 1.6, 3);
      solids(k, [[-0.9, 0.55, 3.45, 0.9, 1.1], [-2.95, 1.05, 0.5, 0.5, 0.9], [0.9, 1.65, 0.6, 0.6, 0.5], [6.8, -2.1, 0.8, 3.2, 0.9], [4.3, 1.9, 0.95, 2.15, 0.9, 14 * D], [5.7, 2.6, 0.5, 0.6, 0.8], [-7.0, -3.15, 0.8, 1.9, 2], [-5.0, 4.6, 4.0, 1.4, 2.4], [-5.4, 1.45, 0.7, 0.6, 0.5], [7.0, 4.35, 0.8, 0.7, 0.8]]);
      k.ambient('#5e7a70', '#26201e', 0.68); for (const x of [-5.6, -3.35, 3.4]) k.lamp(x, 1.5, -3.0, '#30ff98', 9, { dist: 6 }); k.lamp(0.6, 1.2, -2.8, '#30ff98', 6, { dist: 5, flicker: true }); k.lamp(4.3, 2.3, 1.9, '#dfeeff', 14, { shadow: true, spot: [4.3, 0, 1.9], angle: 1.2, dist: 6 }); k.lamp(-4.6, 3.1, 0.3, '#cfe4ff', 22, { shadow: true, spot: [-4.6, 0, 0.3], angle: 1.4, dist: 10 }); k.lamp(5.4, 3.1, -2.2, '#cfe4ff', 14, { dist: 8 }); k.lamp(-1.5, 3.1, 4, '#cfe4ff', 8, { dist: 7 }); k.lamp(-0.9, 1.2, 1.1, '#ff8a50', 3, { dist: 3 }); this.red = [k.lamp(7, 2.7, 1.8, '#ff2418', 8, { dist: 8 }), k.lamp(-7, 2.7, 0, '#ff2418', 6, { dist: 7 })];
    },
    tick(w, dt, t) { const a = this.alarm ? 0.5 + 0.5 * Math.sin(t * 7) : 0.35; this.red[0].intensity = a * 26; this.red[1].intensity = a * 20; },
    doors: [{ id: 'x1', at: [-7.1, 1.8], style: 'metal', to: { room: 'sewer', pos: [-4.9, -4.5], yaw: 0 } }, { id: 'x2', at: [7.1, 1.75], style: 'metal', flag: 'lift', lockMsg: '通往码头的货运电梯。需要从中控台呼叫。', end: true }],
    items: [{ id: 'x_note', file: 'labLog', pos: [6.55, 0.88, -1.35], at: [6.1, -1.35], ry: H }, { id: 'x_spray', item: 'spray', pos: [6.6, 0.88, -2.65], at: [6.1, -2.7] }, { id: 'x_44', item: 'ammo44', n: 6, pos: [2.6, 0, 4.4], at: [2.6, 4.3] }, { id: 'x_shell', item: 'shells', n: 8, pos: [-1.4, 0, 4.5], at: [-1.4, 4.3] }],
    spots: [
      { id: 'console', at: [-0.9, 1.4], r: 0.75, run: async (g) => { if (g.flag('lift')) return g.ui.say(['“货运电梯：已到达。”']); if (g.flag('called')) return g.ui.say(['“货运电梯：封锁中。检测到样本活动。”']); await g.ui.say(['中控台还有电。', '“B4 状态：封锁。04 号样本：不在槽内。”']); if (await g.ui.choice('呼叫通往码头的货运电梯？', ['呼叫', '算了']) !== 0) return; g.setFlag('called'); g.audio.play('power'); g.world.def.alarm = true; await g.ui.say(['警报响了。', '“警告：04 号样本正在返回。”']); g.audio.play('roar'); g.shake(0.6); g.spawn('boss'); g.audio.ambience('boss'); } },
      { id: 'tank', at: [1.2, -2.8], r: 0.6, run: say('04 号培养槽。玻璃是从里面打碎的。') }, { id: 'subj', at: [-3.35, -2.8], r: 0.6, run: say('里面的东西还在呼吸。', '它的手腕上有一条医院的腕带：“C 病区”。') }, { id: 'cells', at: [-4.4, 3.5], r: 0.6, run: say('观察室。里面的人用血写着：“放我出去”。') }, { id: 'table', at: [3.5, 2.2], r: 0.45, run: say('解剖台上的束缚带是断的。') }],
    enemies: [{ id: 'e1', kind: 'shambler', pos: [-4.2, -1.6], yaw: H }, { id: 'e2', kind: 'worker', pos: [3.0, 3.6], yaw: PI }, { id: 'boss', kind: 'brute', hp: 1100, pos: [1.2, -2.6], yaw: 0, hidden: true }],
    onKill: async (g, e) => { if (e.id !== 'boss') return; g.world.def.alarm = false; g.audio.ambience('inside'); await g.wait(2.2); g.setFlag('lift'); g.audio.play('unlock'); await g.ui.say(['04 号样本不动了。', '“货运电梯：已到达。”']); },
  },
};
