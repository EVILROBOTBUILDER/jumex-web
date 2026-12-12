# jumex.org rebuild plan — 2026-12-12

Scope: reads + this report only. No site edits made.
Sources: `jumex-web/DESIGN.md`, `PRODUCT.md`, `AGENTS.md`, `index.html` (live tree),
`fleet-control/brand/BRAND.md`, Swan audit `hive/evidence/social-audit-2026-12-12.md`.
Design-system note: this deliverable is a markdown plan, not UI code — no new
components, tokens, or styles are introduced, so the visual-engineer build phases
do not apply; theming conformance is assessed against existing tokens in §5.

Verified facts used (verified-facts-only rule): live gateway claw count **7**
(main/swan/wasp/hornet/workerbee/sensitive/raccoon); nightly restic backup verified
true (timer enabled/active, ran 2026-12-12 04:05, restore-drill PASS); coverage is
**Alberta & British Columbia** (Springbank Hill removed, commit 64b58fdb);
`jumex.ai` NXDOMAIN; BEE INC concierge chat POST → **401** today.

## 1. Proposed sitemap

Keep the static 3-page core (no-build contract, AGENTS.md). Add two content pages
so claims have a home and proof has a place to live:

1. `/` (index.html) — front door: hero, live status, fleet, proof, field notes, contact CTA.
2. `/fleet.html` (NEW) — the verifiable fleet page: nodes, agents (7), model stack,
   backup/monitoring posture, what "local-first" precisely means. Absorbs all
   quantitative claims off the front door.
3. `/work.html` (NEW, optional split) — proof gallery: Absinthe Probe, Opentanks Live,
   BEE INC, field-note archive. Keeps index lean. May stay merged into index if
   Chair prefers one page; default recommendation is split.
4. `/contact.html` — terminal contact form. Contract unchanged:
   `POST https://contact.jumex.org/api/ingest/contact`
   `{text, source, priority, name, email, message}`.
5. `/apt.html` — BEE INC warm sub-brand ONLY (DESIGN.md §6). Never restyle to fleet-ops.
   Chat contract unchanged: `POST https://contact.jumex.org/api/chat` `{message}`.
6. `/papers/absinthe-probe/` — research bundle stays as-is.

Current index sections map to: hero `#top` → `/`; `#portal` strip → `/`;
`#arcade` → `/work.html`; `#about` → `/` (short) + `/fleet.html` (full);
`#fleet` roster → `/fleet.html`; `#work` panels → `/work.html`;
`#notes` → `/` (latest 3) + `/work.html` (archive); `#contact` band → `/contact.html`.

## 2. Per-page purpose + key sections

- `/` purpose: 5-second comprehension + conversation start.
  Sections: hero (status line, H1, 2-line copy, 2 CTAs) → stat strip (VERIFIED numbers
  only, see §3) → portal strip → arcade teaser (1 panel) → about (3 lines) →
  fleet teaser (7-agent roster compact) → work (3 panels max) → field notes (latest 3) →
  contact band → footer.
- `/fleet.html` purpose: every number on the site is proven here.
  Sections: nodes (dam GPU factory / nest services, no fabric-speed claim unless
  sourced) → agent roster (7 gateway claws; ROBIN/HERMES described as seats/services,
  not gateway agents) → model stack (versioned, pinned) → operations (nightly restic
  + drill result, monitoring) → local-first definition (scoped wording, §3 item 3) →
  coverage (Alberta & British Columbia).
- `/work.html` purpose: proof over claims.
  Sections: Absinthe Probe (papers link) → Opentanks Live (`/otl/`, parity scorecard
  wording per §3 item 6) → BEE INC (status-labelled, see §3 item 4) → field notes archive.
- `/contact.html`: unchanged form + contract; add `bee@jumex.org` fallback line if
  the ingest endpoint is ever down (currently contact-page-only address — keep it).
- `/apt.html`: no structural change; concierge status label per §3 item 4.

## 3. Corrected copy blocks (one per Swan FIX-NEEDED item; verified facts only)

1. **Name form (BRAND.md §1; "Jumex AI" 7× → "Jumex AI Fleet" 0×).**
   - `<title>`: `Jumex AI Fleet — Sovereign AI infrastructure`
   - `og:title`: `Jumex AI Fleet — Sovereign AI infrastructure`
   - Wordmark/footer: `JUMEX AI FLEET`; footer line: `Jumex AI Fleet · Calgary, Alberta & British Columbia · jumex.org`
   - Meta description draft: `Jumex AI Fleet is a private fleet run in Calgary: two dedicated servers, seven resident agents, and a versioned model stack with local-first memory.`
2. **Agent count + uptime (stat strip `02 / 08 / 24-7 / 0`, "Eight minds" + ROBIN/HERMES rows).**
   - Stat strip draft: `02 NODES · 07 AGENTS · NIGHTLY BACKUP · LOCAL-FIRST`
     (each cell links to `/fleet.html` for the proof; uptime cell removed until a
     measured SLO exists — the Dec-5 removal was deliberate).
   - Roster: 7 rows only — BEE, SWAN, WASP, HORNET, WORKERBEE, SENSITIVE, RACCOON
     (raccoon = field-research seat; role line must say what it verifiably does).
     ROBIN (orchestration seat) and HERMES (nest service agent) move to a separate
     "Seats & services" note on `/fleet.html`, never in the gateway-agent count.
   - Section heading: `Seven minds. One machine room.`
   - Uptime: delete `24/7 UPTIME` everywhere; if a status line is wanted:
     `$ jumex — fleet status: nominal (see /fleet.html for current posture)`.
3. **Absolute cloud claims (`ZERO CLOUD DEPENDENCY`, `No cloud.`, `Cloud zero`, "no cloud memory service in the loop").**
   - Replace with scoped local-first wording. Draft: `Inference, memory, and data stay
     inside our own perimeter by default. Some lanes call metered cloud models for
     surge work; customer data stays local. Full breakdown: /fleet.html.`
   - Footer: replace `No cloud.` with `Local-first.`
   - OG description draft: `A private AI fleet built in Calgary. Two nodes. Seven agents. Local-first.`
   - `/fleet.html` carries the honest breakdown (claws on cloud opencode-go lanes,
     Hindsight reflect on cloud Go, Zen cloud embeddings) so the front door never
     needs an absolute again.
4. **Dead concierge (chat POST → 401, yet listed live; index CTA leads to it).**
   - Option A (recommended until the 401 is fixed): de-list as a live service.
     Portal/BEE INC panel label: `BEE INC — pilot build (concierge offline; contact
     form below instead)`. Index CTA retargets from apt.html chat to `/contact.html`.
   - Option B (after a verified 200 through the chat contract): restore the live
     label with the probe date: `Concierge live (verified 2026-MM-DD)`.
   - Do not ship any other text: a CTA to a 401 is the highest-trust-risk item on the site.
5. **Zero social links (consistent with no claimed accounts — not a defect to fix by inventing).**
   - No links added until Chair claims an account. Placeholder comment in markup:
     `<!-- social links: none claimed; see social-audit-2026-12-12 decision item 3 -->`.
6. **Unverified advisories (`10 GbE backbone` chip; OTL "byte-identical").**
   - Backbone: delete `10 GbE` unless a source (purchase record / `ethtool` capture)
     is filed; interim wording: `dedicated backbone between dam and nest`.
   - OTL: replace `byte-identical` with the scorecard's own words, e.g.
     `parity scorecard 52.6/100 (see /otl/ scorecard)` — never stronger than the evidence.
7. **BRAND.md short bio (also non-compliant: "Two nodes, five agents, zero cloud").**
   - Draft: `Private AI infrastructure. Two nodes, seven agents, local-first.`
     (70 chars incl. periods — fits the ≤70 profile-bio constraint; update the kit
     before it propagates into any profile.)

## 4. Migration checklist (keep `check.py` green)

1. Copy edits keep all 3 (later 5) HTML files parseable; no unclosed divs.
2. Relative links: every new `href` resolves on disk (`/fleet.html`, `/work.html`).
3. Contracts untouched: ingest `{text, source, priority, name, email, message}` and
   chat `{message}` endpoint + field names byte-identical.
4. Asset allow-list: Google Fonts + vendored `vendor/three.js` only; new imagery (if
   any) is local `img/` per the 2026-12-09 portal amendment — no third-party fetches.
5. `DESIGN.md` updated in the same commit if tokens/sections change; `apt.html`
   never restyled to fleet-ops (§6 exception).
6. Run `python3 check.py` → exit 0; optionally `python3 check.py --live` (GET-probes
   only, no test ticket written).
7. Commit per-repo (jumex-web owns its history); extranjera WIP untouched.

## 5. Theming conformance notes (vs BRAND.md)

- PASS, keep: ink `#0a0a0f`, cyan `#00d9ff` → green `#00ff88` signal, Space Grotesk /
  Inter / JetBrains Mono, terminal voice, AA contrast via scrims, dark-only identity,
  no hype words, no emoji in fleet-ops surfaces.
- FIX: name lockup must render `JUMEX AI FLEET` (gradient `JUMEX`, white `AI FLEET`,
  −0.02em) wherever the wordmark appears; mark `>J` keeps `>` left of `J` with one space.
- FIX: status dots pair with words (already done in hero eyebrow — extend to stat strip).
- No new tokens needed for this plan; `/fleet.html` + `/work.html` reuse panel, roster,
  corner-tag, and stat-strip primitives from index.

## 6.1 Approved decisions (Chair, 2026-12-12)

Chair response to the eight open decisions: "all approved". In force, using this plan's
recommended default for each:

1. Agent-count home: **7 gateway agents** (main/swan/wasp/hornet/workerbee/sensitive/raccoon);
   ROBIN and HERMES published under "Seats & services" on /fleet.html, never in the agent count.
2. Cloud posture: the **scoped local-first wording** in §3 item 3 is approved, including the
   /fleet.html honest breakdown (cloud lanes named, customer data local).
3. Concierge: **Option A** — de-list as live until the 401 is fixed; index CTA retargets to contact.
4. X + LinkedIn: **strike from the campaign matrix**; no accounts claimed, no invented links.
5. JumexLABS identity: **fleet-surface (Jumex AI Fleet)** for all public work; personal-lab naming deferred.
6. Page count: **split** — /fleet.html and /work.html ship as separate pages.
7. Kit rollout: **approved** — kit avatars on GitHub, and the BRAND.md short-bio fix (§3 item 7).
8. Backbone + OTL wording: **delete the 10 GbE claim** (unsourced); OTL wording capped at the
   scorecard's own words.

Build may proceed against this contract; check.py must stay green.

## 6. Open Chair decisions

1. Agent-count home: confirm 7 (gateway) as the single published number; approve the
   ROBIN/HERMES "seats & services" note wording.
2. Cloud posture: approve the scoped local-first wording (§3 item 3) and the
   `/fleet.html` honest-breakdown approach.
3. Concierge: fix the 401 (backend) or accept de-listing (Option A) — no third path.
4. X + LinkedIn: claim `@JumexAIFleet` / company page with kit assets, or strike from
   the campaign matrix; supply personal LinkedIn URL or confirm none exists.
5. JumexLABS identity: fleet-surface (`Jumex AI Fleet`) vs personal-lab (`Jumex Labs`)?
6. Page count: split `/fleet.html` + `/work.html` vs one long index?
7. Social/kit rollout: approve kit avatars on GitHub + JumexLABS; approve BRAND.md
   short-bio fix (§3 item 7).
8. Backbone + OTL wording: source the 10 GbE claim or accept deletion; accept the
   scorecard-capped OTL wording.
