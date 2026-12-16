"""Case-hero images at Valuecent's 16:7 frame, without cropping the work.

The site shows every case hero at 16:7 (object-fit: cover). Sources that are a different shape are fitted
here first, so the browser never has to crop into them:

  CHUK      chuk-plate-illustration.webp (2:1, supplied) -> chuk-plate-hero.webp
            The flat yellow field is extended left and right by mirroring its own edge strips, so the plate
            keeps every pixel of air above and below it.
  Posh Gosh brand-book slides 1, 28, 29 (A4 landscape, 3508x2481) -> posh-gosh-slide-{1,28,29}.jpg
            Each slide is shown whole at full height; the sides are filled with the same slide, enlarged,
            heavily blurred and slightly dimmed, so the frame reads as one image.

    python assets/clients/build_case_heroes.py [path/to/brand-book-slides-folder]
"""
import sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageFilter, ImageEnhance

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


def slide(n, W=2400):
    H = round(W / RATIO)
    src = Image.open(SLIDES / f'PoshGosh - Brand Book - Slide {n}.jpg').convert('RGB')
    # backdrop: the slide scaled to cover, blurred well past recognition, a touch darker
    k = max(W / src.width, H / src.height)
    bg = src.resize((round(src.width * k), round(src.height * k)), Image.LANCZOS)
    bg = bg.crop(((bg.width - W) // 2, (bg.height - H) // 2, (bg.width - W) // 2 + W, (bg.height - H) // 2 + H))
    bg = bg.resize((W // 8, H // 8), Image.LANCZOS).filter(ImageFilter.GaussianBlur(9)).resize((W, H), Image.LANCZOS)
    bg = ImageEnhance.Brightness(bg).enhance(0.72)
    # the slide itself, whole, at full height, with a soft shadow edge
    fw = round(src.width * H / src.height)
    fg = src.resize((fw, H), Image.LANCZOS)
    x0 = (W - fw) // 2
    shade = Image.new('L', (W, H), 0)
    shade.paste(255, (x0 - 6, 0, x0 + fw + 6, H))
    shade = shade.filter(ImageFilter.GaussianBlur(28))
    bg = Image.composite(Image.new('RGB', (W, H), (0, 0, 0)), bg, shade.point(lambda v: int(v * 0.35)))
    bg.paste(fg, (x0, 0))
    out = HERE / f'posh-gosh-slide-{n}.jpg'
    bg.save(out, 'JPEG', quality=88, optimize=True, progressive=True)
    print(out.name, bg.size)


if __name__ == '__main__':
    chuk()
    for n in (1, 28, 29):
        slide(n)
