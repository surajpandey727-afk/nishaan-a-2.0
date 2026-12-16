"""CHUK product image on a flat sunflower field (#FEC545).

Reads the original photo (chuk-plate.webp: the plate on textured green paper), keys the plate out by
its hue (the green is G > R, the bagasse plate is R > G), and lays it on a flat #FEC545 field with no
paper texture. The plate's own contact shadow is kept, rebuilt from a heavily blurred luminance map so
the paper grain never survives, and confined to a band around the plate so the field is otherwise flat.

    python assets/clients/build_chuk.py   ->  assets/clients/chuk-plate-sun.webp
"""
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage as ndi

HERE = Path(__file__).resolve().parent
SRC, OUT = HERE / 'chuk-plate.webp', HERE / 'chuk-plate-sun.webp'
SUN = np.array([0xFE, 0xC5, 0x45], float)

a = np.asarray(Image.open(SRC).convert('RGB')).astype(float)
g = a[..., 1] - a[..., 0]                         # green paper ~ +41, plate ~ -34, its shadow ~ +30
alpha = np.clip((26.0 - g) / 50.0, 0, 1)
lab, n = ndi.label(alpha > 0.02)                 # keep the plate only: drop stray flecks in the paper
keep = ndi.binary_dilation(lab == 1 + np.argmax(ndi.sum(np.ones_like(g), lab, range(1, n + 1))), iterations=2)
alpha = ndi.gaussian_filter(alpha * keep, 0.6)   # soften the 1px key edge
plate = alpha > 0.5

# Remove the green spill from the plate's antialiased rim: where alpha is partial, unmix the paper colour.
paper = np.median(a[~ndi.binary_dilation(plate, iterations=40)], axis=0)
part = (alpha > 0.02) & (alpha < 0.98)
fg = a.copy()
fg[part] = np.clip((a[part] - (1 - alpha[part, None]) * paper) / np.maximum(alpha[part, None], 0.35), 0, 255)

# Contact shadow: luminance of the paper relative to its open-field level, blurred past the grain,
# faded out with distance from the plate.
lum = a @ [0.299, 0.587, 0.114]
bgm = (~ndi.binary_dilation(plate, iterations=2)).astype(float)
ref = np.median(lum[~ndi.binary_dilation(plate, iterations=60)])
num, den = ndi.gaussian_filter(lum * bgm, 9), ndi.gaussian_filter(bgm, 9)
ratio = np.clip(np.where(den > 1e-3, num / np.maximum(den, 1e-3), ref) / ref, 0, 1)
dist = ndi.distance_transform_edt(~plate)
shade = 1 - (1 - ratio) * np.exp(-dist / 34.0) * 0.82
shade = ndi.gaussian_filter(shade, 2)

field = SUN[None, None, :] * shade[..., None]
out = fg * alpha[..., None] + field * (1 - alpha[..., None])
Image.fromarray(np.clip(out + 0.5, 0, 255).astype(np.uint8)).save(OUT, 'WEBP', quality=90, method=6)
print('wrote', OUT.name, out.shape[1], 'x', out.shape[0])
