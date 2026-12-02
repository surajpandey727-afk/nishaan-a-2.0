# Parity pass 3 — what changed

Source of truth: your spec and the deployed screenshot. `C:\ZONED\…\nishaan-a-site` cannot be reached from this environment.

## Fixed (was → now)
- **Shell:** the About and Case Studies content was 1300px wide with one padding. Now the 1300px outer wrapper (clamp(20,4vw,40) padding) sits around a 1180px `.inner` (clamp(24,6vw,80) padding), giving a 1020px column at 1440. New pages use the same `.inner`.
- **About:** was 19–23px ragged text with no top rule. Now border-top, clamp(56,7vw,96) / clamp(28,3.5vw,48), body clamp(15,1.3vw,18) justified with hyphens.
- **Case Studies:** H2 margin is now clamp(28,3vw,44). Section padding is clamp(28,3.5vw,48) / clamp(64,8vw,110).
- **Accordion header:** title and meta were stacked. At ≥768px they now sit in one row (gap clamp(20,3vw,48)), and the band is about 110px tall.
- **Accordion open/close:** was mount/unmount. Now a `grid-template-rows` 0fr→1fr transition, 0.55s on the shared curve.
- **Body:** padding clamp(20,3vw,40) clamp(20,3vw,40) clamp(32,4vw,56), gap clamp(32,4vw,48). All width caps on paragraphs are removed.
- **Section labels:** SCOPE and CHALLENGE/SHIFT/OUTCOME/STRATEGY/IMPACT were inconsistent. They are now the same: display 500, ox-blood, 0.12em, uppercase, clamp(15,1.4vw,18).
- **Dividers:** each content block now has a 1px rgba(35,31,32,.1) top rule and clamp(24,3vw,36) top padding.
- **Metric value / label:** the fonts were swapped. Value is now mono clamp(17,1.8vw,24) 700; label is display clamp(9,.78vw,11) at .42 alpha. Cards: 8px gap; grid minmax(min(240px,100%),1fr) with gap clamp(14,1.6vw,22).
- **Counter:** rolling digit columns are replaced by a 2000ms count-up on open. It only runs on $284K→$714K, Over 150%, ~98% and 0→1. New, UK, Tech Infra and B2B→B2B+B2C never animate.
- **Pill B (scope):** was a grey 1px ink pill with no hover. Now a 1.5px ox-blood border, ox-blood 700 text, clamp(12,1.05vw,13), 9px 17px, a resting shadow, and on hover it fills ox-blood with ivory text and lifts −2px over 0.3s. The same pill is used on every tag-like link on the new pages.
- **Pill A (meta tag):** unchanged. Outline, 3px radius, currentColor, no hover, plus the mobile variant.
- **Arrow:** → glyph rotated 90° when open. Colour goes from .3 ink to ivory when lit.
- **Sidebar:** the flood was missing, the hover was an underline, and only 2 items animated. Now the row flood is on **all 5** links, and every link has the staggered entrance (.08 / .16 / .24 / .32 / .40s). AnimatedContent and GSAP are removed (your "no animation library" rule).
- **Footer:** the email now has a paper-colour underline that grows on hover. Legal links, eyebrow and copyright are at .52 alpha. The Explore column I had added is gone.
- **Links:** `a:hover` is now tangerine #DB3D1D.

## Reveal + hover coverage
| Element | Reveal | Hover |
| --- | --- | --- |
| About Us H2 / body | a / b | — |
| Case Studies H2 | a | — |
| CHUK, Valuecent, P&O rows | c (0, .12, .24s) | row flood |
| Scope pills (all pages) | — | Pill B lift |
| Metric cards | — | tilt + glow + shadow |
| What We Do H2 (home) | a | — |
| Growth / Research / Brand / AI rows (home) | c (stagger) | row flood |
| Insights H2 (home) | a | — |
| Research & Perspectives row (home) | c | row flood |
| Testimonials H2 / figure | a / b | — |
| Sidebar: About, What We Do, Case Studies, Insights, Contact | d (stagger) | row flood |
| What We Do page H1 / intro / H2 | a / b / a | — |
| WWD category blocks | c | service rows: row flood; Explore: Pill B |
| Category page H1 / intro / H2s | a / b / a | — |
| Category service blocks | c (stagger) | — (not links) |
| Category related-case rows | c | row flood |
| Other practices links | — | Pill B |
| Case Studies page H1 / intro / entries | a / b / c | pills: Pill B; cards: tilt |
| Case page H1 / meta / sections | a / b / c | services: Pill B |
| Related projects rows | c | row flood |
| Insights page H1 / intro / H2s | a / b / a | — |
| Article-template row + slots | c | row flood |
| Footer email | — | underline grow |

## Not verified here
The preview pane is about 910px wide, so the 1440px figures (1020 / 940 / 171×35 / ~110px) are worked out from the CSS, not measured.
