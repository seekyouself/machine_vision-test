// Bundles everything, images and fonts included, into one HTML file that runs by double-clicking.
import { build } from 'esbuild';
import { readFileSync, writeFileSync, mkdirSync, readdirSync, existsSync } from 'node:fs';
// every background in assets/ (picture, depth, camera) becomes an entry of src/plates.js
const plates = readdirSync('assets').filter((f) => f.endsWith('_depth.webp')).map((f) => f.slice(0, -11)).sort();
const used = new Set(readdirSync('src').filter((f) => f.startsWith('rooms')).flatMap((f) => [...readFileSync('src/' + f, 'utf8').matchAll(/plate: '(\w+)'|cam\('(\w+)'/g)].map((m) => m[1] ?? m[2]))), gone = [...used].filter((p) => !plates.includes(p)); if (gone.length) throw new Error('no picture for: ' + gone.join(', '));
writeFileSync('src/plates.js', '// Written by build.mjs from the files in assets/.\n' + plates.map((p) => `import ${p}C from '../assets/${p}.webp'; import ${p}D from '../assets/${p}_depth.webp'; import ${p}J from '../assets/${p}.json';\n`).join('') + `export const PLATES = { ${plates.map((p) => `${p}: [${p}C, ${p}D, ${p}J]`).join(', ')} };\n`);
// every baked figure in assets/people becomes an entry of src/cast.js
const cast = existsSync('assets/people') ? readdirSync('assets/people').filter((f) => f.endsWith('.bin')).map((f) => f.slice(0, -4)).sort() : [];
writeFileSync('src/cast.js', '// Written by build.mjs from the files in assets/people.\nimport hair from \'../assets/people/hair.webp\';\n' + cast.map((p) => `import ${p}B from '../assets/people/${p}.bin'; import ${p}C from '../assets/people/${p}_c.webp'; import ${p}N from '../assets/people/${p}_n.webp'; import ${p}S from '../assets/people/${p}_s.webp';\n`).join('') + `export const HAIR = hair, PEOPLE = { ${cast.map((p) => `${p}: [${p}B, ${p}C, ${p}N, ${p}S]`).join(', ')} };\n`);
const r = await build({ entryPoints: ['src/main.js'], bundle: true, minify: true, write: false, format: 'iife', target: 'es2022', loader: { '.jpg': 'dataurl', '.png': 'dataurl', '.webp': 'dataurl', '.bin': 'binary', '.json': 'json' }, charset: 'utf8' });
const js = r.outputFiles[0].text.replaceAll('</script', '<\\/script');
const css = readFileSync('src/style.css', 'utf8').replace(/url\(asset:([^)]+)\)/g, (_, f) => `url(data:font/woff2;base64,${readFileSync('assets/' + f).toString('base64')})`);
mkdirSync('dist', { recursive: true });
const html = readFileSync('index.html', 'utf8').replace('/*CSS*/', () => css).replace('/*JS*/', () => js);
writeFileSync('dist/hollin-bay.html', html);
console.log(`dist/hollin-bay.html ${(html.length / 1e6).toFixed(1)} MB`);
