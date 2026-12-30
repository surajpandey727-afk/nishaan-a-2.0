repo: surajpandey727-afk/nishaan-a-2.0
branch: main

## Last sync
date: 2026-12-16 (Claude Code second refinement pass)

### Second refinement pass
- Hero scroll cue removed entirely
- Case pages: "Client 0X / 03" counter removed; CHUK and Posh Gosh case heroes now use the supplied product photos (thumbnails unchanged); CHUK title is the CHUK logo
- Valuecent outer circle removed everywhere
- Cards (client thumbnails, offering images, metric cards) tilt in 3D under a mouse; flat on touch and reduced motion. Own implementation, not React Bits Pro (no licence key)
- Footer: LinkedIn text link replaced by the particle LinkedIn mark from nishaan-a.com (public/vendor/brand-orb-linkedin.html, copied as is); Privacy and Terms linked to new #/privacy/ and #/terms/ pages carrying the live site's text verbatim
- Section spacing cut by 75%; separator lines removed on every page except home
- Monogram replaced by the supplied home icon (header + favicons)

### Refinement pass (2026-12-09)

### Refinement pass
- Hero descriptor "brand and commercial growth consulting"; Scroll label gone, shorter cue line
- Header: Enquire pill and MENU word removed; three-line Lucide icon in a circle. Menu: no monogram, Lucide close/arrows, Insights as a "Soon" state
- Home: What We Do / Our Clients in Action labels and See our clients pill removed (separator kept)
- P&O renamed Posh Gosh (old #/clients/po/ links redirect)
- Illustrations: no hover zoom, no dither, no pen underline; thumbnails static; page art forms once then stays still; Valuecent ring draws once
- New art: one CHUK plate, recentred Valuecent globe, curved Posh Gosh base, sharper offering art
- Case pages: previous/next client block removed
- React Bits Pro Globe not installed: no licence key and no React/Tailwind build in this repo (see AUDIT-premium-ux.md)

### Premium & UX audit
- Placeholders hidden, header Enquire CTA, closing CTA band on every page, hero scroll cue
- Menu focus trap / inert / scroll lock, honest enquiry form states, footer repairs
- No blur, neutral shadows, clip-path row flood, illustrations ~20 MB -> ~0.8 MB
- See AUDIT-premium-ux.md

### Sync 2026-12-30 (one-line headers on phones, Safari width)
- Page titles, service names, the home How We Can Help title and the Privacy/Terms subheads stay on one line up to 932px wide (data-fit; size follows the length of the words). Desktop unchanged
- Work page pictures no longer run past the screen in Safari (min-height was turned into width through aspect-ratio)

### Sync 2026-12-29 (Posh Gosh outside picture, security pass)
- Posh Gosh thumbnail: the supplied beer glass at its full 1785x881 (case-posh-gosh-pint.webp, within 1/255 of the original); nothing inside the case changed
- Posh Gosh carousel markers are centred under the picture
- Privacy Policy now describes this site (no database, no analytics, enquiry opens the visitor's email app); LinkedIn link is noopener noreferrer; HSTS covers subdomains

### Sync 2026-12-29 (Posh Gosh: eight slides)
- Posh Gosh carousel: five supplied pictures added at the places their file names give (3 cards, 5 bus, 6 to 8 box); the three existing ones hold 1, 2 and 4. The next picture is fetched while the current one shows, and the markers shrink to fit on phones.

### Sync 2026-12-29 (live on nishaan-a.com)
- 2.0 is live on nishaan-a.com (Vercel project `nishaan-a`). Build and release: `deploy/build_live.py`, `deploy/README.md`. The page is unchanged; the build adds the domain's share image, Search Console tag, security headers (strict CSP), redirects from real paths, 404, robots and sitemap.
- The enquiry form has no backend: it opens the visitor's e-mail app.
- Browser tab icon is the nishaan-a logo alone, no square: ivory on dark tabs, oxblood on light ones. Phone icon and favicon.ico are the logo in ivory on oxblood (`assets/build_icons.py`).

### Sync 2026-12-29 (CHUK and globe form like the logo)
- CHUK's and Valuecent's case heroes gather from all over the frame like the hero logo (`way:'gather'`). Only Customer Research and AI Strategy still rise from the bottom.
- Live globe (valuecent-globe.js v5): comes in beneath the grains the moment the last one lands (`data-form-state="melt"`) and is turning before they have cleared, easing up over 0.6s from the still's exact position so it never shows double. Elsewhere it fades in over 0.25s.

### Sync 2026-12-29 (services not clickable)
- Home tabs: the services are one list, each below the last, at every width (no columns).
- Home tabs: less empty space around the pills (below: 78px to 34px at 1440; above: 63px to 37px).
- How We Can Help: service titles and illustrations are plain, with no arrow and no link. The individual service pages still exist at their addresses, but nothing on the site leads to them now.

### Sync 2026-12-29 (one-line descriptors, testimonial format)
- Home tabs: the descriptor runs on one line from 761px up (it wraps on phones), with its services beneath it in the same columns.
- Growth and Brand Strategy form the way the hero logo does (`data-way="gather"`: grains drift in from all over the frame); the rest still rise from the bottom.
- Testimonials: Pranay and Neha are back to name, then "role, company"; Pradeep keeps three lines.
- Work thumbnails load up front and paint with the page (`decoding="sync"`), so their background colour never shows alone while a loaded picture decodes.

### Sync 2026-12-29 (grains settle, no line; menu, footer, quadrant)
- Grain forming: each grain is a chip of the picture and stays where it lands, so nothing is uncovered row by row and no line runs through it; a stall pauses the motion instead of skipping it. 1.45s in all.
- Home tabs: three services split two and one. The phone quadrant shows no trace of a tap (no spark, hover tint or pointer) and is about 30% shorter.
- Menu highlight and close button are oxblood again (#3E000C). Privacy and Terms in the footer are plain text, not links; the pages still exist at their addresses.

### Sync 2026-12-29 (fail-safe pictures, new artwork, quadrant, testimonials)
- Pictures: every image is retried under a fresh address until it lands (`_picScan`), stays invisible on its own colour until then, and is retried at once on reconnect or return to the tab. Other pages' pictures are fetched quietly after the first screen. Plates, the globe script and the hero mark retry too; no animation can hide a picture that has loaded.
- React is served from `public/vendor/` (same files and hashes as before); unpkg is now only the fallback.
- How We Can Help artwork replaced with the 2026-12-29 set (`<name>-v2-*`, `build_offers.py`; vectors in `offers-src/2026-12-29/`).
- Grain forming runs one way: up from the bottom edge, base first, whole by about 1.3s. The hero logo is unchanged.
- Home tabs: on phones a quadrant with a centred plus at 3/4 length, square corners and no outline; on desktop the services sit in balanced columns, three at most.
- Testimonials: square corners; name, role and company on separate lines. Posh Gosh reveal 0.4s in all.

### Sync 2026-12-18 (Posh Gosh reveal)
- Posh Gosh first image: the radial reveal is replaced by a 0.9s settle: fades up out of a soft blur (0.6s) while easing down from a 6% zoom (expo-out); once per screen per visit

### Sync 2026-12-18 (About full width)
- Home About paragraph: the 880px cap removed, so it runs the full content width, flush with the rule below

### Sync 2026-12-18 (typeface reverted)
- TeX Gyre Adventor removed (files and font rules); the site is back on its original stack: installed ITC Avant Garde Gothic, then Century Gothic. Figure cards keep Source Code Pro

### Sync 2026-12-18 (tab gap, Posh Gosh fade)
- Home How We Can Help tabs: the panel area now follows the open list's height (gliding between tabs), so every list ends the same distance above the rule; that gap is halved (Customer & Market Research 79px -> 40px at 1440, 24px on phones)
- Posh Gosh: the first carousel image gets the original quick reveal back (fades in while opening from the centre, 1.8s), once per screen per visit; other slides and the grain-formed images are unchanged

### Sync 2026-12-18 (self-hosted typeface)
- Site typeface is now TeX Gyre Adventor (GUST Font License), a free revival of the Avant Garde Gothic design, self-hosted as Latin WOFF2 subsets in public/fonts (Regular 20 KB, Bold 21 KB, preloaded); every visitor sees the same face
- Weights up to 549 render Regular (no Medium cut exists); 550 and up render Bold
- Shared metric overrides keep both weights on identical line metrics on every platform
- The ITC Avant Garde files on hand came from fontsgeek.com and are not licensed for the web, so they are not published; licence notes in public/fonts/README.md

### Sync 2026-12-18 (figure cards, typeface)
- Case pages: figure cards back to their earlier look: figure on top in Source Code Pro 700, small uppercase label underneath
- Every figure character sits in a 1.5em box, so no glyph top or bottom is cut, also while the digits roll in
- The arrow is drawn as a shape centred on the capitals, so it never rides high whatever font renders
- Card content is optically centred (space above the figure vs below the label within 2px)
- Site typeface: @font-face 'NA Avant Garde' maps the installed ITC Avant Garde Gothic (Pro or classic) Book/Medium/Bold by exact name, ahead of the old stack; no font files are published

### Sync 2026-12-17 (pinned Testimonials heading)
- Home: the "Testimonials" heading pins under the header while the cards stack and leaves together with them; the cards now pin just below it

### Sync 2026-12-17 (figures under the pills)
- Case pages: the figure cards now sit right under the scope pills, between two rules, before Challenge

### Sync 2026-12-17 (scope pills +25%)
- Scope pills a quarter larger than the previous round (text up to 15.9px)

### Sync 2026-12-17 (smaller scope pills)
- Case page scope pills (and the service page "Other ways we can help" pills) are two thirds of their previous size

### Sync 2026-12-17 (link preview image)
- Shared links show the nishaan-a logo in ivory on oxblood (public/brand/share-card.png, 2400x1260). The og:image and twitter:image tags use the absolute GitHub Pages address; change them to https://nishaan-a.com/public/brand/share-card.png when the domain moves to this site

### Sync 2026-12-17 (home heading link)
- The home page "How We Can Help" heading links to the How We Can Help page

### Sync 2026-12-17 (How We Can Help spacing)
- How We Can Help and service pages: more room under the page title (up to 64px) and between offerings (up to 120px), in line with the home page sections

### Sync 2026-12-17 (hero line size)
- Hero line "Cross-Border Brand & Growth Strategy Consulting" is 1.5x larger (to 24px); on narrow phones it is as large as fits on one line

### Sync 2026-12-17 (object-only forming, case and list polish)
- Grain forming now moves only the object (CHUK plate, Valuecent globe, the four symbols); the background is the real image throughout, and nothing is swapped at the end, so there is no blink. Plates come from assets/illustrations/build_plates.py. Posh Gosh no longer forms
- Case pages: scope pills at body size; figures share one baseline; "0 → 1: Brand Build" centred in its card; no slide counter
- Testimonials: “ ” around every quote in the text colour; larger name and role lines
- How We Can Help lists use ⊹ bullets at a heavier weight with even spacing; single-level breadcrumbs (a repeat of the title) are gone

### Sync 2026-12-17 (grain forming, new research art, lighter pages)
- Case heroes (CHUK, Valuecent, Posh Gosh's first slide) and the How We Can Help illustrations now gather out of a mass of grains in their own colours, once per screen per visit, whole within 1.5s; this replaces the old radial fade
- Customer & Market Research uses the new target-and-person artwork (offers-src/customer-market-research.webp, enhanced by build_offers.py, colours unchanged)
- Weight: Posh Gosh slides, the Valuecent hero and the hero logo are served as WebP; the help art declares its display size so browsers fetch the 1920px file instead of 3840px; the unused Source Code Pro font is no longer requested

### Sync 2026-12-17 (help listing, Posh Gosh slides, Work heading)
- How We Can Help pages: no 01-04 numbers; each offering's copy spans exactly the image height
- Posh Gosh carousel: every 3.5s, the next image slides in from the right with a parallax (no crossfade)
- Work page heading reads "Our Clients in Action"

### Sync 2026-12-17 (offering page statement)
- Each offering page sets its one-liner as a large statement under the image, the same on all four

### Sync 2026-12-17 (even rules, copy)
- Space above every rule now equals the space below it (home and case pages)
- Pradeep Kumar's line: "Their work is precise..."; number label removed from the offering pages
- Guard against a stray hero-animation frame after the mark settles

### Sync 2026-12-17 (offering pages back, case layout, testimonials 16:7)
- How We Can Help pages live again with the home copy and the new artwork, enlarged to 8K (colours untouched)
- Testimonials: case-hero size, linked to their case; case-page testimonial on the client colour, centred, no quotation mark
- Case write-ups: label above justified text, rules between sections; chips one size, black
- Tilt only on case figure cards, softer, no shadow; menu Work opens the Work page
- One typeface (ITC Avant Garde Gothic Pro); hero line without full stop; tighter space after rules

### Sync 2026-12-17 (service tabs, testimonials section)
- How We Can Help: full-width service tabs with a gliding pill and sliding panels (replaces the accordion)
- Testimonials: own titled section, Work-image-sized cards, centred text, no quotation mark; stack pins and leaves in sync
- Hero line centred between the logo and the bottom of the ox-blood screen

### Sync 2026-12-17 (card tilt, about copy)
- Work card images tilt in 3D under the pointer with a glare, small lift and shadow (own build; React Bits Pro needs a licence key the project doesn't have)
- New About paragraph

### Sync 2026-12-17 (refinements, testimonials, QA)
- Posh Gosh carousel: one full-frame image, crossfade every 2s, pauses on hover
- How We Can Help: no numbers, no click outline, services one per line, more space between sections
- Testimonials: full quotes on CHUK and Valuecent, home scroll stack with one line each (incl. Pradeep Kumar)
- Figures roll in digit by digit; chips read label above value
- "Work" replaces "Our Clients in Action"; "Perspectives" (Coming Soon); breadcrumbs larger, no Home
- Static title and meta description for link previews; footer no longer leaves an empty band; two broken CSS rules fixed

### Sync 2026-12-16 (parallax carousel, help accordion)
- Posh Gosh: draggable parallax carousel of whole brand-book slides, no arrows, no blurred fill (own build; React Bits Pro needs a licence key the project doesn't have)
- How We Can Help: accordion with the menu's hover flood and a small particle burst on toggle
- Rules only before main sections; case metric cards moved to the end after a rule
- CHUK title as text; menu hover flood in tangerine #DB3D1D (menu only)

### Sync 2026-12-16 (help inline, Posh Gosh carousel, case copy)
- How We Can Help: new copy, read on the home page; offering pages parked behind HELP_PAGES
- Case pages: scope pills under the hero (new lists, ox-blood hover); "How we helped" and "All clients" removed
- Section titles Challenge / Shift / Outcome (Posh Gosh: Challenge / Strategy / Impact); CHUK channel card and all Valuecent cards removed
- Heroes aligned to the text column; CHUK and Posh Gosh images fitted to 16:7 without cropping
- Posh Gosh carousel: brand-book slides 1, 28, 29
- Header wordmark "nishaan-a" replaces the home icon; Mumbai, India removed site-wide

### Sync 2026-12-16 (case heroes, pills, end spacing)
- Case pages: "How we helped" pills directly under the hero; every hero at Valuecent's 16:7 frame
- CHUK: black wordmark and the supplied plate illustration inside and out; Posh Gosh thumbnail is the supplied pink glass
- 50% more space between the last content and the footer reveal on every page

### Sync 2026-12-16 (mobile listing, home order, client images)
- How We Can Help listing on mobile/tablet: every offering reads image, then title and services; desktop zig-zag unchanged
- Home: How We Can Help now sits above Our Clients in Action (menu already in that order)
- Tilt removed from the clients list; only the case metric cards tilt
- CHUK on a flat #FEC545 field (new chuk-plate-sun.webp), used inside and on every thumbnail
- Valuecent thumbnails use the blue inside image with the live rotating globe; Posh Gosh thumbnail stays ox-blood, its hero no longer forms
- Footer: logo 40px, LinkedIn 36px, Privacy/Terms/copyright 14px

### Sync 2026-12-16 (Valuecent thumbnails, tilt scope)
- Valuecent thumbnails back on ox-blood (same globe); Nightfall blue only inside the case page
- Card tilt removed from home and offering pages; kept only on the clients list and case metric cards, with a soft glare

### Sync 2026-12-16 (Valuecent globe)
- Valuecent art in Nightfall (#00193C -> #1072FF): dotted globe with corridors from India to the UK, NL, US and UAE offices, plus routes worldwide
- Case hero turns live on a canvas (valuecent-globe.js), fading in over the still; static under reduced motion; thumbnails stay still

### Sync 2026-12-16 (offering colours)
- How We Can Help art on its own fields: Growth tangerine, Research buttercream, Brand unchanged, AI & Data royal blue; frames match via CATS bg
- Research redrawn larger and richer: fills the 4:3 listing crop, dashed outer contours, measured tick rings, tangerine centroids

### Sync 2026-12-16 (third refinement pass)
- Section separators removed site-wide (home included); section spacing +20%; "Work delivered" heading removed, pills kept as a labelled list
- Offering illustrations redrawn by assets/illustrations/build_offerings.py: Growth (all lines from one origin), Research (no grid, no long diagonal), Brand (three circles, dot at the common centre), AI & Data (linked racks, lanes converging on one point)
- Tilt moved off images onto whole client cards; metric cards keep theirs; offering art static
- One 16:7 master per offering, 4:3 crop in the listing; formation origins updated

### Previous sync 2026-12-02T23:09:28Z

### Updated in this project
- Renamed sections: What We Do (about), How We Can Help (services), Our Clients in Action (case studies), Insights & Perspectives (coming soon)
- Client cards with big visuals + "View project"; Valuecent uses a live revolving globe
- Case pages: header "All clients" button, prev/next client, Work delivered pills at top
- Visual Elements/ folder: every animation with source, demo HTML and still

## Sync history
### 2026-11-18T23:01:11Z (surajpandey727-afk/Nishaan-a)
- Single multi-page build mirrors live site; React Bits DitherVeil vendored

## Screen map
| Screen | Built from |
| --- | --- |
| nishaan-a Site.dc.html | nishaan-a.com (live), surajpandey727-afk/Nishaan-a (lib/site.ts, components/layout/Nav.tsx, tailwind.config.ts) |
| Visual Elements/* | extracted from nishaan-a Site.dc.html |
