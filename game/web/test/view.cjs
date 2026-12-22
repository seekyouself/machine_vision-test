const { chromium } = require('playwright');
(async () => {
  const out = process.argv[2], b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'] });
  const shot = async (name, fn) => { const p = await b.newPage({ viewport: { width: 1400, height: 620 } }); p.on('pageerror', (e) => console.log('ERR', e.message)); await p.goto('file://' + __dirname + '/../dist/viewer.html'); await p.waitForFunction('window.ready'); console.log(name, await p.evaluate(fn)); await p.screenshot({ path: `${out}/${name}.png` }); await p.close(); };
  await Promise.all([
    shot('v_kinds', () => show([['player', {}, -3.3, 0.3, 0, 'handgun'], ['shambler', { mode: 'chase', speed: 0.7 }, -2.3, 0.2], ['worker', { mode: 'idle' }, -1.4, -0.2], ['runner', { mode: 'chase', speed: 3 }, -0.4, 0.5], ['bloater', { mode: 'chase', speed: .5 }, 0.75, 0], ['crawler', { mode: 'chase', speed: .5 }, 1.8, 0.4, 0.4], ['dog', { mode: 'ready' }, 2.6, 0.7, 0.3], ['brute', { mode: 'chase', speed: 1 }, 3.6, -0.3, -0.3]], [[0, 1.35, 8.2], [0.1, 0.95, 0]])),
    shot('v_player', () => show([['player', { move: 'walk', speed: 1.5 }, -3.0, 0.9, 0, 'handgun'], ['player', { move: 'run', speed: 3 }, -2.0, 0.9, 0, 'handgun'], ['player', { aim: true }, -1.0, 0.9, 0, 'handgun'], ['player', { aim: true, pitch: 1 }, 0, 0.9, 0, 'handgun'], ['player', { aim: true, pitch: -1 }, 1.0, 0.9, 0, 'magnum'], ['player', { aim: true }, 2.0, 0.9, 0, 'shotgun'], ['player', { aim: true, slash: .6 }, 3.1, 0.9, 0, 'knife']], [[0, 1.3, 7.4], [0.1, 0.95, 0]])),
    shot('v_items', () => items(['knife', 'handgun', 'shotgun', 'magnum', 'ammo9', 'shells', 'ammo44', 'herbG', 'herbR', 'herbB', 'herbGR', 'herbGRB', 'spray', 'ribbon', 'storageKey', 'dinerKey', 'fuse', 'radio', 'file'])),
  ]);
  await b.close();
})();
