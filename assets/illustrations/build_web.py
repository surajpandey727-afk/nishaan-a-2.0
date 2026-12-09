"""Build the web illustration set (assets/illustrations/web/*.jpg) from the PNG masters.

Run from the repo root:  python assets/illustrations/build_web.py
Needs Pillow + numpy. Every output is 1600x1000 on the brand ox-blood (#3E000C).

- case-chuk: one plate, rendered top-down and centred (replaces the five-plate study).
- case-valuecent: the wireframe globe recentred and scaled to sit like the glass, lines strengthened.
- case-posh-gosh: the pint glass with a curved (elliptical) base; the reflection follows the curve.
- offerings: a detail lift so lines and dot fields read at a glance, background left untouched.
"""
from pathlib import Path
import numpy as np
from PIL import Image, ImageFilter

ROOT = Path(__file__).resolve().parent
OUT = ROOT / 'web'
W, H = 1600, 1000
OX = np.array([62, 0, 12], float)


def load(name):
    return np.asarray(Image.open(ROOT / f'{name}.png').convert('RGB')).astype(float)


def save(arr, name, q=88):
    Image.fromarray(np.clip(arr, 0, 255).round().astype(np.uint8)).save(OUT / f'{name}.jpg', quality=q, optimize=True, progressive=True)


def blur(arr, r):
    # 8-bit blur is plenty for soft masks and low-frequency bases; masks (0..1) are scaled through 0..255
    if arr.ndim == 2:
        k = 255.0 if arr.max() <= 1.0 else 1.0
        im = Image.fromarray(np.clip(arr * k, 0, 255).astype(np.uint8), 'L').filter(ImageFilter.GaussianBlur(r))
        return np.asarray(im).astype(float) / k
    im = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), 'RGB').filter(ImageFilter.GaussianBlur(r))
    return np.asarray(im).astype(float)


def glow_bg(cx=800, cy=430, sigma=430, amp=(24, 26, 24)):
    """Ox-blood field with the soft overhead pool of light used in the Posh Gosh study."""
    yy, xx = np.mgrid[0:H, 0:W].astype(float)
    g = np.exp(-((xx - cx) ** 2 + (yy - cy) ** 2) / (2 * sigma ** 2))
    return OX + g[..., None] * np.array(amp, float)


def smoothstep(a, b, x):
    t = np.clip((x - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


# ---------------------------------------------------------------- CHUK: one plate
def chuk():
    ss = 2  # supersample
    cx, cy, R = 800 * ss, 486 * ss, 282 * ss
    h_, w_ = H * ss, W * ss
    yy, xx = np.mgrid[0:h_, 0:w_].astype(float)
    dx, dy = xx - cx, yy - cy
    r = np.hypot(dx, dy) / R

    # height profile (0 = well floor, 1 = rim top), in units of plate radius * 0.07
    well = 0.03 * (r / 0.6) ** 2
    slope = smoothstep(0.585, 0.735, r)
    rim = 1 - 0.12 * np.clip((r - 0.735) / 0.215, 0, 1)
    lip = 1 - smoothstep(0.95, 1.0, r) ** 1.6 * 0.75
    h = np.where(r < 0.585, well, np.where(r < 0.735, 0.03 + 0.97 * slope, rim)) * np.where(r > 0.95, lip, 1)
    h = h * R * 0.07
    gy, gx = np.gradient(h)
    n = np.stack([-gx, -gy, np.ones_like(h)], -1)
    n /= np.linalg.norm(n, axis=-1, keepdims=True)
    L = np.array([-0.42, -0.55, 1.0]); L /= np.linalg.norm(L)
    V = np.array([0, 0, 1.0]); Hh = (L + V) / np.linalg.norm(L + V)
    diff = np.clip(n @ L, 0, 1)
    spec = np.clip(n @ Hh, 0, 1) ** 70
    ao = 1 - 0.10 * np.exp(-((r - 0.6) / 0.025) ** 2)          # crease where the well meets the slope
    pool = 0.93 + 0.13 * np.clip(1 - np.hypot(dx + 0.28 * R, dy + 0.32 * R) / (1.7 * R), 0, 1)
    albedo = np.array([212, 186, 189], float)
    shade = (0.38 + 0.62 * diff / (L @ V)) * ao * pool
    plate = albedo * shade[..., None] * 0.86 + spec[..., None] * np.array([255, 240, 240]) * 0.22
    rng = np.random.default_rng(7)
    plate += rng.normal(0, 1.6, (h_, w_))[..., None]             # fine matte fibre, like moulded bagasse

    inside = smoothstep(1.0, 0.996, r)                          # anti-aliased edge (supersampled)
    img = Image.fromarray(np.clip(plate, 0, 255).astype(np.uint8)).resize((W, H), Image.LANCZOS)
    a = np.asarray(Image.fromarray((inside * 255).astype(np.uint8)).resize((W, H), Image.LANCZOS)).astype(float) / 255
    plate = np.asarray(img).astype(float)

    bg = glow_bg(cy=440)
    yy, xx = np.mgrid[0:H, 0:W].astype(float)
    disk = lambda ox, oy: (np.hypot(xx - 800 - ox, yy - 486 - oy) < 282).astype(float)
    soft = blur(disk(14, 22), 28) * 0.38 + blur(disk(3, 5), 6) * 0.22
    bg = bg * (1 - soft[..., None])
    out = bg * (1 - a[..., None]) + plate * a[..., None]
    save(out, 'case-chuk')


# ---------------------------------------------------------------- Valuecent: recentred globe
def valuecent():
    src = load('case-valuecent')
    # lines only: subtract the soft background (it carries a faint glow that would print as a box)
    light = np.clip(src - blur(src, 22) - 2, 0, None) * 1.15 + np.clip(src - OX - 26, 0, None) * 0.6
    lum = light.mean(-1)
    # thicken the 1px graticule a touch so it survives downscaling, keep arcs/nodes as they are
    thick = np.asarray(Image.fromarray(np.clip(lum, 0, 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(3))).astype(float)
    lum2 = np.maximum(lum, thick * 0.55)
    gain = np.clip(lum2 / np.maximum(lum, 1), 1, 4)
    light = light * gain[..., None] * 1.25
    s = 300 / 432                                     # globe radius 432 -> 300 (matches the glass/plate scale)
    big = Image.fromarray(np.clip(light, 0, 255).astype(np.uint8))
    nw, nh = round(W * s), round(H * s)
    small = np.asarray(big.resize((nw, nh), Image.LANCZOS)).astype(float)
    ox, oy = round(800 - 880 * s), round(500 - 560 * s)
    layer = np.zeros((H, W, 3))
    layer[oy:oy + nh, ox:ox + nw] = small[:H - oy, :W - ox] if oy >= 0 and ox >= 0 else small
    bg = glow_bg(cy=470)
    yy, xx = np.mgrid[0:H, 0:W].astype(float)
    d = np.hypot(xx - 800, yy - 500) / 300
    body = np.clip(1 - np.hypot(xx - 700, yy - 395) / 470, 0, 1) ** 1.7 * smoothstep(1.0, 0.985, d)
    bg = bg + body[..., None] * np.array([40, 30, 32])  # faint lit body so it reads as a sphere
    out = bg + layer * (1 - bg / 255)                    # screen blend
    save(out, 'case-valuecent')


# ---------------------------------------------------------------- Posh Gosh: curved base
def posh_gosh():
    src = load('case-posh-gosh')
    out = src.copy()
    cx, half, rim_y, dep = 800, 90, 769, 10           # base ellipse: front edge drops `dep` px at the centre
    y0, y_end = 600, 1000
    xs = np.arange(cx - half - 2, cx + half + 3)
    for x in xs:
        t = (x - cx) / half
        d = dep * np.sqrt(max(0.0, 1 - t * t))
        if d <= 0.05:
            continue
        ys = np.arange(y0, y_end)
        ramp = np.where(ys <= rim_y + 2, (ys - y0) / (rim_y + 2 - y0), np.clip(1 - (ys - 900) / 100, 0, 1))
        sy = ys - d * np.clip(ramp, 0, 1)
        i0 = np.floor(sy).astype(int); f = (sy - i0)[:, None]
        out[ys, x] = src[i0, x] * (1 - f) + src[np.minimum(i0 + 1, H - 1), x] * f
    # back edge of the base: a faint arc rising behind the front edge, so the foot reads as an ellipse
    for x in range(cx - half + 3, cx + half - 2):
        t = (x - cx) / half
        y = rim_y - 0.85 * dep * np.sqrt(max(0.0, 1 - t * t)) + 1
        i = int(np.floor(y)); f = y - i
        a = 0.22 * (1 - abs(t) ** 6)
        for yy_, w in ((i, 1 - f), (i + 1, f)):
            out[yy_, x] = out[yy_, x] * (1 - a * w) + np.array([214, 200, 202]) * a * w
    save(out, 'case-posh-gosh')


# ---------------------------------------------------------------- offerings: definition lift
def lift(name, k=1.9, floor=0.0, q=84):
    src = load(name)
    base = blur(src, 18)
    detail = np.clip(src - base - 5, 0, None)          # threshold: lift the drawing, not the background grain
    calm = blur(src, 1.2)                                  # and soften that grain a touch
    out = calm + detail * (k - 1) + floor
    save(out, name, q)


if __name__ == '__main__':
    OUT.mkdir(exist_ok=True)
    chuk(); valuecent(); posh_gosh()
    lift('growth-strategy', 2.1)
    lift('customer-market-research', 2.6)
    lift('brand-strategy', 1.5)
    lift('ai-data', 2.3)
    print('built', sorted(p.name for p in OUT.glob('*.jpg')))
