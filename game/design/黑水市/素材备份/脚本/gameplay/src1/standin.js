// Stand-ins for figures and item pictures that are not finished yet. When the last one is in, drop this file and its three uses (rooms.js, art.js, main.js).
const KIND = { rider: 'brute', riot: 'cop', knocker: 'tyrant' }, ICON = { clockKey: 'chiefKey', weightFish: 'crank', weightLamp: 'fuse', weightAnchor: 'valveWheel', liftKey: 'theatreKey', form: 'ribbon', signedForm: 'ribbon', vial: 'serum' };
/** Rooms ask for a kind; whatever the enemy table does not know yet becomes its nearest relative. */
export const standInKinds = (rooms, enemies) => { for (const r of Object.values(rooms)) for (const e of r.enemies ?? []) if (!enemies[e.kind]) e.kind = KIND[e.kind] ?? 'shambler'; };
export const standInArt = (art) => { for (const [id, as] of Object.entries(ICON)) art[id] ??= art[as]; };
