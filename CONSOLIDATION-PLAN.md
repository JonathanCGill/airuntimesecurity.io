# Consolidation Plan: One Site, Principles First

Status: **draft for review, revision 2**. Nothing has been moved, deleted or redirected yet.
Prepared 4 December 2026.

## Decisions so far

- **airuntimesecurity.io stays and is repurposed.** It is the most visited site and the news keeps it current. **aisecuredbydesign.io closes**: its useful content moves here and its URLs redirect.
- **Principles, not a framework.** An architect uses their organisation's framework first and the regulation of their country or region second. This site does not compete with either. It argues for runtime risk management, states the principles, and shows how to apply them inside whatever framework the reader already has.
- **MASO is retired as a framework.** Its ideas become the principles. The full specification is frozen as a dated reference, not deleted.
- **New section: AI for the security architect.** How to use AI tooling to assess risk, threat model and review designs, and where not to trust it.
- **The news stays** as the live part of the site, with verdicts written against the principles instead of MASO control IDs.

## The aim

**The argument:** prevention fails, so AI risk has to be managed while the system runs. Design for it, watch it, and be able to stop it.

**Three tests for every page:**

1. **Consolidate.** Is this the only page making this point? If two pages make it, merge them.
2. **Simplify.** Does an architect need this to design, review, run or stop an AI system? If not, archive it.
3. **Salience.** Does the page open with its one-sentence takeaway, and does it point to the authoritative source (OWASP, NIST, ISO, the reader's regulator) before adding its own view?

## What exists today

| | airuntimesecurity.io | aisecuredbydesign.io |
|---|---|---|
| Pages | 268 | 96 |
| Words (approx.) | 615,000 | 150,000 |
| Unique to the site | most | 51 pages, about 70,000 words |
| Shared with the other site | 43 pages | 43 pages |

Of the 43 shared pages, 30 differ only in link paths or a few words. **13 have drifted in substance** and need one reconciled version: `README`, `core/README`, `core/controls`, `core/emerging-controls`, `core/iam-governance`, `core/judge-assurance`, `core/memory-and-context`, `core/risk-assessment`, `core/risk-tiers`, `glossary`, `infrastructure/README`, `infrastructure/policy/README`, `infrastructure/handoff-matrix`.

**The news depends on MASO.** Each entry carries a "MASO verdict" block citing control IDs: 232 citations of 61 controls on the current page. `hooks/news.py` turns these into the scoreboard, the index by control on `validated-against`, and the "Seen in the wild" sections on control pages. Retiring MASO means changing that format (Phase 3).

## Should MASO be kept?

**Recommendation: retire it as a framework, keep its ideas, freeze the text.**

For retiring it:

- Architects adopt their organisation's framework and their regulator's requirements, not an individual's. MASO competes for a slot nobody is offering.
- 245 controls is a maintenance commitment that grows with the market. Principles age slowly.
- The ideas that make MASO distinctive (containment over evaluation, declared intent, per-agent identity, stop authority, proof before action) survive intact as principles. Very few of the 245 controls carry an idea the principles do not.

What retiring it costs, and how to limit that:

- **A named artefact helps standing.** People cite named things. The principles get a short, stable name and a numbered list that can be cited ("Principle 5").
- **Inbound links and past citations.** The specification stays published as *MASO 1.0 (December 2026)*, frozen, with a banner saying so, a tagged release and a PDF. Links keep working.
- **The news history.** Archived verdicts keep their MASO control links, which resolve to the frozen specification.

## Terminology

One rule, used on every kept page and in the news:

- **Monitoring agent:** a model that reads logs and telemetry across agents and applications and **warns**. It does not block anything. This is the default use of AI in runtime security.
- **Judge:** a model that **decides**: it gates, blocks or approves an action. Reserved for high-risk applications.

The site currently uses "Model-as-Judge" on about 147 pages, mostly for what this rule calls monitoring. Kept pages are rewritten to the rule; frozen and archived pages keep their wording.

## Target structure

Seven sections, about 75 pages in the navigation, down from about 320 across both sites.

### 1. Start (4 pages)

| Page | Source |
|---|---|
| Where to begin | Merge `start` and `reading-paths`. One sequence: the argument, the principles page, applying them in your framework, then the news |
| Should you use AI? | Merge `should-you-use-ai`, SbD `how-to/should-you-use-ai`, `strategy/use-case-filter` |
| AIRSLite: seven things before you ship | `minimum-viable-airs` |
| FAQ | `faq`, rewritten around the principles-first position |

### 2. Principles (1 page, new)

One page, about 2,000 words: the core principles of AI security, with runtime as the emphasis. Each principle gets a number, one sentence, a short paragraph on why it holds, one line on how to check you meet it, its OWASP, NIST and ISO 42001 references, a link to one supporting essay for depth, and a "Seen in the wild" count from the news. Numbered anchors (`#p5`) make each principle citable and give news verdicts a target. This page fixes the house position on the points the site review found contested, so it is written first.

| # | Principle | Drawn from |
|---|---|---|
| 1 | Decide whether AI is the right tool before securing it | `should-you-use-ai`, `strategy/use-case-filter` |
| 2 | Know what you deploy: the model, the data, the tools, and where each came from | SbD model selection and provenance pages, `insights/you-dont-know-what-youre-deploying` |
| 3 | Prevention will fail, so record what every agent and application does, and manage the risk while the system runs | `what-is-ai-runtime-security`, `insights/why-ai-security-is-a-runtime-problem`, `insights/why-guardrails-arent-enough`, `insights/the-flight-recorder-problem`, `extensions/technical/runtime-telemetry-reference` |
| 4 | Layer the controls: prevent, monitor, decide, contain. Guardrails prevent, monitoring agents warn, the owner (or, at high risk, a judge) decides, the breaker contains | `architecture`, `aso/index`, `core/controls` |
| 5 | Contain with infrastructure, not instructions, and prove what you can before the action | `insights/why-containment-beats-evaluation`, `insights/infrastructure-beats-instructions`, SbD `core/injection-resistant-design`, `maso/controls/formal-action-verification` |
| 6 | Every agent has its own identity, and authority does not pass down a chain | `insights/when-agents-talk-to-agents`, `insights/the-orchestrator-problem`, `core/iam-governance` |
| 7 | Define what the system is for, and let that purpose set its limits. Enforce the purpose structurally first (access, tools, skills, data). Watch behaviour against the purpose through the logs (principle 8), and add model-based monitoring where its inferences add value enough to justify the cost | `insights/containment-through-intent`, `insights/intent-versus-action`, `maso/controls/agentic-task-mandate` |
| 8 | Monitoring agents warn; judges decide, and only where the risk earns it. Like reading the cockpit voice recorder and the flight data recorder live, a monitoring agent reads the logs across agents and applications and asks whether what the system was told and meant to do matches what it actually did. It warns, giving the application owner the discretion and the reasons to make a choice. A judge, a model that gates or blocks an action, is reserved for high-risk applications, because it costs more, adds delay and makes the call itself. A person remains accountable either way | `maso/controls/comoverlay` (expected vs real), `insights/judge-detects-not-decides` (rewritten), `insights/the-flight-recorder-problem`, `insights/humans-remain-accountable`, `extensions/technical/behavioral-anomaly-detection` |
| 9 | Know who can stop it, and what happens when they do | `pace-resilience`, PACE sections |
| 10 | Scale the controls to consequence and autonomy. Monitoring suits most systems; judges, human approval and proof before action are added as the consequence rises | `insights/risk-tier-is-use-case`, `core/risk-tiers`, MASO tiers |

The supporting essays linked from the page stay in Analysis or the frozen reference; the page itself does not depend on them.

### 3. Apply (about 12 pages)

How to use the principles inside the reader's own framework and regulation.

| Page | Source |
|---|---|
| Working within your organisation's framework | New. How to map the principles onto an existing control framework, find the gaps, and argue for the runtime ones |
| The runtime checklist | `maso/essentials` rewritten as about 25 checks grouped under the ten principles, each mapped to OWASP and NIST. No MASO IDs |
| Regulation by region | New landing page. EU AI Act (from the crosswalk and risk tiering pages), UK, US federal and state, others. Points to the official text; says which principles each regime touches |
| Standards at a glance | OWASP LLM and Agentic Top 10, NIST AI RMF, ISO 42001, CSA AICM, MAESTRO: what each is for and when to use it. Replaces the per-control crosswalks |
| Risk classification | SbD `getting-started/risk-classification` reconciled with `core/risk-assessment` |
| Threat modelling | SbD `threat-modelling` with `extensions/templates/threat-model-template` |
| Designing expected telemetry | SbD `getting-started/expected-telemetry` |
| Testing before deployment | Merge SbD `testing-strategy`, `adversarial-testing`, `extensions/templates/testing-guidance` |
| Production readiness | SbD `getting-started/production-readiness` |
| Worked examples (LOW to CRITICAL) | One set of five, merged from SbD `how-to/*` examples and `extensions/examples/01` to `05`; verdicts by principle |

### 4. AI for the Security Architect (about 7 pages, new)

The section an architect would use in their own work. Sources: SbD `getting-started/design-assurance` (AI design reviewer, its role and limits), `extensions/templates/judge-prompt-examples`, `core/when-the-judge-can-be-fooled`.

| Page | Content |
|---|---|
| Using AI in security architecture | What AI tooling is good at in architecture work and what it is not. The same rule as the judge: it finds and drafts, a person decides and signs |
| Threat modelling with AI | Feeding a design to a model, getting a structured threat model, checking it against a method, catching what it misses |
| Design review with AI | Reviewing documents, diagrams and IaC against the principles and your organisation's standards. Deterministic checks first, AI for the rest |
| Risk assessment with AI | Drafting assessments, testing assumptions, and keeping the scoring with a person |
| Finding the regulation that applies | Using AI to identify obligations by region, and verifying every one against the official text |
| Securing your own AI tooling | The reviewer reads untrusted content, people anchor on a clean report, confidential designs leave your boundary. Controls for each |
| Prompt library | Reusable prompts for the tasks above, maintained as one page |

### 5. Operate (about 10 pages)

**Monitoring agents: expected vs real**, rewritten from `maso/controls/comoverlay` as the practical page for principle 8. From `extensions/technical`: behavioural anomaly detection, log analysis pipeline, model-as-judge implementation (for high-risk use), distill judge SLM, runtime telemetry reference, SOC integration, behavioural anomaly detection, NHI lifecycle, cost and latency. Plus `extensions/templates/ai-incident-playbook` and `maso/red-team/red-team-playbook` (rewritten against the principles). The SDK stays as one entry (`sdk/*`), because it is working code.

### 6. News and Analysis (the live section)

- **News** keeps its current cadence. Verdict blocks change from "MASO verdict" with control IDs to **"Which principle would have stopped it"**, linking to the principle's anchor (for example `principles.md#p5`) and naming the specific failure point, and the matching OWASP or regulatory reference.
- **Analysis**: `under-the-headlines` style pieces drawn from the news, plus about eight kept essays: `where-the-attacks-landed`, `the-verification-gap`, `the-mcp-problem`, `the-visibility-problem`, `the-flight-recorder-problem`, `the-evidence-gap`, `the-model-is-optional`, `walkthrough-chevrolet-1-dollar`.
- The principles page shows a **"Seen in the wild"** count per principle, built from the news and linking to the matching entries, replacing the sections on control pages.

### 7. About (6 pages)

`about`, `maturity` (absorbing `validated-against`), `changelog`, `downloads` (including the frozen MASO 1.0 PDF), `references`, `glossary` (merged with the SbD unified taxonomy).

## Frozen reference

Published, linked from About and Downloads, out of the main navigation, with a banner: *"Frozen December 2026. Retained for reference; the current position is the Principles."*

- MASO 1.0: overview, 11 control domains, tiers, Comoverlay, risk register, threat intelligence, stress tests, Essentials as ranked.
- Infrastructure controls (85), catalogue, mappings and platform patterns. Policy as code moves to Operate if analytics show use.
- Single-system control pages (`core/*`) whose substance now lives in the Principles.

## Archive

Out of the navigation and the build, moved to `archive/site-2026-12/` with full text, URLs redirected to the nearest kept page. Nothing is deleted.

| Section | Pages |
|---|---|
| Insights not kept above | about 45 |
| Strategy | 13 (use-case filter and progression folded into Start and Apply) |
| For Your Role | 10 (replaced by a short paragraph per role on Where to begin) |
| Extensions, technical, not kept under Operate | about 20 |
| Extensions, regulatory | 13 (EU AI Act content folded into Regulation by region) |
| Templates not used elsewhere | data retention, model card, vendor questionnaire |
| `fast-lane`, `select`, `quick-start`, `library`, `implementation-guide` | 5 (`select` kept if analytics show use) |
| SbD build pages: model selection, platform selection, DevOps, MLOps | about 25. Not runtime, and covered well by OWASP, NIST SSDF and SLSA. Archived in this repository so nothing is lost when the SbD repository closes |

## Closing aisecuredbydesign.io

1. Copy the SbD pages that are kept or archived into this repository (Phase 2), so its content survives the closure.
2. Point every SbD URL at its new home. GitHub Pages cannot send a server-side 301, so use a redirect at the domain registrar or a CDN; a meta-refresh build of the SbD repository is the fallback.
3. Keep the redirects for at least a year, then let the domain lapse or keep it parked.
4. Archive the SbD GitHub repository (read-only) with a README pointing here.

## Phases

| Phase | Work | Output |
|---|---|---|
| 0. Decide | Check analytics on both sites. Confirm: MASO retired and frozen, the judge position for agent actions, the principles' name | Confirmed page list |
| 1. Principles | Write the one principles page | Live beside the old site |
| 2. Import | Bring SbD content into this repository: Apply pages, AI for the Architect sources, archived build pages | Everything in one repository |
| 3. News | Change the verdict format to principles, update `hooks/news.py` (scoreboard by principle, "Seen in the wild" counts on the principles page), leave archived verdicts as they are | News running on the principles |
| 4. New sections | Write Apply, AI for the Security Architect, rewrite Start and Home | The new site |
| 5. Prune and freeze | Move archived pages out, freeze MASO and the control pages with banners, add redirects, new navigation | Simplified site |
| 6. Close SbD | Redirect the domain, archive the repository | One site |

Each phase is a separate commit and can be published on its own. The site works between phases.

## Open questions

1. **Analytics.** Which pages carry the traffic? This confirms or overrides the archive list.
2. **The judge's role for agent actions.** Proposed: the judge flags; a fixed rule or a person makes the call; for agent actions, a fast check may hold the action until that call is made.
3. **A name for the principles.** Something short and citable, for example *The AIRS Principles* or *Runtime Principles*.
4. **The training portal** (airuntimesecurity.co.za) draws on both sites. Does it stay, and which pages does it link to?
5. **SbD repository write access.** Redirecting and archiving it needs the repository attached to a session with push access.
