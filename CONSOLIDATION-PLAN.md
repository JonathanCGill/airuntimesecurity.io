# Consolidation Plan: Twenty Pages

Status: **draft for review, revision 4**. Nothing has been moved, deleted or redirected yet.
Prepared 4 December 2026.

## Decisions so far

- **airuntimesecurity.io stays and is repurposed.** It is the most visited site and the news keeps it current. **aisecuredbydesign.io closes**: anything worth keeping moves here and its URLs redirect.
- **About twenty pages**, each one worth an architect's time, plus the news and incident pages, which give the reasons for doing any of it.
- **Principles, not a framework.** An architect uses their organisation's framework first and their region's regulation second. The site argues for managing AI risk at runtime, states the principles, and shows how to apply them inside whatever framework the reader already has.
- **MASO is retired as a framework.** Its ideas are in the principles; the specification is frozen as a dated reference.
- **Monitoring agents warn; judges decide.** Monitoring is the default use of AI in runtime security; judges are kept for high-risk applications.

## The question the site answers

> As a security reviewer or architect, how do I secure AI that performs complex tasks, at high speed, with real-world impact, when I have limited time to make a decisive and accurate risk-based call? How do I prevent, detect and respond? Which traditional controls do I need, and how do I build on them?

**The answer in one line:** start from the traditional controls you already run, add the AI-specific layer for prevent, detect and respond, and make the call quickly with a short set of principles and the right questions.

**Rules for every page:**

1. Opens with its one-sentence takeaway.
2. Points to the authoritative source (OWASP, NIST, ISO, the reader's regulator) before adding its own view.
3. Prevent, Detect and Respond pages follow one layout: the traditional control, what AI changes, what to add, how to check it in a review.
4. Ends with the questions a reviewer should ask. These feed the time-boxed review page.
5. Between 1,500 and 3,000 words. If a page needs more, it is two topics.

## The twenty pages

| # | Section | Page | Absorbs |
|---|---|---|---|
| 1 | Start | **Home.** The question, the one-line answer, three routes: reviewing a design now, building one, understanding the position | `README`, `start`, `reading-paths`, `what-is-ai-runtime-security` |
| 2 | Start | **The Principles.** Eleven numbered principles, each citable (`#p1` to `#p11`), with a check, the standards references, the page that puts it into practice, and a "Seen in the wild" count from the news | `architecture`, the foundation insights, `should-you-use-ai`, `aso/index`, `maso/README` |
| 3 | Start | **Reviewing an AI system under time pressure.** The questions for the first 30 minutes, the red flags that stop a design, the evidence to demand, and how to land the call: approve, approve with conditions, or reject | `minimum-viable-airs`, `maso/essentials`, `core/checklist`, `fast-lane`, SbD `production-readiness` |
| 4 | Foundations | **Traditional controls AI depends on.** Identity and access, secrets, network segmentation, data protection and classification, logging, change and configuration management, vulnerability and supply chain, incident response. What each must already do before AI is added, and what AI changes about it | `infrastructure/README`, `infrastructure/controls/*`, `infrastructure/handoff-matrix` |
| 5 | Foundations | **Threat modelling AI systems.** Assets, trust boundaries, the AI-specific attack surface, and how threats map to the pages that follow | SbD `threat-modelling`, `extensions/templates/threat-model-template`, `maso/controls/risk-register` |
| 6 | Prevent | **Guardrails: what they catch and what they miss** | SbD `selecting-guardrails`, SbD `secure-design-guardrails`, `insights/practical-guardrails`, `insights/why-guardrails-arent-enough`, `core/controls/semantic-firewall` |
| 7 | Prevent | **Designing against prompt injection.** Patterns that limit what injection can achieve, since it cannot be filtered out | SbD `core/injection-resistant-design`, `insights/infrastructure-beats-instructions` |
| 8 | Prevent | **Limiting what an agent can do.** Purpose sets the limits; access, tools, skills, sandboxing, blast-radius caps, and proving actions before they run | `constraining-agents`, `infrastructure/agentic/tool-access-controls`, `sandbox-patterns`, `maso/controls/agentic-task-mandate`, `maso/controls/formal-action-verification`, `insights/containment-through-intent` |
| 9 | Prevent | **Agent identity and delegation.** Each agent its own identity, short-lived credentials, no authority passed down a chain | `core/iam-governance`, `infrastructure/agentic/delegation-chains`, `extensions/technical/nhi-lifecycle`, `maso/controls/identity-and-access` |
| 10 | Prevent | **Data: exposure, poisoning and leakage.** AI surfaces data nobody knew was exposed; fix permissions first and enforce them at retrieval. Poisoning in training, fine-tuning, retrieval and memory. Watching what leaves through outputs and tool calls | `infrastructure/controls/data-protection`, `maso/controls/data-protection`, `extensions/technical/rag-security`, `core/memory-and-context`, `insights/rag-is-your-biggest-attack-surface`, SbD `data-governance` |
| 11 | Prevent | **Supply chain: models, tools, skills and MCP servers** | `infrastructure/agentic/supply-chain`, `maso/controls/supply-chain`, SbD model provenance pages, `insights/the-mcp-problem` |
| 12 | Detect | **Logging and expected telemetry.** What to record across agents and applications, and defining what normal looks like before go-live | SbD `expected-telemetry`, `extensions/technical/runtime-telemetry-reference`, `infrastructure/controls/logging-and-observability`, `insights/the-flight-recorder-problem` |
| 13 | Detect | **Monitoring agents and judges.** Monitoring agents read the logs live and warn, like reading the cockpit voice and flight data recorders together; anomaly detection and the SOC; judges for high-risk applications only; what each costs | `maso/controls/comoverlay`, `extensions/technical/behavioral-anomaly-detection`, `soc-integration`, `model-as-judge-implementation`, `distill-judge-slm`, `cost-and-latency`, `core/judge-assurance`, `insights/judge-detects-not-decides` |
| 14 | Respond | **Stopping an agent and falling back safely.** Who can stop it, the circuit breaker, and PACE fallback | `pace-resilience`, `core/pace-*`, `maso/controls/execution-control` (kill switch material) |
| 15 | Respond | **Incident response, testing and red teaming.** Test before go-live, respond when it fails, feed what you learn back in | `extensions/templates/ai-incident-playbook`, `infrastructure/controls/incident-response`, SbD `testing-strategy`, SbD `adversarial-testing`, `maso/red-team/red-team-playbook` |
| 16 | Apply | **Classifying risk and scaling controls.** LOW to CRITICAL consequence, crossed with autonomy; which controls each combination needs | SbD `risk-classification`, `core/risk-tiers`, `core/risk-assessment`, `maso/implementation/*` |
| 17 | Apply | **Your framework, your regulation.** Fitting the principles into your organisation's framework; regulation by region, pointing to the official texts; what each standard (OWASP, NIST AI RMF, ISO 42001, CSA) is for | `extensions/regulatory/*`, `infrastructure/mappings/*`, `references` |
| 18 | Apply | **Worked examples.** Five short reviews from LOW to CRITICAL, each ending with the call | SbD `how-to/*` examples, `extensions/examples/01` to `05`, `walkthrough-chevrolet-1-dollar` |
| 19 | Apply | **Using AI in your own review work.** Threat modelling, design review and risk assessment with AI tooling; finding the regulation that applies; securing the tooling itself; a short prompt library | SbD `design-assurance`, `extensions/templates/judge-prompt-examples`, `core/when-the-judge-can-be-fooled` |
| 20 | About | **About and maturity.** Who wrote this, what it is and is not, how mature the thinking is, sources, glossary | `about`, `maturity`, `validated-against`, `glossary`, `references` |

### Alongside the twenty: the evidence

- **News.** Keeps its cadence. Each verdict names the principle that would have stopped the incident (linking to its anchor), the traditional control that should have been there, the AI-specific control that was missing, and the matching OWASP or regulatory reference.
- **Incidents.** `maso/threat-intelligence/incident-tracker` rewritten against the principles: the incident record in one table.
- **Analysis.** One page per quarter in the style of `under-the-headlines`, drawn from the news.
- **News archive** and the **changelog**, linked from the footer.

## The principles

| # | Principle |
|---|---|
| 1 | Decide whether AI is the right tool before securing it |
| 2 | Know what you deploy: the model, the tools, the skills, and where each came from |
| 3 | Know the data the AI can reach, and protect its integrity. AI surfaces data from sources nobody realised were exposed: overshared files, forgotten stores, permissions that were wrong but never mattered because nobody looked. It also learns from and retrieves data that can be poisoned, in training, fine-tuning, retrieval and memory. Find and classify the data before the AI reaches it, enforce the user's permissions at retrieval, treat retrieved content as untrusted, and watch what data leaves |
| 4 | Prevention will fail, so record what every agent and application does, and manage the risk while the system runs |
| 5 | Build on the traditional controls, then layer the AI-specific ones: prevent, monitor, decide, contain. Guardrails prevent, monitoring agents warn, the owner (or, at high risk, a judge) decides, the breaker contains |
| 6 | Contain with infrastructure, not instructions, and prove what you can before the action |
| 7 | Every agent has its own identity, and authority does not pass down a chain |
| 8 | Define what the system is for, and let that purpose set its limits. Enforce it structurally first (access, tools, skills, data); watch behaviour against it through the logs, and add model-based monitoring where its inferences justify the cost |
| 9 | Monitoring agents warn; judges decide, and only where the risk earns it. Like reading the cockpit voice recorder and flight data recorder live, a monitoring agent reads the logs across agents and applications and asks whether what the system was told and meant to do matches what it did. It gives the application owner the discretion and the reasons to make a choice. A judge, which gates or blocks, is for high-risk applications. A person remains accountable either way |
| 10 | Know who can stop it, and what happens when they do |
| 11 | Scale the controls to consequence and autonomy. Monitoring suits most systems; judges, human approval and proof before action are added as the consequence rises |

## Terminology

- **Monitoring agent:** a model that reads logs and telemetry across agents and applications and **warns**. It does not block anything. The default use of AI in runtime security.
- **Judge:** a model that **decides**: it gates, blocks or approves an action. Kept for high-risk applications.

## Everything else

About 300 pages across both sites are not in the twenty. Two treatments:

**Frozen reference** (published but not in the navigation, with a banner: *"Frozen December 2026. Retained for reference; the current position is the Principles."*):

- MASO 1.0: overview, 11 control domains, tiers, Essentials, risk register, threat intelligence, stress tests. Archived news verdicts link here.
- The 85-control infrastructure catalogue, its standards mappings and the platform patterns (AWS, Microsoft, Databricks). Page 4 links to it for detail.
- The SDK, which is working code.

Frozen pages stay online because the site is the most visited of the two and their URLs carry inbound links and search ranking. They receive no further changes.

**Archive** (out of the build, kept in `archive/site-2026-12/` with full text, URLs redirected to the nearest of the twenty): insights, strategy, For Your Role, the extensions, templates, `core/*` once absorbed, `fast-lane`, `select`, `quick-start`, `library`, and all aisecuredbydesign.io pages. Nothing is deleted; any page can return.

## Closing aisecuredbydesign.io

1. Copy its pages into this repository's archive, so nothing is lost.
2. Point every SbD URL at the nearest of the twenty. GitHub Pages cannot send a server-side 301, so use a redirect at the domain registrar or a CDN; a meta-refresh build of the SbD repository is the fallback.
3. Keep the redirects for at least a year, then let the domain lapse or keep it parked.
4. Archive the SbD GitHub repository (read-only) with a README pointing here.

## Phases

| Phase | Work | Output |
|---|---|---|
| 0. Decide | Check analytics on both sites; confirm the twenty and the principles' name | Confirmed page list |
| 1. Core | Write pages 2 (Principles) and 3 (time-boxed review). They set the position and the questions the other pages answer | Live beside the current site |
| 2. Secure | Write pages 4 to 15, one at a time, each absorbing its sources | The working core |
| 3. Apply | Write pages 16 to 19, and 20 | Complete set |
| 4. News | Change the verdict format to principles, update `hooks/news.py`, rewrite the incident tracker | Evidence on the new basis |
| 5. Switch | New home page and navigation, freeze the reference pages with banners, move the rest to the archive, add redirects | The twenty-page site |
| 6. Close SbD | Copy its pages into the archive, redirect the domain, archive the repository | One site |

The current site stays live and unchanged until Phase 5, so each new page can be reviewed as it is written.

## Open questions

1. **Analytics.** Which pages carry the traffic? A heavily visited page outside the twenty may need to become one of them, or redirect carefully.
2. **A name for the principles.** Something short and citable, for example *The AIRS Principles* or *Runtime Principles*.
3. **The training portal** (airuntimesecurity.co.za) draws on both sites. Does it stay, and which pages does it link to?
4. **SbD repository write access.** Closing it needs the repository attached to a session with push access.
