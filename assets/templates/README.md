# jumex.ai office templates

Jumex AI Fleet–themed LibreOffice templates for the self-hosted office suite
(`office.jumex.org`, portal tile in `index.html`). Tokens from `DESIGN.md` and
`fleet-control/brand/BRAND.md`: ink `#0a0a0f`, cyan `#00d9ff`, green `#00ff88`,
text `#e0e0e0`, muted `#999999`; Space Grotesk / Inter / JetBrains Mono
(fallbacks embedded in styles — office hosts may not have the webfonts).

## Files

| File | What |
|---|---|
| `jumex-letterhead.fodt` | SOURCE — flat-ODT letterhead (A4, ink banner, mono header/footer) |
| `jumex-slides.fodp` | SOURCE — flat-ODP slide stub (16:9, ink ground, cyan/green rules) |
| `jumex-letterhead.ott` | GENERATED Writer template (only if `soffice` conversion succeeded) |
| `jumex-slides.otp` | GENERATED Impress template (only if `soffice` conversion succeeded) |

## Regenerate

```sh
cd assets/templates
soffice --headless --convert-to ott jumex-letterhead.fodt
soffice --headless --convert-to otp jumex-slides.fodp
```

Flat XML (`.fodt`/`.fodp`) is the source of truth: diffable, hand-editable,
converts without a template round-trip. The binary `.ott`/`.otp` are build
outputs committed for convenience.

## Deploy (READY-TO-DEPLOY — not executed)

Per AGENTS.md there is no repo deploy script; the files in the repo ARE the
artifact and `office.jumex.org` is the self-hosted ONLYOFFICE on nest. Exact
remaining steps live in the lane report
(`/tmp/lanes-2026-12-12/openoffice-theming.md`); do NOT rsync or restart live
services without a Chair §2 word.
