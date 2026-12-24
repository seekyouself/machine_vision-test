SRC='/home/user/machine_vision-test/game/web/src/'
def ed(f,*rs):
    t=open(SRC+f).read()
    for a,b in rs:
        assert t.count(a)==1,(f,t.count(a),a[:80]); t=t.replace(a,b)
    open(SRC+f,'w').write(t)
open(SRC+'standin.js','w').write('''// Stand-ins for figures and item pictures that are not finished yet. When the last one is in, drop this file and its three uses (rooms.js, art.js, main.js).
const KIND = { rider: 'brute', riot: 'cop', knocker: 'tyrant' }, ICON = { clockKey: 'chiefKey', weightFish: 'crank', weightLamp: 'fuse', weightAnchor: 'valveWheel', liftKey: 'theatreKey', form: 'ribbon', signedForm: 'ribbon', vial: 'serum' };
/** Rooms ask for a kind; whatever the enemy table does not know yet becomes its nearest relative. */
export const standInKinds = (rooms, enemies) => { for (const r of Object.values(rooms)) for (const e of r.enemies ?? []) if (!enemies[e.kind]) e.kind = KIND[e.kind] ?? 'shambler'; };
export const standInArt = (art) => { for (const [id, as] of Object.entries(ICON)) art[id] ??= art[as]; };
''')
ed('rooms.js',("import { CUTS } from './story.js';","import { LOWER } from './rooms_lower.js';\nimport { PALACE } from './rooms_palace.js';\nimport { UPPER } from './rooms_upper.js';\nimport { LAB_A } from './rooms_lab_a.js';\nimport { LAB_B } from './rooms_lab_b.js';\nimport { CUTS } from './story.js';\nimport { ENEMIES } from './data.js';\nimport { standInKinds } from './standin.js';"),
 ("  ...CITY,\n};","  ...CITY, ...LOWER, ...PALACE, ...UPPER, ...LAB_A, ...LAB_B,\n};\nstandInKinds(ROOMS, ENEMIES);"))
t=open(SRC+'art.js').read(); t=t.replace("export const DOORS","standInArt(ART);\nexport const DOORS",1); i=t.index('import '); t=t[:i]+"import { standInArt } from './standin.js';\n"+t[i:]; open(SRC+'art.js','w').write(t)
ed('data.js',("export const PLAYER = {","/** What the band on her wrist opens, dimmest first: flag, colour, whose it is. */\nexport const BANDS = [['band', '#ffb03a', '运输'], ['subject', '#3fd8d0', '受试者'], ['warden', '#ff3b2c', '项目负责人']];\nexport const PLAYER = {"),
 ("  radio: { name:","  band: { name: '权限手环', type: 'worn', desc: '绿道的门禁手环，摘不下来。门圈是什么颜色，手环上就得有什么颜色。' },\n  radio: { name:"))
# -------------------------------------------------------------------------------------------------- world
ed('world.js',
 ("zn: { value: 0.5 }, near: { value: NEAR }, far: { value: FAR }, gain: { value: 1 } }","zn: { value: 0.5 }, near: { value: NEAR }, far: { value: FAR }, gain: { value: 1 }, eye: { value: new THREE.Vector3() }, rx: { value: new THREE.Vector3() }, ry: { value: new THREE.Vector3() }, rz: { value: new THREE.Vector3() }, bed: { value: [0, 1, 2, 3].map(() => new THREE.Vector2()) }, lit: { value: new THREE.Vector4() } }"),
 ("uniform float zn, near, far, gain; varying vec2 vUv;","uniform float zn, near, far, gain; uniform vec3 eye, rx, ry, rz; uniform vec2 bed[4]; uniform vec4 lit; varying vec2 vUv;"),
 ("gl_FragColor = vec4(texture2D(map, vUv).rgb * gain, 0.0); }`","vec3 c = texture2D(map, vUv).rgb * gain; vec2 q = vUv * 2.0 - 1.0;\n      if (dot(lit, lit) > 0.0) { float z = (eye + (rz + rx * q.x + ry * q.y) / inv).z, k = 0.0; for (int i = 0; i < 4; i++) k += lit[i] * smoothstep(bed[i].x - 0.35, bed[i].x + 0.35, z) * (1.0 - smoothstep(bed[i].y - 0.35, bed[i].y + 0.35, z)); c *= mix(vec3(1.0), vec3(3.0, 2.5, 3.5), k); }   // grow lights, laid over a picture taken in the dark\n      gl_FragColor = vec4(c, 0.0); }`"),
 ("this.cam = null; this.camAge = 9; this.guide = null;","this.cam = null; this.camAge = 9; this.guide = null; this.pin = null;"),
 ("this.def.build(k, state);\n    const q = (this.plate","const [bx0, bz0, bx1, bz1] = this.def.bounds, kx = this.def.build; kx.call(this.def, k, state);\n    const q = (this.plate"),
 ("for (const [x0, z0, x1, z1, y] of this.def.catchers) {","if (!this.def.catchers) this.floorCatcher(bx0, bz0, bx1, bz1); for (const [x0, z0, x1, z1, y] of this.def.catchers ?? []) {"),
 ("  addProp(p) {","""  /** Shadows on a floor with steps and slopes: a fine sheet laid over floorY. */
  floorCatcher(x0, z0, x1, z1) {
    const n = Math.ceil((x1 - x0) / 0.2), m = Math.ceil((z1 - z0) / 0.2), g = new THREE.PlaneGeometry(x1 - x0, z1 - z0, n, m); g.rotateX(-Math.PI / 2); g.translate((x0 + x1) / 2, 0, (z0 + z1) / 2); const p = g.attributes.position; for (let i = 0; i < p.count; i++) p.setY(i, this.floorY(p.getX(i), p.getZ(i)) + 0.02); g.computeVertexNormals();
    const s = new THREE.Mesh(g, overlay(new THREE.ShadowMaterial({ opacity: 0.68, polygonOffset: true, polygonOffsetFactor: -4, polygonOffsetUnits: -40 }))); s.receiveShadow = true; this.scene.add(s);
  }
  /** Dim or restore the picture; light parts of it by depth (four strips along z). */
  gain(v) { this.plate.material.uniforms.gain.value = v; }
  beds(at, lit) { const u = this.plate.material.uniforms; at.forEach((b, i) => u.bed.value[i].set(...b)); u.lit.value.set(...lit); }
  addProp(p) {"""),
 ("  updateCamera(p, force, dt = 0) {\n","  updateCamera(p, force, dt = 0) {\n    if (this.pin) { const c = this.def.cams.find((q) => q.plate === this.pin); return this.cam !== c && this.setCam(c); }   // a scene, or the second half of a fight, holds the camera\n"),
 ("cams = this.def.cams, now =","cams = this.def.cams.filter((c) => !c.cine), now ="),
 ("this.camera.updateProjectionMatrix(); this.camera.updateMatrixWorld(true);","this.camera.updateProjectionMatrix(); this.camera.updateMatrixWorld(true);\n    const u = this.plate?.material.uniforms; if (u) { const t = Math.tan(this.camera.fov * Math.PI / 360); this.camera.matrixWorld.extractBasis(u.rx.value, u.ry.value, u.rz.value); u.rx.value.multiplyScalar(t * ASPECT); u.ry.value.multiplyScalar(t); u.rz.value.negate(); u.eye.value.copy(this.camera.position); }\n   "),
)
# -------------------------------------------------------------------------------------------------- main
ed('main.js',
 ("import { FIRST_WORDS, LAST_WORDS } from './story.js';","import { FIRST_WORDS, LAST_WORDS, CUTS } from './story.js';"),
 ("const KEY = 'hollinbay.',","/** Saves of another version describe another town. */\nconst VERSION = 2;\nconst KEY = 'hollinbay.',"),
 ("({ v: 1,","({ v: VERSION,"),
 ("flags: {}, rooms: {}, files: [], visited: {}, time: 0, saves","ring: [], evac: 0, flags: {}, rooms: {}, files: [], visited: {}, time: 0, saves"),
 ("this.world = new World(r);","this.world = new World(r); this.world.g = this;"),
 ("const i = await this.ui.slots('load'); return i < 0 ? null : store.get('save' + i); }","for (;;) { const i = await this.ui.slots('load'); if (i < 0) return null; const s = store.get('save' + i); if (!s || s.v === VERSION) return s; await this.ui.say(['这是旧版本留下的记录。', '城里的路已经改了，这份记录读不了。请开始新游戏。']); } }"),
 ("if (!e.hidden || R.en[e.id]) this.enemies.push","if (R.en[e.id] || (!e.hidden && (!e.when || this.flag(e.when)))) this.enemies.push"),
 ("this.world.addItem(it); }\n","this.world.addItem(it); def.arrange?.(this); }\n"),
 ("  async useDoor(d) {\n","  /** Runs fn when the clock has moved on by s seconds. */\n  setTimer(s, fn) { this.waits.push([this.t + s, fn]); }\n  /** A scene seen from another camera. */\n  async cine(plate, s, fn) { const w = this.world, see = (p) => { w.pin = p; w.updateCamera(this.player.pos, true); }; this.lock++; see(plate); try { await fn?.(); await this.wait(s); } finally { see(null); this.lock--; } }\n  async useDoor(d) {\n    const no = this.world.def.sealed?.(this, d); if (no) { this.audio.play('locked'); return this.ui.say(no); }\n"),
 ("if (!still && (await this.ui.choice(","if (!still && ITEMS[d.key].ring) { if (!ITEMS[d.key].keep) this.take(d.key); } else if (!still && (await this.ui.choice("),
 ("near(s.at, s.r), 'spot', s])]","near(s.at, s.r), 'spot', s]).filter((c) => !c[2].when || this.flag(c[2].when))]"),
 ("fits = (i) => i.file || !this.put(clone(this.s.inv), i.item, ITEMS[i.item].type === 'weapon' ? 1 : i.n ?? 1, 0, true)","fits = (i) => i.file || this.fits(i.item, i.n)"),
 ("  async typewriter() {\n","  async typewriter() {\n    if (this.s.evac > 0) return this.ui.say(['没有时间了。']);\n"),
 ("return s && { room: s.room,","return s && { old: s.v !== VERSION, room: s.room,"),
 ("has(id) { return this.count(id) > 0; }","has(id) { return this.s.ring.includes(id) || this.count(id) > 0; }\n  fits(id, n = 1) { const I = ITEMS[id]; return !!I.ring || !this.put(clone(this.s.inv), id, I.type === 'weapon' ? 1 : n, 0, true); }"),
 ("  async give(id, n = 1) { const gun","  async give(id, n = 1) { if (ITEMS[id].ring) { if (!this.has(id)) this.s.ring.push(id); this.setFlag('got_' + id); return true; } const gun"),
 ("  take(id, n = 1) { for","  take(id, n = 1) { this.s.ring = this.s.ring.filter((k) => k !== id); for"),
 ("await this.ui.say(LAST_WORDS(this));","await this.ui.say([...(this.flag('answered') ? CUTS.end_a.slice(2) : CUTS.end_b), ...LAST_WORDS(this)]);"),
 ("this.volt = Math.max(0, (this.volt ?? 0) - dt);","this.volt = Math.max(0, (this.volt ?? 0) - dt); if (this.s.evac > 0 && !idle && !P.deadT) this.evacuate(dt);"),
 ("  /** A blow that lands stops","  /** The minute hand of the last floor: doors and scenes do not count. */\n  evacuate(dt) { const a = Math.ceil(this.s.evac); this.s.evac -= dt; if (Math.ceil(this.s.evac) !== a && (a % 5 === 1 || a < 11)) this.audio.play(a < 11 ? 'type' : 'alarm'); if (this.s.evac <= 0) { this.s.evac = 0; this.audio.play('splash'); this.shake(1); this.cheat.god ? (this.s.evac = 45) : this.player.damage(9999); } }\n  /** A blow that lands stops"),
)
ed('data.js',("clockKey: { name: '上弦钥匙', type: 'key', ring: true,","clockKey: { name: '上弦钥匙', type: 'key', ring: true, keep: true,"),)
# -------------------------------------------------------------------------------------------------- guide
ed('guide.js',
 ("id === id","id === id") if False else ("got = (g, ...ids) => ids.some((id) => g.flag('got_' + id)","got = (g, ...ids) => ids.some((id) => g.flag('got_' + id)"),
)
t=open(SRC+'guide.js').read(); i=t.index('export function way('); e=t.index('/** What is left')
t=t[:i]+'''export function way(g, from, to) {
  if (from === to) return []; const best = {}, prev = {}, open = new Set(), node = (id, at) => { const s = ROOMS[id].split; return s && !g.flag(s.flag) ? id + '#' + s.side(...at) : id; }, room = (n) => n.split('#')[0];   // a room cut in two counts as two until its shutters are up
  const p = g.player?.pos, S = node(from, p ? [p.x, p.z] : [0, 0]); best[S] = 0; open.add(S); let T = null;
  while (open.size) {
    const id = [...open].reduce((a, b) => (best[a] <= best[b] ? a : b)); open.delete(id); if (room(id) === to) { T = id; break; }
    for (const d of ROOMS[room(id)].doors) { if (!d.to || node(room(id), d.at) !== id) continue; const n = node(d.to.room, d.to.pos), c = best[id] + (d.flag === 'never' ? 900 : unlocked(g, d) ? 1 : d.key && (!d.flag || g.flag(d.flag)) && g.has(d.key) ? 1.2 : 40); if (c < (best[n] ?? Infinity)) { best[n] = c; prev[n] = { from: id, door: d }; open.add(n); } }
  }
  if (!T) return null; const out = []; for (let r = T; r !== S; r = prev[r].from) out.unshift({ room: room(prev[r].from), door: prev[r].door }); return out;
}
'''+t[e:]
open(SRC+'guide.js','w').write(t)
