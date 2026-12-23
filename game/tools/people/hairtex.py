"""Shared strand texture: four locks side by side, alpha cut. Fine strands, darker towards the root."""
import sys, numpy as np
from PIL import Image
r = np.random.default_rng(7); W, H, K = 512, 512, 4; L = np.zeros((H, W * K)); A = np.zeros_like(L); y = np.arange(H); t = y / H
for c in range(4):
    for i in range(230 if c < 3 else 110):
        x0 = r.normal(.5, .17); x1 = x0 + r.normal(0, .13); e = r.uniform(.55, 1.0) if c != 3 else r.uniform(.4, 1); x = (c + np.clip(x0 + (x1 - x0) * t ** 1.5 + .018 * np.sin(t * r.uniform(3, 11) + r.uniform(0, 6)), .03, .97)) * W / 4 * K; w = r.uniform(.5, 1.3) * K * .5; b = r.uniform(.30, 1.0) ** 1.2
        for d in range(-3, 4): a = np.clip(w * (1 - .8 * np.clip(t / e, 0, 1) ** 2.5) - abs(d) + .5, 0, 1) * (t < e); q = np.clip((x + d).astype(int), 0, W * K - 1); up = a > .3; L[y[up], q[up]] = b * (1 - .12 * abs(d)); A[y, q] = np.maximum(A[y, q], a)
A = A.reshape(H, W, K).mean(2); L = L.reshape(H, W, K).mean(2) / np.maximum(A, .25); A = np.clip(A * 1.55, 0, 1); L = np.clip(L, 0, 1) * (.55 + .45 * np.clip(t / .35, 0, 1))[:, None]; Image.fromarray((np.dstack([L] * 3 + [A]) * 255).astype(np.uint8)).save(sys.argv[1], quality=84, method=6)
