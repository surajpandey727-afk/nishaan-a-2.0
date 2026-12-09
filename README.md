# nishaan-a 2.0

Updated website for nishaan-a: a brand and commercial strategy firm based in Mumbai.

## Run it

It's a static site with no build step. Serve the folder and open the root:

```bash
python -m http.server 8765
# → http://localhost:8765/
```

Routes are hash-based (`#/clients/chuk/`, `#/how-we-can-help/brand-strategy/`, `#/insights/`), so any static host works, including GitHub Pages.

## Files

| Path | What it is |
|---|---|
| `nishaan-a Site.dc.html` | **Source of truth.** Template, logic and content for every page. |
| `index.html` | A copy of the file above, so the site opens at the root URL. Re-copy it after editing: `cp "nishaan-a Site.dc.html" index.html` |
| `support.js` | The runtime that renders the `.dc.html` template. Generated; don't edit. |
| `assets/illustrations/web/` | The JPEGs the site loads. Built from the PNG masters one level up by `assets/illustrations/build_web.py` (one CHUK plate, recentred Valuecent globe, curved Posh Gosh base, sharpened offering art). Rerun it after changing a master. |
| `public/brand/` | Logo and monogram exports, cropped to ink. |
| `vendor/react-bits/` | The vendored DitherVeil component. No longer used by the site (illustrations now show their finished state); kept for reference. |
| `Visual Elements/` | Earlier animations pulled out with source, a demo page and a still. Reference only; the site no longer loads anything from here. |
| `design_handoff_nishaan_a_site/`, `export/` | Earlier handoff bundle (Variant C) kept for reference. |
| `HANDOFF.md`, `AUDIT*.md` | Port notes and audit history. **Start with `AUDIT-premium-ux.md`.** |

## Content switches

These are props in the `data-props` attribute on the `<script data-dc-script>` tag:

- `showPlaceholderSections` (default `false`): shows the logo marquee, testimonials and the Privacy/Terms links. Turn it on once approved content exists.
- `showPlaceholderTags`: shows the "Awaiting approved…" tags on those sections.

## Illustration motion

Thumbnails (home, the clients list, "Clients in action" on offering pages) are always the finished, still image.
Case-study and offering-page illustrations carry `data-form`: when the page opens they form once from an origin set per image (`fx`/`fy` in `CASES`/`CATS`), then stay still. Valuecent also draws its outer ring once. Reduced motion shows the finished image straight away.

## Before launch

See *Still needs a human* in `AUDIT-premium-ux.md`: an enquiry backend, Privacy and Terms pages, approved logos and quotes, the brand font files, and an OG image.
