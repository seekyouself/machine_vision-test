import * as THREE from 'three';
import { AREAS, PLAN } from './plan.js';
import { people, dismiss } from './actors.js';
import { World, Post } from './world.js';
import { ROOMS, START } from './rooms.js';
import { Player, wrap } from './player.js';
import { Enemy } from './enemies.js';
import { Input } from './input.js';
import { Audio } from './audio.js';
import { UI } from './ui.js';
import { Fx } from './fx.js';
import { ITEMS, WEAPONS, COMBINE, combineKey, condition, FILES, PLAYER } from './data.js';
import { built, paint, character, CHARACTER_KINDS, M } from './models.js';
import { testMenu } from './testmenu.js';
import { objective, way, unlocked, holds, boxed, lies } from './guide.js';
import { lastWords } from './story.js';
import { shed } from './plot.js';
import { ZONES } from './plan.js';

/** Saves of another version describe another town. */
const VERSION = 3, CLOCK = ['九月三十日　00:50', '九月三十日　01:20', '九月三十日　01:40', '九月三十日　02:40', '九月三十日　03:20', '九月三十日　03:50', '九月三十日　04:10', '九月三十日　04:45', '九月三十日　05:25'];
const KEY = 'blackwater.', clone = (o) => JSON.parse(JSON.stringify(o));
const store = { mem: {}, get(k) { try { return JSON.parse(localStorage.getItem(KEY + k)); } catch { return this.mem[k] ?? null; } }, set(k, v) { this.mem[k] = v; try { localStorage.setItem(KEY + k, JSON.stringify(v)); return true; } catch { return false; } } };
const FLOOR = ['地下', '一楼', '二楼', '三楼'];
const fresh = () => ({ v: VERSION, room: START.room, pos: START.pos, yaw: START.yaw, hp: PLAYER.hp, poison: false, inv: [{ id: 'knife', n: 1 }, null, null, null, null, null], equip: 0, box: [{ id: 'ribbon', n: 1 }], ring: [], evac: 0, flags: {}, rooms: {}, files: [], visited: {}, time: 0, saves: 0, kills: 0, shots: 0, hits: 0 });

class Game {
  constructor(root) {
    this.root = root; const r = (this.r = new THREE.WebGLRenderer({ antialias: false, powerPreference: 'high-performance' })); r.shadowMap.enabled = true; r.shadowMap.type = THREE.PCFSoftShadowMap; root.prepend(r.domElement);
    this.opt = { vol: 0.7, bright: 1, q: 1, more: false, ...store.get('opt') }; this.input = new Input(root); this.audio = new Audio(); this.input.onFirst = () => this.audio.start(); this.ui = new UI(this, root); this.fx = new Fx(); this.post = new Post(r); this.world = new World(r); this.world.g = this;
    this.enemies = []; this.hazards = []; this.shots = []; this.s = fresh(); this.hurtFx = 0; this.shakeV = 0; this.state = 'boot'; this.cheat = {}; this.lock = 0; this.waits = []; this.t = 0; addEventListener('resize', () => this.resize());
  }
  applyOptions() { this.audio.setVolume(this.opt.vol); this.post.mat.uniforms.bright.value = this.opt.bright; store.set('opt', this.opt); this.resize(); }
  resize() { const W = innerWidth, H = innerHeight, w = Math.min(W, H * 16 / 9) | 0, h = (w * 9 / 16) | 0; Object.assign(this.root.style, { width: w + 'px', height: h + 'px', fontSize: h / 45 + 'px' }); const k = [0.6, 1, Math.min(2, devicePixelRatio || 1)][this.opt.q]; this.r.setSize(w, h, false); this.r.domElement.style.width = '100%'; this.post.size(Math.max(2, w * k) | 0, Math.max(2, h * k) | 0); }
  async boot() {
    this.applyOptions(); const bar = document.querySelector('#load i'); await Promise.all([this.world.need('street').then(() => (bar.style.width = '40%')), paint()]);
    const now = ['player', 'shambler', 'worker', 'dog', 'runner', 'crawler']; for (const [i, k] of now.entries()) { character(k); bar.style.width = 50 + (i + 1) / now.length * 50 + '%'; await new Promise((r) => setTimeout(r)); }
    this.later = CHARACTER_KINDS.filter((k) => !built(k)); const more = () => { if (!this.later.length) return; if (this.state === 'title' || this.cut || this.ui.busy) character(this.later.shift()); setTimeout(more, 350); }; setTimeout(more, 1500);   // the rest while a menu is up
    this.player = new Player(this); document.querySelector('#load').remove(); let last = performance.now();
    const loop = (n) => { const dt = Math.min(0.05, (n - last) / 1000); last = n; if (!this.manual) this.frame(dt); requestAnimationFrame(loop); }; requestAnimationFrame(loop); this.title();
  }
  async title() {
    this.state = 'title'; this.audio.ambience('title'); this.s = fresh(); await this.world.need('street'); this.enter('street', [-3.2, -8.0], 0, true); this.player.rig.root.visible = false; this.world.setCam(this.world.def.cams.find((c) => c.plate === 'street') ?? this.world.def.cams[0]); await this.ui.fadeTo(0, 900);
    for (;;) { const c = await this.ui.title(); if (c === 0) return this.begin(fresh()); if (c === 1) { const s = await this.pickSave('load'); if (s) return this.begin(s); } if (c === 2) await this.ui.controls(); if (c === 3) await this.ui.settings(); }
  }
  async pickSave() { if (!this.saveList().some(Boolean)) return null; for (;;) { const i = await this.ui.slots('load'); if (i < 0) return null; const s = store.get('save' + i); if (!s || s.v === VERSION) return s; await this.ui.say(['这是旧版本留下的记录。', '城里的路已经改了，这份记录读不了。请开始新游戏。']); } }
  async begin(s) { this.lock++; this.waits = []; await this.ui.fadeTo(1, 500); this.s = clone(s); this.s.files = this.s.files.filter((k) => FILES[k]); await this.world.need(s.room); this.player.reset(); this.player.rig.root.visible = true; this.player.equipModel(); this.enter(s.room, s.pos, s.yaw); this.state = 'play'; this.retry = s.retry ? s : null; this.fight = null; await this.ui.fadeTo(0, 700); this.lock--; if (!s.time) this.place(this.s.room); if (!s.time || s.retry) { this.lock++; try { await this.world.def.onEnter?.(this); } finally { this.lock--; } } }

  // ---- rooms
  /** pos is a place, or the id of the door she comes through; null is the middle of the room. */
  enter(id, pos, yaw, title) {
    if (this.fight?.id !== 'reaper1') this.fight = null; this.s.room = id; if (!title) this.s.visited[id] = 1; const R = (this.s.rooms[id] ??= { taken: {}, en: {} }), def = ROOMS[id]; this.world.scene?.traverse((o) => { if (o.isLight && o.shadow) o.shadow.dispose?.(); });
    this.world.load(id, this.s); if (!Array.isArray(pos)) { const d = def.doors.find((q) => q.id === pos), b = def.bounds; [pos, yaw] = d ? [d.arr, d.yaw] : [this.world.nearest((b[0] + b[2]) / 2, (b[1] + b[3]) / 2), yaw ?? 0]; } else if (!this.world.floor(...pos)) { const t = def.spots.find((s) => s.id === 'type')?.stand; pos = t ?? this.world.nearest(...pos); }       // saved before the room was rebuilt
    const sc = this.world.scene; this.fx.reset(sc); this.hazards = []; this.shots = []; this.movers = []; sc.add(this.player.rig.root); this.enemies = [];
    if (!title) { for (const e of def.enemies ?? []) if (!R.en[e.id]?.gone && (R.en[e.id] || (!e.hidden && (!e.when || this.flag(e.when))))) { const q = new Enemy(this, e, R.en[e.id]); if (R.en[e.id] && !q.def.pool && !this.world.floor(q.pos.x, q.pos.z)) { const [x, z] = this.world.nearest(q.pos.x, q.pos.z); q.pos.set(x, this.world.floorY(x, z), z); } this.enemies.push(q); } for (const it of def.items ?? []) if (lies(this, id, it)) this.world.addItem(it); shed(this, id); def.arrange?.(this); }
    this.player.grab = null; this.ui.struggle(false); this.player.place(pos[0], pos[1], yaw); if (title) this.actors = []; else people(this, id, pos, yaw ?? 0); this.world.focus = this.player.pos; this.world.updateCamera(this.player.pos, true); this.goalT = 0; if (!title) this.audio.ambience(this.enemies.some((e) => e.def.boss && !e.dead) ? 'boss' : def.calm?.(this) ?? def.amb); for (let i = 0; i < 20; i++) this.player.pose(0.05, {});
  }
  leave() { const R = this.s.rooms[this.s.room]; for (const e of this.enemies) R.en[e.id] = e.save(); }
  /** The later lot of this room, now. */
  wakeLater() { for (const e of this.world.def.enemies) if (e.id[0] === 'l') this.spawn(e.id); }
  /** Off the stage for good, without dying. */
  drop(e) { if (this.player.grab === e) { this.player.grab = null; this.ui.struggle(false); } e.rig.root.removeFromParent(); this.enemies = this.enemies.filter((q) => q !== e); delete this.s.rooms[this.s.room].en[e.id]; }
  sweep() { for (const e of [...this.enemies]) if (!e.def.boss) this.drop(e); for (const e of this.world.def.enemies) if (!e.hidden) this.s.rooms[this.s.room].en[e.id] ??= { kind: e.kind, x: e.pos[0], z: e.pos[1], yaw: 0, hp: 0, dead: true, gone: true }; }
  /** Where a fight can be started again from: the room as it is now, health not below 60. */
  mark() { this.leave(); const s = clone(this.s); for (const e of this.world.def.enemies) if (e.hidden) delete s.rooms[s.room].en[e.id]; s.pos = [this.player.pos.x, this.player.pos.z]; s.yaw = this.player.yaw; s.hp = Math.max(60, s.hp); s.retry = 1; const need = 24 - s.inv.concat(s.box).reduce((n, q) => n + (q?.id === 'ammo9' ? q.n : (q?.mag ?? 0) + (q?.id === 'shells' ? q.n * 4 : q?.id === 'ammo44' ? q.n * 8 : 0)), 0); if (need > 0 && !this.flag('aid_' + this.fight.id)) { this.setFlag('aid_' + this.fight.id); s.flags['aid_' + this.fight.id] = 1; this.put(this.s.inv, 'ammo9', need, 0, true); this.put(s.inv, 'ammo9', need, 0, true); this.ui.hint('门边有一盒子弹'); } this.retry = s; }
  maxHp() { return this.flag('infected') && !this.flag('vaccine') && !this.flag('eased') ? 75 : PLAYER.hp; }
  /** Time and place, once for every district. */
  place(id) { const z = ROOMS[id].zone; if (this.flag('zone' + z)) return; this.setFlag('zone' + z); this.ui.banner(CLOCK[z], ZONES[z]); }
  spawn(id) { const sp = this.world.def.enemies.find((e) => e.id === id); if (this.enemies.some((e) => e.id === id)) return; const e = new Enemy(this, sp, sp.hidden ? null : { kind: sp.kind }); delete this.s.rooms[this.s.room].en[id]; e.awake = true; e.set('chase'); this.enemies.push(e); }
  /** Runs fn when the clock has moved on by s seconds. */
  setTimer(s, fn) { this.waits.push([this.t + s, fn]); }
  /** A scene seen from another camera. */
  async cine(plate, s, fn) { const w = this.world, see = (p) => { w.pin = p; w.updateCamera(this.player.pos, true); }; this.lock++; see(plate); try { await fn?.(); await this.wait(s); } finally { see(null); this.lock--; } }
  async useDoor(d) {
    const twins = this.world.def.doors.filter((q) => q.at && Math.hypot(q.at[0] - d.at[0], q.at[1] - d.at[1]) < 0.02), P = twins.find((q) => q.id === this.pickDoor); this.pickDoor = null;   // one lift door, several floors
    if (P) d = P; else if (twins.length > 1) { const L = twins.map((q) => [q, AREAS[ROOMS[q.back].map && PLAN[q.back].area].split(' ').pop()]).sort((a, b) => FLOOR.indexOf(b[1]) - FLOOR.indexOf(a[1])), i = await this.ui.choice('去哪一层？', [...L.map((q) => q[1]), '算了']); if (!L[i]) return; d = L[i][0]; this.audio.play('power'); }
    const D = this.world.def, no = D.sealed?.(this, d); if (no) { this.audio.play('locked'); return this.ui.say([].concat(no)); }
    if (await D.onTry?.(this, d)) return;
    if (d.flag && !this.flag(d.flag)) { this.setFlag('saw_' + d.id); this.audio.play('locked'); return this.ui.say([].concat(d.lockMsg)); }
    if (d.bolt && !this.flag(d.bolt)) { this.setFlag(d.bolt); this.audio.play('unlock'); await this.ui.say([].concat(d.boltMsg)); }
    if (d.key && !this.flag('door_' + d.id)) {
      if (!holds(this, d.key)) { this.setFlag('saw_' + d.id); this.audio.play('locked'); return this.ui.say([...[].concat(d.lockMsg), ...(boxed(this, d.key) ? [`你把${ITEMS[d.key].name}放在储物箱里了。`] : [])]); }
      const I = ITEMS[d.key]; this.audio.play('unlock'); this.setFlag('door_' + d.id); await this.ui.say([].concat(d.useMsg ?? (/卡$/.test(I.name) ? '绿灯亮了。' : `用${I.name}打开了门锁。`)));
      if (!I.keep && this.has(d.key) && !Object.values(ROOMS).some((R) => R.doors.some((q) => q.key === d.key && !this.flag('door_' + q.id)))) { this.take(d.key); if (I.ring) this.ui.hint(`${I.name}用不着了，留在这里`); } await D.onDoor?.(this, d); return;
    }
    await D.onDoor?.(this, d); D.leave?.(this);
    this.lock++; this.leave(); await this.ui.fadeTo(1, 220); await Promise.all([this.world.need(d.to.room), this.doorCut(d.style ?? 'wood')]); this.enter(d.to.room, d.id); this.player.inv = 1; await this.ui.fadeTo(0, 350); this.place(d.to.room); try { await this.world.def.onEnter?.(this); } finally { this.lock--; }
  }
  /** The classic loading door: a pre-rendered door swinging open in the dark. */
  async doorCut(style) {
    if (this.fast) return;
    if (style === 'walk') { for (let i = 0; i < 3; i++) { this.audio.step(this.world.def.surface, false); await this.wait(0.36); } return; }                 // open street to open street: only the footsteps carry over
    const lab = style === 'lab'; this.cut = { t: 0, style }; this.ui.doorFrame(style, 0); this.audio.play(lab ? 'labdoor' : 'door'); await this.ui.fadeTo(0, 180); await this.wait(1.75); await this.ui.fadeTo(1, 220); this.cut = null; this.ui.doorOff(); this.audio.play(lab ? 'labshut' : 'slam');
  }
  wait(s) { return this.fast ? Promise.resolve() : new Promise((r) => this.waits.push([this.t + s, r])); }

  // ---- interaction
  /** Whatever can be touched from here, best first: [distance, kind, thing]. */
  reach() {
    const p = this.player, f = { x: p.pos.x + Math.sin(p.yaw) * 0.5, z: p.pos.z + Math.cos(p.yaw) * 0.5 }, D = this.world.def, R = this.s.rooms[this.s.room], near = (a, r) => { const d = Math.min(Math.hypot(a[0] - f.x, a[1] - f.z), Math.hypot(a[0] - p.pos.x, a[1] - p.pos.z) + 0.1); return d < r ? d : Infinity; };
    const fits = (i) => i.file || this.fits(i.item, i.n), id = this.s.room, first = (c) => (c[2].live ? 3 : /^see\d/.test(c[2].id) ? 0.5 : c[1] !== 'item' ? 1 : fits(c[2]) ? 2 : 0);   // what does not fit must not stand in the way of a door or a valve
    return [...(D.items ?? []).filter((i) => lies(this, id, i)).map((i) => [near(i.at ?? [i.pos[0], i.pos[2]], 0.62), 'item', i]), ...D.doors.map((d) => [near(d.at, d.r ?? 0.75), 'door', d]), ...(D.spots ?? []).map((s) => [near(s.at, s.r), 'spot', s]).filter((c) => !c[2].if || c[2].if(this))].filter((c) => c[0] < Infinity).sort((a, b) => first(b) - first(a) || a[0] - b[0]);
  }
  async interact() {
    const cand = this.reach(), R = this.s.rooms[this.s.room]; if (!cand.length || this.lock) return; const [, kind, o] = cand[0], id0 = this.s.room; this.lock++;
    try { if (kind === 'door') await this.useDoor(o); else if (kind === 'spot') await o.run(this); else await this.pickup(o, R); if (this.s.room === id0) for (const i of this.world.def.items) if (i.if) lies(this, id0, i) ? this.world.addItem(i) : this.world.removeItem(i.id); } finally { this.lock--; this.goalT = 0; }
  }
  /** A few times a second: what is next, which way it lies, and what is within reach. */
  direct(dt) {
    if ((this.goalT -= dt) > 0) return; this.goalT = 0.15; const o = objective(this), id = this.s.room; this.goal = o; if (o.text !== this.s.goal) { this.s.goal = o.text; this.ui.goalToast(o.text); }
    // the picture stays clean: the arrow comes when she has got nowhere for a minute, or when asked for
    const mark = `${o.text}|${Object.keys(this.s.visited).length}|${Object.keys(this.s.flags).length}|${this.s.rooms[id] ? Object.keys(this.s.rooms[id].taken).length : 0}|${id === this.path?.[1]?.room}`; if (mark !== this.lost?.mark) this.lost = { mark, t: 0 }; else if (!this.lock) this.lost.t += 0.15; this.ask = Math.max(0, (this.ask ?? 0) - 0.15); const lead = this.opt.more || this.ask > 0 || this.lost.t > 60;
    this.path = way(this, id, o.room); const here = o.room === id, D = this.world.def, door = this.path?.[0]?.door ?? (here && o.door && D.doors.find((d) => d.id === o.door)), it = here && o.item && !this.s.rooms[id]?.taken[o.item] && D.items.find((i) => i.id === o.item), sp = here && o.spot && D.spots.find((s) => s.id === o.spot);
    const boss = this.enemies.some((e) => e.def.boss && !e.dead); { const P = this.player.pos, near = this.enemies.reduce((n, e) => n + (!e.dead && e.awake && !e.def.boss && !e.held && ['chase', 'charge', 'ready', 'leap', 'lunge', 'swipe', 'aim', 'load', 'grab'].includes(e.mode) && Math.hypot(e.pos.x - P.x, e.pos.z - P.z) < 9 ? (e.def.gun || e.def.speed > 1.5 ? 1.5 : 1) : 0), 0); this.fear = near >= 2.5 ? 4 : Math.max(0, (this.fear ?? 0) - 0.15); this.audio.hunted(this.fear > 0 && !boss && !D.safe && !this.player.deadT); } this.world.mark(!lead || boss ? null : door ? door.at : it ? (it.mark ??= [it.pos[0], it.pos[2]]) : sp ? sp.at : null, door ? 2.2 : it ? it.pos[1] + 0.62 : 1.9);
    const c = this.lock || this.player.deadT || this.player.grab || this.player.aimT > 0 ? null : this.reach()[0]; let t = '';
    if (c) { const [, k, q] = c; if (k === 'item') t = q.file ? '查看文件' : `拾取　${ITEMS[q.item].name}`; else if (k === 'spot') t = q.id === 'type' ? '录音机' : q.id === 'box' ? '储物箱' : q.label ?? '调查'; else { const shut = !unlocked(this, q), n = this.s.visited[q.to.room] ? ROOMS[q.to.room].name : '门'; t = n + (shut && this.flag('saw_' + q.id) ? '<i>锁着</i>' : '') + (q === door && lead ? '<u>◆</u>' : ''); } }
    // prompts teach each kind of thing three times and then keep quiet
    const T = (this.s.taught ??= {}), kind = c?.[1], show = t && (lead || (T[kind] ?? 0) < 3 || T.now === c[2].id); if (show && !lead && T.now !== c[2].id) { T[kind] = (T[kind] ?? 0) + 1; T.now = c[2].id; } if (!t) T.now = null; this.ui.prompt(show ? t : '');
  }
  async pickup(o, R) {
    this.player.pick = 0.01; this.player.pickLow = !(o.pos?.[1] - this.player.pos.y > 0.45); await this.wait(0.35); if (o.file) { this.audio.play('slot'); await this.readFile(o.file); this.addFile(o.file); R.taken[o.id] = 1; this.world.removeItem(o.id); return; }
    if (!(await this.ui.pickup(o.item, o.n ?? 1))) return; if (await this.give(o.item, o.n ?? 1)) { R.taken[o.id] = 1; this.world.removeItem(o.id); this.audio.play('pick'); await this.world.def.onTake?.(this, o); }
  }
  readFile(id) { return this.ui.read(id); }
  addFile(id) { if (!this.s.files.includes(id)) this.s.files.push(id); }
  async itemBox() { await this.ui.itemBox(); this.player.equipModel(); }
  /** Saving is speaking: a statement for the record, on a blank tape. */
  async typewriter() {
    if (this.s.evac > 0) return this.ui.say(['没有时间了。']);
    if (!this.count('ribbon')) return this.ui.say(['一台录音机。', '有空白磁带的话，就能在这里把经过录下来。']); if ((await this.ui.choice('用一盘空白磁带录口供？', ['开始录', '算了'])) !== 0) return; const i = await this.ui.slots('save'); if (i < 0) return; const ok = this.save(i); this.audio.play('record'); await this.ui.say([ok ? '“我是艾琳·沃克，黑水市警局。现在的情况是……”' : '浏览器不允许保存数据，这次记录只在关闭页面前有效。', ...(ok ? ['进度已记录。'] : [])]); this.audio.play('recstop');
  }
  save(i) { this.take('ribbon', 1); this.leave(); const s = this.s; s.saves++; s.pos = [this.player.pos.x, this.player.pos.z]; s.yaw = this.player.yaw; s.date = Date.now(); delete s.retry; return store.set('save' + i, clone(s)); }
  saveList() { return Array.from({ length: 8 }, (_, i) => { const s = store.get('save' + i); return s && { old: s.v !== VERSION, room: s.room, goal: s.goal, name: ROOMS[s.room]?.name ?? s.room, time: this.clock(s.time), saves: s.saves, date: new Date(s.date).toLocaleString('zh-CN', { month: 'numeric', day: 'numeric', hour: '2-digit', minute: '2-digit' }) }; }); }
  clock(t) { const p = (n) => String(n | 0).padStart(2, '0'); return `${p(t / 3600)}:${p((t / 60) % 60)}:${p(t % 60)}`; }

  // ---- inventory
  flag(f) { return !!this.s.flags[f]; } setFlag(f) { this.s.flags[f] = 1; }
  count(id) { return this.s.inv.reduce((n, s) => n + (s?.id === id ? s.n : 0), 0); } has(id) { return this.s.ring.includes(id) || this.count(id) > 0; }
  fits(id, n = 1) { const I = ITEMS[id]; return !!I.ring || I.type === 'worn' || !this.put(clone(this.s.inv), id, I.type === 'weapon' ? 1 : n, 0, true); }
  equipped() { return this.s.equip == null ? null : this.s.inv[this.s.equip]; }
  equip(i) { this.s.equip = i; this.player.reload = 0; this.player.equipModel(); }
  put(list, id, n, mag, max) { const I = ITEMS[id]; if (I.stack) for (const s of list) if (s?.id === id && s.n < I.stack) { const k = Math.min(n, I.stack - s.n); s.n += k; n -= k; if (!n) return 0; } while (n > 0) { let i = list.findIndex((s) => !s); if (i < 0) { if (max) return n; i = list.length; } const k = I.type === 'weapon' ? 1 : Math.min(n, I.stack ?? 1); list[i] = { id, n: k, ...(I.type === 'weapon' && WEAPONS[id].mag ? { mag } : {}) }; n = I.type === 'weapon' ? 0 : n - k; } return 0; }
  async give(id, n = 1) { if (id === 'pouch') { while (this.s.inv.length < PLAYER.pouch) this.s.inv.push(null); this.setFlag('got_pouch'); await this.ui.say(['她把腰包系在腰上。', '能多带两样东西了。']); return true; } if (ITEMS[id].ring) { if (!this.has(id)) this.s.ring.push(id); if (id === 'red') this.take('blue'); if (id === 'gold') this.take('red'); this.setFlag('got_' + id); return true; } const gun = ITEMS[id].type === 'weapon', trial = clone(this.s.inv); if (this.put(trial, id, gun ? 1 : n, gun ? n : 0, true)) { this.audio.play('deny'); await this.ui.say(['身上放不下了。可以把东西存进储物箱。']); return false; } this.s.inv = trial; this.setFlag('got_' + id); return true; }
  take(id, n = 1) { this.s.ring = this.s.ring.filter((k) => k !== id); for (let i = 0; i < this.s.inv.length && n > 0; i++) { const s = this.s.inv[i]; if (s?.id !== id) continue; const k = Math.min(n, s.n); s.n -= k; n -= k; if (!s.n) { this.s.inv[i] = null; if (this.s.equip === i) this.s.equip = null; } } }
  toBox(i) { const s = this.s.inv[i]; this.put(this.s.box, s.id, s.n, s.mag, false); this.s.inv[i] = null; if (this.s.equip === i) this.s.equip = null; return true; }
  fromBox(j) { const s = this.s.box[j], t = clone(this.s.inv), left = this.put(t, s.id, s.n, s.mag, true); if (left === s.n) return false; this.s.inv = t; if (left) s.n = left; else this.s.box.splice(j, 1); return true; }
  loadGun(gi, ai) { const g = this.s.inv[gi], a = this.s.inv[ai], W = WEAPONS[g.id]; if (W.ammo !== a.id || g.mag >= W.mag) return false; const k = Math.min(W.mag - g.mag, a.n); g.mag += k; a.n -= k; if (!a.n) this.s.inv[ai] = null; this.audio.play('reload'); return true; }
  finishReload(it) { const W = WEAPONS[it.id], k = Math.min(W.mag - it.mag, this.count(W.ammo)); it.mag += k; this.take(W.ammo, k); }
  combine(a, b) { const A = this.s.inv[a], B = this.s.inv[b]; if (!A || !B || a === b) return false; if (WEAPONS[A.id]?.ammo) return this.loadGun(a, b); if (WEAPONS[B.id]?.ammo) return this.loadGun(b, a); const r = COMBINE[combineKey(A.id, B.id)]; if (r) { const T = clone(this.s.inv); for (const i of [a, b]) if (!--T[i].n) T[i] = null; if (T[b]) { if (this.put(T, r, 1, 0, true)) return false; } else T[b] = { id: r, n: 1 }; this.s.inv = T; return true; } if (A.id === B.id && ITEMS[A.id].stack) { const k = Math.min(A.n, ITEMS[A.id].stack - B.n); B.n += k; A.n -= k; if (!A.n) this.s.inv[a] = null; return k > 0; } return false; }
  useHeal(i) { const s = this.s.inv[i], I = ITEMS[s.id]; if (!(I.heal && this.s.hp < this.maxHp()) && !(I.cure && this.s.poison)) return false; this.s.hp = Math.min(this.maxHp(), this.s.hp + (I.heal ?? 0)); if (I.cure) this.s.poison = false; if (!--s.n) this.s.inv[i] = null; return true; }
  /** Everything in front within five metres stands blind for a while; whoever has hold of her lets go. */
  useFlash() { if (!this.count('flash')) return false; this.take('flash'); const P = this.player; this.audio.play('blast'); this.fx.flash(P.pos.clone().setY(P.pos.y + 1.5)); this.shake(0.4); for (const e of this.enemies) { const x = e.pos.x - P.pos.x, z = e.pos.z - P.pos.z, d = Math.hypot(x, z); if (e.dead || e.under || e.held || e.def.blind || d > 5 || (d > 1 && Math.abs(wrap(Math.atan2(x, z) - P.yaw)) > 1.3)) continue; if (P.grab === e) e.release(); e.stagger(e.def.boss ? 2 : 3); } return true; }
  useSedative() { this.take('sedative'); this.setFlag('eased'); this.s.hp = PLAYER.hp; this.audio.play('heal'); return true; }

  // ---- combat helpers
  /** A pressure bottle goes off: everything near it is hurt, the player included. */
  explode(id) {
    const q = this.world.props[id]; if (!q) return; const [x, z] = q.pos, y = this.world.floorY(x, z), R = this.s.rooms[this.s.room]; (R.props ??= {})[id] = 1; this.world.removeProp(id); this.audio.play('blast'); this.shake(1); this.fx.blast(new THREE.Vector3(x, y, z)); this.hurtFx = Math.max(this.hurtFx, 0.12);
    for (const e of [...this.enemies]) { if (e.dead) continue; const dx = e.pos.x - x, dz = e.pos.z - z, d = Math.hypot(dx, dz); if (d < 3.0) e.hurt(230 * (1 - d / 4.2), { zone: 'body', dir: { x: dx / (d || 1), z: dz / (d || 1) }, weapon: 'blast', poise: 400, dist: d }); else if (e.def.blind) e.wake({ x, z }); }
    const P = this.player, d = Math.hypot(P.pos.x - x, P.pos.z - z); if (d < 2.3) P.damage(Math.round(34 * (1 - d / 3.2))); for (const [k, p] of Object.entries(this.world.props)) if (Math.hypot(p.pos[0] - x, p.pos[1] - z) < 1.6) setTimeout(() => this.world.props[k] && this.explode(k), this.fast ? 0 : 160);
  }
  noise(p, r) { if (!r) return; for (const e of this.enemies) if (Math.hypot(e.pos.x - p.x, e.pos.z - p.z) < r) e.wake(); }
  shake(a) { this.shakeV = Math.min(1, this.shakeV + a); }
  spit(e, to) { const m = new THREE.Mesh(new THREE.SphereGeometry(0.09, 10, 8), M('#8a9a30', 0.2, 0, '#2c3408')), a = e.rig?.b.barb ? e.rig.b.jaw.getWorldPosition(new THREE.Vector3()) : e.pos.clone().setY(e.pos.y + 1.45), T = 0.62; m.position.copy(a); this.world.scene.add(m); this.shots.push({ m, t: 0, T, v: new THREE.Vector3((to.x - a.x) / T, (to.y + 0.9 - a.y) / T + 4.9 * T, (to.z - a.z) / T) }); }
  async gameOver() { this.lock++; await this.wait(2.6); await this.ui.fadeTo(1, 1400); for (;;) { const again = this.retry, c = (await this.ui.dead(!!again)) - (again ? 1 : 0); if (c < 0) { this.lock--; return this.begin(again); } if (c === 0) { const s = await this.pickSave(); if (!s) continue; this.lock--; return this.begin(s); } this.lock--; return this.title(); } }
  async ending(how) { this.lock++; try { this.audio.ambience('title'); const [here, dawn] = lastWords(this, how); await this.ui.say(here); await this.ui.fadeTo(1, 1200); this.audio.play('chain'); await this.wait(0.8); await this.ui.say(dawn); const s = this.s; await this.ui.ended(how === 'b' ? '举拳' : this.flag('aired') ? '七个' : '两个', `用时 ${this.clock(s.time)}　　击倒 ${s.kills}　　命中率 ${s.shots ? Math.round(Math.min(1, s.hits / s.shots) * 100) : 0}%　　口供 ${s.saves} 盘`); } finally { this.lock--; } this.title(); }
  async pauseMenu() { for (let c = 0; ;) { c = await this.ui.pause(c); if (c <= 0) return; if (c === 1) await this.ui.controls(); if (c === 2) await this.ui.settings(); if (c === 3) { if (await testMenu(this)) return; continue; } if (c === 4) { this.lock++; await this.ui.fadeTo(1, 400); this.lock--; return this.title(); } } }

  // ---- frame
  update(dt) {
    this.input.poll(); this.t += dt; this.dt = dt; const run = this.state === 'play' && !this.ui.busy; this.waits = this.waits.filter(([t, r]) => (this.t >= t ? (r(), false) : true));
    if (this.cut) { this.cut.t += dt; this.ui.doorFrame(this.cut.style, (this.cut.t - 0.25) / 1.7); }
    if (run) {
      const P = this.player, idle = this.lock > 0;
      if (!idle) { this.s.time += dt; if (this.fight) this.fight.t += dt; this.fever(dt); if (!P.deadT && !P.grab) { if (this.input.pressed('inv')) this.ui.inventory(0); else if (this.input.pressed('map')) this.ui.inventory(2); else if (this.input.pressed('pause')) this.pauseMenu(); } if (this.input.pressed('lead')) { this.ask = 6; this.goalT = 0; if (this.goal) this.ui.goalToast(this.goal.text); } if (this.input.pressed('debug')) testMenu(this); }
      if (!this.ui.busy && this.movers?.length) { for (const m of this.movers) m.step(dt); this.movers = this.movers.filter((m) => !m.gone); }
      if (!this.ui.busy) {
        if (!idle || P.deadT || P.pick) P.update(dt, this.input); else P.pose(dt, {}); if (!idle || P.deadT) for (const e of [...this.enemies]) e.update(dt); else for (const e of this.enemies) if (!e.held) e.pose(dt);   // held still by a scene they go on breathing, and stay on the floor
        this.hazards = this.hazards.filter((h) => { h.t -= dt; if (Math.hypot(h.x - P.pos.x, h.z - P.pos.z) < h.r && !idle) { h.k = (h.k ?? 0) + dt; if (h.k > 0.5) { h.k = 0; P.damage(h.dps * 0.5, { dot: true, poison: h.poison }); } } return h.t > 0; });
        this.shots = this.shots.filter((s) => { s.t += dt; s.v.y -= 9.8 * dt; s.m.position.addScaledVector(s.v, dt); const y = this.world.bedY(s.m.position.x, s.m.position.z), hit = s.m.position.distanceTo(P.pos.clone().setY(P.pos.y + 1)) < 0.5; if (hit || s.m.position.y < y + 0.05) { this.audio.play('splash'); this.fx.blood(s.m.position, { x: 0, z: 0 }, 14, '#6a7a1c'); if (hit) P.damage(13, { poison: true }); else { this.fx.pool(s.m.position.x, y, s.m.position.z, 0.8, '#5a6a18', false); this.hazards.push({ x: s.m.position.x, z: s.m.position.z, r: 0.5, t: 3, dps: 6 }); } s.m.removeFromParent(); return false; } return true; });
      }
      const c = condition(this.s.hp); if (c.k === 1 && !P.deadT && (this.hb = (this.hb ?? 0) - dt) < 0) { this.hb = 1.05; this.audio.play('heart'); }
      this.volt = Math.max(0, (this.volt ?? 0) - dt); if (this.s.evac > 0 && !idle && !P.deadT && !this.s.hold) this.evacuate(dt); if (!idle && !P.deadT) this.world.def.onStep?.(this);
      this.ui.updateHud(); this.fx.tick(dt); this.world.updateCamera(this.player.pos, false, dt); this.direct(dt);
    }
    if (this.state === 'play') for (const a of this.actors ?? []) a.step(dt); if (!run || this.lock) this.ui.prompt(''); this.world.tick(dt, this.t); this.hurtFx = Math.max(0, this.hurtFx - dt * 1.4); this.white = Math.max(0, (this.white ?? 0) - dt * 0.8); this.post.mat.uniforms.bright.value = this.opt.bright * (1 + 14 * this.white * this.white); this.shakeV *= Math.exp(-dt * 7); if (!this.ui.busy) this.input.flush();
  }
  /** The needle in her shoulder: a cough now and then, which the blind one hears. */
  fever(dt) { if (this.maxHp() === PLAYER.hp) return; this.s.hp = Math.min(this.s.hp, this.maxHp()); if ((this.coughT = (this.coughT ?? 30) - dt) > 0) return; this.coughT = 25 + Math.random() * 15; this.audio.play('hurt'); this.ui.hint('她咳了一声'); for (const e of this.enemies) if (e.def.blind && Math.hypot(e.pos.x - this.player.pos.x, e.pos.z - this.player.pos.z) < 5) e.wake(); }
  /** The minute hand of the last floor: doors and scenes do not count. */
  evacuate(dt) { const a = Math.ceil(this.s.evac); this.s.evac -= dt; if (Math.ceil(this.s.evac) !== a && (a % 30 === 1 || a < 11)) this.audio.play(a < 11 ? 'type' : 'alarm'); if (this.s.evac <= 0 && this.s.evac > -1) { this.s.evac = 0; this.audio.play('splash'); this.shake(1); this.cheat.god ? (this.s.evac = 300) : this.player.damage(9999); } }
  /** A blow that lands stops the clock for a few hundredths of a second. */
  frame(dt) { if (this.freeze > 0) { this.freeze -= dt; dt *= 0.06; } this.update(dt); this.draw(); }
  draw() {
    const u = this.post.mat.uniforms; u.t.value = (this.t * 60 % 97) | 0; u.hurt.value = Math.min(1, this.hurtFx + (this.state === 'play' && condition(this.s.hp).k === 1 ? 0.22 + Math.sin(this.t * 6) * 0.08 : this.maxHp() < PLAYER.hp ? 0.12 : 0));
    if (this.cut) return; const c = this.world.camera, plate = !!this.world.plate, q = c.quaternion.clone();
    if (this.shakeV > 0.01 && !plate) { c.rotateX((Math.random() - 0.5) * this.shakeV * 0.05); c.rotateZ((Math.random() - 0.5) * this.shakeV * 0.05); } this.r.domElement.style.transform = plate && this.shakeV > 0.01 ? `translate(${(Math.random() - 0.5) * this.shakeV * 14}px,${(Math.random() - 0.5) * this.shakeV * 14}px) scale(1.01)` : this.lens(); this.post.render(this.world.scene, c, plate ? this.world.look : null); c.quaternion.copy(q);
  }
  dismiss() { return dismiss(this); }
  /** In a scene the picture is enlarged slowly towards whoever is speaking; otherwise it stands still. */
  lens() {
    const F = this.focus, Z = (this.zoom ??= { x: 0.5, y: 0.5, k: 1 }); if (!F && Z.k < 1.002) { Z.x = Z.y = 0.5; Z.k = 1; return ''; } let x = 0.5, y = 0.5, k = 1;
    if (F) { const rig = F.who === '艾琳' ? this.player.rig : F.who === '杰森' || F.who === '梅' ? this.actors?.find((a) => a.who === (F.who === '梅' ? 'mei' : 'jason'))?.rig : F.who ? this.enemies.find((e) => !e.dead && e.kind.startsWith('kane'))?.rig : null; k = 1.05;
      if (rig?.b.head) { const c = this.world.camera, p = rig.b.head.getWorldPosition(this.eye ??= new THREE.Vector3()), d = p.distanceTo(c.position); p.y -= 0.16; p.project(c); if (p.z < 1 && Math.abs(p.x) < 0.95 && Math.abs(p.y) < 0.95) { x = p.x / 2 + 0.5; y = 0.5 - p.y / 2; k = Math.max(1.06, Math.min(1.75, d / 3.4)); } } }
    const s = 1 - Math.exp(-(this.dt ?? 0.016) * (F ? 2.4 : 6)); Z.x += (x - Z.x) * s; Z.y += (y - Z.y) * s; Z.k += (k - Z.k) * s; const m = (Z.k - 1) / 2, f = (v) => Math.max(-m, Math.min(m, (0.5 - v) * Z.k)) * 100; return `translate(${f(Z.x).toFixed(2)}%,${f(Z.y).toFixed(2)}%) scale(${Z.k.toFixed(4)})`;
  }
  debug() { const W = this.world; if (this.dbg) { this.dbg.removeFromParent(); this.dbg = null; return; } const g = (this.dbg = new THREE.Group()), L = new THREE.LineBasicMaterial({ color: '#0f0', depthTest: false }), Y = new THREE.LineBasicMaterial({ color: '#ff0', depthTest: false }); for (const c of W.cols) { const m = new THREE.LineSegments(new THREE.EdgesGeometry(new THREE.BoxGeometry(c.hw * 2, Math.min(c.h, 2), c.hd * 2)), L); m.position.set(c.x, Math.min(c.h, 2) / 2, c.z); m.rotation.y = Math.atan2(c.s, c.c); g.add(m); } const ring = (a, r) => { const m = new THREE.LineLoop(new THREE.BufferGeometry().setFromPoints(Array.from({ length: 24 }, (_, i) => new THREE.Vector3(Math.cos(i / 3.82) * r, 0.05, Math.sin(i / 3.82) * r))), Y); m.position.set(a[0], W.floorY(...a), a[1]); g.add(m); }; for (const d of W.def.doors) ring(d.at, d.r ?? 0.75); for (const s of W.def.spots ?? []) ring(s.at, s.r); for (const i of W.def.items ?? []) ring(i.at ?? [i.pos[0], i.pos[2]], 0.62); W.scene.add(g); }
}
Game.prototype.enemyClass = Enemy;
const g = new Game(document.querySelector('#stage')); window.__g = g; g.rooms = ROOMS; g.items = ITEMS; g.objective = () => objective(g); g.way = (a, b) => way(g, a, b); g.boot().catch((e) => { document.querySelector('#load')?.append(' 出错了：' + e.message); throw e; });
