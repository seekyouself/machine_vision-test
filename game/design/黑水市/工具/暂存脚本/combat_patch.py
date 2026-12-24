import re
def sub(p, pairs):
    s=open(p).read()
    for a,b in pairs:
        assert s.count(a)==1,(p,s.count(a),a[:90]); s=s.replace(a,b)
    open(p,'w').write(s)
sub('src/enemies.js',[
("this.leapT = 1.5; this.calm = 9;","this.leapT = 1.5; this.calm = 9; this.kx = this.kz = 0; this.stagLen = 1; this.recLen = 1; this.flinch = 0;"),
("const f = { x: Math.sin(this.yaw), z: Math.cos(this.yaw) }; const front","this.flinch = 1; const heavy = h.weapon === 'shotgun' || h.weapon === 'magnum' || h.weapon === 'blast', give = this.def.boss ? 0.25 : heavy ? 3.0 : 0.8; this.kx += h.dir.x * give; this.kz += h.dir.z * give; g.freeze = Math.max(g.freeze ?? 0, heavy ? 0.075 : h.weapon === 'knife' ? 0.05 : 0.028);\n    const f = { x: Math.sin(this.yaw), z: Math.cos(this.yaw) }; const front"),
("this.set('stagger'); const k = 0.10; this.pos.x += h.dir.x * k; this.pos.z += h.dir.z * k; } this.air = false; }","this.stagger(this.def.boss ? 1.1 : heavy ? 1.5 : 1.05); this.kx += h.dir.x * (this.def.boss ? 0.4 : 1.6); this.kz += h.dir.z * (this.def.boss ? 0.4 : 1.6); } this.air = false; }"),
("  /** Shot-off legs turn","  /** Knocked off balance for `len` seconds; it cannot attack the moment it is over. */\n  stagger(len, cool = 0.9) { this.stagLen = len; this.air = false; this.set('stagger'); this.cool = Math.max(this.cool, len + cool); }\n  /** An attack is spent: hit or miss, it needs time to gather itself, and `back` metres a second away from the prey. */\n  recover(len, back = 0, cool = 0.6) { this.recLen = len; this.recBack = back; this.set('recover'); this.cool = Math.max(this.cool, len + cool); }\n  /** Only one of a pack goes for the throat at a time. */\n  turnToAttack() { if (this.def.boss) return true; const g = this.g; if (g.t < (g.attackT ?? 0)) return false; g.attackT = g.t + (this.kind === 'dog' ? 1.5 : 1.0); return true; }\n  /** Shot-off legs turn"),
("  crawl() {","  crawl() { this.stagLen = 1.2;"),
("p.inv = 1.4; this.dir = -1; this.set('stagger'); this.cool = 1.5; const d = Math.atan2(this.pos.x - p.pos.x, this.pos.z - p.pos.z); this.pos.x += Math.sin(d) * 0.35; this.pos.z += Math.cos(d) * 0.35; }",
 "p.inv = 2.4; p.shove = 0.5; this.dir = -1; const g = this.g; g.attackT = g.t + 2.6; g.shake(0.35);\n    for (const e of g.enemies) {                                                // the whole press of them is thrown back, so there is a way out of a corner\n      if (e.dead || e.def.pool) continue; const x = e.pos.x - p.pos.x, z = e.pos.z - p.pos.z, d = Math.hypot(x, z) || 1; if (e !== this && d > 1.7) continue; const k = e === this ? 6.4 : 4.4; e.kx = x / d * k; e.kz = z / d * k; if (e.def.boss) continue;\n      e.dir = -1; if (e === this && !e.def.low && Math.random() < 0.4) { e.set('down'); g.audio.play('fall'); } else e.stagger(e === this ? 2.0 : 1.2, 1.4);\n    } }"),
("this.stagAcc = Math.max(0,","this.flinch *= Math.exp(-dt * 11); this.stagAcc = Math.max(0,"),
("const w = this.way; let a = w","if (this.cool > 0 && dist < 0.95 && !D.boss && !D.low) { turnTo(ang); sp = this.kind === 'dog' ? 0 : -0.30; break; }   // gives ground while it cannot bite\n        const w = this.way; let a = w"),
("if (D.grab && dist < D.reach) { if (p.inv <= 0 && !p.grab && !p.pick) { this.set('grab'); p.grab = this; this.esc = 0; this.bites = 0; p.reload = 0; p.slash = 0; g.audio.play('grab'); g.ui.struggle(true); } }",
 "if (D.grab && dist < D.reach + 0.35) { if (p.inv <= 0 && !p.grab && !p.pick && this.turnToAttack()) { this.set('lunge'); g.audio.play(D.voice); } }"),
("(!D.blind || Math.hypot(this.heard.x - p.pos.x, this.heard.z - p.pos.z) < 1.6)) {","(!D.blind || Math.hypot(this.heard.x - p.pos.x, this.heard.z - p.pos.z) < 1.6) && p.inv <= 0.25 && !p.grab && this.turnToAttack()) {"),
("dist < D.leap[1] && Math.abs(off) < 0.25) {","dist < D.leap[1] && Math.abs(off) < 0.25 && p.inv <= 0.25 && !p.grab && this.turnToAttack()) {"),
("      case 'grab': {\n","""      case 'lunge': {                                                          // arms go up, a beat to step out of the way, then it falls on whoever is still there
        if (this.t < 0.44) { turnTo(ang, 1.3); sp = 0.25; } else { sp = 2.1; if (dist < 0.66 && Math.abs(off) < 0.75 && p.inv <= 0 && !p.grab && !p.pick && alive) { this.set('grab'); p.grab = this; this.esc = 0; this.bites = 0; p.reload = 0; p.slash = 0; g.audio.play('grab'); g.ui.struggle(true); break; } }
        if (this.t > 0.80) this.recover(1.7, 0, 0.9); break;
      }
      case 'recover': sp = this.recBack ? (this.t < this.recLen * 0.7 ? -this.recBack : 0) : this.t < 0.35 ? 0.6 : 0; if (this.t > 0.5 || this.recBack) turnTo(ang, 0.45); if (this.t > this.recLen) this.set('chase'); break;
      case 'retreat': { if (!this.away || this.t === 0) this.away = this.flee(p.pos); if (this.pathT <= 0) { this.pathT = 0.3; this.way = g.world.route(this.pos, this.away); } const far = Math.hypot(this.away.x - this.pos.x, this.away.z - this.pos.z); if (far > 0.35 && this.way) { turnTo(Math.atan2(this.way.x - this.pos.x, this.way.z - this.pos.z), 1.4); sp = 2.7; } else turnTo(ang); if (this.t > this.recLen) { this.away = null; this.set('chase'); } break; }
      case 'grab': {
"""),
("this.esc >= 1 || this.bites >= 5","this.esc >= 1 || this.bites >= 4"),
("if (dist < D.reach + 0.25 && Math.abs(off) < 0.95) { p.damage(D.swipe) && g.audio.play('bite'); if (D.boss) { p.pos.x += Math.sin(this.yaw) * 0.5; p.pos.z += Math.cos(this.yaw) * 0.5; } } } if (u >= 1) { this.cool = D.cool; this.set('chase'); } break; }",
 "if (dist < D.reach + 0.25 && Math.abs(off) < 0.95 && p.damage(D.swipe, { boss: D.boss })) { this.hit = true; g.audio.play('bite'); if (D.boss) { p.pos.x += Math.sin(this.yaw) * 0.5; p.pos.z += Math.cos(this.yaw) * 0.5; } } else this.hit = false; } if (u >= 1) this.spent(this.hit); break; }"),
("if (this.t > 1.25) { this.cool = 3.2;","if (this.t > 1.25) { this.cool = 3.8;"),
("if (!this.did && dist < (D.boss ? 1.3 : 0.72)) { this.did = true; if (p.damage(D.leapDmg)) g.audio.play('bite'); }","if (!this.did && dist < (D.boss ? 1.3 : 0.72)) { this.did = true; if ((this.hit = p.damage(D.leapDmg, { boss: D.boss }))) g.audio.play('bite'); }"),
("this.leapT = (D.boss ? 6 : 1.5) + Math.random() * 1.6; this.cool = 0.5; this.set('chase'); } break;","this.leapT = (D.boss ? 6 : 4) + Math.random() * 2; this.spent(this.did && this.hit); } break;"),
("this.dir = 1; this.set('stagger'); break;","this.dir = 1; this.stagger(1.6, 0.6); break;"),
("if (this.t > 2.1) { this.chargeT = 7; this.set('chase'); } break;","if (this.t > 2.1) { this.chargeT = 7; this.recover(0.8, 0, 0.3); } break;"),
("case 'stagger': if (this.t > (D.boss ? 1.1 : 0.75)) { this.cool = Math.max(this.cool, 0.35); this.set('chase'); } break;","case 'stagger': if (this.t > this.stagLen) this.set('chase'); break;"),
("if (this.t > 2.6) { this.cool = 1.0; this.set('rise'); }","if (this.t > 2.8) { this.cool = 2.6; this.set('rise'); }"),
("    if (sp) {","    if (Math.abs(this.kx) + Math.abs(this.kz) > 0.05) { const k = Math.exp(-dt * 6.5); this.pos.x += this.kx * dt; this.pos.z += this.kz * dt; this.kx *= k; this.kz *= k; }\n    if (sp) {"),
("  /** Blind: footsteps,","  /** After a blow: dogs break off and circle, the big ones step back, the rest need a moment, longer when they hit nothing. */\n  spent(hit) {\n    const D = this.def; this.air = false; if (this.kind === 'dog') { this.away = null; this.recLen = (hit ? 1.5 : 2.1) + Math.random() * 0.6; this.set('retreat'); this.cool = this.recLen + 0.7; this.pathT = 0; return; }\n    if (D.boss) return this.recover(hit ? 1.1 : 0.9, hit ? 0.9 : 0, hit ? D.cool : D.cool * 0.4); this.recover(hit ? 0.9 : 1.5, hit ? 0.5 : 0, D.cool * 0.7);\n  }\n  /** Somewhere open two or three strides from `p`. */\n  flee(p) { const w = this.g.world, a0 = Math.atan2(this.pos.x - p.x, this.pos.z - p.z); let best = { x: this.pos.x, z: this.pos.z }, bs = -1; for (let i = 0; i < 14; i++) { const a = a0 + (Math.random() - 0.5) * 3.6, r = 1.6 + Math.random() * 2, q = { x: this.pos.x + Math.sin(a) * r, z: this.pos.z + Math.cos(a) * r }; if (!w.open(q) || !w.clear(this.pos, q)) continue; const s = Math.min(3.2, Math.hypot(q.x - p.x, q.z - p.z)); if (s > bs) { bs = s; best = q; } } return best; }\n  /** Blind: footsteps,"),
("leap: 0.46, stagger: this.def.boss ? 1.1 : 0.75, rise: 1.4","leap: 0.46, stagger: this.stagLen, recover: this.recLen, lunge: 0.8, rise: 1.4"),
("wander: 'idle', ready:","wander: 'idle', retreat: 'chase', ready:"),
("dir: this.dir, dist:","dir: this.dir, flinch: this.flinch, miss: !this.recBack, dist:"),
])
s=open('src/enemies.js').read()
s=s.replace("const g = this.g; if (g.t < (g.attackT ?? 0)) return false;","const g = this.g; if (g.t < (g.attackT ?? 0) || g.enemies.some((e) => e !== this && !e.dead && !e.def.boss && ['lunge', 'swipe', 'ready', 'leap', 'grab'].includes(e.mode))) return false;")
s=s.replace("if (this.raged) ","if (this.raged) ")
s=s.replace("this.set('stagger'); if (D.blind && dist < 4) p.damage(6);","this.stagger(1.1); if (D.blind && dist < 4) p.damage(6);")
s=s.replace("if (p.grab !== this) { this.set('stagger'); break; }","if (p.grab !== this) { this.stagger(1.2); break; }")
s=s.replace("{ x: 0, z: 0 }, 22); this.setKind('crawler');","{ x: 0, z: 0 }, 22); this.setKind('crawler'); this.stagLen = 1.2;").replace("crawl() { this.stagLen = 1.2;","crawl() {")
open('src/enemies.js','w').write(s)
sub('src/player.js',[
("this.recoil = this.deadT = 0;","this.recoil = this.deadT = this.shove = 0;"),
("if (!src.grab) this.inv = 0.9; }","if (!src.grab) this.inv = src.boss ? 1.7 : 1.35; }"),
("this.cool -= dt; this.inv -= dt;","this.cool -= dt; this.inv -= dt; this.shove = Math.max(0, this.shove - dt);"),
("    if (this.hurtT > 0) return","    if (this.shove > 0) return this.pose(dt, { shove: 1 - this.shove / 0.5 });\n    if (this.hurtT > 0) return"),
("if (e.dead || e.mode === 'down' || e.air || e.def.pool) continue;","if (e.dead || e.mode === 'down' || e.air || e.def.pool || this.inv > 0) continue;"),
("if (d < m) { this.pos.x += dx / d * (m - d); this.pos.z += dz / d * (m - d); } }","if (d < m) { const y = e.def.boss ? 0.12 : e.mode === 'stagger' || e.mode === 'recover' ? 0.9 : 0.6, k = (m - d) / d; e.pos.x -= dx * k * y; e.pos.z -= dz * k * y; g.world.resolve(e.pos, e.def.radius * 0.92); this.pos.x += dx * k * (1 - y); this.pos.z += dz * k * (1 - y); } }   // shouldering past shoves them aside; just after a blow nothing holds you"),
("g.shake(W.recoil * 0.10);","g.shake(W.recoil * 0.17);"),
])
sub('src/data.js',[("reload: 1.3, recoil: 0.7","reload: 1.3, recoil: 1.0"),("reload: 2.2, recoil: 1.2","reload: 2.2, recoil: 1.7"),("reload: 1.9, recoil: 1.5","reload: 1.9, recoil: 2.0"),
 ("swipeTime: 0.62, cool: 0.9","swipeTime: 0.62, cool: 1.4"),("swipeTime: 0.7, cool: 1.3","swipeTime: 0.7, cool: 1.8"),("swipeTime: 0.55, cool: 1.1","swipeTime: 0.55, cool: 1.8")])
sub('src/main.js',[("  frame(dt) { this.update(dt);","  /** A blow that lands stops the clock for a few hundredths of a second. */\n  frame(dt) { if (this.freeze > 0) { this.freeze -= dt; dt *= 0.06; } this.update(dt);")])
sub('src/anim.js',[
("  if (st.hurt > 0) { r.play","  if (st.shove >= 0) {                                                          // both palms into its chest, a step behind them\n    const u = st.shove, k = u < 0.25 ? u / 0.25 : 1 - sm(0.45, 1, u); r.rec = null; r.jaw = 0.3 * k; r.lookAt = 0; r.rot('hips', 0.10 * k); r.rot('spine', 0.30 * k - 0.05); r.rot('head', -0.15 * k); r.hip.set(0, -0.06, 0.10 * k); r.foot('L', 0.12, 0, 0.24 * k + 0.05); r.foot('R', -0.12, 0, -0.24 * k, 0.3 * k);\n    r.reach('L', 0.13, 1.34, 0.22 + 0.40 * k, [1, -0.6, 0], [-1.0, 0, 0]); r.reach('R', -0.13, 1.34, 0.22 + 0.40 * k, [1, -0.6, 0], [-1.0, 0, 0]); return r.end(dt, 34);\n  }\n  if (st.hurt > 0) { r.play"),
("hand = [-H + -pit - rc * 0.55, 0, 0.28]","hand = [-H + -pit - rc * 0.62, 0, 0.28]"),
("r.rot('chest', -pit * 0.3 - rc * 0.08,","r.rot('chest', -pit * 0.3 - rc * 0.13,"),
("return r.end(dt, rc > 0.2 ? 40 : 16);","return r.end(dt, rc > 0.2 ? 60 : 20);"),
("  if (m === 'swipe') {                                                         // the claw","  if (st.flinch > 0.05 && m !== 'grab') { const q = st.flinch * (brute ? 0.5 : 1), d = st.dir < 0 ? -1 : 1; r.add('spine', d * 0.30 * q, sin(sd + t * 3) * 0.22 * q); r.add('chest', d * 0.16 * q); r.add('head', d * 0.35 * q, 0, 0.2 * q); r.add('armL', 0, 0, 0.35 * q); r.add('armR', 0, 0, -0.35 * q); }\n  if (m === 'lunge') {                                                         // rears up, then throws its whole weight forward\n    const w = sm(0, 0.45, u) * (1 - sm(0.52, 0.66, u)), f = sm(0.52, 0.70, u); r.add('spine', -0.30 * w + 0.42 * f); r.add('head', -0.25 * w - 0.25 * f); r.mix(1, 'armL', -1.9 * w - 1.55 * f - 0.3, 0, 0.45 * w - 0.10 * f); r.mix(1, 'armR', -1.9 * w - 1.45 * f - 0.3, 0, -0.45 * w + 0.10 * f); r.mix(1, 'foreL', -0.9 * w - 0.15 * f); r.mix(1, 'foreR', -0.9 * w - 0.15 * f); r.jaw = 0.4; return r.end(dt, 26);\n  }\n  if (m === 'recover' && st.miss) { const k = sm(0, 0.12, u) * (1 - sm(0.55, 1, u)); r.add('spine', 0.55 * k, 0.25 * k); r.add('head', 0.30 * k); r.mix(k, 'armL', -0.7, 0, 0.15); r.mix(k, 'armR', -0.5, 0, -0.15); r.settle(); }\n  if (m === 'swipe') {                                                         // the claw"),
("r.rot('jaw', 0.8 * (1 - k * 0.6)); r.hip.z = 0.16 * k; }","r.rot('jaw', 0.8 * (1 - k * 0.6)); r.hip.z = 0.16 * k; }\n  if (st.flinch > 0.05) { r.rot('spine', 0, 0.5 * st.flinch, 0); r.rot('head', 0.3 * st.flinch, 0.5 * st.flinch); }"),
])
