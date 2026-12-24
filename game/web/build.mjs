// Bundles everything, images and fonts included, into one HTML file that runs by double-clicking.
import { build } from 'esbuild';
import { readFileSync, writeFileSync, mkdirSync, readdirSync, existsSync } from 'node:fs';
// every background in assets/ (picture, depth, camera) becomes an entry of src/plates.js
const plates = readdirSync('assets').filter((f) => f.endsWith('_depth.webp')).map((f) => f.slice(0, -11)).sort();
const used = new Set(readdirSync('src').filter((f) => f === 'sets.js').flatMap((f) => [...readFileSync('src/' + f, 'utf8').matchAll(/plate: '(\w+)'|cam\('(\w+)'/g)].map((m) => m[1] ?? m[2]))), gone = [...used].filter((p) => !plates.includes(p)); if (gone.length) throw new Error('no picture for: ' + gone.join(', '));
writeFileSync('src/plates.js', '// Written by build.mjs from the files in assets/.\n' + plates.map((p) => `import ${p}C from '../assets/${p}.webp'; import ${p}D from '../assets/${p}_depth.webp'; import ${p}J from '../assets/${p}.json';\n`).join('') + `export const PLATES = { ${plates.map((p) => `${p}: [${p}C, ${p}D, ${p}J]`).join(', ')} };\n`);
// the campaign: rooms, doors and locks from the design, and every room file the scene builders have delivered, becomes src/campaign.js
const plan = '../design/黑水市/', given = readdirSync(plan + '房间').filter((f) => f.endsWith('.json')).sort().flatMap((f) => { try { const own = process.env.TRY && existsSync(`${process.env.TRY}/${f}`); return [JSON.parse(readFileSync(own ? `${process.env.TRY}/${f}` : plan + '房间/' + f, 'utf8'))]; } catch (e) { console.warn('房间/' + f + ': ' + e.message); return []; } }).filter((r) => r.id && r.walk?.length && r.cams?.length);
// While the cameras of a room are being redone its data runs ahead of its pictures. The last data that fits the pictures is kept in assets/rooms and used until the new ones are all there.
const drawn = Object.fromEntries(given.map((r) => [r.id, r]));
const fits = (r) => r.cams.every((c) => { try { const m = JSON.parse(readFileSync(`assets/${c.id}.json`, 'utf8')).matrix; return existsSync(`assets/${c.id}_depth.webp`) && Math.hypot(m[0][3] - c.pos[0], -m[1][3] - c.pos[2], m[2][3] - c.pos[1]) < 0.06; } catch { return false; } }), held = [];
mkdirSync('assets/rooms', { recursive: true });
for (const [i, r] of given.entries()) { const f = `assets/rooms/${r.id}.json`, now = JSON.stringify(r); if (fits(r)) { if (!process.env.TRY && (!existsSync(f) || readFileSync(f, 'utf8') !== now)) writeFileSync(f, now); } else if (!process.env.DRAFTS && existsSync(f)) { const old = JSON.parse(readFileSync(f, 'utf8')); if (fits(old)) { given[i] = old; held.push(r.id); } } }
if (held.length) console.log('waiting for new pictures, shown as they were: ' + held.join(' '));
const { rooms, doors, events } = JSON.parse(readFileSync(plan + 'flow.json', 'utf8'));
const { floors, islands } = JSON.parse(readFileSync(plan + '平面.json', 'utf8'));
// a floor given as a list of rooms was drawn in one set of coordinates: every room's place on the map is where its floor is
for (const f of floors) if (Array.isArray(f.rooms)) f.rooms = Object.fromEntries(f.rooms.map((e) => { const [id, dx, dz] = [e].flat(), w = drawn[id]?.walk?.map((r) => [r[0] + (dx ?? 0), r[1] + (dz ?? 0), r[2] + (dx ?? 0), r[3] + (dz ?? 0)]);   /* [id, dx, dz]: a room with an origin of its own */ if (!w) throw new Error(`平面.json: ${f.name} needs 房间/${id}.json`); const v = [0, 1, 2, 3].map((i) => Math[i < 2 ? 'min' : 'max'](...w.map((r) => r[i]))); return [id, [v[0], v[1], v[2] - v[0], v[3] - v[1]].map((q) => +q.toFixed(2))]; }));
const homeless = Object.keys(rooms).filter((id) => !floors.some((f) => f.rooms[id])); if (homeless.length) throw new Error('平面.json has no place for: ' + homeless.join(', '));
writeFileSync('src/campaign.js', '// Written by build.mjs from design/黑水市/flow.json, 平面.json and 房间/*.json.\n/* eslint-disable */\nexport const FLOORS = ' + JSON.stringify(floors) + ', ISLANDS = ' + JSON.stringify(islands) + ';\nexport const FLOW = ' + JSON.stringify({ rooms, doors, events }) + ';\nexport const DELIVERED = {\n' + given.map((r) => { const { floorY, py, ...q } = r; return `  ${r.id}: { ...${JSON.stringify(q)}, floorY: (x, z) => (${String(floorY ?? 0).replace(/\bMath\./g, 'Math.')}) },\n`; }).join('') + '};\n');
// every baked figure in assets/people becomes an entry of src/cast.js
const cast = existsSync('assets/people') ? readdirSync('assets/people').filter((f) => f.endsWith('.bin')).map((f) => f.slice(0, -4)).filter((k) => !['knocker', 'leech', 'matron'].includes(k)).sort() : [];   // three bodies nobody wears any more
writeFileSync('src/cast.js', '// Written by build.mjs from the files in assets/people.\nimport hair from \'../assets/people/hair.webp\';\n' + cast.map((p) => `import ${p}B from '../assets/people/${p}.bin'; import ${p}C from '../assets/people/${p}_c.webp'; import ${p}N from '../assets/people/${p}_n.webp'; import ${p}S from '../assets/people/${p}_s.webp';\n`).join('') + `export const HAIR = hair, PEOPLE = { ${cast.map((p) => `${p}: [${p}B, ${p}C, ${p}N, ${p}S]`).join(', ')} };\n`);
const r = await build({ entryPoints: ['src/main.js'], bundle: true, minify: true, write: false, format: 'iife', target: 'es2022', loader: { '.jpg': 'dataurl', '.png': 'dataurl', '.webp': 'dataurl', '.bin': 'binary', '.json': 'json' }, charset: 'utf8', define: { __DRAFTS__: process.env.DRAFTS ? 'true' : 'false' } });
const js = r.outputFiles[0].text.replaceAll('</script', '<\\/script');
const css = readFileSync('src/style.css', 'utf8').replace(/url\(asset:([^)]+)\)/g, (_, f) => `url(data:font/woff2;base64,${readFileSync('assets/' + f).toString('base64')})`);
mkdirSync('dist', { recursive: true });
const html = readFileSync('index.html', 'utf8').replace('/*CSS*/', () => css).replace('/*JS*/', () => js);
const out = process.env.TRY ? 'dist/try.html' : process.env.DRAFTS ? 'dist/drafts.html' : 'dist/blackwater.html';                // TRY=dir: room files in that folder stand in for those of the same name, to try something out; DRAFTS=1: every room from its new data, also where the plates are still the old ones
writeFileSync(out, html);
console.log(`${out} ${(html.length / 1e6).toFixed(1)} MB`);
