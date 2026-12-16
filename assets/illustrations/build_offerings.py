"""Draw the four How We Can Help illustrations (assets/illustrations/web/<slug>.jpg).

Run from the repo root:  python assets/illustrations/build_offerings.py
Needs Pillow + numpy.

One file per offering serves both places it appears:
  - the How We Can Help listing crops it to 4:3 (object-fit: cover, centred);
  - the offering page shows it at 16:7 (4:3 at the 240px minimum height on phones).
So every canvas is 2400x1050 (16:7) and the subject sits inside the centred 1400x1050 (4:3)
safe zone; the outer bands carry only background texture. Rendered at 2x and downsampled.

Style follows the earlier set: ox-blood field (#3E000C) with a soft central pool of light,
ivory linework with a faint glow, small node dots.
"""
from pathlib import Path
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

ROOT = Path(__file__).resolve().parent
OUT = ROOT / 'web'
W, H = 2400, 1050
S = 2                                   # supersample
OX = np.array([62, 0, 12], float)
IVORY = np.array([247, 239, 236], float)


class Ink:
    """Anti-aliased ivory linework at fixed opacities (bucketed), combined with max()."""
    def __init__(self):
        self.layers = {}

    def _d(self, a):
        a = max(0.02, min(1.0, round(a * 40) / 40))
        if a not in self.layers:
            self.layers[a] = Image.new('L', (W * S, H * S), 0)
        return ImageDraw.Draw(self.layers[a])

    def line(self, pts, w, a):
        self._d(a).line([(x * S, y * S) for x, y in pts], fill=255, width=max(1, round(w * S)), joint='curve')

    def dot(self, x, y, r, a):
        self._d(a).ellipse([(x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S], fill=255)

    def ring(self, x, y, r, w, a):
        self._d(a).ellipse([(x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S], outline=255, width=max(1, round(w * S)))

    def alpha(self):
        acc = np.zeros((H * S, W * S), np.float32)
        for a, im in self.layers.items():
            np.maximum(acc, np.asarray(im, np.float32) * (a / 255.0), out=acc)
        small = Image.fromarray((acc * 255).astype(np.uint8)).resize((W, H), Image.LANCZOS)
        return np.asarray(small).astype(float) / 255.0


def background(cx=1200, cy=500, sigma=620, amp=22):
    yy, xx = np.mgrid[0:H, 0:W].astype(float)
    g = np.exp(-((xx - cx) ** 2 + (yy - cy) ** 2) / (2 * sigma ** 2))
    return OX + g[..., None] * np.array([amp, amp * 0.72, amp * 0.8])


def glow(a, r=7, k=0.45):
    im = Image.fromarray(np.clip(a * 255, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r))
    return np.asarray(im).astype(float) / 255.0 * k


def finish(bg, a, name, extra=None, q=86):
    a = np.clip(a + glow(a), 0, 1)
    out = bg + (IVORY - bg) * a[..., None]
    if extra is not None:
        out = out + extra
    rng = np.random.default_rng(3)
    out = out + rng.normal(0, 1.1, (H, W))[..., None]          # fine grain, avoids banding
    Image.fromarray(np.clip(out, 0, 255).round().astype(np.uint8)).save(OUT / f'{name}.jpg', quality=q, optimize=True, progressive=True)


def bez(p0, p1, p2, p3=None, n=90):
    t = np.linspace(0, 1, n)[:, None]
    p0, p1, p2 = map(np.array, (p0, p1, p2))
    if p3 is None:
        pts = (1 - t) ** 2 * p0 + 2 * (1 - t) * t * p1 + t ** 2 * p2
    else:
        p3 = np.array(p3)
        pts = (1 - t) ** 3 * p0 + 3 * (1 - t) ** 2 * t * p1 + 3 * (1 - t) * t ** 2 * p2 + t ** 3 * p3
    return [tuple(p) for p in pts]


# ---------------------------------------------------------------- A. Growth Strategy
def growth():
    """One origin; every trunk leaves it, every spray leaves a hub on a trunk. No other lines."""
    rng = np.random.default_rng(11)
    ink = Ink()
    O = (700, 860)
    hubs = [(905, 640), (1010, 420), (1150, 600), (1215, 300), (1390, 470), (1480, 215), (1625, 380)]
    for hx, hy in hubs:
        # trunk: gentle upward bow from the origin to the hub
        mx, my = (O[0] + hx) / 2, (O[1] + hy) / 2
        nx, ny = -(hy - O[1]), (hx - O[0])
        L = math.hypot(nx, ny)
        c = (mx + nx / L * 60, my + ny / L * 60 - 30)
        ink.line(bez(O, c, (hx, hy)), 2.2, 0.82)
        # spray: fine stems fanning on up and to the right, each ending in a seed
        base = math.atan2(hy - O[1], hx - O[0])
        for k in range(rng.integers(7, 11)):
            ang = base + rng.uniform(-0.95, 0.6)
            ln = rng.uniform(80, 190)
            ex, ey = hx + math.cos(ang) * ln, hy + math.sin(ang) * ln
            bend = rng.uniform(-0.35, 0.35)
            cx = hx + math.cos(ang + bend) * ln * 0.55
            cy = hy + math.sin(ang + bend) * ln * 0.55
            a = rng.uniform(0.45, 0.75)
            ink.line(bez((hx, hy), (cx, cy), (ex, ey), n=40), 1.3, a)
            ink.dot(ex, ey, rng.uniform(2.6, 4.6), min(1, a + 0.25))
        ink.dot(hx, hy, 7.5, 1.0)
    ink.ring(*O, 22, 1.6, 0.55)
    ink.dot(*O, 11, 1.0)
    finish(background(1150, 540), ink.alpha(), 'growth-strategy')


# ---------------------------------------------------------------- B. Customer & Market Research
def research():
    """A population resolving into four segments with density contours. No grid, no axes,
    and no bottom-left -> top-right connector."""
    rng = np.random.default_rng(5)
    ink = Ink()
    # faint ambient population across the whole canvas
    for _ in range(900):
        ink.dot(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(0.8, 1.5), rng.uniform(0.08, 0.22))
    clusters = [  # centre, base radii, tilt, count
        ((1150, 575), (178, 96), -0.10, 1500),
        ((835, 315), (118, 74), -0.12, 820),
        ((1560, 300), (114, 72), 0.08, 820),
        ((1555, 790), (126, 70), -0.06, 860),
    ]

    def ell(c, r, tilt, s):
        t = np.linspace(0, 2 * math.pi, 240)
        x, y = r[0] * s * np.cos(t), r[1] * s * np.sin(t)
        ct, st = math.cos(tilt), math.sin(tilt)
        return [(c[0] + x[i] * ct - y[i] * st, c[1] + x[i] * st + y[i] * ct) for i in range(len(t))]

    def edge(c, r, tilt, toward, s=1.0):
        ang = math.atan2(toward[1] - c[1], toward[0] - c[0]) - tilt
        x, y = r[0] * s * math.cos(ang), r[1] * s * math.sin(ang)
        ct, st = math.cos(tilt), math.sin(tilt)
        return (c[0] + x * ct - y * st, c[1] + x * st + y * ct)

    # connectors between segments (inner-contour edge to edge), kept faint
    for i, j in ((1, 0), (0, 3), (2, 3)):
        a, b = clusters[i], clusters[j]
        ink.line([edge(a[0], a[1], a[2], b[0]), edge(b[0], b[1], b[2], a[0])], 1.1, 0.28)
    for c, r, tilt, n in clusters:
        for s, a, w in ((2.1, 0.22, 1.1), (1.55, 0.34, 1.2), (1.0, 0.62, 1.5)):
            ink.line(ell(c, r, tilt, s), w, a)
        g = rng.normal(0, 1, (n, 2)) * np.array([r[0] * 0.62, r[1] * 0.62])
        ct, st = math.cos(tilt), math.sin(tilt)
        for gx, gy in g:
            d = math.hypot(gx / r[0], gy / r[1])
            ink.dot(c[0] + gx * ct - gy * st, c[1] + gx * st + gy * ct, rng.uniform(1.1, 2.3), float(np.clip(1.05 - d * 0.42, 0.25, 1)))
    finish(background(1150, 540), ink.alpha(), 'customer-market-research')


# ---------------------------------------------------------------- C. Brand Strategy
def brand():
    """Three equal circles about one centre; the dot sits on that centre, the point all three share."""
    C = np.array([1200.0, 515.0])
    d, R = 150.0, 262.0
    centres = [C + d * np.array([math.cos(math.radians(a)), math.sin(math.radians(a))]) for a in (-150, -30, 90)]
    # translucent fills, additive so the overlaps step up in brightness
    yy, xx = np.mgrid[0:H, 0:W].astype(float)
    fill = np.zeros((H, W))
    for cx, cy in centres:
        r = np.hypot(xx - cx, yy - cy) / R
        inside = np.clip((1 - r) * R / 1.2, 0, 1)            # ~1px anti-aliased edge
        # lit toward the shared centre, darker toward the rim
        toward = np.clip(1 - np.hypot(xx - C[0], yy - C[1]) / (R * 1.35), 0, 1)
        fill += inside * (0.07 + 0.09 * toward)
    ink = Ink()
    for cx, cy in centres:
        ink.ring(cx, cy, R, 2.0, 0.62)
    ink.ring(*C, 30, 1.8, 0.85)
    ink.dot(*C, 13, 1.0)
    bg = background(1200, 515, 560, 20)
    bg = bg + (IVORY - bg) * np.clip(fill, 0, 1)[..., None]
    # soft bloom behind the centre dot
    bloom = np.exp(-((xx - C[0]) ** 2 + (yy - C[1]) ** 2) / (2 * 70 ** 2)) * 0.22
    bg = bg + (IVORY - bg) * bloom[..., None]
    finish(bg, ink.alpha(), 'brand-strategy')


# ---------------------------------------------------------------- D. AI & Data
def ai_data():
    """Server racks standing on data lanes. The lanes run in parallel into the floor and converge
    on one point deep in the field; every rack sits on a lane and is linked to its neighbours."""
    rng = np.random.default_rng(21)
    ink = Ink()
    V = (1200.0, 360.0)                                   # point of convergence (vanishing point)
    F, SX = 820.0, 250.0                                  # floor scale (camera height * focal), lateral scale
    cols = list(range(-4, 5))
    rows = [1.5, 1.95, 2.6, 3.5, 4.8]
    proj = lambda X, z, h=0.0: (V[0] + X * SX / z, V[1] + (F - h * F) / z)
    depth_a = lambda z: float(np.clip(1.08 - (z - 1.5) * 0.17, 0.3, 1))

    # data lanes: parallel in the world, so in the picture they all run into V
    for X in cols:
        x0, y0 = proj(X, 1.12)
        ink.line([(x0, y0), V], 1.5 if X else 1.8, 0.42 if X else 0.55)
        for t in rng.uniform(0.12, 0.9, 3):                  # packets travelling in
            ink.dot(x0 + (V[0] - x0) * t, y0 + (V[1] - y0) * t, 3.2 * (1 - t) + 1.2, 0.9)
    # cross-lane ties under each row of racks
    for z in rows:
        a = depth_a(z)
        ink.line([proj(cols[0], z), proj(cols[-1], z)], max(0.9, 2.0 / z), a * 0.32)

    tops = {}
    for zi, z in enumerate(rows):
        for X in cols:
            if zi and rng.random() < 0.16:
                continue
            h = rng.uniform(0.2, 0.46)
            (bx, by), (tx, ty) = proj(X, z), proj(X, z, h)
            a = depth_a(z)
            w = max(1.3, 3.6 / z)
            ink.line([(bx, by), (tx, ty)], w, a * 0.95)       # rack
            units = 3 + int(h * 8)
            half = max(3.0, 13.0 / z)
            for u in range(1, units):                         # rack units
                y = by + (ty - by) * u / units
                ink.line([(bx - half, y), (bx + half, y)], max(0.9, 1.8 / z), a * 0.55)
            ink.line([(tx - half, ty), (tx + half, ty)], max(1.0, 2.4 / z), a)
            ink.dot(tx, ty, max(1.6, 5.0 / z), a)
            tops[(zi, X)] = ((tx, ty), a)

    # interconnects: rack tops to the next rack across, and to the rack behind on the same lane
    def nxt(zi, X, dz, dx):
        for step in range(1, 4):
            k = (zi + dz * step, X) if dz else (zi, X + dx * step)
            if k in tops:
                return k
        return None
    for (zi, X), (p, a) in tops.items():
        for dz, dx in ((0, 1), (1, 0)):
            k = nxt(zi, X, dz, dx)
            if k:
                q, b = tops[k]
                ink.line([p, q], max(0.9, 2.0 / rows[zi]), min(a, b) * 0.55)

    ink.ring(*V, 24, 1.6, 0.65)
    ink.dot(*V, 10, 1.0)
    bg = background(1200, 380, 560, 26)
    yy, xx = np.mgrid[0:H, 0:W].astype(float)
    halo = np.exp(-((xx - V[0]) ** 2 + (yy - V[1]) ** 2) / (2 * 85 ** 2)) * 0.2
    bg = bg + (IVORY - bg) * halo[..., None]
    finish(bg, ink.alpha(), 'ai-data')


if __name__ == '__main__':
    OUT.mkdir(exist_ok=True)
    growth(); research(); brand(); ai_data()
    for n in ('growth-strategy', 'customer-market-research', 'brand-strategy', 'ai-data'):
        p = OUT / f'{n}.jpg'
        print(n, Image.open(p).size, p.stat().st_size // 1024, 'KB')
