"""Browser tab and phone icons from the nishaan-a logo: ivory on oxblood. Run from the repo root: python assets/build_icons.py"""
from PIL import Image, ImageDraw
OX, LOGO = (62, 0, 12, 255), Image.open('public/brand/logo_ivory_crop.png').convert('RGBA')
def icon(n, fill, radius):
    k = 8 if n < 100 else 4; N = n * k; im = Image.new('RGBA', (N, N), (0, 0, 0, 0))
    ImageDraw.Draw(im).rounded_rectangle((0, 0, N - 1, N - 1), radius * N, fill=OX)
    h = round(N * fill); w = round(h * LOGO.width / LOGO.height); g = LOGO.resize((w, h), Image.LANCZOS)
    im.alpha_composite(g, ((N - w) // 2, (N - h) // 2)); return im.resize((n, n), Image.LANCZOS)
icon(64, .86, .16).save('public/brand/icon_logo_64.png'); icon(180, .68, 0).save('public/brand/icon_logo_180.png')
s = {n: icon(n, .9 if n < 40 else .86, .14) for n in (16, 32, 48)}
s[48].save('public/brand/favicon.ico', sizes=[(16, 16), (32, 32), (48, 48)], append_images=[s[16], s[32]])
