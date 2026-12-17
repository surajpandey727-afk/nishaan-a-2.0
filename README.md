# nishaan-a 2.0

Updated website for nishaan-a: a brand and commercial strategy firm.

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
| `assets/illustrations/web/` | The JPEGs the site loads. Case art is built from the PNG masters one level up by `assets/illustrations/build_web.py` (one CHUK plate, recentred Valuecent globe, curved Posh Gosh base). The four offering images are drawn from scratch by `assets/illustrations/build_offerings.py`: 2400×1050 (16:7) masters whose subject sits in the centred 4:3 safe zone, so one file serves both the 16:7 offering-page hero and the 4:3 How We Can Help listing (`object-fit: cover`). Each offering has its own field colour (Growth tangerine #DB3D1D, Research buttercream #FAF1CA with ox-blood ink, Brand ox-blood #3E000C, AI & Data royal blue #0B0A23), set in `FIELD` in the script and mirrored by `bg` in `CATS` so the frame matches while the image loads. After re-rendering, bump the `?v=` on the `img` paths in `CATS`. |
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

Client thumbnails (home, the clients list, "Clients in action" on offering pages) never tilt or form; Valuecent's thumbnail carries the same live globe as its case hero. Only the case metric cards carry `data-tilt="<max degrees>"`: they lean in 3D under a mouse or pen with a soft glare; touch and reduced motion stay flat. Standalone images and the offering illustrations never carry `data-tilt`. On the How We Can Help listing the offerings zig-zag on desktop and, once the grid stacks (below 905px), always read image, then title and services.
Case-study and offering-page images carry `data-form`: when the page opens they form once from an origin set per image (`fx`/`fy` in `CASES`/`CATS`), then stay still. Valuecent's case hero is the one live piece: a dotted globe on the Nightfall gradient (#00193C → #1072FF) turns slowly on a canvas while corridors pulse out of India to the UK, Netherlands, US and UAE offices and lighter routes launch to markets worldwide (`assets/illustrations/valuecent-globe.js`, loaded only on that page). Outside and inside match: thumbnails show the same blue still `case-valuecent-hero.jpg` with the same live globe (one canvas per thumbnail, each paused off screen; `case-valuecent.jpg`, the ox-blood still, is no longer used). The globe fades in once the still has formed, pauses off screen and in background tabs, and is never loaded under reduced motion. `assets/illustrations/build_valuecent.py` makes the stills and the land-dot data (Natural Earth 1:110m, public domain) from the same constants, so they line up. Every case hero sits in the text column (its edges line up with the heading and copy) at Valuecent's 16:7 frame, at least 260px tall; the "Work delivered" pills sit directly under it and fill ox-blood on hover. Case sections are titled from each case's block labels (Challenge · Shift · Outcome; Posh Gosh: Challenge · Strategy · Impact); the metric cards close the page, after a rule. CHUK's hero is fitted to 16:7 before it reaches the browser (`assets/clients/build_case_heroes.py` extends its yellow field sideways into `chuk-plate-hero.webp`), so the plate is never cropped.

Posh Gosh's hero is a carousel (`slides` in `CASES`, `_carStart`/`_slideTo` in the script), written for this site: the brand-book slides 1, 28 and 29 (`posh-gosh-work-*.jpg`, exported whole at their A4 shape) each fill the whole frame, and the next one crossfades in every 2 seconds. A mouse over it (or keyboard focus inside it) holds the current image; leaving resumes. Swipe, arrow keys and the thin dots move it by hand. No arrows. Reduced motion: no autoplay. (React Bits Pro components need `REACTBITS_LICENSE_KEY` and a shadcn/React build, neither of which this project has, so nothing from React Bits Pro is used.)

How We Can Help is a full-width row of service tabs on the home page (`OFFERS`, anchor `#help`; own build in the spirit of Skiper UI's expandable tabs, which needs a Pro licence): an ox-blood pill glides to the chosen tab (`_tabPaint`, clip-path), its panel slides in from the side it was picked from while the old one slides out the other way, and its services follow one by one. Arrow keys, Home and End move between tabs; on phones the tabs sit two by two. Testimonials have their own titled section under Work as a scroll stack (`ENDORSEMENTS`, `_stackPaint`): cards the size of one Work image, text centred, no quotation mark, one line each from CHUK, Valuecent and Pradeep Kumar; they pin at mid-screen 16px apart, hold together after the last lands and leave as one. Pradeep Kumar's appears only there. The hero line sits centred in the ox-blood space below the centred logo. CHUK and Valuecent case pages carry the full testimonial after the last section. Case figures (label above, value below) roll in digit by digit when they come on screen (`.na-reel`, `_rollScan`); Posh Gosh's leading 0 stays still. The offering pages built from `CATS` are parked, not deleted: `HELP_PAGES = false` sends any `#/how-we-can-help/...` link to `#help` and keeps them out of the menu; set it to `true` to bring them back. Rules appear only before a main section (How We Can Help, Work, Testimonials; on case pages under the pills and before the figures). Tangerine #DB3D1D is used only for the menu's hover flood. Work card images (home and the Work page) tilt in 3D under a mouse or pen, credit-card style: a stronger lean, a small lift, a deeper shadow and a glare that follows the pointer (`.na-cc`, using the same `data-tilt` code as the case figures); touch and reduced motion stay flat. "Our Clients in Action" is now "Work" everywhere, and "Insights & Perspectives" is "Perspectives" (Coming Soon, not clickable). The page title and description are also written statically in `<head>`, so shared links show them.

The footer LinkedIn mark is `public/vendor/brand-orb-linkedin.html`, copied unchanged from nishaan-a.com. Privacy and Terms text lives in the `LEGAL` constant (copied from nishaan-a.com/privacy and /terms, 5 September 2026 versions).

## Before launch

See *Still needs a human* in `AUDIT-premium-ux.md`: an enquiry backend, Privacy and Terms pages, approved logos and quotes, the brand font files, and an OG image.
