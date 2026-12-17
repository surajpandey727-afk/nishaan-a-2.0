"""Background plates for the grain-forming images.

For each picture that "forms" on the site (case heroes, How We Can Help art) this writes <image>-plate.webp:
the picture's background with the object (symbol, plate, globe) painted out, and an alpha channel that is
the object's footprint. At run time the plate sits over the real image and hides only the object; grains in
the object's own colours fly in, and each cell they land on lifts the plate there, so the real object shows
through underneath. The background is the real image throughout and never changes.

Run:  python build_plates.py            (all)
      python build_plates.py chuk       (any names below)
"""
import sys
from pathlib import Path
import numpy as np
import cv2
from scipy import ndimage

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
JOBS = {
    # name: (source image, plate out, difference threshold, extra halo as share of width[, mode])
    # mode "rows": the background is a top-to-bottom gradient, so it is rebuilt row by row from the pixels
    # either side of the object; "down" also counts everything below the object's top edge as object.
    "growth-strategy": ("assets/illustrations/web/growth-strategy-1920.webp", "assets/illustrations/web/growth-strategy-plate.webp", 16, 0.022),
    "brand-strategy": ("assets/illustrations/web/brand-strategy-1920.webp", "assets/illustrations/web/brand-strategy-plate.webp", 14, 0.022),
    "customer-market-research": ("assets/illustrations/web/customer-market-research-1920.webp", "assets/illustrations/web/customer-market-research-plate.webp", 16, 0.022),
    "ai-strategy": ("assets/illustrations/web/ai-strategy-1920.webp", "assets/illustrations/web/ai-strategy-plate.webp", 30, 0.012, "down"),
    "chuk": ("assets/clients/chuk-plate-hero.webp", "assets/clients/chuk-plate-hero-plate.webp", 26, 0.012),
    "valuecent": ("assets/illustrations/web/case-valuecent-hero.webp", "assets/illustrations/web/case-valuecent-hero-plate.webp", 20, 0.03, "rows"),
}
CALC_W = 480      # mask is found at this width
PLATE_W = 1200    # plate is written at this width (it is soft background, so this is plenty)


def lowpass(a, cols=14):
    h, w = a.shape[:2]
    small = cv2.resize(a, (cols, max(2, round(cols * h / w))), interpolation=cv2.INTER_AREA)
    return cv2.resize(small, (w, h), interpolation=cv2.INTER_CUBIC)


def build(name):
    src, out, thr, halo, *mode = JOBS[name]
    mode = mode[0] if mode else ""
    full = cv2.cvtColor(cv2.imread(str(ROOT / src), cv2.IMREAD_COLOR), cv2.COLOR_BGR2RGB)
    H, W = full.shape[:2]
    h = round(H * CALC_W / W)
    img = cv2.resize(full, (CALC_W, h), interpolation=cv2.INTER_AREA).astype(np.float32)
    smooth = cv2.GaussianBlur(img, (0, 0), 1.6)            # ignore the paper grain
    mask = np.zeros((h, CALC_W), bool)
    for _ in range(6):                                     # background model that ignores the object
        filled = smooth.copy()
        if mask.any():
            filled[mask] = cv2.inpaint(smooth.clip(0, 255).astype(np.uint8), mask.astype(np.uint8) * 255, 5, cv2.INPAINT_TELEA).astype(np.float32)[mask]
        bg = lowpass(filled)
        diff = np.linalg.norm(smooth - bg, axis=2)
        mask = diff > thr
    mask = ndimage.binary_opening(mask, iterations=1)
    mask = ndimage.binary_closing(mask, iterations=4)
    mask = ndimage.binary_fill_holes(mask)
    lab, n = ndimage.label(mask)
    if n:
        sizes = ndimage.sum(mask, lab, range(1, n + 1))
        keep = np.isin(lab, 1 + np.nonzero(sizes >= max(30, sizes.max() * 0.002))[0])
        mask = keep
    mask = ndimage.binary_dilation(mask, iterations=max(2, round(CALC_W * halo)))
    if mode == "down":
        top = np.where(mask.any(axis=0), mask.argmax(axis=0), h)
        top = ndimage.minimum_filter1d(top, 15)
        mask = np.arange(h)[:, None] >= top[None, :]
    # plate colour: the background painted in under the object, with the picture's own grain added back
    if mode in ("rows", "down"):
        rows = np.zeros((h, 3), np.float32); ok = np.zeros(h, bool)
        for y in range(h):
            keep = ~mask[y]
            if keep.sum() >= CALC_W * 0.05:
                rows[y] = np.median(smooth[y, keep], axis=0); ok[y] = True
        idx = np.where(ok)[0]
        for c in range(3):
            rows[:, c] = np.interp(np.arange(h), idx, rows[idx, c])
        rows = ndimage.gaussian_filter1d(rows, 3, axis=0)
        base = np.repeat(rows[:, None, :], CALC_W, axis=1)
        base = np.where(mask[..., None], base, img)
        base = cv2.GaussianBlur(base, (0, 0), 1.2)
    else:
        base = cv2.inpaint(img.clip(0, 255).astype(np.uint8), mask.astype(np.uint8) * 255, 9, cv2.INPAINT_TELEA).astype(np.float32)
    ph = round(H * PLATE_W / W)
    plate = cv2.resize(base, (PLATE_W, ph), interpolation=cv2.INTER_CUBIC)
    ref = cv2.resize(full, (PLATE_W, ph), interpolation=cv2.INTER_AREA).astype(np.float32)
    m_big = cv2.resize(mask.astype(np.uint8), (PLATE_W, ph), interpolation=cv2.INTER_NEAREST).astype(bool)
    grain = ref - cv2.GaussianBlur(ref, (0, 0), 2.0)
    sd = grain[~m_big].std(axis=0) if (~m_big).any() else np.zeros(3)
    rng = np.random.default_rng(7)
    plate = plate + rng.normal(0, 1, plate.shape[:2])[..., None] * sd[None, None, :]
    alpha = cv2.GaussianBlur(m_big.astype(np.float32), (0, 0), PLATE_W * 0.004) * 255
    alpha[m_big] = 255                                     # solid over the object, feathered only outside it
    rgba = np.dstack([plate.clip(0, 255), alpha.clip(0, 255)]).astype(np.uint8)
    cv2.imwrite(str(ROOT / out), cv2.cvtColor(rgba, cv2.COLOR_RGBA2BGRA), [cv2.IMWRITE_WEBP_QUALITY, 82])
    return ref, rgba


if __name__ == "__main__":
    names = sys.argv[1:] or list(JOBS)
    for nm in names:
        build(nm)
        print("plate", nm)
