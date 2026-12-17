"""How We Can Help artwork (2026-12-17 set).

Masters: assets/illustrations/offers-src/ (the supplied images, untouched).
Output:  assets/illustrations/web/<name>-{1920,3840,7680}.webp

Enhance only: colours, symbols and backgrounds are kept exactly as supplied. Each master is cleaned of JPEG
blocking, enlarged (Lanczos) to 8K plus two smaller steps for srcset, and lightly sharpened so edges stay crisp
when the page is zoomed. No recolouring, cropping or retouching.

Run: python assets/illustrations/build_offers.py
"""
from pathlib import Path
from PIL import Image, ImageFilter

HERE = Path(__file__).resolve().parent
SRC = HERE / "offers-src"
OUT = HERE / "web"
NAMES = ["growth-strategy", "brand-strategy", "customer-market-research", "ai-strategy"]


def enhance(name):
    src = next(SRC.glob(f"{name}.*"))  # .jpg or .webp, as supplied
    im = Image.open(src).convert("RGB")
    im = im.filter(ImageFilter.GaussianBlur(0.6))  # soften compression blocking before enlarging
    for width in (1920, 3840, 7680):
        h = round(im.height * width / im.width)
        big = im.resize((width, h), Image.LANCZOS)
        big = big.filter(ImageFilter.UnsharpMask(radius=max(1.2, width / 2400), percent=70, threshold=2))
        big.save(OUT / f"{name}-{width}.webp", "WEBP", quality=90 if width < 7680 else 86, method=6)


if __name__ == "__main__":
    import sys
    for n in (sys.argv[1:] or NAMES):
        enhance(n)
    print("done")
