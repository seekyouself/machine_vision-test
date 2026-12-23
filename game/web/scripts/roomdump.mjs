// The walkable height and the colliders of every room as JSON, for placeholders.py.
import { build } from 'esbuild';
import { writeFileSync, rmSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
const f = join(tmpdir(), `rooms-${process.pid}.mjs`), r = await build({ stdin: { contents: "export { ROOMS } from './src/rooms.js'; export { default as SOLIDS } from './src/solids.json';", resolveDir: '.' }, bundle: true, write: false, format: 'esm', loader: { '.webp': 'empty', '.png': 'empty', '.jpg': 'empty', '.bin': 'empty' }, logLevel: 'error' });
writeFileSync(f, r.outputFiles[0].text); const { ROOMS, SOLIDS } = await import(f); rmSync(f);
const out = {}, S = 0.1;
for (const [id, d] of Object.entries(ROOMS)) { const [x0, z0, x1, z1] = d.bounds, n = Math.round((x1 - x0) / S) + 1, m = Math.round((z1 - z0) / S) + 1, h = []; for (let j = 0; j < m; j++) for (let i = 0; i < n; i++) h.push(+(d.floorY?.(x0 + i * S, z0 + j * S) ?? 0).toFixed(3)); out[id] = { bounds: d.bounds, n, m, h, solids: SOLIDS[id] ?? [], cams: d.cams.map((c) => c.plate) }; }
process.stdout.write(JSON.stringify(out));
