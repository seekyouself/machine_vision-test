"""The close-up surface of every material, one strip of square tiles: python detail.py <folder with the scans> <out.webp>
Red = height, green = light and dark of the threads, blue = gloss against matt; all centred on one half. Order as in MAT of figure.py. Scans: Poly Haven, CC0."""
import sys, numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter as blur
N = 1024
def load(p, mode): return np.asarray(Image.open(p).convert(mode).resize((N, N), Image.LANCZOS)).astype(np.float64) / 255
def even(a, wide, gain): a = a - blur(a, wide, mode='wrap'); return np.clip(.5 + a / max(a.std(), 1e-6) * gain, 0, 1)
def scan(D, n):
    nor = load(f'{D}/{n}_nor_gl.jpg', 'RGB') * 2 - 1; gx, gy = -nor[..., 0], nor[..., 1]; u = np.fft.fftfreq(N)[None] * 2 * np.pi; v = np.fft.fftfreq(N)[:, None] * 2 * np.pi; q = u ** 2 + v ** 2; q[0, 0] = 1
    h = np.real(np.fft.ifft2((-1j * u * np.fft.fft2(gx) - 1j * v * np.fft.fft2(gy)) / q)); return np.stack([even(h, 24, .16), even(load(f'{D}/{n}_Diffuse.jpg', 'L'), 60, .15), even(load(f'{D}/{n}_Rough.jpg', 'L'), 60, .14)], -1)
def cells(k, seed, squash=1.0):
    from scipy.spatial import cKDTree
    r = np.random.default_rng(seed); p = r.random((k, 2)); P = np.concatenate([p + [i, j] for i in (-1, 0, 1) for j in (-1, 0, 1)]); y, x = np.mgrid[0:N, 0:N] / N; d, _ = cKDTree(P * [1, squash]).query(np.c_[x.ravel(), y.ravel() * squash], k=2, workers=-1); return d[:, 0].reshape(N, N), (d[:, 1] - d[:, 0]).reshape(N, N)
def skin():
    a, e = cells(5200, 1); b, f = cells(26000, 2); s = 1 / np.sqrt(5200); pore = np.exp(-(a / (s * .17)) ** 2); crease = np.exp(-(e / (s * .10)) ** 2); fine = np.exp(-(f / (s * .06)) ** 2); h = -pore * 1.0 - crease * .55 - fine * .30; n = blur(np.random.default_rng(3).standard_normal((N, N)), 14, mode='wrap'); return np.stack([even(h, 30, .15), np.clip(.5 + n / n.std() * .13 - pore * .16, 0, 1), np.clip(.5 + pore * .35 + crease * .12 - n / n.std() * .06, 0, 1)], -1)
def metal():
    r = np.random.default_rng(5); n = blur(r.standard_normal((N, N)), (.7, 40), mode='wrap'); m = blur(r.standard_normal((N, N)), 30, mode='wrap'); s = np.zeros((N, N))
    for _ in range(170): x, y, a, l = r.random() * N, r.random() * N, r.random() * 3.14, 30 + r.random() * 150; t = np.arange(0, l, .5); s[(y + np.sin(a) * t).astype(int) % N, (x + np.cos(a) * t).astype(int) % N] = 1
    s = blur(s, .7, mode='wrap'); return np.stack([even(n - 6 * s * n.std(), 30, .10), np.clip(.5 + m / m.std() * .07 + s * .4, 0, 1), np.clip(.5 + m / m.std() * .13 + n / n.std() * .06, 0, 1)], -1)
if __name__ == '__main__':
    D, out = sys.argv[1:3]; L = [np.full((N, N, 3), .5), skin(), scan(D, 'rough_linen'), scan(D, 'denim_fabric'), scan(D, 'cotton_jersey'), scan(D, 'poly_wool_herringbone'), scan(D, 'brown_leather'), metal()]
    A = (np.concatenate(L) * 255 + .5).astype(np.uint8); Image.fromarray(A).save(out, quality=84, method=6); Image.fromarray(np.concatenate([x[:400, :400] for x in L], 1).clip(0, 1).__mul__(255).astype(np.uint8)).save(out.replace('.webp', '_view.jpg'))
