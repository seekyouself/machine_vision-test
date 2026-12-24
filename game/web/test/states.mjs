// The poses of the game as functions of time, for the picture strips and the measurements.
// name: [state at (seconds, 0..1), length, {warm: seconds before, from: the state it comes out of, turn: rad/s, go: m/s it is moved by something other than its feet}]
const zed = (mode, o) => (t, u) => ({ mode, t: u, dist: 1, ...o }), fall = (o) => (t) => ({ mode: 'down', t, ...o });
const base = {
  stand: [() => ({}), 4], walk: [() => ({ move: 'walk', speed: 1.4 }), 1], run: [() => ({ move: 'run', speed: 3.15 }), 0.8], back: [() => ({ move: 'back', speed: 0.95 }), 1.4], turn: [() => ({ turn: 1 }), 1.2, { turn: 2.7 }],
  limp: [() => ({ move: 'walk', speed: 0.95, danger: 1 }), 1.3], limprun: [() => ({ move: 'run', speed: 2.14, danger: 1 }), 0.9], hurtstand: [() => ({ danger: 1 }), 2], stop: [(t) => (t < 0.35 ? { move: 'walk', speed: 1.4 } : {}), 1.2], start: [(t) => (t < 0.2 ? {} : { move: 'walk', speed: 1.4 }), 1.2, { warm: 1 }],
  pickhigh: [(t, u) => ({ pickup: Math.max(0.01, u) }), 0.8, { from: {} }], picklow: [(t, u) => ({ pickup: Math.max(0.01, u), low: true }), 0.67, { from: {} }],
  hurt: [(t) => (t < 0.5 ? { hurt: Math.min(1, (0.5 - t) * 3) } : {}), 0.8, { from: {} }], grabbed: [() => ({ grabbed: true }), 1], shove: [(t, u) => ({ shove: u }), 0.5, { from: { grabbed: true } }], die: [(t) => ({ dead: t + 0.01 }), 2.4, { from: {} }],
};
const armed = {
  aim: [() => ({ aim: true }), 1], up: [() => ({ aim: true, pitch: 1 }), 1], down: [() => ({ aim: true, pitch: -1 }), 1], raise: [(t) => (t < 0.1 ? {} : { aim: true }), 0.6, { from: {} }], lower: [(t) => (t < 0.1 ? { aim: true } : {}), 0.6, { from: { aim: true } }], aimturn: [() => ({ aim: true }), 1.2, { turn: 1.5 }],
  fire: [(t) => ({ aim: true, kick: t }), 1, { from: { aim: true } }], reload: [(t, u) => ({ aim: true, reload: 1 - u }), 2, { from: { aim: true } }],
};
const gun = (o) => () => ({ gun: true, ...o }), act = (act, wind, hit, rest) => [(t) => ({ act, u: Math.min(1, t / wind), v: t < wind ? 0 : Math.min(1, (t - wind) / hit), w: t < wind + hit ? 0 : Math.min(1, (t - wind - hit) / rest), speed: act === 'carry' ? 1.2 : 0 }), wind + hit + rest];
const kick = { smg: 0.5, spear: 0.7, handgun: 1.0, shotgun: 1.7, magnum: 2.0 }, STATES = {
  ...base,
  gstand: [gun({}), 2], gwalk: [gun({ speed: 1.5 }), 1], gback: [gun({ speed: -0.9 }), 1], gaim: [gun({ aim: true }), 1], gload: [(t, u) => ({ gun: true, load: u }), 2],
  bfist: act('fist', 1.1, 0.6, 1.3), bgrab: act('grab', 0.9, 0.3, 1.5), bcarry: act('carry', 9, 1, 1).with(1, 2), bneedle: act('needle', 1.0, 0.2, 1.4), bslam: act('slam', 1.1, 0.25, 1.6), bdrag: act('drag', 0.9, 0.3, 1.2), bplough: act('plough', 1.2, 0.8, 1.0), bkneel: [(t, u) => ({ act: 'kneel', u, v: 0, w: 0 }), 4], bshock: act('shock', 2, 1, 1), bfit: [(t, u) => ({ act: 'fit', u, v: 0, w: 0 }), 3], bbrace: act('brace', 2, 1, 1),
  slash: [(t, u) => ({ aim: true, slash: Math.max(0.001, u) }), 0.55, { from: { aim: true } }], slashlow: [(t, u) => ({ aim: true, pitch: -1, slash: Math.max(0.001, u) }), 0.55, { from: { aim: true, pitch: -1 } }],
  zstand: [() => ({ mode: 'idle' }), 3], zwalk: [() => ({ mode: 'chase', speed: 0.72 }), 1.9], zwander: [() => ({ mode: 'idle', speed: 0.35 }), 2.6], znear: [() => ({ mode: 'chase', speed: 0.72, dist: 1.1 }), 1.9], zrun: [() => ({ mode: 'chase', speed: 2.75, dist: 2 }), 0.8], zbig: [() => ({ mode: 'chase', speed: 1.4 }), 1.6], zcharge: [() => ({ mode: 'chase', speed: 3.9 }), 0.8], zback: [() => ({ mode: 'chase', speed: -0.3, dist: 0.8 }), 2],
  zgrab: [() => ({ mode: 'grab', dist: 0.46 }), 1], zlunge: [(t, u) => ({ mode: 'lunge', t: u, dist: 1, speed: u < 0.55 ? 0.25 : 2.1 }), 0.8, { from: { mode: 'chase', speed: 0.7, dist: 1 } }], zmiss: [(t, u) => ({ mode: 'recover', t: u, len: 1.7, miss: true, speed: Math.max(0, 0.6 - t * 2) }), 1.7, { from: { mode: 'lunge', t: 0.9 } }],
  zswipe: [zed('swipe'), 1, { from: { mode: 'chase', dist: 1 } }], zflinch: [(t) => ({ mode: 'chase', speed: 0.72, dir: t < 0.6 ? -1 : 1, flinch: Math.exp(-(t % 0.6) * 11) }), 1.2],
  zstag: [(t, u) => ({ mode: 'stagger', t: u, len: 1.05 }), 1.05, { from: { mode: 'chase' }, go: -2.4 }], zstagback: [(t, u) => ({ mode: 'stagger', t: u, len: 1.05, dir: 1 }), 1.05, { from: { mode: 'chase' }, go: 2.4 }], crawl: [() => ({ mode: 'chase', speed: 0.55 }), 1.2], dogwalk: [() => ({ mode: 'idle', speed: 0.8 }), 0.8], dogrun: [() => ({ mode: 'chase', speed: 3.9 }), 0.42], dogturn: [() => ({ mode: 'chase' }), 0.8, { turn: 4 }], dogstag: [(t, u) => ({ mode: 'stagger', t: u, len: 0.6 }), 0.6, { from: { mode: 'chase', speed: 3 }, go: -1 }],
  zstaglong: [(t, u) => ({ mode: 'stagger', t: u, len: 2 }), 2, { from: { mode: 'chase' }, go: -4 }],
  zdown: [fall(), 1.4, { from: { mode: 'chase' } }], zdownfwd: [fall({ dir: 1 }), 1.4, { from: { mode: 'chase' } }], zrise: [(t, u) => ({ mode: 'rise', t: Math.min(1, t / 1.4) }), 1.6, { from: { mode: 'down', t: 2 }, warm: 1.5 }], zrisefwd: [(t, u) => ({ mode: 'rise', t: Math.min(1, t / 1.4), dir: 1 }), 1.6, { from: { mode: 'down', t: 2, dir: 1 }, warm: 1.5 }],
  zdead: [(t) => ({ mode: 'dead', t }), 1.4, { from: { mode: 'chase' } }], zdeadfwd: [(t) => ({ mode: 'dead', t, dir: 1 }), 1.4, { from: { mode: 'chase' } }], zdeaddown: [(t) => ({ mode: 'dead', t, dir: 1 }), 1, { from: { mode: 'down', t: 2 }, warm: 1.5 }],
  zeat: [() => ({ mode: 'eat' }), 2.5, { warm: 1.5 }], zlisten: [() => ({ mode: 'listen' }), 2], zvomit: [(t, u) => ({ mode: 'vomit', t: u }), 1.25, { from: {} }], zready: [() => ({ mode: 'ready' }), 0.4, { from: { mode: 'chase', speed: 2 } }], zleap: [zed('leap'), 0.46, { from: { mode: 'chase', speed: 2 }, go: 4, still: true, hop: 0.45 }],
  fswim: [() => ({ mode: 'under', speed: 2.2, turn: 0.5 }), 2], femerge: [(t, u) => ({ mode: 'emerge', t: t / 0.9 }), 1.2, { from: { mode: 'under' } }], frush: [(t, u) => ({ mode: 'rush', t: u }), 2.2, { from: { mode: 'chase' } }], fstun: [() => ({ mode: 'stun', dry: true }), 1.5], fdry: [() => ({ mode: 'chase', dry: true }), 6], fdead: [(t) => ({ mode: 'dead', t, dry: true }), 2, { from: { mode: 'stun', dry: true } }],
  llash: [(t, u) => ({ mode: 'lash', t: u, rise: -1.7 }), 1.25, { from: { mode: 'chase', rise: -1.7 } }], lspit: [(t, u) => ({ mode: 'spit', t: u, rise: -1.7 }), 1.3, { from: { mode: 'chase', rise: -1.7 } }], lstun: [() => ({ mode: 'stun', rise: -1.95 }), 1.5], lidle: [() => ({ mode: 'chase', rise: -1.7 }), 3], ldead: [(t) => ({ mode: 'dead', t, rise: -2 - t * 0.5 }), 2],
};
/** Weapons go in front: gun, mag, shot, knife (gunwalk, shotfire, knifeaim...). */
export const WEAPON = { gun: 'handgun', mag: 'magnum', shot: 'shotgun', knife: 'knife', smg: 'smg', spear: 'spear' };
export function state(name) {
  const [, w, n] = name.match(/^(gun|mag|shot|knife|smg|spear)?(.+)$/), id = WEAPON[w] ?? null, S = STATES[n] ?? (id && armed[n]); if (!S) throw new Error(`no state ${name}: ${[...Object.keys(STATES), ...Object.keys(armed).map((x) => `(gun|mag|shot|knife)${x}`)].join(' ')}`);
  return { id, at: S[0], len: S[1], ...S[2] };
}
/** Runs a state on a rig at 60 frames a second and calls each(frame, frames) after every one of them. */
export function play(A, rig, kind, name, each, dt = 1 / 60) {
  const S = state(name), R = rig.root, sync = (o) => { if (o.kick != null) { o.recoil = kick[S.id] * Math.exp(-o.kick * 9); o.shot = o.kick; } return o; };
  const go = (o) => { o = sync(o); if (o.speed && !S.still) { const d = o.speed * (o.move === 'back' ? -1 : 1); R.position.x += Math.sin(R.rotation.y) * d * dt; R.position.z += Math.cos(R.rotation.y) * d * dt; } if (S.turn) R.rotation.y += S.turn * dt; o.gun ? A.poseGunner(rig, dt, { speed: 0, recoil: 0, weapon: S.id, ...o }) : o.act ? A.poseAct(rig, dt, { speed: 0, ...o }) : kind === 'player' ? A.posePlayer(rig, dt, { danger: 0, move: null, speed: 0, turn: 0, slash: 0, hurt: 0, reload: 0, pitch: 0, recoil: 0, shot: 9, weapon: S.id, ...o }) : A.poseEnemy(rig, dt, { mode: 'idle', speed: 0, t: 0, dir: -1, dist: 9, flinch: 0, len: 1, ...o }, kind); };
  rig.phase = 0.1; rig.time = 3; for (let x = -(S.warm ?? 0.8); x < 0; x += dt) go(S.from ?? S.at(0, 0)); const z0 = R.position.z, x0 = R.position.x; R.position.x -= x0; R.position.z -= z0; for (const f of Object.values(rig.ft)) if (f.at) { f.at.x -= x0; f.at.z -= z0; }
  const n = Math.round(S.len / dt); let v = S.go ?? 0; for (let x = 0; x <= n; x++) { if (S.go) { R.position.z += v * dt; if (!S.still) v *= Math.exp(-dt * 6.5); } if (S.hop) R.position.y = Math.sin(x / n * Math.PI) * S.hop; go(S.at(x * dt, x / n)); R.updateMatrixWorld(true); each(x, n); }
}
