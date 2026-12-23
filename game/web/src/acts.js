// Moving parts and small tools shared by plot.js and fights.js: holding a figure still, colours, the grow lamps, the cooling vents.
import * as THREE from 'three';

export const D = Math.PI / 180, dist = (p, x, z) => Math.hypot(p.x - x, p.z - z), proto = (e) => Object.getPrototypeOf(e);
export const metal = (c, r = 0.45, m = 0.8, e) => new THREE.MeshStandardMaterial({ color: c, roughness: r, metalness: m, emissive: e ?? '#000' });
export const mesh = (geo, mat, x = 0, y = 0, z = 0) => { const m = new THREE.Mesh(geo, mat); m.position.set(x, y, z); m.castShadow = true; return m; };
/** Once per game: true the first time it is asked. */
export const first = (g, f) => !g.flag(f) && (g.setFlag(f), true);
/** Shown, then handed over; what does not fit goes into the item box, so nothing that matters can be left behind. */
export async function grant(g, id, n = 1) { await g.ui.pickup(id, n); if (g.fits(id, n)) return g.give(id, n); g.setFlag('got_' + id); g.put(g.s.box, id, n, 0, false); await g.ui.say(['身上放不下了。你把它放进了储物箱里。']); }
export const boss = (g) => g.enemies.find((e) => e.id === 'boss' && !e.dead);

/** Holds a figure still. While `on` it neither moves nor wakes; a blow goes to `hit`. release() gives it back. */
export function hold(g, e, hit, keep) {
  e.held = true; e.update = (dt) => { if (e.dead) { release(e); return proto(e).update.call(e, dt); } keep?.(dt); }; e.wake = () => {}; e.hurt = hit;
}
export function release(e) { delete e.update; delete e.wake; delete e.hurt; e.held = false; }
export const tint = (e, c, k) => e.rig.root.traverse((o) => { if (!o.isMesh || !o.material?.color) return; if (c) { o.userData.was ??= o.material; o.material = o.userData.was.clone(); o.material.color.lerp(new THREE.Color(c), k); o.material.roughness = 0.35; } else if (o.userData.was) { o.material = o.userData.was; delete o.userData.was; } });
/** Out cold on the floor. */
export const lie = (e) => { e.set('down'); e.t = 1.2; for (let i = 0; i < 20; i++) { e.t = 1.2; e.pose(0.05); } };

/** Which pillar turns which beds, and where the beds are (from z, to z). */
export const PILLARS = [[0, 1], [0, 1, 2], [1, 2, 3], [2, 3]], BEDS = [[4.75, 8.9], [1.25, 4.75], [-2.25, 1.25], [-6.3, -2.25]], SLEEPS = { e0: 0, e1: 1, e2: 2, e3: 3 };
/** Cooling vents of the test chamber. */
export const VENTS = [[-3.2, -3.2], [3.2, -3.2], [-3.2, 3.2], [3.2, 3.2]];

export const ACTS = {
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
      for (const j of PILLARS[i]) s[j] ^= 1; g.audio.play('power'); for (const e of g.enemies) if (!e.dead && !e.held && s[SLEEPS[e.id]]) g.world.def.sleep(g, e); if (s.every(Boolean)) { g.setFlag('lights'); await g.ui.say(['四个区都亮了。', '水里的人一个一个闭上了眼睛。']); }
    }])),
  },
  testroom: {
    build(k) { this.pipes = VENTS.map(([x, z]) => k.lamp(x, 0.5, z, '#58b8ff', 5, { dist: 5 })); this.jet = null; this.dark = false; },
    tick(w, dt, t) {
      const j = this.jet; if (j && (j.t -= dt) < 0) this.jet = null; this.pipes.forEach((l, i) => (l.intensity = j?.i === i ? 40 + 20 * Math.random() : this.dark ? 14 : 5)); w.gain(this.dark ? 0.32 : 1); if (!w.g) return;
      if (j && (this.puff = (this.puff ?? 0) - dt) < 0) { this.puff = 0.03; const a = Math.random() * 6.28, r = Math.random() * 1.1; w.g.fx.sprite(new THREE.Vector3(VENTS[j.i][0] + Math.cos(a) * r, 0.1, VENTS[j.i][1] + Math.sin(a) * r), { c: '#d8eeff', s: 0.5, life: 0.9, a: 0.5, grow: 1.8, v: new THREE.Vector3(0, 3.4, 0) }); }
    },
  },
};
