# Jumex Public Front Door Design System

## 0. Research Log
- Embedded refs: existing Jumex placeholder + Mountain View Terraces tokens and structure → preserved the approved Playfair Display / Inter, ivory / forest / brass language.
- Lazyweb: skipped — the user supplied a concrete approved reference and copy direction.
- Imagen drafts: skipped — the user requested a typographic, no-image page.

## 1. Atmosphere & Identity
Quiet infrastructure with the composure of a private residence and the capability of a fibre-connected machine room. The signature is a brass registration line and circular J mark set against a deep forest hero, then carried into warm paper-like content surfaces.

## 2. Color
| Role | Token | Light | Dark | Usage |
|---|---|---|---|---|
| Surface | --surface-primary | #f7f4ee | #1c211d | Page background |
| Secondary | --surface-secondary | #eee9df | #252c26 | About and footer bands |
| Elevated | --surface-elevated | #fffcf7 | #303a31 | Proof card |
| Forest | --forest | #1f3d2b | #9ab99d | Hero and primary actions |
| Forest deep | --forest-deep | #162b1f | #112017 | Hero surround and dark surfaces |
| Text | --text-primary | #2d2a25 | #f2eee5 | Body and headings |
| Secondary text | --text-secondary | #655f55 | #c8c1b3 | Supporting copy |
| Brass | --brass | #b08d57 | #c9a86d | Brand accent and rules |
| Border | --border | #d8d0c2 | #4a554a | Dividers and cards |

## 3. Typography
- Display and section headings: Playfair Display, 500–600, clamp-based scale.
- Body and navigation: Inter, 400–600. Overlines use 11–12px with positive tracking.

## 4. Spacing & Layout
4px base unit; tokens run from --space-1 (4px) through --space-24 (96px). Content max-width is 1180px with 20px mobile gutters. Editorial split layouts use a 5/7 grid on desktop and one column below 760px.

## 5. Components
### Site header
- Structure: semantic header, brand link, primary nav, theme button.
- States: hover, active, focus-visible; theme button reflects pressed state.
- Accessibility: skip link, named nav, 44px-ish touch targets, visible focus.

### Editorial section
- Structure: section label, heading, body copy, optional grid.
- Spacing: --space-16 to --space-24; asymmetric lead column for rhythm.

### Proof card
- Structure: article with overline, title, copy, external CTA.
- Surface: --surface-elevated, 1px --border, warm --shadow.
- States: hover lifts via transform; CTA has hover and active feedback.

## 6. Motion & Interaction
Standard transitions use 220ms ease-out; hero entry uses 700ms cubic-bezier(.16,1,.3,1). Only opacity and transform animate. Reduced motion disables entry and smooth scrolling.

## 7. Depth & Surface
Mixed: brass hairlines define the architecture; warm tinted shadows elevate the proof card; CSS radial gradients add restrained atmospheric depth to the hero without images.

## 8. Accessibility Constraints & Accepted Debt
WCAG 2.2 AA target, visible focus, keyboard navigation, semantic landmarks, and reduced-motion support. No accepted accessibility debt.
