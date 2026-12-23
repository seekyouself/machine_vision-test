// The town on paper, no browser: doors that match, names that exist, flags that are both set and read, and a walk through the plan (design/graph.json) that can never lock itself in.
import { build } from 'esbuild';
import { readFileSync, readdirSync, writeFileSync, rmSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
const f = join(tmpdir(), `static-${process.pid}.mjs`), E = {}; for (const e of ['webp', 'png', 'jpg', 'bin', 'woff2']) E['.' + e] = 'empty';
const r = await build({ stdin: { contents: "export { ROOMS, AREAS } from './src/rooms.js'; export { ITEMS, FILES, ENEMIES } from './src/data.js'; export { CUTS } from './src/story.js';", resolveDir: '.' }, bundle: true, write: false, format: 'esm', loader: E, logLevel: 'error' });
writeFileSync(f, r.outputFiles[0].text); const { ROOMS, AREAS, ITEMS, FILES, ENEMIES, CUTS } = await import(f); rmSync(f);
const bad = [], no = (c, ...m) => { if (c) bad.push(m.join(' ')); }, src = readdirSync('src').filter((n) => n.endsWith('.js') && !['plates.js', 'cast.js'].includes(n)).map((n) => readFileSync('src/' + n, 'utf8')).join('\n'), have = new Set(readdirSync('assets')), D = new Map();
for (const [id, R] of Object.entries(ROOMS)) {
  no(!AREAS[R.area ?? 0], id, 'area'); for (const c of R.cams) no(!have.has(c.plate + '_depth.webp'), id, 'no picture', c.plate); const ids = [...R.doors, ...R.items, ...R.spots, ...(R.enemies ?? [])].map((o) => o.id); no(new Set(ids).size !== ids.length && ids.filter((v, i) => ids.indexOf(v) !== i).some((v) => v != null), id, 'double id', ids.filter((v, i) => ids.indexOf(v) !== i));
  for (const it of R.items) no(it.file ? !FILES[it.file] : !ITEMS[it.item], id, it.id, 'unknown'); for (const e of R.enemies ?? []) no(!ENEMIES[e.kind], id, e.id, e.kind);
  for (const s of R.spots) no(!s.run && !s.t, id, s.id, 'does nothing');
  for (const d of R.doors) { no(D.has(d.id), 'door id twice', d.id); D.set(d.id, [id, d]); if (!d.to) continue; const T = ROOMS[d.to.room]; if (!T) { no(true, d.id, 'to nowhere'); continue; } const back = T.doors.filter((q) => q.to?.room === id), n = Math.min(...back.map((q) => Math.hypot(q.at[0] - d.to.pos[0], q.at[1] - d.to.pos[1]))); no(!back.length, d.id, 'no way back'); no(back.length && n > 2.4, d.id, 'arrives', n.toFixed(1), 'm from the door'); if (d.flag && d.flag !== 'never') no(!back.some((q) => q.bolt === d.flag) && !new RegExp(`setFlag\\('${d.flag}'|'${d.flag}'[^\\n]*setFlag\\(f\\)|first\\(g, '${d.flag}'`).test(src), d.id, 'flag never set', d.flag); }
}
const m = (re) => new Set([...src.matchAll(re)].map((q) => q[1])), set = new Set([...m(/setFlag\('(\w+)'/g), ...m(/first\(g, '(\w+)'/g), ...m(/bolt: '(\w+)'/g), 'evac', 'spec', 'ring', 'door_la2', 'w_fish', 'w_lamp', 'w_anchor']), get = new Set([...m(/flag\('(\w+)'/g), ...m(/first\(g, '(\w+)'/g), ...m(/flag: '(\w+)'/g), ...m(/when: '(\w+)'/g)]);
for (const x of get) if (!/^(got_|door_|saw_|never$)/.test(x)) no(!set.has(x), 'flag read, never set:', x); for (const x of set) if (!/^(got_|door_|w_|dosed$)/.test(x)) no(!get.has(x), 'flag set, never read:', x);
for (const x of m(/'got_(\w+)'/g)) no(!ITEMS[x], 'got_ of unknown', x); for (const x of m(/CUTS\.(\w+)/g)) no(!CUTS[x], 'no scene', x); for (const x of Object.keys(CUTS)) no(!new RegExp(`CUTS\\.${x}\\b`).test(src), 'scene unused', x);
const placed = new Set(Object.values(ROOMS).flatMap((q) => q.items.map((i) => i.file ?? i.item))); for (const x of Object.keys(FILES)) no(!placed.has(x) && !new RegExp(`(readFile|addFile)\\('${x}'`).test(src), 'file nowhere', x);
for (const [x, I] of Object.entries(ITEMS)) no(I.type === 'key' && x !== 'radio' && !placed.has(x) && !new RegExp(`(give|grant|pickup)\\((g, )?'${x}'`).test(src), 'key item nowhere', x);
// the walk
const G = JSON.parse(readFileSync('../design/graph.json')), S = new Set(), node = (id, at) => { const s = ROOMS[id].split; return s && !S.has(s.flag) ? id + '#' + s.side(...at) : id; }, name = (n) => n.split('#')[0], pass = (d) => d.flag !== 'never' && (d.bolt || !d.flag || S.has(d.flag)) && (!d.key || S.has(d.key));
for (const d of G.doors) { const a = D.get(d.door_from), b = D.get(d.door_to); no(!a || !b || a[0] !== name(d.from) || (b[0] !== name(d.to)), 'plan', d.door_from, d.door_to); }
const reach = (from) => { const seen = new Set([from]), q = [from]; while (q.length) { const n = q.pop(); for (const d of ROOMS[name(n)].doors) if (d.to && node(name(n), d.at) === n && pass(d)) { if (d.bolt) S.add(d.bolt); const t = node(d.to.room, d.to.pos); if (!seen.has(t)) { seen.add(t); q.push(t); } } } return seen; };
let at = 'office'; for (const s of G.steps) { const R = reach(at), to = [...R].find((n) => name(n) === name(s.room)); no(!to, 'step', s.n, s.event, 'cannot get from', at, 'to', s.room); if (to) at = to; for (const x of s.gives) S.add(x); at = node(name(at), at.includes('#') ? [0, at.endsWith('N') ? -9 : 0] : [0, 0]); if (s.event === 'leech' || s.event === 'matron' || s.event === 'parkKey') console.log(s.event, 'reach', reach(at).size, 'pharm', reach(at).has('pharm')); }
// left the hospital by the ambulance bay without the serum: round by park, plaza, palace and the flyover street
{ const R = reach('viaduct'); no(!R.has('pharm') || !R.has('plaza'), 'serum lost after the one-way exit'); }
console.log(bad.length ? bad.join('\n') : 'ok', '\n' + Object.keys(ROOMS).length, 'rooms', new Set(Object.values(ROOMS).flatMap((q) => q.cams.map((c) => c.plate))).size, 'cameras', D.size, 'doors'); process.exit(bad.length ? 1 : 0);
