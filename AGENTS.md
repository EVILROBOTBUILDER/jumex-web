# jumex-web
Static public front door for Jumex AI Fleet. Hand-authored HTML/CSS, no framework, no build.

stack = plain HTML + inline CSS · design tokens and rules documented in DESIGN.md
build = none — the files in the repo ARE the deployable artifact
install = none — no install step; three.js is vendored in `vendor/` (MIT, see vendor/THREE-LICENSE.md) but no page loads it since 2026-12-05
test = `python3 check.py` — no deps, no network: parses all 7 pages, resolves relative
       links, asserts both live contracts (endpoint + exact field names) are still
       intact, and rejects any external asset outside the sanctioned allow-list
test:live = `python3 check.py --live` — additionally probes that both API routes exist.
       Sends no data on purpose: a POST-only route answers GET with 405, which proves
       the route is there without writing a test ticket into the real contact pipeline
validation = `python3 check.py` exits 0
files = index.html · services.html · hardware.html · sandbox.html · js/fleet-scene.js ·
        vendor/ (three.js) · img/ (3 photographs) · apt.html · contact.html · backroom.html ·
        backend/ (webai service) · docs/SERVICE-PLAN.md · docs/CAMPAIGN-MATRIX.md ·
        docs/DREAM-RACK-POSITIONING-2026-12-05.md ·
        papers/absinthe-probe/ (research bundle) · DESIGN.md · PRODUCT.md

notes:
- Keep DESIGN.md true. It is the contract for tokens, type, motion and a11y.
  apt.html is a sanctioned sub-brand exception (DESIGN.md §6) — never restyle it
  to fleet-ops.
- Contact form POSTs to https://contact.jumex.org/api/ingest/contact
  with body {text, source, priority, name, email, message}.
  The apt.html chat widget POSTs to https://contact.jumex.org/api/chat
  with body {message}. Both schemas are live contracts; changing either
  side alone breaks delivery.
- Sandbox: sandbox.html POSTs to https://www.jumex.org/webai-api/*
  (/interview, /chat, /lead, /health), a Caddy handle_path route to the
  webai.service on dam :9096 (source backend/webai.py, docs backend/README.md).
  Chat is a single guarded call to the small Qwen4 lane; when it is busy the API
  returns {"reply":null,"fallback":true} and the page offers the lead form.
  Interview and lead capture never depend on the model. Rate limit 5/min/IP.
- Fonts are self-hosted in `fonts/` (latin variable woff2, same families/weights
  as the former Google Fonts links). Photographs live in `img/`: `hero-rack.jpg`
  (index hero, 1527x654), `rack-detail.jpg` (hardware first section, 1333x750),
  `office-view.jpg` (services figure, 1527x654); `og-image.png` (1200x630) is the
  social card. All local — no external image host. Photos are illustrative
  reference builds, not a claimed customer site: alt text describes the picture
  and never claims ownership. No external runtime assets beyond the contact/apt
  POST endpoints above, by design. `js/fleet-scene.js` + vendored three.js are
  retained but no longer loaded by any page (hero is a photograph since
  2026-12-05).
- Contact/apt fetches send `X-Concierge-Token` (public abuse gate, not secret
  auth — see `chat-relay.py` in fleet-control). The contact success check accepts
  the relay's `{"ok":true}` response (`d.ok || d.success`).

done = `python3 check.py` exits 0 (all seven HTML files parse, no relative link is broken,
       both contracts intact) and DESIGN.md still matches the markup.
