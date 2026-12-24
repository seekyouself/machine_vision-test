// Every room of the city, put together from: campaign.js (rooms, doors and locks of flow.json, and the rooms the scene builders have
// delivered), sets.js (places whose pictures exist from before), plan.js (floor plans), stock.js (enemies, supplies), files.js, plot.js
// (what happens there). A room without a picture is built as a plain box and shown live. Things without a place of their own get one in
// settle(), the same one every time.
import { FLOW, DELIVERED } from './campaign.js';
import { PLATES } from './plates.js';
import { SETS } from './sets.js';
import ANCHORS from './anchors.json';
import { AREAS, PLAN, ISLANDS, ZONES } from './plan.js';
import { STOCK } from './stock.js';
import { FILES } from './files.js';
import { LOCKS, PLOT, LATER, SHUT, KEYSHUT, NOBACK, STYLE, SAFE } from './plot.js';
import { PI, D } from './kitroom.js';
export { AREAS, ZONES };

export const START = { room: 'apt304', pos: null, yaw: 0 };
const AMB = { street: ['alley', 'street', 'tramhill', 'tv_roof', 'skywalk'], river: ['quay', 'underpass', 'q_sky'], under: ['m_b1', 'm_boil', 'm_cold', 'm_press', 'm_power', 'm_tools', 'pump', 's_shaft', 'tv_b1', 'sewer', 'l_waste'] };
const HUM = ['inside', 'inside', 'mall', 'studio', 'metro', 'park', 'aqua', 'ward', 'lab'];                    // the sound of a zone, unless the room is named above
const ambOf = (id) => (SAFE.includes(id) ? 'safe' : Object.keys(AMB).find((k) => AMB[k].includes(id)) ?? HUM[PLAN[id].zone]);
const SURF = ['wood', 'stone', 'stone', 'wood', 'stone', 'stone', 'stone', 'tile', 'metal'];

/** Floor rectangles turned inside out: the colliders that leave only them free. What touches the edge is wall, what stands inside is furniture. */
function carve(walk) {
  // two rectangles that miss each other by a few centimetres are meant to touch
  const snap = (i, j) => { const v = [...new Set(walk.flatMap((r) => [r[i], r[j]]))].sort((a, b) => a - b), to = new Map(); let last = -1e9; for (const x of v) { if (x - last > 0.12) last = x; to.set(x, last); } return to; }, sx = snap(0, 2), sz = snap(1, 3);
  walk = walk.map((r) => [sx.get(r[0]), sz.get(r[1]), sx.get(r[2]), sz.get(r[3])]);
  const uniq = (i, j) => [...new Set(walk.flatMap((r) => [r[i], r[j]]))].sort((a, b) => a - b), X = uniq(0, 2), Z = uniq(1, 3), w = X.length - 1, h = Z.length - 1, g = new Int8Array(w * h);
  for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) { const x = (X[i] + X[i + 1]) / 2, z = (Z[j] + Z[j + 1]) / 2; g[j * w + i] = walk.some((r) => x > r[0] && x < r[2] && z > r[1] && z < r[3]) ? 0 : 1; }
  const todo = []; const flood = (i, j) => { if (i < 0 || j < 0 || i >= w || j >= h || g[j * w + i] !== 1) return; g[j * w + i] = 2; todo.push([i, j]); }; for (let i = 0; i < w; i++) { flood(i, 0); flood(i, h - 1); } for (let j = 0; j < h; j++) { flood(0, j); flood(w - 1, j); } while (todo.length) { const [i, j] = todo.pop(); flood(i + 1, j); flood(i - 1, j); flood(i, j + 1); flood(i, j - 1); }
  const out = []; for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) { const v = g[j * w + i]; if (!v) continue; let a = i; while (a + 1 < w && g[j * w + a + 1] === v) a++; let b = j; grow: for (; b + 1 < h; b++) for (let k = i; k <= a; k++) if (g[(b + 1) * w + k] !== v) break grow; for (let q = j; q <= b; q++) for (let k = i; k <= a; k++) g[q * w + k] = 0; out.push([(X[i] + X[a + 1]) / 2, (Z[j] + Z[b + 1]) / 2, X[a + 1] - X[i], Z[b + 1] - Z[j], v === 2 ? 3 : 0.9]); }
  return { bounds: [X[0], Z[0], X[w], Z[h]], solids: out };
}
const lights = (k, b, zone) => { const [x0, z0, x1, z1] = b, L = Math.max(x1 - x0, z1 - z0), n = Math.max(1, Math.min(4, Math.round(L / 7))), wide = x1 - x0 >= z1 - z0, c = ['#ffc98c', '#a8bcff', '#e8f0ff', '#ffd8a0', '#cfe0c8', '#a8c0d8', '#8fd0e0', '#e0f4ec', '#f2f8ff'][zone]; k.w.stock = [[k.ambient('#98a4a8', '#3a342c', 1.1), 0.55]]; for (let i = 0; i < n; i++) { const t = (i + 0.5) / n; k.w.stock.push([k.lamp(wide ? x0 + (x1 - x0) * t : (x0 + x1) / 2, 3, wide ? (z0 + z1) / 2 : z0 + (z1 - z0) * t, c, 30, { dist: 13 }), 7]); } };
const shows = (c) => { const j = PLATES[c.id]?.[2]; return j && Math.hypot(j.matrix[0][3] - c.pos[0], -j.matrix[1][3] - c.pos[2], j.matrix[2][3] - c.pos[1]) < 0.06; };
const lensed = (c) => ({ plate: c.id, eye: { pos: c.pos, look: c.look, fovX: 2 * Math.atan(18 / (c.lens ?? 26)) / D } });

/** A plain box of the size on the plan, seen from the south through the missing wall. */
function boxRoom(id) {
  const [, , w, d] = PLAN[id].rect, b = [-w / 2, -d / 2, w / 2, d / 2], n = Math.max(1, Math.round(w / 11)), cams = []; for (let i = 0; i < n; i++) { const a = b[0] + w * i / n, e = b[0] + w * (i + 1) / n, m = (a + e) / 2, h = 3.6 + d * 0.28; cams.push({ plate: `${id}~${i}`, zone: [a, b[1], e, b[3]], eye: { pos: [m + (i % 2 ? -1 : 1) * Math.min(1.6, w / 6), h, b[3] + 2.2 + d * 0.12], look: [m, 0.3, -d * 0.06], fovX: Math.min(84, 48 + (w / n) * 2.6) } }); }
  return { bounds: b, cams, open: true, build(k) { for (const c of ISLANDS[id] ?? []) k.solid(...c); lights(k, b, PLAN[id].zone); } };
}
/** Where two neighbours touch on the plan; otherwise the wall that faces the other room. */
function planDoor(id, to, n) {
  const A = PLAN[id], B = PLAN[to], [ax, ay, w, d] = A.rect, [bx, by, bw, bd] = B.rect, cx = ax + w / 2, cy = ay + d / 2; let x, z, yaw;
  if (A.area === B.area) {
    const lx = Math.max(ax, bx), hx = Math.min(ax + w, bx + bw), ly = Math.max(ay, by), hy = Math.min(ay + d, by + bd);
    if (hx - lx > 1.2 && (Math.abs(by + bd - ay) < 0.8 || Math.abs(ay + d - by) < 0.8)) { x = (lx + hx) / 2 - cx; const up = by < ay; z = up ? -d / 2 : d / 2; yaw = up ? 0 : 180; }
    else if (hy - ly > 1.2 && (Math.abs(bx + bw - ax) < 0.8 || Math.abs(ax + w - bx) < 0.8)) { z = (ly + hy) / 2 - cy; const left = bx < ax; x = left ? -w / 2 : w / 2; yaw = left ? 90 : -90; }
  }
  if (yaw == null) { const side = n % 2; x = side ? w / 2 : -w / 2; yaw = side ? -90 : 90; z = Math.max(-d / 2 + 0.9, Math.min(d / 2 - 0.9, ((n >> 1) - 0.5) * 2.2)); }
  return { at: [x, z], yaw: yaw * D };
}

/** The room file that counts, or null while the old set is still shown. */
const givenOf = (id) => { const raw = DELIVERED[id]; return raw && ((raw.cams?.length && raw.cams.every(shows)) || !SETS[FLOW.rooms[id].old] || __DRAFTS__) ? raw : null; };
/** The doors between two rooms: as many as both room files show, matched by where they stand when the two share their coordinates, else in order. */
const pairs = (a, b) => {
  const A = givenOf(a)?.doors?.filter((d) => d.to === b) ?? [], B = givenOf(b)?.doors?.filter((d) => d.to === a) ?? [], n = Math.max(1, Math.min(A.length, B.length)), left = [...B], one = PLAN[a].area === PLAN[b].area;
  return Array.from({ length: n }, (_, i) => { const p = A[i], j = one && p ? left.reduce((m, q, k) => (Math.hypot(q.x - p.x, q.z - p.z) < Math.hypot(left[m].x - p.x, left[m].z - p.z) ? k : m), 0) : 0; return [p, left.splice(j, 1)[0]]; });
};
const DOORS = FLOW.doors.flatMap(([a, b, l]) => pairs(a, b).map(([p, q], i) => ({ a, b, l, key: `${a}_${b}`, id: `${a}_${b}` + (i ? '.' + (i + 1) : ''), side: { [a]: p, [b]: q } })));
/** `x` says which marked thing of the room file a spot is: its number, or words out of its description, which survive when the list changes. */
const marked = (raw, x) => { if (typeof x !== 'string') return x; const i = (raw?.examine ?? []).findIndex((e) => e.spot === x || e.what.includes(x)); return i < 0 ? undefined : i; };

export const ROOMS = {};
for (const [id, f] of Object.entries(FLOW.rooms)) {
  const P = PLOT[id] ?? {}, p = PLAN[id], raw = DELIVERED[id], done = raw?.cams?.length && raw.cams.every(shows), set = SETS[f.old], given = givenOf(id), pin = !given && set ? ANCHORS[f.old] : null; let R;
  if (given) { const c = carve(given.walk); R = { bounds: c.bounds, outline: given.walk, floorY: given.floorY, cams: given.cams.map(lensed), live: !done, build(k) { for (const s of c.solids) k.solid(...s); if (given.lights) { k.ambient(...(given.ambient ?? ['#98a4a8', '#3a342c', 0.9])); for (const l of given.lights) k.lamp(...l); } else lights(k, c.bounds, p.zone); } }; }
  else if (set) R = { ...set }; else R = { ...boxRoom(id), live: true };
  const built = R.build, old = R.tick, { hooks = {}, build: extra, tick, items = [], spots = [], props } = P;
  Object.assign(R, { id, name: f.name.replace(/（.*?）/g, ''), zone: p.zone, area: p.area, map: p.rect, safe: SAFE.includes(id), surface: R.surface ?? SURF[p.zone], amb: ambOf(id), ...hooks, ...(props ? { props } : {}), raw: given, pin,
    build(k, s) { built.call(this, k, s); extra?.call(this, k, s); }, tick(w, dt, t) { old?.call(this, w, dt, t); tick?.call(this, w, dt, t); } });
  R.doors = DOORS.filter((d) => d.a === id || d.b === id).map(({ a, b, l: l0, key, id: did, side }, n) => {
    const to = a === id ? b : a, here = side[id], lock = LOCKS[key] ?? l0, d = { id: did, style: STYLE(id, to), r: 0.85, back: to, ...(here ? (({ x, z, yaw, w }) => ({ at: [x, z], yaw: yaw * D, r: Math.max(0.85, (w ?? 1) / 2 + 0.35) }))(here) : !given && !set ? planDoor(id, to, n) : {}) };
    if (given && d.at) { const m = Math.min(...given.walk.map(([a, b, c, e]) => Math.hypot(Math.max(a - d.at[0], 0, d.at[0] - c), Math.max(b - d.at[1], 0, d.at[1] - e)))); if (m + 0.35 > d.r) d.r = Math.min(3, m + 0.45); }   // steps or a sill between the floor and the door
    if (lock === 'x' || NOBACK.some(([u, v]) => v === id && u === to)) Object.assign(d, { flag: 'never', lockMsg: SHUT[`${id}>${to}`] ?? SHUT[key] ?? '过不去了。' });
    else if (lock[0] === '<') { if (lock.slice(1) === id) Object.assign(d, { bolt: 'latch_' + key, boltMsg: SHUT[key + '+'] ?? '拨开了门闩。以后两边都能走了。' }); else Object.assign(d, { flag: 'latch_' + key, lockMsg: SHUT[key] ?? '门从另一边闩着。' }); }
    else if (lock[0] === '!') Object.assign(d, { flag: lock.slice(1), lockMsg: SHUT[key] ?? '现在还打不开。' });
    else if (lock) Object.assign(d, { key: lock, lockMsg: SHUT[key] ?? KEYSHUT[lock] ?? '门锁着。', useMsg: SHUT[key + '+'] });
    return d;
  });
  if (pin) { const left = [...pin.doors], put = (d, q) => { left.splice(left.indexOf(q), 1); Object.assign(d, { at: q.at, r: q.r ?? 0.75, style: q.style === 'walk' ? 'walk' : d.style }); if (q.in) { d.arr = [q.in[0], q.in[1]]; d.yaw = q.in[2]; } }; for (const d of R.doors) { const q = left.find((e) => e.old === FLOW.rooms[d.back].old && e.old); if (q) put(d, q); } for (const d of R.doors) if (!d.at) { const q = left.find((e) => e.in) ?? left[0]; if (q) put(d, q); } }
  // things: what the plot needs, papers, supplies; people: first visit, later
  const [first, later, stock] = STOCK[id] ?? ['', '', ''], names = (t) => t.split(' ').filter(Boolean);
  R.items = [...items.map((i) => ({ id: `${id}_${i.item ?? 'f_' + i.file}`, ...i })), ...Object.entries(FILES).filter(([, q]) => q.room === id).map(([k]) => ({ id: `${id}_f_${k}`, file: k })), ...stock.split(', ').filter(Boolean).map((q) => { const [item, n] = q.split(' '); return { id: `${id}_${item}`, item, ...(n ? { n: +n } : {}) }; })];
  R.spots = [...spots, ...(R.safe ? [{ id: 'type', o: 'type', run: (g) => g.typewriter() }, { id: 'box', o: 'box', run: (g) => g.itemBox() }] : [])].map((s) => ({ r: 0.75, ...s, x: marked(given, s.x) })).filter((s) => !s.only || s.x != null);
  if (given) (given.examine ?? []).forEach((e, i) => { if (!R.spots.some((s) => s.x === i)) R.spots.push({ id: 'see' + i, x: i, r: 0.7, run: (g) => g.ui.say(e.say ?? e.what.split(/[：；]/).map((t) => t.replace(/[。，]?$/, '。'))) }); });
  R.enemies = [...names(first).map((kind, i) => ({ id: 'e' + i, kind })), ...names(later).map((kind, i) => ({ id: 'l' + i, kind, when: LATER[id] ?? 'never' })), ...(P.enemies ?? [])];
  ROOMS[id] = R;
}
for (const [id, R] of Object.entries(ROOMS)) for (const d of R.doors) { const T = ROOMS[d.back], q = T.doors.find((e) => e.id === d.id && e.back === id); d.to = { room: d.back, door: d.id, get pos() { return q.arr ?? q.at ?? [(T.bounds[0] + T.bounds[2]) / 2, (T.bounds[1] + T.bounds[3]) / 2]; }, get yaw() { return q.yaw ?? 0; } }; }

/** Gives a place to everything that has none, on floor that can be walked to. Runs once, the first time the room is built. */
export function settle(w, R) {
  if (R.settled) return; R.settled = true; const n = w.nav, [x0, z0, x1, z1] = R.bounds, mx = (x0 + x1) / 2, mz = (z0 + z1) / 2, at = (c) => [n.x0 + (c % n.w + 0.5) * n.s, n.z0 + ((c / n.w | 0) + 0.5) * n.s], cells = []; for (let c = 0; c < n.g.length; c++) if (n.main[c]) cells.push(c);
  const near = (x, z) => { let b = null, bd = 1e9; for (const c of cells) { const [u, v] = at(c), d = Math.hypot(u - x, v - z); if (d < bd) { bd = d; b = [u, v]; } } return [b ?? [x, z], bd]; }, rim = cells.filter((c) => { const i = c % n.w, j = c / n.w | 0; return [[1, 0], [-1, 0], [0, 1], [0, -1]].some(([a, b]) => { const u = i + a, v = j + b; return u < 0 || v < 0 || u >= n.w || v >= n.h || n.g[v * n.w + u]; }); }), used = [];
  const far = (list, gap = 0) => { let best = null, bs = -1; for (const c of list) { const p = at(c); let m = 5; for (const u of used) m = Math.min(m, Math.hypot(u[0] - p[0], u[1] - p[1])); if (m > bs + 1e-3 && m >= gap) { bs = m; best = p; } } return best ?? at(cells[0] ?? 0); };
  for (const d of R.doors) if (d.at) used.push(d.at);
  for (const d of R.doors) if (!d.at) { const edge = rim.filter((c) => { const [x, z] = at(c); return Math.min(x - x0, x1 - x, z - z0, z1 - z) < 1.1; }); d.at = far(edge.length ? edge : rim); used.push(d.at); }
  for (const d of R.doors) { if (d.yaw == null) { const [x, z] = d.at, e = [[x - x0, 90], [x1 - x, -90], [z - z0, 0], [z1 - z, 180]].sort((a, b) => a[0] - b[0])[0]; d.yaw = e[1] * D; } d.arr = near(...(d.arr ?? [d.at[0] + Math.sin(d.yaw) * 0.75, d.at[1] + Math.cos(d.yaw) * 0.75]))[0]; }
  // what stands about: marked places first, then floor along the walls
  const own = R.raw?.examine, spotAt = (s) => (s.at ? s.at : own && s.x != null && own[s.x] ? [own[s.x].x, own[s.x].z] : s.o && R.pin?.spots.find((q) => q.id === s.o)?.at);
  for (const s of R.spots) if (s.live) s.stand = s.at;
  for (const s of R.spots) { if (s.live) continue; const a = spotAt(s); if (a) { s.at = a; const [q, d] = near(...a); s.stand = q; s.r = Math.max(s.r, d + 0.25); used.push(a); } }
  for (const s of R.spots) if (!s.at && !s.by) { s.at = far(rim); s.stand = s.at; used.push(s.at); }
  for (const s of R.spots) if (!s.at) { const o = R.spots.find((q) => q.id === s.by).stand, want = s.far ?? 2.6; let best = null, bs = 1e9; for (const c of s.bare ? cells : rim) { const p = at(c), d = Math.abs(Math.hypot(p[0] - o[0], p[1] - o[1]) - want) + used.reduce((m, u) => m + Math.max(0, 1.4 - Math.hypot(u[0] - p[0], u[1] - p[1])), 0) - (s.bare ? Math.min(1.2, rim.reduce((m, q) => Math.min(m, Math.hypot(at(q)[0] - p[0], at(q)[1] - p[1])), 9)) : 0); if (d < bs) { bs = d; best = p; } } s.at = s.stand = best; used.push(best); }
  const places = [...(R.raw?.items ?? []).map((q) => ({ pos: [q.x, w.floorY(q.x, q.z) + (q.h ?? 0), q.z], where: q.where ?? '' })), ...(R.pin?.items ?? []).map((q) => ({ ...q }))];
  for (const i of [...R.items].sort((a, b) => (typeof b.p === 'string') - (typeof a.p === 'string'))) { if (i.pos) continue; let q = (typeof i.p === 'string' ? places.find((e) => !e.gone && e.where?.includes(i.p)) : i.p != null ? places[i.p] : null) ?? places.find((e) => !e.gone); if (q) { q.gone = true; const [c, d] = near(...(q.at ?? [q.pos[0], q.pos[2]])); if (d > 1.4) q = null; else Object.assign(i, { pos: q.pos, ry: q.ry, lay: q.lay, at: q.at && d < 0.35 ? q.at : d < 0.35 ? [q.pos[0], q.pos[2]] : c }); } if (!q) { const p = far(rim); used.push(p); i.pos = [p[0], w.floorY(...p) + 0.01, p[1]]; i.at = p; } else used.push([i.pos[0], i.pos[2]]); }
  const folk = [...(R.raw?.enemies ?? []).map((q) => [q.x, q.z]), ...(R.pin?.enemies ?? [])]; for (const e of R.enemies) if (!e.pos) { const by = R.raw?.examine?.[marked(R.raw, e.x)], q = by ? [by.x, by.z] : folk.shift(); if (q) { const [c, d] = near(q[0], q[1]); e.pos = d < 0.3 ? [q[0], q[1]] : c; e.yaw = q[2] ?? Math.atan2(mx - q[0], mz - q[1]); } else { const s = cells.filter((c) => R.doors.every((d) => Math.hypot(d.at[0] - at(c)[0], d.at[1] - at(c)[1]) > 3.2)); e.pos = far(s.length ? s : cells); e.yaw = (R.enemies.indexOf(e) * 2.4) % (2 * PI); } used.push(e.pos); }
}
