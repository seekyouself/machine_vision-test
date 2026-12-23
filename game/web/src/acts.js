// What happens in the rooms beyond the car park: puzzles, bosses, moving parts. The rooms themselves are plain data (rooms_*.js).
// Each entry holds the run() of its spots by id, build() and tick() for live parts, and hooks spread into the room.
import * as THREE from 'three';
import { CUTS } from './story.js';

const D = Math.PI / 180, dist = (p, x, z) => Math.hypot(p.x - x, p.z - z), proto = (e) => Object.getPrototypeOf(e);
const metal = (c, r = 0.45, m = 0.8, e) => new THREE.MeshStandardMaterial({ color: c, roughness: r, metalness: m, emissive: e ?? '#000' });
const mesh = (geo, mat, x = 0, y = 0, z = 0) => { const m = new THREE.Mesh(geo, mat); m.position.set(x, y, z); m.castShadow = true; return m; };
/** Once per game: true the first time it is asked. */
const first = (g, f) => !g.flag(f) && (g.setFlag(f), true);
/** Shown, then handed over; what does not fit goes into the item box, so nothing that matters can be left behind. */
export async function grant(g, id, n = 1) { await g.ui.pickup(id, n); if (g.fits(id, n)) return g.give(id, n); g.setFlag('got_' + id); g.put(g.s.box, id, n, 0, false); await g.ui.say(['身上放不下了。你把它放进了道具箱里。']); }
/** Three, a pause, two. */
export const knock = (g) => { for (const w of [0, 0.32, 0.64, 1.7, 2.02]) g.audio.knock(w); };
const boss = (g) => g.enemies.find((e) => e.id === 'boss' && !e.dead);

/** Holds a figure still. While `on` it neither moves nor wakes; a blow goes to `hit`. release() gives it back. */
function hold(g, e, hit, keep) {
  e.held = true; e.update = (dt) => { if (e.dead) { release(e); return proto(e).update.call(e, dt); } keep?.(dt); }; e.wake = () => {}; e.hurt = hit;
}
function release(e) { delete e.update; delete e.wake; delete e.hurt; e.held = false; }
const tint = (e, c, k) => e.rig.root.traverse((o) => { if (!o.isMesh || !o.material?.color) return; if (c) { o.userData.was ??= o.material; o.material = o.userData.was.clone(); o.material.color.lerp(new THREE.Color(c), k); o.material.roughness = 0.35; } else if (o.userData.was) { o.material = o.userData.was; delete o.userData.was; } });
/** Out cold on the floor. */
const lie = (e) => { e.set('down'); e.t = 1.2; for (let i = 0; i < 20; i++) { e.t = 1.2; e.pose(0.05); } };

const WEIGHTS = [['weightFish', 'w_fish'], ['weightLamp', 'w_lamp'], ['weightAnchor', 'w_anchor']];
/** Where the right-hand pan of the scale hangs. */
const PAN = [0.95, 1.12, 2.2];
/** The hoist in the mounted yard: where the net comes down and how far it reaches. */
const NET = { x: 0.2, z: -0.4, r: 1.7, up: 4.3, down: 0.55, dmg: 320, wait: 20 };
/** The two shutters across the ring corridor. */
const SHUTTERS = [[-6.37, -2.64, -22.5], [6.37, -2.64, 22.5]];
/** Which pillar turns which beds, and where the beds are (from z, to z). */
export const PILLARS = [[0, 1], [0, 1, 2], [1, 2, 3], [2, 3]], BEDS = [[4.75, 8.9], [1.25, 4.75], [-2.25, 1.25], [-6.3, -2.25]], SLEEPS = { g1: 0, g2: 1, g3: 2, g4: 2, g5: 3 };
/** Cooling vents of the test chamber. */
const VENTS = [[-3.2, -3.2], [3.2, -3.2], [-3.2, 3.2], [3.2, 3.2]];

export const ACTS = {
  tramhill: { hooks: { onEnter: async (g) => { if (first(g, 'sawTram')) await g.ui.say(CUTS.tram); } } },

  police: {
    build(k, s) { this.pan = new THREE.Group(); k.scene.add(this.pan); for (const [i, [, f]] of WEIGHTS.entries()) if (s?.flags?.[f] || s?.flags?.scale) this.addWeight(i); },
    hooks: {
      addWeight(i) { const c = metal('#8a6a34', 0.4, 0.9), m = i === 0 ? mesh(new THREE.SphereGeometry(0.1, 14, 10), c) : i === 1 ? mesh(new THREE.CylinderGeometry(0.06, 0.08, 0.2, 12), c) : mesh(new THREE.TorusGeometry(0.08, 0.025, 8, 18), c); if (!i) m.scale.set(1.5, 0.8, 0.6); m.position.set(PAN[0] + (i - 1) * 0.24, PAN[1] + 0.1, PAN[2]); this.pan.add(m); },
      calm: (g) => (g.flag('bell') ? 'inside' : 'safe'),
      onStep: async (g) => { if (g.lock || g.flag('sawBronze') || dist(g.player.pos, 0, -6.4) > 1.5) return; g.setFlag('sawBronze'); g.lock++; try { knock(g); await g.wait(2.4); await g.ui.say(CUTS.bronze); } finally { g.lock--; } },
    },
    type: (g) => (g.flag('bell') ? g.ui.say(['打字机翻在地上，色带缠成一团。', '楼上还有别的房间。']) : g.typewriter()),
    async keypad(g) { if (g.flag('shutter')) return g.ui.say(['绿灯亮着。卷帘已经升起来了。']); await g.ui.say(this.t); const c = await g.ui.code('输入四位密码', 4); if (c == null) return; if (c !== '0417') { g.audio.play('deny'); return g.ui.say(['红灯闪了两下。密码不对。']); } g.setFlag('shutter'); g.audio.play('power'); g.shake(0.3); await g.ui.say(['绿灯亮了。', '卷帘尖叫着往上升，升到一人高的地方停住了。']); },
    async scale(g) {
      if (g.flag('scale')) return g.ui.say(['两只秤盘一样高了。']); await g.ui.say(this.t); const on = () => WEIGHTS.map(([, f]) => g.flag(f)), have = () => WEIGHTS.map(([id]) => g.has(id)); if (!have().some(Boolean)) return;
      while (!g.flag('scale')) {
        const i = await g.ui.scale(on(), have()); if (i < 0) return; g.take(WEIGHTS[i][0]); g.setFlag(WEIGHTS[i][1]); g.world.def.addWeight(i); g.audio.play('slam'); g.audio.play('chain');
        if (!on().every(Boolean)) { await g.ui.say(CUTS.scale_one); if (!have().some(Boolean)) return; continue; }
        g.shake(0.5); g.audio.play('power'); g.setFlag('scale'); await g.ui.say(CUTS.scale); g.spawn('b1'); g.audio.play('groan');
      }
    },
  },

  clockroom: { async clock(g) {
    if (g.flag('bell')) return g.ui.say(['守灯人站在小木门外面，手里空了。']); await g.ui.say(this.t);
    if (!g.flag('wound')) { if (!g.has('clockKey')) return; if (await g.ui.choice('插进上弦钥匙，上弦？', ['上弦', '算了']) !== 0) return; g.take('clockKey'); g.setFlag('wound'); g.audio.play('chain'); }
    const h = await g.ui.clock(); if (h == null) return; for (let i = 0; i < h; i++) g.audio.toll(i * 0.55); await g.wait(Math.min(6, h * 0.55)); if (h !== 11) return g.ui.say([{ 8: '钟响了八下。打鱼的转出来，手里是空的，又转了回去。', 5: '钟响了五下。起锚的转出来，手里是空的，又转了回去。' }[h] ?? '钟响了几下，又停了。没有人偶出来。']);
    g.setFlag('bell'); g.shake(0.4); await g.ui.say(CUTS.bell); await grant(g, 'weightLamp');
  } },

  pyard: {
    build(k, s) {
      this.caged = false; const net = (this.net = new THREE.Group()), drum = metal('#39533f', 0.6, 0.5), brass = metal('#8a6a34', 0.4, 0.9), rope = metal('#5a4a34', 0.95, 0);
      for (const [x, z, y] of [[-0.35, -0.2, 0], [0.35, -0.15, 0], [0, 0.35, 0], [0.05, 0, 0.62]]) { const d = mesh(new THREE.CylinderGeometry(0.29, 0.29, 0.85, 14), drum, x, y, z); d.rotation.set(1.2, x * 3, 0.3); net.add(d); }
      for (let i = 0; i < 6; i++) { const r = mesh(new THREE.TorusGeometry(0.82, 0.018, 5, 26), rope, 0, 0.15, 0); r.rotation.y = i * Math.PI / 6; net.add(r); } const shank = mesh(new THREE.CylinderGeometry(0.035, 0.035, 0.5, 8), brass, 0, -0.72, 0.2), arm = mesh(new THREE.TorusGeometry(0.16, 0.035, 8, 16, Math.PI), brass, 0, -0.82, 0.2); arm.rotation.z = Math.PI; if (!s?.flags?.got_weightAnchor) net.add(shank, arm);
      this.shank = [shank, arm]; const line = mesh(new THREE.CylinderGeometry(0.02, 0.02, 8, 6), rope, 0, 4.8, 0); net.add(line); this.want = this.netY = s?.flags?.rider ? NET.down : NET.up; net.position.set(NET.x, this.netY, NET.z); this.netV = 0; this.lantern = k.lamp(NET.x, NET.up - 1.1, NET.z, '#ffb050', 46, { dist: 13, shadow: true, spot: [NET.x, 0, NET.z], angle: 1.35 }); this.glow = k.lamp(NET.x, NET.up - 1.2, NET.z, '#ffb050', 14, { dist: 10 }); k.scene.add(net);
      if (s?.flags?.rider) this.cage(k.w);
    },
    tick(w, dt, t) {
      if (!this.net) return; const down = this.want < this.netY; if (down) { this.netV += 22 * dt; this.netY = Math.max(this.want, this.netY - this.netV * dt); if (this.netY === this.want && this.landed) { this.landed(); this.landed = null; } } else { this.netV = 0; this.netY = Math.min(this.want, this.netY + dt * 0.22); }
      const s = this.netY > 1 ? 1 : 0.1; this.net.position.y = this.netY; this.net.rotation.set(Math.sin(t * 0.9) * 0.03 * s, 0, Math.sin(t * 1.3) * 0.05 * s); const k = this.dark ? 0 : 1; this.lantern.intensity = k * (40 + 6 * Math.sin(t * 7.3)); this.glow.intensity = k * 12; w.gain(this.dark ? 0.5 : 1);
    },
    hooks: {
      cage(w) { if (!this.caged) w.kit.solid(NET.x, NET.z, 1.3, 1.3, 1.2); this.caged = true; },
      arrange(g) { this.dark = !!boss(g) && boss(g).hp < 600; },
      onStep: async (g) => {
        const P = g.player.pos, e = boss(g), R = g.world.def; if (e) { if (e.pos.x > 6.3 && e.pos.z < -0.3) { e.pos.z = -0.3; } if (!R.dark && e.hp < (e.spec.hp ?? e.def.hp) * 0.5) { R.dark = true; g.audio.play('burst'); g.ui.hint('马灯灭了'); } }
        if (g.lock || g.flag('rider') || g.flag('riderUp') || P.z < -0.6 || P.y > 0.2) return; g.setFlag('riderUp'); g.lock++; try { g.audio.play('slam'); g.shake(0.6); await g.ui.say(CUTS.rider); } finally { g.lock--; } g.spawn('boss'); g.audio.ambience('boss'); g.audio.play('roar');
      },
      onKill: async (g, e) => { if (e.id !== 'boss') return; const R = g.world.def; g.setFlag('rider'); g.audio.ambience('inside'); await g.wait(2.4); R.want = NET.down; R.landed = () => { g.audio.play('slam'); g.shake(0.5); R.cage(g.world); g.world.buildNav(); }; g.lock++; try { await g.ui.say([...CUTS.rider_end, '绞盘松了。货网自己落到地上。']); } finally { g.lock--; } },
    },
    async lever(g) {
      if (g.flag('rider')) return g.ui.say(['绞盘松了。货网停在地上，不会再升起来。']); if (!g.flag('riderUp')) return g.ui.say(this.t); if (g.volt > 0) { g.audio.play('deny'); return g.ui.hint('绞盘还在往回卷'); }
      const R = g.world.def; g.volt = NET.wait; g.audio.play('chain'); R.want = NET.down; R.landed = () => {
        g.audio.play('slam'); g.shake(0.8); g.setTimer(0.8, () => { if (!g.flag('rider')) R.want = NET.up; }); const e = boss(g), P = g.player;
        if (e && dist(e.pos, NET.x, NET.z) < NET.r) { const d = dist(e.pos, NET.x, NET.z) || 1; e.hurt(NET.dmg, { zone: 'body', dir: { x: (e.pos.x - NET.x) / d, z: (e.pos.z - NET.z) / d }, weapon: 'blast', poise: 400, dist: d }); }
        if (dist(P.pos, NET.x, NET.z) < 1.1) P.damage(34);
      };
    },
    async anchor(g) { if (g.flag('got_weightAnchor')) return g.ui.say(['空了的货网。']); await g.ui.say(this.t); await grant(g, 'weightAnchor'); g.world.def.shank.forEach((m) => m.removeFromParent()); },
  },

  chapel: { hooks: { onStep: (g) => { if (g.flag('busWoke') || g.player.pos.x < 6.6) return; g.setFlag('busWoke'); g.audio.play('scream'); g.spawn('e4'); } } },
  atrium: {
    hooks: { calm: (g) => (g.flag('matron') ? 'inside' : 'lullaby'), onEnter: async (g) => { if (first(g, 'sawAtrium')) await g.ui.say(CUTS.atrium); } },
    type: (g) => (g.flag('matron') ? g.ui.say(['床在响。没有时间坐下来写字了。']) : g.typewriter()),
  },
  kids: {
    hooks: { calm: (g) => (g.flag('matron') ? 'inside' : 'lullaby') },
    async xylo(g) {
      if (g.flag('xylo')) return g.ui.say(['琴底的夹层开着。里面空了。']); await g.ui.say(this.t); const v = await g.ui.xylo(); if (v == null) return; if (v !== 'BGYR') { g.audio.play('deny'); return g.ui.say(['琴声停了。什么也没有发生。']); }
      g.setFlag('xylo'); await g.wait(1); await g.ui.say(CUTS.xylo.slice(0, 3)); g.audio.play('unlock'); await grant(g, 'theatreKey'); await g.ui.say(CUTS.xylo.slice(3)); g.audio.play('groan'); g.spawn('e1'); g.spawn('e2');
    },
  },
  viaduct: { hooks: { onEnter: async (g) => { if (first(g, 'sawViaduct')) { g.audio.play('slam'); await g.ui.say(CUTS.viaduct); } }, onTake: (g, o) => { if (o.id === 'vi_key') { g.audio.play('scream'); g.spawn('e4'); } } } },

  intake: { async gate(g) { if (g.flag('band')) return g.ui.say(['“运输组。请通行。”']); await g.ui.say(this.t); g.audio.play('power'); g.setFlag('band'); await g.ui.say(CUTS.band); } },
  shaft: {
    build(k, s) {
      this.shutters = []; if (s?.flags?.ring) return; const m = metal('#b8bcb6', 0.5, 0.4), strip = metal('#101412', 0.4, 0.1, '#ff9a30');
      for (const [x, z, a] of SHUTTERS) { const g = new THREE.Group(), p = mesh(new THREE.BoxGeometry(3.05, 2.6, 0.16), m, 0, 1.3, 0); p.receiveShadow = true; g.add(p); for (const y of [0.5, 1.1, 1.7, 2.3]) g.add(mesh(new THREE.BoxGeometry(3.0, 0.03, 0.19), metal('#5c625e', 0.6, 0.5), 0, y, 0)); g.add(mesh(new THREE.BoxGeometry(2.2, 0.05, 0.2), strip, 0, 1.4, 0)); g.position.set(x, 0, z); g.rotation.y = a * D; k.scene.add(g); const n = k.w.cols.length; k.solid(x, z, 3.1, 0.2, 3, a * D); this.shutters.push({ g, col: k.w.cols[n], y: 0 }); }
    },
    tick(w, dt) { for (const q of this.shutters ?? []) if (q.open && q.y < 2.62) { q.y += dt * 1.1; q.g.position.y = q.y; } w.gain(w.g?.s.evac > 0 ? 0.8 : 1); },
    hooks: {
      split: { flag: 'ring', side: (x, z) => (z < -2.64 ? 'N' : 'S') },
      onStep: async (g) => { if (g.lock || g.flag('irene') || g.s.evac || dist(g.player.pos, 2.6, 6.9) > 2.1) return; g.setFlag('irene'); g.lock++; try { g.audio.play('radio'); await g.ui.say(CUTS.irene_a); } finally { g.lock--; } },
    },
    async ring(g) { if (g.flag('ring')) return g.ui.say(['隔断升起来了。环廊连成了一圈。']); await g.ui.say(this.t); if (await g.ui.choice('拉下开关？', ['拉下', '算了']) !== 0) return; g.setFlag('ring'); const w = g.world; g.audio.play('chain'); g.audio.play('power'); await g.cine('shaft5', 2.5, () => { for (const q of w.def.shutters) { q.open = true; w.cols.splice(w.cols.indexOf(q.col), 1); } w.buildNav(); }); },
    async intercom(g) { if (first(g, 'irene')) { g.audio.play('radio'); return g.ui.say(CUTS.irene_a); } return g.ui.say([...this.t.slice(0, 1), '没有人说话，只有呼吸声。']); },
  },
  lounge: { async sign(g) { if (g.flag('subject')) return g.ui.say(['第 42 号。墨水已经干了。']); await g.ui.say(this.t); await g.readFile('consent'); g.addFile('consent'); if (await g.ui.choice('在“本人签名”一栏签字？', ['签字', '不签']) !== 0) return; g.audio.play('type'); g.setFlag('subject'); await g.ui.say(CUTS.sign); } },
  cold: {
    hooks: {
      /** Frost holds them until the wing is warm; one blow and they are in pieces. */
      arrange(g) { if (g.flag('thaw')) { g.setFlag('warm'); return; } for (const e of g.enemies) if (!e.dead && !e.awake) { tint(e, '#cfe6ff', 0.62); e.mode = 'idle'; hold(g, e, (n, h) => { release(e); tint(e); e.hp = 1; g.audio.play('ice'); g.fx.blood(e.pos.clone().setY(e.pos.y + 1), h.dir, 26, '#c8dcea'); proto(e).hurt.call(e, 99, { ...h, zone: 'body' }); }); } },
      wakeAll(g) { if (g.flag('warm')) return; g.setFlag('warm'); g.audio.play('ice'); for (const e of g.enemies) if (e.held) { release(e); tint(e); e.wake(); } },
      onStep: (g) => { if (g.flag('thaw') && !g.flag('warm') && g.t > (g.thawAt ?? 0)) g.world.def.wakeAll(g); },
    },
    async dial(g) { if (g.flag('thaw')) return g.ui.say(['指针停在零上。地上的冰开始化了。']); await g.ui.say(this.t); const v = await g.ui.dial(); if (!v) return; g.setFlag('thaw'); g.audio.play('power'); g.thawAt = g.t + 20; if (v === 2) { g.world.def.wakeAll(g); return g.ui.say(['出风口吹出热气。', '走廊里，冰一块一块地掉在地上。']); } return g.ui.say(['风停了。门缝里的冰开始滴水。', '走廊里，有人的睫毛动了一下。']); },
  },
  grow: {
    build(k) { this.suns = BEDS.map(([a, b]) => k.lamp(0, 3.4, (a + b) / 2, '#d8b0ff', 0, { dist: 9 })); },
    tick(w, dt) { const s = w.g?.s.grow ?? [0, 1, 0, 0]; this.lit ??= [...s]; this.lit = this.lit.map((v, i) => v + Math.max(-dt * 3, Math.min(dt * 3, s[i] - v))); this.suns.forEach((l, i) => (l.intensity = 34 * this.lit[i])); w.beds(BEDS, this.lit); },
    hooks: {
      /** The donors sleep while the lamps above them burn. */
      arrange(g) { this.lit = null; for (const e of g.enemies) if (!e.dead && !(e.awake && !(g.s.grow ?? [0, 1, 0, 0])[SLEEPS[e.id]])) this.sleep(g, e); },
      sleep(g, e) { e.awake = false; lie(e); const i = SLEEPS[e.id], up = () => { release(e); e.set('down'); e.t = 2.4; e.awake = true; g.audio.play('groan'); }; hold(g, e, (n, h) => { release(e); e.awake = true; e.set('down'); proto(e).hurt.call(e, n, h); }, () => { if (!(g.s.grow ?? [0, 1, 0, 0])[i] && dist(g.player.pos, e.pos.x, e.pos.z) < 3) up(); }); },
    },
    ...Object.fromEntries(['swA', 'swB', 'swC', 'swD'].map((id, i) => [id, async (g) => {
      if (g.flag('lights')) return g.ui.say(['四个区都亮着。他们睡得很沉。']); const s = (g.s.grow ??= [0, 1, 0, 0]); if (!(await g.ui.lamps(i, s, PILLARS[i]))) return;
      for (const j of PILLARS[i]) s[j] ^= 1; g.audio.play('power'); for (const e of g.enemies) if (!e.dead && !e.held && s[SLEEPS[e.id]]) g.world.def.sleep(g, e); if (s.every(Boolean)) { g.setFlag('lights'); g.audio.play('unlock'); await g.ui.say(['四个区都亮了。', '北边平台上，门锁响了一声。']); }
    }])),
  },
  control: {
    async console(g) {
      if (g.flag('warden')) return g.ui.say(['“04 号项目：请在标本厅终端完成三方确认。”']);
      if (!g.flag('login')) { await g.ui.say(this.t); const c = await g.ui.code('“请输入授权密码”', 4); if (c == null) return; if (c !== '1004') { g.audio.play('deny'); return g.ui.say(['“密码错误。最近一次修改：艾琳·沃斯。”']); } g.setFlag('login'); g.audio.play('power'); if (first(g, 'irene2')) await ACTS.control.meet(g); await g.ui.say(CUTS.login); }
      if (g.has('form')) return ACTS.control.pass(g); return g.ui.say(['“撤销操作：需要纸质申请。”']);
    },
    meet: (g) => g.cine('control2', 0, () => g.ui.say(CUTS.irene_b)),
    pass: async (g) => { await g.cine('control2', 0, () => g.ui.say(CUTS.irene_c.slice(0, 3))); g.take('form'); await grant(g, 'signedForm'); g.setFlag('warden'); g.audio.play('power'); await g.ui.say(CUTS.irene_c.slice(3)); },
    async slot(g) { if (g.flag('warden')) return g.ui.say(['她闭着眼睛，手放在话筒上。', '“你走你的。”']); if (first(g, 'irene2')) return ACTS.control.meet(g); if (g.flag('login') && g.has('form')) return ACTS.control.pass(g); return g.ui.say([...this.t, g.flag('login') ? '她在等那张申请。' : '她朝主控台抬了抬下巴。']); },
  },
  lab: {
    hooks: { calm: (g) => (g.s.evac > 0 ? 'boss' : 'inside') },
    tick(w) { w.gain(w.g?.s.evac > 0 ? 0.8 : 1); },
    async revoke(g) {
      if (g.flag('revoked')) return g.ui.say(['屏幕是黑的。', '四十一盏灯都灭了。']); await g.ui.say(this.t); const miss = [!g.has('signedForm') && '亲属', !g.has('vial') && '样本'].filter(Boolean); if (miss.length) { g.audio.play('deny'); return g.ui.say([`“${miss.join('、')}：未确认。”`]); }
      await g.ui.say(CUTS.revoke.slice(0, 3)); if (await g.ui.choice('在“运输”一栏签名？', ['签下全名', '算了']) !== 0) return; g.take('signedForm'); g.take('vial'); g.setFlag('revoked'); g.audio.play('type'); await g.ui.say(CUTS.revoke.slice(3)); g.audio.play('unlock'); knock(g);
    },
  },
  testroom: {
    build(k) { this.pipes = VENTS.map(([x, z]) => k.lamp(x, 0.5, z, '#58b8ff', 5, { dist: 5 })); this.jet = null; this.dark = false; },
    tick(w, dt, t) {
      const j = this.jet; if (j && (j.t -= dt) < 0) this.jet = null; this.pipes.forEach((l, i) => (l.intensity = j?.i === i ? 40 + 20 * Math.random() : this.dark ? 14 : 5)); w.gain(this.dark ? 0.32 : 1); if (!w.g) return;
      if (j && (this.puff = (this.puff ?? 0) - dt) < 0) { this.puff = 0.03; const a = Math.random() * 6.28, r = Math.random() * 1.1; w.g.fx.sprite(new THREE.Vector3(VENTS[j.i][0] + Math.cos(a) * r, 0.1, VENTS[j.i][1] + Math.sin(a) * r), { c: '#d8eeff', s: 0.5, life: 0.9, a: 0.5, grow: 1.8, v: new THREE.Vector3(0, 3.4, 0) }); }
    },
    hooks: {
      sealed: (g) => (g.flag('testUp') && !g.flag('evac') ? ['门锁着。门圈一直在闪。'] : null),
      onStep: async (g) => {
        const R = g.world.def, e = boss(g), P = g.player.pos;
        if (e) {
          e.regen = e.held ? 0 : 14; const j = R.jet; if (j && !e.held && dist(e.pos, ...VENTS[j.i]) < 1.5) { const until = g.t + 4; tint(e, '#bfe0ff', 0.5); g.audio.play('ice'); hold(g, e, (n, h) => proto(e).hurt.call(e, n * 2, { ...h, poise: 0 }), () => { e.calm = 0; if (g.t > until) { release(e); tint(e); e.set('chase'); } }); }
          if (!R.dark && e.hp < 550) { R.dark = true; g.world.pin = 'testroom3'; g.world.updateCamera(P, true); g.audio.play('power'); g.lock++; try { await g.ui.say(CUTS.test_half); } finally { g.lock--; } }
        }
        if (g.lock || g.flag('testUp') || P.z > 2.6) return; g.setFlag('testUp'); g.lock++; try { g.audio.play('labshut'); knock(g); await g.wait(2.2); await g.ui.say(CUTS.test); } finally { g.lock--; } g.spawn('boss'); g.audio.ambience('boss'); g.audio.play('roar'); g.shake(0.6);
      },
      onKill: async (g, e) => { if (e.id !== 'boss') return; tint(e); const R = g.world.def; R.dark = false; g.world.pin = null; g.lock++; try { await g.wait(2.2); await g.ui.say(CUTS.test_end); } finally { g.lock--; } for (const f of ['evac', 'spec', 'ring', 'door_la2']) g.setFlag(f); g.s.evac = 45; g.audio.play('alarm'); },
    },
    ...Object.fromEntries([['btnN', 0, -6.3], ['btnE', 6.3, 0], ['btnW', -6.3, 0]].map(([id, x, z]) => [id, async function (g) {
      if (g.volt > 0) { g.audio.play('deny'); return g.ui.hint('冷却剂还没有充满'); } const e = boss(g); if (!e) return g.ui.say(this.t ?? ['紧急冷却按钮。玻璃罩可以按碎。']);
      const near = VENTS.map((v, i) => [Math.hypot(v[0] - x, v[1] - z), i]).sort((a, b) => a[0] - b[0]).slice(0, 2).map((q) => q[1]), i = near.sort((a, b) => dist(e.pos, ...VENTS[a]) - dist(e.pos, ...VENTS[b]))[0]; g.volt = 25; g.world.def.jet = { i, t: 2 }; g.audio.play('gas');
    }])),
  },
  /** The last pier: hooks only, the room itself is in rooms_deep.js. */
  pier: {
    onEnter: async (g) => { g.s.evac = 0; if (g.flag('evac') && first(g, 'sawLift')) { g.audio.play('radio'); await g.ui.say(CUTS.lift); } },
    onStep: async (g) => {
      if (g.flag('final') || g.player.pos.x < -4.6) return; g.setFlag('final'); g.lock++; try { g.audio.play('radio'); await g.ui.say(CUTS.pier.slice(0, 1)); g.audio.play('roar'); g.audio.play('slam'); g.shake(1); await g.ui.say(CUTS.pier.slice(1)); } finally { g.lock--; }
      g.spawn('boss'); g.audio.ambience('boss'); const e = g.enemies.find((q) => q.id === 'boss'); if (g.has('serum') && (await g.ui.choice('把血清装进左轮，打进它的身体？', ['打进去', '算了'])) === 0) { g.take('serum'); g.setFlag('dosed'); e.hp *= 0.62; e.regen = 0; e.set('stagger'); g.audio.shot('magnum'); g.audio.play('roar'); await g.ui.say(CUTS.serum); }
    },
    onKill: async (g, e) => {
      if (e.id !== 'boss') return; for (const q of g.enemies) if (!q.dead) q.kill({ dir: { x: 0, z: 1 } }); g.audio.ambience('street'); g.lock++; let go = false;
      try { await g.wait(2.6); knock(g); await g.ui.say(CUTS.knock); if (g.s.files.includes('vossPass')) { if ((await g.ui.choice('栏杆还在轻轻地震。', ['敲两下', '上船'])) === 0) { g.audio.knock(0); g.audio.knock(0.32); g.setFlag('answered'); await g.wait(0.8); await g.ui.say(CUTS.end_a.slice(0, 2)); } else go = true; } g.setFlag('free'); } finally { g.lock--; } if (go) return g.ending();
    },
  },
};
