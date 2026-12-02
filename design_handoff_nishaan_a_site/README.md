# Handoff: Nishaan-a marketing site (Variant C — "Instrument")

## Overview

Single-page marketing site for **Nishaan-a**, a brand strategy consultancy based between
Mumbai and London. Five regions in one vertical scroll: an animated hero that assembles the
wordmark from converging particles, an About statement, two case studies, and a fixed footer
carrying the enquiry form which is revealed as the page scrolls off it.

Positioning is challenger and democratic — plain language, visible method, no gatekeeping.
It is **not** an agency and **not** a luxury brand. Loud where it counts, quiet everywhere
else. The phrase "challenger brand" must not appear anywhere in the build.

## About the design files

**The files in this bundle are design references created in HTML.** They are working
prototypes that show intended look, motion and behaviour — they are **not production code to
copy directly.**

The task is to **recreate these designs in the target codebase's own environment** (React,
Next.js, Vue, Astro, SwiftUI, native — whatever is already established) using its existing
patterns, component library, routing and build tooling. If no environment exists yet, choose
the framework that best fits the project and implement the designs there.

Two things are worth porting near-verbatim rather than reinterpreting:

1. **The hero particle engine** (`_initParticles`) — a self-contained Canvas 2D routine with
   no framework dependency. Lift the algorithm as-is into a `useEffect`/`onMounted` hook.
   It went through several rounds of perf work; the numbers in it are deliberate.
2. **`public/vendor/brand-orb-linkedin.html`** — the ThreeUI `BrandOrbs` engine, LinkedIn
   variant, extracted verbatim from `MengTo/threeui@main`. Do not redraw it.

Everything else — layout, type, spacing, states — should be rebuilt idiomatically.

## Fidelity

**High-fidelity.** Final colours, typography, spacing, motion and copy. Recreate pixel-
perfectly using the codebase's existing libraries and patterns. Every hex value, size,
duration and easing curve in this document is the intended final value, not a placeholder.

One caveat: the licensed font binaries were never supplied (see *Assets*), so the prototype
renders in fallback faces. Sizes and weights are correct; the typeface is not.

---

## Screens / views

The site is one continuously scrolling page. There is no routing. "Views" below are regions.

### 1. Preloader

**Purpose** — cover the first paint while the hero's image decodes, so the mark never appears
half-assembled.

**Layout** — `position:fixed`, `inset:0`, `z-index:900`, ox blood ground, contents centred.

**Components** — three words, absolutely stacked at the same point, cross-fading in sequence:

| Word | Weight | Delay |
|---|---|---|
| Before | 700 | 0s |
| the | 400 | 0.85s |
| Brief | 700 | 1.7s |

- Size `clamp(34px, 6vw, 68px)`, colour `#FFE20B`
- Keyframe `naWord`: 0.8s, `translateY(24px) → 0 → translateY(-24px)`, opacity 0 → 1 → 0
- Whole layer fades out over 0.7s once `plDone` flips

**Runs once per session.** Gated on `sessionStorage` key `na-pl-c`. On a repeat visit
`plDone` initialises `true` and the layer never paints.

### 2. Hero

**Purpose** — the wordmark is the entire message. Nothing competes with it.

**Layout** — `height:100dvh`, ox blood `#3E000C`, contents centred in a column.
Full-bleed `<canvas>` behind, `pointer-events:none`. Strapline pinned near the bottom.

**Components**

- **Particle canvas** — `position:absolute`, `inset:0`. Opacity 1 while assembling, 0 once
  settled. See *Interactions* for the full algorithm.
- **Static mark** — `<img id="hero-mark">`, `max-height:58vh` (tweakable 30–72),
  `max-width:72vw`, `user-select:none`, `draggable="false"`. Opacity 0 while assembling,
  1 once settled. This is what the user ends up looking at; the canvas is scaffolding.
- **Strapline** — "Before the Brief", static, no scroll transform.
  Mono, `clamp(15px, 1.5vw, 20px)` (tweakable 12–34), weight 400, colour `#F7EFEC`,
  `letter-spacing:0.26em` (tweakable 0–0.5), uppercase.
  Gap from the mark: **92px** (tweakable 8–220).

### 3. Header

**Purpose** — persistent access to navigation without a chrome bar competing with the hero.

**Layout** — `position:fixed`, full width, `z-index:120`, `justify-content:flex-end`,
padding `clamp(16px,2.2vw,26px) clamp(20px,4vw,48px)`. No background, no border.

**Components** — one menu button, 48×48 hit area, containing two 24×1px bars 11px apart.
Bar colour is driven by scroll position: `#FEFEEC` over the hero, `#231F20` once past it
(threshold: hero 50% scrolled).

### 4. Sidebar navigation

**Layout** — `position:fixed`, right, full height, **360px** wide (`max-width:86vw`),
`z-index:201`, ivory ground, `1px` left border `rgba(35,31,32,0.16)`.
Closed: `translateX(100%)`. Open: `translateX(0)`.
Padding `clamp(84px,9vw,104px) clamp(28px,3.4vw,44px) clamp(28px,3.4vw,44px)`.
Items are **left-aligned**, full width.

**Components**

- Close button, 48×48, top right, lemon `#FFE20B` stroke
- Eyebrow "MENU" — mono 10px, `letter-spacing:0.18em`, `rgba(255,226,11,0.4)`
- Three links — `clamp(24px,2.4vw,32px)`, weight 700, `#231F20`, `padding:18px 0`,
  `1px` bottom rule (last has none):

  | Label | Target |
  |---|---|
  | About | `#about` |
  | Case Studies | `#work` |
  | Contact | scrolls to document end — see *Interactions* |

- Footer line "Mumbai · London" — mono 11px, `rgba(35,31,32,0.4)`, pushed down by
  `margin-top:auto`

**Scrim** — `rgba(0,0,0,0.55)`, `z-index:200`, fades 0.35s, click closes.

### 5. About

**Layout** — ivory `#FEFEEC`, padding `clamp(56px,7vw,96px) clamp(24px,6vw,80px)`,
`1px` top rule `rgba(35,31,32,0.14)`. Inner column `max-width:1180px`, centred.

**Components**

- **H2** — "About nishaan-a", with "nishaan-a" in lemon `#FFE20B`.
  `clamp(30px,4vw,48px)`, weight 700, `line-height:1.08`, `letter-spacing:-0.015em`
- **Body** — one paragraph, `clamp(19px,1.9vw,23px)`, `line-height:1.55`, weight 400,
  `text-align:justify`, `hyphens:auto`. **Verbatim, do not rewrite:**

  > nishaan-a sits where management consulting and marketing consulting meet: close enough to
  > a business to understand its mechanics, close enough to its market to know what actually
  > works in it. We test what a business claims, and what its people can actually move on,
  > before it's acted on, backed by dedicated data and analytics expertise. Based between
  > Mumbai and London.

### 6. Case studies

**Layout** — ivory, padding `clamp(56px,7vw,96px) clamp(24px,6vw,80px) clamp(64px,8vw,110px)`,
`1px` top rule. Inner column `max-width:1180px`.

**H2** — "Case Studies", same spec as About's H2, ink `#231F20`.

Two cases, **permanently open — there is no collapse control.** An earlier revision had an
accordion; it was removed deliberately. Each case is separated by a `1px` rule
`rgba(35,31,32,0.14)`.

Per case, in order:

1. **H3 title** — `clamp(27px,3.5vw,46px)`, weight 700, `line-height:1.06`,
   `letter-spacing:-0.022em`, `text-wrap:balance`
2. **Meta line 1** — offer / market. `clamp(15px,1.35vw,17px)`, weight 700, ink
3. **Meta line 2** — engagement, phase, year. `clamp(14px,1.2vw,16px)`, weight 400,
   `rgba(35,31,32,0.5)`
4. **Metric readout** — 4-cell grid, `grid-template-columns:repeat(auto-fit,minmax(min(160px,100%),1fr))`,
   `gap:1px` over a `rgba(255,226,11,0.1)` ground so the gap reads as hairlines. Each cell
   ivory, padding `clamp(14px,1.6vw,20px)`. Value in mono `clamp(24px,3vw,36px)` weight 300;
   label in mono 10px uppercase `letter-spacing:0.1em`
5. **Three stages** — Challenge / Shift / Outcome. H4 subhead 22px weight 700, then body
   18px / 1.62 justified with `hyphens:auto`, `rgba(35,31,32,0.86)`
6. **Scope pills** — eyebrow "Scope" (mono 11px, `letter-spacing:0.2em`, uppercase,
   `rgba(35,31,32,0.45)`), then a wrapping row, `gap:10px`. Each pill:
   `padding:9px 17px`, `border:1px solid rgba(35,31,32,0.22)`, `border-radius:999px`,
   `clamp(12px,1.05vw,13px)`, weight 700, `rgba(35,31,32,0.78)`, `white-space:nowrap`.
   Hover: border `rgba(35,31,32,0.55)`, colour `#231F20`, 0.3s

**Separator glyph** — meta lines use a hairspace-flanked thin slash
(`&#8202;/&#8202;`) at `rgba(35,31,32,0.3)`, **not** a middot. Plain `·` bullets were
tried and read as a list rather than metadata.

#### Case 1 — Chuk

- **Title** Chuk
- **Meta** `Compostable Tableware / B2C` · `Brand Repositioning, Phase 1 / 2024`
- **Metrics** 160% *YoY Growth* · ₹25M→₹65M *Revenue* · 12 *Retail Chains* · 2,500+ *Data Points*
- **Scope** Consumer Research · Category POV · Pricing Strategy · Retail Positioning · Brand Framework

Copy is verbatim in the source; do not paraphrase. Three stages covering: the stagnating B2B
business and open B2C space; the research finding that customers were buying "a way to look
evolved" rather than tableware; and the outcome of 160% YoY growth to ₹65M across 12 chains.

#### Case 2 — Valuecent

- **Title** Where Indian enterprise meets the world.
- **Meta** `Cross-Border Professional Services / B2B` · `Brand Strategy, Phase 1 / 2026`
- **Metrics** 1 in 10 *Conversion* · 13 *Years* · 8 *Offices* · New *Category Created*
- **Scope** Structural Diagnosis · Competitive Intelligence · Category POV · Positioning Territories · Brand Framework

Copy is verbatim in the source. Three stages covering: the "accounting outsourcing platform"
self-description that left buyers only price to weigh; the insight that an unfamiliar name put
a CFO's own judgment on the line; and the outcome of naming the category, with Phase 2 now
underway with PROWESS.

### 7. Footer — "Make an enquiry"

**Purpose** — the only conversion point on the page.

**Layout — read this carefully, it is the most load-bearing constraint in the build.**

`position:fixed`, `bottom:0`, full width, `z-index:0`, ox blood `#3E000C`,
`overflow:hidden`. Sizing:

```css
min-height: 66vh;    /* a FLOOR */
max-height: 100vh;
/* NO fixed height. NO min-height in px. */
```

The footer **must size to its own content.** An earlier revision pinned
`height:66vh; min-height:430px`, and on short viewports the px minimum won, making the box
smaller than its content needed. Flexbox then shrank the upper block's *box* while its
content stayed put, so the Submit row overlapped the legal bar by 9px. Do not reintroduce a
fixed height.

Inner wrapper: `min-height:66vh`, `display:flex`, `flex-direction:column`, natural flow —
**no `height:100%`, no `justify-content:space-between`** (space-between swallowed the
authored margin above the legal bar and left a 2px gap).
Padding `clamp(30px,3.4vw,48px) clamp(24px,6vw,80px) clamp(22px,2.4vw,32px)`.

**The reveal mechanism** — the footer is fixed *beneath* the scrolling content, which travels
over it. A spacer div (`#footer-reveal`) at the end of the content reserves the scroll
distance that uncovers it. Because the footer's height is now content-derived rather than
known, a **`ResizeObserver` on the footer feeds its measured height into the spacer**, so the
two can never drift apart. Port this — a hardcoded spacer height will desync.

**Upper block** — `max-width:1180px`, centred, `display:flex`, `flex-wrap:wrap`,
`gap:clamp(28px,5vw,72px)`, `align-items:flex-start`, `flex-shrink:0`.

*Left column* (`flex:1 1 400px`, `max-width:580px`):

- **H2** "Make an enquiry" — `clamp(30px,4vw,48px)`, weight 700, `#F7EFEC`
- **Form**, `gap:clamp(16px,1.8vw,22px)`. Two fields, each label + control:
  - Label — mono 11px, `rgba(247,239,236,0.65)`, `letter-spacing:0.18em`, uppercase.
    Text: `*EMAIL`, `*MESSAGE`
  - Control — transparent, no border except `border-bottom:1px solid rgba(247,239,236,0.4)`,
    `border-radius:0`, `padding:10px 2px`, 17px, `#F7EFEC`, `outline:none`.
    Focus: bottom border → `#F7EFEC`, 0.25s
  - Email: `type="email"`, `autocomplete="email"`, placeholder `you@company.com`
  - Message: `<textarea rows="3">`, placeholder `What are you trying to work out?`,
    `resize:vertical`, `min-height:72px`, **`max-height:180px`**, `box-sizing:border-box`
- **Submit row** — `justify-content:space-between`:
  - Validation note, `aria-live="polite"`, mono 11px. Error `#DB3D1D`, success
    `rgba(247,239,236,0.6)`
  - Submit button — `min-height:48px`, `padding:0 clamp(28px,2.6vw,36px)`,
    `border:1px solid rgba(247,239,236,0.5)`, `border-radius:999px`, transparent, 16px,
    weight 500, `#F7EFEC`.
    Hover: ground `#F7EFEC`, text `#3E000C`, 0.3s

*Right column* (`flex:1 1 220px`) — Contact only:

- Eyebrow "CONTACT" — mono 11px, `rgba(247,239,236,0.45)`, `letter-spacing:0.2em`
- `team@nishaan-a.com` — 18px, weight 500, `#F7EFEC`. Hover draws a 1px underline left to
  right over 0.4s via `background-size` on a `linear-gradient` — not `text-decoration`

An "Offices" block was removed from this column deliberately; Mumbai · London lives in the
sidebar.

**Legal bar** — `max-width:1180px`, centred, `margin-top:clamp(32px,3.6vw,52px)`,
`flex-shrink:0`, `justify-content:space-between`, `flex-wrap:wrap`.
Order is fixed and was iterated on — **mark → LinkedIn → Privacy → Terms → copyright**:

1. Ivory wordmark, `height:clamp(22px,2.2vw,30px)`
2. **LinkedIn orb** — 44×44 hit area wrapping a 30×30 rounded clip (`border-radius:9px`).
   Inside, the vendored ThreeUI engine in a sandboxed iframe at its native 56px, scaled
   `0.5357` from origin `0 0`, `pointer-events:none`, and
   **`filter:brightness(2) saturate(1.15)`** — the engine's native blue is too dark against
   ox blood. Links to `https://www.linkedin.com/company/nishaan-a/`, `target="_blank"`,
   `rel="noopener"`
3. Privacy → `#privacy`, 4. Terms → `#terms` — mono 11px uppercase,
   `letter-spacing:0.16em`, `rgba(247,239,236,0.5)`, 44px min hit height
5. `© 2026 Nishaan-a. All rights reserved.` — mono 11px, `rgba(247,239,236,0.4)`

---

## Interactions & behaviour

### Hero wordmark assembly

The brief this went through several revisions to satisfy: *particles must depict entropy,
starting outside the frame and outline of the typeface, converging from thousands of
directions like puzzle pieces; and once formed, the logo must be clean, solid and frozen —
no particle texture, no morph or transition afterward, no pointer interaction.*

**Seeding** (`build()`)

1. Draw the mark to an offscreen canvas at display size, read `getImageData`
2. Choose the sampling step from a **particle budget**, not a dimension:
   `BUDGET = clamp(9000, (W*H)/42, 30000)`; step up from 1 until the candidate count fits.
   *This matters:* an earlier version gated on `dw > 760 ? 3 : 2`. Cropping the asset to its
   ink box dropped `dw` to 249, which silently selected the densest sampling exactly when the
   mark was largest — 4fps. Budget-based selection cannot regress that way.
3. Every opaque pixel above alpha 130 becomes a shard whose **target** is that pixel, and
   whose **start is random across the whole viewport plus 30% padding on every edge** — so
   shards also fly in from offscreen. Each gets a random launch angle, a speed of 0.4–2.2, and
   a `lag` of up to 0.55s so the field arrives as a swarm rather than a synchronised sweep.

**Per frame** (`draw()`) — two passes, which is the whole trick:

- **In flight** — drawn straight onto the visible canvas as raw ivory grain
  (`rgba(247,239,236,0.9)`), batched into a single `Path2D` + one `fill()`. Visible
  anywhere on screen, so the entropy reads.
- **Landed** (within 2px of target) — stops being drawn as a shard. Instead it fills a rect
  into an offscreen **coverage mask**. The real logo bitmap is then drawn into a second
  offscreen canvas, `globalCompositeOperation='destination-in'` clips it to that mask, and
  the result composites onto the visible canvas.

So a shard doesn't morph into logo — it *becomes* logo the instant it seats. The mark fills
with its own real ink progressively, and there is never a "particle version" of the logo to
transition away from.

Per-shard integration: `t = clamp((elapsed - 0.35 - lag) / 2.5)`, smoothstepped;
spring `k` ramps 0.004 → 0.079; damping 0.94 → 0.88; a pre-arrival wobble of
`(1-ease) * 18px` decays to nothing.

**Handoff** — when `home >= 0.999` **and** the worst remaining shard is within ~1.4px
(or a 6.5s failsafe), `marked` flips: canvas opacity → 0, static `<img>` opacity → 1. Because
the canvas already equals the asset at that moment, the swap is imperceptible. The rAF loop
stops 80ms later and all buffers are released.

**After handoff the mark is frozen.** No pointer interaction, no drift, no residual
animation. An earlier revision had a cursor-swirl repulsion field; it was removed.

**Perf guards**

- Loop parks when the hero leaves the viewport (`IntersectionObserver`) and when the tab is
  hidden (`visibilitychange`)
- Trig is skipped entirely once `wobble` decays — it was pure waste
- The static `<img>` is `.decode()`d up front so the swap can't stall
- `prefers-reduced-motion`: skip the whole animation, set `marked` immediately

Measured after this work: **73fps** on the settled hero, **106fps** at the footer, versus 4fps
before.

### Header scroll direction

Tracks `window.scrollY` on a passive listener. Retreats (`translateY(-100%)`, opacity 0)
when scrolling **down** past 120px; returns when scrolling **up**. A **6px dead zone** on the
delta prevents flicker on trackpad jitter. Transition
`transform 0.55s cubic-bezier(.22,1,.36,1), opacity 0.4s`.

### Sidebar

Toggle sets `navOpen`. Panel slides on `transform 0.5s cubic-bezier(.22,1,.36,1)`.
Items fade and rise from `translateY(22px)` with an **80ms stagger** (0.08s / 0.16s / 0.24s).
Closes on: item click, close button, scrim click.

**`Contact` needs special handling.** `#contact` is the *fixed* footer, so it is not a
scroll target — a plain anchor is a dead link. Its handler calls `preventDefault()` and
smooth-scrolls to `document.documentElement.scrollHeight`, since reaching the document end is
what uncovers the footer.

### Case study reveal

`IntersectionObserver` at `threshold:0.15` on `#about` and `#work`. On first intersection
the region latches revealed (never re-hides). Stages fade from `translateY(26px)` with a
**120ms stagger** across Challenge / Shift / Outcome, then Scope pills at 500ms.
Transition `opacity 0.85s ease, transform 0.85s cubic-bezier(.22,1,.36,1)`.

### Enquiry form

Client-side only, no backend. On submit:

1. `preventDefault()`
2. Validate email against `/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/` → *"Enter a valid email address."*
3. Require a non-empty trimmed message → *"Add a short message."*
4. On pass, open a `mailto:` to `team@nishaan-a.com` with subject
   `Enquiry from <address>` and the message plus a `— <address>` signature as the body.
   Note reads *"Thanks — sending to the team."* and both fields clear.

Typing in either field clears the note. Errors render `#DB3D1D`, success
`rgba(247,239,236,0.6)`.

**When porting, replace `mailto:` with a real endpoint** — it is a prototype stand-in. Keep
the validation copy and the `aria-live="polite"` note region.

### Responsive

Every size is a `clamp()`; there are no media queries. Verified 390px → 1920px.
All hit targets ≥44px. `overflow-x:clip` on body (**not** `hidden` — `hidden` turns body
into a scroll container in some engines and broke programmatic scrolling).
`document.documentElement.lang = 'en-GB'` is set on mount, since `hyphens:auto` is inert
without a declared language.

---

## State management

Local component state, no store needed.

| Key | Type | Purpose |
|---|---|---|
| `navOpen` | bool | Sidebar open |
| `hdrHidden` | bool | Header retracted |
| `marked` | bool | Hero settled → static img replaces canvas |
| `footerH` | number | Measured footer height, feeds the spacer |
| `plDone` | bool | Preloader finished (or skipped from sessionStorage) |
| `enq` | string | Email input |
| `msg` | string | Message input |
| `enqNote` | string | Validation message |
| `enqBad` | bool | Note is an error, not a success |

Non-reactive instance fields (deliberately outside state — they change per frame or per scroll
event and must not trigger renders): `_sp` scroll progress, `_lastY` last scroll position,
`_revealed` latched reveal map, `_settled` handoff latch, `_live` rAF running, `_raf`
frame handle.

**Data fetching: none.** The site is fully static.

**Cleanup on unmount** — scroll listener, `visibilitychange` listener, two
`IntersectionObserver`s, the `ResizeObserver`, the preloader timeout, the rAF handle, and the
canvas pointer listeners. All are torn down; mirror this in the port's effect cleanup.

---

## Design tokens

### Colour

| Token | Hex | Use |
|---|---|---|
| Ox Blood | `#3E000C` | Hero ground, footer ground |
| Ivory | `#FEFEEC` | Body ground — about, case studies, sidebar |
| Ink | `#231F20` | Body and heading type on ivory |
| Paper | `#F7EFEC` | Type on ox blood; in-flight particle grain |
| Lemon | `#FFE20B` | Wordmark, "nishaan-a" in the About H2, rules, close icon |
| Tangerine | `#DB3D1D` | Single accent — validation errors only |

Derived alphas, used consistently:
`rgba(35,31,32,0.86)` body on ivory · `0.5` meta · `0.45` eyebrows · `0.22` pill border ·
`0.14` section rules · `rgba(247,239,236,0.65)` labels on ox blood · `0.5` legal links ·
`0.4` field underline, copyright.

**Hard rule: lemon is never used for running body copy** — it vibrates on dark grounds at
paragraph sizes. Body text is always ivory or ink.

### Type

- **Display / headings** — ITC Avant Garde Gothic Pro: Bold 700, Medium 500, Book 400.
  Stack: `'ITC Avant Garde Gothic Pro', 'Century Gothic', 'Questrial', 'Poppins', sans-serif`
- **Labels, metrics, eyebrows** — Source Code Variable.
  Stack: `'Source Code Variable', 'Source Code Pro', 'IBM Plex Mono', ui-monospace, monospace`

| Role | Size | Weight | Notes |
|---|---|---|---|
| H2 section titles | `clamp(30px,4vw,48px)` | 700 | `line-height:1.08`, `letter-spacing:-0.015em` |
| H3 case names | `clamp(27px,3.5vw,46px)` | 700 | `line-height:1.06`, `letter-spacing:-0.022em` |
| H4 stage subheads | 22px | 700 | `line-height:1.3` |
| Body | 18px | 400 | `line-height:1.62`, justified, `hyphens:auto` |
| About body | `clamp(19px,1.9vw,23px)` | 400 | `line-height:1.55`, justified |
| Meta primary | `clamp(15px,1.35vw,17px)` | 700 | |
| Meta secondary | `clamp(14px,1.2vw,16px)` | 400 | |
| Mono labels | 11px | 400–500 | `letter-spacing:0.18em`, uppercase |
| Mono micro | 10px | 400 | `letter-spacing:0.1em`, uppercase |

The hierarchy is strictly descending — H2 > H3 > H4 > body. An earlier revision had case
names at 64px against 52px section titles, which inverted H2 and H3; it was corrected.

**Body copy floor is 17px**, `line-height` 1.6 minimum.

### Spacing

Fluid throughout. Section padding `clamp(56px,7vw,96px)` block /
`clamp(24px,6vw,80px)` inline. Content max-width **1180px**. Column gap
`clamp(28px,5vw,72px)`. Form gap `clamp(16px,1.8vw,22px)`. Pill gap 10px.
Legal bar clearance `clamp(32px,3.6vw,52px)`.

### Shape

- Pills and buttons: `border-radius:999px`
- LinkedIn orb clip: `border-radius:9px`
- **Metric cells are square-cornered** — that is what makes the grid read as data
- Field controls: `border-radius:0`, bottom rule only
- Rules and borders: `1px`
- **No shadows anywhere except the case-card hover** `0 12px 40px rgba(0,0,0,0.2)`
- No gradients, except the `background-size` underline mechanic

### Motion

| Curve | Use |
|---|---|
| `cubic-bezier(.22,1,.36,1)` | Panel slides, reveals, header |
| `ease` | Opacity, colour |
| `linear` | Per-frame canvas only |

Durations: 0.25s controls · 0.3s buttons · 0.35s scrim · 0.4s underline ·
0.5s panel · 0.55s header · 0.7s preloader out · 0.85s reveals.
Staggers: 80ms nav items · 120ms case stages.

Everything respects `prefers-reduced-motion`, which collapses durations to 0.001ms and skips
the particle assembly entirely.

---

## Assets

All under `public/`.

| File | What it is |
|---|---|
| `brand/logo_ivory_crop.png` | Wordmark, ivory. Hero mark + footer legal bar |
| `brand/logo_lemon_crop.png` | Wordmark, lemon. Alternate colourway |
| `brand/monogram_lemon_crop.png` | Monogram, lemon |
| `vendor/brand-orb-linkedin.html` | ThreeUI `BrandOrbs`, LinkedIn variant |

**All brand PNGs are cropped to their ink bounding box.** The originals carried ~82% transparent
padding, which made every fit calculation size the padding rather than the mark — the hero
looked small no matter what the CSS said. If you re-export from source, crop to ink or the
particle seeding and the `max-height` fits will both be wrong.

**`brand-orb-linkedin.html`** was extracted verbatim from `MengTo/threeui@main`
(`src/shaders/brand-orbs/BrandOrbs.tsx` + `sources/brand-orbs-v2.html`) and assembled the
way the component's own `buildFocusedDocument()` does it: `data-mode="linkedin"`,
`data-size="56"`, dark mode, plus the speed-control shim. It is Canvas 2D, self-contained,
and mounted in a sandboxed iframe. **Do not redraw it** — port the file as-is.

It emits one empty console entry (`[error] {}`, no message or stack) from the sandbox
boundary. The orb renders and animates correctly; this is a cross-origin artefact, not a
failure. Inlining it as a canvas rather than an iframe would remove it.

**Not supplied — you will need these:**

- `.woff2` for **ITC Avant Garde Gothic Pro** (Bold, Medium, Book) and
  **Source Code Variable**. Until they are added as `@font-face`, Century Gothic stands in.
  Century Gothic has no Medium, so weight 500 renders as 400 — which is why H4 subheads are
  currently 700 rather than the intended 500. **Once the real binaries land, move H4 back to
  500.** The rest of the scale is already correct.
- No photography or illustration is used anywhere in this design.

---

## Files

```
Nishaan-a — Variant C.html          Standalone compiled build. Open directly, no server.
source/
  Variant C - Instrument.dc.html    The design source. Template + logic in one file.
  support.js                        Runtime helper the source loads.
public/
  brand/*.png                       Brand marks, cropped to ink.
  vendor/brand-orb-linkedin.html    ThreeUI BrandOrbs engine.
README.md                           This document.
```

Read `source/Variant C - Instrument.dc.html` for the authoritative markup and logic. The
standalone `.html` is a compiled artefact — reference it to see the design running, but do
not treat it as the source of truth.

---

## Known gaps

1. **Font binaries** — see *Assets*. Blocks the intended three-weight system.
2. **Booking flow removed** — an earlier revision had a Calendly modal
   (`calendly.com/nishaan-a/30min`, a placeholder). It was replaced by the enquiry form. If
   booking returns, a real scheduling URL is needed.
3. **Enquiry form has no backend** — currently `mailto:`. Needs a real endpoint.
4. **`#privacy` and `#terms` are placeholders** — no such pages exist yet.
5. **Crowd silhouette never built** — a background treatment behind the hero mark was
   specified, requiring the openpeeps sprite sheet (`all-peeps.png`, 15×7 walking figures).
   The asset was never supplied.
6. **Variants A and B** exist in the project on an older build and were not brought up to this
   spec. Variant C is the direction.
