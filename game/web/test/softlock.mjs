// Can the night be brought to a stop? For every one-way door and every deed that can be left undone before it: is the end still within reach afterwards?
import fs from 'node:fs';
const F = JSON.parse(fs.readFileSync(new URL('../../design/黑水市/flow.json', import.meta.url))), src = fs.readFileSync(new URL('../src/plot.js', import.meta.url), 'utf8'), pick = (n) => eval('(' + src.match(new RegExp(`const ${n} = ([\\[{][\\s\\S]*?[\\]}]);\\n`))[1] + ')'), NOBACK = pick('NOBACK'), DONE = pick('DONE'), LOCKS = pick('LOCKS'), C = ['blue', 'red', 'gold'], _ = F.doors.forEach((d) => (d[2] = LOCKS[`${d[0]}_${d[1]}`] ?? d[2])), split = (t) => t.split(',').filter((x) => x && x !== '-');
const holds = (S, k) => (C.includes(k) ? C.slice(C.indexOf(k)).some((c) => S.has(c)) : S.has(k)), oneway = [...NOBACK]; for (const [a, b, l] of F.doors) if (l === 'x' && !oneway.some(([u, v]) => (u === a && v === b) || (u === b && v === a))) console.log('never opens:', a, b);
/** Everything that can be reached and done from a room, without the one-way doors, leaving out the deed `not`. */
function run(from, S, not) {
  const R = new Set([from]); S = new Set(S); for (let more = true; more;) { more = false;
    for (const [a, b, l] of F.doors) for (const [u, v] of [[a, b], [b, a]]) { if (!R.has(u) || R.has(v) || NOBACK.some(([p, q]) => (p === u && q === v) || (p === v && q === u)) || l === 'x') continue; const k = `door:${a}_${b}`; if (l && !S.has(k)) { if (l[0] === '<') { if (l.slice(1) !== u) continue; } else if (l[0] === '!' ? !S.has(l.slice(1)) : !holds(S, l)) continue; S.add(k); } R.add(v); more = true; for (const x of DONE[v] ?? []) S.delete(x); }
    for (const [id, room, need, give] of F.events) if (id !== not && R.has(room) && !S.has('did:' + id) && split(need).every((n) => holds(S, n))) { S.add('did:' + id); split(give).forEach((g) => S.add(g)); more = true; } }
  return { R, S };
}
const canPass = (S, u, v) => { const [a, b, l] = F.doors.find(([a, b]) => (a === u && b === v) || (a === v && b === u)); return !l || l === 'x' || (l[0] === '<' ? l.slice(1) === u : l[0] === '!' ? S.has(l.slice(1)) : holds(S, l) || S.has(`door:${a}_${b}`)); };
let bad = 0, tried = 0; const chain = (from, S, not, i, depth = 0) => { const q = run(from, S, not); if (q.S.has('END')) return true; if (depth > 12) return false; return NOBACK.some(([u, v], k) => k !== i && q.R.has(u) && canPass(q.S, u, v) && chain(v, q.S, null, k, depth + 1)); };
if (!chain('apt304', [], null, -1)) { bad++; console.log('the end cannot be reached at all'); }
/** All sets that can hold when arriving at each one-way door, with one deed skipped at a time. */
const walk = (from, S, seen, not) => { const q = run(from, S, not); for (const [u, v] of NOBACK) if (q.R.has(u) && !seen.has(v) && canPass(q.S, u, v)) { tried++; const s2 = new Set(seen).add(v); if (!chain(v, q.S, null, -1)) { bad++; console.log(`stuck: through ${u} > ${v} without "${not}"`); } else walk(v, q.S, s2, not); } };
for (const e of [null, ...F.events.map((q) => q[0])]) walk('apt304', [], new Set(), e); console.log(`${tried} crossings tried, ${bad} dead ends`); process.exit(bad ? 1 : 0);
