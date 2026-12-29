"""How We Can Help artwork (2026-12-29 set).

Masters: the supplied PNGs (6688-7728px wide). Their vector originals are kept in offers-src/2026-12-29/.
Output:  assets/illustrations/web/<name>-v2-{1920,3840,6688}.webp and <name>-v2-plate.webp

Colours, symbols and backgrounds are exactly as supplied: this only resizes and converts, no sharpening, cropping
or retouching. The plate is the flat background with the symbol's footprint (glow included) as its alpha; the site
uses it to hide the symbol while its grains rise into place (see _grainForm).

Run: python assets/illustrations/build_offers.py <folder with the PNGs>
"""
import sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageFilter

Image.MAX_IMAGE_PIXELS = None
OUT = Path(__file__).resolve().parent / "web"
FILES = {
    "growth-strategy": "Emblem-6688x3760.png",
    "brand-strategy": "Crosshair-7728x3387.png",
    "customer-market-research": "Customer & Market Research.png",
    "ai-strategy": "Mesh-6688x3760.png",
}


def build(name, src):
    im = Image.open(src).convert("RGB")
    bg = im.getpixel((im.width // 50, im.height // 50))
    for width in (1920, 3840, 6688):
        big = im if width == im.width else im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
        big.save(OUT / f"{name}-v2-{width}.webp", "WEBP", quality=92 if width < 6688 else 88, method=6, use_sharp_yuv=True)
    small = im.resize((1200, round(im.height * 1200 / im.width)), Image.LANCZOS)
    diff = np.abs(np.asarray(small).astype(int) - np.array(bg)).max(axis=2)
    foot = Image.fromarray(((diff > 1) * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(7))
    soft = np.maximum(np.asarray(foot.filter(ImageFilter.GaussianBlur(3))), np.asarray(foot))
    plate = Image.new("RGBA", small.size, bg + (255,)); plate.putalpha(Image.fromarray(soft))
    plate.save(OUT / f"{name}-v2-plate.webp", "WEBP", lossless=True, method=6, exact=True)
    print(name, "#%02X%02X%02X" % bg, im.size)


if __name__ == "__main__":
    folder = Path(sys.argv[1])
    for n, f in FILES.items():
        build(n, folder / f)
