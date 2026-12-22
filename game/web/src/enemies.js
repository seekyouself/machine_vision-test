import * as THREE from 'three';
import { character } from './models.js';
import { Rig, poseEnemy } from './anim.js';
import { ENEMIES, PLAYER } from './data.js';
import { wrap } from './player.js';
const VOICE = { shambler: 'groan', worker: 'groan', runner: 'scream', bloater: 'gurgle', crawler: 'groan', dog: 'growl', brute: 'roar' };

export class Enemy {
  constructor(g, spec, saved) {
    this.g = g; this.id = spec.id; this.spec = spec; this.setKind(saved?.kind ?? spec.kind); this.pos = new THREE.Vector3(saved?.x ?? spec.pos[0], 0, saved?.z ?? spec.pos[1]); this.yaw = saved?.yaw ?? spec.yaw ?? 0; this.hp = saved?.hp ?? spec.hp ?? this.def.hp;
    this.dead = !!saved?.dead; this.mode = this.dead ? 'dead' : saved?.awake ? 'chase' : spec.mode ?? 'idle'; this.awake = !!saved?.awake; this.t = this.dead ? 1 : Math.random() * 3; this.dir = saved?.dir ?? 1; this.speed = 0; this.cool = 0.6; this.stagAcc = 0; this.pathT = 0; this.voiceT = 1 + Math.random() * 5; this.chargeT = 4; this.leapT = 1.5;
    this.pos.y = g.world.floorY(this.pos.x, this.pos.z); g.world.scene.add(this.rig.root); for (let i = 0; i < (this.dead ? 40 : 6); i++) this.pose(0.05);
    if (this.dead) g.fx.pool(this.pos.x, this.pos.y, this.pos.z, 1.1 + this.def.radius, '#2a0302', false);
  }
  setKind(k) { this.rig?.root.removeFromParent(); this.kind = k; this.def = ENEMIES[k]; this.rig = new Rig(character(k)); }
  isLow() { return !!this.def.low || this.mode === 'down'; }
  save() { return { kind: this.kind, x: this.pos.x, z: this.pos.z, yaw: this.yaw, hp: this.hp, dead: this.dead, dir: this.dir, awake: this.awake }; }
  set(m) { this.mode = m; this.t = 0; this.did = false; }
  wake() { if (this.dead || this.awake) return; this.awake = true; this.g.audio.play(VOICE[this.kind]); if (['idle', 'eat', 'wander'].includes(this.mode)) this.set('chase'); }
  hurt(n, h) {
    if (this.dead) return; const g = this.g; this.hp -= n; const y = this.isLow() ? 0.25 : this.def.short ? 0.5 : h.zone === 'head' ? 1.6 : h.zone === 'legs' ? 0.6 : 1.25, at = new THREE.Vector3(this.pos.x - h.dir.x * 0.15, this.pos.y + y, this.pos.z - h.dir.z * 0.15);
    g.fx.blood(at, h.dir, h.weapon === 'handgun' || h.weapon === 'knife' ? 9 : 18, this.def.gas ? '#5a5a14' : '#4a0503'); g.audio.play('hit'); this.wake(); this.awake = true;
    if (Math.random() < 0.6) g.fx.pool(this.pos.x + h.dir.x * 0.4 + (Math.random() - 0.5) * 0.4, this.pos.y, this.pos.z + h.dir.z * 0.4, 0.25 + Math.random() * 0.25, '#2a0302', false);
    const f = { x: Math.sin(this.yaw), z: Math.cos(this.yaw) }; const front = f.x * h.dir.x + f.z * h.dir.z < 0; this.dir = front ? -1 : 1;
    if (this.hp <= 0) return this.kill(h, front);
    if (this.mode === 'grab') return;
    if (this.def.legs && h.zone === 'legs' && this.mode !== 'down' && Math.random() < 0.10 + n / 260) return this.crawl();
    this.stagAcc += h.poise;
    if (this.stagAcc >= this.def.poise && this.mode !== 'down') { this.stagAcc = 0; g.audio.play(VOICE[this.kind]); if (Math.random() < this.def.knock + (h.weapon === 'shotgun' ? 0.35 : 0) && this.def.knock) { this.set('down'); g.audio.play('fall'); } else { this.set('stagger'); const k = 0.10; this.pos.x += h.dir.x * k; this.pos.z += h.dir.z * k; } this.air = false; }
  }
  /** Shot-off legs turn a walker into a crawler with whatever health it has left. */
  crawl() { this.g.audio.play('burst'); this.g.audio.play('fall'); this.g.fx.blood(this.pos.clone().setY(this.pos.y + 0.6), { x: 0, z: 0 }, 22); this.setKind('crawler'); this.hp = Math.min(this.hp, 45); this.g.world.scene.add(this.rig.root); this.g.fx.pool(this.pos.x, this.pos.y, this.pos.z, 1.0); this.set('stagger'); }
  kill(h, front) {
    const g = this.g; this.dead = true; this.set('dead'); this.dir = front ? -1 : 1; this.hp = 0; g.s.kills++; g.audio.play('fall'); this.air = false;
    if (h?.zone === 'head' && (h.weapon === 'shotgun' || h.weapon === 'magnum')) { this.rig.b.head.scale.setScalar(0.001); g.audio.play('burst'); g.fx.blood(this.pos.clone().setY(this.pos.y + 1.6), h.dir, 34); }
    g.fx.pool(this.pos.x, this.pos.y, this.pos.z, 1.1 + this.def.radius);
    if (this.def.gas) { g.audio.play('burst'); g.fx.gas(this.pos, 1.8); g.fx.blood(this.pos.clone().setY(1), { x: 0, z: 0 }, 30, '#5a5a14'); g.hazards.push({ x: this.pos.x, z: this.pos.z, r: 1.5, t: 4, dps: 4, poison: true }); }
    g.world.def.onKill?.(g, this);
  }
  struggle(n) { this.esc = (this.esc ?? 0) + n * 0.085; }
  release(silent) { const p = this.g.player; if (p.grab === this) p.grab = null; if (silent) { this.set('eat'); return; } p.inv = 1.4; this.dir = -1; this.set('stagger'); this.cool = 1.5; const d = Math.atan2(this.pos.x - p.pos.x, this.pos.z - p.pos.z); this.pos.x += Math.sin(d) * 0.35; this.pos.z += Math.cos(d) * 0.35; }

  update(dt) {
    const g = this.g, D = this.def, p = g.player, dx = p.pos.x - this.pos.x, dz = p.pos.z - this.pos.z, dist = Math.hypot(dx, dz), ang = Math.atan2(dx, dz), off = wrap(ang - this.yaw);
    this.t += dt; this.cool -= dt; this.pathT -= dt; this.chargeT -= dt; this.leapT -= dt; this.stagAcc = Math.max(0, this.stagAcc - dt * D.poise * 0.25); let sp = 0;
    if (this.dead) { if (this.t < 2.5) this.pose(dt); return; }
    const alive = !p.deadT, visible = dist < D.sight && g.world.sees(this.pos, p.pos), turnTo = (a, k = 1) => { const d = wrap(a - this.yaw), m = D.turn * k * dt; this.yaw += Math.max(-m, Math.min(m, d)); };
    if ((this.voiceT -= dt) < 0) { this.voiceT = 3 + Math.random() * 6; if (dist < 9) g.audio.play(this.kind === 'dog' ? 'growl' : this.kind === 'brute' ? 'gurgle' : this.kind === 'runner' ? 'groan' : VOICE[this.kind]); }
    if (!this.awake && alive && ((visible && (Math.abs(off) < 1.5 || dist < 2) && (this.mode !== 'eat' || dist < 4)) || (dist < 4 && p.move === 'run'))) this.wake();
    switch (this.mode) {
      case 'idle': if (this.t > 3) { this.t = 0; if (Math.random() < 0.5) { this.wanderYaw = Math.random() * 6.28; this.set('wander'); } } break;
      case 'wander': turnTo(this.wanderYaw, 0.5); sp = D.wander; if (this.t > 2.4 || g.world.ray(this.pos.x, this.pos.z, Math.sin(this.yaw), Math.cos(this.yaw), 0.3) < 0.7) this.set('idle'); break;
      case 'eat': break;
      case 'chase': {
        if (!alive) { this.set('idle'); this.awake = false; break; }
        if (this.pathT <= 0) { this.pathT = 0.35 + Math.random() * 0.15; this.way = g.world.route(this.pos, p.pos); }
        const w = this.way; let a = w ? Math.atan2(w.x - this.pos.x, w.z - this.pos.z) : ang; if (dist < 1.4) a = ang;
        turnTo(a); const face = Math.abs(wrap(a - this.yaw)); sp = w ? D.speed * Math.max(0.15, 1 - face * 0.55) : 0; if (dist < D.reach * 0.8) sp = 0;
        const los = visible || (dist < 2 && g.world.sees(this.pos, p.pos, 0.9));
        if (this.cool <= 0 && los && Math.abs(off) < 0.6) {
          if (D.grab && dist < D.reach) { if (p.inv <= 0 && !p.grab && !p.pick) { this.set('grab'); p.grab = this; this.esc = 0; this.bites = 0; p.reload = 0; p.slash = 0; g.audio.play('grab'); g.ui.struggle(true); } }
          else if (D.swipe && dist < D.reach) { this.set('swipe'); if (D.boss) g.audio.play('growl'); }
          else if (D.vomit && dist < D.vomit && dist > 1.6) { this.set('vomit'); g.audio.play('gurgle'); }
          else if (D.leap && this.leapT <= 0 && dist > D.leap[0] && dist < D.leap[1] && Math.abs(off) < 0.25) { this.set('ready'); }
          else if (D.charge && this.chargeT <= 0 && dist > 2.6) { this.set('charge'); g.audio.play('roar'); }
        }
        break;
      }
      case 'grab': {
        if (p.grab !== this) { this.set('stagger'); break; }
        const f = p.pos; turnTo(ang, 4); this.pos.x += (f.x - Math.sin(ang) * 0.46 - this.pos.x) * 0.2; this.pos.z += (f.z - Math.cos(ang) * 0.46 - this.pos.z) * 0.2; p.yaw += wrap(Math.atan2(-dx, -dz) - p.yaw) * 0.2;
        this.esc = Math.max(0, this.esc - dt * 0.06); if (this.t > 0.55 * (this.bites + 1)) { this.bites++; g.audio.play('bite'); g.fx.blood(p.pos.clone().setY(p.pos.y + 1.4), { x: 0, z: 0 }, 6); p.damage(D.bite, { dot: true, grab: true }); g.shake(0.15); }
        if (!p.deadT && (this.esc >= 1 || this.bites >= 5)) { g.ui.struggle(false); g.audio.play('hit'); this.release(); } break;
      }
      case 'swipe': { const u = this.t / D.swipeTime; if (u < 0.45) turnTo(ang, 1.2); if (!this.did && u > 0.52) { this.did = true; g.audio.shot('knife'); if (dist < D.reach + 0.25 && Math.abs(off) < 0.95) { p.damage(D.swipe) && g.audio.play('bite'); if (D.boss) { p.pos.x += Math.sin(this.yaw) * 0.5; p.pos.z += Math.cos(this.yaw) * 0.5; } } } if (u >= 1) { this.cool = D.cool; this.set('chase'); } break; }
      case 'vomit': if (this.t < 0.5) turnTo(ang); if (!this.did && this.t > 0.62) { this.did = true; g.audio.play('spit'); g.spit(this, p.pos); } if (this.t > 1.25) { this.cool = 3.2; this.set('chase'); } break;
      case 'ready': turnTo(ang); if (this.t > (this.kind === 'dog' ? 0.38 : 0.22)) { this.set('leap'); this.air = true; g.audio.play(this.kind === 'dog' ? 'bark' : 'scream'); this.leapV = Math.min(6.5, (dist + 0.7) / 0.46); } break;
      case 'leap': sp = this.leapV; this.pos.y = g.world.floorY(this.pos.x, this.pos.z) + Math.sin(Math.min(1, this.t / 0.46) * Math.PI) * 0.45; if (!this.did && dist < 0.72) { this.did = true; if (p.damage(D.leapDmg)) g.audio.play('bite'); } if (this.t > 0.46) { this.air = false; this.leapT = 1.5 + Math.random() * 1.6; this.cool = 0.5; this.set('chase'); } break;
      case 'charge': if (this.t < 0.7) turnTo(ang, 1.3); else { turnTo(ang, 0.25); sp = D.charge; if (!this.did && dist < 1.25 && Math.abs(off) < 0.9) { this.did = true; if (p.damage(D.swipe)) { g.audio.play('slam'); p.pos.x += Math.sin(this.yaw) * 0.7; p.pos.z += Math.cos(this.yaw) * 0.7; } } const wall = g.world.ray(this.pos.x, this.pos.z, Math.sin(this.yaw), Math.cos(this.yaw), 0.3); if (wall < 0.6) { g.audio.play('slam'); g.shake(0.35); this.chargeT = 7; this.dir = 1; this.set('stagger'); break; } } if (this.t > 2.1) { this.chargeT = 7; this.set('chase'); } break;
      case 'stagger': if (this.t > (D.boss ? 1.1 : 0.75)) { this.cool = Math.max(this.cool, 0.35); this.set('chase'); } break;
      case 'down': if (this.t > 2.6) { this.cool = 1.0; this.set('rise'); } break;
      case 'rise': if (this.t > 1.0) this.set('chase'); break;
    }
    if (sp) { this.pos.x += Math.sin(this.yaw) * sp * dt; this.pos.z += Math.cos(this.yaw) * sp * dt; }
    if (this.mode !== 'grab') { for (const e of g.enemies) { if (e === this || e.dead) continue; const x = this.pos.x - e.pos.x, z = this.pos.z - e.pos.z, d = Math.hypot(x, z) || 1e-3, m = D.radius + e.def.radius; if (d < m) { this.pos.x += x / d * (m - d) * 0.5; this.pos.z += z / d * (m - d) * 0.5; } } if (!this.air && !this.isLow() && dist < D.radius + PLAYER.radius && dist > 1e-3) { const m = D.radius + PLAYER.radius - dist; this.pos.x -= dx / dist * m * 0.6; this.pos.z -= dz / dist * m * 0.6; } }
    g.world.resolve(this.pos, D.radius * 0.92); if (!this.air) this.pos.y += (g.world.floorY(this.pos.x, this.pos.z) - this.pos.y) * 0.3; this.speed += (sp - this.speed) * Math.min(1, dt * 8); this.pose(dt);
  }
  pose(dt) {
    const m = { wander: 'idle', ready: this.kind === "dog" ? "ready" : "chase", charge: 'chase', rise: 'idle' }[this.mode] ?? this.mode, len = { swipe: this.def.swipeTime, vomit: 1.25, leap: 0.46, stagger: 0.75 }[this.mode] ?? 1;
    this.rig.root.position.copy(this.pos); this.rig.root.rotation.y = this.yaw; poseEnemy(this.rig, dt, { mode: m, speed: this.speed, t: this.mode === 'dead' || this.mode === 'down' ? this.t : this.t / len, dir: this.dir }, this.kind);
  }
}
