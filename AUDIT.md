# nishaan-a — Multi-page extension: audit & review

## 1. Audit
**Live site (nishaan-a.com)** — single page: header (monogram · About · Case Studies · Contact), particle-assembled logotype hero with "Before the Brief" strap and visually-hidden H1 "nishaan-a — Evidence before positioning ships. Mumbai, India.", About Us, Case Studies (CHUK, Valuecent, P&O — metrics, scope, Challenge/Shift/Outcome), Make an enquiry footer (Email, Message, Submit), LinkedIn, Privacy, Terms.

**Repository (surajpandey727-afk/Nishaan-a@main)** — Next.js App Router + Tailwind + framer-motion + Lenis. It is *behind* the live site: home composition, case studies (Vete / Naacho / Clutch) and nav (About / Methodology / Case studies / Insights) no longer match production. Routes `/case-studies/[slug]`, `/insights/[slug]`, `sitemap.ts`, `robots.ts` already exist and can be reused. The local folder `C:\ZONED\Nishaan-a\Final Website` was not reachable from this environment — the live site was treated as the source of truth.

**Design system kept**: Ox-blood #3E000C, Ivory #F7EFEC / paper #FEFEEC, ink #231F20; ITC Avant Garde Gothic Pro (Book/Medium/Bold, Century Gothic fallback), Source Code for labels; 1180px measure; hairline rules at 14% ink; pill scope tags; cubic-bezier(.22,1,.36,1).

**Risks**: repo/live drift; font binaries not in repo; CHUK "Over N% YoY" figure is a rolling counter on live — shown here as "Over 150%" (derived from $284K → $714K) and needs confirmation; GitHub Pages workflow implies static export (needs `trailingSlash: true` + `generateStaticParams` for direct refresh).

## 2. Routes (prototype uses `#/path/`; production uses real paths)
/ · /what-we-do/ · /what-we-do/{growth-strategy, customer-market-research, brand-strategy, ai-data}/ · /case-studies/ · /case-studies/{chuk, valuecent, po}/ · /insights/ · /insights/article-template/ (noindex) · /about → /#about · /contact → enquiry footer.

## 3. Components
Reused: header/scroll-hide behaviour, particle hero, About, case-study content, enquiry footer, LinkedIn orb.
New: service category template, case study template (12 sections), insights landing, article template, logo marquee, testimonial slot, breadcrumbs, per-route SEO head (title, description, canonical, OG, robots, JSON-LD Organization / BreadcrumbList / Service).
React Bits (official source, `vendor/react-bits/`): **AnimatedContent** on What We Do + Insights nav items only (mount trigger, 14px rise, 0.7s, reduced-motion aware). **DitherVeil** on every new illustration (Floyd–Steinberg, ox ink / ivory paper). `*.runtime.jsx` files only swap import/export lines for browser globals; component bodies are verbatim.

## 4. Outstanding placeholders
Intro copy on What We Do, each category, Case Studies, Insights; every service description; case "Project overview" and "Strategic approach"; all testimonials; client/partner logos; featured research + article slots; meta descriptions beyond structural ones.

## 5. Visual assets
`assets/illustrations/*.png` — nine provisional studies (topography, distribution network, segmentation map, positioning territories, data lattice, market signals, CHUK tableware, Valuecent corridors, P&O glass). **Provisional** — to be replaced once visual references arrive (brief §14E).

## 6. Decisions needing approval
1. CHUK YoY figure. 2. Case Studies nav now points to /case-studies/ (home section unchanged). 3. Home additions placed after Case Studies: logos → What We Do → Testimonial → Research & Perspectives. 4. No separate /contact page — redirect to enquiry. 5. Illustration direction pending references. Nothing deployed.
