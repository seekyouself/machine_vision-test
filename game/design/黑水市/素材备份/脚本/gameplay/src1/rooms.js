// The test level. The picture of each room is pre-rendered (tools/interiors.py, build_street.py); here are its cameras,
// colliders and the lights that stand in for the baked ones on moving things.
import * as THREE from 'three';
import { CITY } from './rooms_city.js';
import { LOWER } from './rooms_lower.js';
import { PALACE } from './rooms_palace.js';
import { UPPER } from './rooms_upper.js';
import { LAB_A } from './rooms_lab_a.js';
import { LAB_B } from './rooms_lab_b.js';
import { CUTS } from './story.js';
import { ENEMIES } from './data.js';
import { standInKinds } from './standin.js';
import { PI, H, solids, say, look } from './kitroom.js';

export const START = { room: 'office', pos: [0.4, 0.9], yaw: PI };
export const AREAS = ['坎纳里街', '下城', '上城', '三号渠', '绿道'];
export const ROOMS = {
  office: {
    name: '管理员室', safe: true, amb: 'safe', surface: 'wood', map: [0, 5, 3, 2.5], bounds: [-3, -2.5, 3, 2.5],
    cams: [{ plate: 'office1', zone: [-3, -2.5, 1.35, 2.5] }, { plate: 'office2', zone: [0.95, -2.5, 3, 2.5] }],
    catchers: [[-3, -2.5, 3, 2.5, 0.006]],
    build(k) {
      solids(k, [[-1.35, -1.99, 2.0, 0.95, 0.79], [-2.45, -1.32, 0.62, 0.62, 1.0], [0.52, -2.19, 1.37, 0.60, 2.0], [2.05, -2.06, 1.46, 0.62, 0.54], [2.76, -1.25, 0.4, 0.3, 0.6], [-0.18, -2.2, 0.8, 0.3, 0.5],
        [-2.47, 0.55, 0.88, 2.54, 0.9], [-2.68, 2.18, 0.4, 0.4, 0.8], [-1.42, 0.62, 0.42, 1.12, 0.34], [2.36, 2.02, 1.13, 0.71, 0.8], [1.55, 2.24, 0.4, 0.5, 0.34], [2.72, 1.30, 0.3, 0.3, 0.3]]);
      k.ambient('#8d8878', '#4a3420', 0.80); k.lamp(0.25, 2.15, 0.25, '#ffc98c', 17, { shadow: true, spot: [0.25, 0, 0.25], angle: 1.35, dist: 9 }); k.lamp(0.25, 2.0, 0.25, '#ffc08a', 3, { dist: 7 }); k.lamp(-2.05, 1.1, -2.0, '#ffb060', 5, { dist: 4 }); k.lamp(-2.6, 1.2, 2.1, '#ff9040', 2, { dist: 3 }); k.lamp(-2.7, 2.0, 0.4, '#7c9cff', 5, { dist: 5 });
    },
    doors: [{ id: 'o1', at: [2.8, 0.6], to: { room: 'hall', pos: [-5, 0.45], yaw: PI } }],
    items: [{ id: 'o_herb', item: 'herbG', pos: [2.52, 0.80, 1.86], at: [2.2, 1.45] }, { id: 'o_ammo', item: 'ammo9', n: 12, pos: [2.24, 0.80, 1.86], at: [2.0, 1.45] }, { id: 'o_note', file: 'janitor', pos: [-0.62, 0.80, -1.70], ry: 0.3, at: [-0.70, -1.25] }],
    spots: [
      { id: 'type', at: [-1.35, -1.5], r: 0.75, run: (g) => g.typewriter() }, { id: 'box', at: [2.0, -1.65], r: 0.8, run: (g) => g.itemBox() },
      { id: 'sofa', at: [-1.3, 0.6], r: 0.6, run: say('皮沙发上还留着一点温度。', '桌上的报纸是三天前的，头版写着“港口封闭”。') }, { id: 'shelf', at: [0.5, -1.8], r: 0.58, run: say('账本、灯泡、捕鼠夹。没什么用得上的。') }, { id: 'keys', at: [2.9, -0.55], r: 0.5, run: say('钥匙架。标着“仓库”的那个钩子是空的。') }, look('radio', -2.0, 1.9, 0.5, '收音机里只剩下一个频道。', '“……三号码头……最后一班……天亮……”', '然后又从头开始。'), look('cal', 0.9, 1.88, 0.5, '日历停在十月十二日。旁边写着：“交房租！”，划了三道线。', '今天是十三号，星期二。你本来今晚要上班。')],
  },
  hall: {
    name: '公寓走廊', amb: 'inside', surface: 'wood', map: [3.3, 5, 7, 1.2], bounds: [-7, -7, 7, 1.1],
    cams: [{ plate: 'hall1', zone: [-7, -1.2, 0.5, 1.2] }, { plate: 'hall2', zone: [-0.1, -1.15, 7, 1.2] }, { plate: 'hall3', zone: [4.6, -7, 7, -0.8] }, { plate: 'hall4' }], outline: [[-7, -1.1, 7, 1.1], [4.8, -7, 7, -1.1]],
    catchers: [[-7, -1.1, 7, 1.1, 0.008], [4.8, -7, 7, -1.1, 0.008]],
    build(k) {
      k.solid(-1.1, -4.2, 11.6, 6.2);
      solids(k, [[-2.9, 0.82, 1.42, 0.55, 0.87], [3.30, 0.72, 0.9, 0.74, 1.86], [-1.95, -1.0, 1.0, 0.24, 0.66], [1.10, -0.9, 0.35, 0.35, 0.6], [4.38, -0.82, 0.45, 0.5, 0.6], [-6.55, 0.82, 0.4, 0.35, 0.2], [-1.45, 0.80, 0.9, 0.5, 0.8],
        [6.45, -6.25, 0.5, 0.5, 0.9], [5.20, -5.35, 0.75, 0.75, 1.0], [6.68, -2.25, 0.5, 0.95, 0.4], [5.08, -1.72, 0.5, 0.45, 0.45]]);
      k.ambient('#77806c', '#3a2718', 0.72); k.lamp(-4.4, 2.3, 0, '#ffc080', 17, { shadow: true, spot: [-4.4, 0, 0], angle: 1.35 }); k.lamp(1.2, 2.3, 0, '#ffc080', 17, { shadow: true, spot: [1.2, 0, 0], angle: 1.35 }); k.lamp(5.9, 2.3, -4.2, '#ffc890', 11, { shadow: true, spot: [5.9, 0, -4.2], angle: 1.35 });
      k.lamp(-4.85, 1.9, -0.9, '#ffa860', 3, { dist: 5 }); k.lamp(2.35, 1.9, -0.9, '#ffa860', 3, { dist: 5 }); k.lamp(5.0, 1.9, -1.65, '#ffa860', 3, { dist: 5 }); k.lamp(5.9, 2.2, -6.6, '#3cff8a', 3, { dist: 4 }); k.lamp(6.8, 1.8, -5.1, '#86a4ff', 5, { dist: 5 }); k.lamp(6.8, 1.8, -2.6, '#86a4ff', 5, { dist: 5 });
    },
    doors: [{ id: 'h1', at: [-5, 0.95], to: { room: 'office', pos: [2.35, 0.6], yaw: -H } }, { id: 'h2', at: [0, -0.95], style: 'metal', key: 'storageKey', lockMsg: '仓库的门锁着。门牌下面有一个黄铜锁孔。', to: { room: 'storage', pos: [0, 2.4], yaw: PI } }, { id: 'h3', at: [5.9, -6.8], style: 'metal', to: { room: 'street', pos: [-17.6, -14.3], yaw: H } }],
    items: [{ id: 'h_ammo', item: 'ammo9', n: 10, pos: [-2.75, 0.87, 0.74], at: [-2.9, 0.3] }, { id: 'h_herb', item: 'herbG', pos: [5.15, 0, -6.55], at: [5.3, -6.2] }],
    spots: [{ id: 'lift', at: [-6.8, 0], r: 0.7, run: say('电梯停在三楼。按钮没有反应。', '……门缝里有什么东西在滴下来。') }, { id: 'vend', at: [3.3, 0.15], r: 0.5, run: say('自动售货机还亮着。投币口被人用口香糖堵死了。') }, look('door1', -1.9, 0.5, 0.55, '103 室。猫眼从里面被堵住了。', '耳朵贴上去，能听见有人在数数。数到一百，又从一开始。'), look('mark', 2.0, -0.55, 0.45, '墙上的抓痕一直拖到地毯上。', '指甲还嵌在墙纸里。'), look('win', 6.4, -4.6, 0.5, '窗外的坎纳里街空荡荡的。红绿灯还在照常变换。'), look('exting', -4.0, -0.6, 0.45, '灭火器箱是空的。玻璃碎片上有头发。')],
    enemies: [{ id: 'e1', kind: 'shambler', pos: [2.6, -0.2], yaw: -H }, { id: 'e2', kind: 'worker', pos: [6.3, -3.5], yaw: -H, mode: 'eat' }],
  },
  storage: {
    name: '仓库', amb: 'inside', surface: 'stone', map: [6.6, 1.6, 3.5, 3], bounds: [-3.5, -3, 3.5, 3],
    cams: [{ plate: 'storage1', zone: [-3.5, -0.9, 3.5, 3] }, { plate: 'storage2', zone: [-3.5, -3, 3.5, -0.5] }, { plate: 'storage3' }],
    catchers: [[-3.5, -3, 3.5, 3, 0.006]],
    build(k) {
      solids(k, [[-1.5, 0.2, 0.70, 2.24, 2.2], [-3.18, 1.30, 0.62, 0.94, 1.9], [-2.55, 2.40, 1.9, 0.9, 0.6], [-1.45, -2.65, 0.6, 0.7, 0.9], [1.42, 1.02, 1.2, 0.60, 0.8], [1.60, 0.06, 0.52, 1.1, 0.7], [0.7, -2.62, 1.76, 0.68, 0.82], [-0.60, -2.68, 0.6, 0.6, 1.4],
        [2.75, -2.0, 1.5, 1.9, 0.9], [3.10, -1.45, 0.62, 0.62, 0.9], [2.64, -1.60, 0.5, 0.6, 0.6], [2.17, -2.72, 0.7, 0.3, 0.46], [-3.28, -1.35, 0.35, 0.6, 2], [-2.98, -2.42, 0.62, 0.55, 0.6], [2.95, 1.75, 0.6, 0.72, 0.5], [2.55, 1.25, 0.32, 0.32, 0.3], [3.15, 0.95, 0.36, 0.36, 0.5]]);
      k.ambient('#7b7f70', '#33281c', 0.72); k.lamp(0, 2.3, 0.7, '#ffcb90', 24, { shadow: true, spot: [0, 0, 0.7], angle: 1.35, flicker: true }); k.lamp(-0.6, 2.25, -1.7, '#ffc488', 19, { shadow: true, spot: [-0.6, 0, -1.8], angle: 1.35 }); k.lamp(0, 2.0, 0.7, '#ffb878', 4, { dist: 7 });
    },
    doors: [{ id: 's1', at: [0, 2.85], style: 'metal', to: { room: 'hall', pos: [0, -0.45], yaw: 0 } }],
    items: [{ id: 's_shot', item: 'shotgun', n: 6, pos: [-2.62, 1.46, -2.88], ry: H, at: [-2.35, -2.5], scale: 1 }, { id: 's_shell', item: 'shells', n: 8, pos: [1.0, 0.82, -2.55], at: [1.0, -2.1] }, { id: 's_fuse', item: 'fuse', pos: [0.45, 0.82, -2.5], at: [0.4, -2.1], scale: 1.6 }, { id: 's_red', item: 'herbR', pos: [-1.15, 0, 2.65], at: [-1.1, 2.4] }],
    spots: [{ id: 'crate', at: [1.95, -0.7], r: 0.5, run: say('木箱钉得死死的，侧面印着“绿道制药——易碎”。') }, look('bench', 0.9, -2.0, 0.4, '工作台上放着半个三明治，咬了两口。', '旁边的收据写着：“枪支征用。17 号车，布兰特。”……他没来得及带走。'), look('bed', -2.4, 1.6, 0.5, '货架后面铺着睡袋。有人在这里躲了好几天。', '墙上划着四道。'), look('drain', 0.7, 0.9, 0.5, '地漏里传来很远的水声。', '还有别的声音。')],
    enemies: [{ id: 'e1', kind: 'crawler', pos: [-2.4, 0.4], yaw: 0.4 }, { id: 'e2', kind: 'crawler', pos: [1.0, -1.3], yaw: -H }],
  },
  street: {
    name: '坎纳里街', amb: 'street', surface: 'wet', map: [11, 1.8, 8, 4.6], bounds: [-19.4, -21, 6.4, -3.7], outline: [[-19.4, -15.6, -6.6, -11.9], [-6.6, -21, 6.4, -3.7]],
    cams: [{ plate: 'alley', zone: [-20, -16, -7.3, -11] }, { plate: 'corner', zone: [1.6, -15.2, 7, -5.5] }, { plate: 'street', zone: [-8.2, -22, 7, -5.5] }, { plate: 'front', zone: [1.0, -6.2, 7, -3] }, { plate: 'shopside', zone: [-7, -12.8, -4.4, -8.2] }],
    catchers: [[-4, -24, 4, 0, 0], [-6.6, -24, -4, 0, 0.15], [4, -24, 6.6, 0, 0.15], [-24, -15.6, -6.6, -12, 0.10]],
    floorY: (x) => (x < -6.6 ? 0.10 : Math.abs(x) > 4.05 ? 0.15 : 0),
    build(k, st) {
      const box = (x, y, w, d, h, a = 0) => k.solid(x, -y, w, d, h, (a * PI) / 180);
      box(-13, 9, 13.2, 6.0, 9); box(-13, 18.6, 13.2, 6.0, 9); box(-13, 4.5, 13.2, 3.4, 9); box(-6.0, 4.3, 1.2, 1.5, 9); box(3.6, 4.3, 2.1, 1.6, 1.3); box(5.5, 4.4, 0.7, 1.3, 0.7); box(-5.3, 20.2, 1.1, 1.6, 1); box(-4.6, 5.4, 0.3, 0.3, 3);                                        // blocks either side of the alley
      box(1.4, 11, 1.95, 5.1, 1.0, 38); box(-2.7, 16.6, 1.95, 5.1, 1.0, 172); box(2.9, 19.4, 1.95, 5.1, 1.0, -14);
      box(-2.3, 11.15, 4.4, 0.1, 0.9, 19.5);                                                            // police tape
      box(-4.45, 10.4, 0.3, 0.3, 3); box(4.6, 14.6, 0.35, 0.35, 3); box(4.75, 7.6, 0.4, 0.4, 0.7); box(6.2, 12.4, 0.5, 0.75, 1.1); box(-5.6, 9.9, 0.9, 1.4, 0.7); box(-5.25, 8.9, 0.55, 0.6, 0.5); box(5.8, 5.9, 0.6, 0.6, 0.9);
      box(-14.9, 14.85, 2.05, 1.3, 1.25); box(-13, 12.5, 0.65, 0.65, 0.9); box(-17.9, 12.5, 0.7, 0.65, 0.9); box(-15.35, 12.45, 1.0, 0.5, 0.6); box(-16.5, 15.1, 1.0, 0.7, 0.6); box(-11.6, 12.45, 1.1, 0.7, 0.6); box(-9.6, 15.15, 1.0, 0.5, 0.5); box(-14.1, 14.1, 0.85, 0.12, 0.9);
      box(6.05, 9.0, 0.7, 0.6, 0.8); box(-6.2, 8.9, 0.7, 0.6, 0.8); box(-12.35, 15.3, 0.6, 0.6, 0.8);              // those who sat down and stayed
      box(-5.6, 7.05, 1.7, 2.0, 0.35); box(5.7, 15.95, 0.95, 1.8, 0.35); box(-17.0, 15.15, 0.5, 0.7, 0.35);      // body bags
      box(3.15, 9.45, 0.45, 1.3, 0.3, 28); box(-3.1, 11.9, 0.7, 0.7, 0.6);                                       // the officer, the wheelchair
      // lights standing in for the ones baked into the plates
      k.ambient('#6c7e98', '#3a322c', 1.35);
      for (const [x, y, z, c, i, d] of [[-2.2, 7.3, -5.4, '#ff9c4a', 75, 16], [2.2, 7.3, -14.6, '#ff9c4a', 75, 16], [2.9, 1.6, -18.7, '#ff7a2a', 34, 13], [-2.4, 1.2, -23.6, '#ff7a2a', 26, 12], [5.6, 6, -16, '#ff2a28', 26, 14], [-5.4, 5.5, -10.6, '#2aff86', 16, 11], [5.6, 2.2, -9.5, '#5a8cff', 7, 7], [-18.6, 2.3, -15.0, '#ffb066', 9, 7], [-19, 3.9, -12.6, '#a8ccff', 14, 9], [-7.5, 3.5, -13.8, '#ff5a3a', 12, 9]]) k.lamp(x, y, z, c, i, { dist: d });
      this.red = k.lamp(1.1, 1.9, -11.9, '#ff1a12', 14, { dist: 9 }); this.blue = k.lamp(1.9, 1.9, -11.2, '#2a4cff', 18, { dist: 9 });
      const s = new THREE.DirectionalLight('#8fa6c8', 0.9); s.castShadow = true; s.shadow.mapSize.set(1024, 1024); Object.assign(s.shadow.camera, { left: -5, right: 5, top: 5, bottom: -5, near: 1, far: 30 }); s.shadow.bias = -0.0005; s.shadow.normalBias = 0.02; s.shadow.radius = 5; k.scene.add(s, s.target); this.sun = s;
      const n = 900, p = new Float32Array(n * 6), g = new THREE.BufferGeometry(); for (let i = 0; i < n; i++) { const x = (Math.random() - 0.5) * 16, y = Math.random() * 9, z = (Math.random() - 0.5) * 16; p.set([x, y, z, x + 0.015, y + 0.34, z], i * 6); } g.setAttribute('position', new THREE.BufferAttribute(p, 3));
      this.rain = new THREE.LineSegments(g, new THREE.LineBasicMaterial({ color: '#9db4cc', transparent: true, opacity: 0.16, depthWrite: false })); this.rain.frustumCulled = false; k.scene.add(this.rain);
    },
    tick(w, dt, t) {
      const f = t * 7 % 6.28; this.red.intensity = Math.sin(f) > 0 ? 16 : 1; this.blue.intensity = Math.sin(f) > 0 ? 1 : 20;
      const p = w.focus; if (p) { this.sun.position.set(p.x + 2.2, p.y + 14, p.z + 1.5); this.sun.target.position.copy(p); this.rain.position.set(p.x, 0, p.z); }
      const a = this.rain.geometry.attributes.position; for (let i = 0; i < a.count; i += 2) { let y = a.getY(i) - dt * 13; if (y < 0) y += 9; a.setY(i, y); a.setY(i + 1, y + 0.34); } a.needsUpdate = true;
    },
    doors: [{ id: 't1', at: [-18.6, -15.2], style: 'metal', to: { room: 'hall', pos: [5.9, -6.2], yaw: 0 } },
      { id: 't2', at: [6.3, -13.9], style: 'glass', flag: 'power', lockMsg: '奥尔德旅馆的电子门锁没有通电。', to: { room: 'hotel', pos: [-3, 3.8], yaw: PI } },
      { id: 't3', at: [5.95, -5.35], r: 1.25, style: 'glass', to: { room: 'diner', pos: [-4.2, 1.5], yaw: H } }, { id: 't4', at: [-6.25, -11.13], r: 0.85, style: 'glass', flag: 'power', lockMsg: ['科尔文药店。自动门没有通电。', '绿色的十字灯牌一闪一闪的，靠的是蓄电池。'], to: { room: 'drug', pos: [3.2, 1.6], yaw: -H } }],
    items: [{ id: 't_herbB', item: 'herbB', pos: [-8.6, 0.10, -15.2], at: [-8.6, -14.9] }, { id: 't_ribbon', item: 'ribbon', n: 2, pos: [-15.9, 0.10, -13.0], at: [-15.9, -13.1], scale: 2 }, { id: 't_ammo', item: 'ammo9', n: 14, pos: [5.4, 0.15, -9.2], at: [5.4, -9.2] }, { id: 't_red', item: 'herbR', pos: [-5.9, 0.15, -16.8], at: [-5.7, -16.8] }],
    spots: [look('sign', 5, -7.6, 0.6, '霓虹灯上还是你父亲的姓。店卖掉六年了，新老板一直没有换招牌。'), 
      { id: 'trunk', at: [0.0, -13.4], r: 0.95, run: async (g) => { if (g.flag('trunk')) return g.ui.say(['后备箱已经空了。']); g.setFlag('sawTrunk'); if (!g.has('carKey')) { g.audio.play('locked'); return g.ui.say(['17 号警车。后备箱锁着。', '方向盘上贴着一张便签：“去马洛餐馆看看还有没有人。马上回来。——布兰特”', '餐馆就在前面街角，霓虹灯还亮着。']); } await g.ui.say(['17 号警车。']); if (await g.ui.choice('用车钥匙打开后备箱？', ['打开', '算了']) !== 0) return; g.audio.play('unlock'); if (!(await g.give('storageKey', 1))) return; g.setFlag('trunk'); g.take('carKey'); await g.readFile('policeLog'); g.addFile('policeLog'); await g.ui.say(['身后传来玻璃碎裂的声音……']); g.audio.play('scream'); g.spawn('t_runner'); } },
      { id: 'fuse', at: [5.75, -12.4], r: 0.75, run: async (g) => { if (g.flag('power')) return g.ui.say(['配电箱嗡嗡作响，运转正常。']); if (!g.has('fuse')) return g.ui.say(['街道配电箱。', '保险丝烧断了，插槽是空的。需要一个 60A 的工业保险丝。']); if (await g.ui.choice('装上工业保险丝？', ['装上', '算了']) !== 0) return; g.take('fuse'); g.setFlag('power'); g.audio.play('power'); await g.ui.say(['配电箱重新启动了。', '旅馆的门锁“咔哒”响了一声。', '街对面，药店的灯也亮了。']); } },
      { id: 'tan', at: [-4.0, -16.4], r: 0.7, run: say('车门开着，钥匙还插在上面。发动机已经凉透了。') }, { id: 'fire', at: [1.4, -18.2], r: 0.7, run: say('火势很猛，不能再靠近了。') }, { id: 'tape', at: [-2.2, -11.6], r: 0.7, run: say('警戒线。拉线的人已经不在了。') },
      { id: 'cop', at: [2.5, -9.0], r: 0.7, run: say('一名巡警。手枪不见了，周围全是弹壳。', '他是背对着公交车倒下的——他在挡住街这一头，让别人先走。') },
      { id: 'bags', at: [-4.6, -7.2], r: 0.7, run: say('三只裹尸袋，码得很整齐。', '最靠里的一只，拉链是从里面撑开的。') },
      { id: 'cases', at: [-1.7, -8.0], r: 0.7, run: say('摔开的行李箱。大人的外套下面压着一双很小的鞋。', '广播说撤离巴士十点发车，每人限带一件行李。') },
      { id: 'shrine', at: [4.55, -13.6], r: 0.6, run: say('路灯下摆着蜡烛和照片。蜡烛还没有烧完。', '点蜡烛的人，应该刚离开不久。') }, look('bus', -3.6, -19.0, 0.8, '撤离巴士冲上了人行道。', '车窗全是从里面打碎的。'), look('phone', -4.9, -8.3, 0.6, '邮筒塞得满满的，信从投信口里挤了出来。', '最上面一封写着：“寄给任何人”。'), look('dump', -14.8, -13.7, 0.6, '垃圾箱的盖子动了一下。', '……是老鼠。但愿是老鼠。'), look('hotelsign', 5.2, -15.0, 0.6, '橱窗里的招牌：“今晚有房”。', '玻璃上按着一排血手印，都在里面。')],
    enemies: [{ id: 'd1', kind: 'dog', pos: [-9.5, -13.6], yaw: H, mode: 'eat' }, { id: 'd2', kind: 'dog', pos: [-1.0, -19.6], yaw: 0 }, { id: 'z1', kind: 'shambler', pos: [3.4, -8.0], yaw: PI }, { id: 't_runner', kind: 'runner', pos: [-5.5, -19.5], yaw: 0, hidden: true }],
  },
  hotel: {
    name: '奥尔德旅馆 大堂', amb: 'inside', surface: 'wood', map: [19.4, 2.2, 4.4, 3.6], bounds: [-5.5, -4.5, 5.5, 4.5],
    cams: [{ plate: 'hotel1', zone: [-5.5, -1.3, 3.8, 4.5] }, { plate: 'hotel1', zone: [-5.5, -2.4, -3.3, 4.5] }, { plate: 'hotel1', zone: [3.3, 1.0, 5.5, 4.5] }, { plate: 'hotel2', zone: [-3.6, -4.5, 5.5, -0.8] }, { plate: 'hotel2', zone: [3.3, -4.5, 5.5, 1.5] }, { plate: 'hotel3' }],
    catchers: [[-5.5, -4.5, 5.5, 4.5, 0.010]],
    build(k) {
      solids(k, [[1.4, -2.5, 4.6, 0.74, 1.1], [1.4, -4.32, 3.75, 0.38, 0.96], [-2.4, 1.0, 0.44, 0.44, 4], [2.4, 1.0, 0.44, 0.44, 4], [-4.62, -3.2, 1.9, 2.6, 1.6], [4.52, 2.20, 0.90, 1.94, 0.8], [3.05, 3.55, 0.85, 0.80, 1.0], [0.20, 3.55, 1.16, 1.16, 0.45],
        [-1.55, -4.22, 0.70, 0.48, 2.3], [-2.50, -4.18, 1.16, 0.56, 1.2], [-5.05, 3.95, 0.5, 0.5, 1.3], [4.9, -4.0, 0.75, 0.75, 1.0], [2.35, 4.05, 0.5, 0.5, 1.3], [-1.62, 3.95, 0.5, 0.35, 0.5], [-1.05, 3.62, 0.6, 0.45, 0.2], [4.75, -2.95, 0.8, 0.9, 1.0], [0.15, 0.95, 1.0, 1.0, 0.4], [-2.98, -2.95, 0.9, 1.4, 0.3], [-2.85, -0.75, 0.8, 0.8, 0.3], [-1.30, -1.75, 0.42, 0.42, 1.4], [3.85, -1.55, 0.6, 0.5, 0.5]]);
      k.ambient('#7d6a58', '#3a2216', 0.80); k.lamp(0, 2.9, 0.8, '#ffb870', 40, { shadow: true, spot: [0, 0, 0.8], angle: 1.4, dist: 13 }); k.lamp(0, 2.5, 0.8, '#ffb870', 11, { dist: 11 }); for (const [x, y, z, c, i] of [[-0.75, 2.1, -4.1, '#ffa050', 4], [3.65, 2.1, -4.1, '#ffa050', 4], [-5.1, 2.1, 0.75, '#ffa050', 4], [5.1, 2.1, -0.1, '#ffa050', 4], [0.15, 1.5, -2.7, '#ffb060', 3], [-3, 2.0, 3.9, '#ff3a30', 6], [-4.6, 2.2, 2.0, '#86a4ff', 5]]) k.lamp(x, y, z, c, i, { dist: 6 });
    },
    doors: [{ id: 'l1', at: [-3, 4.3], style: 'glass', to: { room: 'street', pos: [5.4, -13.9], yaw: -H } }, { id: 'l2', at: [5.25, -1.2], style: 'metal', flag: 'side', key: 'serviceKey', lockMsg: '侧门从另一边顶住了，能听见沉重的呼吸声。', keyMsg: ['门被撞歪了。后面还有一道铁栅栏，锁孔上刻着“员工通道”。', '旁边的牌子：“钥匙由 206 室经理保管”。'], useMsg: '用员工通道钥匙打开了铁栅栏。', to: { room: 'garage', pos: [-7.1, -1.2], yaw: H } }, { id: 'l3', at: [5.25, 0.55], style: 'metal', to: { room: 'upper', pos: [-5.2, 0], yaw: H } }],
    items: [{ id: 'l_mag', item: 'magnum', n: 6, pos: [2.45, 1.1, -2.5], ry: 1.2, at: [2.5, -3.2] }, { id: 'l_44', item: 'ammo44', n: 6, pos: [3.1, 1.1, -2.6], at: [3.1, -3.2] }, { id: 'l_shell', item: 'shells', n: 10, pos: [0.45, 0.45, 3.25], at: [0.4, 2.8] }, { id: 'l_spray', item: 'spray', pos: [-4.9, 0.012, 2.6], at: [-4.7, 2.6] }, { id: 'l_memo', file: 'hotelMemo', pos: [0.55, 1.105, -2.35], at: [0.55, -1.9], ry: 0.4 }],
    spots: [{ id: 'radio', at: [1.4, -3.2], r: 0.6, run: async (g) => { if (g.flag('radio')) return g.ui.say(['空的充电座。']); await g.ui.say(['一部警用对讲机插在充电座上。']); g.setFlag('radio'); g.audio.play('radio'); await g.ui.say(CUTS.radio); g.audio.play('slam'); g.shake(0.5); g.spawn('boss'); g.audio.ambience('boss'); } }, { id: 'stairs', at: [-4.4, -1.6], r: 0.7, run: say('楼梯被家具堵死了。看来是从上面堵的。') }, look('book', 0.2, -1.8, 0.4, '登记簿。最后一位客人签的名字是“04”。', '字写得很大，很用力，像刚学会写字的孩子。'), look('piano', 3.9, 2.4, 0.5, '沙发缝里夹着一本护照和三张渡轮票。', '船名：“圣艾尔摩号”。'), look('clock', -1.5, -3.5, 0.4, '座钟还在走。只是走得很慢。'), look('hurt', -2.4, -2.0, 0.4, '行李员推着他的行李车倒下了。', '车上的箱子里在滴水。……不是水。'), look('fire', 0.2, 2.7, 0.5, '茶几上的咖啡还没凉透。', '有人几分钟前还坐在这里。')],
    enemies: [{ id: 'b1', kind: 'bloater', pos: [2.9, -0.2], yaw: PI }, { id: 'z1', kind: 'shambler', pos: [-1.2, -3.6], yaw: 0.6 }, { id: 'boss', kind: 'brute', pos: [4.7, -1.2], yaw: -H, hidden: true }],
    onKill: async (g, e) => { if (e.id !== 'boss') return; g.audio.ambience('inside'); await g.wait(2.2); g.setFlag('side'); g.audio.play('radio'); await g.ui.say(CUTS.hunter); },
  },
  ...CITY, ...LOWER, ...PALACE, ...UPPER, ...LAB_A, ...LAB_B,
};
standInKinds(ROOMS, ENEMIES);
