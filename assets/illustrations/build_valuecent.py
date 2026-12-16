"""Valuecent globe: land-dot data for the live globe + the still image the site shows first.

Run from the repo root:  python assets/illustrations/build_valuecent.py [path/to/naturalearth.shp]
Needs Pillow, numpy, geopandas, shapely.

Writes
  assets/illustrations/web/case-valuecent.jpg        2400x1050 still on ox-blood (thumbnails, like the other cases)
  assets/illustrations/web/case-valuecent-hero.jpg   2400x1050 still on Nightfall blue (case hero, reduced motion)
  assets/illustrations/valuecent-globe.js       live globe; the LAND string between the markers is rewritten

Land outlines: Natural Earth 1:110m (public domain). By default read from the copy that ships with
pyogrio's test fixtures; pass another Natural Earth shapefile path to use that instead.

The still and the live globe share every constant below (GEOMETRY / PLACES in the JS file), so the
canvas can fade in over the still without a jump. Change one, change both.
"""
from pathlib import Path
import math
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

ROOT = Path(__file__).resolve().parent
W, H, S = 2400, 1050, 2
CX, CY, R = 1200, 540, 372
PHI0, LAM0 = 20.0, 22.0                # view latitude, starting centre longitude (degrees)
STEP = 1.25                            # land lattice spacing (degrees)
LAT_MAX, LAT_MIN = 83.0, -57.0         # Antarctica left out

INDIA = (21.0, 78.5)
OFFICES = [(51.51, -0.13), (52.37, 4.90), (40.71, -74.01), (25.20, 55.27)]   # UK, NL, US, UAE
STILL_WORLD = [(1.35, 103.82), (-33.87, 151.21), (-26.20, 28.05), (43.65, -79.38)]

STOPS = [(0.0, (0, 25, 60)), (0.6, (6, 48, 110)), (1.0, (16, 114, 255))]   # Nightfall #00193C -> #1072FF
# Blue is Valuecent's own colour and lives inside its case page; outside (home, listings) the globe
# sits on the site's ox-blood like the other case thumbnails.
NIGHTFALL = dict(file='case-valuecent-hero.jpg', field='stops', atm=(60, 150, 255), atm_a=0.45,
                 dark=(0, 20, 52), lit=(16, 114, 255), dots=(205, 225, 255), rim=(170, 210, 255, 140),
                 halo=(120, 180, 255), line=(240, 247, 255), node=(225, 238, 255))
OXBLOOD = dict(file='case-valuecent.jpg', field='pool', atm=(150, 52, 78), atm_a=0.4,
               dark=(34, 0, 7), lit=(132, 40, 60), dots=(246, 222, 224), rim=(232, 186, 194, 140),
               halo=(225, 150, 168), line=(247, 239, 236), node=(244, 228, 230))


def land_rows(shp):
    import geopandas as gpd
    from shapely.prepared import prep
    from shapely.geometry import Point
    g = gpd.read_file(shp)
    g = g[g.get('continent', '') != 'Antarctica'] if 'continent' in g else g
    land = prep(g.geometry.union_all() if hasattr(g.geometry, 'union_all') else g.unary_union)
    rows, pts = [], []
    lat = LAT_MAX
    while lat >= LAT_MIN - 1e-9:
        n = max(1, round(360 * math.cos(math.radians(lat)) / STEP))
        bits = [land.contains(Point(-180 + (j + 0.5) * 360 / n, lat)) for j in range(n)]
        runs, j = [], 0
        while j < n:
            if bits[j]:
                k = j
                while k < n and bits[k]:
                    k += 1
                runs.append(f'{np.base_repr(j, 36)}.{np.base_repr(k - j, 36)}'.lower())
                pts += [(lat, -180 + (m + 0.5) * 360 / n) for m in range(j, k)]
                j = k
            else:
                j += 1
        rows.append(','.join(runs))
        lat -= STEP
    return '|'.join(rows), pts


def vec(lat, lon, h=1.0):
    p, l = math.radians(lat), math.radians(lon)
    return np.array([math.cos(p) * math.sin(l), math.sin(p), math.cos(p) * math.cos(l)]) * h


def rot(v, lam0=LAM0):
    l0, p0 = math.radians(lam0), math.radians(PHI0)
    x, y, z = v
    x1 = x * math.cos(l0) - z * math.sin(l0)
    z1 = x * math.sin(l0) + z * math.cos(l0)
    y2 = y * math.cos(p0) - z1 * math.sin(p0)
    z2 = y * math.sin(p0) + z1 * math.cos(p0)
    return x1, y2, z2


def scr(x, y):
    return CX + R * x, CY - R * y


def arc(a, b, n=96):
    """Great circle a->b lifted off the surface; longer corridors fly higher."""
    va, vb = vec(*a), vec(*b)
    th = math.acos(max(-1, min(1, float(va @ vb))))
    k = 0.07 + 0.26 * th / math.pi
    out = []
    for i in range(n + 1):
        s = i / n
        v = (math.sin((1 - s) * th) * va + math.sin(s * th) * vb) / math.sin(th)
        out.append(v * (1 + k * math.sin(math.pi * s)))
    return out


def visible(x, y, z):
    return z > 0 or x * x + y * y > 1


class Layer:
    def __init__(self):
        self.im = Image.new('RGBA', (W * S, H * S), (0, 0, 0, 0))
        self.d = ImageDraw.Draw(self.im)

    def dot(self, x, y, r, col):
        self.d.ellipse([(x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S], fill=col)

    def ring(self, x, y, r, w, col):
        self.d.ellipse([(x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S], outline=col, width=max(1, round(w * S)))

    def poly(self, pts, w, col):
        if len(pts) > 1:
            self.d.line([(x * S, y * S) for x, y in pts], fill=col, width=max(1, round(w * S)), joint='curve')

    def small(self):
        return self.im.resize((W, H), Image.LANCZOS)


def still(pts, P):
    yy, xx = np.mgrid[0:H, 0:W].astype(float)
    if P['field'] == 'stops':
        t = yy / (H - 1)
        bg = np.zeros((H, W, 3))
        for (t0, c0), (t1, c1) in zip(STOPS, STOPS[1:]):
            m = (t >= t0) & (t <= t1)
            f = ((t - t0) / (t1 - t0))[m][:, None]
            bg[m] = np.array(c0) * (1 - f) + np.array(c1) * f
    else:                                   # the case-thumbnail field: ox-blood with a soft central pool
        g = np.exp(-((xx - CX) ** 2 + (yy - CY) ** 2) / (2 * 620 ** 2))
        bg = np.array([62, 0, 12], float) + g[..., None] * np.array([22, 15.8, 17.6])
    d = np.hypot(xx - CX, yy - CY) / R
    # atmosphere outside the rim
    atm = np.clip(1 - (d - 1) / 0.24, 0, 1) * (d >= 1)
    bg = bg + (np.array(P['atm']) - bg) * (atm ** 2 * P['atm_a'])[..., None]
    # globe body: deep navy, lit from upper left
    inside = np.clip((1 - d) * R, 0, 1)
    lit = np.clip(1 - np.hypot(xx - (CX - 0.35 * R), yy - (CY - 0.4 * R)) / (1.5 * R), 0, 1)
    body = np.array(P['dark']) * (1 - lit[..., None]) + np.array(P['lit']) * lit[..., None]
    a_body = 0.86 - 0.5 * lit
    a_body = np.clip(a_body + lit * 0.32, 0, 1)
    bg = bg * (1 - (inside * a_body)[..., None]) + body * (inside * a_body)[..., None]
    base = Image.fromarray(np.clip(bg, 0, 255).astype(np.uint8)).convert('RGBA')

    L = Layer()
    for lat, lon in pts:
        x, y, z = rot(vec(lat, lon))
        X, Y = scr(x, y)
        if z > 0:
            L.dot(X, Y, 1.9, P['dots'] + (int(255 * (0.3 + 0.62 * z)),))
        else:
            L.dot(X, Y, 1.5, P['dots'] + (18,))
    L.ring(CX, CY, R, 1.6, P['rim'])

    G = Layer()                                                  # lines that glow
    def draw_arc(a, b, w, alpha):
        seg = []
        for v in arc(a, b):
            x, y, z = rot(v)
            if visible(x, y, z):
                seg.append(scr(x, y))
            else:
                G.poly(seg, w, P['line'] + (alpha,)); seg = []
        G.poly(seg, w, P['line'] + (alpha,))
    for b in STILL_WORLD:
        draw_arc(INDIA, b, 1.4, 105)
    for b in OFFICES:
        draw_arc(INDIA, b, 2.3, 235)
    for lat, lon in OFFICES:
        x, y, z = rot(vec(lat, lon))
        if z > 0:
            X, Y = scr(x, y); G.dot(X, Y, 5.5, (255, 255, 255, 255)); G.ring(X, Y, 13, 1.4, (255, 255, 255, 120))
    for lat, lon in STILL_WORLD:
        x, y, z = rot(vec(lat, lon))
        if z > 0:
            X, Y = scr(x, y); G.dot(X, Y, 3.5, P['node'] + (190,))
    x, y, z = rot(vec(*INDIA)); IX, IY = scr(x, y)
    G.dot(IX, IY, 9.5, (255, 255, 255, 255)); G.ring(IX, IY, 23, 1.8, (255, 255, 255, 160))

    g = G.small()
    glow = g.filter(ImageFilter.GaussianBlur(6))
    halo = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    hd = np.zeros((H, W, 4)); hr = np.exp(-((xx - IX) ** 2 + (yy - IY) ** 2) / (2 * 46 ** 2))
    hd[..., 0], hd[..., 1], hd[..., 2] = P['halo']; hd[..., 3] = hr * 140
    halo = Image.fromarray(hd.astype(np.uint8), 'RGBA')
    out = Image.alpha_composite(base, halo)
    out = Image.alpha_composite(out, L.small())
    out = Image.alpha_composite(out, glow)
    out = Image.alpha_composite(out, g).convert('RGB')
    arr = np.asarray(out).astype(float) + np.random.default_rng(3).normal(0, 1.0, (H, W))[..., None]
    Image.fromarray(np.clip(arr, 0, 255).round().astype(np.uint8)).save(
        ROOT / 'web' / P['file'], quality=88, optimize=True, progressive=True)


if __name__ == '__main__':
    default = next(Path(sys.prefix).glob('**/pyogrio/tests/fixtures/naturalearth_lowres/naturalearth_lowres.shp'), None)
    if default is None:
        import pyogrio
        default = Path(pyogrio.__file__).parent / 'tests/fixtures/naturalearth_lowres/naturalearth_lowres.shp'
    shp = sys.argv[1] if len(sys.argv) > 1 else str(default)
    rle, pts = land_rows(shp)
    js = ROOT / 'valuecent-globe.js'
    src = js.read_text(encoding='utf-8')
    a, b = src.index('/*LAND*/') + len('/*LAND*/'), src.index('/*END LAND*/')
    js.write_text(src[:a] + "'" + rle + "'" + src[b:], encoding='utf-8')
    still(pts, NIGHTFALL)
    still(pts, OXBLOOD)
    print(len(pts), 'land dots;', len(rle) // 1024, 'KB of land data')
