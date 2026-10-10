# jumex-web
Static public front door for Jumex AI. Hand-authored HTML/CSS, no framework, no build.

stack = plain HTML + inline CSS · design tokens and rules documented in DESIGN.md
build = none — the files in the repo ARE the deployable artifact
install = none — there are no dependencies
test = none — no test suite exists
validation = check every file parses and every relative link resolves
files = index.html · apt.html · contact.html · papers/absinthe-probe/ (research bundle)

notes:
- Keep DESIGN.md true. It is the contract for tokens, type, motion and a11y.
  apt.html is a sanctioned sub-brand exception (DESIGN.md §6) — never restyle it
  to fleet-ops.
- Contact form POSTs to https://contact.jumex.org/api/ingest/contact
  with body {text, source, priority, name, email, message}.
  The apt.html chat widget POSTs to https://contact.jumex.org/api/chat
  with body {message}. Both schemas are live contracts; changing either
  side alone breaks delivery.
- No images and no external assets beyond Google Fonts, by design.

done = all three HTML files parse, no relative link is broken, DESIGN.md still matches the markup.
