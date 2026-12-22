// The test level. Rooms are data plus a build() for real-time geometry; plate rooms only add colliders and lights.
import * as THREE from 'three';
import { M, B, C, part } from './models.js';

const PI = Math.PI, H = PI / 2;
const typewriter = (g) => { part(g, B(0.36, 0.09, 0.32), M('#20241f', 0.4, 0.4), 0, 0.045, 0); part(g, B(0.34, 0.09, 0.14), M('#20241f', 0.4, 0.4), 0, 0.12, -0.08); part(g, C(0.025, 0.42), M('#111', 0.3), 0, 0.185, -0.1, 0, 0, H); part(g, B(0.22, 0.16, 0.004), M('#cfc8b4', 0.9), 0, 0.26, -0.11, -0.2); for (let r = 0; r < 4; r++) for (let i = 0; i < 9; i++) part(g, C(0.010, 0.012, 0.010, 8), M('#cfcab8', 0.4), -0.13 + i * 0.032, 0.092 + r * 0.010, 0.13 - r * 0.036); };
const chest = (g) => { const w = M('#4c4a3a', 0.6, 0.3), e = M('#8d7a48', 0.35, 0.8); part(g, B(1.0, 0.5, 0.55), w, 0, 0.25, 0); part(g, B(1.04, 0.14, 0.59), w, 0, 0.56, 0); for (const x of [-0.42, 0, 0.42]) part(g, B(0.06, 0.65, 0.61), e, x, 0.325, 0); part(g, B(0.14, 0.12, 0.03), e, 0, 0.48, 0.3); };
const shelf = (k, x, z, ry, w = 1.6, h = 2.0) => { k.group(x, 0, z, ry, (g) => { const m = M('#4a4f50', 0.5, 0.6); for (const a of [-1, 1]) for (const b of [-1, 1]) part(g, B(0.04, h, 0.04), m, a * w / 2, h / 2, b * 0.2); for (let i = 0; i < 4; i++) { const y = 0.2 + i * (h - 0.3) / 3; part(g, B(w, 0.03, 0.44), m, 0, y, 0); let u = -w / 2 + 0.12; while (u < w / 2 - 0.2) { const s = 0.14 + ((u * 97 + i * 31) % 1 + 1) % 1 * 0.2; if (((u * 53 + i * 17) % 1 + 1) % 1 > 0.25) part(g, B(s, s * 0.9, 0.3), M(['#6b4d2e', '#59452f', '#3d4a4a', '#6a5a40'][(i + Math.floor(u * 10 + 50)) % 4], 0.9), u + s / 2, y + 0.015 + s * 0.45, 0); u += s + 0.05; } } }); k.solid(x, z, w + 0.05, 0.46, h, ry); };
const bulbLamp = (k, x, y, z, c, i, o) => { k.group(x, y, z, 0, (g) => { part(g, C(0.006, 0.5), M('#111'), 0, 0.3, 0); part(g, C(0.15, 0.1, 0.05, 20), M('#26302b', 0.5, 0.5), 0, 0.05, 0).material.side = THREE.DoubleSide; const b = part(g, new THREE.SphereGeometry(0.035, 10, 8), M('#fff', 0.4, 0, c), 0, 0, 0); b.castShadow = false; }); k.lamp(x, y - 0.12, z, c, i * 0.32, { dist: 8 }); return k.lamp(x, y - 0.06, z, c, i, o); };
const say = (...t) => async (g) => g.ui.say(t);

export const START = { room: 'office', pos: [0.4, 0.9], yaw: PI };
export const ROOMS = {
  office: {
    name: '管理员室', safe: true, amb: 'safe', surface: 'wood', map: [0, 5, 3, 2.5], bounds: [-3, -2.5, 3, 2.5],
    cams: [{ pos: [2.75, 2.45, 2.25], look: [-0.9, 0.55, -0.95], fov: 56, zone: [-3, -2.5, 1.5, 2.5] }, { pos: [-2.75, 2.4, 2.2], look: [1.8, 0.6, -0.5], fov: 52, zone: [1.1, -2.5, 3, 2.5] }],
    build(k) {
      k.floor(-3, -2.5, 3, 2.5, 'wood', { tint: '#b79a80', scale: 2 }); k.ceiling(-3, -2.5, 3, 2.5, 2.7, 'plaster', { tint: '#8a8474' });
      const w = { dado: 'wood', dadoTint: '#7a5a44', tint: '#a59a7c' };
      k.wall(-3, -2.5, 3, -2.5, 2.7, 'plaster', { ...w, out: -1 }); k.wall(-3, 2.5, 3, 2.5, 2.7, 'plaster', { ...w, out: 1 }); k.wall(-3, -2.5, -3, 2.5, 2.7, 'plaster', { ...w, out: -1 }); k.wall(3, -2.5, 3, 2.5, 2.7, 'plaster', { ...w, out: 1, gaps: [{ at: 0.6, w: 1.0 }] });
      k.box(-1.25, 0, -2.08, 1.5, 0.76, 0.7, 'wood', { tint: '#8a5a3a', solid: true, scale: 1 }); k.group(-1.25, 0.76, -2.05, 0, typewriter);
      k.group(1.55, 0, -2.12, 0, chest); k.solid(1.55, -2.12, 1.05, 0.62, 0.65);
      k.box(-2.5, 0, 0.9, 0.85, 0.42, 1.9, M('#4b3b34', 0.95), { solid: true }); k.box(-2.86, 0.3, 0.9, 0.2, 0.55, 1.9, M('#4b3b34', 0.95)); k.box(-2.4, 0.42, 1.55, 0.6, 0.12, 0.42, M('#8a8470', 1));
      shelf(k, 0.2, -2.24, 0, 1.0, 1.9);
      k.box(-1.25, 1.35, -2.47, 1.1, 0.75, 0.04, M('#6b4a2c', 0.95), { cast: false }); for (let i = 0; i < 7; i++) k.box(-1.65 + (i % 4) * 0.27, 1.45 + (i % 3) * 0.18, -2.44, 0.18, 0.2, 0.01, M(['#cfc8ae', '#b9b096', '#c0a878'][i % 3], 0.95), { cast: false });
      k.box(2.35, 0, 2.05, 0.95, 0.72, 0.6, 'wood', { tint: '#8a5a3a', solid: true, scale: 1 });
      k.group(-1.8, 0.76, -2.2, 0.4, (g) => { part(g, C(0.07, 0.02), M('#1c3a2a', 0.4), 0, 0.01, 0); part(g, C(0.01, 0.3), M('#8d7a48', 0.3, 0.8), 0, 0.15, 0); const s = part(g, C(0.12, 0.09, 0.07, 20), M('#2a5a3c', 0.3, 0, '#0d2416'), 0, 0.33, 0); s.castShadow = false; }); k.lamp(-1.75, 1.02, -2.05, '#ffbf74', 5, { dist: 5 });
      bulbLamp(k, 0.2, 2.15, 0.1, '#ffd9a0', 26, { shadow: true, spot: [0.2, 0, 0], angle: 1.35, dist: 9 }); k.ambient('#8a8f8a', '#4a3524', 1.16);
    },
    doors: [{ id: 'o1', at: [2.8, 0.6], to: { room: 'hall', pos: [-5, 0.45], yaw: PI } }],
    items: [{ id: 'o_herb', item: 'herbG', pos: [2.55, 0.72, 2.05], at: [2.2, 1.6] }, { id: 'o_ammo', item: 'ammo9', n: 12, pos: [2.15, 0.72, 2.08], at: [2.0, 1.6] }, { id: 'o_note', file: 'janitor', pos: [-0.75, 0.765, -1.98], ry: 0.3, at: [-0.75, -1.5] }],
    spots: [
      { id: 'type', at: [-1.3, -1.6], r: 0.75, run: (g) => g.typewriter() }, { id: 'box', at: [1.55, -1.6], r: 0.8, run: (g) => g.itemBox() },
      { id: 'sofa', at: [-2.0, 0.9], r: 0.6, run: say('沙发上搭着一条毯子，还留着一点温度。') }, { id: 'shelf', at: [0.2, -1.8], r: 0.45, run: say('账本、灯泡、捕鼠夹。没什么用得上的。') },
    ],
  },
  hall: {
    name: '公寓走廊', amb: 'inside', surface: 'wood', map: [3.3, 5, 7, 1.2], bounds: [-7, -7, 7, 1.1],
    cams: [{ pos: [2.5, 2.5, 0.75], look: [-5, 0.45, -0.1], fov: 42, zone: [-7, -1.2, 0.5, 1.2] }, { pos: [-2.4, 2.5, -0.75], look: [6, 0.55, 0.15], fov: 42, zone: [-0.1, -1.15, 7, 1.2] }, { pos: [6.75, 2.55, 0.85], look: [5.75, 0.3, -4.6], fov: 44, zone: [4.6, -7, 7, -0.8] }],
    build(k) {
      k.floor(-7, -1.1, 7, 1.1, 'wood', { tint: '#8f7864', scale: 2 }); k.floor(4.8, -7, 7, -1.1, 'wood', { tint: '#8f7864', scale: 2 }); k.box(0, 0, 0, 13.4, 0.012, 1.0, M('#4a1a18', 1), { cast: false }); k.box(5.9, 0, -3.9, 1.0, 0.012, 5.8, M('#4a1a18', 1), { cast: false });
      k.ceiling(-7, -1.1, 7, 1.1, 2.75, 'plaster', { tint: '#6e685a' }); k.ceiling(4.8, -7, 7, -1.1, 2.75, 'plaster', { tint: '#6e685a' });
      const w = { dado: 'wood', dadoTint: '#5d4636', tint: '#7f8570' };
      k.wall(-7, 1.1, 7, 1.1, 2.75, 'plaster', { ...w, out: 1, gaps: [{ at: -5, w: 1.0 }] }); k.wall(-7, -1.1, 4.8, -1.1, 2.75, 'plaster', { ...w, out: -1, gaps: [{ at: 0, w: 1.0, style: 'metal' }] }); k.wall(-7, -1.1, -7, 1.1, 2.75, 'plaster', { ...w, out: -1, gaps: [{ at: 0, w: 1.3, style: 'metal' }] });
      k.wall(7, -7, 7, 1.1, 2.75, 'plaster', { ...w, out: 1 }); k.wall(4.8, -7, 4.8, -1.1, 2.75, 'plaster', { ...w, out: -1 }); k.wall(4.8, -7, 7, -7, 2.75, 'plaster', { ...w, out: -1, gaps: [{ at: 5.9, w: 1.05, style: 'metal' }] });
      k.solid(-1.1, -4.2, 11.6, 5.9);
      k.box(-2.9, 0, 0.87, 0.9, 0.8, 0.36, 'wood', { tint: '#8a5a3a', solid: true, scale: 1 }); k.box(3.1, 0, 0.8, 0.85, 1.85, 0.6, M('#7a1f1b', 0.4, 0.2), { solid: true }); k.box(3.02, 0.9, 0.495, 0.5, 0.75, 0.02, M('#141c20', 0.1, 0.2, '#0c1a20'), { cast: false });
      for (const [x, z, ry] of [[-3.6, -1.08, 0], [2.4, -1.08, 0], [-1.6, 1.08, PI]]) k.group(x, 1.65, z, ry, (g) => { part(g, B(0.6, 0.45, 0.03), M('#33200f', 0.5), 0, 0, 0); part(g, B(0.5, 0.35, 0.032), M('#3c4a40', 0.9), 0, 0, 0.002); });
      k.group(6.5, 0, -5.9, 0.4, (g) => { part(g, B(0.5, 0.04, 0.5), M('#5a3a24'), 0, 0.45, 0); part(g, B(0.5, 0.5, 0.04), M('#5a3a24'), 0, 0.75, -0.23); for (const a of [-1, 1]) for (const b of [-1, 1]) part(g, B(0.04, 0.45, 0.04), M('#5a3a24'), a * 0.22, 0.22, b * 0.22); }); k.solid(6.5, -5.9, 0.55, 0.55, 0.9);
      bulbLamp(k, -4.4, 2.25, 0, '#ffc98a', 16, { shadow: true, spot: [-4.4, 0, 0], angle: 1.25 }); bulbLamp(k, 1.2, 2.25, 0, '#ffc98a', 15, { shadow: true, spot: [1.2, 0, 0], angle: 1.25, flicker: true }); bulbLamp(k, 5.9, 2.25, -4.2, '#bcd6e6', 15, { shadow: true, spot: [5.9, 0, -4.2], angle: 1.25 }); k.lamp(5.9, 2.1, 0, '#ffb070', 3, { dist: 5 }); k.ambient('#6d7a80', '#3a2a1c', 0.88);
    },
    doors: [{ id: 'h1', at: [-5, 0.95], to: { room: 'office', pos: [2.35, 0.6], yaw: -H } }, { id: 'h2', at: [0, -0.95], style: 'metal', key: 'storageKey', lockMsg: '仓库的门锁着。门牌下面有一个黄铜锁孔。', to: { room: 'storage', pos: [0, 2.4], yaw: PI } }, { id: 'h3', at: [5.9, -6.8], style: 'metal', to: { room: 'street', pos: [-17.6, -14.3], yaw: H } }],
    items: [{ id: 'h_ammo', item: 'ammo9', n: 10, pos: [-2.9, 0.8, 0.87], at: [-2.9, 0.4] }, { id: 'h_herb', item: 'herbG', pos: [5.15, 0, -6.55], at: [5.3, -6.2] }],
    spots: [{ id: 'lift', at: [-6.8, 0], r: 0.7, run: say('电梯停在三楼。按钮没有反应。', '……门缝里有什么东西在滴下来。') }, { id: 'vend', at: [3.1, 0.35], r: 0.5, run: say('自动售货机。玻璃碎了，里面空空如也。') }],
    enemies: [{ id: 'e1', kind: 'shambler', pos: [2.6, -0.2], yaw: -H }, { id: 'e2', kind: 'worker', pos: [5.8, -3.6], yaw: 0, mode: 'eat' }],
  },
  storage: {
    name: '仓库', amb: 'inside', surface: 'stone', map: [6.6, 1.6, 3.5, 3], bounds: [-3.5, -3, 3.5, 3],
    cams: [{ pos: [3.2, 2.75, 2.7], look: [-1.0, 0.35, -0.5], fov: 52, zone: [-3.5, -0.9, 3.5, 3] }, { pos: [3.25, 2.6, -0.4], look: [-1.6, 0.55, -2.35], fov: 52, zone: [-3.5, -3, 3.5, -0.5] }],
    build(k) {
      k.floor(-3.5, -3, 3.5, 3, 'concrete', { tint: '#8d8a82', scale: 3 }); k.ceiling(-3.5, -3, 3.5, 3, 3, 'concrete', { tint: '#5a5a55', scale: 3 }); const w = { tint: '#83857c', scale: 3 };
      k.wall(-3.5, -3, 3.5, -3, 3, 'concrete', { ...w, out: -1 }); k.wall(-3.5, 3, 3.5, 3, 3, 'concrete', { ...w, out: 1, gaps: [{ at: 0, w: 1.0, style: 'metal' }] }); k.wall(-3.5, -3, -3.5, 3, 3, 'concrete', { ...w, out: -1 }); k.wall(3.5, -3, 3.5, 3, 3, 'concrete', { ...w, out: 1 });
      shelf(k, -1.5, 0.2, H, 2.2); shelf(k, 1.5, 0.6, H, 1.8, 1.25); shelf(k, -3.22, 1.4, H, 1.8);
      k.box(0.7, 0, -2.62, 1.7, 0.82, 0.65, 'wood', { tint: '#7a6048', solid: true, scale: 1 }); k.box(-2.35, 1.35, -2.95, 1.1, 0.06, 0.12, M('#4a2e1c')); k.box(-2.35, 1.0, -2.97, 1.2, 0.8, 0.04, 'wood', { tint: '#6a4a34', cast: false });
      k.box(2.9, 0, -1.7, 0.7, 0.7, 0.7, 'wood', { tint: '#9a7a58', solid: true, scale: 0.8 }); k.box(2.92, 0.7, -1.68, 0.5, 0.45, 0.5, 'wood', { tint: '#8a6a4a', ry: 0.4, scale: 0.8 });
      bulbLamp(k, 0, 2.35, 0.9, '#dfe8d8', 22, { shadow: true, spot: [0, 0, 0.7], angle: 1.3, flicker: true }); bulbLamp(k, -0.6, 2.3, -1.9, '#ffcf96', 15, { shadow: true, spot: [-0.6, 0, -2], angle: 1.3 }); k.ambient('#75827f', '#2f2a22', 0.84);
    },
    doors: [{ id: 's1', at: [0, 2.85], style: 'metal', to: { room: 'hall', pos: [0, -0.45], yaw: 0 } }],
    items: [{ id: 's_shot', item: 'shotgun', n: 6, pos: [-2.62, 1.46, -2.88], ry: H, at: [-2.35, -2.5], scale: 1 }, { id: 's_shell', item: 'shells', n: 8, pos: [1.2, 0.82, -2.6], at: [1.2, -2.1] }, { id: 's_fuse', item: 'fuse', pos: [0.45, 0.82, -2.5], at: [0.4, -2.1], scale: 1.6 }, { id: 's_red', item: 'herbR', pos: [-3.1, 0, 2.65], at: [-2.9, 2.4] }],
    spots: [{ id: 'crate', at: [2.5, -1.7], r: 0.5, run: say('木箱钉得死死的，侧面印着“绿道制药——易碎”。') }],
    enemies: [{ id: 'e1', kind: 'crawler', pos: [-2.4, 0.4], yaw: 0.4 }, { id: 'e2', kind: 'crawler', pos: [2.6, 0.2], yaw: PI }],
  },
  street: {
    name: '坎纳里街', amb: 'street', surface: 'wet', map: [11, 1.8, 8, 4.6], bounds: [-19.4, -21, 6.4, -6], plates: true, light: 0.9,
    cams: [{ plate: 'alley', zone: [-20, -16, -7.3, -11] }, { plate: 'corner', zone: [1.6, -15.2, 7, -5.5] }, { plate: 'street', zone: [-8.2, -22, 7, -5.5] }],
    catchers: [[-4, -24, 4, 0, 0], [-6.6, -24, -4, 0, 0.15], [4, -24, 6.6, 0, 0.15], [-24, -15.6, -6.6, -12, 0.10]],
    floorY: (x) => (x < -6.6 ? 0.10 : Math.abs(x) > 4.05 ? 0.15 : 0),
    build(k, st) {
      const box = (x, y, w, d, h, a = 0) => k.solid(x, -y, w, d, h, (a * PI) / 180);
      box(-13, 9, 13.2, 6.0, 9); box(-13, 18.6, 13.2, 6.0, 9);                                        // blocks either side of the alley
      box(1.4, 11, 1.95, 5.1, 1.0, 38); box(-2.7, 16.6, 1.95, 5.1, 1.0, 172); box(2.9, 19.4, 1.95, 5.1, 1.0, -14);
      box(-2.3, 11.15, 4.4, 0.1, 0.9, 19.5);                                                            // police tape
      box(-4.45, 10.4, 0.3, 0.3, 3); box(4.6, 14.6, 0.35, 0.35, 3); box(4.75, 7.6, 0.4, 0.4, 0.7); box(6.2, 12.4, 0.5, 0.75, 1.1); box(-5.6, 9.9, 0.9, 1.4, 0.7); box(-5.25, 8.9, 0.55, 0.6, 0.5); box(5.8, 5.9, 0.6, 0.6, 0.9);
      box(-14.9, 14.85, 2.05, 1.3, 1.25); box(-13, 12.5, 0.65, 0.65, 0.9); box(-17.9, 12.5, 0.7, 0.65, 0.9); box(-15.35, 12.45, 1.0, 0.5, 0.6); box(-16.5, 15.1, 1.0, 0.7, 0.6); box(-11.6, 12.45, 1.1, 0.7, 0.6); box(-9.6, 15.15, 1.0, 0.5, 0.5); box(-14.1, 14.1, 0.85, 0.12, 0.9);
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
      { id: 't2', at: [6.3, -13.9], style: 'glass', flag: 'power', lockMsg: '奥尔德旅馆的电子门锁没有通电。', to: { room: 'hotel', pos: [-3, 3.8], yaw: PI } }],
    items: [{ id: 't_herbB', item: 'herbB', pos: [-8.6, 0.10, -15.2], at: [-8.6, -14.9] }, { id: 't_ribbon', item: 'ribbon', n: 2, pos: [-15.9, 0.10, -13.0], at: [-15.9, -13.1], scale: 2 }, { id: 't_ammo', item: 'ammo9', n: 14, pos: [5.4, 0.15, -9.2], at: [5.4, -9.2] }, { id: 't_red', item: 'herbR', pos: [-5.9, 0.15, -16.8], at: [-5.7, -16.8] }],
    spots: [
      { id: 'trunk', at: [0.0, -13.4], r: 0.95, run: async (g) => { if (g.flag('trunk')) return g.ui.say(['后备箱已经空了。']); await g.ui.say(['17 号警车。后备箱没有关严。']); if (await g.ui.choice('打开看看？', ['打开', '算了']) !== 0) return; g.audio.play('unlock'); if (!(await g.give('storageKey', 1))) return; g.setFlag('trunk'); await g.readFile('policeLog'); g.addFile('policeLog'); await g.ui.say(['身后传来玻璃碎裂的声音……']); g.audio.play('scream'); g.spawn('t_runner'); } },
      { id: 'fuse', at: [5.75, -12.4], r: 0.75, run: async (g) => { if (g.flag('power')) return g.ui.say(['配电箱嗡嗡作响，运转正常。']); if (!g.has('fuse')) return g.ui.say(['街道配电箱。', '保险丝烧断了，插槽是空的。需要一个 60A 的工业保险丝。']); if (await g.ui.choice('装上工业保险丝？', ['装上', '算了']) !== 0) return; g.take('fuse'); g.setFlag('power'); g.audio.play('power'); await g.ui.say(['配电箱重新启动了。', '旅馆的门锁“咔哒”响了一声。']); } },
      { id: 'tan', at: [-4.0, -16.4], r: 0.7, run: say('车门开着，钥匙还插在上面。发动机已经凉透了。') }, { id: 'fire', at: [1.4, -18.2], r: 0.7, run: say('火势很猛，不能再靠近了。') }, { id: 'tape', at: [-2.2, -11.6], r: 0.7, run: say('警戒线。拉线的人已经不在了。') },
    ],
    enemies: [{ id: 'd1', kind: 'dog', pos: [-9.5, -13.6], yaw: H, mode: 'eat' }, { id: 'd2', kind: 'dog', pos: [-1.0, -19.6], yaw: 0 }, { id: 'z1', kind: 'shambler', pos: [3.4, -8.0], yaw: PI }, { id: 't_runner', kind: 'runner', pos: [-5.5, -19.5], yaw: 0, hidden: true }],
  },
  hotel: {
    name: '奥尔德旅馆 大堂', amb: 'inside', surface: 'wood', map: [19.4, 2.2, 4.4, 3.6], bounds: [-5.5, -4.5, 5.5, 4.5],
    cams: [{ pos: [5.1, 3.5, 4.0], look: [-1.6, 0.2, -0.1], fov: 50, zone: [-5.5, -1.3, 5.5, 4.5] }, { pos: [-5.1, 3.2, -0.2], look: [1.9, 0.5, -2.9], fov: 48, zone: [-5.5, -4.5, 5.5, -0.8] }],
    build(k) {
      k.floor(-5.5, -4.5, 5.5, 4.5, 'tile', { tint: '#a8a294', scale: 3 }); k.box(0, 0, 0.9, 3.0, 0.012, 6.8, M('#4c1615', 1), { cast: false }); k.ceiling(-5.5, -4.5, 5.5, 4.5, 4, 'plaster', { tint: '#5d5648' }); const w = { dado: 'wood', dadoTint: '#6a4632', tint: '#8c7458' };
      k.wall(-5.5, -4.5, 5.5, -4.5, 4, 'plaster', { ...w, out: -1 }); k.wall(-5.5, 4.5, 5.5, 4.5, 4, 'plaster', { ...w, out: 1, gaps: [{ at: -3, w: 1.6, h: 2.3, style: 'glass' }] }); k.wall(-5.5, -4.5, -5.5, 4.5, 4, 'plaster', { ...w, out: -1 }); k.wall(5.5, -4.5, 5.5, 4.5, 4, 'plaster', { ...w, out: 1, gaps: [{ at: -1.2, w: 1.7, h: 2.3 }] });
      k.box(1.4, 0, -2.5, 4.4, 1.05, 0.65, 'wood', { tint: '#7a4a30', solid: true, scale: 1.2 }); k.box(1.4, 1.05, -2.5, 4.6, 0.05, 0.8, M('#1c1512', 0.25)); k.box(1.4, 1.2, -4.42, 3.4, 1.3, 0.12, 'wood', { tint: '#6a4230', scale: 1 }); for (let i = 0; i < 32; i++) k.box(-0.1 + (i % 8) * 0.42, 1.32 + ((i / 8) | 0) * 0.29, -4.35, 0.32, 0.2, 0.02, M(i % 5 ? '#17100b' : '#9a8a5a', 0.8), { cast: false });
      for (const x of [-2.4, 2.4]) { k.box(x, 0, 1.0, 0.45, 4, 0.45, 'wood', { tint: '#6a4632', solid: true, scale: 1 }); k.box(x, 0, 1.0, 0.6, 0.3, 0.6, M('#241812', 0.5)); }
      k.box(-4.6, 0, -2.9, 1.7, 0.5, 2.0, M('#33251c', 0.7), { solid: true }); k.box(-4.6, 0.5, -3.3, 1.7, 0.5, 1.6, M('#33251c', 0.7)); k.box(-4.6, 1.0, -3.7, 1.7, 0.5, 1.2, M('#33251c', 0.7)); k.box(-4.5, 0.7, -2.6, 1.9, 0.9, 0.5, 'wood', { tint: '#7a5a42', ry: 0.5 });
      k.box(4.4, 0, 2.2, 0.85, 0.42, 2.0, M('#5a2a22', 0.9), { solid: true }); k.box(4.75, 0.3, 2.2, 0.2, 0.55, 2.0, M('#5a2a22', 0.9)); k.box(0.2, 0, 3.6, 1.1, 0.42, 0.6, 'wood', { tint: '#6a4632', solid: true, scale: 1 });
      k.group(0, 3.0, 0.8, 0, (g) => { part(g, new THREE.TorusGeometry(0.55, 0.025, 8, 28), M('#8d7a48', 0.3, 0.9), 0, 0, 0, H); part(g, C(0.015, 1.0), M('#8d7a48', 0.3, 0.9), 0, 0.5, 0); for (let i = 0; i < 8; i++) { const a = i / 8 * PI * 2; const b = part(g, new THREE.SphereGeometry(0.04, 8, 6), M('#fff', 0.4, 0, i % 3 ? '#ffcf8a' : '#1a1208'), Math.cos(a) * 0.55, 0.06, Math.sin(a) * 0.55); b.castShadow = false; } });
      k.lamp(0, 2.8, 0.8, '#ffc486', 16, { dist: 12 }); k.lamp(0, 2.85, 0.8, '#ffc486', 42, { shadow: true, spot: [0, 0, 0.6], angle: 1.38, dist: 12 }); k.lamp(2.9, 1.7, -3.6, '#ffb060', 7, { dist: 6 }); k.lamp(-3, 2.0, 4.1, '#ff3a30', 7, { dist: 6 }); k.lamp(-4.4, 2.4, -1.0, '#7fa0c8', 6, { dist: 7 }); k.ambient('#6d6a66', '#33241a', 1.05);
    },
    doors: [{ id: 'l1', at: [-3, 4.3], style: 'glass', to: { room: 'street', pos: [5.4, -13.9], yaw: -H } }],
    items: [{ id: 'l_mag', item: 'magnum', n: 6, pos: [2.5, 1.1, -2.6], ry: 1.2, at: [2.5, -3.2] }, { id: 'l_44', item: 'ammo44', n: 6, pos: [3.1, 1.1, -2.6], at: [3.1, -3.2] }, { id: 'l_shell', item: 'shells', n: 10, pos: [0.4, 0.42, 3.6], at: [0.4, 3.0] }, { id: 'l_spray', item: 'spray', pos: [5.0, 0, 4.0], at: [4.6, 3.8] }, { id: 'l_memo', file: 'hotelMemo', pos: [0.6, 1.11, -2.45], at: [0.6, -1.9], ry: 0.4 }],
    spots: [{ id: 'radio', at: [1.4, -3.2], r: 0.6, run: async (g) => { if (g.flag('radio')) return g.ui.say(['空的充电座。']); await g.ui.say(['一部警用对讲机插在充电座上。']); g.setFlag('radio'); g.audio.play('radio'); await g.ui.say(['“……这里是渡轮北极星号……还有人吗……”', '有什么东西撞在侧门上。', '又撞了一下。']); g.audio.play('slam'); g.shake(0.5); g.spawn('boss'); g.audio.ambience('boss'); } }, { id: 'stairs', at: [-4.2, -1.6], r: 0.7, run: say('楼梯被家具堵死了。看来是从上面堵的。') }, { id: 'side', at: [5.2, -1.2], r: 0.6, run: say('侧门从另一边顶住了，能听见沉重的呼吸声。') }],
    enemies: [{ id: 'b1', kind: 'bloater', pos: [2.9, -0.2], yaw: PI }, { id: 'z1', kind: 'shambler', pos: [-1.2, -3.6], yaw: 0.6 }, { id: 'boss', kind: 'brute', pos: [4.7, -1.2], yaw: -H, hidden: true }],
    onKill: async (g, e) => { if (e.id !== 'boss') return; g.audio.ambience('inside'); await g.wait(2.2); g.audio.play('radio'); await g.ui.say(['“……听到了！我们在三号码头，最多等到天亮！”', '（框架试玩关到此结束）']); g.ending(); },
  },
};
