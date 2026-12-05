# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Stack

Static hand-authored HTML/CSS + ES modules + three.js vendored into the repo — no framework, no build step; the files are the deployable artifact (user decision 2026-11-10: "No-build + vendored three.js"). Served on nest under jumex.org (www.jumex.org; /opentank/ subpath live since 2026-11-05).

## Users

Homeowners and families who want a private assistant without an account; small businesses (2–50 staff) with client documents that should not go to a cloud chatbot; community organisations — condo boards, nonprofits, co-ops — holding member data that deserves a local home. Also AI-curious visitors who stop by to see what a working local fleet looks like.

## Product Purpose

Public front door for Jumex AI Fleet — a Springbank Hill, Alberta company that designs, installs, and supports private AI on hardware the customer owns. Success = a visitor understands within seconds what Jumex does, sees current-generation reference builds and real shipped work, and starts a conversation about their own room.

## Positioning

Local AI implementation built in Calgary: current-generation accelerators, a resident agent team, a versioned model stack — monitored nightly, backed up nightly, run inside the community's own perimeter. The same architecture is installed for homes, small businesses, and community organisations, scoped in writing and handed over with documentation. Proof over claims: published research, playable builds, and field notes — nothing a SaaS landing page could copy-paste.

## Operating Context

Machine room operating local inference on current-generation accelerators; a resident agent team (BEE customer care, SWAN culture, WASP research/security, HORNET compliance, SISYPHUS fleet ops); nightly restic backups; revision-pinned deploys with smoke proofs; durable local memory (XERJ); cloud models only on explicit written instruction.

## Capabilities and Constraints

Seven pages: index.html (front door), services.html (the offer, ownership, engagement models), hardware.html (four-tier continuum), contact.html (terminal contact form), sandbox.html (live sandbox), backroom.html (dev log and campaign desk), apt.html (BEE INC sub-brand). Service plan and honest boundaries in docs/SERVICE-PLAN.md. Live contracts — contact.html POSTs https://contact.jumex.org/api/ingest/contact {text, source, priority, name, email, message}; apt.html chat POSTs https://contact.jumex.org/api/chat {message}; both schemas unbreakable. Guard: `python3 check.py` (link resolution, div balance, external-asset allow-list). Three local photographs in `img/` (rack hero, rack detail, office view) plus og-image.png; fonts self-hosted in fonts/ (no external runtime assets) plus locally vendored three.js (retained, not currently loaded). WCAG 2.2 AA; prefers-reduced-motion honored. MVT deployment card removed from the page "for now" (user 2026-11-10) and may return. Open: whether Opentanks stays featured long-term (Mark's personal project).

## Brand Commitments

Dark, technical, sovereign terminal identity ("jumex" fleet profile): near-black ink ground (#0a0a0f), cyan #00d9ff → green #00ff88 signal, Space Grotesk / Inter / JetBrains Mono (self-hosted woff2 in fonts/), terminal voice ($ prompts, status lines, system metadata), "No tracking. No cookies. Local-first." Mark's voice edits 2026-11-10 are current copy direction ("accountable, community-scale AI"; "Private AI built in Calgary…"). Sub-brand exception: apt.html ONLY uses the warm amber BEE INC world (sanctioned 2026-10-10) — never restyle apt.html to fleet-ops tokens.

## Evidence on Hand

Absinthe Probe research bundle (papers/absinthe-probe/, 2026-08-18 — a model refused a subtly-corrupted model card and read its own GGUF metadata/tensors to disclose its true architecture); Opentanks Live published at www.jumex.org/opentank/ (2026-11-05); BEE INC hive at apt.jumex.org; MVT (Mountain View Terraces) community deployment — real but deliberately off-page for now; fleet field notes in ~/projects/fleet-control/memory/DECISIONS.md (harnesses-are-code gate discipline, GPU fill doctrine, local-first memory, nightly restic as the safety net). Absences that future work must not fabricate: no testimonials, no customer logos, no benchmarks, no market-rate claims. Indicative starting ranges on services.html are authored by us, labelled as indicative, and are not a quote (2026-12-04 repositioning).

## Product Principles

1. Prove, don't claim — publish real artifacts (papers, playable builds, field notes).
2. Sovereign by default — inference, memory, and data stay inside the perimeter.
3. Evidence-based operations — measure, gate, record the lesson.
4. Community-scale — built for neighbours and boards, not enterprise procurement.

## Accessibility & Inclusion

WCAG 2.2 AA: keyboard-visible cyan focus, semantic landmarks and headings, no information by color alone, text legible over the hero photograph (scrims), prefers-reduced-motion kills all animation; the hero photograph is static.
