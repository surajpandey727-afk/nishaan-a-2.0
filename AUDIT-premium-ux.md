# Refinement pass — 9 December 2026

What changed, at the client's request, on top of the 2 December audit below. Items in the older tables
that this pass reverses are marked *(superseded 9 Dec)*.

| Area | Change |
|---|---|
| Hero | Descriptor now reads `brand and commercial growth consulting` (lowercase, brand sans, light tracking, one line down to 320px). The *Scroll* label is gone; the moving hairline stays, shorter. The particle logo animation (`_initParticles`) and the logo element are byte-identical to the previous commit. |
| Header | *Enquire →* pill and the *MENU* word removed. One control remains: a three-line Lucide `menu` icon in a 48px circle that fills on hover. |
| Menu | Standalone monogram removed. Order: What We Do · How We Can Help · Our Clients in Action · Insights & Perspectives · Contact. *Our Clients in Action* now lands on the homepage client section. *Insights & Perspectives* is a non-link "Soon" state (screen readers hear "coming soon"), so nobody is sent to an unfinished page. Lucide `x` and `arrow-right`. Escape, scrim click, focus trap, focus return and scroll lock re-tested. |
| Icons | Every Unicode arrow (→ ← ↗) replaced with inlined Lucide SVGs (`arrow-right`, `arrow-left`, `arrow-up-right`, `menu`, `x`; ISC licence). There's no React build, so the SVG markup is inlined rather than imported from `lucide-react`. |
| Home | *What We Do* heading, *Our Clients in Action* heading and the *See our clients* pill removed from view (the two headings stay as screen-reader-only `h2`s for structure). The separator line stays. |
| Naming | P&O is Posh Gosh everywhere: name, client, case copy, SEO description, sitemap, asset names. The route is `#/clients/posh-gosh/`; old `#/clients/po/` links still resolve. The "Client identity withheld" subtitle was dropped because it contradicted the named client. |
| Thumbnails | Home, clients list and offering "Clients in action" tiles show the finished image only: no dither, no hover zoom, no scroll-in movement, no pen underline. *View project* gets a plain underline and colour change on hover/focus. |
| Page art | Case-study and offering illustrations form once when the page opens (soft radial reveal from a per-image origin, 1.8s), then stay still. The trigger is keyed to the image, so it replays on a new page whether that came from a link, back/forward, refresh or a direct URL, never on an ordinary re-render. It waits for the image to decode and enter the viewport. A failed or slow image (over 4s) shows the finished state. Reduced motion shows the finished state immediately (checked in headless Chrome with `--force-prefers-reduced-motion`). |
| Valuecent | Globe recentred and scaled to match the glass and plate. A precise outer circle draws itself once after the globe forms, then holds. No spin, no loop, nothing on hover. |
| CHUK | One plate only: rendered top-down, centred, with a defined rim, a sloped well, a soft contact shadow and fine matte grain. Applied everywhere the CHUK art appears. |
| Posh Gosh | Glass base is now an ellipse (front edge curves down ~10px at the centre, faint back edge behind it). The reflection is displaced with the same curve. The rest of the composition is unchanged. |
| Offerings | Growth, Research, Brand and AI & Data art gets a thresholded detail lift so lines and dot fields read at a glance without amplifying grain (`assets/illustrations/build_web.py`). |
| Case pages | Previous/next client block and *View all clients* removed; the page ends on *How we helped* and then the footer. |
| Honesty fixes | Non-link pills (*Work delivered*) and metric cards no longer lift or tilt on hover; they aren't controls. |
| Layout bug | Case/offering hero frames were `aspect-ratio:16/7` plus `min-height`, which forced them to 549–594px wide on a 320px phone (whole page scrolled sideways). They now have `width:100%`. No global `overflow-x` was added. |
| Performance | The esm.sh OGL import, the live-globe script and the WebGL DitherVeil are no longer loaded. Images are plain `<img>` with `srcset` bindings, so the parser never requests the unfilled `{{ }}` template URLs (that was producing 404s). |

## Not done: React Bits Pro Globe

The brief asked for `@reactbits-starter/globe-tw` via `npx shadcn@latest add`. It was **not installed**, for two reasons:

1. There is no `REACTBITS_LICENSE_KEY` in the environment (checked the shell, user and machine scopes). The registry is licence-gated, and its code was not copied from anywhere else.
2. This site has no React/Tailwind build: no `package.json`, no `components.json`, no Tailwind config. It's a single `.dc.html` file rendered by `support.js`. A shadcn registry component needs that toolchain.

To unblock: provide the key as `REACTBITS_LICENSE_KEY` (in `.env.local`, which must stay out of git) and decide whether to move the site onto a React + Tailwind build. Until then, Valuecent uses the recentred illustration plus the one-time ring above. It meets the "forms, then stays static" rule without a WebGL dependency.

## References not supplied

The brief mentions a reference image for the correct CHUK plate and a screenshot of the nishaan-a menu. Neither was attached; the attachments were site screenshots, the eatbigfish hamburger crop and the header crop. The plate was built to the written spec and **has not been matched to a reference**. The menu follows the written description, which matches the existing panel (ivory, burgundy left bar, hairlines, arrows, contact at the bottom).

---

# Premium & UX audit — 2 December 2026

Scope: the whole multi-page site in `nishaan-a Site.dc.html` (home, How We Can Help, the four
service pages, Our Clients in Action, the three case studies, Insights, 404, menu panel, footer).
Walked at desktop (~800–1440px) and mobile (375px). The brand system (ox blood / ivory / ink,
Avant Garde stack, mono labels, `cubic-bezier(.22,1,.36,1)`) was kept as is. This was a polish
pass, not a redesign.

## What was hurting the premium feel

| # | Finding | Fix |
|---|---|---|
| 1 | "Lorem ipsum" testimonials, grey "LOGO" boxes and "Awaiting approved…" tags were live on the home page and every case study. | Hidden behind a new `showPlaceholderSections` prop (default **off**). Flip it on, or drop the `sc-if`, once approved logos and quotes arrive. |
| 2 | The footer LinkedIn orb rendered as a dark empty square on ox blood. | Replaced with a plain `LinkedIn ↗` link in the Contact column. `public/vendor/brand-orb-linkedin.html` is still in the repo. |
| 3 | The footer wordmark was 22–30px tall: an illegible smudge. | Now 44–58px and links home. |
| 4 | Reveals used `filter: blur(8px)`, which HANDOFF.md says the client explicitly banned. The menu scrim also used a blur. | All blur removed. Reveals now use opacity and a 28px rise over 1s. |
| 5 | Pills and metric cards used ox-tinted glow shadows. | Pills sit flat. Hover gives a neutral ink lift. |
| 6 | Each illustration PNG was 2.5–3 MB, about 20 MB in total on first visit. | Re-encoded to `assets/illustrations/web/*.jpg`, about 0.8 MB in total. They are dithered on screen, so nothing visible is lost. The PNG originals are kept. |
| 7 | *(superseded 9 Dec: dither removed site-wide)* The Valuecent card used a live WebGL globe while CHUK and P&O used the dithered illustration, so the set didn't match. | Valuecent now runs through the same DitherVeil effect. Its source (`web/case-valuecent.jpg`) was re-graded from the PNG with thicker lines and a softly lit sphere so the globe survives the dither. The live globe (`Visual Elements/valuecent-globe/`) is still in the repo. |
| 8 | There was no favicon or theme colour. | Added the ox monogram favicon and an ox-blood `theme-color`. |

## Where visitors could drop off

| # | Bottleneck | Fix |
|---|---|---|
| 1 | *(superseded 9 Dec: header pill removed; Contact is in the menu and the footer form)* **No visible way to get in touch until the very bottom.** The only routes were the hamburger menu or scrolling past everything. | A persistent **Enquire →** pill sits in the header on every page and adapts to the hero and to ivory backgrounds. It glides to the footer form and puts the cursor in the email field. On phones it skips the auto-focus so the keyboard doesn't pop up uninvited. |
| 2 | **Pages ended without a next step.** | The persistent header *Enquire* and the footer form cover this. A separate closing CTA band was tried and then removed because it repeated the form directly beneath it. |
| 3 | **The hero gave no cue to scroll.** It is a 200vh pinned section, so the page feels stuck at first. | Added a quiet *Scroll* label with a travelling hairline. It appears once the wordmark settles, fades on the first scroll, and is clickable (jumps to What We Do). |
| 4 | **Insights was a dead end** (an H1 and a "Coming soon" tag). | It now offers onward routes to *Our Clients in Action* and *How We Can Help*. The 404 page has the same treatment. |
| 5 | **Privacy and Terms were dead links.** `#privacy` and `#terms` bounced visitors to the top of the home page. | Hidden with the other placeholders until real pages exist. ⚠ **Needs real Privacy and Terms pages before launch.** |
| 6 | *(superseded 9 Dec: label removed; the icon now sits in a visible circle)* The hamburger was unlabelled and easy to miss. | It now reads **MENU ☰** on tablet and desktop. |
| 7 | The menu panel had no focus handling. Its links were still tabbable while hidden off-screen, and the page scrolled behind it. | The panel is `inert` while closed. On open, focus moves into the panel, Tab is trapped inside it and the page scroll is locked. Escape or closing the panel returns focus to the toggle. |
| 8 | The form said "Thanks — sending to the team." when it only opens a mail app, and errors were the same colour as normal text. | The message is now honest ("Your email app should open…") and the fields keep their values. Errors show in a legible tangerine tint, set `aria-invalid` and focus the field that needs fixing. The button reads **Send enquiry →** as a filled primary. |

## Performance / quality
- The row "flood" hover animated `width`, which forces layout. It now animates `clip-path`: same look, no layout work.
- The impeccable design detector reports 0 findings.
- No console errors on any route. No horizontal scroll at 375px.

## Still needs a human
1. **Real enquiry backend.** The form still opens `mailto:`. Swap it for a Formspree, Cloudflare Worker or other endpoint.
2. **Privacy and Terms pages**, then remove their `sc-if` gate in the footer.
3. **Approved client logos and testimonials**, then turn on `showPlaceholderSections`.
4. **Brand font binaries** (ITC Avant Garde Gothic Pro). The site still falls back to Century Gothic / Questrial.
5. `og:image` points at `/brand/og.png`, which doesn't exist yet.
