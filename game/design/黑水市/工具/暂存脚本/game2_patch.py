W='/home/user/machine_vision-test/game/web/src/'
def load(f): return open(W+f).read()
def mk(s):
    box=[s]
    def r(a,b):
        assert box[0].count(a)>=1,(a[:110]); box[0]=box[0].replace(a,b)
    return box,r
box,r=mk(load('enemies.js'))
r("this.rise = { under: -2.6, stun: -0.35, dead: -0.9 - Math.min(1.6, this.t * 0.35) }[this.mode] ?? (this.mode === 'emerge' ? -2.6 + 2.5 * Math.min(1, this.t / 0.8) : this.mode === 'sink' ? -0.1 - 2.5 * Math.min(1, this.t / 0.7) : -0.1);","this.rise = { under: -3.4, stun: -1.0 }[this.mode] ?? (this.mode === 'emerge' ? -3.4 + 2.55 * Math.min(1, this.t / 0.8) : this.mode === 'sink' ? -0.85 - 2.55 * Math.min(1, this.t / 0.7) : -0.85);")
r("this.rise = -0.35 - Math.min(2.4, this.t * 0.5);","this.rise = -0.95 - Math.min(2.4, this.t * 0.45);"); r("this.rise ?? -2.6","this.rise ?? -3.4")
open(W+'enemies.js','w').write(box[0])
# ================= audio
box,r=mk(load('audio.js'))
r("      groan: () =>","      zap: () => { for (let i = 0; i < 9; i++) this.noise({ f: 2600 + Math.random() * 3000, q: 1.5, d: 0.05 + Math.random() * 0.08, g: 0.4, when: i * 0.11 + Math.random() * 0.05 }); this.tone({ f: 100, d: 1.2, g: 0.35, type: 'square', lp: 900 }); }, blast: () => { this.noise({ f: 1800, f2: 60, q: 0.3, type: 'lowpass', d: 1.5, g: 1.2 }); this.tone({ f: 90, f2: 24, d: 1.0, g: 1.0, type: 'triangle' }); this.noise({ f: 4200, type: 'highpass', d: 0.12, g: 0.4 }); for (let i = 0; i < 5; i++) this.noise({ f: 1500 + i * 500, q: 9, d: 0.12, g: 0.12, when: 0.4 + i * 0.13 }); },\n      hum: () => { for (const [i, f] of [392, 440, 392, 330].entries()) this.tone({ f: f * 0.75, f2: f * 0.745, d: 0.75, a: 0.18, g: 0.055, when: i * 0.62, type: 'triangle', lp: 900 }); },\n      groan: () =>")
r("    else if (kind === 'title')","    else if (kind === 'lullaby') { osc(49, 'sine', 0.06, 200); air(420, 0.6, 0.02); const N = [392, 440, 392, 330, 392, 440, 392, 330, 0, 0, 0, 0]; let i = 0; this.timer = setInterval(() => { const f = N[i++ % 12]; if (f) this.tone({ f: f * 0.75, f2: f * 0.742, d: 1.0, a: 0.22, g: 0.05, type: 'triangle', lp: 900 }); }, 780); }\n    else if (kind === 'title')")
open(W+'audio.js','w').write(box[0])
# ================= main
box,r=mk(load('main.js'))
r("import { character, CHARACTER_KINDS, M } from './models.js';","import { built, character, CHARACTER_KINDS, M } from './models.js';\nimport { FIRST_WORDS, LAST_WORDS } from './story.js';")
r("""    for (const [i, k] of CHARACTER_KINDS.entries()) { character(k); bar.style.width = 50 + (i + 1) / CHARACTER_KINDS.length * 50 + '%'; await new Promise((r) => setTimeout(r)); }
""","""    const now = ['player', 'shambler', 'worker', 'dog', 'runner', 'crawler']; for (const [i, k] of now.entries()) { character(k); bar.style.width = 50 + (i + 1) / now.length * 50 + '%'; await new Promise((r) => setTimeout(r)); }
    this.later = CHARACTER_KINDS.filter((k) => !built(k)); const more = () => { if (!this.later.length) return; if (this.state === 'title' || this.cut || this.ui.busy) character(this.later.shift()); setTimeout(more, 350); }; setTimeout(more, 1500);   // the rest while a menu is up
""")
r("if (!s.time) { await this.ui.say(['十月十三日，凌晨。', '电话断了，街上也没有声音了。', '得想办法离开这栋楼。']); }","if (!s.time) await this.ui.say(FIRST_WORDS);")
r("this.enemies.some((e) => e.def.boss && !e.dead) ? 'boss' : def.amb);","this.enemies.some((e) => e.def.boss && !e.dead) ? 'boss' : def.calm?.(this) ?? def.amb);")
r("    if (d.end) return this.ending();\n","    if (d.end) return this.ending();\n    if (d.run) return d.run(this);\n")
r("if ((await this.ui.choice(`${ITEMS[d.key].name}不再需要了，丢掉吗？`, ['丢掉', '留着'])) === 0) this.take(d.key); return;","await d.onUnlock?.(this);\n      const still = Object.values(ROOMS).some((R) => R.doors.some((q) => q.key === d.key && !this.flag('door_' + q.id))); if (!still && (await this.ui.choice(`${ITEMS[d.key].name}不再需要了，丢掉吗？`, ['丢掉', '留着'])) === 0) this.take(d.key); return;")
r("this.enter(d.to.room, d.to.pos, d.to.yaw); this.player.inv = 1; await this.ui.fadeTo(0, 350); this.lock--;","this.enter(d.to.room, d.to.pos, d.to.yaw); this.player.inv = 1; await this.ui.fadeTo(0, 350); try { await this.world.def.onEnter?.(this); } finally { this.lock--; }")
r("  noise(p, r) {","""  /** A pressure bottle goes off: everything near it is hurt, the player included. */
  explode(id) {
    const q = this.world.props[id]; if (!q) return; const [x, z] = q.pos, y = this.world.floorY(x, z), R = this.s.rooms[this.s.room]; (R.props ??= {})[id] = 1; this.world.removeProp(id); this.audio.play('blast'); this.shake(1); this.fx.blast(new THREE.Vector3(x, y, z)); this.hurtFx = Math.max(this.hurtFx, 0.12);
    for (const e of [...this.enemies]) { if (e.dead) continue; const dx = e.pos.x - x, dz = e.pos.z - z, d = Math.hypot(dx, dz); if (d < 3.0) e.hurt(230 * (1 - d / 4.2), { zone: 'body', dir: { x: dx / (d || 1), z: dz / (d || 1) }, weapon: 'blast', poise: 400, dist: d }); else if (e.def.blind) e.wake({ x, z }); }
    const P = this.player, d = Math.hypot(P.pos.x - x, P.pos.z - z); if (d < 2.3) P.damage(Math.round(34 * (1 - d / 3.2))); for (const [k, p] of Object.entries(this.world.props)) if (Math.hypot(p.pos[0] - x, p.pos[1] - z) < 1.6) setTimeout(() => this.world.props[k] && this.explode(k), this.fast ? 0 : 160);
  }
  noise(p, r) {""")
i=box[0].index("  async ending() {"); j=box[0].index("await this.ui.fadeTo(1, 1200);",i)
box[0]=box[0][:i]+"  async ending() { this.lock++; this.audio.play('unlock'); await this.ui.say(LAST_WORDS(this)); "+box[0][j:]
r("this.lock--; this.title(); }\n  async pauseMenu()","this.lock--; this.title(); }\n  async pauseMenu()")
r("      this.ui.updateHud();","      this.volt = Math.max(0, (this.volt ?? 0) - dt); if (!idle && !P.deadT) this.world.def.onStep?.(this);\n      this.ui.updateHud();")
r("this.post.render(this.world.scene, c);","this.post.render(this.world.scene, c, plate ? this.world.look : null);")
r("setClearColor","setClearColor") if "setClearColor" in box[0] else None
open(W+'main.js','w').write(box[0])
open(W+'story.js','w').write('''// The words at either end of the night.
export const FIRST_WORDS = ['十月十三日，凌晨。', '电话断了，街上也没有声音了。', '收音机里说，三号码头还有一班渡轮，天亮就开。', '得想办法离开这栋楼。'];
export const LAST_WORDS = (g) => ['缆绳松开了。码头一点一点退到雾里。', '甲板上一共坐着十九个人。没有人说话。', ...(g.has('radio') || g.flag('radio') ? ['对讲机里传来电流声。', '“……海港分局……还有人在吗……请回答……”'] : []), ...(g.flag('dosed') ? ['你想起那张四个人的全家福，想起 304 室的三只盘子。'] : ['水面底下，有什么东西跟着船走了很久。']), '天亮了。'];
''')
# ================= ui
box,r=mk(load('ui.js'))
r("  /** \"Take it?\" shown","""  /** Wheels of digits; resolves to the string entered, or null. */
  code(title, n) {
    return new Promise((r) => { const v = Array(n).fill(0); let s = 0; const node = el('msg pick code', `<p>${title}</p><div class="wheels"></div><div class="opts"></div>`), box = node.querySelector('.wheels'), opts = node.querySelector('.opts');
      const w = v.map((_, i) => { const d = el('wheel', '<u>▲</u><b></b><u>▼</u>', box); d.onmouseenter = () => { s = i; draw(); }; d.onmousedown = (e) => { pt(e); s = i; const up = e.clientY < d.getBoundingClientRect().top + d.offsetHeight / 2; v[i] = (v[i] + (up ? 1 : 9)) % 10; this.snd('move'); draw(); }; return d; }), o = ['确定', '算了'].map((t, i) => { const d = el('opt', t, opts); d.onmouseenter = () => { s = n + i; draw(); }; d.onmousedown = (e) => { pt(e); end(i === 0); }; return d; });
      const draw = () => { w.forEach((d, i) => { d.children[1].textContent = v[i]; d.classList.toggle('sel', i === s); }); o.forEach((d, i) => d.classList.toggle('sel', s === n + i)); }, end = (ok) => { this.snd(ok ? 'ok' : 'cancel'); this.close(); r(ok ? v.join('') : null); };
      this.open(node, (a) => { if (a === 'left') s = (s + n + 1) % (n + 2); else if (a === 'right') s = (s + 1) % (n + 2); else if (a === 'up' || a === 'down') { if (s >= n) return; v[s] = (v[s] + (a === 'up' ? 1 : 9)) % 10; } else if (a === 'act') { if (s === n + 1) return end(false); if (s === n || s === n - 1) return end(true); s++; } else if (['back', 'aim', 'pause'].includes(a)) return end(false); else return; this.snd('move'); draw(); }); draw(); });
  }
  /** Pouring between unmarked flasks: pick one, then where to pour it. Resolves true once done(v) holds. */
  flasks(size, start, done) {
    return new Promise((r) => { const n = size.length, v = [...start]; let s = 0, from = -1, moves = 0; const node = el('msg pick flasks', '<p></p><div class="wheels"></div><div class="opts"></div>'), p = node.firstChild, box = node.querySelector('.wheels'), opts = node.querySelector('.opts');
      const w = size.map((c, i) => { const d = el('flask', `<div style="height:${2.6 + c * 0.72}em"><i></i></div><b>${c} 份</b>`, box); d.onmouseenter = () => { s = i; draw(); }; d.onmousedown = (e) => { pt(e); s = i; act(); }; return d; }), o = ['启动离心机', '倒回去重来', '算了'].map((t, i) => { const d = el('opt', t, opts); d.onmouseenter = () => { s = n + i; draw(); }; d.onmousedown = (e) => { pt(e); s = n + i; act(); }; return d; });
      const draw = () => { w.forEach((d, i) => { d.classList.toggle('sel', i === s); d.classList.toggle('from', i === from); d.querySelector('i').style.height = v[i] / size[i] * 100 + '%'; }); o.forEach((d, i) => d.classList.toggle('sel', s === n + i)); p.textContent = from >= 0 ? `把 ${size[from]} 份瓶倒进哪一只？` : moves ? '选一只量瓶，再选要倒进哪里。五份瓶里要正好剩一份。' : '选一只量瓶，再选要倒进哪里。'; };
      const end = (ok) => { this.snd(ok ? 'ok' : 'cancel'); this.close(); r(ok); }, act = () => { if (s < n) { if (from < 0) { if (!v[s]) return this.snd('deny'); from = s; this.snd('ok'); } else { if (from !== s) { const k = Math.min(v[from], size[s] - v[s]); v[from] -= k; v[s] += k; moves++; this.snd('splash'); } from = -1; } return draw(); } if (s === n) { if (done(v)) return end(true); this.snd('deny'); p.textContent = '份量不对。离心机的红灯闪了一下。'; return; } if (s === n + 1) { v.splice(0, n, ...start); from = -1; moves = 0; this.snd('splash'); return draw(); } end(false); };
      this.open(node, (a) => { if (a === 'left') s = (s + n + 2) % (n + 3); else if (a === 'right') s = (s + 1) % (n + 3); else if (a === 'down' && s < n) s = n; else if (a === 'up' && s >= n) s = 0; else if (a === 'act') return act(); else if (['back', 'aim', 'pause'].includes(a)) { if (from >= 0) { from = -1; return draw(); } return end(false); } else return; this.snd('move'); draw(); }); draw(); });
  }
  /** \"Take it?\" shown""")
r("<h1>试玩关完成</h1>","<h1>天亮了</h1>")
open(W+'ui.js','w').write(box[0])
s=load('style.css')
if '.wheels' not in s:
    s=s.replace("\n/* the device:","""
.wheels{display:flex;gap:1em;align-items:flex-end;margin-top:.8em}.wheel{width:3.4em;text-align:center;cursor:pointer;color:#8b8270;background:linear-gradient(#16140f,#2b281f 45%,#2b281f 55%,#0e0d09);border:.07em solid #0b0a07;border-radius:.2em;box-shadow:0 .2em .7em #000,inset 0 .07em 0 rgba(255,235,190,.15)}.wheel u{display:block;text-decoration:none;font-size:.8em;line-height:1.6;opacity:.5}.wheel b{display:block;font:3em/1.15 HBType;color:#e9dcb8}.wheel.sel{box-shadow:0 0 1em rgba(255,110,50,.6),inset 0 0 0 .1em #ffb377}.wheel.sel b{color:#fff1d2}.wheel.sel u{opacity:1;color:#ffb377}.code,.flasks{padding-top:4em}
.flask{width:6em;text-align:center;cursor:pointer;color:#a99c80}.flask div{position:relative;margin:0 auto .4em;width:4em;border:.12em solid rgba(210,230,220,.45);border-top:0;border-radius:0 0 .8em .8em;background:linear-gradient(90deg,rgba(255,255,255,.14),rgba(255,255,255,.02) 30%,rgba(255,255,255,.07));overflow:hidden}.flask i{position:absolute;left:0;right:0;bottom:0;background:linear-gradient(90deg,#3c7a5c,#7fd8a6 35%,#3c7a5c);opacity:.85;transition:height .35s}.flask b{font-weight:400;font-size:1.15em}.flask.sel b{color:#fff1d2}.flask.sel div{border-color:#ffb377;box-shadow:0 0 1em rgba(255,110,50,.5)}.flask.from div{transform:translateY(-.8em) rotate(8deg)}

/* the device:""")
    open(W+'style.css','w').write(s)
s=load('art.js')
if 'parkKey' not in s:
    s=s.replace("import wood from","import parkKey from '../assets/items/parkKey.webp';\nimport theatreKey from '../assets/items/theatreKey.webp';\nimport serum from '../assets/items/serum.webp';\nimport wood from").replace("boltCutter, staffCard }","boltCutter, staffCard, parkKey, theatreKey, serum }").replace("import glass from '../assets/door_glass.webp';","import glass from '../assets/door_glass.webp'; import stairs from '../assets/door_stairs.webp';").replace("{ wood, metal, glass }","{ wood, metal, glass, stairs }")
    open(W+'art.js','w').write(s)
# ================= old rooms
box,r=mk(load('rooms_city.js'))
r("to: { room: 'apartment', pos: [-1.4, 2.1], yaw: PI } }, { id: 'g3'","to: { room: 'astair', pos: [-1.4, 2.4], yaw: PI } }, { id: 'g3'")
r("to: { room: 'park', pos: [-5.5, 1.4], yaw: H } }],\n    items: [{ id: 'g_shell'","to: { room: 'avenue', pos: [-10.2, 2.2], yaw: H } }],\n    items: [{ id: 'g_shell'")
r("to: { room: 'garage', pos: [-5.4, -4.7], yaw: 0 } }],\n    items: [{ id: 'a_bolt'","to: { room: 'astair', pos: [0.15, -2.35], yaw: 0 } }],\n    items: [{ id: 'a_bolt'")
r("to: { room: 'garage', pos: [7.2, 3.3], yaw: -H } }],\n    items: [{ id: 'm_card', item: 'staffCard', pos: [-3.75, 1.065, -1.52], at: [-3.7, -1.0], ry: 0.3 }, ","to: { room: 'garage', pos: [7.2, 3.3], yaw: -H } },\n      { id: 'h2w', at: [5.6, 1.2], r: 0.75, style: 'metal', key: 'boltCutter', lockMsg: 'C 病区。门把手上缠着铁链，是从外面锁的。门上写着：“别开门。它们听得见。”', useMsg: '用断线钳剪断了 C 病区门上的铁链。', onUnlock: async (g) => { g.setFlag('ward'); g.audio.play('slam'); g.shake(0.5); await g.ui.say(['铁链还没落地，门就从里面被撞开了。']); g.audio.play('scream'); g.spawn('r1'); }, to: { room: 'hstair', pos: [-1.5, 2.5], yaw: PI } }],\n    items: [{ id: 'm_red', item: 'herbR', pos: [-3.75, 1.065, -1.52], at: [-3.7, -1.0] }, ")
i=box[0].index("{ id: 'ward', at: [5.6, 1.2]"); j=box[0].index("{ id: 'medic', at: [-2.75, -1.1]")
box[0]=box[0][:i]+box[0][j:]
i=box[0].index("    onTake: async (g, it) => { if (it.id !== 'm_card'"); j=box[0].index("\n",i)
box[0]=box[0][:i]+box[0][j+1:]
r("style: 'metal', to: { room: 'garage', pos: [7.4, -1.0], yaw: 0 } }, { id: 'p2'","style: 'metal', to: { room: 'avenue', pos: [9.8, 0.1], yaw: -H } }, { id: 'p2'")
r("style: 'metal', to: { room: 'sewer', pos: [7.2, 3.4], yaw: -H } }],\n    items: [{ id: 'v_note'","style: 'metal', to: { room: 'tunnel', pos: [-7.5, 0.5], yaw: H } }],\n    items: [{ id: 'v_note'")
r("to: { room: 'train', pos: [4.4, -0.7], yaw: 0 } }, { id: 'w2'","to: { room: 'tunnel', pos: [4.2, -0.8], yaw: 0 } }, { id: 'w2'")
i=box[0].index("lockMsg: '货运电梯。面板上写着：“水位过高"); j=box[0].index("to: { room: 'lab', pos: [-6.5, 1.8], yaw: H } }],",i)
box[0]=box[0][:i]+"lockMsg: '通往沉淀池的检修门。牌子上写着：“水位过高，自动封闭。”', to: { room: 'basin', pos: [7.6, 2.0], yaw: -H } }],"+box[0][j+len("to: { room: 'lab', pos: [-6.5, 1.8], yaw: H } }],"):]
r("'货运电梯的指示灯亮了。'","'通往沉淀池的检修门弹开了。'")
r("to: { room: 'sewer', pos: [-4.9, -4.5], yaw: 0 } }, { id: 'x2'","to: { room: 'basin', pos: [-6.0, -4.6], yaw: 0 } }, { id: 'x2'")
r("需要从中控台呼叫。', end: true }","需要从中控台呼叫。', to: { room: 'pier', pos: [-9.7, -0.9], yaw: H } }")
r("'04 号样本不动了。', '“货运电梯：已到达。”'","'04 号倒下了。伤口还在动。', '“货运电梯：已到达。”', '别等它站起来。'")
# maps: page 1 surface, page 2 hospital, page 3 underground
r("area: 1, amb: 'inside', surface: 'stone', map: [6.6, 3.2, 7, 4.1]","area: 1, amb: 'inside', surface: 'stone', map: [0.4, 2.9, 6.4, 3.8]")
r("map: [7, 0.7, 3.9, 2.2]","map: [0.4, 0.3, 3.4, 2.2]")
r("area: 1, amb: 'inside', surface: 'stone', map: [14.4, 4.7, 5.4, 2.6]","area: 2, amb: 'inside', surface: 'stone', map: [2.2, 3.7, 5.4, 2.6]")
r("map: [14.4, 0.7, 8, 3.6]","map: [17.2, 2.6, 6.2, 4.0]")
r("name: '坎纳里街站', safe: true, area: 2","name: '坎纳里街站', safe: true, area: 3"); r("map: [0.4, 1.0, 9.4, 2.8]","map: [0.3, 0.3, 7.4, 2.2]")
r("name: '末班列车', area: 2","name: '末班列车', area: 3"); r("map: [10.6, 1.2, 6.6, 1.7]","map: [8.2, 0.5, 6.2, 1.5]")
r("name: '污水处理厂 三号渠', area: 2","name: '污水处理厂 三号渠', area: 3"); r("map: [10.6, 3.4, 6.6, 3.6]","map: [16.6, 2.2, 6.4, 3.0]")
r("name: '绿道制药 地下四层', area: 2","name: '绿道制药 地下四层', area: 3"); r("map: [18.2, 2.6, 6, 4.2]","map: [2.2, 3.0, 5.8, 3.0]")
i=box[0].index("const PI = Math.PI"); j=box[0].index("/** Greenway's three")
box[0]=box[0][:i]+"import { PI, H, D, solids, say, look, type, chest } from './kitroom.js';\nimport { CIVIC } from './rooms_civic.js';\nimport { DEEP } from './rooms_deep.js';\n\n"+box[0][j:]
s=box[0].rstrip(); assert s.endswith("};"); box[0]=s[:-2]+"  ...CIVIC, ...DEEP,\n};\n"
# more to look at in the older city rooms
def spots(room, add):
    i=box[0].index("  %s: {\n"%room); k=box[0].index("    enemies:",i); m=box[0].rindex("}],",i,k); box[0]=box[0][:m+1]+", "+add+box[0][m+1:]
spots('garage',"look('van', 5.9, -1.2, 0.6, '面包车的侧门上印着“圣艾格尼丝社区送餐”。', '饭盒码得整整齐齐，一份都没有送出去。'), look('pillar', 0.0, -0.3, 0.45, '柱子上贴着寻狗启事。照片里的狗在笑。'), look('ramp', 7.2, -1.9, 0.6, '坡道上有很多脚印，全是往外走的。', '只有一串是往回走的，光着脚。')")
spots('apartment',"look('plates', 0.55, 0.9, 0.45, '桌上摆着三只盘子，三副刀叉。', '第四把椅子翻过来，扣在桌子底下。'), look('fridge', 3.2, 2.2, 0.5, '冰箱上贴着课程表。星期二画着一个红圈：“妈妈复查”。', '圣艾格尼丝，C 病区。'), look('win', -2.0, -2.3, 0.5, '窗户从里面用胶带贴了个叉。', '街对面三楼，有个人站着不动，一直朝这边看。')")
spots('hospital',"look('desk', -4.6, -1.0, 0.45, '叫号机停在 0413。取号纸拖了一地。'), look('chairs', -5.2, 0.6, 0.5, '候诊区。每把椅子底下都有一摊干掉的血。', '他们排了很久的队。'), look('shutter', 4.7, -1.6, 0.5, '药品推车被翻过了。镇静剂一支不剩。'), look('sign', 2.6, 1.6, 0.5, '墙上的指示牌：“C 病区 / 手术室 / 停尸间 →”', '有人在“停尸间”下面画了两条线。')")
spots('park',"look('statue', 1.6, -3.4, 0.5, '挖掘机的铲斗里全是泥，和几只鞋。'), look('gate', -5.9, 2.2, 0.5, '铁门内侧挂满了丝带。每一条上都写着一个名字。'), look('truck', 5.0, -0.2, 0.7, '市政卡车。车斗的帆布下面伸出来一只手。', '手腕上有医院的腕带。'), look('stairs', 5.6, -5.3, 0.6, '地铁入口的灯还亮着。', '下面传来很轻的广播声。')")
spots('subway',"look('bags2', -5.7, 1.7, 0.5, '尸袋上按顺序写着号码：1 到 31。', '没有 17 号。'), look('phone', 9.4, 2.4, 0.6, '公用电话的听筒垂着，还在响忙音。', '电话簿翻到“渡轮公司”那一页，被撕掉了。'), look('kiosk', 4.2, 2.6, 0.5, '报刊亭。最后一期晚报的头条：“市长：没有理由恐慌”。'), look('bench', 8.3, 2.9, 0.45, '一家三口靠在一起。', '看起来很安详。药瓶还放在脚边。')")
spots('train',"look('map', -1.9, -0.8, 0.4, '线路图。终点站“渡轮码头”被人用口红圈了起来。'), look('cab', 6.7, -0.4, 0.45, '驾驶室的门锁着。仪表上的速度是零。', '司机把制服外套叠好，放在了座位上。'), look('claw', -2.6, 0.75, 0.4, '座椅上的抓痕从车厢这一头，一直拖到另一头。')")
spots('sewer',"look('rail', -2.0, 2.2, 0.5, '渠里的水是绿的。水面上漂着一张笑脸图案的气球。'), look('panel', 5.6, -3.4, 0.35, '三只阀门上都挂着小牌子。字被水泡花了，只看得出“顺序”两个字。'), look('ladder', 7.4, -4.0, 0.5, '梯子通向上面的井盖。', '井盖被一辆车压着。推不动。'), look('board', -7.3, 3.6, 0.5, '考勤板。“距离上次事故：0 天”。')")
spots('lab',"look('vat', 3.4, -2.8, 0.5, '05 号培养槽是空的，标签上画着一只小熊。', '槽里从来没有放过水。有人没有让它发生。'), look('safe', -6.4, -3.1, 0.5, '档案柜。“同意书”那一格装满了签名。', '签字的人大多数只写了一句：“请救救他。”'), look('photo', 6.2, 4.0, 0.5, '艾琳·沃斯的储物柜。门上贴着一张合影：姐姐，和一个比她高半头的男孩。'), look('x4', 0.6, -1.6, 0.4, '地上的碎玻璃一直铺到门口。', '脚印很大。越往外走，越大。')")
open(W+'rooms_city.js','w').write(box[0])
box,r=mk(load('rooms.js'))
r("export const AREAS = ['坎纳里街', '停车场周边', '地下'];","export const AREAS = ['坎纳里街', '海关大街', '圣艾格尼丝医院', '地下'];")
r("渡轮北极星号","渡轮圣艾尔摩号")
i=box[0].index("const PI = Math.PI"); j=box[0].index("export const START")
box[0]=box[0][:i]+"import { PI, H, solids, say, look } from './kitroom.js';\n\n"+box[0][j:]
def spots0(room, add):
    i=box[0].index("  %s: {\n"%room); a=box[0].index("    spots: [",i); e=[x for x in (box[0].find("\n    enemies:",a),box[0].find("\n  },",a)) if x>0]; k=min(e); m=box[0].rindex("]",a,k); t=box[0][:m].rstrip(); t=t[:-1] if t.endswith(',') else t; box[0]=t+", "+add+box[0][m:]
spots0('office',"look('radio', -2.0, 1.9, 0.5, '收音机里只剩下一个频道。', '“……三号码头……最后一班……天亮……”', '然后又从头开始。'), look('cal', 1.2, 2.0, 0.5, '日历停在十月十二日。旁边写着：“交房租！”，划了三道线。')")
spots0('hall',"look('door1', -1.9, 0.5, 0.45, '103 室。猫眼从里面被堵住了。', '耳朵贴上去，能听见有人在数数。数到一百，又从一开始。'), look('mark', 2.0, -0.55, 0.45, '墙上的抓痕一直拖到地毯上。', '指甲还嵌在墙纸里。'), look('win', 6.4, -4.6, 0.5, '窗外的坎纳里街空荡荡的。红绿灯还在照常变换。'), look('exting', -4.0, -0.6, 0.45, '灭火器箱是空的。玻璃碎片上有头发。')")
spots0('storage',"look('bench', 0.9, -2.0, 0.4, '工作台上放着半个三明治，咬了两口。', '旁边的收据写着：“枪支征用。17 号车，布兰特。”……他没来得及带走。'), look('bed', -2.4, 1.6, 0.5, '货架后面铺着睡袋。有人在这里躲了好几天。', '墙上划着四道。'), look('drain', 2.2, 0.9, 0.5, '地漏里传来很远的水声。', '还有别的声音。')")
spots0('street',"look('bus', -3.6, -19.0, 0.8, '撤离巴士冲上了人行道。', '车窗全是从里面打碎的。'), look('phone', -5.6, -8.0, 0.6, '邮筒塞得满满的，信从投信口里挤了出来。', '最上面一封写着：“寄给任何人”。'), look('dump', -14.8, -13.7, 0.6, '垃圾箱的盖子动了一下。', '……是老鼠。但愿是老鼠。'), look('hotelsign', 5.2, -15.0, 0.6, '橱窗里的招牌：“今晚有房”。', '玻璃上按着一排血手印，都在里面。')")
spots0('hotel',"look('book', 0.2, -1.8, 0.4, '登记簿。最后一位客人签的名字是“04”。', '字写得很大，很用力，像刚学会写字的孩子。'), look('piano', 4.4, 0.6, 0.5, '沙发缝里夹着一本护照和三张渡轮票。', '船名：“圣艾尔摩号”。'), look('clock', -1.5, -3.5, 0.4, '座钟还在走。只是走得很慢。'), look('hurt', -2.4, -2.0, 0.4, '行李员推着他的行李车倒下了。', '车上的箱子里在滴水。……不是水。'), look('fire', 0.2, 2.7, 0.5, '茶几上的咖啡还没凉透。', '有人几分钟前还坐在这里。')")
open(W+'rooms.js','w').write(box[0])
box,r=mk(load('rooms_deep.js'))
r("area: 2, amb: 'inside', surface: 'stone', map: [11.4, 3.6, 6.4, 2.7]","calm: (g) => (g.flag('matron') ? 'inside' : 'lullaby'), area: 2, amb: 'inside', surface: 'stone', map: [11.4, 3.6, 6.4, 2.7]")
r("map: [7.4, 0.4, 4.2, 2.6]","map: [7.0, 0.4, 4.2, 2.6]")
r("    onEnter: async (g) => { if (!g.flag('matron')","    calm: (g) => (g.flag('matron') ? 'inside' : 'lullaby'),\n    onEnter: async (g) => { if (!g.flag('matron')")
r("a.x","a.x") if "a.x" in box[0] else None
open(W+'rooms_deep.js','w').write(box[0])
