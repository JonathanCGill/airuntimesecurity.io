# Consolidation Plan: AI Secured by Design into AI Runtime Security

Status: **draft for review**. Nothing has been moved, deleted or redirected yet.
Prepared 4 December 2026.

## The aim

One site, one argument, less to maintain.

**The argument:** prevention fails, so AI risk has to be managed while the system runs. Design for it, run it, and be able to stop it.

**Three tests for every page:**

1. **Consolidate.** Is this the only page making this point? If two pages make it, merge them.
2. **Simplify.** Does a reader need this to design, run or stop an AI system? If not, archive it.
3. **Salience.** Does the page open with its one-sentence takeaway, and does it point to the authoritative source (OWASP, NIST, ISO, EU AI Act) before adding its own view?

**Host:** airuntimesecurity.io. The domain already names the argument. aisecuredbydesign.io redirects into it.

## What exists today

| | airuntimesecurity.io | aisecuredbydesign.io |
|---|---|---|
| Pages | 268 | 96 |
| Words (approx.) | 615,000 | 150,000 |
| Unique to the site | most | 51 pages, about 70,000 words |
| Shared with the other site | 43 pages | 43 pages |

Of the 43 shared pages, 30 differ only in link paths or a few words. **13 have drifted in substance** and need a reconciled version: `README`, `core/README`, `core/controls`, `core/emerging-controls`, `core/iam-governance`, `core/judge-assurance`, `core/memory-and-context`, `core/risk-assessment`, `core/risk-tiers`, `glossary`, `infrastructure/README`, `infrastructure/policy/README`, `infrastructure/handoff-matrix`.

What aisecuredbydesign.io adds that this site lacks: design-time method (risk classification, threat modelling, injection-resistant design, expected telemetry, design assurance, testing strategy, production readiness), worked examples from LOW to CRITICAL, model and platform selection, DevOps and MLOps hygiene, and two mappings (CSA AICM, CSA MAESTRO).

## Target structure

Seven top-level sections, about 115 pages in the navigation, down from about 320 across both sites.

### 1. Start (5 pages)

One ladder, so there is a single answer to "where do I begin".

| Page | Source |
|---|---|
| Where to begin | Merge `start`, `reading-paths`. Ladder: should you use AI, then AIRSLite (one LLM feature), then Essentials (agents that act), then the tiers (scaling autonomy) |
| Should you use AI? | Merge `should-you-use-ai` with SbD `how-to/should-you-use-ai` and `strategy/use-case-filter` |
| AIRSLite: seven controls | `minimum-viable-airs` |
| Essentials: 25 must-haves | `maso/essentials`, each control mapped to its OWASP and NIST equivalent |
| FAQ | `faq` |

### 2. Principles (10 short pages, new)

The fundamentals of MASO and AIRS, stated once. Each is a short page (under 1,000 words) condensed from existing essays. These pages fix the house position on the contested points from the site review, so they are written first.

| Principle | Condensed from |
|---|---|
| AI security is a runtime problem | `what-is-ai-runtime-security`, `insights/why-ai-security-is-a-runtime-problem` |
| Why guardrails are not enough | `insights/why-guardrails-arent-enough` |
| The control model: three layers and a breaker | `architecture`, `aso/index` |
| The judge detects, people decide | `insights/judge-detects-not-decides`, revised to settle the judge's role for agent actions |
| Containment beats evaluation | `insights/why-containment-beats-evaluation`, `insights/infrastructure-beats-instructions`, `constraining-agents` |
| Declared intent | `insights/containment-through-intent`, `insights/intent-versus-action`, `insights/the-intent-layer` |
| Identity and delegation between agents | `insights/when-agents-talk-to-agents`, `insights/the-orchestrator-problem` |
| Stopping and falling back (PACE) | `pace-resilience` |
| Risk tiers and autonomy tiers | `insights/risk-tier-is-use-case`, plus the naming rule: LOW to CRITICAL for risk, Tier 1 to 3 for autonomy |
| People remain accountable | `insights/humans-remain-accountable` |

### 3. Design (about 18 pages, mostly from aisecuredbydesign.io)

| Page | Source |
|---|---|
| Risk classification | SbD `getting-started/risk-classification` reconciled with `core/risk-tiers` and `core/risk-assessment` (one tier definition) |
| Regulatory alignment | SbD `getting-started/regulatory-alignment` |
| Threat modelling | SbD `threat-modelling`, with `extensions/templates/threat-model-template` |
| Injection-resistant design | SbD `core/injection-resistant-design` |
| Selecting guardrails and judges | Merge SbD `how-to/selecting-guardrails`, SbD `building/secure-design-guardrails`, `insights/practical-guardrails` |
| Designing expected telemetry | SbD `getting-started/expected-telemetry` |
| Automating design assurance | SbD `getting-started/design-assurance` |
| Testing before deployment | Merge SbD `testing-strategy`, `adversarial-testing`, `extensions/templates/testing-guidance` |
| Production readiness | SbD `getting-started/production-readiness` |
| Scaling from pilot to production | SbD `how-to/scaling-and-pace`, `strategy/progression` |
| Choosing a model | Condense SbD `building/model-selection/*` (6 pages) into 1 |
| Choosing a platform, including AI you buy | Condense SbD `building/platform-selection/*` (5 pages) into 1 |
| Prompts, tools and config as code | SbD `building/devops/prompt-and-config-management` |
| AI-assisted development | SbD `building/devops/ai-assisted-development` |
| Build pipeline hygiene | Condense remaining SbD `building/devops/*` and `building/mlops/*` (11 pages) into 1, pointing to NIST SSDF, SLSA and OWASP for the detail |
| Worked examples (5) | One set from LOW to CRITICAL. Merge SbD `how-to/example-*` and `worked-example` with `extensions/examples/01` to `05`; keep the stronger of each pair |

### 4. Controls (about 45 pages)

| Group | Pages | Change |
|---|---|---|
| Single system | `core/controls`, `core/agentic`, `core/iam-governance`, `core/judge-assurance`, `core/when-the-judge-can-be-fooled`, `core/memory-and-context`, `core/multi-agent-controls`, specialised controls (multimodal, reasoning, streaming, SbD computer-use agents), `core/checklist`, PACE sections | Reconcile drifted pages; drop the "ASO" label in favour of plain "single system" |
| Multi-agent (MASO) | Overview, Essentials, 11 domains, three tiers, Comoverlay, formal verification, risk register | **Frozen as MASO 1.0**: tagged release and PDF, no new controls. Changes only to fix errors |
| Infrastructure | 85 controls, agentic patterns, catalogue, policy as code, handoff matrix, platform patterns | Add SbD CSA AICM and MAESTRO mappings |
| Standards | OWASP, NIST AI RMF, NIST CSF, ISO 42001, EU AI Act (crosswalk and risk tiering), CSA AICM | One landing page that leads with the authoritative source for each risk |

### 5. Operate (about 14 pages)

`extensions/technical`: model-as-judge implementation, distill judge SLM, runtime telemetry reference, SOC integration, SOC content pack, behavioural anomaly detection, NHI lifecycle, cost and latency. Plus `extensions/templates/ai-incident-playbook`, `maso/red-team/red-team-playbook`, and the SDK as one section (`sdk/*`, kept because it is working code).

### 6. Analysis (about 12 pages)

The news feed becomes **a quarterly analysis piece** in the style of *Under the Headlines*. The running feed stops; the existing verdicts move to the archive and stay linkable.

Insights kept as essays: `under-the-headlines`, `where-the-attacks-landed`, `the-verification-gap`, `the-mcp-problem`, `the-visibility-problem`, `the-flight-recorder-problem`, `the-evidence-gap`, `the-model-is-optional`, `walkthrough-chevrolet-1-dollar`, `risk-stories`. The rest are absorbed into Principles or archived.

### 7. About (6 pages)

`about`, `maturity` (absorbing `validated-against`), `changelog`, `downloads`, `references`, `glossary` (merged with the SbD unified taxonomy).

## Archive

Archived pages leave the navigation and the build, move to `archive/site-2026-12/` with their full text, and their URLs redirect to the nearest kept page. Nothing is deleted. Any page can return.

| Section | Pages | Disposition |
|---|---|---|
| Insights not listed above | about 40 | Archive; main points already absorbed into Principles |
| Strategy | 13 | Archive, except `use-case-filter` and `progression`, which are folded into Design |
| For Your Role | 10 | Replace with one page: a short paragraph per role pointing into the new structure |
| Extensions, technical, not listed under Operate | about 20 | Archive |
| Extensions, regulatory | 13 | Keep EU AI Act and ISO 42001; archive the rest (ETSI, ISO 27001, ISO 27090, NIST IR 8596, financial services, operating model, platform integration) |
| MASO threat intelligence | 3 | Freeze with MASO 1.0 |
| MASO stress tests, judge proliferation review, demo | 4 | Freeze with MASO 1.0 |
| `fast-lane`, `select`, `quick-start`, `library`, `implementation-guide` | 5 | Replaced by the Start ladder. `select` is an interactive tool: keep if analytics show use |
| SbD pages condensed into single pages | about 25 | Archive in the SbD repository; redirect |

## Redirects

- **Within this site:** the `redirects` plugin is already installed. Every archived or merged page gets an entry to its new home, so inbound links keep working.
- **aisecuredbydesign.io:** GitHub Pages cannot send a server-side 301. Two options: a DNS-level redirect at the domain registrar or a CDN (a true 301, best for search ranking), or a minimal build of that repository that publishes only redirect pages (a meta refresh with a canonical link, which works but is weaker). Keep the domain registered either way.
- **Search:** add canonical links and resubmit the sitemap after the move.

## Phases

| Phase | Work | Output |
|---|---|---|
| 0. Decide | Check analytics on both sites for the pages people use. Settle the three open positions: the judge's role for agent actions, the tier naming rule, dropping the ASO label | Confirmed page dispositions |
| 1. Principles | Write the 10 Principles pages. They fix the house position the rest of the site follows | New section, live alongside the old one |
| 2. Design | Import the SbD design content, condense model, platform and pipeline pages, merge worked examples | New section |
| 3. Reconcile | Produce one version of the 12 drifted shared pages; fix the consistency issues from the site review in what is kept | Single source for every shared page |
| 4. Prune | Move archived pages out, add redirects, build the new navigation, rewrite Home and Start around the ladder | The new site |
| 5. Freeze MASO | Tag MASO 1.0, regenerate the PDF, link it from Downloads | Stable reference |
| 6. Redirect SbD | Point aisecuredbydesign.io at the new pages | One site |

Each phase is a separate commit and can be reviewed and published on its own. The site works between phases.

## Open questions

1. **Analytics.** Which pages carry the traffic on each site? This should confirm or override the archive list before anything moves.
2. **The judge's role for agent actions.** The Principles page needs one position. Proposed: the judge flags; a fixed rule or a person makes the call; for agent actions, a fast check may hold an action until that call is made.
3. **The training portal** (airuntimesecurity.co.za) draws on both sites. Does it stay separate, and does it need its sources updated after the move?
4. **SbD repository write access.** Archiving and redirecting there needs the repository attached to a session with push access.
