// The bodies of this story (tools/people/city.py) and how each of them moves and is put together.
// pose: whose motions it uses; body: the baked figure if it is not its own; fit(c): what the game changes on it while it plays.
import * as THREE from 'three';
const lit = (m, c, k) => { m.material = m.material.clone(); m.material.onBeforeCompile = () => {}; m.material.customProgramCacheKey = () => 'lit'; m.material.emissive = new THREE.Color(c); m.material.emissiveMap = m.material.map; m.material.emissiveIntensity = k; return m; };

export const BODY = {
  cleaner: { pose: 'player' }, jason: { pose: 'player' }, kane: { pose: 'player' }, mei: { pose: 'player' },
  kane2: { pose: 'brute' }, kane3: { pose: 'brute' }, nora: { pose: 'matron' }, sturgeon: { pose: 'fish' },
  reaper: { pose: 'brute', fit(c) { c.vest = c.layers.vest; } }, reaper2: { pose: 'brute', body: 'reaper', fit(c) { c.vest = c.layers.vest; } },
  /** Under the plate of growth sits the badge; the beam takes the one off the other. */
  reaper3: { pose: 'brute', fit(c) { c.shell = c.layers.shell; c.badge = lit(c.layers.badge, '#ffb050', 0.55); c.badge.visible = false; } },
};
export const bodyOf = (kind) => BODY[kind]?.body ?? kind, poseOf = (kind) => BODY[kind]?.pose;
export function dress(kind, c) { BODY[kind]?.fit?.(c); return c; }
