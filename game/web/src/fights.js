// The nine big fights. Each entry sits on top of what plot.js says about the room: start on entering, a clock while it runs, things to use, an end.
// g.fight holds what belongs to the fight that is going on: id, t (seconds since it began), and whatever it counts.
import * as THREE from 'three';
import { CUTS } from './story.js';
import { Actor } from './actors.js';
import { ACTS, VENTS, dist, mesh, metal, first, grant, boss, hold, release, tint, proto, travel, across } from './acts.js';

const say = (g, ...t) => g.ui.say(t), ghost = (id, kind) => ({ id, kind, hidden: true, when: 'never' }), at = (g, id) => g.world.def.spots.find((s) => s.id === id)?.at ?? [0, 0];
/** Begins a fight: a point to come back to after death, the room empty of everyone else, the music. */
async function begin(g, id, lines, opt = {}) {
  g.fight = { id, t: 0, ...opt }; const tell = lines && first(g, 'seen_' + id); g.mark(); if (opt.empty) g.sweep(); g.lock++; try { if (tell) await g.ui.say(Object.assign([...lines], { cut: true })); } finally { g.lock--; } g.audio.ambience('boss');
}
/** On the third rail: anywhere along the track where the room has one, else near the marked place. */
const onRail = (g, p, slack = 0) => { const r = at(g, 'rail'), b = g.world.def.bounds; return !g.world.def.raw ? dist(p, ...r) < 2.4 + slack : b[2] - b[0] > b[3] - b[1] ? Math.abs(p.z - r[1]) < 1.7 + slack : Math.abs(p.x - r[0]) < 1.7 + slack; };
const end = (g, amb) => { g.fight = null; g.retry = null; g.audio.ambience(amb ?? g.world.def.amb); };
const fighting = (g, id) => g.fight?.id === id;
const locked = (id, ...t) => (g) => (fighting(g, id) ? t : null);
/** Something that takes n pulls; what has been done stays done. */
async function pull(g, key, n, t) { const F = g.fight, v = (F[key] = Math.min(n, (F[key] ?? 0) + 1)); g.audio.play('chain'); g.ui.hint(`${t}　${v} / ${n}`); await g.wait(0.7); return v >= n; }
/** Waits for the charge; says so when it is not there yet. */
const ready = (g, key, s, t) => { const F = g.fight, left = (F[key] ?? -1) - F.t; if (left > 0) { g.audio.play('deny'); g.ui.hint(`${t}　${Math.ceil(left)}`); return false; } F[key] = F.t + s; return true; };
/** Holds the boss still for s seconds; k is what a bullet is worth meanwhile, a knife always counts for 45. */
function freeze(g, e, s, k, colour, each, look) { if (e.held) release(e); if (colour) tint(e, colour, 0.5); const until = g.t + s; e.set('stagger'); e.stagLen = s; e.look2 = look; hold(g, e, (n, h) => proto(e).hurt.call(e, k && h.weapon === 'knife' ? 45 : n * k, { ...h, poise: 0 }), (dt) => { e.calm = 0; e.t = Math.min(e.t + dt, s * 0.5); e.pose(dt); each?.(dt); if (g.t > until) { release(e); if (colour) tint(e); e.set('chase'); } }); }


/** The burnt vest drops off him and lies there. */
function travelOff(g, e) { const m = new THREE.Mesh(new THREE.CylinderGeometry(0.22, 0.21, 0.34, 18, 1, true, -1, 2), new THREE.MeshStandardMaterial({ color: '#1c2230', roughness: 0.8, side: THREE.DoubleSide })); m.position.copy(e.pos).add(new THREE.Vector3(0, 1.3, 0)); m.castShadow = true; g.world.scene.add(m); g.audio.play('fall'); let v = 0, room = g.s.room; const fall = () => { if (g.s.room !== room) return; v += 0.33; m.position.y -= v / 30; m.rotation.x -= 0.10; if (m.position.y > e.pos.y + 0.08) g.setTimer(1 / 30, fall); else { m.position.y = e.pos.y + 0.06; m.rotation.set(-Math.PI / 2, 0, 0.4); } }; fall(); }
export const FIGHTS = {
  // 1 ---- 购物中心：甩开他
  m_ring2: {
    enemies: [ghost('boss', 'reaper')],
    spots: [0, 1, 2].map((i) => ({ id: 'roller' + i, label: '卷帘按钮', run: async (g) => {
      if (!fighting(g, 'reaper1')) return say(g, '消防卷帘的按钮。'); const F = g.fight, used = (F.used ??= [0, 0, 0]); if (used[i] > 1) return g.ui.hint('卷帘卡住了'); used[i]++; g.audio.play('chain'); g.ui.hint('卷帘落下来了'); const p = at(g, 'roller' + i);
      const e0 = boss(g), here = { x: p[0], z: p[1] }, n0 = e0 && g.world.route(here, e0.pos), L = n0 && Math.hypot(n0.x - p[0], n0.z - p[1]), k = L ? Math.min(1.9, L * 0.6) / L : 0, m0 = g.world.nearest(p[0] + (k ? (n0.x - p[0]) * k : 0), p[1] + (k ? (n0.z - p[1]) * k : 0)), w = across(g.world, ...m0);   // it comes down on his side of the button
       g.setTimer(1.6, () => { if (g.s.room === 'm_ring2') { g.audio.play('slam'); g.shake(0.5); } });
      travel(g, { size: [0.16, 2.6, w.len], yaw: w.a, from: [w.x, 3.9, w.z], to: [w.x, 1.3, w.z], T: 1.6, stay: 4, back: true, fall: true, mat: metal('#6b7074', 0.55, 0.7), on: (e, falling) => { if (!e.def.boss || e.held || !fighting(g, 'reaper1')) return; freeze(g, e, 4, 0.2, null, null, 'brace'); F.stops = (F.stops ?? 0) + 1; g.audio.play('roar'); g.ui.hint(falling ? '卷帘压住了他' : '卷帘挡住了他'); } });
    } })),
    hooks: {
      onEnter: async (g) => {
        if (g.flag('reaper1') && boss(g)) g.drop(boss(g));
        if (!g.flag('got_chipA') || !g.flag('got_chipB') || g.flag('reaper1') || fighting(g, 'reaper1')) return; const again = g.flag('seen_reaper1'); if (!again) { g.audio.play('ice'); g.shake(1); } await begin(g, 'reaper1', CUTS.reaper1, { empty: true, stops: 0 }); g.audio.play('roar'); g.spawn('boss'); g.ui.hint('甩开他');
      },
      sealed: (g, d) => (fighting(g, 'reaper1') && d.back === 'm_bridge' ? ['大厅的卷帘落着，锁灯是红的。'] : null),
      onKneel: (g) => { if (fighting(g, 'reaper1')) g.fight.stops++; },
      onStep: async (g) => { const F = g.fight; if (!fighting(g, 'reaper1') || (F.stops < 3 && F.t < 75)) return; end(g, 'boss'); g.setFlag('reaper1'); g.audio.play('unlock'); g.ui.hint('连廊大厅的锁灯变绿了'); },
    },
  },
  m_bridge: { hooks: { sealed: (g, d) => (g.flag('reaper1') && !g.flag('twoKeys') && g.has('chipA') && g.has('chipB') && d.back === 'm_ring2' ? ['卷帘在身后落下来了。他在外面一下一下地抬。'] : null) } },

  // 2 ---- 电视台：清理队
  tv_stud: {
    enemies: ['c0', 'c1', 'c2', 'c3'].map((id) => ghost(id, 'cleaner')),
    spots: [{ id: 'lights', x: 0, label: '灯光总控', run: (g) => { const F = g.fight; if (!fighting(g, 'squad')) return say(g, '三区灯光的开关。'); const free = g.flag('battery') && (F.free ?? 0) < 2 && (F.off ?? -1) > F.t - 22; if (free) { F.free = (F.free ?? 0) + 1; F.off = -1; } if (!ready(g, 'off', 22, '灯光还在复位')) return; F.dark = F.t + 12; g.audio.play('power'); g.ui.hint('灯灭了。他们看不见两步以外'); } },
      { id: 'mic', x: 1, label: '话筒', run: async (g) => { const F = g.fight; if (!fighting(g, 'squad')) return say(g, '主播台的话筒还开着。'); const i = await g.ui.choice('在哪一边放脚步声？', ['左边喇叭', '右边喇叭', '算了']); if (i > 1 || !ready(g, 'mic', 15, '带子在倒回去')) return; const b = g.world.def.bounds, q = { x: i ? b[2] - 1.2 : b[0] + 1.2, z: (b[1] + b[3]) / 2 }, e = g.enemies.filter((k) => !k.dead && k.def.gun).sort((a, c) => dist(a.pos, q.x, q.z) - dist(c.pos, q.x, q.z))[0]; if (e) e.lure = { ...q, t: F.t + 7 }; g.audio.step('stone', true); g.ui.hint('有人过去看了'); } }],
    tick(w) { const F = w.g?.fight; if (w.g?.s.room === 'tv_stud') w.gain(F?.dark > F?.t ? 0.3 : 1); },
    hooks: {
      sealed: locked('squad', '门从外面顶住了。'),
      onEnter: async (g) => { if (!g.flag('radio') || g.flag('tvSquad')) return; await begin(g, 'squad', ['凯恩（喇叭）：找出来。带子要，人不要。'], { empty: true }); const n = g.flag('aired') ? 4 : 3; g.spawn('c0'); g.spawn('c1'); g.fight.n = n; g.fight.came = 2; },
      onStep: async (g) => {
        const F = g.fight; if (!fighting(g, 'squad')) return; let live = g.enemies.filter((e) => e.def.gun && !e.dead).length; if (F.came < F.n && (live < 2 || F.t > 12 * (F.came - 1))) { g.spawn('c' + F.came++); g.audio.play('slam'); g.ui.hint('又有人从东边进来了'); live++; } if (!F.friend && F.came === F.n && live && live < 2) { F.friend = true; g.ui.hint('杰森从布景后面开了枪'); const b = g.world.def.bounds, [jx, jz] = g.world.nearest(b[0] + 1.6, b[1] + 1.6), J = new Actor(g, 'jason', jx, jz, 0.8); g.actors.push(J); for (let i = 0; i < 3; i++) g.setTimer(0.5 + i * 1.5, () => { const e = g.enemies.filter((q) => !q.dead && q.def.gun).sort((x, y) => dist(x.pos, jx, jz) - dist(y.pos, jx, jz))[0]; if (!e || !g.actors.includes(J)) return; J.aim = e; g.setTimer(0.4, () => g.actors.includes(J) && !e.dead && g.world.sees(J.pos, e.pos) && J.fire()); }); for (const e of g.enemies) if (!e.dead) e.lure = { x: b[0] + 1.2, z: b[1] + 1.2, t: F.t + 5 }; }
        if (live) return; end(g); g.setFlag('tvSquad'); g.lock++; try { await g.wait(1.5); await g.ui.say(CUTS.jason2); await grant(g, 'gateTape'); await grant(g, 'smg', 30); await grant(g, 'ammo9', 30); await say(g, '升降台沉了下去。', '东侧走廊尽头，往地下室的门露出来了。'); } finally { g.lock--; }
      },
    },
  },

  // 3 ---- 地铁站：第三轨
  subway: {
    enemies: [ghost('boss', 'reaper2')],
    spots: [{ id: 'breaker', x: 0, o: 'phone', label: '总闸', run: async (g) => {
      const F = g.fight; if (!fighting(g, 'reaper2')) return say(g, '第三轨的总闸。送电十秒，冷却十五秒。'); const e = boss(g), r = at(g, 'rail'); if (g.world.def.raw ? onRail(g, g.player.pos) : dist(g.player.pos, ...r) < 1.7) return g.ui.hint('你自己站在轨道上'); if (!ready(g, 'volt', 15, '总闸在冷却')) return; g.audio.play('zap'); F.live = F.t + 2; if (!e || !onRail(g, e.pos)) return g.ui.hint('轨道上没有人'); const T = Math.max(5, 3 + dist(g.player.pos, ...at(g, 'remote')) / 2.2); F.hits = (F.hits ?? 0) + 1; F.caught = F.t + T; let k = 0; freeze(g, e, T, 0.3, '#bfe0ff', (dt) => { if ((k -= dt) < 0) { k = 0.12; g.fx.arc(e.pos); } }, 'shock'); if (F.hits > 1) { if (e.rig.vest?.visible) { e.rig.vest.visible = false; travelOff(g, e); } e.speedUp = 1.18; g.ui.hint('快去按车厢遥控箱'); } else g.ui.hint('电住他了');
    } }, { id: 'remote', x: 1, by: 'breaker', label: '车厢遥控箱', run: async (g) => { const F = g.fight; if (!fighting(g, 'reaper2')) return say(g, '车厢的检修遥控箱。'); if (!(F.hits > 1)) return g.ui.hint('他还站得太稳'); if (!(F.caught > F.t)) return g.ui.hint('要在他被电住的时候'); g.audio.play('chain'); g.audio.play('slam'); g.shake(1); const e = boss(g), r = at(g, 'rail'), b = g.world.def.bounds, long = b[2] - b[0] > b[3] - b[1]; g.lock++; try { travel(g, { size: long ? [6, 2.7, 2.3] : [2.3, 2.7, 6], from: long ? [b[0] - 4, 1.35, r[1]] : [r[0], 1.35, b[1] - 4], to: long ? [e.pos.x + 1, 1.35, r[1]] : [r[0], 1.35, e.pos.z + 1], T: 0.9, stay: 60, mat: metal('#3b4a4e', 0.55, 0.5) }); await g.wait(0.7); g.audio.play('slam'); g.shake(1); if (e.held) release(e); g.drop(e); } finally { g.lock--; } end(g); g.setFlag('reaper2'); await g.wait(1); await g.ui.say(CUTS.badge); await say(g, '挡墙边有一只工具箱。'); await grant(g, 'spray'); await grant(g, 'shells', 4); } },
    { id: 'rail', x: 2, by: 'breaker', far: 4.5, bare: true, label: '第三轨', run: (g) => say(g, '第三轨。七百五十伏。') }],
    build(k) { this.arc = k.lamp(0, 0.5, 0, '#8fd0ff', 0, { dist: 7 }); },
    tick(w, dt, t) { const F = w.g?.fight, s = this.spots?.find((q) => q.id === 'rail'); if (!s?.at) return; this.arc.position.set(s.at[0], 0.5, s.at[1]); this.arc.intensity = F?.id === 'reaper2' ? (F.live > F.t ? 60 + 60 * Math.random() : 9 + 4 * Math.sin(t * 5)) : 0; },
    hooks: {
      sealed: locked('reaper2', '他挡在那边。'),
      onEnter: async (g) => { if (!g.flag('moved') || g.flag('reaper2')) return; await begin(g, 'reaper2', CUTS.reaper2_in, { empty: true, on: (p) => onRail(g, p) }); g.spawn('boss'); g.ui.hint('引他踩上第三轨，再合总闸'); },
      onFist: async (g) => { if (fighting(g, 'reaper2') && first(g, 'cut_fist')) g.ui.hint(CUTS.fist.join('　'), 4500); },
    },
  },

  // 4 ---- 公园：低吼的那只
  park: {
    enemies: [ghost('boss', 'alpha'), ...[0, 1, 2, 3, 4].map((i) => ghost('p' + i, 'dog'))],
    spots: [{ id: 'horn', x: 0, o: 'truck', label: '卡车喇叭', run: (g) => { if (!fighting(g, 'pack')) return say(g, '军用卡车。喇叭还能响。'); if (!ready(g, 'horn', 20, '电瓶在回充')) return; g.audio.play('horn'); for (const e of g.enemies) if (!e.dead) e.stagger(3); g.ui.hint('狗都停住了'); } },
      { id: 'brake', by: 'horn', label: '手刹', run: (g) => { const F = g.fight; if (!fighting(g, 'pack')) return say(g, '卡车停在斜坡上，手刹拉着。'); if (F.rolled) return g.ui.hint('卡车已经撞上水塔了'); const e = boss(g); if (!e || dist(e.pos, ...at(g, 'horn')) > 4) return g.ui.hint('它不在卡车前面'); F.rolled = true; g.audio.play('slam'); g.shake(1); e.hurt(300, { zone: 'body', dir: { x: 0, z: 1 }, weapon: 'blast', poise: 400, dist: 1 }); } },
      ...[0, 1].map((i) => ({ id: 'drum' + i, x: 1 + i, o: ['bench', 'statue'][i], label: '油桶', run: (g) => { const F = g.fight; if (!fighting(g, 'pack')) return say(g, '半桶柴油，旁边有打火机。'); if (F['drum' + i]) return g.ui.hint('烧完了'); F['drum' + i] = F.t + 25; g.audio.play('gas'); g.ui.hint('火光里它们不敢扑'); } }))],
    build(k) { this.fires = [0, 1].map(() => k.lamp(0, 1.2, 0, '#ff9a40', 0, { dist: 8 })); },
    tick(w, dt, t) { const F = w.g?.fight; this.fires?.forEach((l, i) => { const s = this.spots.find((q) => q.id === 'drum' + i); if (!s?.at) return; l.position.set(s.at[0], 1.2, s.at[1]); l.intensity = F?.['drum' + i] > F?.t ? 60 + 14 * Math.sin(t * 17) : 0; }); },
    hooks: {
      sealed: (g, d) => (fighting(g, 'pack') ? ['雾里有东西围着你转。'] : null),
      onEnter: async (g) => { await (first(g, 'cut_camp') ? g.ui.say(CUTS.camp) : null); if (g.flag('pack') || !g.flag('missile') || !g.flag('got_wireCutter')) return; await begin(g, 'pack', ['雾更浓了。', '左边有一声低吼。右边的草动了。'], { empty: true, sent: 2 }); g.spawn('p0'); g.spawn('p1'); },
      onStep: async (g) => {
        const F = g.fight; if (!fighting(g, 'pack')) return; const e = boss(g), down = g.enemies.filter((q) => q.kind === 'dog' && q.dead).length; if (!F.boss && (down > 1 || F.t > 40)) { F.boss = true; F.howl = F.t + 9; g.audio.play('roar'); g.spawn('boss'); g.ui.hint('低吼的那只出来了'); }
        if (e && F.t > F.howl) { F.howl = F.t + 16; if (e.hp > 130 && F.sent < 5 && g.enemies.filter((q) => q.kind === 'dog' && !q.dead).length < 2 && !['leap', 'ready'].includes(e.mode)) { e.stagger(2.4); e.look2 = 'howl'; e.open = F.t + 2.4; g.audio.play('scream'); g.ui.hint('它在嚎。胸口露出来了'); g.spawn('p' + F.sent++); } }
        for (const i of [0, 1]) if (F['drum' + i] > F.t) for (const q of g.enemies) if (!q.dead && dist(q.pos, ...at(g, 'drum' + i)) < 2.4 && !(q.dazzled > F.t)) { q.dazzled = F.t + 5; q.stagger(2); }
      },
      onKill: async (g, e) => { if (e.id !== 'boss' || !fighting(g, 'pack')) return; end(g); g.setFlag('pack'); g.sweep(); g.lock++; try { await g.wait(2); await say(g, '雾里最后一声低吼。没有别的声音回答它。', '项圈上挂着一把弹药箱的钥匙。'); await grant(g, 'ammo44', 4); await grant(g, 'herbG'); } finally { g.lock--; } },
      onTry: async (g, d) => { if (d.back !== 'quay' || g.flag('quayOpen')) return false; if (!g.flag('missile') || !g.flag('pack')) return false; if (!g.has('wireCutter')) { await say(g, '网上没有电了。剪子不在手上。'); return true; } g.take('wireCutter'); g.setFlag('quayOpen'); g.audio.play('chain'); await say(g, '网丝一根一根地断。', '剪子卡在最后一根上，就留在那儿了。'); return true; },
    },
  },

  // 5 ---- 水族馆：古斯塔夫
  q_tank: {
    enemies: [ghost('boss', 'sturgeon')],
    spots: [...['一', '二', '三'].map((q, i) => ({ id: 'sluice' + i, x: '排水阀' + q, label: '排水阀', run: async (g) => { const F = g.fight; if (!fighting(g, 'gustav')) return say(g, '主水箱的排水阀。'); if (F['v' + i] >= 3) return g.ui.hint('已经开到底了'); if (await pull(g, 'v' + i, 3, '排水阀')) { F.level = [0, 1, 2].filter((k) => F['v' + k] >= 3).length; g.audio.play('splash'); g.ui.hint(F.level > 2 ? '水排空了。去合电网' : F.level > 1 ? '水位降了一档　2 / 3　它够不到岸了' : '水位降了一档　1 / 3'); } } })),
      { id: 'grid', x: '电网开关', label: '电网开关', run: (g) => { const F = g.fight; if (!fighting(g, 'gustav')) return say(g, '池底维护电网的开关。'); if (!(F.level > 2)) return g.ui.hint('水太深，电网自动断开'); if (F.burnt) return g.ui.hint('保险烧断了。只能下到池底去'); if (!ready(g, 'volt', 18, '电网在充能')) return; const e = boss(g); F.shocks = (F.shocks ?? 0) + 1; g.audio.play('zap'); g.shake(0.4); e?.shock(220); if (F.shocks > 1) { F.burnt = true; g.ui.hint('保险烧断了。它的背甲打不穿，从台阶下到池底去'); } } }],
    /** The pool of the great hall is whatever the room file says under `arena`. Three valves take the water down in three steps. Its floor belongs to the room:
     *  shut off by the water, and the arena once it is dry. Three stages: round the water, at the switch, and among the columns on the bottom. */
    build(k) {
      const { basin: R, columns = [], cover = [] } = this.raw.arena, X = (R.x0 + R.x1) / 2, Z = (R.z0 + R.z1) / 2, inside = this.raw.walk.filter((q) => q[0] > R.x0 && q[1] > R.z0 && q[2] < R.x1 && q[3] < R.z1).sort((a, b) => (b[2] - b[0]) * (b[3] - b[1]) - (a[2] - a[0]) * (a[3] - a[1]))[0];
      this.basin = { x: X, z: Z, a: (R.x1 - R.x0) / 2 - 0.5, b: (R.z1 - R.z0) / 2 - 0.5, top: R.top, y: R.top, bed: R.bed, open: false, floor: inside.map((v, i) => v + (i < 2 ? 0.6 : -0.6)), posts: [...columns.map(([x, z, r]) => [x, z, r, r]), ...cover.map(([x, z, w, d]) => [x, z, w / 2, d / 2])] };
      for (const [x, z, r] of columns) k.solid(x, z, r * 2, r * 2, 6); for (const [x, z, w, d] of cover) k.solid(x, z, w, d, 1.1);
      const w = (this.water = new THREE.Mesh(new THREE.PlaneGeometry(R.x1 - R.x0, R.z1 - R.z0), new THREE.MeshStandardMaterial({ color: '#123c44', roughness: 0.15, metalness: 0.4, transparent: true, opacity: 0.86 }))); w.rotation.x = -Math.PI / 2; w.position.set(X, R.top, Z); k.scene.add(w); this.gate = null; this.lv = null;
    },
    tick(w, dt) { const F = w.g?.fight, l = w.g?.flag('boss_aqua') ? 3 : F?.level ?? 0; this.lv = (this.lv ?? l) + Math.max(-dt * 0.5, Math.min(dt * 0.5, l - (this.lv ?? l))); const B = this.basin, i = Math.min(2, this.lv | 0), Y = [0, 1, 2, 3].map((q) => B.top + (B.bed + 0.03 - B.top) * q / 3); if (w.nav) dam(this, w, this.lv < 2.98); this.basin.y = Y[i] + (Y[i + 1] - Y[i]) * (this.lv - i); this.water.position.y = this.basin.y; this.water.visible = this.lv < 2.98; },
    hooks: {
      sealed: locked('gustav', '水密门关着。它在水里跟着你。'), /** Water stops bullets, and so do the plates on its back: only from the pool floor does she get under them. */
      shield: (g, e) => (e.mode === 'stun' ? 1.5 : !(g.fight?.level > 2) ? 0.3 : g.player.pos.y < -1 ? 1 : 0.35),
      onEnter: async (g) => { if (g.flag('boss_aqua')) return; await begin(g, 'gustav', ['水下有一道很长的影子，贴着玻璃看她。', '它在等人喂食。'], { level: 0 }); { const e = g.spawn('boss') ?? boss(g), B = g.world.def.basin; e?.pos.set(B.x, 0, B.z); } g.ui.hint('三个阀门都打开，水排空了再合电网'); },
      onKill: async (g, e) => { if (e.id !== 'boss') return; end(g); g.setFlag('boss_aqua'); g.lock++; try { await g.wait(2.5); await say(g, '池底露出一块牌子，是萨拉斯的字：', '“古斯塔夫，别怕。”', '侧门的锁开了。'); } finally { g.lock--; } },
    },
  },

  // 6 ---- 天桥：撑六十秒
  q_sky: {
    enemies: [ghost('boss', 'reaper2')],
    hooks: {
      sealed: (g) => (g.flag('infected') ? null : ['门锁着。', '他站在中间。']),
      onEnter: async (g) => { if (g.flag('infected')) return; await begin(g, 'sky', CUTS.ambush, { cut: 0, knocks: 0 }); g.spawn('boss'); g.ui.hint('撑住。杰森在砸门'); },
      onKneel: (g) => { const F = g.fight; if (fighting(g, 'sky') && F.cut < 24) { F.cut += 8; } },
      /** Falling here is not the end: the needle comes sooner, that is all. */
      onDown: (g) => { if (!fighting(g, 'sky')) return false; g.fight.fell = true; return true; },
      onStep: async (g) => {
        const F = g.fight; if (!fighting(g, 'sky')) return; const t = F.t + F.cut; if (t > 20 * (F.knocks + 1) && F.knocks < 2) { F.knocks++; for (let i = 0; i < 3 + F.knocks * 2; i++) g.audio.knock(i * 0.35 / F.knocks); g.ui.hint('门外的砸门声更近了'); } if (t < 60 && !F.fell) return;
        const e = boss(g), fell = F.fell; g.lock++; try { if (e?.held) release(e); if (g.player.grab) g.player.grab = null; await g.wait(0.8); g.audio.play('scream'); g.setFlag('infected'); await g.ui.say(CUTS.infected); if (e) g.drop(e); if (fell) g.s.hp = 20; else { g.s.hp = Math.min(g.s.hp, g.maxHp()); await say(g, '杰森塞给她一支急救针。'); await grant(g, 'spray'); } } finally { g.lock--; } end(g);
      },
    },
  },

  // 7 ---- 医院：诺拉
  h_chem: {
    enemies: [ghost('boss', 'nora')],
    spots: [{ id: 'centrifuge', x: '离心机', label: '离心机', run: async (g) => {
      if (g.flag('vaccine')) return say(g, '离心机空了，盖子开着。'); const F = g.fight; if (fighting(g, 'nora')) { if (F.on) return g.ui.hint(`离心机在转　第 ${F.seg + 1} 段`); F.on = true; F.run = 0; g.audio.play('centrifuge'); return g.ui.hint('重新启动了'); }
      if (!(g.has('mixed') || g.flag('spun'))) return say(g, '离心机。盖子上贴着：“二十秒一段，一共三段。别走开。”', ...(g.s.box.some((q) => q?.id === 'mixed') ? ['混合液在储物箱里。'] : [])); if (g.has('mixed')) { g.take('mixed'); g.setFlag('spun'); } g.audio.play('centrifuge'); await begin(g, 'nora', CUTS.nora, { seg: g.s.spun ?? 0, run: 0, on: true, tired: {} }); if (!g.flag('nora')) g.spawn('boss'); g.ui.hint('离心机要转满三段');
    } },
    ...[['phone', '台式电话', 12], ['timer', '定时器', 10], ['tap', '水龙头', 14, '水槽']].map(([id, label, s, x], i) => ({ id, x: x ?? label, label, run: (g) => { const F = g.fight; if (!fighting(g, 'nora')) return say(g, [`${label}。动一下就很响。`][0]); if (!ready(g, id, s + 15, `${label}还不能再用`)) return; g.audio.play(['bell', 'ok', 'splash'][i]); F.lure = { id, x: at(g, id)[0], z: at(g, id)[1], from: F.t + (id === 'timer' ? 6 : 0.5), to: F.t + (id === 'timer' ? 16 : s) }; F.firstLure ??= id; g.ui.hint(id === 'timer' ? '六秒以后会响' : '她听见了'); } })),
    { id: 'nora', live: true, at: [-99, -99], r: 1.75, label: '她', if: (g) => fighting(g, 'nora') && !g.flag('nora') && g.has('sedative') && ['listen', 'stagger'].includes(boss(g)?.mode), run: async (g) => { const e = boss(g); if (!e) return; await g.ui.say(CUTS.nora_near); if ((await g.ui.choice('她没有听见你。', ['给她打镇静剂', '退开'])) !== 0) return; g.take('sedative'); g.setFlag('nora'); await g.ui.say(CUTS.nora_sleep); g.drop(e); await grant(g, 'ring'); } }],
    hooks: {
      onKill: async (g, e) => { if (e.id !== 'boss') return; g.setFlag('nora'); g.setFlag('noraDead'); g.lock++; try { await g.wait(2); await g.ui.say(CUTS.nora_dead); await grant(g, 'spray'); } finally { g.lock--; } },
      onStep: async (g) => {
        const F = g.fight, dt = g.dt; if (!fighting(g, 'nora')) return; const e = boss(g), c = at(g, 'centrifuge'), s = g.world.def.spots.find((q) => q.id === 'nora');
        if (e) { s.at[0] = e.pos.x; s.at[1] = e.pos.z; const L = F.lure, sly = L && F.seg > 0 && L.id === F.firstLure; if (L && F.t > L.to) F.lure = null; else if (L && F.t > L.from && !sly && e.mode !== 'listen') { e.heard = { x: L.x, z: L.z }; if (dist(e.pos, L.x, L.z) < 1.0) { F.lure = null; g.audio.play('slam'); e.set('listen'); e.t = -0.8; } } else if (F.on && !(F.busy > F.t) && F.t > (F.next ?? 7)) { F.next = F.t + [9, 6.5, 4.5][F.seg]; e.heard = { x: c[0], z: c[1] }; if (e.mode === 'listen') e.set('chase'); }
          if (F.on && !(F.busy > F.t) && dist(e.pos, ...c) < 1.15 && e.mode !== 'stagger') { F.on = false; F.run = 0; F.purr = 2.8; g.audio.play('slam'); g.audio.play('spindown'); g.shake(0.3); e.set('listen'); e.t = -1; F.busy = F.t + 8; g.ui.hint('她把离心机打停了'); } }
        if (F.on) { F.run += dt; if ((F.purr = (F.purr ?? 2.8) - dt) < 0) { F.purr = 0.95; g.audio.play('spin'); } if ((F.hum = (F.hum ?? 0) - dt) < 0) { F.hum = 5; g.ui.hint(`离心机　第 ${F.seg + 1} 段　${Math.min(20, F.run | 0)} / 20`); } } if (F.run < 20) return; F.run = 0; F.seg++; g.s.spun = F.seg; g.audio.play('bell'); if (F.seg > 2) g.audio.play('spindown'); if (F.seg < 3) return g.ui.hint(`第 ${F.seg} 段完成`);
        end(g); g.lock++; try { if (e) { await g.ui.say(CUTS.nora_done); g.drop(e); } g.setFlag('vaccine'); await g.ui.say(CUTS.cured); g.s.hp = Math.max(g.s.hp, 60); g.s.poison = false; await grant(g, 'vaccine2'); await say(g, '三楼的铁栅升起来了。'); } finally { g.lock--; }
      },
      leave: (g) => { if (fighting(g, 'nora')) { g.audio.ambience('ward'); g.fight = g.retry = null; } },
    },
  },

  // 8 ---- 凯恩
  testroom: {
    enemies: [ghost('boss', 'kane')], build: ACTS.testroom.build, tick: ACTS.testroom.tick,
    spots: [['btnN', '北侧冷却按钮', 0, -6.3], ['btnE', '东侧冷却按钮', 6.3, 0], ['btnW', '西侧冷却按钮', -6.3, 0]].map(([id, label, x, z]) => ({ id, o: id, label, run: (g) => { const F = g.fight; if (!fighting(g, 'kane')) return say(g, '紧急冷却按钮。'); if (F.broken && id !== 'btnN') return g.ui.hint('按钮砸坏了'); if (!ready(g, 'cool', 20, '冷却剂在充能')) return; const e = boss(g), i = VENTS.map((v, k) => [Math.hypot(v[0] - x, v[1] - z), k]).sort((a, b) => a[0] - b[0]).slice(0, 2).map((q) => q[1]).sort((a, b) => (e ? dist(e.pos, ...VENTS[a]) - dist(e.pos, ...VENTS[b]) : 0))[0]; g.world.def.jet = { i, t: 2 }; g.audio.play('gas'); } })),
    hooks: {
      sealed: (g) => (g.flag('kane') ? null : ['门锁着。门圈是红的。']),
      onEnter: async (g) => { if (g.flag('kane')) return; await begin(g, 'kane', CUTS.kane2, {}); if (g.has('kstock')) g.take('kstock'); g.spawn('boss'); g.world.def.dark = false; },
      onShift: (g, e, n) => { g.audio.play('roar'); g.shake(0.8); if (n === 1) g.ui.hint('他的胳膊长了起来'); else { g.world.def.dark = true; g.fight.broken = true; g.audio.play('power'); g.ui.hint('凯恩：九个……'); } },
      onStep: (g) => {
        const F = g.fight, R = g.world.def, e = boss(g); if (!fighting(g, 'kane') || !e) return; const j = R.jet; if (j && !e.held && dist(e.pos, ...VENTS[j.i]) < 1.6) { g.audio.play('ice'); freeze(g, e, 4, 2, '#bfe0ff', null, 'frozen'); }
        if (e.kind !== 'kane' && !e.held && F.t > (F.fit ??= F.t + 12)) { F.fit = F.t + (e.kind === 'kane3' ? 12 : 18); e.stagger(3); e.look2 = 'fit'; e.open = F.t + 3; g.ui.hint('他按住了自己的脖子'); }
        if (g.flag('gaveDose') && F.t > (F.gift ??= 40)) { F.gift = F.t + 40; g.put(g.s.inv, 'ammo9', 10, 0, true); g.audio.play('slot'); g.ui.hint('杰森从传递窗推进来一盒子弹'); }
      },
      onKill: async (g, e) => { if (e.id !== 'boss') return; end(g, 'boss'); g.world.def.dark = false; g.lock++; try { await g.wait(2.2); await g.ui.say(CUTS.kane_end); } finally { g.lock--; } for (const f of ['kane', 'destruct']) g.setFlag(f); g.s.evac = 300; g.audio.play('alarm'); },
    },
  },

  // 9 ---- 撤离站台
  l_rail: {
    enemies: [ghost('boss', 'reaper3')],
    spots: [...[0, 1, 2].map((i) => ({ id: 'cap' + i, x: i, label: '电容柜', run: async (g) => { const F = g.fight; if (!fighting(g, 'rail')) return say(g, '束流台的电容柜。'); if (F.stage === 1) { if (F['c' + i] >= 2) return g.ui.hint('这只已经充满了'); if (await pull(g, 'c' + i, 2, '电容柜')) { F.full = [0, 1, 2].filter((k) => F['c' + k] >= 2).length; g.audio.play('power'); g.ui.hint(F.full > 2 ? '束流台充满了。引他到轨道上' : `充满 ${F.full} / 3`); if (F.full > 2) F.stage = 2; } return; } if (F.full > 2) return g.ui.hint('束流台是满的'); if (await pull(g, 'again', 2, '重新充能')) { F.again = 0; F.full = 3; g.ui.hint('可以再打一炮'); } } })),
      { id: 'beam', x: 3, label: '束流台', run: async (g) => {
        const F = g.fight; if (!fighting(g, 'rail')) return say(g, '处置束流。上面写着：“发射前请确认轨道上没有同事。”'); if (F.stage === 4) return last(g); if (!(F.full > 2)) return g.ui.hint('电容柜还没有充满'); F.full = 2; F.warm = F.t + 1.5; g.audio.play('alarm'); g.ui.hint('预热');
        g.setTimer(1.5, () => { const e = boss(g); F.shot = F.t + 0.8; g.audio.play('blast'); g.shake(1); if (e && Math.abs(e.pos.z - g.world.def.track) < 1.25) { if (F.stage === 2) { F.stage = 3; e.hp = 850; e.spec.hp = 850; e.speedUp = 1.2; freeze(g, e, 2.5, 1, '#fff0c0', null, 'shock'); if (e.rig.shell) { e.rig.shell.visible = false; e.rig.badge.visible = true; g.fx.blood(e.pos.clone().setY(e.pos.y + 1.4), { x: 0, z: 0 }, 26); } g.ui.hint('外壳烧掉了。胸口露出了警徽'); } else e.hp = 1, down(g, e); } else g.ui.hint('没打中。重新充一只柜子'); if (Math.abs(g.player.pos.z - g.world.def.track) < 0.9) g.player.damage(20); });
      } }],
    build(k) { this.track = 0; const g = (this.ray = mesh(new THREE.CylinderGeometry(0.42, 0.42, 18.35, 16, 1, true), new THREE.MeshBasicMaterial({ color: '#dff4ff', transparent: true, opacity: 0.85 }), 1.82, 1.0, 0)); g.rotation.z = Math.PI / 2; g.castShadow = false; g.visible = false; k.scene.add(g); if (this.live || !this.cams?.some((c) => c.plate && !c.eye)) for (const z of [-0.55, 0.55]) k.scene.add(mesh(new THREE.BoxGeometry(20, 0.08, 0.10), metal('#777c80', 0.35, 0.9), 0, 0.04, z)); this.line = [-8, -3, 3, 8].map((x) => k.lamp(x, 0.4, 0, '#ff3018', 0, { dist: 4 })); },
    tick(w) { const F = w.g?.fight; this.ray.visible = F?.shot > F?.t; for (const l of this.line) l.intensity = F?.warm > F?.t ? 40 : F?.full > 2 ? 14 : 4; },
    hooks: {
      sealed: () => ['防火门落下来了。'],
      onEnter: async (g) => { g.s.hold = true; await begin(g, 'rail', [...CUTS.rail, ...(g.flag('aired') ? CUTS.rail_may : ['货棚里没有人。地上有十一条剪断的蓝腕带。'])], { stage: 1 }); g.spawn('boss'); g.ui.hint('给三只电容柜充电'); },
      onStep: (g) => { const F = g.fight, e = boss(g); if (!fighting(g, 'rail') || !e) return; if (g.flag('gaveDose') && F.t > (F.gift ??= 30)) { F.gift = F.t + 30; g.put(g.s.inv, 'ammo9', 12, 0, true); g.ui.hint('杰森从吊机上扔下来一盒子弹'); } e.lane = F.stage > 1 ? g.world.def.track : null; if (e.hp <= 1 && !e.held) { if (F.stage < 3) { e.hp = 500; freeze(g, e, 4, 0, null, null, 'kneel'); g.ui.hint('他跪了一下，又站了起来'); } else if (F.stage === 3) down(g, e); } if (F.stage === 4 && F.t > F.ask) { F.ask = F.t + 30; g.ui.hint('杰森：艾琳！'); } },
    },
  },
};
/** He kneels on the track and does not get up again. */
function down(g, e) { const F = g.fight; if (F.stage === 4) return; F.stage = 4; F.ask = F.t + 30; if (e.held) release(e); e.set('stagger'); e.stagLen = 1e9; e.look2 = 'kneel'; hold(g, e, () => {}, (dt) => { e.t = 0.4e9; e.pose(dt); }); g.audio.ambience('inside'); g.lock++; (async () => { try { await g.ui.say(CUTS.final_known); g.ui.hint('束流台亮着'); await last(g); } finally { g.lock--; } })(); }
/** The last thing that is hers to decide. */
async function last(g) { const both = g.flag('aired') && g.flag('got_ring'), i = await g.ui.choice('他站起来，走进射线里。', both ? ['发射', '举拳'] : ['发射']); g.s.evac = 0; g.fight = null; return g.ending(both && i === 1 ? 'b' : 'a'); }
/** Holds a pool shut as long as there is water in it, for feet and for whoever plans a way. */
function dam(R, w, shut) {
  const B = R.basin, n = w.nav, G = R.gate; B.open = !shut; if (shut ? G?.n === n : !G) return;
  if (!shut) { const i = w.cols.indexOf(G.c); if (i >= 0) w.cols.splice(i, 1); for (const q of G.cells) G.n.g[q] = 0; R.gate = null; return; }
  const hw = B.a + 0.5, hd = B.b + 0.5, c = { x: B.x, z: B.z, hw, hd, h: 0.5, c: 1, s: 0 }, cells = []; w.cols.push(c);
  for (let q = 0; q < n.g.length; q++) { const x = n.x0 + (q % n.w + 0.5) * n.s, z = n.z0 + ((q / n.w | 0) + 0.5) * n.s; if (!n.g[q] && Math.abs(x - B.x) < hw + 0.3 && Math.abs(z - B.z) < hd + 0.3) { n.g[q] = 1; cells.push(q); } } R.gate = { c, cells, n };
}
