# Peer audit — AI implementation agencies serving SMB / local / regional clients

**Prepared for:** jumex.org rebuild (Jumex AI Fleet — sovereign, local AI infrastructure for communities)
**Date:** 2026-12-12
**Method:** web search + homepage fetch (curl, desktop UA, HTML→text). Every site below was actually fetched on 2026-12-12 unless marked. Claims in *quotes* are the site's own words, not verified facts about the agency — that distinction matters for the synthesis.
**Scope note:** 10 real agencies/consultancies, weighted to Alberta and BC because that is Jumex's home market. Fetched homepage HTML is cached at `/tmp/lanes-2026-12-12/sites/*.html`, text at `/tmp/lanes-2026-12-12/text/*.txt`.

One candidate, `abtransform.ca` (found in search as "AI Consultant Calgary | Small-Business AI Consulting"), returned **HTTP 402 `DEPLOYMENT_DISABLED`** on fetch — the deployment is suspended. Excluded; recorded here because a dead peer site is itself a signal about the fragility of this niche.

---

## 1. The Automators — Calgary, AB

- **URL:** https://theautomators.ai/
- **Positioning:** "Calgary-based AI automation agency" shipping custom agents, voice agents and workflow automation "for companies who care about outcomes, not buzzwords."
- **Hero claim:** *"AI automation that gives your team its time back."* Sub: "We build custom automation, voice agents, and workflows for companies who care about outcomes, not buzzwords. We only build what will actually move your numbers."
- **Services IA (top-level):** AI Agent Development (hub with 11 sub-capabilities: agentic/multi-agent, copilots, computer-use/RPA, finance & accounting, voice agents, chatbots, document processing, workflow automation, predictive analytics, HR & talent, predictive maintenance & IoT) · AI Operating Systems (flagship) · AI Marketing · AI Consulting · AI Training & Enablement · Web & Mobile Development · Industries · Pricing · Blog.
- **Proof elements:** metric row (50,000+ hours eliminated as of 2026, 30+ businesses, 99.9% uptime); a 27-name client logo marquee including TC Energy, mCloud Technologies, GenCon; three named case studies with numbers (bobbie.ai 2,000+ users / 800+ paid subs / 14 wks; HVAC 25% energy cut; 15+ sites, 40% organic lift); eight 5.0 Google reviews with names and dates; founder/engineer bios with LinkedIn; a "Most AI agencies vs The Automators" comparison table; live-status UI chips throughout ("running", "6 agents live", "0 errors / 24h").
- **Pricing transparency:** High. "From $3,000" project floor, USD $125/hr or CAD $175/hr, payment plans and retainers, model usage billed separately, dedicated `/pricing/` page, and a "hire a person vs build it once" cost table.
- **Primary CTA:** "Book a free consultation" (30-minute call), secondary "Calculate your ROI" tool; phone number in header and footer; contact form at the bottom.
- **Design language:** Dark-first with a light-mode toggle; editorial serif italic accents in headlines; monospace terminal/HUD motif (status bars, `> trigger: event received` lines) to make an abstract service feel like running infrastructure; dense one-page narrative: hero → proof → method → offer grid → pricing → founder note → cases → comparison → reviews → FAQ → contact.

## 2. MakeAI Consulting — Calgary, AB

- **URL:** https://makeai.ca/
- **Positioning:** Calgary AI consulting across "AI Strategy / AI Analysis," explicitly offering on-premise servers for privacy-sensitive clients.
- **Hero claim:** *"We are AI Consultants in Calgary. We Provide AI Consulting. AI Strategy. AI Analysis."* Sub: "Does your business need help transitioning to AI, but doesn't know where to start? We can help."
- **Services IA:** a 14-tile service grid (AI Business Strategy, AI Consulting, Competitor Analysis, Cost-Benefit Analysis, Document Analysis, Image Analysis, Market Analysis, Marketing Strategy, Sales Strategy, Transition Planning, Video Analysis, Voice Synthesis…); Local AI Solutions vs Cloud AI Solutions as a two-card split; "Why work with MakeAI"; FAQ-style "Has your business joined the AI race?"
- **Proof elements:** weakest of the set — no client logos, no case studies, no metrics, no testimonials. Credibility rests on the on-prem/cloud distinction and generic reassurance bullets.
- **Pricing transparency:** None. No prices, no ranges, no engagement shape. Phone CTA only.
- **Primary CTA:** "Call 587-885-8275" — the phone number is the hero CTA, repeated as a button.
- **Design language:** Light, dated WordPress: stock photography (transformation-journey graphic, generic office imagery), near-duplicate H1 repeated twice in the markup, no typographic voice. Reads like a 2019 local-services site.

## 3. WebAI Consulting — Calgary, AB

- **URL:** https://webaiconsulting.ca/
- **Positioning:** Solo-founder AI consulting for small businesses, "fixed-fee audit first, one measurable pilot, then build."
- **Hero claim:** *"I help small business owners automate the busywork and recover lost revenue."* Sub: "AI consulting that starts with a fixed-fee audit and one measurable pilot — no hype, no vague promises."
- **Services IA:** How it works · Services · About · Book a free intro call. Services list: AI Readiness & Workflow Audits · Workflow & Process Automation · Custom AI Agents & Chatbots · CRM & Sales Automation · Staff AI Training & Enablement · AI Policy & Governance Setup · Fractional AI Leadership.
- **Proof elements:** trust chips under hero ("Fixed-fee audit first · One pilot, one result · Calgary-based, serving Canada"); a problem-framing block (missed calls, no-shows, manual follow-up, repetitive admin); a specialty callout for appointment-based businesses (dental). No logos, no case-study metrics, no testimonials — proof is the method and the named founder.
- **Pricing transparency:** Medium-high on *shape*, zero on *numbers*: "AI Readiness Audit — fixed fee; Pilot & Build — project-based; Ongoing Support — monthly retainer; contact for pricing."
- **Primary CTA:** "Book a free intro call →" (repeated 3×), plus a direct email address in the footer.
- **Design language:** Light, clean, single-column, founder-voice ("I help…", "I'll tell you honestly"); small-caps section labels; restrained palette; no stock photography. Personal-brand minimalism.

## 4. Skipscale — Calgary, AB

- **URL:** https://www.skipscale.ca/ (also ranks via https://www.skipscale.ca/ai-consulting-calgary/)
- **Positioning:** "Calgary's Local AI Consulting Firm" selling an AI receptionist ("Skippolo") plus workflow automation.
- **Hero claim:** *"Calgary's Local AI Consulting Firm"* — H1 is the geo keyword, not a benefit. Sub: "Calgary's business owners know they need AI to stay ahead of the competition."
- **Services IA:** Home · Contact · Benefits · Blog. Body: "What Skippolo Will Do for You" — answers every call, instant lead capture, automates workflows, reduces operational costs.
- **Proof elements:** counter metrics ("135,000 Tasks Completed", "4.8 Stars Rating" — and a conflicting "+52,000 Tasks Completed" further down the same page); three attributed testimonials with initials and job titles (Jeff K CEO, Arjun S Marketing Director, Matt D Dental Clinic Owner) and star widgets; a repeated 5-star block. No logos, no case studies.
- **Pricing transparency:** None. Form only.
- **Primary CTA:** an inline contact form ("Get In Touch with Our Calgary AI Consulting Firm") in the first screenful — no calendar, no phone in the hero.
- **Design language:** Light, default-WordPress look; inconsistent heading scale; the same stats repeated with different numbers; blog-link footer. Functional but low-craft — the kind of site a buyer compares against a better one and leaves.

## 5. PacificAI Systems — Vancouver, BC

- **URL:** https://pacificai.systems/
- **Positioning:** "Canadian AI & technology company" that runs its own vertical AI products (auto transport, gravel hauling, driver training) and sells production-grade custom AI.
- **Hero claim:** *"AI that keeps Canada moving."* Sub: "We build and operate a suite of AI platforms for auto transport, gravel hauling, and commercial driver training — and deploy production-grade custom AI that automates operations and accelerates revenue."
- **Services IA:** Products (AutoHauler AI, Hauler AI, RockHaul AI, RoadReady AI — each with its own domain) · Services (AI Automation, AI Consulting & Strategy, AI for Small Business, Enterprise AI, AI Chatbots & Agents, AI Marketing & Data Center) · Industries (10+) · Resources/Blog · Company · Book a Demo.
- **Proof elements:** rotating counters ("0% efficiency improvement", "0+ automations deployed", "0x faster response" — rendered as animated zeros in the fetched HTML); three case studies with numbers (87% faster compliance review, 4h→11s lead response, 3x patient throughput); three named testimonials with name/title/company; a product dashboard mockup in the hero; trust row (PIPEDA compliant, Canadian data residency, audit logs, RBAC); "50+ clients, 150+ systems, 98% retention"; 200+ integration logos.
- **Pricing transparency:** Low. "Entry-level automation packages for small teams start affordably" — no numbers anywhere; the FAQ deliberately answers cost with a non-answer.
- **Primary CTA:** "Book a Demo" (header) and "Book a Strategy Call" (hero); secondary "Get a Demo / Contact Sales" at the bottom.
- **Design language:** Dark, technical, dashboard-forward: product screenshots as hero art, animated counters, badge rows, dense footer (services / products / industries / locations / company). Positions as a *product company*, not an agency — and says so explicitly ("We're not an agency. We're your AI engineering partner").

## 6. SyncSpark — Richmond / Metro Vancouver, BC

- **URL:** https://syncspark.ca/
- **Positioning:** Growth agency for local businesses: SEO + AI-search visibility + websites + ads, with a custom-AI arm ("grounded in your data, cited to the source").
- **Hero claim:** *"Turn searches into calls, bookings and sales."* Sub: "For local businesses and online stores… We take it off your plate. Monthly plans from $1,000. Website included."
- **Services IA:** Services (monthly plans; new website; SEO/AI-search fixes; Google Ads; Shopify; trades & contractors) · Pricing · Our work · Custom AI · Blog · Free scorecard · Book a Call.
- **Proof elements:** a single sharp case study told as a before/after (Line In Electric: "13,421 times on Google in October 2026" vs "about 250 a month before", sourced to Google Search Console with a stated month range); 4.6x revenue / 3.8x orders for a Shopify store; five named Google reviews with business names and trade; a free scorecard tool that grades a visitor's own site in 5 areas; "★ 5.0 on Google (7 reviews)"; "Source: Google Search Console, complete months May 2025 to Oct 2026".
- **Pricing transparency:** Highest of the set — actual plan prices ($1,000/mo, $1,500/mo, $2,000/mo above ~$3k ad spend), website from $3,000, AEO from $2,500, add-on $99/mo, 6-month minimum, "prices in CAD plus GST", "$500 off first month", "the site stays yours". A long FAQ answers cost questions line by line.
- **Primary CTA:** "Get my free consultation" + click-to-call/click-to-text "(604) 330-3947" + the free scorecard as a low-friction entry.
- **Design language:** Light, dense, small-type business site; price tables; heavy local-SEO scaffolding (city landing pages, Chinese-language pages, "where to start" router). Not beautiful, but ruthlessly legible to a $1–3k/mo buyer.

## 7. Sense & Motion — Vancouver, BC

- **URL:** https://senseandmotion.ai/
- **Positioning:** Vancouver AI consultancy for organizations in BC and across Canada — strategy, training, and custom solutions, "built with your people."
- **Hero claim:** *"Sense. Adopt. Move."* Sub: "AI that fits your work, built with your people… One team for AI strategy, training, and custom solutions."
- **Services IA:** Our Approach · Our Work · Meet Sam (the founder) · Newsletter · Connect. Three pillars: strategy / training-adoption / custom solutions.
- **Proof elements:** three named client testimonials with role and organization (Taymor Industries, MOSAIC settlement programs, United Way BC) — the strongest *institutional* references in the set; "Trusted by leading BC & Canadian organizations"; case studies framed as handovers the client can run alone. No metric counters, no logo wall visible in text.
- **Pricing transparency:** None — "Book a discovery call."
- **Primary CTA:** "Book a discovery call" (repeated), plus Connect.
- **Design language:** Minimal editorial: cream/light palette, serif display face (`var(--font-serif)`), three-word imperative hero, very short copy blocks, generous whitespace, no stock imagery in the text layer. Reads like a design studio that happens to do AI — which is exactly its differentiator.

## 8. Vancouver AI Consulting — Vancouver, BC

- **URL:** https://vancouveraiconsulting.com/
- **Positioning:** Small Vancouver practice doing custom AI development, AI product discovery, and compliance analysis for Canadian SMEs.
- **Hero claim:** *"The AI edge is already here. Are you using it?"* Sub: "We help Canadian companies automate the boring tasks, and let your employees focus on the work that truly matters."
- **Services IA:** Services · Case Studies · Process · Contact · Book a meeting. Three numbered services: Custom AI Development, AI Product Discovery, Compliance Analysis.
- **Proof elements:** third-party statistics as authority (BDC April 2026: 30% of Canadian SMEs used AI in 2025; 24% more productive; $100B potential value by 2030 — each cited to BDC / Microsoft Canada / Accenture); three case studies with impact lines (38% faster proposal generation via RAG; NLP feedback clustering; real-estate deal scorer); a "fear block" (knowledge gap, wasted spend, data privacy liability, competitors not waiting); team blurb ("5 years in software"). No client names, no logos.
- **Pricing transparency:** None; "Book a free 30-minute discovery call."
- **Primary CTA:** "Book a meeting" (header + repeated) and "Send an email".
- **Design language:** Light with a pale indigo wash (`#EEF1FF`), emoji-as-icons (⚙️ 🧭 🔒 ⚠️ 💸), stats-first hero support, four-step process. Generic-modern SaaS-adjacent; credible but anonymous.

## 9. Chanan Consulting — Vancouver, BC

- **URL:** https://www.chananconsulting.com/
- **Positioning:** "AI that actually works for your business" — Claude-specific (Anthropic) implementation for growing businesses.
- **Hero claim:** *"AI that actually works for your business."* Sub: "Chanan Consulting helps businesses cut through the AI hype — designing, building, and training you on Claude-powered workflows that save real time and create real results."
- **Services IA:** Services · Process · About · Contact · Get Started. Four services: AI Strategy, Implementation, Team Training, Ongoing Support (retainers).
- **Proof elements:** trust line ("No AI background required · Powered by Claude (Anthropic) · Results in weeks, not months"); four-step "Know before you build → We build it with you → Skills that stick → Your AI partner"; free 45-minute consultation; response-time promise ("within 1 business day"); a "Powered by Claude · Built with care in Vancouver" footer badge. No client names, no metrics, no case studies.
- **Pricing transparency:** Low — "Monthly retainer packages"; no numbers.
- **Primary CTA:** "Book a Free Consultation" (header + hero + closing) and a detailed contact form with a service dropdown.
- **Design language:** Dark (black hero, `#000` surface), modern geometric sans, numbered section eyebrows ("01 — What We Do"), tight copy. Vendor-badge positioning ("Powered by Claude") does the trust work that case studies would otherwise do.

## 10. Lepimentel Consulting — Vancouver, BC

- **URL:** https://www.lepimentelconsulting.ca/
- **Positioning:** Founder-led AI product studio: "AI Solutions Built for How You Actually Work," shipping named products (SpotOn, LearnROI) plus custom AI/ML.
- **Hero claim:** *"AI Solutions Built for How You Actually Work."* Sub: "We partner with businesses to design, build, and deploy AI that solves real operational problems — from custom SaaS products to enterprise-scale ML pipelines."
- **Services IA:** Solutions · Success Cases · SpotOn (product page) · About · Contact. Capability blocks: Agentic AI Workflows, ML & Predictive Analytics, Custom AI Software.
- **Proof elements:** strongest case-study craft in the set — an interactive SpotOn dashboard demo embedded on the homepage (live-ish metrics, AI weekly digest, anomaly detection, advisor scorecard), and the headline metric **8 min → 10 sec** vehicle-locate time at Audi Downtown Vancouver, with "3–5 days setup to go-live" and "90-day paid pilot" spelled out; prior enterprise work named (STEMCELL, Roche, Lululemon) with what was delivered; "48x efficiency gain" stat; founder bio with enterprise pedigree. Testimonials absent — replaced by product evidence.
- **Pricing transparency:** None in dollars, but the *engagement shape* is explicit: "90-day paid pilot, then partner rate", "on-site setup and training included, no credit card required".
- **Primary CTA:** "Let's Talk" (header + repeated + modal form with direct email fallback).
- **Design language:** Light with deep-navy (`#0F1B2E`) blocks and blue/green (`#3B82F6` / `#10B981`) data accents; product-UI-as-hero; "By the Numbers" band; enterprise-credential tone rather than SMB tone.

---

# Synthesis — what to adopt, what to avoid for jumex.org

Context that decides the call: Jumex sells something the ten sites above do **not** sell — *ownership*. Local inference on hardware the client (or community) controls, data that never leaves the building, no per-token meter running to a US cloud. That is a rarer and stronger claim than "we automate your workflows," but it is also harder to believe. The design job is therefore: **make sovereignty concrete and verifiable, not mystical.**

## Patterns worth adopting

1. **Outcome-first hero with one measured number, then proof immediately below.** The Automators ("gives your team its time back" + 50,000 hours / 99.9% uptime), Lepimentel (8 min → 10 sec), SyncSpark (13,421 Google impressions, sourced to Search Console with the month range). For Jumex the equivalent numbers are already in hand and *provable*: tokens/sec on the resident lane, uptime, cost per million tokens versus cloud, and "zero bytes of client data left the site."
   - **Do it like SyncSpark, not like PacificAI:** state the measurement window and the source ("measured on our dam lane, 2026-12-04 → 12-11, from our own request logs").

2. **A staged, published entry ladder.** WebAI's audit → pilot → build → retainer; Automators' "from $3,000"; SyncSpark's actual monthly prices plus "the site stays yours." SMB and community buyers do not buy transformations, they buy a first step with a known price. Jumex should publish three named rungs with real numbers — e.g. *Readiness assessment (fixed fee) → One workflow on your own box (fixed build) → Community/consortium hosting (monthly)* — and say who owns the hardware at each rung.

3. **Productize the offer into named things, not a service menu.** PacificAI runs four named products with their own domains; Automators names its flagship "AI Operating System"; Lepimentel names SpotOn and LearnROI and shows the product UI. A sovereign-AI company especially needs nouns: *Fleet Box* (the appliance), *Community Cloud* (the shared local cluster), *Sovereignty Audit*. Names survive word-of-mouth; "AI consulting" does not.

4. **Show the machine running.** The Automators' status chips and terminal lines are decoration — but PacificAI's dashboard hero and Lepimentel's embedded live demo are the *honest* version of the same instinct: show the thing working. Jumex can go one better than any peer here because it actually operates infrastructure: a live panel on the homepage with real (sanitized) lane telemetry — models resident, ctx, tok/s, uptime — is a claim no competitor can copy without owning hardware.

5. **Named humans with verifiable links.** Automators (founder bios + LinkedIn), Sense & Motion ("Meet Sam"), WebAI (solo founder, first person). For a community-trust purchase, "who is accountable for this box in my building" is the real question. Faces, names, and a phone number beat a logo wall.

6. **Local, specific landing pages — and machine-readable local facts.** SyncSpark's city pages and "AI answers (ChatGPT, Perplexity, Google AI Overviews)" work is the sharpest regional play in the set: it sells *being the cited answer* and does the plumbing (llms.txt, schema, entity establishment). Jumex should own "local AI infrastructure in Alberta" in both Google and AI answers, with town/region pages that carry genuinely different content (which communities, which hardware, which regulations).

7. **Institutional references over consumer testimonials (the Sense & Motion pattern).** Named organizations with a role attached ("Senior Manager, Settlement Programs, MOSAIC") carry more weight for a community buyer than a wall of 5-star quotes. One named organization with a link and a permission-given quote is worth ten star widgets.

8. **A self-service diagnostic as the low-friction entry.** SyncSpark's free scorecard, Automators' ROI calculator. The Jumex analogue is obvious and better: a **sovereignty/readiness check** — "what would it cost you per year in cloud tokens, and what data are you currently sending off-site?" — that produces a real number for the visitor before any call.

## Patterns to avoid

1. **Unverifiable counters and placeholder stats.** PacificAI's "0%" / "0+" / "0x" counters (animated from zero in the HTML) and its 98% retention claim with no source; Skipscale's "135,000 Tasks Completed" contradicted by "+52,000" on the same page. **In this house this is disqualifying:** a number on jumex.org must be a measured number with a date, a window, and a method line. No counter that cannot be reproduced from a log.

2. **Invented-feeling testimonials.** Generic full names with no company link ("Sarah Chen, COO, Pacific Capital Partners"; "Arjun S, Marketing Director") read as fabricated even when they are not. Real references, linked, with permission — or none.

3. **Guarantee language.** "ROI visible within 90 days or we keep working" (PacificAI), "measurable ROI in 90 days" (Autom8Growth). For infrastructure, guarantees are liability and they signal hype. Replace with SLAs, baselines, and a measured first-90-days report.

4. **The 14-tile service grid.** MakeAI's near-duplicate "AI X Strategy" tiles and PacificAI's 6 services × 4 products × 10 industries dilute a positioning into a directory. Three pillars, maximum. A sovereign-AI company that also does market analysis and video synthesis reads as an agency with no thesis.

5. **Dated template sites with stock photography.** MakeAI (repeated H1, stock transformation graphic, phone-only CTA) and Skipscale (default WordPress, inconsistent type scale) actively cost trust; buyers use them as the "cheap option" comparison. jumex.org should never be the site a procurement person dismisses in one scroll.

6. **Contact-form-only conversion.** Skipscale's hero is a form; Chanan and Lepimentel funnel to a modal form. Local SMB buyers convert on a phone number or a calendar slot (SyncSpark leads with click-to-call/text and wins on it). Give a calendar, a phone, and an email — in the header.

7. **Aesthetic cosplay of infrastructure.** A terminal/HUD motif (Automators) only works because the company ships; copying the look without live systems is a tell, and Jumex's audience (boards, municipalities, co-ops) is exactly the audience that notices. If the site shows a status strip, it must be wired to something real.

8. **Anonymous "we" agency voice.** The strongest sites in this set are first-person and specific (WebAI "I help…", Sense & Motion "Meet Sam", Lepimentel's founder story). Jumex's differentiator is *local accountability*; an anonymous agency voice erases it. Name the seat, name the fleet, name the town.

## One-line verdict on the competitive field

The Alberta/BC SMB AI field is crowded with near-identical "we automate your busywork, book a free call, no prices" sites; the three that stand apart do so on **published prices** (SyncSpark), **named product evidence** (Lepimentel, PacificAI), or **editorial restraint and institutional references** (Sense & Motion). None of them sells sovereignty or owned hardware — that gap is Jumex's to take, provided every number on the page is one we can defend from our own logs.

---

## Evidence index

| Site | Fetched URL | Local cache |
|---|---|---|
| The Automators | https://theautomators.ai/ | `sites/theautomators.html` (via webfetch; pricing linked at /pricing/) |
| MakeAI | https://makeai.ca/ | `sites/makeai.html` (via webfetch) |
| WebAI Consulting | https://webaiconsulting.ca/ | `sites/webaiconsulting.html` |
| Skipscale | https://www.skipscale.ca/ | `sites/skipscale.html` |
| PacificAI Systems | https://pacificai.systems/ | `sites/pacificai.html` |
| SyncSpark | https://syncspark.ca/ | `sites/syncspark.html` |
| Sense & Motion | https://senseandmotion.ai/ | `sites/senseandmotion.html` |
| Vancouver AI Consulting | https://vancouveraiconsulting.com/ | `sites/vancouveraiconsulting.html` |
| Chanan Consulting | https://www.chananconsulting.com/ | `sites/chanan.html` |
| Lepimentel Consulting | https://www.lepimentelconsulting.ca/ | `sites/lepimentel.html` |
| (excluded) AB Transform | https://www.abtransform.ca/ | HTTP 402 DEPLOYMENT_DISABLED |

Search surfaces used: `web_search` queries "AI implementation agency Calgary Alberta small business automation consultancy" and "AI consulting agency Vancouver BC custom AI solutions SMB website" (2026-12-12). `opencode-websearch` MCP lane timed out and was not relied on.
