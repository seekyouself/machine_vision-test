import * as THREE from 'three';
import { character, itemModel } from './models.js';
import { Rig, posePlayer, HOLD } from './anim.js';
import { Grounding } from './fx.js';
import { PLAYER, WEAPONS, ENEMIES, condition } from './data.js';
export const wrap = (a) => Math.atan2(Math.sin(a), Math.cos(a));
const dirOf = (y) => ({ x: Math.sin(y), z: Math.cos(y) });

/** Lays a weapon's grip into the right palm: barrel along the forearm, sights on the thumb side. */
export function hold(hand, m, id) { const W = HOLD[id] ?? HOLD.handgun; m.quaternion.copy(W.q); m.position.copy(W.p); hand.add(m); }

export class Player {
  constructor(g) {
    this.g = g; this.rig = new Rig(character('player')); this.ground = new Grounding(this.rig, ['footL', 'footR', 'hips', 'chest'], 0.27); this.pos = new THREE.Vector3(); this.yaw = 0; this.weapons = {}; this.reset();
  }
  reset() { this.aimT = this.cool = this.reload = this.slash = this.hurtT = this.inv = this.pick = this.quick = this.recoil = this.deadT = this.shove = 0; this.shot = 9; this.pitch = 0; this.grab = null; this.stepD = 0; this.speed = 0; this.move = null; this.turnV = 0; this.lock = null; }
  get hp() { return this.g.s.hp; } set hp(v) { this.g.s.hp = v; }
  place(x, z, yaw) { this.pos.set(x, this.g.world.floorY(x, z), z); this.yaw = yaw; this.rig.root.position.copy(this.pos); this.rig.root.rotation.y = yaw; }
  /** Put the equipped weapon in the right hand. */
  equipModel() {
    this.held?.removeFromParent(); const it = this.g.equipped(); if (!it) { this.held = null; return; }
    const as = WEAPONS[it.id].as ?? it.id, m = (this.weapons[it.id] ??= itemModel(as)); hold(this.rig.b.handR, m, as); this.held = m;
  }
  damage(n, src = {}) {
    if (this.deadT || this.inv > 0 && !src.dot) return false;
    if (this.g.cheat.god) { n = 0; src = { ...src, poison: false }; this.g.s.poison = false; }
    this.hp = Math.max(0, this.hp - n); this.g.hurtFx = Math.min(1, this.g.hurtFx + n / 25);
    if (!src.dot) { this.hurtT = src.light ? 0.25 : 0.5; this.reload = 0; this.g.audio.play('hurt'); this.g.shake(0.2); if (!src.grab) this.inv = src.boss ? 1.7 : 1.35; }
    if (src.poison) this.g.s.poison = true;
    if (this.hp <= 0) this.die();
    return true;
  }
  die() { if (this.deadT) return; if (this.g.world.def.onDown?.(this.g)) { this.hp = 1; return; } this.deadT = 0.001; this.grab?.release?.(true); this.grab = null; this.g.audio.play('die'); this.g.gameOver(); }

  update(dt, input) {
    const g = this.g, w = g.world, it = g.equipped(), W = it && WEAPONS[it.id], cond = condition(this.hp);
    this.cool -= dt; this.inv -= dt; this.shove = Math.max(0, this.shove - dt); this.shot += dt; this.recoil *= Math.exp(-dt * 9); this.hurtT = Math.max(0, this.hurtT - dt); this.move = null; let speed = 0, turn = 0, aim = false;
    if (this.deadT) { this.deadT += dt; return this.pose(dt, {}); }
    if (g.s.poison) { this.poisonT = (this.poisonT ?? 0) + dt; if (this.poisonT > 1.6) { this.poisonT = 0; if (this.hp > 1) this.damage(1, { dot: true }); } }
    if (this.pick) { this.pick += dt * (this.pickLow ? 1.5 : 1.25); if (this.pick >= 1) this.pick = 0; return this.pose(dt, { pickup: this.pick || 0.999, low: this.pickLow }); }
    if (this.grab) { if (g.count('flash') && this.grab.t > 0.3) { g.useFlash(); g.ui.hint('强光弹替你挡了一下'); return this.pose(dt, { shove: 0.2 }); } if (input.queue.size) this.grab.struggle(input.queue.size); return this.pose(dt, { grabbed: true }); }
    if (this.shove > 0) return this.pose(dt, { shove: 1 - this.shove / 0.5 });
    if (this.hurtT > 0) return this.pose(dt, { hurt: Math.min(1, this.hurtT * 3) });
    if (this.quick > 0) { const s = Math.min(dt, this.quick); this.quick -= s; this.yaw = wrap(this.yaw + (Math.PI * s) / 0.32); return this.pose(dt, { turn: 1 }); }

    const L = input.held('left') ? 1 : 0, R = input.held('right') ? 1 : 0; turn = L - R;
    if (this.slash > 0) {                                                       // knife swing in progress
      const p = this.slash; this.slash += dt / W.rate; if (p * W.rate < W.hitAt && this.slash * W.rate >= W.hitAt) this.stab(W); if (this.slash >= 1) this.slash = 0; aim = true;
    } else if ((input.held('aim') || this.reload > 0) && W) {
      aim = true;
      if (this.aimT === 0) { this.lock = this.target(); }
      this.aimT += dt;
      if (this.lock && this.aimT < 0.4 && !turn) { const e = this.lock.pos, d = wrap(Math.atan2(e.x - this.pos.x, e.z - this.pos.z) - this.yaw); this.yaw += d * (1 - Math.exp(-dt * 16)); }
      this.yaw += turn * PLAYER.turn * 0.55 * dt;
      const near = this.lock && !this.lock.dead && this.lock.isLow() && Math.hypot(this.lock.pos.x - this.pos.x, this.lock.pos.z - this.pos.z) < 4;
      this.pitch = input.held('up') ? 1 : input.held('down') ? -1 : near ? -1 : 0;
      if (this.reload > 0) { this.reload -= dt / W.reload; if (this.reload <= 0) { this.reload = 0; g.finishReload(it); } }
      else if (input.pressed('reload')) this.startReload(it, W);
      else if ((input.pressed('act') || (W.auto && input.held('act'))) && this.cool <= 0 && this.aimT > 0.18) W.melee ? this.swing(W) : this.fire(it, W);
      if (this.reload > 0 && !input.held('aim') && false) aim = false;
    } else {
      this.aimT = 0; this.pitch = 0;
      if (input.pressed('quick') || (input.held('down') && input.pressed('run'))) { this.quick = 0.32; return; }
      if (input.pressed('reload') && W && !W.melee) this.startReload(it, W);
      const slow = [1, 0.86, 0.68][cond.k === 0 ? 0 : cond.k === 1 ? 2 : 1], run = input.held('run');
      if (input.held('up')) { this.move = run ? 'run' : 'walk'; speed = (run ? PLAYER.run : PLAYER.walk) * slow; } else if (input.held('down')) { this.move = 'back'; speed = -PLAYER.back * slow; }
      this.yaw = wrap(this.yaw + turn * PLAYER.turn * (this.move === 'run' ? 0.82 : 1) * dt);
      const d = dirOf(this.yaw), ox = this.pos.x, oz = this.pos.z;
      if (speed) {
        this.pos.x += d.x * speed * dt; this.pos.z += d.z * speed * dt; this.collide();
        const moved = Math.hypot(this.pos.x - ox, this.pos.z - oz); this.stepD += moved; speed = Math.sign(speed) * Math.max(moved / dt, Math.abs(speed) * 0.35);
        const foot = Math.floor(this.rig.phase * 2 - 0.14); if (foot !== this.footWas && this.stepD > 0.25) { this.footWas = foot; this.stepD = 0; g.audio.step(w.def.surface, this.move === 'run'); }
      }
      if (input.pressed('act')) g.interact(); else if (input.pressed('flash') && !g.useFlash()) g.ui.hint('没有强光弹');
    }
    this.collide(); this.turnV = turn; this.speed = Math.abs(speed);
    this.pose(dt, { aim, move: this.move, speed: Math.abs(speed), turn: this.move ? 0 : turn, slash: this.slash, reload: this.reload });
  }
  collide() {
    const g = this.g; for (const e of g.enemies) { if (e.dead || e.mode === 'down' || e.air || e.def.pool || this.inv > 0) continue; const dx = this.pos.x - e.pos.x, dz = this.pos.z - e.pos.z, d = Math.hypot(dx, dz) || 1e-4, m = PLAYER.radius + e.def.radius; if (d < m) { const y = e.def.boss ? 0.12 : e.mode === 'stagger' || e.mode === 'recover' ? 0.9 : 0.6, k = (m - d) / d; e.pos.x -= dx * k * y; e.pos.z -= dz * k * y; g.world.resolve(e.pos, e.def.radius * 0.92); this.pos.x += dx * k * (1 - y); this.pos.z += dz * k * (1 - y); } }   // shouldering past shoves them aside; just after a blow nothing holds you
    g.world.resolve(this.pos, PLAYER.radius); const y = g.world.floorY(this.pos.x, this.pos.z); this.pos.y += (y - this.pos.y) * 0.35;
  }
  /** The head turns to whatever matters nearby: something alive first, then something to pick up. */
  glance() {
    let best = 0, bd = 1e9; const see = (x, z, far, w) => { const dx = x - this.pos.x, dz = z - this.pos.z, d = Math.hypot(dx, dz) * w; if (d > far * w || d < 0.25 || d > bd) return; const a = wrap(Math.atan2(dx, dz) - this.yaw); if (Math.abs(a) > 1.75) return; bd = d; best = Math.max(-1.05, Math.min(1.05, a)); };
    for (const e of this.g.enemies ?? []) if (!e.dead && !e.under) see(e.pos.x, e.pos.z, 6, 0.35);
    for (const o of Object.values(this.g.world.items ?? {})) if (o?.isObject3D) see(o.position.x, o.position.z, 2.4, 1);
    return best;
  }
  pose(dt, st) {
    const c = condition(this.hp); st = { look: this.glance(), ...st }; this.rig.root.position.copy(this.pos); this.rig.root.rotation.y = this.yaw;
    posePlayer(this.rig, dt, { move: null, speed: 0, turn: 0, slash: 0, hurt: 0, reload: 0, ...st, pitch: this.pitch, recoil: this.recoil, shot: this.shot, weapon: ((w) => WEAPONS[w]?.as ?? w)(this.g.equipped()?.id) ?? null, dead: this.deadT, danger: c.k }); const U = this.held?.userData; if (U?.load) U.load.visible = (this.g.equipped()?.mag ?? 1) > 0; if (U?.pump) U.pump.position.z = (U.pumpZ ??= U.pump.position.z) - this.rig.pump * U.stroke; this.ground.update(this.g.world.floorY(this.pos.x, this.pos.z));
  }
  target() { let best = null, bd = 9; const near = (q) => this.g.enemies.some((e) => e.awake && !e.dead && !e.under && Math.hypot(e.pos.x - q.pos[0], e.pos.z - q.pos[1]) < 1.9), bait = Object.values(this.g.world.props ?? {}).filter((q) => near(q) && Math.hypot(q.pos[0] - this.pos.x, q.pos[1] - this.pos.z) > 2.6).map((q) => ({ pos: { x: q.pos[0], z: q.pos[1] }, isLow: () => false, prize: 3 })); for (const e of [...this.g.enemies, ...bait]) { if (e.dead || e.under) continue; const d = Math.hypot(e.pos.x - this.pos.x, e.pos.z - this.pos.z) - (e.prize ?? 0), a = Math.abs(wrap(Math.atan2(e.pos.x - this.pos.x, e.pos.z - this.pos.z) - this.yaw)), s = d + a * 1.1; if (s < bd && this.g.world.sees(this.pos, e.pos)) { bd = s; best = e; } } return best; }
  startReload(it, W) { if (W.melee || this.reload || it.mag >= W.mag) return; if (!this.g.count(W.ammo)) { this.g.audio.play('empty'); return this.g.ui.hint('没有备用弹药了'); } this.reload = 1; this.g.audio.play('reload'); }
  muzzle() { const m = this.held?.userData.muzzle ?? [0, 0, 0.2]; return this.held ? this.held.localToWorld(new THREE.Vector3(...m)) : this.pos.clone().setY(1.3); }
  /** Can a shot at this pitch and distance connect, and where? */
  zone(e, dist, pitch) {
    if (e.def.pool) return pitch < 0 ? (dist < 3.4 ? 'body' : null) : pitch > 0 ? (dist < 3.6 ? 'head' : null) : 'body';
    if (e.isLow()) return pitch < 0 && dist < 3.8 ? 'body' : null;
    if (e.def.short) return pitch <= 0 && (pitch === 0 || dist < 3.6) ? 'body' : null;
    if (pitch > 0) return dist < (e.def.boss ? 3.4 : 2.6) ? 'head' : null;
    return pitch < 0 ? (dist < 3.4 ? 'legs' : null) : 'body';
  }
  fire(it, W) {
    const g = this.g;
    if (this.g.cheat.ammo && it.mag <= 0) it.mag = W.mag;
    if (it.mag <= 0) { if (g.count(W.ammo)) return this.startReload(it, W); g.audio.play('empty'); this.cool = 0.25; return g.ui.hint('没有弹药'); }
    if (!this.g.cheat.ammo) it.mag--; this.cool = W.rate; this.recoil = W.recoil; this.shot = 0; g.audio.shot(it.id === 'smg' ? 'handgun' : W.silent ? 'knife' : it.id); this.rig.root.updateMatrixWorld(true); const mz = this.muzzle(); if (!W.silent) g.fx.flash(mz); g.shake(W.recoil * 0.17); g.noise(this.pos, W.noise); g.s.shots++;
    const sum = new Map(), pellets = W.pellets ?? 1;
    for (let i = 0; i < pellets; i++) {
      const a = this.yaw + (W.spread ? (i / (pellets - 1) - 0.5) * 2 * W.spread + (Math.random() - 0.5) * 0.05 : (Math.random() - 0.5) * 0.02), d = dirOf(a), wall = g.world.ray(this.pos.x, this.pos.z, d.x, d.z, this.pitch < 0 ? 0.7 : 1.25), hits = [];
      for (const e of g.enemies) { if (e.dead || e.under) continue; const x = e.pos.x - this.pos.x, z = e.pos.z - this.pos.z, t = x * d.x + z * d.z, p = Math.abs(x * d.z - z * d.x); if (t < 0 || t > W.range || t > wall + 0.2 || p > e.def.radius + (W.spread ? 0.04 : 0.13)) continue; const zn = this.zone(e, t, this.pitch); if (zn) hits.push([t, e, zn, d]); }
      hits.sort((p, q) => p[0] - q[0]);
      const bang = Object.values(g.world.props ?? {}).map((q) => { const x = q.pos[0] - this.pos.x, z = q.pos[1] - this.pos.z; return [x * d.x + z * d.z, Math.abs(x * d.z - z * d.x), q]; }).filter(([t, p, q]) => t > 0 && t < W.range && t < wall + 0.4 && p < q.r + 0.10 && (this.pitch < 0 ? t < 3.6 : this.pitch === 0) && (!hits.length || W.pierce || t < hits[0][0])).sort((p, q) => p[0] - q[0])[0];
      if (bang) { g.explode(bang[2].id); if (!W.pierce) continue; }
      if (!hits.length && this.pitch === 0 && wall < W.range) g.fx.spark(new THREE.Vector3(this.pos.x + d.x * wall, this.pos.y + 1.35 + (Math.random() - 0.5) * 0.2, this.pos.z + d.z * wall));
      for (const [t, e, zn] of W.pierce ? hits : hits.slice(0, 1)) { const s = sum.get(e) ?? { n: 0, dmg: 0, zn, t, d }; s.n++; s.dmg += W.dmg * (W.falloff && t > W.falloff ? Math.max(0.35, 1 - (t - W.falloff) * 0.14) : 1); sum.set(e, s); }
    }
    if (W.silent && sum.size && Math.random() < 0.5) { const c = [...sum.keys()][0]; g.setTimer(0.8, () => { if (!g.put(g.s.inv, 'spears', 1, 0, true)) g.ui.hint('鱼叉还能用，收回来了'); }); if (c.def.boss) c.stagAcc += 20; }
    for (const [e, s] of sum) { const head = s.zn === 'head'; e.hurt(s.dmg * (head ? (it.id === 'shotgun' ? 2.4 : 2.0) : s.zn === 'legs' ? 0.85 : 1) * (0.88 + Math.random() * 0.24), { zone: s.zn, dir: s.d, weapon: it.id, poise: W.poise * s.n, dist: s.t }); g.s.hits++; }
  }
  swing(W) { this.slash = 0.001; this.cool = W.rate; this.g.audio.shot('knife'); }
  stab(W) { for (const e of this.g.enemies) { if (e.dead) continue; const dx = e.pos.x - this.pos.x, dz = e.pos.z - this.pos.z, d = Math.hypot(dx, dz); if (d < W.range + e.def.radius * 0.5 && Math.abs(wrap(Math.atan2(dx, dz) - this.yaw)) < W.arc && (e.isLow() ? this.pitch < 0 : true)) { const behind = e.def.gun && !['aim', 'stock'].includes(e.mode) && Math.abs(wrap(e.yaw - this.yaw)) < 1.0; if (behind) this.g.freeze = 0.12; e.hurt(behind ? 130 : W.dmg * (0.85 + Math.random() * 0.3), { zone: 'body', dir: dirOf(this.yaw), weapon: 'knife', poise: 13, dist: d }); break; } } }
}
