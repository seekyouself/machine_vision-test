// Keyboard, mouse and gamepad mapped to named actions. Menus take presses before the game does.
const KEYS = {
  KeyW: 'up', ArrowUp: 'up', KeyS: 'down', ArrowDown: 'down', KeyA: 'left', ArrowLeft: 'left', KeyD: 'right', ArrowRight: 'right',
  ShiftLeft: 'run', ShiftRight: 'run', KeyK: 'aim', Space: 'aim', KeyJ: 'act', Enter: 'act', KeyE: 'act', KeyQ: 'quick', KeyR: 'reload', KeyF: 'flash',
  Tab: 'inv', KeyI: 'inv', KeyM: 'map', KeyH: 'lead', Escape: 'pause', Backspace: 'back', F1: 'debug',
};
const PAD = { 0: 'act', 1: 'back', 2: 'run', 3: 'inv', 4: 'quick', 5: 'reload', 6: 'run', 7: 'aim', 8: 'map', 9: 'pause', 10: 'lead', 11: 'flash', 12: 'up', 13: 'down', 14: 'left', 15: 'right' };

export class Input {
  constructor(el) {
    this.down = new Map(); this.queue = new Set(); this.modal = null; this.pad = {}; this.onFirst = null;
    const press = (src, a) => { this.first(); if (!this.down.has(src)) { this.down.set(src, a); this.fire(a); } };
    addEventListener('keydown', (e) => { const a = KEYS[e.code]; if (!a) return; e.preventDefault(); e.repeat ? this.modal && ['up', 'down', 'left', 'right'].includes(a) && this.modal(a) : press(e.code, a); });
    addEventListener('keyup', (e) => this.down.delete(e.code));
    addEventListener('blur', () => this.down.clear());
    el.addEventListener('mousedown', (e) => { e.preventDefault(); press('m' + e.button, e.button === 2 ? 'aim' : 'act'); });
    addEventListener('mouseup', (e) => this.down.delete('m' + e.button));
    addEventListener('contextmenu', (e) => e.preventDefault());
  }
  first() { this.onFirst?.(); this.onFirst = null; }
  fire(a) { if (this.modal) this.modal(a); else this.queue.add(a); }
  held(a) { for (const v of this.down.values()) if (v === a) return true; return false; }
  pressed(a) { return this.queue.has(a); }
  poll() {
    const p = navigator.getGamepads?.()[0];
    if (!p) return;
    const on = new Set(Object.entries(PAD).filter(([i]) => p.buttons[i]?.pressed).map(([, a]) => a));
    if (p.axes[1] < -0.45) on.add('up'); if (p.axes[1] > 0.45) on.add('down'); if (p.axes[0] < -0.45) on.add('left'); if (p.axes[0] > 0.45) on.add('right');
    for (const a of on) if (!this.down.has('p' + a)) { this.first(); this.down.set('p' + a, a); this.fire(a); }
    for (const k of [...this.down.keys()]) if (k[0] === 'p' && !on.has(k.slice(1))) this.down.delete(k);
  }
  flush() { this.queue.clear(); }
}
