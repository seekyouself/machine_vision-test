// Stand-ins for figures and item pictures that are not finished yet. When the last one is in, drop this file and its two uses (enemies.js, art.js).
const MESH = { rider: 'brute', riot: 'cop' }, ICON = { clockKey: 'chiefKey', weightFish: 'crank', weightLamp: 'fuse', weightAnchor: 'valveWheel', liftKey: 'theatreKey', form: 'ribbon', signedForm: 'ribbon', vial: 'serum' };
export const meshOf = (kind) => MESH[kind] ?? kind;
export const standInArt = (art) => { for (const [id, as] of Object.entries(ICON)) art[id] ??= art[as]; };
