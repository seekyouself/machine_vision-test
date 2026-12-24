import * as THREE from 'three';
import { character, itemModel } from './models.js';
import { Rig, poseEnemy } from './anim.js';
import { poseGunner, poseAct } from './anim2.js';
import { ENEMIES, PLAYER, MOVES } from './data.js';
import { wrap, hold as grip } from './player.js';
import { Grounding } from './fx.js';
import { figureOf, lookOf } from './standin.js';
import { dress } from './dress.js';
const V3 = new THREE.Vector3();
const POOL = [-4.2, -1.8, 4.2, 1.4];                                          // where the basin's tenant can swim

// The same clothes in other colours, so that a room full of them is not a room of twins.
const TINT = { shambler: ['#ffffff', '#8fa2b8', '#b98d78', '#8c9a78', '#a59a90'], crawler: ['#ffffff', '#c98f7a', '#9fa9c4'], patient: ['#ffffff', '#c3d0e0'], worker: ['#ffffff', '#c8c0a0'] };
const hash = (t) => { let h = 7; for (const c of String(t)) h = (h * 31 + c.charCodeAt(0)) >>> 0; return h; };

export class Enemy {
  constructor(g, spec, saved) {
    this.g = g; this.id = spec.id; this.spec = { ...spec }; this.broken = !!saved?.broken; this.setKind(saved?.kind ?? spec.kind); this.pos = new THREE.Vector3(saved?.x ?? spec.pos[0], 0, saved?.z ?? spec.pos[1]); this.yaw = saved?.yaw ?? spec.yaw ?? 0; this.hp = saved?.hp ?? spec.hp ?? this.def.hp;
    this.dead = !!saved?.dead; this.mode = this.dead ? 'dead' : saved?.awake ? 'chase' : spec.mode ?? 'idle'; this.awake = !!saved?.awake; this.t = this.dead ? 1 : Math.random() * 3; this.dir = saved?.dir ?? 1; this.speed = 0; this.cool = 0.6; this.stagAcc = 0; this.pathT = 0; this.voiceT = 1 + Math.random() * 5; this.chargeT = 4; this.leapT = 1.5; this.calm = 9; this.kx = this.kz = 0; this.stagLen = 1; this.recLen = 1; this.flinch = 0; this.regen = this.def.regen ?? 0;
    if (this.def.pool) { this.mode = this.dead ? 'dead' : 'under'; this.under = true; this.t = this.dead ? 9 : 0; } if (this.def.blind && !this.dead) this.heard = { x: this.pos.x, z: this.pos.z }; this.pos.y = g.world.floorY(this.pos.x, this.pos.z); g.world.scene.add(this.rig.root); for (let i = 0; i < (this.dead ? 40 : 6); i++) this.pose(0.05);
    if (this.dead) g.fx.pool(this.pos.x, this.pos.y, this.pos.z, 1.1 + this.def.radius, '#2a0302', false);
  }
  setKind(k) { this.rig?.root.removeFromParent(); this.kind = k; this.def = ENEMIES[k]; this.look = lookOf(k); this.shield = null; this.rig = new Rig(dress(k, character(figureOf(k), TINT[k]?.[hash(this.id ?? '') % TINT[k].length]))); this.under = false; if (this.def.pool && this.look !== 'fish') this.rig.root.scale.setScalar(1.5); if (this.def.size) this.rig.root.scale.multiplyScalar(this.def.size); if (this.def.gun) { const m = itemModel(this.def.gun.model); grip(this.rig.b.handR, m, this.def.gun.model); this.piece = m; } if (this.def.shield && !this.broken) this.raise(); this.ground = this.def.pool ? null : new Grounding(this.rig, this.look === 'dog' ? ['hips', 'chest', 'handL', 'handR', 'footL', 'footR'] : this.look === 'crawler' ? ['chest', 'hips', 'handL', 'handR'] : ['footL', 'footR', 'hips', 'chest'], (this.look === 'dog' ? 0.26 : 0.30) * Math.max(1, this.rig.h)); }
  /** The riot shield: a scratched clear sheet on the left arm. */
  raise() { const m = new THREE.Mesh(new THREE.BoxGeometry(0.52, 0.92, 0.025), new THREE.MeshStandardMaterial({ color: '#5f7078', transparent: true, opacity: 0.62, roughness: 0.35, metalness: 0.2 })), s = new THREE.Mesh(new THREE.BoxGeometry(0.4, 0.09, 0.03), new THREE.MeshStandardMaterial({ color: '#cfd4d0', roughness: 0.7 })); s.position.set(0, 0.2, 0.004); m.add(s); m.castShadow = true; m.position.set(0.06, -0.08, 0.42); this.rig.b.chest.add(m); this.shield = m; }
  /** What a shield or a horse makes of a blow; null when nothing gets through. */
  guard(n, h) {
    const g = this.g; if (this.def.mounted) { const up = g.player.pos.y - this.pos.y > 0.9; if (h.weapon === 'blast') return n; if (up || h.zone !== 'head') { h.poise = 0; h.zone = 'body'; return n * (up ? 0.25 : 0.6); } return n; }
    if (!this.def.shield || this.broken || h.weapon === 'blast' || h.zone === 'legs' || this.mode === 'down' || Math.sin(this.yaw) * h.dir.x + Math.cos(this.yaw) * h.dir.z > -0.25) return n;
    this.wake(); const at = new THREE.Vector3(this.pos.x - h.dir.x * 0.4, this.pos.y + 1.2, this.pos.z - h.dir.z * 0.4); g.fx.spark(at);
    if (h.weapon === 'shotgun' || h.weapon === 'magnum' || g.cheat.kill) { this.broken = true; this.shield?.removeFromParent(); g.audio.play('ice'); this.stagger(1.3); return n * 0.5; } g.audio.play('deny'); return null;
  }
  isLow() { return !!this.def.low || this.mode === 'down'; }
  save() { return { kind: this.kind, x: this.pos.x, z: this.pos.z, yaw: this.yaw, hp: this.hp, dead: this.dead, dir: this.dir, awake: this.awake, broken: this.broken, mode: this.def.pool || this.def.blind ? this.mode : undefined }; }
  set(m) { this.mode = m; this.t = 0; this.did = false; this.hit = false; this.look2 = null; }
  // ---- what every big one keeps to: nothing starts right after the picture changes or outside of it, and nobody is hit in a corner they cannot leave
  /** Is he in the picture? */
  seen() { const c = this.g.world.camera; c.updateMatrixWorld(); const v = V3.set(this.pos.x, this.pos.y + 1, this.pos.z).project(c); return Math.abs(v.x) < 0.98 && Math.abs(v.y) < 1.05 && v.z < 1; }
  fair(dt) { if (!this.def.boss && !this.def.gun) return true; this.hidden = this.seen() ? 0 : (this.hidden ?? 0) + dt; return this.g.world.camAge > 0.6 && (this.hidden === 0 || this.hidden > 5); }
  /** No way past him: every stride from where she stands ends at a wall or at his hands. */
  tight(p) { const w = this.g.world; for (let i = 0; i < 12; i++) { const a = i * Math.PI / 6, q = { x: p.x + Math.sin(a) * 1.1, z: p.z + Math.cos(a) * 1.1 }; if (Math.hypot(q.x - this.pos.x, q.z - this.pos.z) > Math.max(1.25, Math.hypot(p.x - this.pos.x, p.z - this.pos.z) - 0.2) && w.open(q) && w.clear(p, q)) return false; } return true; }
  /** Which of his moves fits the distance; not the same one twice if there is another. */
  choose(dist, off, p) {
    const g = this.g, D = this.def, T = (this.wait ??= {}), l = []; for (const k of D.moves) { if (k === 'sweep') { if (dist < D.reach && Math.abs(off) < 0.6) l.push(k); continue; } const M = MOVES[k]; if ((T[k] ?? 0) > g.t || dist < M.from || dist > M.to || Math.abs(off) > (M.rush ? 0.35 : 0.6) || (M.only && !M.only.includes(g.fight?.id)) || (M.rush && !g.world.clear(this.pos, p.pos)) || (M.hold && g.count('flash') < 0)) continue; l.push(k); }
    const r = l.filter((k) => k !== this.mv), q = r.length ? r : l; return q[Math.random() * q.length | 0];
  }
  wake(at) { if (this.def.blind && !this.dead) { const p = at ?? this.g.player.pos; this.heard = { x: p.x, z: p.z }; if (this.mode === 'listen') this.set('chase'); } if (this.dead || this.awake) return; this.awake = true; this.g.audio.play(this.def.voice); if (['idle', 'eat', 'wander'].includes(this.mode)) this.set('chase'); }
  hurt(n, h) {
    if (this.dead || this.under) return; const g = this.g; n *= (g.world.def.shield?.(g, this) ?? 1) * (this.open > g.fight?.t ? 2 : 1); if (this.def.shield || this.def.mounted) { n = this.guard(n, h); if (n == null) return; } if (g.cheat.kill) n = 1e5; this.hp -= n; this.calm = 0; const y = this.isLow() ? 0.25 : this.def.short ? 0.5 : h.zone === 'head' ? 1.6 : h.zone === 'legs' ? 0.6 : 1.25, at = new THREE.Vector3(this.pos.x - h.dir.x * 0.15, this.pos.y + y, this.pos.z - h.dir.z * 0.15);
    g.fx.blood(at, h.dir, h.weapon === 'handgun' || h.weapon === 'knife' ? 9 : 18, this.def.gas ? '#5a5a14' : '#4a0503'); g.audio.play('hit'); this.wake(); this.awake = true; if (this.def.pool) { this.stagAcc += h.poise; if (this.hp <= 0) this.kill(h, true); else if (this.mode !== 'stun' && this.stagAcc > this.def.poise) { this.stagAcc = 0; g.audio.play('roar'); this.set('sink'); } return; }
    if (Math.random() < 0.6) g.fx.pool(this.pos.x + h.dir.x * 0.4 + (Math.random() - 0.5) * 0.4, this.pos.y, this.pos.z + h.dir.z * 0.4, 0.25 + Math.random() * 0.25, '#2a0302', false);
    this.flinch = 1; const heavy = h.weapon === 'shotgun' || h.weapon === 'magnum' || h.weapon === 'blast', give = this.def.boss ? 0.25 : heavy ? 3.0 : 0.8; this.kx += h.dir.x * give; this.kz += h.dir.z * give; g.freeze = Math.max(g.freeze ?? 0, heavy ? 0.075 : h.weapon === 'knife' ? 0.05 : 0.028);
    const f = { x: Math.sin(this.yaw), z: Math.cos(this.yaw) }; const front = f.x * h.dir.x + f.z * h.dir.z < 0; this.dir = front ? -1 : 1;
    if (this.hp <= 0) return this.kill(h, front);
    if (this.mode === 'grab') return;
    if (this.def.legs && h.zone === 'legs' && this.mode !== 'down' && Math.random() < 0.10 + n / 260) return this.crawl();
    if (this.mode === 'act' && this.mv === 'fist' && this.t < MOVES.fist.wind) { this.hand = (this.hand ?? 0) + (heavy ? 1 : 0.34); g.fx.spark(at.setY(this.pos.y + 2.1)); if (this.hand >= 1) { this.stagAcc = 0; this.wait.fist = g.t + 9; g.audio.play('roar'); g.ui.hint('打中了他举起的手'); return this.stagger(2); } }
    if (this.def.boss && g.t < (this.steady ?? 0)) h.poise *= 0.15; this.stagAcc += h.poise;
    if (this.stagAcc >= this.def.poise && this.mode !== 'down') { this.stagAcc = 0; g.audio.play(this.def.voice); if (Math.random() < this.def.knock + (h.weapon === 'shotgun' ? 0.35 : 0) && this.def.knock) { this.set('down'); g.audio.play('fall'); } else { if (this.def.boss) this.steady = g.t + 6; this.stagger(this.def.boss ? 1.1 : heavy ? 1.5 : 1.05); this.kx += h.dir.x * (this.def.boss ? 0.4 : 1.6); this.kz += h.dir.z * (this.def.boss ? 0.4 : 1.6); } this.air = false; }
  }
  /** Knocked off balance for `len` seconds; it cannot attack the moment it is over. */
  stagger(len, cool = 0.9) { this.stagLen = len; this.air = false; this.set('stagger'); this.cool = Math.max(this.cool, len + cool); }
  /** An attack is spent: hit or miss, it needs time to gather itself, and `back` metres a second away from the prey. */
  recover(len, back = 0, cool = 0.6) { this.recLen = len; this.recBack = back; this.set('recover'); this.cool = Math.max(this.cool, len + cool); }
  /** Only one of a pack goes for the throat at a time. */
  turnToAttack() { if (this.def.boss) return true; const g = this.g; if (g.t < (g.attackT ?? 0) || g.enemies.some((e) => e !== this && !e.dead && !e.def.boss && ['lunge', 'swipe', 'ready', 'leap', 'grab'].includes(e.mode))) return false; g.attackT = g.t + (this.def.pack ? 2.3 : 1.0); return true; }
  /** Shot-off legs turn a walker into a crawler with whatever health it has left. */
  crawl() { this.g.audio.play('burst'); this.g.audio.play('fall'); this.g.fx.blood(this.pos.clone().setY(this.pos.y + 0.6), { x: 0, z: 0 }, 22); this.setKind('crawler'); this.stagLen = 1.2; this.hp = Math.min(this.hp, 45); this.g.world.scene.add(this.rig.root); this.g.fx.pool(this.pos.x, this.pos.y, this.pos.z, 1.0); this.set('stagger'); }
  kill(h, front) {
    const g = this.g, N = this.def.next;
    if (N) { this.setKind(N); this.hp = this.def.hp; g.world.scene.add(this.rig.root); this.stagger(2.4); this.shifts = (this.shifts ?? 0) + 1; return g.world.def.onShift?.(g, this, this.shifts); }
    if (this.def.undying) { if (this.def.last) { this.hp = 1; return; } this.hp = this.def.hp; this.stagger(this.def.kneel); this.look2 = 'kneel'; this.dir = 1; g.audio.play('growl'); g.ui.hint('他跪了下去'); return g.world.def.onKneel?.(g, this); } this.dead = true; this.set('dead'); this.dir = front ? -1 : 1; this.hp = 0; g.s.kills++; g.audio.play('fall'); this.air = false;
    if (h?.zone === 'head' && (h.weapon === 'shotgun' || h.weapon === 'magnum')) { this.rig.b.head.scale.setScalar(0.001); g.audio.play('burst'); g.fx.blood(this.pos.clone().setY(this.pos.y + 1.6), h.dir, 34); }
    g.fx.pool(this.pos.x, this.pos.y, this.pos.z, 1.1 + this.def.radius);
    if (this.def.gas) { g.audio.play('burst'); g.fx.gas(this.pos, 1.8); g.fx.blood(this.pos.clone().setY(1), { x: 0, z: 0 }, 30, '#5a5a14'); g.hazards.push({ x: this.pos.x, z: this.pos.z, r: 1.5, t: 4, dps: 4, poison: true }); }
    g.world.def.onKill?.(g, this);
  }
  struggle(n) { this.esc = (this.esc ?? 0) + n * 0.085; }
  /** Current through the water: it only counts while the thing is in it, and the pool is where it lives. */
  shock(n = 300) { if (this.dead) return; this.under = false; this.g.fx.arc(this.pos); this.g.audio.play('scream'); this.set('stun'); this.hp -= n; this.calm = 0; if (this.hp <= 0) this.kill({ dir: { x: 0, z: 1 } }, true); }
  release(silent) { const p = this.g.player; if (p.grab === this) p.grab = null; if (this.def.boss && !silent) { this.g.ui.struggle(false); this.recover(1.4, 0.9, 1.2); } if (silent) { this.set('eat'); return; } p.inv = 2.4; p.shove = 0.5; this.dir = -1; const g = this.g; g.attackT = g.t + 2.6; g.shake(0.35);
    for (const e of g.enemies) {                                                // the whole press of them is thrown back, so there is a way out of a corner
      if (e.dead || e.def.pool) continue; const x = e.pos.x - p.pos.x, z = e.pos.z - p.pos.z, d = Math.hypot(x, z) || 1; if (e !== this && d > 1.7) continue; const k = e === this ? 6.4 : 4.4; e.kx = x / d * k; e.kz = z / d * k; if (e.def.boss) continue;
      e.dir = -1; if (e === this && !e.def.low && Math.random() < 0.4) { e.set('down'); g.audio.play('fall'); } else e.stagger(e === this ? 2.0 : 1.2, 1.4);
    } }

  update(dt) {
    const g = this.g, D = this.def, p = g.player, dx = p.pos.x - this.pos.x, dz = p.pos.z - this.pos.z, dist = Math.hypot(dx, dz), ang = Math.atan2(dx, dz), off = wrap(ang - this.yaw);
    this.t += dt; this.cool -= dt; this.pathT -= dt; this.chargeT -= dt; this.leapT -= dt; this.flinch *= Math.exp(-dt * 11); this.stagAcc = Math.max(0, this.stagAcc - dt * D.poise * 0.25); let sp = 0;
    if (this.dead) { if (this.t < (this.def.pool ? 6 : 2.5)) this.pose(dt); return; }
    if (this.def.pool) return this.swim(dt, p, dist, ang);
    this.calm += dt; if (this.regen && this.calm > 2.5) { this.hp = Math.min(this.spec.hp ?? D.hp, this.hp + this.regen * dt); } const rage = D.boss && this.hp < (this.spec.hp ?? D.hp) * 0.45; if (rage && !this.raged) { this.raged = true; if (D.rage) { D.rage.spawn?.forEach((id) => g.spawn(id)); g.audio.play(D.blind ? 'scream' : 'roar'); g.shake(0.7); this.stagger(1.1); if (D.blind && dist < 4) p.damage(6); } }
    const fair = this.fair(dt); if (D.boss && g.world.camAge <= dt * 1.5 && ['swipe', 'ready', 'act'].includes(this.mode) && !this.did) this.t = Math.max(0, this.t - 0.4); if (D.gun) return this.shoot(dt, p, dist, ang, off, fair); if (D.blind) this.listen(dt, p, dist);
    const alive = !p.deadT, visible = dist < D.sight && g.world.sees(this.pos, p.pos), turnTo = (a, k = 1) => { const d = wrap(a - this.yaw), m = D.turn * k * dt; this.yaw += Math.max(-m, Math.min(m, d)); };
    if ((this.voiceT -= dt) < 0) { this.voiceT = 3 + Math.random() * 6; if (dist < 9) g.audio.play(D.mutter ?? D.voice); }
    if (!D.blind && !this.awake && alive && ((visible && (Math.abs(off) < 1.5 || dist < 2) && (this.mode !== 'eat' || dist < 4)) || (dist < 4 && p.move === 'run'))) this.wake();
    switch (this.mode) {
      case 'idle': if (this.t > 3) { this.t = 0; if (Math.random() < 0.5) { this.wanderYaw = Math.random() * 6.28; this.set('wander'); } } break;
      case 'wander': turnTo(this.wanderYaw, 0.5); sp = D.wander; if (this.t > 2.4 || g.world.ray(this.pos.x, this.pos.z, Math.sin(this.yaw), Math.cos(this.yaw), 0.3) < 0.7) this.set('idle'); break;
      case 'eat': break;
      case 'chase': {
        if (!alive) { this.set('idle'); this.awake = false; break; }
        if (D.blind && Math.hypot(this.heard.x - this.pos.x, this.heard.z - this.pos.z) < 0.7 && dist > D.reach) { this.set('listen'); break; }
        if (this.pathT <= 0) { this.pathT = 0.35 + Math.random() * 0.15; this.way = g.world.route(this.pos, D.blind ? this.heard : this.lane != null && dist > 3.4 && Math.abs(p.pos.x - this.pos.x) > 2 ? { x: p.pos.x - Math.sign(p.pos.x - this.pos.x) * 2, z: this.lane } : p.pos); }
        if (this.cool > 0 && dist < 0.95 && !D.boss && !D.low) { turnTo(ang); sp = D.pack ? 0 : -0.30; break; }   // gives ground while it cannot bite
        const w = this.way; let a = w ? Math.atan2(w.x - this.pos.x, w.z - this.pos.z) : ang; if (dist < 1.4 && !D.blind) a = ang;
        turnTo(a); const face = Math.abs(wrap(a - this.yaw)); sp = w ? D.speed * (this.speedUp ?? 1) * (rage ? 1.35 : 1) * Math.max(0.15, 1 - face * 0.55) : 0; if (dist < D.reach * 0.8) sp = 0;
        const los = visible || (dist < 2 && g.world.sees(this.pos, p.pos, 0.9));
        if (D.boss && dist < 2 && !this.gave && this.cool <= 0 && !p.grab && this.tight(p.pos)) { this.gave = true; this.away = null; this.recLen = 1.3; this.set('retreat'); break; }
        if (this.cool <= 0 && los && fair && Math.abs(off) < 0.6) {
          if (D.moves && p.inv <= 0.25 && !p.grab) { const k = this.choose(dist, off, p); if (k === 'sweep') { this.set('swipe'); this.mv = k; g.audio.play('growl'); break; } if (k) { this.set('act'); this.mv = k; this.hand = 0; g.audio.play(MOVES[k].voice); if (k === 'fist' && D.undying) g.world.def.onFist?.(g); break; } }
          if (D.grab && dist < D.reach + 0.35) { if (p.inv <= 0 && !p.grab && !p.pick && this.turnToAttack()) { this.set('lunge'); g.audio.play(D.voice); } }
          else if (D.swipe && !D.moves && dist < D.reach && (!D.blind || Math.hypot(this.heard.x - p.pos.x, this.heard.z - p.pos.z) < 1.6) && p.inv <= 0.25 && !p.grab && this.turnToAttack()) { this.set('swipe'); if (D.boss) g.audio.play('growl'); }
          else if (D.vomit && dist < D.vomit && dist > 1.6) { this.set('vomit'); g.audio.play('gurgle'); }
          else if (D.leap && this.leapT <= 0 && dist > D.leap[0] && dist < D.leap[1] && Math.abs(off) < 0.25 && p.inv <= 0.25 && !p.grab && this.turnToAttack()) { this.set('ready'); if (D.pack) g.audio.play('growl', V3.copy(this.pos).project(g.world.camera).x); }
          else if (D.charge && this.chargeT <= 0 && dist > 2.6) { this.set('charge'); g.audio.play('roar'); if (D.undying) g.world.def.onFist?.(g); }
        }
        break;
      }
      case 'listen': if (this.t > (rage ? 1.0 : 2.2)) { const b = g.world.def.bounds; for (let i = 0; i < 12; i++) { const q = { x: b[0] + 0.8 + Math.random() * (b[2] - b[0] - 1.6), z: b[1] + 0.8 + Math.random() * (b[3] - b[1] - 1.6) }; if (g.world.open(q)) { this.heard = q; break; } } this.set('chase'); } break;
      case 'lunge': {                                                          // arms go up, a beat to step out of the way, then it falls on whoever is still there
        if (this.t < 0.44) { turnTo(ang, 1.3); sp = 0.25; } else { sp = 2.1; if (dist < 0.66 && Math.abs(off) < 0.75 && p.inv <= 0 && !p.grab && !p.pick && alive) { this.set('grab'); p.grab = this; this.esc = 0; this.bites = 0; p.reload = 0; p.slash = 0; g.audio.play('grab'); g.ui.struggle(true); break; } }
        if (this.t > 0.80) this.recover(1.7, 0, 0.9); break;
      }
      case 'recover': sp = this.recBack ? (this.t < this.recLen * 0.7 ? -this.recBack : 0) : this.t < 0.35 ? 0.6 : 0; if (this.t > 0.5 || this.recBack) turnTo(ang, 0.45); if (this.t > this.recLen) this.set('chase'); break;
      case 'retreat': { if (!this.away || this.t === 0) this.away = this.flee(p.pos); if (this.pathT <= 0) { this.pathT = 0.3; this.way = g.world.route(this.pos, this.away); } const far = Math.hypot(this.away.x - this.pos.x, this.away.z - this.pos.z); if (far > 0.35 && this.way) { turnTo(Math.atan2(this.way.x - this.pos.x, this.way.z - this.pos.z), 1.4); sp = 2.7; } else turnTo(ang); if (this.t > this.recLen) { this.away = null; this.set('chase'); } break; }
      case 'grab': {
        if (p.grab !== this) { this.stagger(1.2); break; }
        const f = p.pos; turnTo(ang, 4); this.pos.x += (f.x - Math.sin(ang) * 0.46 - this.pos.x) * 0.2; this.pos.z += (f.z - Math.cos(ang) * 0.46 - this.pos.z) * 0.2; p.yaw += wrap(Math.atan2(-dx, -dz) - p.yaw) * 0.2;
        this.esc = Math.max(0, this.esc - dt * 0.06); if (this.t > 0.55 * (this.bites + 1)) { this.bites++; g.audio.play('bite'); g.fx.blood(p.pos.clone().setY(p.pos.y + 1.4), { x: 0, z: 0 }, 6); p.damage(D.bite, { dot: true, grab: true }); g.shake(0.15); }
        if (!p.deadT && (this.esc >= 1 || this.bites >= 4)) { g.ui.struggle(false); g.audio.play('hit'); this.release(); } break;
      }
      case 'swipe': { const u = this.t / D.swipeTime; if (u < 0.45) turnTo(ang, 1.2); if (!this.did && u > 0.52) { this.did = true; g.audio.shot('knife'); if (dist < D.reach + 0.25 && Math.abs(off) < 0.95 && p.damage(D.swipe, { boss: D.boss })) { this.hit = true; g.audio.play('bite'); if (D.boss) { p.pos.x += Math.sin(this.yaw) * 0.5; p.pos.z += Math.cos(this.yaw) * 0.5; } } else this.hit = false; } if (u >= 1) this.spent(this.hit); break; }
      case 'vomit': if (this.t < 0.5) turnTo(ang); if (!this.did && this.t > 0.62) { this.did = true; g.audio.play('spit'); g.spit(this, p.pos); } if (this.t > 1.25) { this.cool = 3.8; this.set('chase'); } break;
      case 'ready': if (!D.boss || this.t < 0.6) turnTo(ang); if (this.t > (D.pack ? 0.38 : D.boss ? 0.9 : 0.22)) { this.set('leap'); this.air = true; g.audio.play(D.pack ? 'bark' : 'scream'); this.leapV = Math.min(D.boss ? 8.5 : 6.5, (dist + (D.boss ? -0.6 : 0.7)) / 0.46); } break;
      case 'leap': sp = this.leapV; this.pos.y = g.world.floorY(this.pos.x, this.pos.z) + Math.sin(Math.min(1, this.t / 0.46) * Math.PI) * 0.45; if (!this.did && dist < (D.boss ? 1.05 : 0.72)) { this.did = true; if ((this.hit = p.damage(D.leapDmg, { boss: D.boss }))) g.audio.play('bite'); } if (this.t > 0.46) { this.air = false; if (D.boss) { g.audio.play('slam'); g.shake(0.6); } this.leapT = (D.boss ? 6 : 4) + Math.random() * 2; this.spent(this.did && this.hit); } break;
      case 'act': {                                                             // shown, done, paid for
        const M = MOVES[this.mv], T = M.wind, t = this.t; if (t < T) { turnTo(ang, t < T * 0.8 ? 1.5 : 0.3); break; }
        if (t < T + M.hit && !this.over) {
          if (M.rush) { turnTo(ang, 0.22); sp = M.rush * Math.min(1.1, this.speedUp ?? 1); if (!this.did && dist < D.radius + 0.52 && Math.abs(off) < 0.9) { this.did = true; if ((this.hit = p.damage(M.dmg, { boss: true }))) { g.audio.play('slam'); g.shake(0.6); p.pos.x += Math.sin(this.yaw) * 0.7; p.pos.z += Math.cos(this.yaw) * 0.7; } this.t = T + M.hit; break; } if (g.world.ray(this.pos.x, this.pos.z, Math.sin(this.yaw), Math.cos(this.yaw), 0.3) < D.radius + 0.22) { g.audio.play('slam'); g.shake(0.5); this.wait[this.mv] = g.t + M.cool; this.dir = 1; this.stagger(M.wall, 0.5); g.world.def.onWall?.(g, this); break; } }
          else { sp = t < T + M.hit * 0.6 && dist > 0.9 ? M.step : 0; if (!this.did && t > T + M.hit * 0.45) { this.did = true; if (M.floor) { g.audio.play('slam'); g.shake(0.5); g.fx.spark(V3.set(this.pos.x + Math.sin(this.yaw), this.pos.y + 0.1, this.pos.z + Math.cos(this.yaw)).clone()); } else g.audio.shot('knife'); if (dist < M.reach && Math.abs(off) < M.arc && p.damage(M.dmg, { boss: true })) { this.hit = true; g.audio.play('bite'); if (M.hold) { const at = this.pos, d = g.world.def.doors.map((q) => q.arr ?? q.at).sort((a, b) => Math.hypot(b[0] - at.x, b[1] - at.z) - Math.hypot(a[0] - at.x, a[1] - at.z))[0]; this.set('carry'); this.to = { x: d[0], z: d[1] }; p.grab = this; this.esc = 0; p.reload = p.slash = 0; g.ui.struggle(true); break; } p.pos.x += Math.sin(this.yaw) * 0.5; p.pos.z += Math.cos(this.yaw) * 0.5; } } } break;
        }
        if (this.hit && t < T + M.hit + 1.1) sp = -0.95; if (t > T + M.hit + (this.hit ? 1.1 : M.rest)) { this.wait[this.mv] = g.t + M.cool; this.gave = false; this.cool = D.cool; this.set('chase'); } break;
      }
      case 'carry': {                                                           // walks her to the door at arm's length and lets go there, or when she has had enough of it
        if (p.grab !== this) { this.recover(1.2, 0.6); break; } if (this.pathT <= 0) { this.pathT = 0.4; this.way = g.world.route(this.pos, this.to); } const w = this.way; if (w) turnTo(Math.atan2(w.x - this.pos.x, w.z - this.pos.z), 0.7); sp = this.t > 0.4 ? 1.1 : 0; const f = 0.62, x = this.pos.x + Math.sin(this.yaw) * f, z = this.pos.z + Math.cos(this.yaw) * f; p.pos.x += (x - p.pos.x) * 0.25; p.pos.z += (z - p.pos.z) * 0.25; g.world.resolve(p.pos, PLAYER.radius); p.yaw += wrap(this.yaw + Math.PI - p.yaw) * 0.2;
        this.esc = Math.max(0, this.esc - dt * 0.05); if (this.esc >= 1 || this.t > 4 || Math.hypot(this.to.x - this.pos.x, this.to.z - this.pos.z) < 1) { this.wait.grab = g.t + MOVES.grab.cool; g.audio.play('hit'); this.release(); } break;
      }
      case 'charge': if (this.t < 0.7) turnTo(ang, 1.3); else { turnTo(ang, 0.25); sp = D.charge; if (!this.did && dist < 1.25 && Math.abs(off) < 0.9) { this.did = true; if (p.damage(D.swipe)) { g.audio.play('slam'); p.pos.x += Math.sin(this.yaw) * 0.7; p.pos.z += Math.cos(this.yaw) * 0.7; } } const wall = g.world.ray(this.pos.x, this.pos.z, Math.sin(this.yaw), Math.cos(this.yaw), 0.3); if (wall < (D.mounted ? 1.0 : 0.6)) { g.audio.play('slam'); g.shake(0.35); this.chargeT = 7; this.dir = 1; this.stagger(D.stun ?? 1.6, 0.6); break; } } if (this.t > 2.1) { this.chargeT = 7; this.recover(0.8, 0, 0.3); } break;
      case 'stagger': if (this.t > this.stagLen) this.set('chase'); break;
      case 'down': if (this.t > 2.8) { this.cool = 2.6; this.set('rise'); } break;
      case 'rise': if (this.t > 1.4) this.set('chase'); break;
    }
    if (Math.abs(this.kx) + Math.abs(this.kz) > 0.05) { const k = Math.exp(-dt * 6.5); this.pos.x += this.kx * dt; this.pos.z += this.kz * dt; this.kx *= k; this.kz *= k; }
    if (sp) { this.pos.x += Math.sin(this.yaw) * sp * dt; this.pos.z += Math.cos(this.yaw) * sp * dt; }
    if (this.mode !== 'grab' && this.mode !== 'carry') { for (const e of g.enemies) { if (e === this || e.dead) continue; const x = this.pos.x - e.pos.x, z = this.pos.z - e.pos.z, d = Math.hypot(x, z) || 1e-3, m = D.radius + e.def.radius; if (d < m) { this.pos.x += x / d * (m - d) * 0.5; this.pos.z += z / d * (m - d) * 0.5; } } if (!this.air && !this.isLow() && dist < D.radius + PLAYER.radius && dist > 1e-3) { const m = D.radius + PLAYER.radius - dist; this.pos.x -= dx / dist * m * 0.6; this.pos.z -= dz / dist * m * 0.6; } }
    g.world.resolve(this.pos, D.radius * 0.92); if (!this.air) this.pos.y += (g.world.floorY(this.pos.x, this.pos.z) - this.pos.y) * 0.3; this.speed += (sp - this.speed) * Math.min(1, dt * 8); this.pose(dt);
  }
  /** Someone who thinks: walks to where there is a clear line, stops, takes aim long enough to be seen doing it, fires, reloads behind something. */
  shoot(dt, p, dist, ang, off, fair) {
    const g = this.g, D = this.def, G = D.gun, F = g.fight ?? { t: 0 }, dark = F.dark > F.t, lure = this.lure?.t > F.t ? this.lure : null, alive = !p.deadT, sees = alive && dist < (dark ? 2 : G.range) && !(this.dazzled > F.t) && g.world.sees(this.pos, p.pos), turn = (a, k = 1) => { const d = wrap(a - this.yaw), m = D.turn * k * dt; this.yaw += Math.max(-m, Math.min(m, d)); }; let sp = 0;
    this.shots ??= G.mag; if (sees) this.last = { x: p.pos.x, z: p.pos.z }; if (alive) this.awake = true; if ((this.talk = (this.talk ?? 1.5 + Math.random() * 6) - dt) < 0) { this.talk = 7 + Math.random() * 9; if (this.kind === 'cleaner' && dist < 14) g.audio.play('squad'); }
    this.rollT = (this.rollT ?? 2) - dt; this.tossT = (this.tossT ?? 6) - dt;
    if (G.roll && this.mode === 'chase' && this.rollT <= 0 && sees && p.aimT > 0.35 && Math.abs(wrap(ang + Math.PI - p.yaw)) < 0.12) { this.rollT = G.roll; const s = Math.random() < 0.5 ? 1 : -1; for (const m of [s, -s]) { const a = ang + m * Math.PI / 2; if (g.world.ray(this.pos.x, this.pos.z, Math.sin(a), Math.cos(a), 0.4) > 2.2) { this.yaw = a; this.set('roll'); break; } } }
    switch (this.mode) {
      case 'roll': sp = this.t < 0.62 ? 3.6 : 0; if (this.t > 0.8) this.set('chase'); break;
      case 'toss': turn(ang); if (!this.did && this.t > 0.9) { this.did = true; g.audio.play('slot'); const q = { x: p.pos.x, z: p.pos.z }; g.setTimer(0.7, () => { if (this.dead || p.deadT) return; g.audio.play('blast'); g.fx.flash(V3.set(q.x, 1, q.z).clone()); g.shake(0.4); if (Math.hypot(p.pos.x - q.x, p.pos.z - q.z) < 1.8) { g.white = 1; p.hurtT = 0.9; p.reload = 0; } }); } if (this.t > 1.3) this.set('chase'); break;
      case 'stock': turn(ang, 0.6); if (!this.did && this.t > 0.55) { this.did = true; g.audio.shot('knife'); if (dist < 1.25 && Math.abs(off) < 0.8 && p.damage(12)) { g.audio.play('hit'); p.pos.x += Math.sin(ang) * 0.5; p.pos.z += Math.cos(ang) * 0.5; } } if (this.t > 1.3) { this.cool = 0.9; this.set('chase'); } break;
      case 'aim': { const T = G.aim * (dark ? 1.4 : 1); turn(ang, this.t < T * 0.7 ? 1.6 : 0.3); if (lure || (!sees && this.t < T * 0.7)) { this.set('chase'); break; } if (this.t > T + this.n * G.gap) { this.n++; this.shots--; this.rig.root.updateMatrixWorld(true); const m = this.piece.localToWorld(new THREE.Vector3(...(this.piece.userData.muzzle ?? [0, 0, 0.3]))); g.audio.shot('handgun'); g.fx.flash(m); this.kick = 1; const side = Math.abs(wrap(ang - this.yaw)) * dist; if (g.world.sees(this.pos, p.pos) && side < 0.45 && dist < G.range + 1 && (this.n === 1 || Math.random() < 0.65)) p.damage(G.dmg, { dot: this.n > 1 }); if (this.n >= G.burst) { this.cool = G.cool; this.set(this.shots <= 0 ? 'load' : 'chase'); } } break; }
      case 'load': if (this.t < 0.05) g.audio.play('reload'); if (this.t > G.reload) { this.shots = G.mag; this.set('chase'); } break;
      case 'stagger': if (this.t > this.stagLen) this.set('chase'); break;
      case 'down': if (this.t > 2.2) this.set('rise'); break;
      case 'rise': if (this.t > 1.4) this.set('chase'); break;
      default: {
        if (!alive) break; if (this.mode !== 'chase') this.set('chase'); if (sees && !lure && this.cool <= 0.4 && dist < 1.1 && Math.abs(off) < 0.7) { this.set('stock'); g.audio.play('growl'); break; } if (G.toss && sees && this.tossT <= 0 && dist > 2.5 && dist < 7 && fair) { this.tossT = G.toss; this.set('toss'); g.audio.play('ok'); g.ui.hint('他扔了东西过来'); break; } if (sees && !lure && fair && this.cool <= 0 && Math.abs(off) < 0.7 && g.t > (g.volley ?? 0) && !g.enemies.some((q) => q !== this && !q.dead && q.mode === 'aim')) { g.volley = g.t + G.aim + 1.5; this.set('aim'); this.n = 0; g.audio.play('ok'); break; }
        const to = lure ?? (sees ? null : this.last ?? p.pos); if (sees && !lure) { turn(ang); sp = dist < G.near ? -0.9 : dist > G.range * 0.7 ? D.speed : 0; this.side ??= Math.random() < 0.5 ? 1 : -1; const a = this.yaw + this.side * Math.PI / 2; if (g.world.ray(this.pos.x, this.pos.z, Math.sin(a), Math.cos(a), 0.4) > 0.7) { this.pos.x += Math.sin(a) * 0.6 * dt; this.pos.z += Math.cos(a) * 0.6 * dt; } else this.side = -this.side; break; }
        if (to && Math.hypot(to.x - this.pos.x, to.z - this.pos.z) < 0.6) { if (!lure) this.last = dark ? { x: p.pos.x + (Math.random() - 0.5) * 6, z: p.pos.z + (Math.random() - 0.5) * 6 } : null; turn(this.yaw + 1, 0.6); break; } if (this.pathT <= 0) { this.pathT = 0.4; this.way = g.world.route(this.pos, to); } if (this.way) { const a = Math.atan2(this.way.x - this.pos.x, this.way.z - this.pos.z); turn(a, 1.4); if (Math.abs(wrap(a - this.yaw)) < 1) sp = D.speed; }
      }
    }
    if (Math.abs(this.kx) + Math.abs(this.kz) > 0.05) { const k = Math.exp(-dt * 6.5); this.pos.x += this.kx * dt; this.pos.z += this.kz * dt; this.kx *= k; this.kz *= k; } this.pos.x += Math.sin(this.yaw) * sp * dt; this.pos.z += Math.cos(this.yaw) * sp * dt;
    for (const e of g.enemies) { if (e === this || e.dead) continue; const x = this.pos.x - e.pos.x, z = this.pos.z - e.pos.z, d = Math.hypot(x, z) || 1e-3, m = D.radius + e.def.radius + 0.3; if (d < m) { this.pos.x += x / d * (m - d) * 0.3; this.pos.z += z / d * (m - d) * 0.3; } } g.world.resolve(this.pos, D.radius * 0.92); this.pos.y += (g.world.floorY(this.pos.x, this.pos.z) - this.pos.y) * 0.3; this.kick = (this.kick ?? 0) * Math.exp(-dt * 9); this.speed = Math.abs(sp); this.pose(dt);
  }
  /** After a blow: dogs break off and circle, the big ones step back, the rest need a moment, longer when they hit nothing. */
  spent(hit) {
    const D = this.def; this.air = this.gave = false; if (D.pack) { this.away = null; this.recLen = (hit ? 1.5 : 2.1) + Math.random() * 0.6; this.set('retreat'); this.cool = this.recLen + 0.7; this.pathT = 0; return; }
    if (D.boss) return this.recover(1.1, hit ? 0.95 : 0, hit ? D.cool : D.cool * 0.4); this.recover(hit ? 0.9 : 1.5, hit ? 0.5 : 0, D.cool * 0.7);
  }
  /** Somewhere open two or three strides from `p`. */
  flee(p) { const w = this.g.world, a0 = Math.atan2(this.pos.x - p.x, this.pos.z - p.z); let best = { x: this.pos.x, z: this.pos.z }, bs = -1; for (let i = 0; i < 14; i++) { const a = a0 + (Math.random() - 0.5) * 3.6, r = 1.6 + Math.random() * 2, q = { x: this.pos.x + Math.sin(a) * r, z: this.pos.z + Math.cos(a) * r }; if (!w.open(q) || !w.clear(this.pos, q)) continue; const s = Math.min(3.2, Math.hypot(q.x - p.x, q.z - p.z)); if (s > bs) { bs = s; best = q; } } return best; }
  /** Blind: footsteps, gunfire, reloading and being touched are all she has. */
  listen(dt, p, dist) {
    this.heard ??= { x: this.pos.x, z: this.pos.z }; if (p.deadT) return; const loud = p.move === 'run' ? 14 : p.move ? (this.mode === 'listen' ? 1.2 : 1.9) : p.slash > 0 ? 3 : p.reload > 0 ? 4.5 : 0;
    if (dist < Math.max(0.85, loud)) { this.heard.x = p.pos.x; this.heard.z = p.pos.z; if (this.mode === 'listen') { this.set('chase'); this.g.audio.play('growl'); } }
  }
  /** The basin's tenant circles under the surface, comes up at the edge nearest its prey, strikes, and goes down again. */
  /** The place inside the pool that is nearest to someone standing round it. */
  bank(C, p) { const F = this.dry ? C.floor : [C.x - C.a, C.z - C.b, C.x + C.a, C.z + C.b]; return { x: Math.max(F[0], Math.min(F[2], p.x)), z: Math.max(F[1], Math.min(F[3], p.z)) }; }
  swim(dt, p, dist, ang) {
    const g = this.g, D = this.def, P = g.world.def.pool ?? POOL, C = g.world.def.basin, edge = C ? this.bank(C, p.pos) : { x: Math.max(P[0], Math.min(P[2], p.pos.x)), z: Math.max(P[1], Math.min(P[3], p.pos.z)) }, wy = C ? C.y : 0.1, turn = (k) => { const d = wrap(ang - this.yaw); this.yaw += Math.max(-k * dt, Math.min(k * dt, d)); }; this.rise = { under: -4.9, stun: -1.95 }[this.mode] ?? (this.mode === 'emerge' ? -4.9 + 3.2 * Math.min(1, this.t / 0.8) : this.mode === 'sink' ? -1.7 - 3.2 * Math.min(1, this.t / 0.7) : -1.7); this.pos.y = -0.25; if (this.look === 'fish') { this.dry = g.fight?.level > 2; this.deep = C && !this.dry ? Math.max(0, C.top - wy) : 0; this.pos.y = C ? Math.max(wy - 0.5, C.bed) : 0; if (this.mode === 'rush' && this.t > 1.05 || this.mode === 'stun' && this.ashore) { this.ashore = this.mode === 'stun' || this.did; this.pos.y += ((C && this.dry ? C.bed + 0.02 : 0.02) - this.pos.y) * (this.mode === 'stun' ? 1 : Math.min(1, (this.t - 1.05) / 0.2)); } else this.ashore = false; if (this.dry) { this.under = false; if (C) { const far = Math.max(0, 1 - 2.4 / Math.max(dist, 0.1)), x = (edge.x - this.pos.x) * far, z = (edge.z - this.pos.z) * far, d = Math.hypot(x, z), v = Math.min(d, (this.mode === 'chase' ? (this.hp < D.hp * 0.3 ? 2 : 1.6) : 0) * dt); if (d > 0.05) { this.pos.x += x / d * v; this.pos.z += z / d * v; } for (const [px, pz, w, h] of C.posts) { const u = this.pos.x - px, s = this.pos.z - pz, ox = w + 0.7 - Math.abs(u), oz = h + 0.7 - Math.abs(s); if (ox > 0 && oz > 0) { if (ox < oz) this.pos.x += Math.sign(u || 1) * ox; else this.pos.z += Math.sign(s || 1) * oz; } } } } }
    const can = !C || (this.dry ? Math.abs(p.pos.y - C.bed) < 1.5 : this.deep < 1.2);                      // on the deck she is out of its reach once the water is low
    this.blows ??= 0; if (['chase', 'lash', 'spit', 'stun', 'rush'].includes(this.mode)) { this.under = false; if (!this.shown) { this.under = true; this.set('emerge'); g.audio.play('splash'); g.fx.splashUp(new THREE.Vector3(this.pos.x, wy, this.pos.z)); } } this.shown = true;
    switch (this.mode) {
      case 'under': { this.under = !this.dry; const dx = edge.x - this.pos.x, dz = edge.z - this.pos.z, d = Math.hypot(dx, dz), v = Math.min(d, (C ? 4.4 : 2.6) * dt); if (d > 0.01) { this.pos.x += dx / d * v; this.pos.z += dz / d * v; } if (this.look !== 'fish') this.yaw = ang; else { const to = d > 0.7 ? Math.atan2(dx, dz) : ang, q = wrap(to - this.yaw); this.yaw = wrap(this.yaw + Math.max(-2.4 * dt, Math.min(2.4 * dt, q))); } if ((this.wakeT = (this.wakeT ?? 0) - dt) < 0) { this.wakeT = 0.16; g.fx.sprite(new THREE.Vector3(this.pos.x, wy + 0.02, this.pos.z), { c: '#a8c4b0', s: 0.5, life: 0.9, a: 0.35, grow: 1.1 }); } if (this.t > (this.hp < D.hp * 0.45 ? 1.0 : this.look === 'fish' ? 1.5 : 2.4) && d < 0.5 && !p.deadT) { this.set('emerge'); g.audio.play('splash'); g.audio.play('roar'); g.fx.splashUp(new THREE.Vector3(this.pos.x, wy, this.pos.z)); g.shake(0.3); this.blows = 0; } break; }
      case 'emerge': this.under = this.t < 0.4; turn(4); if (this.t > 1.1) this.set('chase'); break;
      case 'chase': turn(2.4); if (this.t > (this.dry ? (can && dist < D.reach - 0.3 ? 0.7 : 2.2) : 0.55) && !p.deadT) this.set(this.dry ? (can && dist < D.reach - 0.3 ? 'lash' : can && dist < 5.4 && (this.turnN = (this.turnN ?? 0) + 1) % 2 ? 'rush' : dist < 12 ? 'spit' : 'chase') : D.rush && this.deep < 1 && dist < 4.2 && (this.turnN = (this.turnN ?? 0) + 1) % 3 === 0 ? 'rush' : can && dist < D.reach - 0.1 ? 'lash' : dist < (C ? 9.5 : 7.5) ? 'spit' : 'sink'); break;
      case 'lash': { const u = this.t / 1.25; if (u < 0.40) turn(1.6); if (!this.did && u > 0.54) { this.did = true; g.audio.play('slam'); g.shake(0.45); g.fx.splashUp(new THREE.Vector3(this.pos.x + Math.sin(this.yaw) * 1.2, wy, this.pos.z + Math.cos(this.yaw) * 1.2), 12); if (can && dist < D.reach && Math.abs(wrap(ang - this.yaw)) < 0.55 && p.damage(D.swipe)) { const n = Math.hypot(p.pos.x - this.pos.x, p.pos.z - this.pos.z) || 1; p.pos.x += (p.pos.x - this.pos.x) / n * 0.7; p.pos.z += (p.pos.z - this.pos.z) / n * 0.7; } } if (u > 1) this.set(++this.blows >= 3 && !this.dry ? 'sink' : 'chase'); break; }
      case 'rush': {                                                             // draws back, then comes over the edge with all of its length and lies there
        if (!this.told) { this.told = true; g.audio.play('roar'); g.ui.hint('它要冲上来了'); } if (this.t < 1.0) turn(1.6); if (!this.did && this.t > 1.2) { this.did = true; this.told = false; g.audio.play('slam'); g.shake(0.9); const d = { x: Math.sin(this.yaw), z: Math.cos(this.yaw) }, x = p.pos.x - this.pos.x, z = p.pos.z - this.pos.z, f = x * d.x + z * d.z, s = x * d.z - z * d.x; if (can && f > 0 && f < 4.2 && Math.abs(s) < 0.75 && p.damage(30, { boss: true })) { const m = Math.sign(s || 1); p.pos.x += d.z * m * 0.8; p.pos.z -= d.x * m * 0.8; } this.pos.x += d.x * 0.5; this.pos.z += d.z * 0.5; g.fx.splashUp(V3.set(this.pos.x + d.x, 0.2, this.pos.z + d.z).clone(), 30); }
        if (this.t > 1.5) { this.set('stun'); this.t = 2.8; this.arcT = 99; g.ui.hint('它搁浅了'); } break;
      }
      case 'spit': if (this.t < 0.6) turn(3); if (!this.did && this.t > 0.7) { this.did = true; g.audio.play('spit'); g.spit(this, p.pos); if (this.hp < D.hp * 0.5) setTimeout(() => !this.dead && !g.fast && g.spit(this, { x: p.pos.x + 0.8, z: p.pos.z, y: p.pos.y }), 180); } if (this.t > 1.3) this.set(++this.blows >= 3 && !this.dry ? 'sink' : 'chase'); break;
      case 'stun': if (((this.arcT ?? 0) < this.t) && this.t < 1.6) { this.arcT = this.t + 0.09; g.fx.arc(new THREE.Vector3(this.pos.x, this.pos.y + 0.6, this.pos.z)); } if (this.t > 5.5) { this.arcT = 0; this.set(this.dry ? 'chase' : 'sink'); } break;
      case 'sink': this.under = this.t > 0.35; if (!this.did) { this.did = true; g.audio.play('splash'); g.fx.splashUp(new THREE.Vector3(this.pos.x, wy, this.pos.z), 16); } if (this.t > 0.8) this.set('under'); break;
      default: this.set('under');
    }
    this.pose(dt);
  }
  /** The head finds the prey before the body has turned. The blind one only turns to noise. */
  gaze() { if (this.dead || !this.awake || this.def.blind) return 0; const p = this.g.player.pos, a = Math.atan2(p.x - this.pos.x, p.z - this.pos.z) - this.yaw, w = Math.atan2(Math.sin(a), Math.cos(a)); return Math.abs(w) > 2.2 ? 0 : Math.max(-0.95, Math.min(0.95, w)); }
  pose(dt) {
    const R = this.rig, floor = () => { R.root.position.copy(this.pos); R.root.rotation.y = this.yaw; }, land = () => this.ground?.update(this.g.world.floorY(this.pos.x, this.pos.z));
    if (this.def.gun && ['idle', 'chase', 'aim', 'load', 'toss', 'stock'].includes(this.mode)) { floor(); const n = this.mode; poseGunner(R, dt, { speed: this.speed, aim: n === 'aim' || n === 'stock', load: n === 'load' ? Math.min(1, this.t / this.def.gun.reload) : null, recoil: this.kick ?? 0, toss: n === 'toss' ? this.t : 0, butt: n === 'stock' ? this.t : 0, weapon: this.def.gun.model, flinch: this.flinch, dir: this.dir, look: this.gaze() }); return land(); }
    const act = this.mode === 'act' ? this.mv : this.mode === 'carry' ? 'carry' : this.mode === 'roll' ? 'roll' : this.mode === 'stagger' && this.look2; if (act && this.look !== 'dog') { floor(); const M = this.mode === 'act' ? MOVES[this.mv] : null, t = this.t; poseAct(R, dt, M ? { act: M.act, speed: M.rush ?? 0, u: Math.min(1, t / M.wind), v: t < M.wind ? 0 : Math.min(1, (t - M.wind) / M.hit), w: Math.max(0, Math.min(1, (t - M.wind - M.hit) / M.rest)) } : { act, speed: this.speed, u: act === 'roll' ? t / 0.62 : Math.min(1, t / this.stagLen), v: 0, w: 0 }); return land(); }
    if (this.def.pool) { if (this.dead) this.rise = -2.0 - Math.min(2.8, this.t * 0.5); this.rig.root.position.copy(this.pos); this.rig.root.rotation.y = this.yaw; const T = { lash: 1.25, spit: 1.3, rush: 2.2 }[this.mode] ?? 1; if (this.look === 'fish') { const w = wrap(this.yaw - (this.yaw0 ?? this.yaw)) / Math.max(dt, 1e-3), v = Math.hypot(this.pos.x - (this.at0?.x ?? this.pos.x), this.pos.z - (this.at0?.z ?? this.pos.z)) / Math.max(dt, 1e-3); this.yaw0 = this.yaw; this.at0 = { x: this.pos.x, z: this.pos.z }; return poseEnemy(this.rig, dt, { mode: this.mode, t: this.t / T, speed: v, turn: w, dry: this.dry, deep: this.deep ?? 0, ashore: this.ashore }, 'fish'); } return poseEnemy(this.rig, dt, { mode: this.mode === 'rush' ? 'lash' : this.mode, t: this.t / T, rise: this.rise ?? -4.7 }, this.look); }
    const m = { wander: 'idle', retreat: 'chase', charge: 'chase' }[this.mode] ?? this.mode, len = { swipe: this.def.swipeTime, vomit: 1.25, leap: 0.46, stagger: this.stagLen, recover: this.recLen, lunge: 0.8, rise: 1.4 }[this.mode] ?? 1;
    this.rig.root.position.copy(this.pos); this.rig.root.rotation.y = this.yaw; poseEnemy(this.rig, dt, { mode: this.mode === 'stagger' && this.look2 ? this.look2 : m, speed: this.speed, t: this.mode === 'dead' || this.mode === 'down' ? this.t : this.t / len, len, dir: this.dir, flinch: this.flinch, miss: !this.recBack, dist: this.g.player ? Math.hypot(this.g.player.pos.x - this.pos.x, this.g.player.pos.z - this.pos.z) : 9, look: this.gaze() }, this.look); this.ground?.update(this.g.world.floorY(this.pos.x, this.pos.z));
  }
}
