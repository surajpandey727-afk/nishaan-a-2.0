# Nishaan-a — Variant C (Instrument)

## What is in this bundle

    Nishaan-a — Variant C.html      Standalone build. Open in any browser, no server.
    source/
      Variant C - Instrument.dc.html  The editable design source (template + logic).
      support.js                      Runtime helper the source loads.
    public/
      brand/                          Logo + monogram, cropped to their ink boxes.
      vendor/brand-orb-linkedin.html  ThreeUI BrandOrbs engine, LinkedIn variant.

To carry on in a new chat, upload the whole folder. The .dc.html is the file to edit;
the standalone .html is a compiled output and should not be hand-edited.

## Brand tokens

    #3E000C  Ox Blood    landing hero + footer ground
    #FEFEEC  Ivory       body ground (about, case studies)
    #231F20  Ink         body + heading type on ivory
    #F7EFEC  Paper       type on ox blood
    #FFE20B  Lemon       logo, wordmark particles, rules
    #DB3D1D  Tangerine   single hover accent, used sparingly

Display / headings: ITC Avant Garde Gothic Pro — Bold 700, Medium 500, Book 400.
Fallback stack: "ITC Avant Garde Gothic Pro", "Century Gothic", "Questrial", "Poppins".
Labels, metrics, eyebrows: Source Code Variable, falling back to Source Code Pro.

NOT YET SUPPLIED: the licensed .woff2 files for both families. Until they are added as
@font-face, Century Gothic stands in — it has no Medium, so weight 500 renders as 400.
Subheads are therefore set at 700 rather than 500. Add the binaries and Medium can go back.

## Type scale

    H2  section titles   clamp(30px, 4vw, 48px)      Bold 700
    H3  case names       clamp(28px, 3.4vw, 44px)    Bold 700
    H4  stage subheads   22px                        Bold 700 (Medium once fonts land)
        body             18px / 1.62                 Book 400, justified, hyphens auto
        mono labels      11px                        letter-spacing 0.18em, uppercase

## Animations and transitions

### Hero wordmark assembly (canvas, logic class `_initParticles`)
Shards seed at random across the viewport plus 30% padding on every edge, each with its
own launch angle and speed, so they converge from all directions including offscreen.
Density scales with viewport area, capped at 30,000. Each shard carries a `lag` up to
0.55s so the field arrives as a swarm rather than a synchronised sweep.

Two passes per frame:
  - In flight: drawn straight to the canvas as raw grain, visible anywhere on screen.
  - Landed (within 2px of target): stops being a shard, and instead contributes to a
    coverage mask which returns as real logo bitmap. No morph or crossfade — a piece
    becomes logo the moment it seats.

At 99.9% home with the last shard inside ~1.4px, state flips to `marked` and a static
<img> takes over; the rAF loop stops 80ms later. After handoff the mark is frozen: no
pointer interaction, no drift, no further animation. Total cost is one image decode.

The loop also parks when the hero leaves the viewport (IntersectionObserver) and when
the tab is hidden, so scrolling and the rest of the page never compete with it.

### Everything else
  - Preloader: three words cross-fade on ox blood, then the layer fades out. Runs once
    per session, gated on sessionStorage key `na-pl-c`.
  - Header: retreats on scroll down, returns on scroll up, 6px dead zone against
    flicker. Icon colour flips ivory to ink as the hero passes.
  - Sidebar: 360px, slides in on cubic-bezier(.22,1,.36,1), items stagger 80ms apart.
  - Footer: fixed beneath the page, sized to its own content with 66vh as a FLOOR
    (not a fixed height — a fixed box made the Submit row overlap the legal bar on
    short viewports). A ResizeObserver feeds the measured height into the spacer div
    that reserves the reveal distance, so the two can never drift apart.
    Fully reversible. The Contact nav item scrolls to document end, since a fixed
    element is not a scroll target.
  - Case studies: permanently open, no collapse control. Each case leads with a title,
    two meta lines (offer / market, then engagement / year) and a Scope pill row; body
    stages reveal on scroll with a 120ms stagger.
  - Hero strapline "Before the Brief" is static — no scroll transform.

## Still open

  - Licensed .woff2 for ITC Avant Garde Gothic Pro and Source Code Variable.
  - Real Calendly URL (currently the calendly.com/nishaan-a/30min placeholder).
  - openpeeps sprite sheet, if the crowd silhouette behind the mark is still wanted.
  - Variants A and B are on an older build and have not been brought up to this spec.
