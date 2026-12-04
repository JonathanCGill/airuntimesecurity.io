# Consolidation Plan: One Site, Principles First

Status: **draft for review, revision 3**. Nothing has been moved, deleted or redirected yet.
Prepared 4 December 2026.

## Decisions so far

- **airuntimesecurity.io stays and is repurposed.** It is the most visited site and the news keeps it current. **aisecuredbydesign.io closes**: its useful content moves here and its URLs redirect.
- **Principles, not a framework.** An architect uses their organisation's framework first and the regulation of their country or region second. This site does not compete with either. It argues for runtime risk management, states the principles, and shows how to apply them inside whatever framework the reader already has.
- **MASO is retired as a framework.** Its ideas become the principles. The full specification is frozen as a dated reference, not deleted.
- **New section: AI for the security architect.** How to use AI tooling to assess risk, threat model and review designs, and where not to trust it.
- **The news stays** as the live part of the site, with verdicts written against the principles instead of MASO control IDs.
- **The site is organised around the reviewer's question:** traditional controls first, then what AI adds to prevent, detect and respond, and how to make the call under time pressure.
- **Monitoring agents warn; judges decide.** Monitoring is the default use of AI in runtime security; judges are kept for high-risk applications.

## The question the site answers

> As a security reviewer or architect, how do I secure AI that performs complex tasks, at high speed, with real-world impact, when I have limited time to make a decisive and accurate risk-based call? How do I prevent, detect and respond? Which traditional controls do I need, and how do I build on them?

The home page opens with this question. Every kept page helps answer some part of it.

**The answer in one line:** start from the traditional controls you already run, build the AI-specific layer on top for prevent, detect and respond, and make the call quickly with a short set of principles and the right questions.

**Three tests for every page:**

1. **Consolidate.** Is this the only page making this point? If two pages make it, merge them.
2. **Simplify.** Does a reviewer or architect need this to make the call, or to prevent, detect or respond? If not, archive it.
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

- **A named artefact helps standing.** People cite named things. The principles get a short, stable name and a numbered list that can be cited ("Principle 6").
- **Inbound links and past citations.** The specification stays published as *MASO 1.0 (December 2026)*, frozen, with a banner saying so, a tagged release and a PDF. Links keep working.
- **The news history.** Archived verdicts keep their MASO control links, which resolve to the frozen specification.

## Terminology

One rule, used on every kept page and in the news:

- **Monitoring agent:** a model that reads logs and telemetry across agents and applications and **warns**. It does not block anything. This is the default use of AI in runtime security.
- **Judge:** a model that **decides**: it gates, blocks or approves an action. Reserved for high-risk applications.

The site currently uses "Model-as-Judge" on about 147 pages, mostly for what this rule calls monitoring. Kept pages are rewritten to the rule; frozen and archived pages keep their wording.

## Target structure

Seven top-level sections, about 88 pages in the navigation, down from about 320 across both sites.

| Navigation | Contents |
|---|---|
| Start | Where to begin, the time-boxed review, should you use AI |
| Principles | One page |
| Secure | Foundations (traditional controls), Prevent, Detect, Respond |
| Apply | Your framework, regulation, standards, design method, worked examples |
| AI for Architects | Using AI tooling in your own review work |
| News | The live section, plus analysis |
| About | About, maturity, changelog, downloads, references, glossary |

### 1. Start (3 pages)

| Page | Source |
|---|---|
| Where to begin | Merge `start` and `reading-paths`. Restates the question and routes the reader: reviewing a design now, building one, or learning the position. A short paragraph per role replaces the For Your Role section |
| Reviewing an AI system under time pressure | New, and the most important page after the principles. The questions to ask in the first 30 minutes, the red flags that stop a design, what evidence to demand, and how to land a decision: approve, approve with conditions, or reject. Each question links to the Prevent, Detect or Respond page behind it. Draws on `minimum-viable-airs`, `maso/essentials`, `core/checklist`, SbD `production-readiness` |
| Should you use AI? | Merge `should-you-use-ai`, SbD `how-to/should-you-use-ai`, `strategy/use-case-filter` |

### 2. Principles (1 page, new)

One page, about 2,200 words, eleven principles: the core principles of AI security, with runtime as the emphasis. Each principle gets a number, one sentence, a short paragraph on why it holds, one line on how to check you meet it, its OWASP, NIST and ISO 42001 references, a link to the Secure page that puts it into practice, and a "Seen in the wild" count from the news. Numbered anchors (`#p5`) make each principle citable and give news verdicts a target. Written first, because it fixes the house position.

| # | Principle | Drawn from |
|---|---|---|
| 1 | Decide whether AI is the right tool before securing it | `should-you-use-ai`, `strategy/use-case-filter` |
| 2 | Know what you deploy: the model, the tools, the skills, and where each came from | SbD model selection and provenance pages, `insights/you-dont-know-what-youre-deploying` |
| 3 | Know the data the AI can reach, and protect its integrity. AI surfaces data from sources nobody realised were exposed: overshared files, forgotten stores, permissions that were wrong but never mattered because nobody looked. It also learns from and retrieves data that can be poisoned, in training, fine-tuning, retrieval and memory. Find and classify the data before the AI reaches it, enforce the user's permissions at retrieval, treat retrieved content as untrusted, and watch what data leaves | `insights/rag-is-your-biggest-attack-surface`, `insights/the-memory-problem`, `extensions/technical/rag-security`, `infrastructure/controls/data-protection`, `maso/controls/data-protection`, SbD `building/mlops/data-governance` |
| 4 | Prevention will fail, so record what every agent and application does, and manage the risk while the system runs | `what-is-ai-runtime-security`, `insights/why-ai-security-is-a-runtime-problem`, `insights/why-guardrails-arent-enough`, `insights/the-flight-recorder-problem` |
| 5 | Build on the traditional controls, then layer the AI-specific ones: prevent, monitor, decide, contain. Guardrails prevent, monitoring agents warn, the owner (or, at high risk, a judge) decides, the breaker contains | `architecture`, `core/controls`, `infrastructure/README` |
| 6 | Contain with infrastructure, not instructions, and prove what you can before the action | `insights/why-containment-beats-evaluation`, `insights/infrastructure-beats-instructions`, SbD `core/injection-resistant-design`, `maso/controls/formal-action-verification` |
| 7 | Every agent has its own identity, and authority does not pass down a chain | `insights/when-agents-talk-to-agents`, `insights/the-orchestrator-problem`, `core/iam-governance` |
| 8 | Define what the system is for, and let that purpose set its limits. Enforce it structurally first (access, tools, skills, data); watch behaviour against it through the logs, and add model-based monitoring where its inferences justify the cost | `insights/containment-through-intent`, `insights/intent-versus-action`, `maso/controls/agentic-task-mandate` |
| 9 | Monitoring agents warn; judges decide, and only where the risk earns it. Like reading the cockpit voice recorder and flight data recorder live, a monitoring agent reads the logs across agents and applications and asks whether what the system was told and meant to do matches what it did. It gives the application owner the discretion and the reasons to make a choice. A judge, which gates or blocks, is for high-risk applications. A person remains accountable either way | `maso/controls/comoverlay`, `insights/judge-detects-not-decides` (rewritten), `insights/humans-remain-accountable` |
| 10 | Know who can stop it, and what happens when they do | `pace-resilience`, PACE sections |
| 11 | Scale the controls to consequence and autonomy. Monitoring suits most systems; judges, human approval and proof before action are added as the consequence rises | `insights/risk-tier-is-use-case`, `core/risk-tiers` |

### 3. Secure (about 21 pages)

The core of the site. Every Prevent, Detect and Respond page follows the same four steps, so a reviewer can scan it fast:

1. **The traditional control** you already have, and the authoritative reference for it.
2. **What AI changes:** speed, autonomy, non-determinism, natural-language input, chains of agents.
3. **What to add**, kept to what the principles call for.
4. **How to check it in a review:** the question to ask and the evidence to expect.

| Group | Page | Source |
|---|---|---|
| Foundations | Traditional controls AI depends on | New overview from `infrastructure/controls/*` (7 domains) and `infrastructure/handoff-matrix`: identity and access, secrets, network segmentation, data protection and classification, logging, change and configuration management, vulnerability and supply chain, incident response. What each must already do before AI is added |
| Foundations | Infrastructure control catalogue | `infrastructure/reference`, catalogue, policy as code, platform patterns (AWS, Microsoft, Databricks). Kept as reference, not frozen: it is the detailed answer to "which traditional controls" |
| Prevent | Guardrails: what they catch and what they miss | SbD `how-to/selecting-guardrails`, SbD `building/secure-design-guardrails`, `insights/practical-guardrails`, `core/controls/semantic-firewall` |
| Prevent | Limiting what an agent can do: access, tools, skills, data | `constraining-agents`, `infrastructure/agentic/tool-access-controls`, `infrastructure/agentic/sandbox-patterns` |
| Prevent | Agent identity and delegation | `core/iam-governance`, `infrastructure/agentic/delegation-chains`, `extensions/technical/nhi-lifecycle` |
| Prevent | Designing against prompt injection | SbD `core/injection-resistant-design` |
| Prevent | Proving actions before they run | `maso/controls/formal-action-verification`, condensed |
| Prevent | Knowing what you deploy: models, tools, skills, MCP servers | `infrastructure/agentic/supply-chain`, SbD model provenance pages, `insights/the-mcp-problem` |
| Prevent | Data the AI can reach: discovery, classification and permission-aware retrieval | New. AI surfaces overshared and forgotten data; find it and fix permissions before connecting the AI, and enforce the user's own permissions at retrieval. Draws on `infrastructure/controls/data-protection`, `maso/controls/data-protection`, `insights/rag-is-your-biggest-attack-surface` |
| Prevent | Data integrity: poisoning in training, fine-tuning, retrieval and memory | `extensions/technical/rag-security`, `core/memory-and-context`, `insights/the-memory-problem`, SbD `building/mlops/data-governance`, `insights/when-learning-goes-wrong` |
| Detect | Logging and expected telemetry | SbD `getting-started/expected-telemetry`, `extensions/technical/runtime-telemetry-reference` |
| Detect | Monitoring agents: expected vs real | `maso/controls/comoverlay`, rewritten as the practical page for principle 9 |
| Detect | Watching what data leaves: outputs, tool calls and egress | New, short. DLP extended to model outputs, tool arguments and agent egress. Draws on `infrastructure/controls/data-protection`, `infrastructure/controls/network-and-segmentation` |
| Detect | Anomaly detection and the SOC | `extensions/technical/behavioral-anomaly-detection`, `soc-integration`, `log-analysis-pipeline` |
| Detect | Judges, for high-risk applications | `extensions/technical/model-as-judge-implementation`, `distill-judge-slm`, `core/judge-assurance`, `core/when-the-judge-can-be-fooled`, condensed |
| Detect | Cost and latency of AI monitoring | `extensions/technical/cost-and-latency` |
| Respond | Stopping an agent and falling back safely | `pace-resilience`, `core/pace-*`, circuit breaker material |
| Respond | Incident response for AI | `extensions/templates/ai-incident-playbook`, `infrastructure/controls/incident-response` |
| Respond | Testing and red teaming | SbD `testing-strategy`, SbD `adversarial-testing`, `maso/red-team/red-team-playbook` (rewritten against the principles) |
| Respond | Learning from incidents | New, short: feeding incidents and near misses back into limits, telemetry and monitoring. Links to the news |

The SDK (`sdk/*`) stays as one entry under Secure, because it is working code.

### 4. Apply (about 9 pages)

| Page | Source |
|---|---|
| Working within your organisation's framework | New. Map the principles onto an existing control framework, find the gaps, argue for the runtime ones |
| Regulation by region | New landing page. EU AI Act (from the crosswalk and risk tiering pages), UK, US federal and state, others. Points to the official text; says which principles each regime touches |
| Standards at a glance | OWASP LLM and Agentic Top 10, NIST AI RMF, ISO 42001, CSA AICM, MAESTRO: what each is for and when to use it |
| The runtime checklist | `maso/essentials` rewritten as about 25 checks grouped under the principles, each mapped to OWASP and NIST. No MASO IDs |
| Risk classification | SbD `getting-started/risk-classification` reconciled with `core/risk-assessment` |
| Threat modelling | SbD `threat-modelling` with `extensions/templates/threat-model-template` |
| Production readiness | SbD `getting-started/production-readiness` |
| Worked examples (LOW to CRITICAL) | One set of five, merged from SbD `how-to/*` examples and `extensions/examples/01` to `05`. Each walks through the time-boxed review and ends with the call |

### 5. AI for Architects (about 7 pages, new)

Using AI tooling to make the reviewer faster without making the call for them. Sources: SbD `getting-started/design-assurance`, `extensions/templates/judge-prompt-examples`, `core/when-the-judge-can-be-fooled`.

| Page | Content |
|---|---|
| Using AI in security review | What AI tooling is good at (reading a lot fast, finding what to look at) and what it is not. The same rule as principle 9: it warns and drafts, a person decides and signs |
| Threat modelling with AI | Feeding a design to a model, getting a structured threat model, checking it against a method, catching what it misses |
| Design review with AI | Reviewing documents, diagrams and IaC against the principles and your organisation's standards. Deterministic checks first, AI for the rest |
| Risk assessment with AI | Drafting assessments, testing assumptions, keeping the scoring with a person |
| Finding the regulation that applies | Identifying obligations by region with AI, and verifying every one against the official text |
| Securing your own AI tooling | The reviewer reads untrusted content, people anchor on a clean report, confidential designs leave your boundary. Controls for each |
| Prompt library | Reusable prompts for the tasks above |

### 6. News (the live section)

- **News** keeps its current cadence. Verdict blocks change from "MASO verdict" with control IDs to **"Which principle would have stopped it"**, linking to the principle's anchor (for example `principles.md#p6`), naming the failure point, and giving the traditional control that should have been there, the AI-specific control that was missing, and the matching OWASP or regulatory reference.
- **Analysis:** `under-the-headlines` style pieces drawn from the news, plus about six kept essays: `where-the-attacks-landed`, `the-verification-gap`, `the-visibility-problem`, `the-evidence-gap`, `the-model-is-optional`, `walkthrough-chevrolet-1-dollar`.
- The principles page shows a **"Seen in the wild"** count per principle, built from the news.

### 7. About (6 pages)

`about`, `maturity` (absorbing `validated-against`), `changelog`, `downloads` (including the frozen MASO 1.0 PDF), `references`, `glossary` (merged with the SbD unified taxonomy).

## Frozen reference

Published, linked from About and Downloads, out of the main navigation, with a banner: *"Frozen December 2026. Retained for reference; the current position is the Principles."*

- MASO 1.0: overview, 11 control domains, tiers, Comoverlay, risk register, threat intelligence, stress tests, Essentials as ranked.
- Infrastructure standards mappings (OWASP, NIST, ISO, CSF control-by-control crosswalks). The controls themselves stay live under Secure.
- Single-system control pages (`core/*`) whose substance now lives in the Principles.

## Archive

Out of the navigation and the build, moved to `archive/site-2026-12/` with full text, URLs redirected to the nearest kept page. Nothing is deleted.

| Section | Pages |
|---|---|
| Insights not kept above | about 48 |
| Strategy | 13 (use-case filter and progression folded into Start and Apply) |
| For Your Role | 10 (replaced by a short paragraph per role on Where to begin) |
| Extensions, technical, not kept under Secure | about 18 |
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
| 0. Decide | Check analytics on both sites. Confirm: MASO retired and frozen, the principles' name | Confirmed page list |
| 1. Principles | Write the one principles page | Live beside the old site |
| 2. Import | Bring SbD content into this repository: Secure and Apply sources, AI for Architects sources, archived build pages | Everything in one repository |
| 3. News | Change the verdict format to principles, update `hooks/news.py` (scoreboard by principle, "Seen in the wild" counts on the principles page), leave archived verdicts as they are | News running on the principles |
| 4. New sections | Write the Secure pages (traditional control, what AI changes, what to add, how to check), the time-boxed review page, Apply, AI for Architects; rewrite Start and Home around the question | The new site |
| 5. Prune and freeze | Move archived pages out, freeze MASO and the control pages with banners, add redirects, new navigation | Simplified site |
| 6. Close SbD | Redirect the domain, archive the repository | One site |

Each phase is a separate commit and can be published on its own. The site works between phases.

## Open questions

1. **Analytics.** Which pages carry the traffic? This confirms or overrides the archive list.
2. **A name for the principles.** Something short and citable, for example *The AIRS Principles* or *Runtime Principles*.
3. **The training portal** (airuntimesecurity.co.za) draws on both sites. Does it stay, and which pages does it link to?
4. **SbD repository write access.** Redirecting and archiving it needs the repository attached to a session with push access.
