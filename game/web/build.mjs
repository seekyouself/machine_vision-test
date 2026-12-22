// Bundles everything, images and fonts included, into one HTML file that runs by double-clicking.
import { build } from 'esbuild';
import { readFileSync, writeFileSync, mkdirSync, readdirSync } from 'node:fs';
// every background in assets/ (picture, depth, camera) becomes an entry of src/plates.js
const plates = readdirSync('assets').filter((f) => f.endsWith('_depth.png')).map((f) => f.slice(0, -10)).sort();
writeFileSync('src/plates.js', '// Written by build.mjs from the files in assets/.\n' + plates.map((p) => `import ${p}C from '../assets/${p}.jpg'; import ${p}D from '../assets/${p}_depth.png'; import ${p}J from '../assets/${p}.json';\n`).join('') + `export const PLATES = { ${plates.map((p) => `${p}: [${p}C, ${p}D, ${p}J]`).join(', ')} };\n`);
const r = await build({ entryPoints: ['src/main.js'], bundle: true, minify: true, write: false, format: 'iife', target: 'es2022', loader: { '.jpg': 'dataurl', '.png': 'dataurl', '.webp': 'dataurl' }, charset: 'utf8' });
const js = r.outputFiles[0].text.replaceAll('</script', '<\\/script');
const css = readFileSync('src/style.css', 'utf8').replace(/url\(asset:([^)]+)\)/g, (_, f) => `url(data:font/woff2;base64,${readFileSync('assets/' + f).toString('base64')})`);
mkdirSync('dist', { recursive: true });
const html = readFileSync('index.html', 'utf8').replace('/*CSS*/', () => css).replace('/*JS*/', () => js);
writeFileSync('dist/hollin-bay.html', html);
console.log(`dist/hollin-bay.html ${(html.length / 1e6).toFixed(1)} MB`);
