// The living: people who stand in a room and are not fought. Jason with his shotgun, Mei with the ones she got out.
import * as THREE from 'three';
import { character, itemModel } from './models.js';
import { Rig, posePlayer } from './anim.js';
import { poseGunner, poseAct } from './anim2.js';
import { hold, wrap } from './player.js';
import { Grounding } from './fx.js';
import { dress, baseOf, tintOf, sizeOf } from './dress.js';

/** room: [who, {when, by: a spot he stands beside, ahead: metres in front of the door she came through, sit}] */
const STAND = {
  diner: [['jason', { when: (g) => !g.flag('cut_jason'), ahead: 1.7 }]],
  m_dock: [['jason', { when: (g) => !g.flag('cut_dock'), ahead: 2.4, stay: true }]],
  skywalk: [['jason', { when: (g) => !g.flag('cut_skywalk'), ahead: 3 }]],
  hospital: [['jason', { when: (g) => !g.flag('liftPower'), by: 'jason', stay: true, sit: (g) => !g.flag('gaveDose') }], ['mei', { when: (g) => g.flag('aired') && !g.flag('liftPower'), by: 'jason', side: 1.2, stay: true }]],
};
export class Actor {
  constructor(g, who, x, z, yaw, o = {}) {
    Object.assign(this, { g, who, o, yaw, t: 0, kick: 0, aim: null }); this.rig = new Rig(dress(who, character(baseOf(who), tintOf(who)))); this.pos = new THREE.Vector3(x, g.world.floorY(x, z), z); this.rig.root.scale.setScalar(sizeOf(who)); this.arm = who === 'jason' ? 'shotgun' : null; if (this.arm) hold(this.rig.b.handR, (this.piece = itemModel(this.arm)), this.arm);
    this.col = { x, z, hw: 0.16, hd: 0.16, h: 1.2, c: 1, s: 0 }; this.ground = new Grounding(this.rig, ['footL', 'footR', 'hips', 'chest'], 0.27); g.world.scene.add(this.rig.root); g.world.cols.splice(Math.max(0, g.world.cols.length - 4), 0, this.col); for (let i = 0; i < 8; i++) this.step(0.05);
  }
  /** One round at whatever `aim` is. */
  fire() { const g = this.g; this.kick = 1.4; this.rig.root.updateMatrixWorld(true); g.audio.shot('shotgun'); g.fx.flash(this.piece.localToWorld(new THREE.Vector3(...this.piece.userData.muzzle))); if (this.aim && !this.aim.dead) this.aim.hurt(45, { zone: 'body', dir: { x: Math.sin(this.yaw), z: Math.cos(this.yaw) }, weapon: 'shotgun', poise: 40, dist: 4 }); }
  /** With nobody to talk to he keeps the room: one shell every few seconds at whatever walks. */
  watch(dt) {
    const g = this.g; if (this.who !== 'jason' || g.fight || g.lock || g.ui.busy || g.state !== 'play') return; if (this.aim?.dead) this.aim = null; this.wait = Math.max(0, (this.wait ?? 1) - dt);
    if (!this.aim) { let d = 7; for (const e of g.enemies) { const q = Math.hypot(e.pos.x - this.pos.x, e.pos.z - this.pos.z); if (!e.dead && e.awake && q < d && g.world.sees(this.pos, e.pos)) { d = q; this.aim = e; } } if (this.aim) this.wait = Math.max(this.wait, 1.1); return; }
    if (this.wait > 0) return; const P = g.player.pos, a = Math.atan2(P.x - this.pos.x, P.z - this.pos.z), d = Math.hypot(P.x - this.pos.x, P.z - this.pos.z), D = Math.hypot(this.aim.pos.x - this.pos.x, this.aim.pos.z - this.pos.z);
    if (!g.world.sees(this.pos, this.aim.pos)) { this.aim = null; return; } if (d < D && Math.abs(wrap(a - this.yaw)) < 0.35) return; if (Math.abs(wrap(Math.atan2(this.aim.pos.x - this.pos.x, this.aim.pos.z - this.pos.z) - this.yaw)) < 0.15) { this.wait = 3.2; this.fire(); }
  }
  step(dt) {
    this.watch(dt); this.t += dt; this.kick *= Math.exp(-dt * 8); const to = this.aim ?? this.g.player, a = Math.atan2(to.pos.x - this.pos.x, to.pos.z - this.pos.z), off = wrap(a - this.yaw); if (this.aim ? true : Math.abs(off) > 1.0) this.yaw = wrap(this.yaw + Math.max(-dt * 3, Math.min(dt * 3, off))); const R = this.rig, look = Math.max(-0.9, Math.min(0.9, off)); R.root.position.copy(this.pos); R.root.rotation.y = this.yaw;
    if (this.o.sit?.(this.g) && !this.aim) poseAct(R, dt, { act: 'kneel', u: 0.5, v: 0, w: 0, speed: 0 }); else if (this.arm) poseGunner(R, dt, { speed: 0, aim: !!this.aim && !this.aim.dead, load: null, recoil: this.kick, weapon: this.arm, look }); else posePlayer(R, dt, { move: null, speed: 0, turn: 0, slash: 0, hurt: 0, reload: 0, pitch: 0, recoil: 0, shot: 9, danger: 0, look }); this.ground.update(this.pos.y);
  }
}
/** Puts everyone where the story has them when a room is entered. */
export function people(g, id, pos, yaw) {
  g.actors = []; for (const [who, o] of STAND[id] ?? []) { if (!o.when(g)) continue; const s = o.by && g.world.def.spots.find((q) => q.id === o.by)?.at; let x, z; if (s) { const p = g.world.nearest(s[0] + (o.side ?? 0), s[1]); [x, z] = p; } else [x, z] = g.world.nearest(pos[0] + Math.sin(yaw) * o.ahead, pos[1] + Math.cos(yaw) * o.ahead); if (Math.hypot(x - pos[0], z - pos[1]) < 0.9) continue; g.actors.push(new Actor(g, who, x, z, Math.atan2(pos[0] - x, pos[1] - z), o)); }
  if (g.actors.length) g.world.buildNav();
}
/** After a scene whoever has said goodbye is gone when the picture comes back. */
export async function dismiss(g) {
  const out = (g.actors ?? []).filter((a) => !a.o.stay && a.o.when && !a.o.when(g)); if (!out.length) return; g.lock++; try { await g.ui.fadeTo(1, 320); for (const a of out) { a.rig.root.removeFromParent(); a.ground.dispose?.(); g.world.cols.splice(g.world.cols.indexOf(a.col), 1); } g.actors = g.actors.filter((a) => !out.includes(a)); g.world.buildNav(); await g.wait(0.3); await g.ui.fadeTo(0, 380); } finally { g.lock--; }
}
