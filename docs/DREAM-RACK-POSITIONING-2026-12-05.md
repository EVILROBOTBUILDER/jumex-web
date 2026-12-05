# Dream-rack positioning — 2026-12-05 (preview only)

**Chair instructions (2026-12-05):**
1. Never disclose our own gear on the public site — no 4090 / 2080 Ti, no
   "two nodes", no "proven on our fleet" smallness.
2. Use current cutting-edge reference setups in graphics and examples; put
   "our dream rack setup in an office with a view of Calgary" into the visuals.

**Scope:** `/home/mark/projects/web-product/jumex-web-preview`, branch
`site/local-ai-service`. **Preview only** — no rsync to nest, no Caddy reload,
no push. `papers/absinthe-probe/` left unaltered (historical artifacts).

## What the pages show now

| Page | Before | After |
|---|---|---|
| `index.html` | Procedural WebGL scene (canvas + `fleet-scene.js`): DAM/NEST monoliths, five beacons | Full-bleed `img/hero-rack.jpg` — private AI rack, Calgary Tower and downtown at dusk, copy on the dark left third; desktop 100° scrim, stronger vertical scrim ≤720px |
| `hardware.html` | Text-only hero, PROVEN/SCOPE/CONSULTING legend, 4090/2080 Ti reference specs | `img/rack-detail.jpg` full-bleed figure under the hero; REFERENCE / SCOPED / CONSULTING legend; current-generation reference builds (16–24 GB edge GPU, 32–96 GB pro GPU, 2–8 accelerators / 8-GPU nodes, rack-scale) |
| `services.html` | Stat strip 02 NODES / 05 AGENTS; "PROVEN ON OUR FLEET" panel naming both cards | Capability stats (1M TOKEN CONTEXT / ON-PREM / 24/7 / LOCAL-FIRST); `img/office-view.jpg` full-bleed figure under the proof band; REFERENCE BUILDS panel without model names |

The hardware page no longer carries a status column tied to our fleet. The
comparison table lists reference hardware per tier and keeps a no-customer-
benchmark guard ("No customer benchmarks", "Measured, not assumed", "Current
generation only", "VRAM is a hard ceiling", "You keep the exit").

## Copy scrub (all seven marketing pages)

- **index.html:** hero "two-node fleet … proof" sentence replaced with
  "Current-generation hardware, local models, your data inside your perimeter —
  documented, monitored, and yours to own." Stat strip replaced. Tier cards now
  say `16–24 GB current-gen GPU`, `32–96 GB pro GPU`, `2–8 accelerators ·
  8-GPU nodes`, `rack-scale · redundant power + network`. Hardware lead no
  longer says "proven on our own fleet". Fleet heading "Five minds" → "One
  team" (agent roster unchanged). Field note "The GPU factory fills the card"
  → "A local box fills its card". `10 GbE backbone` tag → `current-generation
  hardware`.
- **services.html:** stat strip replaced; "The fleet that runs this site is the
  reference build" → "Every build uses current-generation accelerators,
  specified to the job"; "PROVEN ON OUR FLEET" panel rewritten as REFERENCE
  BUILDS with no model names; scope panel loses "we do not present them as
  already-deployed capability". "Three ways in" corrected to "Five ways in"
  (the grid has five offers).
- **hardware.html:** hero lead, legend, four tier articles, comparison table,
  and the former "What we will not claim" section rewritten. Removed
  "Our nest node…", "Our dam node…", "RTX 2080 Ti · 11 GB", "RTX 4090 · 24 GB",
  "None deployed on the fleet", "we have not installed one for a customer",
  "Proven means our fleet", and the PROVEN legend. New section label
  `03 / THE STANDARD` — "What every build holds to."
- **backroom.html:** "Two cards, one engine…" post → "One engine, a day of
  tuning" (no 4090/2080 Ti); "Two nodes, five agents, local-first" panel →
  "Local-first, end to end" (no dam/nest names, no counts); "don't touch the
  rack" → "wipe your feet".
- **sandbox.html:** lead "runs on our own hardware" → "A small private model
  answers…"; meta/OG descriptions no longer say "Jumex hardware"; privacy row
  says "infrastructure we operate".
- **contact.html / apt.html:** no gear mentions; unchanged.

## Images

| File | Size | Dimensions | Use |
|---|---|---|---|
| `img/hero-rack.jpg` | 328 KB | 1527×654 | index hero, eager, `fetchpriority="high"` |
| `img/rack-detail.jpg` | 252 KB | 1333×750 | hardware figure, `loading="lazy"` |
| `img/office-view.jpg` | 248 KB | 1527×654 | services figure, `loading="lazy"` |

All three have explicit `width`/`height`, `object-fit:cover`, and descriptive
alt text that does not claim ownership. `office-view.jpg` and `rack-detail.jpg`
were re-encoded at JPEG q92 (4:2:0, stripped, progressive) — PSNR 39.3 dB and
40.4 dB against the originals, visually indistinguishable at 1:1, and both now
under 350 KB. `js/fleet-scene.js` and `vendor/three.js` remain in the repo;
no page loads them.

## Docs made true

- `DESIGN.md`: §0 direction and page map rewritten; scene tokens retargeted;
  §4 replaced with the photography layer and photo policy; §5 scene references
  removed; status chip semantics now REFERENCE / SCOPED / CONSULTING; stat
  strip documented as capability cells; photo panel primitive added.
- `AGENTS.md`: files list gains `img/` and this doc; "og-image.png is the only
  image" replaced with the three-photo policy; three.js marked retained,
  unused; install line notes no page loads it.
- `PRODUCT.md`: "two dedicated servers, five resident agents", "two nodes
  (dam/nest)", "No images except og-image.png", and the scene lines replaced
  with current-generation architecture and the photo set.
- `docs/CAMPAIGN-MATRIX.md`: pillar 02/03, X/Twitch/Instagram bios, and the
  claims boundary no longer state node counts or card models.
- `docs/SERVICE-PLAN.md`: positioning and "real proof points" no longer state
  two nodes, dam/nest, 10 GbE, or five agents.
- `check.py`: comment updated (photographs are local; og-image is the social
  card).

## Verification

- `python3 check.py` → `PASS — 7 pages parse, relative links resolve,
  contracts intact.` (exit 0, run after all edits and after image re-encode).
- `git diff --check` → clean (exit 0).
- Local `python3 -m http.server 8899` + Playwright:
  - all 7 pages HTTP 200 at 1440×900 and 390×844;
  - **0 px horizontal overflow on every page at both widths**;
  - 0 broken images; hero loaded eagerly, both below-fold images lazy;
  - only non-200 request is `sandbox.html` → `/webai-api/health` 404 on
    localhost, which is the pre-existing Caddy route (absent locally); the page
    falls back to "interview open · chat paused".
- Screenshots reviewed: index hero at 1440 and 390 (copy readable over the dark
  left side, rack visible), hardware figure, services figure.

## Remaining gear mentions (not changed, by instruction)

`papers/absinthe-probe/` is a historical research bundle and was left alone:

- `paper-absinthe-probe.html`: chip `Qwen3.8-27B · dam 4090`; prose "served on
  dam's RTX 4090"; table header "Artifact (dam factory)".
- `qwen38-probe-session-transcript.txt`: "llama-swap factory on the 4090" and
  the `gpu-factory/llama-swap.yaml` path.
- `qwen38-probe-raw-events.jsonl`: raw event log containing `4090`, `dam's`,
  and fleet host references.
- `qwen38-absinthe-probe-2026-08-18.md`: fleet-default runtime references (no
  card model).

Also historical/archival: `.impeccable/surfaces/index-html.md` still describes
the old scene and "no images" constraint; `docs/AUDIT-FIXES-2026-12-05.md`
records the earlier deferred "05 agents" decision. Neither is a live page or
the design contract.

## Not done

No deploy, no Caddy change, no push. The preview branch is the deliverable.
