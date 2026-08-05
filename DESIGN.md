# Jumex AI Public Front Door

## 0. Direction
Dark, technical, sovereign. The page evolves the original Jumex fleet voice — a terminal connected to a living machine room — into a restrained, premium interface. The memorable moment is the hero's command-line status line resolving into a cyan-to-green signal across a deep grid.

## 1. Tokens
| Role | Token | Value | Usage |
|---|---|---|---|
| Deep surface | `--ink-950` | `#0a0a0f` | Page and hero background |
| Panel | `--ink-900` | `#12121a` | Cards and roster surfaces |
| Raised panel | `--ink-850` | `#16161f` | Deployment card and contact band |
| Border | `--line` / `--line-strong` | `#222` / `#2a2a33` | Hairlines and focus states |
| Primary text | `--text` | `#e0e0e0` | Headings and essential copy |
| Secondary text | `--muted` / `--dim` | `#999` / `#888` | Supporting copy and metadata |
| Signal | `--cyan` / `--green` | `#00d9ff` / `#00ff88` | Links, status, rules, key words |
| Accent | `--signal` | `linear-gradient(110deg, #00d9ff, #00ff88)` | Wordmark and selected display text only |

## 2. Typography
- Display: Space Grotesk, 600–700, tight tracking; fallback `system-ui, sans-serif`.
- Body: Inter, 400–600; fallback `system-ui, sans-serif`.
- Technical: JetBrains Mono, 400–600; fallback `'Courier New', monospace`.
- Scale: 12px labels, 14–16px body, 18–22px lead, 48–88px hero display, 32–56px section display.

## 3. Layout & Motif
- 4px base grid; max content width 1160px; responsive gutters 20–32px.
- Subtle CSS grid/scanline texture stays behind content; no imagery or external assets.
- Mono eyebrows, square terminal mark, thin signal rules, status dots, and explicit system metadata establish the fleet-ops language.
- Panels use tonal elevation and 1px borders, not rounded consumer-SaaS cards. Radius: 2px small controls, 4px panels.

## 4. Primitives & States
- **Header / brand mark:** semantic header, bracketed `J` terminal glyph, anchor nav; hover and focus-visible states.
- **Status line:** mono eyebrow with green live dot; pulse communicates live status and stops under reduced motion.
- **Stat strip:** four equal metadata cells with labels and values; collapses to two columns on small screens.
- **Agent roster:** five rows with mono agent name, status dot, and role; hover signal line only.
- **Deployment card:** bordered panel with technical label, proof copy, and external CTA; hover uses transform only.
- **Contact band / footer:** high-contrast terminal call to action and privacy statement.

## 5. Accessibility & Motion
WCAG 2.2 AA target. Skip link, landmarks, one `main`, named nav, semantic headings, keyboard-visible cyan focus outline, touch-safe links, and no information conveyed by color alone. `prefers-reduced-motion` removes pulse, reveal, smooth scrolling, and hover transforms. No theme toggle: dark is the identity.
