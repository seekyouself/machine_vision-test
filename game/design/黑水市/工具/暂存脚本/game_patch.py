W='/home/user/machine_vision-test/game/web/src/'
def load(f): return open(W+f).read()
def mk(s):
    box=[s]
    def r(a,b,n=1):
        assert box[0].count(a)>=1,(a[:110]); box[0]=box[0].replace(a,b)
    return box,r
# ================= enemies
box,r=mk(load('enemies.js'))
r("const VOICE = { shambler: 'groan', worker: 'groan', runner: 'scream', bloater: 'gurgle', crawler: 'groan', dog: 'growl', brute: 'roar' };\n","import { Grounding } from './fx.js';\nconst POOL = [-4.2, -1.8, 4.2, 1.4];                                          // where the basin's tenant can swim\n")
r("VOICE[this.kind]","this.def.voice")
r("this.rig = new Rig(character(k)); }","this.rig = new Rig(character(k)); this.under = false; this.ground = this.def.pool ? null : new Grounding(this.rig, k === 'dog' ? ['hips', 'chest', 'handL', 'handR', 'footL', 'footR'] : k === 'crawler' ? ['chest', 'hips', 'handL', 'handR'] : ['footL', 'footR', 'hips', 'chest'], (k === 'dog' ? 0.26 : 0.30) * Math.max(1, this.rig.h)); }")
r("this.chargeT = 4; this.leapT = 1.5;","this.chargeT = 4; this.leapT = 1.5; this.calm = 9; this.regen = this.def.regen ?? 0;")
r("  wake() {","  wake(at) { if (this.def.blind && !this.dead) { const p = at ?? this.g.player.pos; this.heard = { x: p.x, z: p.z }; if (this.mode === 'listen') this.set('chase'); }")
r("  hurt(n, h) {\n    if (this.dead) return; const g = this.g; this.hp -= n;","  hurt(n, h) {\n    if (this.dead || this.under) return; const g = this.g; this.hp -= n; this.calm = 0;")
r("this.wake(); this.awake = true;\n","this.wake(); this.awake = true; if (this.def.pool) { this.stagAcc += h.poise; if (this.hp <= 0) this.kill(h, true); else if (this.mode !== 'stun' && this.stagAcc > this.def.poise) { this.stagAcc = 0; g.audio.play('roar'); this.set('sink'); } return; }\n")
r("  release(silent) {","""  /** Current through the water: it only counts while the thing is in it, and the pool is where it lives. */
  shock() { if (this.dead) return; this.under = false; this.g.fx.arc(this.pos); this.g.audio.play('scream'); this.set('stun'); this.hp -= 300; this.calm = 0; if (this.hp <= 0) this.kill({ dir: { x: 0, z: 1 } }, true); }
  release(silent) {""")
r("if (this.dead) { if (this.t < 2.5) this.pose(dt); return; }","if (this.dead) { if (this.t < (this.def.pool ? 6 : 2.5)) this.pose(dt); return; }\n    if (this.def.pool) return this.swim(dt, p, dist, ang);\n    this.calm += dt; if (this.regen && this.calm > 2.5) { this.hp = Math.min(this.spec.hp ?? D.hp, this.hp + this.regen * dt); } const rage = D.boss && this.hp < (this.spec.hp ?? D.hp) * 0.45; if (rage && !this.raged) { this.raged = true; if (D.rage) { D.rage.spawn?.forEach((id) => g.spawn(id)); g.audio.play(D.blind ? 'scream' : 'roar'); g.shake(0.7); this.set('stagger'); if (D.blind && dist < 4) p.damage(6); } }\n    if (D.blind) this.listen(dt, p, dist);")
r("if (!this.awake && alive && ((visible","if (!D.blind && !this.awake && alive && ((visible")
r("g.audio.play(this.kind === 'dog' ? 'growl' : this.kind === 'brute' ? 'gurgle' : this.kind === 'runner' ? 'groan' : this.def.voice);","g.audio.play(D.mutter ?? D.voice);")
r("this.way = g.world.route(this.pos, p.pos); }","this.way = g.world.route(this.pos, D.blind ? this.heard : p.pos); }")
r("        if (!alive) { this.set('idle'); this.awake = false; break; }\n","        if (!alive) { this.set('idle'); this.awake = false; break; }\n        if (D.blind && Math.hypot(this.heard.x - this.pos.x, this.heard.z - this.pos.z) < 0.7 && dist > D.reach) { this.set('listen'); break; }\n")
r("sp = w ? D.speed *","sp = w ? D.speed * (rage ? 1.35 : 1) *")
r("if (dist < 1.4) a = ang;\n","if (dist < 1.4 && !D.blind) a = ang;\n")
r("else if (D.swipe && dist < D.reach) { this.set('swipe');","else if (D.swipe && dist < D.reach && (!D.blind || Math.hypot(this.heard.x - p.pos.x, this.heard.z - p.pos.z) < 1.6)) { this.set('swipe');")
r("      case 'grab': {\n","      case 'listen': if (this.t > (rage ? 1.0 : 2.2)) { const b = g.world.def.bounds; for (let i = 0; i < 12; i++) { const q = { x: b[0] + 0.8 + Math.random() * (b[2] - b[0] - 1.6), z: b[1] + 0.8 + Math.random() * (b[3] - b[1] - 1.6) }; if (g.world.open(q)) { this.heard = q; break; } } this.set('chase'); } break;\n      case 'grab': {\n")
r("this.kind === 'dog' ? 0.38 : 0.22","this.kind === 'dog' ? 0.38 : D.boss ? 0.6 : 0.22")
r("this.leapV = Math.min(6.5, (dist + 0.7) / 0.46);","this.leapV = Math.min(D.boss ? 8.5 : 6.5, (dist + (D.boss ? -0.6 : 0.7)) / 0.46);")
r("if (!this.did && dist < 0.72) { this.did = true; if (p.damage(D.leapDmg)) g.audio.play('bite'); }","if (!this.did && dist < (D.boss ? 1.3 : 0.72)) { this.did = true; if (p.damage(D.leapDmg)) g.audio.play('bite'); }")
r("this.air = false; this.leapT = 1.5 + Math.random() * 1.6;","this.air = false; if (D.boss) { g.audio.play('slam'); g.shake(0.6); } this.leapT = (D.boss ? 6 : 1.5) + Math.random() * 1.6;")
r("  pose(dt) {\n","""  /** Blind: footsteps, gunfire, reloading and being touched are all she has. */
  listen(dt, p, dist) {
    this.heard ??= { x: this.pos.x, z: this.pos.z }; if (p.deadT) return; const loud = p.move === 'run' ? 14 : p.move ? 1.9 : p.slash > 0 ? 3 : p.reload > 0 ? 4.5 : 0;
    if (dist < Math.max(0.85, loud)) { this.heard.x = p.pos.x; this.heard.z = p.pos.z; if (this.mode === 'listen') { this.set('chase'); this.g.audio.play('growl'); } }
  }
  /** The basin's tenant circles under the surface, comes up at the edge nearest its prey, strikes, and goes down again. */
  swim(dt, p, dist, ang) {
    const g = this.g, D = this.def, edge = { x: Math.max(POOL[0], Math.min(POOL[2], p.pos.x)), z: Math.max(POOL[1], Math.min(POOL[3], p.pos.z)) }, turn = (k) => { const d = wrap(ang - this.yaw); this.yaw += Math.max(-k * dt, Math.min(k * dt, d)); }; this.rise = { under: -2.6, stun: -0.35, dead: -0.9 - Math.min(1.6, this.t * 0.35) }[this.mode] ?? (this.mode === 'emerge' ? -2.6 + 2.5 * Math.min(1, this.t / 0.8) : this.mode === 'sink' ? -0.1 - 2.5 * Math.min(1, this.t / 0.7) : -0.1); this.pos.y = -0.25;
    switch (this.mode) {
      case 'under': { this.under = true; const dx = edge.x - this.pos.x, dz = edge.z - this.pos.z, d = Math.hypot(dx, dz), v = Math.min(d, 2.6 * dt); if (d > 0.01) { this.pos.x += dx / d * v; this.pos.z += dz / d * v; } this.yaw = ang; if ((this.wakeT = (this.wakeT ?? 0) - dt) < 0) { this.wakeT = 0.16; g.fx.sprite(new THREE.Vector3(this.pos.x, 0.12, this.pos.z), { c: '#a8c4b0', s: 0.5, life: 0.9, a: 0.35, grow: 1.1 }); } if (this.t > (this.hp < D.hp * 0.45 ? 1.5 : 2.4) && d < 0.5 && !p.deadT) { this.set('emerge'); g.audio.play('splash'); g.audio.play('roar'); g.fx.splashUp(new THREE.Vector3(this.pos.x, 0.1, this.pos.z)); g.shake(0.3); this.blows = 0; } break; }
      case 'emerge': this.under = this.t < 0.4; turn(4); if (this.t > 1.1) this.set('chase'); break;
      case 'chase': turn(2.4); if (this.t > 0.55 && !p.deadT) this.set(dist < 3.1 ? 'lash' : dist < 7.5 ? 'spit' : 'sink'); break;
      case 'lash': { const u = this.t / 1.25; if (u < 0.40) turn(1.6); if (!this.did && u > 0.54) { this.did = true; g.audio.play('slam'); g.shake(0.45); g.fx.splashUp(new THREE.Vector3(this.pos.x + Math.sin(this.yaw) * 1.2, 0.1, this.pos.z + Math.cos(this.yaw) * 1.2), 12); if (dist < D.reach && Math.abs(wrap(ang - this.yaw)) < 0.55 && p.damage(D.swipe)) { const n = Math.hypot(p.pos.x - this.pos.x, p.pos.z - this.pos.z) || 1; p.pos.x += (p.pos.x - this.pos.x) / n * 0.7; p.pos.z += (p.pos.z - this.pos.z) / n * 0.7; } } if (u > 1) this.set(++this.blows >= 3 ? 'sink' : 'chase'); break; }
      case 'spit': if (this.t < 0.6) turn(3); if (!this.did && this.t > 0.7) { this.did = true; g.audio.play('spit'); g.spit(this, p.pos); if (this.hp < D.hp * 0.5) setTimeout(() => !this.dead && !g.fast && g.spit(this, { x: p.pos.x + 0.8, z: p.pos.z, y: p.pos.y }), 180); } if (this.t > 1.3) this.set(++this.blows >= 3 ? 'sink' : 'chase'); break;
      case 'stun': if (((this.arcT ?? 0) < this.t) && this.t < 1.6) { this.arcT = this.t + 0.09; g.fx.arc(new THREE.Vector3(this.pos.x, 0.6, this.pos.z)); } if (this.t > 5.5) { this.arcT = 0; this.set('sink'); } break;
      case 'sink': this.under = this.t > 0.35; if (!this.did) { this.did = true; g.audio.play('splash'); g.fx.splashUp(new THREE.Vector3(this.pos.x, 0.1, this.pos.z), 16); } if (this.t > 0.8) this.set('under'); break;
      default: this.set('under');
    }
    this.pose(dt);
  }
  pose(dt) {
    if (this.def.pool) { if (this.dead) this.rise = -0.35 - Math.min(2.4, this.t * 0.5); this.rig.root.position.copy(this.pos); this.rig.root.rotation.y = this.yaw; const T = { lash: 1.25, spit: 1.3 }[this.mode] ?? 1; return poseEnemy(this.rig, dt, { mode: this.mode, t: this.t / T, rise: this.rise ?? -2.6 }, this.kind); }
""")
r(", dir: this.dir }, this.kind);\n",", dir: this.dir }, this.kind); this.ground?.update(this.g.world.floorY(this.pos.x, this.pos.z));\n")
r("this.kind === \"dog\" ? \"ready\" : \"chase\"","this.kind === 'dog' ? 'ready' : 'chase'")
r("dead: this.dead, dir: this.dir, awake: this.awake }; }","dead: this.dead, dir: this.dir, awake: this.awake, mode: this.def.pool || this.def.blind ? this.mode : undefined }; }")
r("this.yaw += Math.max(-m, Math.min(m, d)); };","this.yaw += Math.max(-m, Math.min(m, d)); };")
r("this.pos.y = g.world.floorY(this.pos.x, this.pos.z);","if (this.def.pool) { this.mode = this.dead ? 'dead' : 'under'; this.under = true; this.t = this.dead ? 9 : 0; } if (this.def.blind && !this.dead) this.heard = { x: this.pos.x, z: this.pos.z }; this.pos.y = g.world.floorY(this.pos.x, this.pos.z);")
open(W+'enemies.js','w').write(box[0])
# ================= player
box,r=mk(load('player.js'))
r("import { PLAYER,","import { Grounding } from './fx.js';\nimport { PLAYER,")
r("this.rig = new Rig(character('player'));","this.rig = new Rig(character('player')); this.ground = new Grounding(this.rig, ['footL', 'footR', 'hips', 'chest'], 0.27);")
r("dead: this.deadT, danger: c.k });","dead: this.deadT, danger: c.k }); this.ground.update(this.g.world.floorY(this.pos.x, this.pos.z));")
r("if (e.dead || e.mode === 'down' || e.air) continue;","if (e.dead || e.mode === 'down' || e.air || e.def.pool) continue;")
r("for (const e of this.g.enemies) { if (e.dead) continue; const d = Math.hypot(e.pos.x - this.pos.x, e.pos.z - this.pos.z), a","const near = (q) => this.g.enemies.some((e) => e.awake && !e.dead && !e.under && Math.hypot(e.pos.x - q.pos[0], e.pos.z - q.pos[1]) < 1.9), bait = Object.values(this.g.world.props ?? {}).filter((q) => near(q) && Math.hypot(q.pos[0] - this.pos.x, q.pos[1] - this.pos.z) > 2.6).map((q) => ({ pos: { x: q.pos[0], z: q.pos[1] }, isLow: () => false, prize: 3 })); for (const e of [...this.g.enemies, ...bait]) { if (e.dead || e.under) continue; const d = Math.hypot(e.pos.x - this.pos.x, e.pos.z - this.pos.z) - (e.prize ?? 0), a")
r("  zone(e, dist, pitch) {\n","  zone(e, dist, pitch) {\n    if (e.def.pool) return pitch < 0 ? (dist < 3.4 ? 'body' : null) : pitch > 0 ? (dist < 3.6 ? 'head' : null) : 'body';\n")
r("for (const e of g.enemies) { if (e.dead) continue; const x = e.pos.x - this.pos.x, z","for (const e of g.enemies) { if (e.dead || e.under) continue; const x = e.pos.x - this.pos.x, z")
r("      hits.sort((p, q) => p[0] - q[0]);\n","""      hits.sort((p, q) => p[0] - q[0]);
      const bang = Object.values(g.world.props ?? {}).map((q) => { const x = q.pos[0] - this.pos.x, z = q.pos[1] - this.pos.z; return [x * d.x + z * d.z, Math.abs(x * d.z - z * d.x), q]; }).filter(([t, p, q]) => t > 0 && t < W.range && t < wall + 0.4 && p < q.r + 0.10 && (this.pitch < 0 ? t < 3.6 : this.pitch === 0) && (!hits.length || W.pierce || t < hits[0][0])).sort((p, q) => p[0] - q[0])[0];
      if (bang) { g.explode(bang[2].id); if (!W.pierce) continue; }
""")
open(W+'player.js','w').write(box[0])
# ================= data
box,r=mk(load('data.js'))
r("  radio: { name: '警用对讲机'","""  parkKey: { name: '公园钥匙', type: 'key', desc: '挂着红绳的铁钥匙，证物标签写着“公园铁门”。', examine: '标签背面：“3-1012 号案。墓地里挖出来的人比埋进去的少。——布兰特”' },
  theatreKey: { name: '手术室钥匙', type: 'key', desc: '不锈钢钥匙，柄上刻着“OR”。', examine: '钥匙圈上挂着一个很小的塑料奶嘴。' },
  serum: { name: '抑制血清', type: 'key', desc: '按配方调出的乳白色针剂。标签上写着“04”。', examine: '配方上写着：“阻断组织再生。只够一个成年样本使用一次。”' },
  radio: { name: '警用对讲机'""")
i=box[0].index("/** speed m/s, sight m"); j=box[0].index("export const PLAYER")
box[0]=box[0][:i]+'''/** speed m/s, sight m, poise = damage taken before staggering */
export const ENEMIES = {
  shambler: { name: '蹒跚者', voice: 'groan', hp: 105, speed: 0.72, wander: 0.35, turn: 1.7, radius: 0.27, sight: 7, reach: 0.80, grab: true, bite: 7, poise: 30, knock: 0.22, legs: true },
  worker: { name: '独臂工人', voice: 'groan', hp: 130, speed: 0.62, wander: 0.3, turn: 1.6, radius: 0.28, sight: 6.5, reach: 0.80, grab: true, bite: 9, poise: 38, knock: 0.15 },
  cop: { name: '海港分局警员', voice: 'groan', hp: 145, speed: 0.74, wander: 0.35, turn: 1.8, radius: 0.28, sight: 7.5, reach: 0.80, grab: true, bite: 8, poise: 42, knock: 0.16, legs: true },
  nurse: { name: '护士', voice: 'groan', hp: 90, speed: 0.88, wander: 0.4, turn: 2.1, radius: 0.25, sight: 7, reach: 0.80, grab: true, bite: 7, poise: 26, knock: 0.26, legs: true },
  patient: { name: 'C 病区病人', voice: 'groan', hp: 80, speed: 0.98, wander: 0.4, turn: 2.2, radius: 0.24, sight: 6.5, reach: 0.80, grab: true, bite: 6, poise: 22, knock: 0.30, legs: true },
  runner: { name: '疾行者', voice: 'scream', mutter: 'groan', hp: 75, speed: 2.75, wander: 0.6, turn: 4.2, radius: 0.25, sight: 10, reach: 1.05, swipe: 11, swipeTime: 0.62, cool: 0.9, leap: [1.7, 3.4], leapDmg: 14, poise: 24, knock: 0.3 },
  bloater: { name: '肿胀者', voice: 'gurgle', hp: 300, speed: 0.55, wander: 0.25, turn: 1.3, radius: 0.40, sight: 8, reach: 1.10, swipe: 15, swipeTime: 1.0, cool: 1.6, vomit: 5.0, poise: 90, knock: 0, gas: true },
  crawler: { name: '爬行者', voice: 'groan', hp: 60, speed: 0.55, wander: 0.2, turn: 1.8, radius: 0.30, sight: 5, reach: 0.95, swipe: 8, swipeTime: 0.7, cool: 1.3, poise: 40, knock: 0, low: true },
  dog: { name: '丧尸犬', voice: 'growl', hp: 48, speed: 3.9, wander: 0.8, turn: 6.0, radius: 0.27, sight: 11, reach: 0.95, swipe: 7, swipeTime: 0.55, cool: 1.1, leap: [1.2, 2.9], leapDmg: 11, poise: 18, knock: 0, short: true },
  brute: { name: '追猎者', voice: 'roar', mutter: 'gurgle', hp: 780, speed: 1.35, wander: 0.5, turn: 2.2, radius: 0.42, sight: 20, reach: 1.65, swipe: 27, swipeTime: 1.15, cool: 1.1, charge: 3.7, poise: 150, knock: 0, boss: true },
  // blind: goes to what it last heard. Walk and she loses you; run, shoot or reload and she comes.
  matron: { name: '护士长', voice: 'scream', mutter: 'hum', hp: 900, speed: 1.45, wander: 0.5, turn: 2.6, radius: 0.32, sight: 30, reach: 1.70, swipe: 22, swipeTime: 1.0, cool: 0.9, poise: 160, knock: 0, boss: true, blind: true, rage: {} },
  leech: { name: '沉渠者', voice: 'roar', mutter: 'gurgle', hp: 1150, speed: 0, wander: 0, turn: 2.4, radius: 0.62, sight: 30, reach: 3.0, swipe: 24, poise: 330, knock: 0, boss: true, pool: true, gas: false },
  tyrant: { name: '04 号', voice: 'roar', mutter: 'gurgle', hp: 1500, speed: 1.55, wander: 0.5, turn: 2.4, radius: 0.46, sight: 30, reach: 1.85, swipe: 28, swipeTime: 1.05, cool: 1.0, charge: 4.3, leap: [3.0, 5.0], leapDmg: 26, poise: 190, knock: 0, boss: true, regen: 14, rage: { spawn: ['r1', 'r2'] } },
};

'''+box[0][j:]
r("  janitor: { title:","""  neighbour: { title: '贴在门上的字条', pages: ['给 304 的安娜一家：\\n\\n孩子们在我这里，睡着了。我们从停车场走，去公园的集合点。\\n\\n钥匙在老地方。', '坡道外面就是海关大街，往东走到头是公园铁门，分局的人在那里查证件。\\n\\n要是铁门锁了，就去找分局的布兰特。钥匙在他手里，他是个好人。\\n\\n——301 室'] },
  medic: { title: '救护车出车单', pages: ['21:52　坎纳里街，咬伤一人。\\n22:15　同上，咬伤四人。\\n22:40　同上，不再计数。', '圣艾格尼丝正门已经顶死，改走停车场那边的急诊入口。\\n\\nC 病区用铁链锁了。值班医生说，不管里面怎么喊，都别剪。\\n\\n可是我的搭档在里面。'] },
  duty: { title: '前台交接本', pages: ['00:40　侦探室的卷帘放下来了。拘留室里那几个人已经不是人了。\\n\\n密码谁都记不住，所以布兰特定了个规矩：\\n\\n“大钟停在几点，密码就是几点。四位数，二十四小时制。”', '那座钟从凌晨那次爆炸以后就再也没走过。\\n\\n孩子们问我为什么不修。我说这样大家就不会忘了。\\n\\n——霍尔'] },
  evidence: { title: '米罗的备忘：C 号证物柜', pages: ['公园的钥匙我锁进 C 柜了。别再问密码，我换了一个不会忘的：\\n\\n前两位，是一直没有回来的那辆车。\\n\\n最后一位，是大厅墙上还在等的人。', '（铅笔，字很轻）\\n\\n我每天上班都数一遍。\\n\\n希望哪天数出来能少一个。'] },
  transfer: { title: 'C 病区 转移记录', pages: ['每周二 23:00，绿道来人接收。\\n\\n第 1–3 号：已转院。\\n第 4 号：D·沃斯，男，17 岁。已转院。\\n（家属艾琳·沃斯为绿道职员，已签字。）', '护士长霍尔特拒绝交出第 5 号。\\n\\n她说那是个孩子。\\n\\n十月十二日，霍尔特被宣布死亡。遗物存放：停尸间 B 排 4 号。手术室钥匙在制服口袋里。', '（潦草）\\n\\n她没有死。她在手术室里。\\n\\n她的眼睛没有了，可是她听得见。在她面前别跑，别开枪。走。慢慢走。'] },
  formula: { title: '抑制血清 配制方法', pages: ['原液只剩八份，全在大瓶里。\\n\\n离心机一次只收一份。多一滴少一滴都会炸。\\n\\n五份瓶里正好剩下一份的时候，按下离心机。', '量瓶上的刻度都磨没了，只剩整瓶可以相信：八、五、二。\\n\\n倒的时候，要么倒空，要么倒满。\\n\\n这一支是给 04 号准备的。它的伤口合得太快，打多少枪都没有用。打了这个，它就会像人一样流血。'] },
  autopsy: { title: '停尸间看守的笔记', pages: ['十二日。白天收了四十一个。\\n\\n半夜我数了三遍，只有二十六个。门是锁着的。', '柜子会自己响。我给每一个都贴了胶带，早上胶带全断了。\\n\\n要找人的话先看清楚编号再拉。拉错了，里面的人会醒。'] },
  matron: { title: '护士长霍尔特的日记', pages: ['他们说这叫治疗。\\n\\n孩子疼的时候我就唱歌。唱到第三句他就不哭了。', '他们把孩子带走了，把我的眼睛也带走了。\\n\\n没有关系。我还听得见。\\n\\n只要他再哭一声，我就能找到他。'] },
  tunneler: { title: '检修工的录音整理', pages: ['沉淀池里有东西。绿道倒进去的那些桶，喂大了它。\\n\\n它不上岸，只贴着池边走。谁靠近水，它就从谁面前钻出来。', '子弹有用，但是它一疼就沉下去。\\n\\n配电柜的电缆掉进池子里了。等它冒头的时候拉总闸，它会僵住好几秒。\\n\\n电容充满要一会儿，别乱拉。'] },
  basin: { title: '沉淀池 操作守则', pages: ['一、池内有活动物体时，货运电梯自动锁定。\\n二、严禁带电作业。\\n三、严禁在池边单独停留。', '（第三条下面有人加了一句）\\n\\n四、两个人也不行。'] },
  voss: { title: '艾琳·沃斯的信', pages: ['如果你能走到码头，说明它也快到了。\\n\\n04 号是我弟弟丹尼尔。同意书是我签的。他们说能治好他。', '我把卡留在了医院，把门都打开了。不是为了让他出来。是为了让总得有人进去看看。\\n\\n渡轮只等到天亮。\\n\\n别替我道歉。活着的人才需要道歉。'] },
  janitor: { title:""")
r("今晚我把 C 病区锁上了。她的卡我留下了，放在分诊台上。","今晚我用铁链把 C 病区锁上了。联络员的门禁卡在护士长身上，护士长在里面。")
r("断线钳我放在水槽旁边，停车场的坡道锁着，谁要用就拿走。","断线钳我放在水槽旁边。停车场的坡道，还有医院的 C 病区，都是用铁链锁的，谁要用就拿走。")
r("外面有检修梯，下去就是污水厂的三号渠。","外面是检修隧道，走到头就是污水厂的三号渠。")
r("用它呼叫渡轮。'] },","用它呼叫渡轮。\\n\\n22:35　我回去拿子弹。——布兰特，17 号车'] },")
open(W+'data.js','w').write(box[0])
