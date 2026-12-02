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
| 7 | The Valuecent card used a live WebGL globe while CHUK and P&O used the dithered illustration, so the set didn't match. | Valuecent now runs through the same DitherVeil effect. Its source (`web/case-valuecent.jpg`) was re-graded from the PNG with thicker lines and a softly lit sphere so the globe survives the dither. The live globe (`Visual Elements/valuecent-globe/`) is still in the repo. |
| 8 | There was no favicon or theme colour. | Added the ox monogram favicon and an ox-blood `theme-color`. |

## Where visitors could drop off

| # | Bottleneck | Fix |
|---|---|---|
| 1 | **No visible way to get in touch until the very bottom.** The only routes were the hamburger menu or scrolling past everything. | A persistent **Enquire →** pill sits in the header on every page and adapts to the hero and to ivory backgrounds. It glides to the footer form and puts the cursor in the email field. On phones it skips the auto-focus so the keyboard doesn't pop up uninvited. |
| 2 | **Pages ended without a next step.** | The persistent header *Enquire* and the footer form cover this. A separate closing CTA band was tried and then removed because it repeated the form directly beneath it. |
| 3 | **The hero gave no cue to scroll.** It is a 200vh pinned section, so the page feels stuck at first. | Added a quiet *Scroll* label with a travelling hairline. It appears once the wordmark settles, fades on the first scroll, and is clickable (jumps to What We Do). |
| 4 | **Insights was a dead end** (an H1 and a "Coming soon" tag). | It now offers onward routes to *Our Clients in Action* and *How We Can Help*. The 404 page has the same treatment. |
| 5 | **Privacy and Terms were dead links.** `#privacy` and `#terms` bounced visitors to the top of the home page. | Hidden with the other placeholders until real pages exist. ⚠ **Needs real Privacy and Terms pages before launch.** |
| 6 | The hamburger was unlabelled and easy to miss. | It now reads **MENU ☰** on tablet and desktop. |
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
