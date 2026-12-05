# Jumex AI Fleet Public Front Door

## 0. Direction
Dark, technical, sovereign — and now alive. The page is a living machine room you can look into: a WebGL scene (grid floor in fog, two labeled node monoliths, five orbiting agent beacons, packets on the backbone) carries the first viewport, while the terminal voice — `$` prompts, status lines, log-numbered sections, system metadata — structures everything a visitor reads. The memorable moment is the room breathing behind the words, and a beacon that wakes when you point at it. The 3D layer is the demo; the work and field notes below are the proof.

The 2026-12-05 redesign applies the **Jumex AI Fleet** brand kit (`fleet-control/brand/`): the inline `>J` mark replaces the text tile, the identity is `Jumex AI Fleet` (never `Jumex AI` alone in a new lockup), and the front door carries a four-tier **hardware continuum** — edge, desktop/workstation, multi-GPU, enterprise racks — with proven capability separated from architecture and consulting scope. The business front is home/small business, industrial/manufacturing, and finance across AB + BC. `backroom.html` carries the dev log, private projects, and the campaign desk.

## Page map
| Page | Role |
|---|---|
| `index.html` | Front door: hero, three verticals, hardware continuum, fleet, work, field notes, contact |
| `services.html` | Offer, audience, process, ownership, engagement ladder, proven-vs-scope panel |
| `hardware.html` | Four-tier continuum, reference hardware, comparison table, explicit limits |
| `backroom.html` | Dev log, private projects, campaign content matrix (drafts only) |
| `sandbox.html` | Live guarded chat + interview + lead capture |
| `contact.html` | Live contact contract |
| `apt.html` | BEE INC sub-brand exception (§6) |

## 1. Tokens
| Role | Token | Value | Usage |
|---|---|---|---|
| Deep surface | `--ink-950` | `#0a0a0f` | Page, scene clear color, fog |
| Scene mid-tone | `--ink-900` | `#12121a` | Scene monolith bodies (fleet-scene.js literal) |
| Raised panel | `--ink-850` | `#16161f` | Project panels and contact band |
| Border | `--line` / `--line-strong` | `#222` / `#2a2a33` | Hairlines and focus states |
| Primary text | `--text` | `#e0e0e0` | Headings and essential copy |
| Secondary text | `--muted` / `--dim` | `#999` / `#9a9a9a` | Supporting copy and metadata |
| Signal | `--cyan` / `--green` | `#00d9ff` / `#00ff88` | Links, status, rules, scene light |
| Accent | `--signal` | `linear-gradient(110deg, #00d9ff, #00ff88)` | Wordmark and selected display text only |

## 2. Typography
- Display: Space Grotesk, 600–700, tracking ≥ -0.035em; fallback `system-ui, sans-serif`.
- Body: Inter, 400–600; fallback `system-ui, sans-serif`.
- Technical: JetBrains Mono, 400–600; fallback `'Courier New', monospace`.
- Scale: 9–11px micro labels (terminal metadata), 12px labels, 14–16px body, 17–21px lead, `clamp(52px, 8vw, 96px)` hero display, `clamp(36px, 5vw, 60px)` section display, `clamp(24px, 3vw, 34px)` panel headings. Body measure 65–75ch. Wide tracking (0.08em; 0.14em on scene tags) only on short uppercase labels.

## 3. Layout, motif & primitives
- 4px base grid; max content width 1160px; responsive gutters 20–32px.
- Content floats above the fixed scene on tonal scrims (section gradients from rgba(10,10,15,.6) to .9; hero: a 100° copy-side scrim). Text over the scene keeps AA contrast; the scene is never the only carrier of information.
- Mono eyebrows, square terminal mark, thin signal rules, status dots, corner tags on panels (`PROJECT / 001 · …`) and explicit system metadata establish the fleet-ops language. Section log numbers (01 / …) are the machine-room's ordering.
- Footer watermark: every fleet page carries the brand-kit `>J` mark inline in the footer at 25% opacity beside the brand line (`aria-hidden`, decorative). It is the kit's §6 watermark rule applied to the web surface; it never sits over body text and does not appear on evidence screenshots.
- Cloud copy policy: write `local-first`, `no cloud by default`, or `cloud only on your written instruction`. Never write an unqualified `no cloud` / `0 cloud` — the on-device rules permit a cloud model only on the customer's explicit written instruction, and fleet memory uses cloud go-lanes.
- Primitives: header/brand lockup (inline brand-kit `>J` SVG tile, `Jumex AI Fleet` with `Jumex` on the signal gradient and `AI Fleet` in text white, sticky scrim bar); status line (mono eyebrow, green live dot); hero CTA row (solid + ghost buttons, `↗` external / `↓` anchor); stat strip (4 cells, tabular numerals); service strip (3 linked cards: mono service tag, display heading, one-line copy, green mono price line); **hardware tier card** (mono `TIER / NN` plus a status chip, display heading, one-line copy, mono meta; links to the matching `hardware.html` anchor); **status chip** (green `PROVEN`, cyan `SCOPE`, dim `CONSULTING` — the text label always carries the meaning, never colour alone; a scope tier is never styled as proven); agent roster (5 rows, hover signal line); project panel (corner tag + eyebrow + heading + copy + external CTA); offer panel (same corner-tag anatomy on services.html, with a checklist and a mono price block); step list (numbered onboarding rows); engagement table (responsive wrapper, mono numerals); campaign matrix table (platform × vertical × format, `data-label` cells on mobile); field-note entry (green mono rule name + date + body at 68ch, hairline separated); contact band/footer. Panels use tonal elevation and 1px borders. Radius: 2px controls, 4px panels.

## 4. Scene layer (js/fleet-scene.js + vendor/three.js)
- One fixed full-viewport canvas (`aria-hidden`), z-0; HTML content z-1; labels projected from world space into a fixed overlay that fades out with scroll.
- Composition: grid floor (custom shader, distance fade + slow scan pulse) receding into `FogExp2` ink; two edge-lit rack monoliths — DAM (GPU FACTORY, deeper, cyan) and NEST (SERVICES, nearer, green) — flanking the center-right; five agent beacons (additive glow sprites) on elliptical orbits with faint orbit rings; a backbone beam (cyan→green additive shader) with packet points riding it; dust field for depth.
- Labels: DAM/NEST tags always at ~0.8 opacity; beacon labels (`NAME + role`) appear only on hover.
- Motion grammar (the one authored moment): ambient life only — orbit drift, packet flow, breathing status strips, grid scan. Signature interaction: the room answers the pointer — damped camera parallax and raycast hover that wakes a beacon's halo and label. Scroll dollies the camera up/back and fades the label layer; no scroll hijacking.
- Performance: DPR capped at 2 (1.5 on coarse/small), reduced particle counts on small screens, rAF paused on hidden tab, raycast hover desktop-only.
- Failure: WebGL absent → canvas removed; the CSS grid texture (`body:before`) remains and the page is fully usable.

## 5. Accessibility & motion
WCAG 2.2 AA target. Skip link, landmarks, one `main`, named nav, semantic headings, keyboard-visible cyan focus outline, touch-safe links (nav wraps to its own row ≤560px), and no information conveyed by color or by the scene alone. `prefers-reduced-motion` renders the scene as one still frame (no loop, no parallax) and removes pulse, hover transforms and smooth scrolling. Browser surfaces (selection, scrollbar, caret) themed from the palette. No theme toggle: dark is the identity.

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
