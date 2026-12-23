// The shots. Each one sets the scene, then yields the keys held (h) and pressed (p) for every frame, as a player would.
(() => {
  const g = window.__g, P = g.player, wrap = (a) => Math.atan2(Math.sin(a), Math.cos(a)), H = Math.PI / 2;
  const ang = (q) => wrap(Math.atan2(q.x - P.pos.x, q.z - P.pos.z) - P.yaw), dist = (q) => Math.hypot(q.x - P.pos.x, q.z - P.pos.z);
  const foe = (id) => g.enemies.find((e) => e.id === id);
  const kit = (...x) => { g.s.inv = Array.from({ length: 8 }, (_, i) => (x[i] ? { n: 1, ...x[i] } : null)); g.equip(0); };
  const put = (room, x, z, yaw) => { g.leave(); g.enter(room, [x, z], yaw); };
  const HG = { id: 'handgun', mag: 12 }, SG = { id: 'shotgun', mag: 6 }, MG = { id: 'magnum', mag: 6 }, A9 = { id: 'ammo9', n: 30 }, SH = { id: 'shells', n: 12 }, A4 = { id: 'ammo44', n: 12 }, HB = { id: 'herbG', n: 1 }, SP = { id: 'spray', n: 1 };
  function* wait(s, h = [], p = []) { for (let i = 0; i < s * 30; i++) yield { h, p: i ? [] : p }; }
  function* say(s = 1.1) { while (g.ui.busy || g.lock) { yield* wait(s); if (g.ui.busy) yield { p: ['act'] }; else yield {}; } }
  const spot = (x, z) => { for (let r = 0; r < 3; r += 0.1) for (let k = 0; k < 16; k++) { const o = { x: x + Math.cos(k / 2.55) * r, z: z + Math.sin(k / 2.55) * r }; if (g.world.open(o) && g.world.route(P.pos, o)) return o; } console.log('no route', x, z); return { x: P.pos.x, z: P.pos.z }; };
  /** Walk or run to a spot; stops when `until` holds. */
  function* go(x, z, { run = false, until, near = 0.3, max = 20 } = {}) {
    ({ x, z } = spot(x, z)); let turning = 0; for (let i = 0; i < max * 30 && Math.hypot(P.pos.x - x, P.pos.z - z) > near; i++) { if (until?.() || g.lock || g.ui.busy || P.grab) return; const w = g.world.route(P.pos, { x, z }); if (!w) return console.log('no route', x, z); const a = ang(w), h = [];
      if (Math.abs(a) > (turning ? 0.05 : 0.16)) { turning = 1; h.push(a > 0 ? 'left' : 'right'); } else turning = 0; if (Math.abs(a) < 0.7) h.push('up', ...(run ? ['run'] : [])); yield { h }; }
  }
  function* face(q, tol = 0.08) { for (let i = 0; i < 60 && Math.abs(ang(q)) > tol; i++) yield { h: [ang(q) > 0 ? 'left' : 'right'] }; }
  /** Raise the gun and fire n times (or until the target drops), with a little time between shots. */
  function* shoot(e, n = 9, gap = 0.1) {
    let shots = 0, k = 0; const start = g.s.shots; for (let i = 0; i < 300; i++) { if (P.grab || !e || e.dead || g.s.shots - start >= n) break; const a = ang(e.pos), h = ['aim'], ok = Math.abs(a) < 0.12; if (!ok) h.push(a > 0 ? 'left' : 'right'); if (e.isLow() && dist(e.pos) < 3.4) h.push('down'); const p = ok && i > 8 && P.cool <= 0 && ++k > gap * 30 ? (k = 0, ['act']) : []; if (P.reload <= 0 && g.equipped().mag === 0) p.push('reload'); yield { h, p }; shots++; }
  }
  function* struggle() { for (let i = 0; P.grab && i < 200; i++) yield { p: i % 4 === 0 ? ['act'] : [] }; }
  const wake = (...ids) => ids.forEach((id) => { const e = foe(id); if (e) { e.awake = true; e.set('chase'); } });
  const move = (id, x, z, yaw) => { const e = foe(id); e.pos.set(x, g.world.floorY(x, z), z); if (yaw != null) e.yaw = yaw; };
  const drop = (...ids) => { g.enemies = g.enemies.filter((e) => { if (!ids.includes(e.id)) return true; (e.rig?.root ?? e.root).removeFromParent(); return false; }); };
  const walk = (room, a, b, o = {}) => ({ room, sec: o.sec ?? 3, set() { kit(o.gun ?? HG, A9); put(room, a[0], a[1], o.yaw ?? Math.atan2(b[0] - a[0], b[1] - a[1])); if (o.clear) g.enemies.splice(0).forEach((e) => (e.rig?.root ?? e.root).removeFromParent()); o.set?.(); }, *play() { yield* go(b[0], b[1], { run: o.run, near: 0.2 }); yield* wait(9); } });

  const only = (...ids) => drop(...g.enemies.map((e) => e.id).filter((i) => !ids.includes(i)));
  const near = () => g.enemies.filter((e) => e.awake && !e.dead).sort((a, b) => dist(a.pos) - dist(b.pos))[0];
  /** Stand and fight whatever comes, freeing itself when caught. */
  function* fight({ range = 4.5, shots = 2, gap = 0.08, rounds = 12, flee } = {}) { for (let k = 0; k < rounds; k++) { yield* struggle(); yield* say(0.5); const e = near(); if (!e) { yield { h: [] }; continue; } for (let i = 0; i < 150 && dist(e.pos) > range && !P.grab; i++) yield { h: i > 6 ? ['aim'] : [] }; yield* shoot(e, shots, gap); if (flee) yield* go(...flee[k % flee.length], { run: true, max: 1.0 }); } }
  const toward = (id) => { const e = foe(id); e.yaw = Math.atan2(P.pos.x - e.pos.x, P.pos.z - e.pos.z); };
  /** A few seconds of walking through one place. */
  const stroll = (room, a, b, sec = 3.2, run = false) => ({ room, sec, set() { kit(HG, A9); put(room, a[0], a[1], Math.atan2(b[0] - a[0], b[1] - a[1])); only(); }, *play() { yield* go(b[0], b[1], { run, near: 0.15 }); yield* wait(9); } });

  window.CLIPS = {
    title: { sec: 13, title: true, *play() { yield* wait(3.2); yield { p: ['act'] }; yield* wait(2.2); yield* say(1.6); yield* wait(3); } },
    end: { sec: 6, title: true, *play() { yield* wait(9); } },
    hall: { room: 'hall', sec: 14, set() { kit(HG, A9, HB); put('hall', -4.8, 0.3, H); only('e1'); move('e1', 5.6, -0.1, -H); }, *play() { yield* wait(0.2); yield* go(1.0, 0.0); yield* wait(0.5); wake('e1'); yield* wait(0.8); yield* fight({ range: 3.4, shots: 8, gap: 0.12, rounds: 2 }); yield* wait(5); } },
    street: { room: 'street', sec: 8, set() { kit(HG, A9, HB); put('street', -1.8, -9.6, 0.4); only('z1'); move('z1', 2.6, -11.8, -2.4); }, *play() { yield* go(0.9, -4.3, { near: 0.2 }); yield* wait(9); } },
    diner: { room: 'diner', sec: 12, set() { kit(HG, A9, HB); put('diner', -1.4, 0.6, H); only(); }, *play() { yield* wait(0.3); yield* go(2.5, 1.0, { near: 0.2 }); yield* face({ x: 2.9, z: 0.7 }); yield* wait(0.2); yield { p: ['act'] }; yield* wait(1.2); yield* say(1.5); yield* wait(5); } },
    menu: { room: 'hotel', sec: 12, goal: true, set() { kit(HG, SG, A9, SH, HB, { id: 'herbR', n: 1 }, { id: 'key203' }); g.s.hp = 52; ['hall', 'street', 'hotel', 'upper', 'diner', 'storage', 'drug'].forEach((r) => (g.s.visited[r] = 1)); ['got_carKey', 'trunk', 'got_fuse', 'power', 'got_key203'].forEach((f) => g.setFlag(f)); put('hotel', 0.4, 2.2, Math.PI); only(); }, *play() { yield* wait(0.4); yield { p: ['inv'] }; yield* wait(1.0); for (const k of ['right', 'down', 'left', 'down', 'down']) { yield { p: [k] }; yield* wait(0.6); } yield* wait(0.3); yield { p: ['back'] }; yield* wait(0.5); yield { p: ['map'] }; yield* wait(4.5); yield { p: ['back'] }; yield* wait(3); } },
    door: { room: 'upper', sec: 9, set() { kit(HG, A9); g.setFlag('door_' + g.rooms.upper.doors.find((q) => q.to?.room === 'r203a').id); put('upper', -3.6, 0.1, H); only(); }, *play() { const d = g.world.def.doors.find((q) => q.to?.room === 'r203a'); yield* go(d.at[0], d.at[1], { near: 0.45 }); yield* face({ x: d.at[0], z: d.at[1] - 1 }); yield { p: ['act'] }; yield* wait(3); yield* go(0.4, 0.4); yield* wait(5); } },
    grab: { room: 'diner', sec: 12, set() { kit(SG, SH, HG, A9); g.setFlag('got_carKey'); put('diner', 0.8, 0.3, -H); g.spawn('e2'); move('e1', -1.7, 0.2, H); move('e2', -3.4, 1.0, H); wake('e1', 'e2'); }, *play() { for (let i = 0; i < 150 && !P.grab; i++) yield { h: [] }; yield* struggle(); yield* wait(0.3); yield* fight({ range: 2.6, shots: 1, gap: 0.02 }); } },
    dogs: { room: 'flat', sec: 8, set() { kit(SG, SH, HB); put('flat', 1.2, 1.2, -2.2); move('d1', -2.5, -1.4, 0.8); }, *play() { yield* wait(0.3); wake('d1'); yield* fight({ range: 2.4, shots: 1 }); } },
    train: { room: 'train', sec: 8, set() { kit(HG, A9, SG, SH); put('train', 0.9, 0, -H); only('e1'); move('e1', -5.6, 0, H); }, *play() { yield* wait(0.4); wake('e1'); yield* fight({ range: 4.2, shots: 12, gap: 0.02 }); } },
    code: { room: 'police', sec: 6, set() { kit(HG, A9); put('police', -6.2, -1.6, -H); only(); }, *play() { yield* wait(0.3); g.ui.code('输入四位密码', 4); yield* wait(0.7); for (const k of ['right', 'up', 'up', 'up', 'up', 'right', 'up', 'right', 'down', 'down', 'down']) { yield { p: [k] }; yield* wait(0.17); } yield* wait(4); } },
    matron: { room: 'theatre', sec: 13, set() { kit(SG, SH, HB); g.setFlag('matronUp'); put('theatre', -0.4, 2.8, -2.6); g.spawn('boss'); move('boss', -3.4, -2.2, 0.6); foe('boss').wake?.(P.pos); g.audio.ambience('boss'); }, *play() { yield* fight({ range: 3.4, shots: 2, rounds: 9 }); yield* wait(5); } },
    leech: { room: 'basin', sec: 14, set() { kit(MG, A4, SG, SH); put('basin', 1.6, 3.5, -H); }, *play() { yield* go(-1.6, 3.6, { max: 3 }); yield* fight({ range: 7, shots: 2, rounds: 12 }); yield* wait(9); } },
    tyrant: { room: 'pier', sec: 14, set() { kit(MG, A4, SG, SH); put('pier', 0.7, 3.1, -1.7); only(); g.spawn('boss'); move('boss', -5.4, 1.6, H); g.audio.ambience('boss'); }, *play() { yield* wait(0.8); yield* fight({ range: 4.4, shots: 3, rounds: 9 }); yield* wait(5); } },
    w_avenue: stroll('avenue', [7.4, -0.8], [4.9, 2.6]), w_hospital: stroll('hospital', [-2.8, 1.4], [0.8, 1.2]), w_ward: stroll('ward', [-3.6, 0.2], [-0.4, -0.5]), w_lab: stroll('lab', [-3.4, 2.4], [0.2, 3.6]),
    w_garage: stroll('garage', [-3.6, 1.6], [-0.8, 3.9]), w_sewer: stroll('sewer', [-2.8, 3.5], [0.8, 3.9]), w_tunnel: stroll('tunnel', [1.0, 0.3], [4.4, 0.0]), w_records: stroll('records', [-1.4, 0.2], [1.2, 0.8]), w_morgue: stroll('morgue', [-2.8, 0.2], [0.4, 1.2]), w_pump: stroll('pump', [-2.4, 0.2], [0.4, 1.6]),
  };
  function ROOMS_START(id) { for (const r of Object.values(g.rooms)) for (const d of r.doors) if (d.to?.room === id) return [...d.to.pos, d.to.yaw]; return [0, 0, 0]; }
  window.helpers = { kit, put, foe, walk, go, wait };
})();
