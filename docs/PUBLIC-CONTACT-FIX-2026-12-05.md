# Public contact fix — 2026-12-05

Chair-ordered: public `community@jumex.org` / `hello@jumex.org` → `bee@jumex.org`.

## Changes
- `contact.html:77` community row → `general` / `bee@jumex.org` (old: `community` / `community@jumex.org`). `ops@jumex.org` (fleet ops row) unchanged.
- `sandbox.html:190,496,499` mailto + fallback text → `bee@jumex.org`.
- `docs/CAMPAIGN-MATRIX.md:116` profile contact → `bee@jumex.org`, Chair-ordered 2026-12-05.
- `fleet-control/docs/social-profiles-2026-12-06.md` (outer repo): all `hello@jumex.org` rows → `bee@jumex.org`, Chair-ordered 2026-12-05.

## Checks
- `python3 check.py` → PASS — 7 pages parse, relative links resolve, contracts intact.
- `git diff --check` → exit 0.
- Preview commit `4eb4b20` (site: replace public contact with bee@jumex.org).

## Deploy
- rsync `contact.html sandbox.html` → `nest:/var/www/jumex-web/` (old nest lines were the same `community@` lines above).
- Live 2026-12-05: `https://www.jumex.org/contact.html` 200, shows `bee@jumex.org`, no `community@`; `https://www.jumex.org/sandbox.html` 200, shows `bee@jumex.org`, no `community@`.

No push.
