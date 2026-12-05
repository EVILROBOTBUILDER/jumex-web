# Service Plan — Local AI Implementation

Jumex AI Fleet · Springbank Hill, Alberta · draft 2026-12-04

This is the working plan behind `services.html`. It is written to be readable by a
customer as well as by us: if a sentence here would embarrass us in front of a
neighbour, it does not belong on the page either.

## 1. Positioning

**Jumex designs, installs, and supports private AI systems that run on hardware the
customer controls.**

The fleet is the reference, not the product. jumex.org has shown since 2026 that a
local stack — current-generation accelerators, a resident agent team, local memory,
and nightly backups — can run real work in a Calgary office. The business is to put
that same architecture — right-sized, quiet, and documented — into a home, a shop,
or a community office.

What we are:

- an implementation shop: assessment, hardware, models, workflows, handover, care;
- local-first by default: inference and documents stay inside the customer's perimeter;
- small on purpose: a limited number of engagements at a time, each with a named person.

What we are not:

- a SaaS vendor, a model lab, or a cloud reseller;
- an enterprise systems integrator;
- a source of invented benchmarks, logos, or testimonials.

## 2. Audience segments

| Segment | Who | What they actually need | What we sell |
|---|---|---|---|
| **Home** | Privacy-conscious households, families with seniors, remote workers, hobbyist tinkerers | A private assistant that answers without an account; media and document search; home automation that does not depend on a cloud outage | Home AI setup; a small inference box; optional care |
| **Small business** | 2–50 staff: accounting, legal, clinics, trades, property management, professional services | Document intake and drafting, support-reply drafts, internal knowledge search, a local model that never trains on their files | Small-business AI implementation; local inference box; managed care |
| **Community organisation** | Condo boards, nonprofits, co-ops, community associations, faith and cultural groups | Board admin, member questions, minutes and policy search, sensitive member data that should not sit in a US cloud | Scoped implementation; board-friendly documentation; managed care |

Segment is about the shape of the job, not the size of the invoice. A one-person
practice with client files is closer to a small business than to a home.

## 3. Offer ladder

Rungs are cumulative: a customer can stop after any rung. Ranges are **indicative,
authored by us in December 2026, in CAD before GST** — not market research and not a
quote. Hardware, storage, and third-party licences are separate unless a written
scope says otherwise.

| Rung | Engagement | What happens | Indicative range |
|---|---|---|---|
| 0 | **Conversation** | 30 minutes on the problem, the people, the data, and the constraints. We say plainly if local AI is the wrong tool. | No charge |
| 1 | **Walkthrough & written scope** | On-site in Calgary or remote: devices, network, documents, workflows, privacy boundaries. Written findings and a fixed-scope quote. | $250–$500, credited against the engagement if it proceeds |
| 2 | **Home AI setup** | One private assistant, document and media search, local model runtime, scheduled backups, a one-page owner's guide. | From $1,800 + hardware |
| 3 | **Small-business AI** | Document workflows, support-reply drafting, internal knowledge search, local inference box, staff handover. | From $4,500 + hardware |
| 4 | **Local inference box** | Hardware selection and build, model stack sized to the card, benchmark-free acceptance tests on the customer's own documents. | From $2,500 including build; hardware at cost + 10% |
| 5 | **Managed care** | Monitoring, backup verification, monthly update window, quarterly review, remote support; on-site within Calgary. | Home $150–$350 / month · Business $450–$1,500 / month |

A customer with their own hardware can start at any rung; a customer who wants the
box and the care can take rungs 4 and 5 without rung 3.

## 4. Included and excluded

**Included in a typical implementation**

- a written scope with acceptance tests agreed before work starts;
- hardware selection, purchase coordination, assembly, and burn-in;
- model and runtime installation, pinned to a known version;
- workflow configuration against the customer's real (or redacted) documents;
- local inference default; no customer content leaving the building without written instruction;
- backup job configured to the destination the customer chooses, with nightly exit and size checks;
- administrator documentation and a short handover session;
- one revision round inside the agreed scope.

**Excluded unless separately scoped and quoted**

- foundation-model training or fine-tuning (we install and configure models; we do not train them);
- custom application development beyond configuring an existing tool;
- migrating arbitrary line-of-business software or a whole file server;
- regulated-data programmes (health, legal, financial) without a written data-handling agreement and the customer's own compliance review;
- hardware warranty, repair, and replacement — those follow the vendor;
- 24/7 human on-call;
- electrical work, network cabling, and building modifications.

## 5. Onboarding

Five steps, each with an exit condition. No step starts before the previous one is
signed off in writing.

| Step | We do | Customer provides | Exit condition |
|---|---|---|---|
| 01 Conversation | Listen; map the job to a rung or decline it | The problem, the people, the constraints | A decision to walk through, or a clear no |
| 02 Walkthrough | Inventory devices, network, documents, workflows, and privacy boundaries; write findings | Access, a decision-maker, sample documents (redacted is fine) | Written findings accepted |
| 03 Scope & quote | Fixed deliverables, acceptance tests, exclusions, timeline, price | Confirmation of budget and dates | Signed scope |
| 04 Install & acceptance | Hardware, models, workflows; test with the customer's documents | Power, space, network details, a test corpus | Acceptance tests pass; customer signs off |
| 05 Handover & care | Documentation, admin training, backup verification; offer managed care | A named administrator | Handover complete; care plan optional |

Typical elapsed time: home 1–2 weeks from signed scope; small business 3–6 weeks
depending on document volume and hardware lead time.

## 6. Support model

- **Machine monitoring, 24/7.** Automated checks watch the box, the services, disk,
  and the backup job; alerts reach us, not a call centre.
- **Human support, weekdays.** Monday–Friday, 09:00–17:00 America/Edmonton. Urgent
  "the system is down" gets a same-business-day response; everything else the next
  business day.
- **Planned maintenance.** One monthly update window agreed with the customer:
  runtime and model updates, applied from a pinned version, with a rollback point.
- **Backups.** Nightly, to the destination the customer designates, with exit and
  payload-size checks. Restore is tested before handover and on request.
- **On-site.** Calgary metro included in a care plan; elsewhere in Alberta by
  arrangement.
- **Escalation.** The named technician owns the ticket; the customer always has a
  person to call, not a queue.

Deliberately not offered: a 24/7 human on-call rota, a four-hour hardware replacement
guarantee, or an uptime percentage we cannot control end to end.

## 7. What the customer owns

- the hardware, outright, with the vendor warranty in their name;
- the model weights and runtime, subject to their licences;
- every document, message, and database the system touches;
- the configuration, exported and documented at handover;
- the accounts and credentials, held by them;
- the backups, at a destination they choose.

Leaving is allowed. On exit we hand over a working system, an export of the
configuration, and a written note of what depends on what. No lock-in, no hostage
data, no "contact us to export your own files".

## 8. Privacy and on-device guarantees

- Inference runs on the customer's hardware by default. Cloud models are used only
  when the customer asks in writing and understands what leaves.
- The stack is configured not to call out at runtime. Model and package downloads at
  install time are one-time and disclosed.
- No analytics, tracking pixels, or cookies on jumex.org; the site needs no account.
- Remote access is customer-approved per session, time-boxed, and logged.
- Backups are encrypted at rest at the destination the customer chooses.
- Customer content is never used to train a model, ours or a vendor's.
- Deletion and export are honoured on request, with a written confirmation.

## 9. Honest boundaries — what we do not promise

- **Perfect answers.** Local models are useful and imperfect; we configure guardrails
  but we do not promise accuracy percentages we have not measured on the customer's data.
- **Cloud elasticity.** One box has one card and a fixed context; we size for the job
  and say when the job has outgrown it.
- **A 99.99% SLA.** We monitor, we respond, and we keep a rollback point. We do not
  sell five nines on hardware and upstream software we do not manufacture.
- **Zero maintenance.** Models, runtimes, and operating systems move; care exists
  because updates are real work.
- **Regulated-data compliance for free.** Health, legal, and financial data need the
  customer's compliance review and a written agreement before we touch them.
- **Unlimited scope.** A fixed scope is a feature. New work is a new quote.
- **Instant availability.** One small team, a limited number of concurrent engagements.
- **Any brand name we have not earned.** No customer logos, testimonials, or
  benchmarks appear on the site until a customer agrees in writing and the number is
  reproducible.

## 10. Real proof points

Only what exists, with dates:

- **The fleet itself:** local inference on current-generation accelerators, a
  resident agent team with distinct remits, a versioned model stack, nightly
  restic backups, revision-pinned deploys with smoke proofs, and durable local
  memory; cloud models only on explicit written instruction (PRODUCT.md, 2026-12).
- **Absinthe Probe** (2026-08-18): a 27B model refused a subtly corrupted model
  card, read its own GGUF metadata and tensors, and disclosed its true architecture;
  published with diagrams, raw events, and the full transcript at
  `www.jumex.org/paper/absinthe-probe`.
- **Opentanks Live** (live 2026-11-05; `/otl/` build 2026-11-11): a Rust simulation
  with an authoritative server and a WebGL client, held byte-identical against
  reference transcripts by the fleet's own fidelity gates.
- **BEE INC** at `apt.jumex.org`: a private hive for senior life with a concierge
  that answers, running inside the same perimeter — a working example of a
  home-shaped deployment.
- **A community deployment** is in service with a Calgary condo community; it is
  deliberately unnamed on the public site for now.
- **Field notes** carried on jumex.org since 2026-11-03: harness discipline, GPU
  fill, local memory, and backup-as-safety-net — each dated and each learned at cost.

## 11. Before launch

Decisions still needed, none of which block the page:

- sign-off on the indicative ranges and the care-plan bands;
- insurance and contract template for on-site work;
- approved hardware vendor list and lead times;
- wording review for the regulated-data exclusion;
- travel radius outside Calgary metro.
