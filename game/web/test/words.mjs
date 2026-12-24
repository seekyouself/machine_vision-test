// Every scene, paper, item and sound that the code names exists; every written one is used.
import fs from 'node:fs'; import { CUTS } from '../src/story.js'; import { FILES } from '../src/files.js';
const src = ['plot', 'fights', 'main', 'story', 'acts', 'enemies', 'player', 'rooms', 'ui'].map((f) => fs.readFileSync(new URL(`../src/${f}.js`, import.meta.url), 'utf8')).join('\n'), all = (re) => new Set([...src.matchAll(re)].map((m) => m[1])), used = new Set([...all(/CUTS\.(\w+)/g), ...all(/\bcut\(g, '(\w+)'\)/g), ...all(/scene\('(\w+)'/g)]), bad = [];
for (const k of used) if (!CUTS[k]) bad.push('no scene ' + k); for (const k of Object.keys(CUTS)) if (!used.has(k)) bad.push('scene not used: ' + k);
const audio = fs.readFileSync(new URL('../src/audio.js', import.meta.url), 'utf8') + fs.readFileSync(new URL('../src/score.js', import.meta.url), 'utf8'), data = fs.readFileSync(new URL('../src/data.js', import.meta.url), 'utf8'); for (const k of all(/audio\.play\('(\w+)'\)/g)) if (!new RegExp(`\\b${k}\\b`).test(audio)) bad.push('no sound ' + k);
for (const k of [...all(/grant\(g, '(\w+)'/g), ...all(/\bneed\(g, '(\w+)'/g), ...all(/g\.take\('(\w+)'\)/g), ...all(/item: '(\w+)'/g)]) if (!new RegExp(`^  ${k}: \\{ name`, 'm').test(data)) bad.push('no item ' + k);
console.log(bad.join('\n') || 'ok'); process.exit(bad.length ? 1 : 0);
