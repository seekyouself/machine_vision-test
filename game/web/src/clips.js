// Recorded motion (assets/clips.bin, written by tools/motion/retarget.py) and the reader that puts it on a rig.
import data from '../assets/clips.bin';
const S = 1 / 32767, buf = data.buffer.slice(data.byteOffset, data.byteOffset + data.byteLength), hl = new DataView(buf).getUint32(0, true), head = JSON.parse(new TextDecoder().decode(new Uint8Array(buf, 4, hl))), base = 4 + hl;
export const BONES = head.bones, FPS = head.fps, CLIPS = Object.fromEntries(head.clips.map((c) => [c.name, { ...c, q: new Int16Array(buf, base + c.at, c.n * BONES.length * 4), h: new Int16Array(buf, base + c.at + c.n * BONES.length * 8, c.n * 3) }]));
/** Reads joint i of a clip at time t (seconds; loops wrap, others hold their last frame) into q. */
export function joint(c, i, t, q) {
  const N = c.n - 1; let x = (c.loop ? ((t / c.T) % 1 + 1) % 1 : Math.min(1, Math.max(0, t / c.T))) * N; const a = Math.min(N - 1, x | 0), f = x - a, A = (a * BONES.length + i) * 4, B = A + BONES.length * 4, s = c.q; let d = 0; for (let k = 0; k < 4; k++) d += s[A + k] * s[B + k]; const g = d < 0 ? -f : f, e = 1 - f;
  return q.set((s[A] * e + s[B] * g) * S, (s[A + 1] * e + s[B + 1] * g) * S, (s[A + 2] * e + s[B + 2] * g) * S, (s[A + 3] * e + s[B + 3] * g) * S).normalize();
}
export function hips(c, t, v) { const N = c.n - 1, x = (c.loop ? ((t / c.T) % 1 + 1) % 1 : Math.min(1, Math.max(0, t / c.T))) * N, a = Math.min(N - 1, x | 0), f = x - a, k = (j) => (c.h[a * 3 + j] * (1 - f) + c.h[a * 3 + 3 + j] * f) / 8000; return v.set(k(0), k(1), k(2)); }
