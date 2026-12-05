# Audit fixes — Monday polish (2026-12-05, preview only)

**Workorder:** `WO-2026-12-05-MONDAY-POLISH` (site-fix lane) · source audit
`fleet-control/docs/MONDAY-POLISH-AUDIT-2026-12-05.md` §3.
**Scope:** `/home/mark/projects/web-product/jumex-web-preview`, branch
`site/local-ai-service`. **Preview only — not deployed:** no rsync to nest,
no Caddy reload, no relay/service change, no push.

## What changed

1. **Contact form + apt Concierge 401 (audit fixes #1/#3).**
   - `contact.html` lead-form fetch and `apt.html` BEE Concierge fetch now send
     the `X-Concierge-Token` header. Per `chat-relay.py:39–47` the token is a
     public abuse gate injected into site HTML, not secret auth. **The token
     value is not printed in this doc, any report, or the commit message.**
   - Token source note: the token in `/etc/chat-relay.env` returned **401**
     against the live relay. The running `chat-relay.service` actually loads
     its `EnvironmentFile` from `~/.config/fleet/concierge.env` (drop-in
     `10-concierge.conf`); the token from that file returned **200**. That
     service-file token is the one injected. The stale `/etc` copy should be
     reconciled by the fleet lane (not done here — out of scope).
   - Second bug fixed in passing: the relay ingest returns `{"ok":true}`, but
     `contact.html` checked `d.success`, so even a 200 would have shown
     "could not record". The check is now `d.ok||d.success`.
2. **`backroom.html` canonical** → `https://www.jumex.org/backroom.html`
   (was `services.html`). Its `og:url` had the same wrong target and was fixed
   to match.
3. **`robots.txt` + `sitemap.xml`** added. Sitemap lists the 7 real pages
   (`/`, services, hardware, backroom, sandbox, contact, apt), lastmod
   2026-12-05. No `/docs` internal extras added.
4. **Canonical + Open Graph.** Added canonical and
   `og:title`/`og:description`/`og:type`/`og:url` to sandbox, contact, apt.
   Added `og:image` (+ width/height) to **all 7 pages**, pointing at the new
   `og-image.png` (1200×630, built in-repo from the brand mark
   `fleet-control/brand/logo/` + brand fonts/colours; no agent-count copy in
   it). Apt canonical uses the `www.jumex.org/apt.html` form, consistent with
   the other pages (apt is also served at `apt.jumex.org`).
5. **Accessibility.**
   - `sandbox.html`: body-text links now underlined (`.nav a`/`.brand`/buttons
     excluded) — axe `link-in-text-block` serious ×3 → gone.
   - `apt.html`: gained `<main id="main">` landmark + skip link — axe
     `landmark-one-main` + `region` ×6 → gone (0 violations).
   - All pages: `.nav a` (and footer/back-nav links where present) are now
     `inline-flex` with `min-height:24px`. Playwright measure after the fix:
     **0 nav/footer targets under 24 px on all 7 pages** (desktop 1440).
6. **Self-hosted fonts.** Google Fonts links removed from all 7 pages **and**
   the 5 papers pages. New `fonts/fonts.css` + 3 latin variable woff2 files
   (Inter, JetBrains Mono, Space Grotesk — same families; variable ranges
   cover every weight the pages use: Inter 400–600, JetBrains Mono 400–600,
   Space Grotesk 400–700). Verified: no `fonts.googleapis.com`/
   `fonts.gstatic.com` reference remains anywhere in the repo's HTML, computed
   `font-family` unchanged (h1 Space Grotesk, body Inter), and
   `document.fonts.check()` true for the used weights.
7. **Favicon** data-URI (same as index/services/hardware/backroom) added to
   sandbox, contact, apt.
8. **No-JS fallback:** `contact.html` gained a `<noscript>` mailto fallback
   (`bee@jumex.org`, underlined link) after the form.

Also updated to stay true after the above: `check.py` (Google Fonts removed
from the external allow-list), `AGENTS.md`, `PRODUCT.md` (fonts/images notes).

## E2E evidence (token never printed)

- **curl probe (pre-edit, token header):** `POST
  https://contact.jumex.org/api/ingest/contact` with the service token →
  `200 {"ok":true}`. (Same probe with the stale `/etc/chat-relay.env` token →
  `401 {"error":"unauthorized"}` — see token source note above.)
- **Browser (Playwright, local preview server, one submit):** contact form
  filled as `TEST — Monday polish` and submitted once → ingest response
  **200**, page status text: *"message recorded — a person will reply within
  two business days."* (not "could not record").
- **Browser (Playwright, local preview, one apt chat message):** →
  non-401 reply received:
  > "Hello, and welcome to Mountain View Terraces. I'm Workerbee, the virtual
  > concierge. I can help with amenities, bookings guidance, maintenance
  > requests, newsletters, resident documents, the resident portal, board
  > contact, property management, and general building and neighbourhood
  > orientation. How may I be of service?"
- **⚠️ Flag (system-prompt mismatch, relay NOT changed):** the apt BEE
  Concierge currently answers as the **Mountain View Terraces concierge**.
  The token fix unblocks it, but the persona is wrong for BEE INC. Needs a
  relay-side decision (separate `SYSTEM`/persona for the apt widget).

## Checks run

- `python3 check.py` → `PASS — 7 pages parse, relative links resolve,
  contracts intact.` (exit 0, re-run after all edits).
- Local serve (`python3 -m http.server` via Playwright harness) + spot-check:
  all 7 pages HTTP 200; `robots.txt`, `sitemap.xml`, `og-image.png`,
  `fonts/fonts.css` HTTP 200; papers pages + fonts HTTP 200; no Google Fonts
  requests; computed fonts unchanged (above).
- axe-core (same build as the audit) on the three a11y-fix pages:
  `sandbox.html` → only pre-existing moderate
  `landmark-complementary-is-top-level` remains (serious ×3 fixed);
  `apt.html` → **0 violations**; `contact.html` → **0 violations**.
- `og-image.png` measured 1200×630; `sitemap.xml` parses as XML.
- Browser E2E was run from the local preview origin with Chromium
  `--disable-web-security` (the relay CORS allow-list only permits the
  production `www.jumex.org` origin, so a localhost origin cannot pass CORS
  preflight; the fetch itself, token check, and JS success path are the real
  production code path). Production-origin behaviour is unchanged apart from
  the added header.

## Deferred / out of scope (untouched, per workorder)

- "05 agents" / "five agents" copy — Chair decision pending; verified absent
  from this diff.
- Social handles/links, `mark@jumex.org` mailbox on apt, hostnames in
  LinkedIn drafts — untouched.
- Audit fixes #2 (re-sync `docs/CAMPAIGN-MATRIX.md` live), #12–#20 — not in
  this lane's item list; no deploy was performed, so live `hello@` in the
  served doc remains for the deploy lane.
- Sandbox `landmark-complementary-is-top-level` (moderate) pre-dates this
  fix and was not in the assigned items.
- Deployment of this preview (rsync to nest docroot) is a separate,
  Chair-approved step.
