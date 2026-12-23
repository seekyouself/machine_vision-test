// Zips the built game and its walkthrough into ../release/blackwater.zip. node build.mjs && node release.mjs
import { execFileSync } from 'node:child_process'; import { copyFileSync, mkdtempSync, rmSync, statSync } from 'node:fs'; import { tmpdir } from 'node:os'; import { join, resolve } from 'node:path';
const dir = mkdtempSync(join(tmpdir(), 'hb-')), zip = resolve('../release/blackwater.zip'); copyFileSync('dist/blackwater.html', join(dir, 'blackwater.html')); copyFileSync('../release/攻略.md', join(dir, 'walkthrough_zh.md')); rmSync(zip, { force: true });
execFileSync('python3', ['-I', '-c', "import zipfile, sys\nwith zipfile.ZipFile(sys.argv[2], 'w', zipfile.ZIP_DEFLATED, compresslevel=9) as z:\n  for n, a in (('blackwater.html', '黑水市_试玩版.html'), ('walkthrough_zh.md', '攻略.md')): z.write(sys.argv[1] + '/' + n, a)", dir, zip]); rmSync(dir, { recursive: true });
console.log(zip, (statSync(zip).size / 1e6).toFixed(1) + ' MB');
