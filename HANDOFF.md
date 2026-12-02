# Handoff — Nishaan-a home page rebuild

The design lives in `Nishaan-a Home.dc.html` (single file, no build step — open it in a
browser to see the target). This document is the port instruction for Claude Code.

## What changed vs. `main`

**Removed from the home page.** `Chakravaat`, `Philosophy`, `IndustryAgnostic`,
`Methodology`, `Thinking`. Delete the components and their imports in `app/page.tsx`.
Also drop `Research` from `footerNav` in `lib/site.ts`.

**New page order.** Hero → About (pinned statement) → Who we are → Client chapters → Contact.

**`homeSections` in `lib/site.ts`** becomes `about`, `practice`, `clients` only — the nav
chapter indicator should follow the sections that still exist.

**Score.** `NishaaScore` is no longer a section inside `StrategicStatement`. It becomes a
fixed right-hand panel component (`components/score/ScorePanel.tsx`), closed by default,
with a vertical tab handle. Rebuild it as real JSX rather than the current
`innerHTML` injection — the string-injected `<style>` block currently leaks `:root`
variables into the whole document.

**Booking.** All "Start a conversation" CTAs become "Book a meeting" and open a modal
(`components/shared/BookingDialog.tsx`) containing an inline Calendly embed, a
pre-filled Google Calendar link, and a webmail-aware "Send an email" action.

## Port notes, in priority order

1. **Motion belongs in framer-motion, not the hand-rolled scroll engine.** The design file
   uses one `requestAnimationFrame` loop because it has no framer-motion. In the repo, use
   `useScroll` + `useTransform` against each section ref. The tokens in `lib/motion.ts`
   already match: `EASE` is the same `[0.22, 1, 0.36, 1]`.
   - Hero: `translateY(0 → -54px)` over `['start start', 'end start']`. No opacity fade,
     no blur.
   - About: pinned 200svh section, `position: sticky` inner. Word-level reveal driven by
     scroll progress, each word `translateY(105% → 0)` and `opacity(.15 → 1)`, staggered
     by index across the first 75% of progress.
   - Clients: pinned 290svh, three chapters cross-fading on `floor(progress * 3)`, with a
     three-segment progress rail and an `NN / 03` counter.

2. **No blur anywhere.** `filter: blur()` was removed on the client's explicit instruction.
   `lib/motion.ts` variants (`reveal`, `revealSoft`, `word`, `line`, `imageReveal`,
   `pageTransition`) all still carry blur — strip it from each.

3. **The monogram is two ink blobs, and the PNG is mostly transparent margin.**
   The ink sits at x 37–63%, y 31–69% of `monogram_ivory.png`. The design file crops to
   that box (container `aspect-ratio: 364/443`, each image `width:385% height:263%
   left:-142% top:-81.6%` inside an `overflow:hidden` span) so the set size is the visible
   size. Blob A is `clip-path: inset(0 51.8% 0 0)`, blob B `inset(0 0 0 48.2%)`.
   Three behaviours:
   - **Entrance** — CSS `@keyframes na-ink`: falls from `translateY(-52%) scale(.12)`,
     splats to `scale(1.22,.68)` at 52%, rebounds, settles. The two blobs land 140ms apart.
     Keep this as CSS with `animation-fill-mode: both` — do NOT drive it from
     `requestAnimationFrame` or `setTimeout`. A tab that loads hidden freezes both, and the
     hero stays permanently invisible. This bug was hit three times; the CSS form is the fix.
   - **Diffuse / re-fuse** — pointer proximity within 2.4× the mark's width pushes the blobs
     apart along the pointer vector, scales them oppositely and drops opacity to .68,
     easing back over 620ms when the pointer leaves.
   - **Ink** — an overlay canvas. The nib starts dry; touching the mark charges one second
     of ink, which feathers off the pointer (a wet core plus a wider fainter halo, drying
     over 1s) and spends by distance travelled, capped so a single pointer event cannot
     drain it. Nothing draws anywhere else on the page.

4. **Background.** The canvas draws five large drifting ink plumes in `lighter` composite —
   radial gradients from ivory through a red mid-stop to transparent, each on its own
   two-frequency path with a parallax factor. No dot grid, no gradients in CSS.

5. **Score data contract.** The panel renders all eight categories from
   `nishaana-score-worker.js` with the real weights (sound 10, archetype 12, narrative 13,
   culture 12, meaning 15, engineering 13, visual 10, strategic 15) and the real verdict
   bands. The design file's `localScore()` is a fallback for when the worker is
   unreachable — in production, show an error instead.

6. **Free-score cap.** Three reads per visitor, counted in `localStorage` under
   `na-score-credits-v1`, shown as "N of 3 free scores left" with tick marks. At zero the
   input is replaced by the conversion block and its Book a meeting button. This is
   client-side only and trivially bypassed — if the cap matters commercially, enforce it in
   the worker (IP or cookie, via KV).

7. **One-time nudge.** Past 85% of the first viewport, the panel leans out 80px at half
   opacity for 4.2s, once per visitor, remembered under `na-score-nudged`.

8. **Accessibility already handled in the design — keep it.** The booking dialog traps Tab,
   closes on Escape, focuses its first control on open and restores focus to the trigger on
   close. Escape also closes the Score panel.

## Blockers that need a human

- **Worker CORS.** `ALLOWED_ORIGIN` in `nishaana-score-worker.js` is a single origin,
  `https://surajpandey727-afk.github.io`. Any other origin gets rejected. Replace with an
  allow-list and add `Vary: Origin`:

  ```js
  const ALLOWED_ORIGINS = [
    "https://surajpandey727-afk.github.io",
    "https://nishaan-a.com",
    "https://www.nishaan-a.com",
    "http://localhost:3000",
  ];

  function corsHeaders(origin) {
    return {
      "Access-Control-Allow-Origin": ALLOWED_ORIGINS.includes(origin) ? origin : ALLOWED_ORIGINS[0],
      "Access-Control-Allow-Methods": "POST, OPTIONS",
      "Access-Control-Allow-Headers": "Content-Type",
      "Vary": "Origin",
    };
  }
  ```

- **Calendly URL is a placeholder.** `https://calendly.com/nishaan-a/30min` will 404.
  The real team scheduling link is needed before this ships.

- **Fonts.** ITC Avant Garde Gothic Pro binaries are still absent from `public/fonts`.
  The design file falls back to Jost from Google Fonts; the repo falls back to Century
  Gothic. Neither is the brand face.

## Deploy

`.github/workflows` already holds the Pages workflow. Once the port is committed to `main`
it publishes to https://surajpandey727-afk.github.io/Nishaan-a/ on its own. Check that
`next.config` `basePath`/`assetPrefix` still resolve `/Nishaan-a` for the new assets.


## Score context (added after the first port draft)

The panel now posts `{ name, context }`. `context` is a free-text phrase captured as the
second half of a sentence ("Score _a name_ for _a UK fintech, pre-launch_") rather than a
dropdown. Without it the engine scores blind, which is why real brands came back weak —
"Apple" is weak for a fruit vendor and exceptional for a computer company.

Worker changes in `nishaana-score-worker.js`:

```js
// in the body parse
const context = (body.context || "").trim().slice(0, 160);

// in the user message
messages: [{
  role: "user",
  content: context
    ? `Score this name: "${name}"\nIt is for: ${context}`
    : `Score this name: "${name}"\nNo category context was given.`,
}],
```

And add to `SYSTEM_PROMPT` after the CATEGORIES block: when context is supplied, score every
measure against that context — archetype fit, cultural resonance, meaning and strategic fit all
depend on it, and a name that is weak in the abstract may be strong in its category. When no
context is given, say so in the summary and score structural properties only, without
penalising the name for category ambiguity.

## Monogram splash

The drop now throws eight satellite droplets (four per blob, sited on each blob's centre of
mass) that arc out and are drawn back in by surface tension — `@keyframes na-splash`, driven
by per-droplet `--dx`/`--dy` custom properties, fired 0.42s and 0.56s after the drop starts so
each cluster lands with its own blob. Both marks re-drop whenever they leave the viewport and
return; on a return visit the first sighting is already settled.
