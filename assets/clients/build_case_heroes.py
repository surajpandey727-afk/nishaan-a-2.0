"""Case-hero images at Valuecent's 16:7 frame, without cropping the work.

The site shows every case hero at 16:7 (object-fit: cover). Sources that are a different shape are fitted
here first, so the browser never has to crop into them:

  CHUK      chuk-plate-illustration.webp (2:1, supplied) -> chuk-plate-hero.webp
            The flat yellow field is extended left and right by mirroring its own edge strips, so the plate
            keeps every pixel of air above and below it.
  Posh Gosh brand-book slides 1, 28, 29 (A4 landscape, 3508x2481) -> posh-gosh-work-{1,28,29}.jpg
            Exported whole at 2000px wide for the parallax carousel, which shows each slide at its own shape.
            Later set, numbered by their place in the carousel (Downloads/PoshGosh) -> posh-gosh-slide-{3,5,6,7,8}.webp

    python assets/clients/build_case_heroes.py [path/to/brand-book-slides-folder]
"""
import sys
from pathlib import Path
import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
SLIDES = Path(sys.argv[1]) if len(sys.argv) > 1 else Path.home() / 'Downloads'
RATIO = 16 / 7


def chuk():
    src = Image.open(HERE / 'chuk-plate-illustration.webp').convert('RGB')
    w, h = src.size
    W = round(h * RATIO); pad = (W - w) // 2
    a = np.asarray(src)
    left, right = a[:, :pad][:, ::-1], a[:, w - (W - w - pad):][:, ::-1]
    out = Image.fromarray(np.concatenate([left, a, right], axis=1))
    out.save(HERE / 'chuk-plate-hero.webp', 'WEBP', quality=95, method=6)
    print('chuk-plate-hero.webp', out.size)


def slide(n, W=2000):
    """A brand-book slide at its own A4 shape, for the Posh Gosh parallax carousel (no fill, no crop)."""
    src = Image.open(SLIDES / f'PoshGosh - Brand Book - Slide {n}.jpg').convert('RGB')
    out_im = src.resize((W, round(W * src.height / src.width)), Image.LANCZOS)
    out = HERE / f'posh-gosh-work-{n}.jpg'
    out_im.save(out, 'JPEG', quality=86, optimize=True, progressive=True)
    print(out.name, out_im.size)


def carousel(n, W=2000):
    """A supplied slide whose number is its place in the carousel, whole, at its own A4 shape."""
    src = Image.open(next((SLIDES / 'PoshGosh').glob(f'PoshGosh Brand Book - Slide {n}*.jpg')))
    assert src.mode == 'RGB', src.mode
    out = HERE / f'posh-gosh-slide-{n}.webp'
    src.resize((W, round(W * src.height / src.width)), Image.LANCZOS).save(out, 'WEBP', quality=72 if n == 3 else 86, method=6, use_sharp_yuv=True, icc_profile=src.info.get('icc_profile'))
    print(out.name, out.stat().st_size // 1024, 'KB', 'profile' if src.info.get('icc_profile') else 'no profile')


def pint():
    """Posh Gosh's outside picture (Downloads/PICK 2.png) at its full 1785x881, no crop or resize. Lossless WebP on a
    3-level grid, so no pixel moves by more than 1/255 and the file is half the size."""
    src = Image.open(SLIDES / 'PICK 2.png'); assert src.mode == 'RGB', src.mode
    a = np.asarray(src, int); b = np.clip(np.round(a / 3) * 3, 0, 255).astype(np.uint8)
    assert np.abs(b.astype(int) - a).max() <= 1
    out = HERE.parent / 'illustrations' / 'web' / 'case-posh-gosh-pint.webp'
    Image.fromarray(b).save(out, 'WEBP', lossless=True, quality=100, method=6)
    print(out.name, src.size, out.stat().st_size // 1024, 'KB')


if __name__ == '__main__':
    chuk()
    for n in (1, 28, 29):
        slide(n)
    for n in (3, 5, 6, 7, 8):
        carousel(n)
    pint()
