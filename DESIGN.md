# Jumex AI Fleet Public Front Door

## 0. Direction
Dark, technical, sovereign — and now concrete. The first viewport is the dream rack: current-generation accelerators behind glass in a Calgary office, the downtown skyline at dusk, copy on the dark left third. The terminal voice — `$` prompts, status lines, log-numbered sections, system metadata — still structures everything a visitor reads. The memorable moment is the machine room made real: a working room you can see into, not a diagram of one.

The 2026-12-05 redesign applies the **Jumex AI Fleet** brand kit (`fleet-control/brand/`): the inline `>J` mark replaces the text tile, the identity is `Jumex AI Fleet` (never `Jumex AI` alone in a new lockup), and the front door carries a four-tier **hardware continuum** — edge, desktop/workstation, multi-GPU, enterprise racks — with reference builds separated from scoped engineering and consulting engagements. Photography now carries the hardware story: a dusk hero rack, an eight-accelerator close-up, and a glass-walled Calgary office. The business front is home/small business, industrial/manufacturing, and finance across AB + BC. `backroom.html` carries the dev log, private projects, and the campaign desk.

## Page map
| Page | Role |
|---|---|
| `index.html` | Front door: hero photograph, three verticals, hardware continuum, fleet, work, field notes, contact |
| `services.html` | Offer, audience, process, ownership, engagement ladder, reference-vs-scope panel, office photograph |
| `hardware.html` | Four-tier continuum, reference builds, rack photograph, comparison table, build standard |
| `backroom.html` | Dev log, private projects, campaign content matrix (drafts only) |
| `sandbox.html` | Live guarded chat + interview + lead capture |
| `contact.html` | Live contact contract |
| `apt.html` | BEE INC sub-brand exception (§6) |

## 1. Tokens
| Role | Token | Value | Usage |
|---|---|---|---|
| Deep surface | `--ink-950` | `#0a0a0f` | Page ground, image letterbox |
| Scene mid-tone | `--ink-900` | `#12121a` | Raised surface under images and deep panel shading |
| Raised panel | `--ink-850` | `#16161f` | Project panels and contact band |
| Border | `--line` / `--line-strong` | `#222` / `#2a2a33` | Hairlines and focus states |
| Primary text | `--text` | `#e0e0e0` | Headings and essential copy |
| Secondary text | `--muted` / `--dim` | `#999` / `#9a9a9a` | Supporting copy and metadata |
| Signal | `--cyan` / `--green` | `#00d9ff` / `#00ff88` | Links, status, rules, focus |
| Accent | `--signal` | `linear-gradient(110deg, #00d9ff, #00ff88)` | Wordmark and selected display text only |

## 2. Typography
- Display: Space Grotesk, 600–700, tracking ≥ -0.035em; fallback `system-ui, sans-serif`.
- Body: Inter, 400–600; fallback `system-ui, sans-serif`.
- Technical: JetBrains Mono, 400–600; fallback `'Courier New', monospace`.
- Scale: 9–11px micro labels (terminal metadata), 12px labels, 14–16px body, 17–21px lead, `clamp(52px, 8vw, 96px)` hero display, `clamp(36px, 5vw, 60px)` section display, `clamp(24px, 3vw, 34px)` panel headings. Body measure 65–75ch. Wide tracking (0.08em; 0.14em on scene tags) only on short uppercase labels.

## 3. Layout, motif & primitives
- 4px base grid; max content width 1160px; responsive gutters 20–32px.
- Content sits on tonal scrims: section gradients from rgba(10,10,15,.6) to .9; the hero photograph carries a 100° copy-side scrim (.94 to 0 across the left-to-right axis) and a near-opaque vertical scrim at ≤720px. Text over the photograph keeps AA contrast; the photograph never carries information alone.
- Mono eyebrows, square terminal mark, thin signal rules, status dots, corner tags on panels (`PROJECT / 001 · …`) and explicit system metadata establish the fleet-ops language. Section log numbers (01 / …) are the machine-room's ordering.
- Footer watermark: every fleet page carries the brand-kit `>J` mark inline in the footer at 25% opacity beside the brand line (`aria-hidden`, decorative). It is the kit's §6 watermark rule applied to the web surface; it never sits over body text and does not appear on evidence screenshots.
- Cloud copy policy: write `local-first`, `no cloud by default`, or `cloud only on your written instruction`. Never write an unqualified `no cloud` / `0 cloud` — the on-device rules permit a cloud model only on the customer's explicit written instruction, and fleet memory uses cloud go-lanes.
- Primitives: header/brand lockup (inline brand-kit `>J` SVG tile, `Jumex AI Fleet` with `Jumex` on the signal gradient and `AI Fleet` in text white, sticky scrim bar); status line (mono eyebrow, green live dot); hero CTA row (solid + ghost buttons, `↗` external / `↓` anchor); stat strip (4 capability cells, tabular numerals: 1M token context / on-prem / 24/7 monitored / local-first); service strip (3 linked cards: mono service tag, display heading, one-line copy, green mono price line); **hardware tier card** (mono `TIER / NN` plus a status chip, display heading, one-line copy, mono meta; links to the matching `hardware.html` anchor); **status chip** (green `REFERENCE`, cyan `SCOPED`, dim `CONSULTING` — the text label always carries the meaning, never colour alone; a scoped tier is never styled as a reference build); **photo panel** (full-bleed `<figure>`: image with explicit width/height, `object-fit:cover`, mono caption on ink-950; hero eager with `fetchpriority="high"`, below-fold `loading="lazy"`); agent roster (5 rows, hover signal line); project panel (corner tag + eyebrow + heading + copy + external CTA); offer panel (same corner-tag anatomy on services.html, with a checklist and a mono price block); step list (numbered onboarding rows); engagement table (responsive wrapper, mono numerals); campaign matrix table (platform × vertical × format, `data-label` cells on mobile); field-note entry (green mono rule name + date + body at 68ch, hairline separated); contact band/footer. Panels use tonal elevation and 1px borders. Radius: 2px controls, 4px panels.

## 4. Photography (img/)
- Three local JPGs, no external image host: `hero-rack.jpg` (1527×654) carries the index hero — a private AI rack beside a Calgary office window at dusk, Calgary Tower in frame, the left third dark for copy; `rack-detail.jpg` (1333×750) opens `hardware.html` — an eight-accelerator close-up with the skyline in bokeh; `office-view.jpg` (1527×654) sits under the `services.html` proof band — a glass-front rack, desks, and the downtown skyline at golden hour.
- Policy: the photographs are illustrative reference builds of the dream rack, not a claimed customer site or a claim of ownership. Alt text describes the picture; it never invents a customer, a benchmark, a facility or a deployment. Copy over a photograph always sits on a scrim.
- Implementation: explicit `width`/`height` on every `<img>`; `object-fit:cover` with a deliberate `object-position`; hero eager and `fetchpriority="high"`, below-fold images `loading="lazy"`; JPEGs kept under ~450 KB (2026-12-05, after re-encode: hero 328 KB, rack-detail 252 KB, office-view 248 KB). Re-encode to WebP only if a build step is ever allowed.
- `js/fleet-scene.js` and `vendor/three.js` remain in the repo but are **not loaded by any page** since 2026-12-05; the hero is a photograph now. Keep them archived for a possible future scene; remove only on a Chair decision.

## 5. Accessibility & motion
WCAG 2.2 AA target. Skip link, landmarks, one `main`, named nav, semantic headings, keyboard-visible cyan focus outline, touch-safe links (nav wraps to its own row ≤560px), and no information conveyed by colour or by the photograph alone. `prefers-reduced-motion` removes pulse, hover transforms and smooth scrolling; the hero photograph is static. Browser surfaces (selection, scrollbar, caret) themed from the palette. No theme toggle: dark is the identity.

## 6. Sub-brand exception — BEE INC (apt.html ONLY)
Sanctioned 2026-10-10 (critique verdict: intentional warm consumer sub-brand, previously undocumented drift). Scope is strictly `apt.html`; no other page may use these tokens. NEVER restyle apt.html to the fleet-ops cyan/green system — the warm world is the approved direction for this page.
| Role | Token | Value | Usage |
|---|---|---|---|
| Deep surface | `--bg` | `#0f1419` | Page background (radial amber glow to `--bg`) |
| Panel | `--surface` | `#1a222d` | Cards and chat panel |
| Signal | `--amber` / `--honey` | `#f5b942` / `#e8a317` | Brand, CTAs, user bubbles, toggle |
| Primary text | `--text` | `#e8edf4` | Headings and essential copy |
| Secondary text | `--muted` | `#9aa8bc` | Supporting copy |
| Border | `--line` | `#2d3a4d` | Hairlines |
| Type | Segoe UI stack | `"Segoe UI", system-ui, -apple-system, sans-serif` | BEE INC voice, not fleet-ops Mono |
| Radius | 10–12px | cards `12px`, bubbles `10px`, toggle `50%` | Consumer-soft, not the 2–4px fleet panels |
| Mark | 🐝 emoji + "by Jumex.org" byline | header + back-link `← Jumex AI` to `https://www.jumex.org` | Sub-brand anchored to the main site |
| Chat dialog | `role="dialog"` + `role="log"`/`aria-live` messages | focus on open, Escape closes, focus returns, Tab cycles, labelled input | Keyboard contract for the concierge widget |
| Motion | blink typing dots + toggle scale | killed under `prefers-reduced-motion` | Same AA bar as §5 |
| API | `POST https://contact.jumex.org/api/chat` body `{message}` | distinct from the contact-form ingest contract | Documented here so AGENTS.md stays true |
