"""Build the nishaan-a.com release into dist/ (git-ignored; only dist/site is served). Run: python deploy/build_live.py
Copies only what the site uses (no notes, drafts or source art) and adds the live domain's share image, Search Console
tag, 404, robots, sitemap and security headers. The page itself is index.html, unchanged. Deploy steps: deploy/README.md"""
import json, os, re, shutil
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); OUT = os.path.join(ROOT, 'dist'); D = os.path.join(OUT, 'site'); SITE = 'https://nishaan-a.com'
rd = lambda p: open(os.path.join(ROOT, p), encoding='utf-8', newline='').read()
def wr(p, t):
    q = os.path.join(D, p); os.makedirs(os.path.dirname(q), exist_ok=True); open(q, 'w', encoding='utf-8', newline='').write(t)
keep = os.path.join(OUT, '.vercel'); link = None
if os.path.exists(os.path.join(keep, 'project.json')): link = open(os.path.join(keep, 'project.json')).read()
shutil.rmtree(OUT, ignore_errors=True)
page = rd('index.html')
texts = [page, rd('support.js'), rd('assets/illustrations/valuecent-globe.js'), rd('public/vendor/brand-orb-linkedin.html')]
used = {'support.js'}
for t in texts:
    for m in re.findall(r'(?:assets|public)/[\w./-]+\.(?:webp|png|jpe?g|svg|js|html|woff2|ico)\b', t):
        if os.path.isfile(os.path.join(ROOT, m)): used.add(m)
        else: print('not in repo:', m)
for m in used:
    q = os.path.join(D, m); os.makedirs(os.path.dirname(q), exist_ok=True); shutil.copy2(os.path.join(ROOT, m), q)

def sub(a, b, n):
    global page
    assert page.count(a) == n, (page.count(a), a); page = page.replace(a, b)
sub('https://surajpandey727-afk.github.io/nishaan-a-2.0/', SITE + '/', 2)
sub('<meta name="twitter:card"', '<meta name="google-site-verification" content="Hy3bYl5OL-EW2VKTc4UO4QIjc-A0PqbsgQTs1IF7eY4">\n<meta name="twitter:card"', 1)
# Cloudflare rewrites e-mail addresses in HTML and the page engine would then print "[email protected]": keep it out.
sub('<body>', '<body><!--email_off-->', 1); sub('</body>', '<!--/email_off--></body>', 1)
wr('index.html', page)
wr('404.html', '<!DOCTYPE html><html lang="en-GB"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex"><title>Page not found | nishaan-a</title><meta http-equiv="refresh" content="0;url=/#/page-not-found/"></head><body style="margin:0;background:#FEFEEC;color:#231F20;font-family:sans-serif"><p style="padding:40px"><a href="/" style="color:#3E000C">nishaan-a</a></p></body></html>')
wr('robots.txt', 'User-agent: *\nAllow: /\n\nSitemap: %s/sitemap.xml\n' % SITE)
wr('sitemap.xml', '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n  <url><loc>%s/</loc></url>\n</urlset>\n' % SITE)
from PIL import Image
Image.open(os.path.join(ROOT, 'public/brand/home_ox_180.png')).convert('RGBA').save(os.path.join(D, 'favicon.ico'), sizes=[(16, 16), (32, 32), (48, 48)])

ORB = 'public/vendor/brand-orb-linkedin.html'
# unsafe-eval: the page engine compiles its own template on load. No visitor input ever reaches it.
CSP = "default-src 'none'; script-src 'self' 'unsafe-eval'; style-src 'self' 'unsafe-inline' https://fonts.googleapis.com; font-src https://fonts.gstatic.com; img-src 'self' data: blob:; connect-src 'self'; frame-src 'self'; manifest-src 'self'; object-src 'none'; base-uri 'none'; form-action 'none'; frame-ancestors 'self'; upgrade-insecure-requests"
ORB_CSP = "default-src 'none'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; img-src data: blob:; frame-ancestors 'self'; base-uri 'none'; form-action 'none'"
h = lambda **k: [{'key': a.replace('_', '-'), 'value': b} for a, b in k.items()]
common = h(Strict_Transport_Security='max-age=63072000', X_Content_Type_Options='nosniff', X_Frame_Options='SAMEORIGIN', Referrer_Policy='strict-origin-when-cross-origin',
           Cross_Origin_Opener_Policy='same-origin', Permissions_Policy='camera=(), microphone=(), geolocation=(), payment=(), usb=(), browsing-topics=()', Access_Control_Allow_Origin=SITE)
routes = ['privacy', 'terms', 'clients', 'how-we-can-help'] + ['clients/' + s for s in ('chuk', 'valuecent', 'posh-gosh')] + ['how-we-can-help/' + s for s in ('growth-strategy', 'brand-strategy', 'customer-market-research', 'ai-strategy-adoption')]
wr('../vercel.json', json.dumps({
    '$schema': 'https://openapi.vercel.sh/vercel.json', 'framework': None, 'installCommand': '', 'buildCommand': '', 'outputDirectory': 'site',
    'headers': [
        {'source': '/(.*)', 'headers': common},
        {'source': '/((?!public/vendor/brand-orb-linkedin).*)', 'headers': h(Content_Security_Policy=CSP)},
        {'source': '/' + ORB, 'headers': h(Content_Security_Policy=ORB_CSP)},
        {'source': '/', 'headers': h(Cache_Control='public, max-age=0, must-revalidate, no-transform')},
        {'source': '/assets/(.*)', 'headers': h(Cache_Control='public, max-age=86400')}],
    # Temporary on purpose: a remembered permanent redirect would outlive a restore of the old site's real /privacy/ page.
    'redirects': [{'source': '/' + r + e, 'destination': '/#/' + r + '/', 'permanent': False} for r in routes for e in ('', '/')]}, indent=1))
if link: os.makedirs(keep); open(os.path.join(keep, 'project.json'), 'w').write(link)
n = [os.path.join(a, f) for a, _, fs in os.walk(D) for f in fs]
print(len(n), 'files', round(sum(map(os.path.getsize, n)) / 1e6, 1), 'MB')
