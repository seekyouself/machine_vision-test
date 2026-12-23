// Runs before the game: time, timers, animation frames and chance all come from here, so a film can be shot one frame at a time.
(() => {
  const real = { now: performance.now.bind(performance), set: window.setTimeout.bind(window), every: window.setInterval.bind(window) };
  let vt = 0, id = 1, frames = [], live = true, last = real.now(), seed = 7; const timers = new Map(), seen = new WeakMap();
  performance.now = () => vt; Date.now = () => 1.76e12 + vt;
  window.setTimeout = (f, ms = 0, ...a) => (timers.set(id, { at: vt + Math.max(0, +ms || 0), f, a }), id++);
  window.setInterval = (f, ms = 0, ...a) => (timers.set(id, { at: vt + Math.max(1, +ms || 0), f, a, every: Math.max(1, +ms || 0) }), id++);
  window.clearTimeout = window.clearInterval = (i) => timers.delete(i);
  window.requestAnimationFrame = (f) => (frames.push([id, f]), id++); window.cancelAnimationFrame = (i) => { frames = frames.filter(([k]) => k !== i); };
  const breathe = () => new Promise((r) => { const c = new MessageChannel(); c.port1.onmessage = () => r(); c.port2.postMessage(0); });
  const random = Math.random;
  const advance = async (ms) => {
    const end = vt + ms;
    for (;;) { let k = null, m = Infinity; for (const [i, t] of timers) if (t.at <= end && t.at < m) { m = t.at; k = i; } if (k === null) break; const t = timers.get(k); vt = Math.max(vt, t.at); if (t.every) t.at += t.every; else timers.delete(k); t.f(...t.a); await breathe(); }
    vt = end; const q = frames; frames = []; for (const [, f] of q) f(vt); await breathe(); await breathe();
  };
  const css = () => { for (const a of document.getAnimations()) { if (!seen.has(a)) { seen.set(a, vt); a.pause(); } const t = vt - seen.get(a), end = a.effect.getComputedTiming().endTime; if (t >= end) a.finish(); else a.currentTime = t; } };
  const pump = async () => { if (live) { const n = real.now(), d = Math.min(100, n - last); last = n; await advance(d); real.set(pump, 4); } }; real.set(pump, 4);
  window.film = {
    now: () => vt, breathe, real,
    freeze() { live = false; }, seed(n) { seed = n; Math.random = () => { seed = (seed + 0x6d2b79f5) | 0; let t = Math.imul(seed ^ (seed >>> 15), 1 | seed); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; },
    async frame(ms) { await advance(ms); css(); },
  };
})();
