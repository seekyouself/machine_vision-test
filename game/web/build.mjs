// Bundles everything, images and fonts included, into one HTML file that runs by double-clicking.
import { build } from 'esbuild';
import { readFileSync, writeFileSync, mkdirSync } from 'node:fs';
const r = await build({ entryPoints: ['src/main.js'], bundle: true, minify: true, write: false, format: 'iife', target: 'es2022', loader: { '.jpg': 'dataurl', '.png': 'dataurl', '.webp': 'dataurl' }, charset: 'utf8' });
const js = r.outputFiles[0].text.replaceAll('</script', '<\\/script');
const css = readFileSync('src/style.css', 'utf8').replace(/url\(asset:([^)]+)\)/g, (_, f) => `url(data:font/woff2;base64,${readFileSync('assets/' + f).toString('base64')})`);
mkdirSync('dist', { recursive: true });
const html = readFileSync('index.html', 'utf8').replace('/*CSS*/', () => css).replace('/*JS*/', () => js);
writeFileSync('dist/hollin-bay.html', html);
console.log(`dist/hollin-bay.html ${(html.length / 1e6).toFixed(1)} MB`);
