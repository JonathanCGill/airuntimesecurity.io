---
title: "Risk Tiers: Scaling Controls to Consequence and Autonomy"
description: "How to classify an AI system from LOW to CRITICAL by consequence and autonomy, and what controls each tier needs, so reviewers spend effort where the harm is and wave through what is genuinely low risk."
---

# Risk Tiers: Scaling Controls to Consequence and Autonomy

!!! abstract "In one sentence"
    Classify each AI use case by what it could cause and how freely it acts, then apply the controls for that tier, so a public FAQ bot is not reviewed like a payments agent, and a payments agent is not waved through like a FAQ bot.

Proportion is a control in its own right ([Principle 11](principles.md#p11)). Reviewers with limited time need to know quickly which systems deserve deep scrutiny. Applying the heaviest controls everywhere wastes money, slows delivery, and teaches teams to route around security.

## Two questions

Tier is set by the **use case**, not the model or the product. The same model, or the same copilot, can power a LOW and a CRITICAL system. How the deployment model (SaaS, copilot, managed platform or self-hosted) changes who can implement each control is covered in [SaaS, Copilots, Managed Platforms or Self-Hosted](deployment-models.md).

**1. What is the worst realistic consequence?**

| Tier | Consequence | Examples |
|---|---|---|
| **LOW** | Minimal. Public information, no personal data, no decisions, easy to verify or ignore | Public FAQ bot, content suggestions |
| **MEDIUM** | Moderate, mostly internal, recoverable. Output informs a person who decides | Internal Q&A, drafting, code generation with review |
| **HIGH** | Significant. Sensitive data, customer-facing, recommendations usually followed, decisions affecting people | Customer service with account access, HR screening, legal document analysis |
| **CRITICAL** | Direct, automated decisions or actions affecting customers, money, safety or legal standing | Credit decisions, payments, fraud blocking, medical triage, agents with write access to core systems |

**2. How freely does it act?**

| Autonomy | Description |
|---|---|
| **Assists** | Produces output a person reads and decides on |
| **Acts with approval** | Proposes actions a person approves before they happen |
| **Acts within limits** | Acts on its own within set limits; people review after |
| **Acts autonomously** | Plans and acts across systems with little or no review |

More autonomy at the same consequence moves the tier up, because there is less chance for a person to catch a mistake. An internal assistant (MEDIUM) that starts sending emails on its own is no longer MEDIUM.

### Things that raise the tier

- Access to personal, financial, health or confidential data.
- Exposure to untrusted content together with any outbound channel ([Prompt Injection](prompt-injection.md)).
- Actions that cannot be undone.
- Customers or the public as users.
- Regulated decisions (credit, employment, insurance, health, legal).
- Several agents acting in a chain.

### Scoring it quickly

Score six dimensions, and take the **highest** tier any of them suggests:

| Dimension | Question |
|---|---|
| Decision authority | Does it make decisions, or inform a person who does? |
| Reversibility | Can errors be undone, and at what cost? |
| Data sensitivity | Personal, financial, health or confidential data? |
| Audience | Internal experts, or customers and the public? |
| Scale | How many people are affected if it goes wrong? |
| Regulation | Is the activity regulated? |

| Scenario | What drives it | Tier |
|---|---|---|
| Customer chat, public information only | External, low stakes | LOW |
| Internal Q&A, no personal data | Internal, low stakes | MEDIUM |
| Internal Q&A with access to HR data | Sensitive data | HIGH |
| Customer chat that can see accounts | Sensitive data, external | HIGH |
| Customer chat that takes actions on accounts | Actions, external | CRITICAL |

If time is short, three questions get most of the way: if this goes wrong, who gets hurt and how badly? Will we find out before or after the damage? Can we undo it?

Record the tier, the factors that drove it, the controls that mitigate them, and a review date, at least annually. The environment matters as well as the model: research on model behaviour finds the same model is measurably more likely to take unsanctioned actions in some deployment settings than others, which is another reason the tier belongs to the use case and its surroundings.

## Controls by tier

These are starting points. Select or drop controls based on the threat model and the organisation's risk appetite, and record why.

| Control | LOW | MEDIUM | HIGH | CRITICAL |
|---|---|---|---|---|
| **Traditional baseline** ([Traditional Controls](traditional-controls.md)) | Required | Required | Required | Required |
| **Written purpose and limits** ([Limiting Agents](limiting-agents.md)) | Brief | Required | Required, reviewed | Required, reviewed and signed off |
| **Agent identity and scoped credentials** ([Agent Identity](agent-identity.md)) | Where it acts | Required | Short-lived, task-scoped | Short-lived, task-scoped, brokered |
| **Data permissions at retrieval** ([Data](data.md)) | Public data only | Enforced | Enforced and tested | Enforced, tested, separated per tenant |
| **Injection design** ([Prompt Injection](prompt-injection.md)) | Trifecta mapped | Rule of Two per session | Isolation pattern where needed | Isolation plus data-flow policy |
| **Guardrails** ([Guardrails](guardrails.md)) | Basic | Input and output | Tuned to domain, measured | Multi-layer, measured, fail closed |
| **Check before irreversible actions** | Not applicable | Rule check | Rule check plus person or judge above threshold | Rule check, proof where possible, person |
| **Logging** ([Logging](logging.md)) | Metadata, 90 days | Full content, 1 year | Full trace, protected, longer | Full trace, immutable, per regulation |
| **Monitoring agent** ([Monitoring](monitoring.md)) | Optional, sampled | Sampled, daily | Every task, near real time | Every task, real time |
| **Judge** | No | No | For consequential actions | For consequential actions |
| **Stop and fallback** ([Stopping](stopping.md)) | Owner named, fail open | Tested stop | Tested PACE plan, fail closed | Tested PACE plan, fail closed, automatic triggers |
| **Red teaming** ([Incident Response](incident-response.md)) | Annually | Before major release | Before release and quarterly | Before release and monthly or continuous |
| **Supply chain review** ([Supply Chain](supply-chain.md)) | Inventory | Inventory and pinning | Approval for every addition | Approval, change detection, provider assurance |

### One system, several tiers

Many systems mix functions: opening hours (LOW), account balances (MEDIUM), filing a dispute (HIGH), suspending a card for fraud (CRITICAL). Classify the system at its highest tier, then choose: build the high-risk function as a separate system; apply controls per function, which is cheaper to run but harder to audit; or keep the high tier and concentrate the expensive controls (full judge coverage, human review) on the high-risk functions, which needs reliable detection of which function is in use.

### Pilots and experiments

A short pilot with a small group of real customers, or an AI running in shadow mode beside a real decision process, may be genuinely low risk because of its limited scope and time. Treat it as a defined exception: time-limited, with named users, monitoring, an automatic end date and a tested stop, approved by the risk owner. If the business needs HIGH-tier capability on day one, the controls need to be there on day one too; otherwise reduce what the system does (recommend to staff rather than act for customers) until they are, or record a time-bound risk acceptance with a remediation plan. Where data is thin, for example a new market with little history, record the data limitation as a risk in its own right: identical controls on poorer data leave more residual risk.

## Why layers add up, and when they do not

Independent layers multiply. Purely as an illustration: if guardrails catch 90% of problems, a judge 95% of what reaches it, and a person 98% of what they are shown, the chance of a problem getting through all three is 0.10 × 0.05 × 0.02, or about one in ten thousand, against one in ten with guardrails alone. That is why the HIGH and CRITICAL columns add a judge with real coverage and systematic human review, rather than a little more of one layer.

The arithmetic only holds if the layers fail independently:

- the judge uses a different model family from the system it checks;
- the people reviewing have expertise the AI lacks and are not approving by reflex;
- each layer uses a different detection method.

If they share a blind spot, a novel attack passes all of them together, and the real risk is far higher than the sum suggests. Severity is not uniform either: one leak of personal data may matter more than fifty wrong answers to FAQs. Measure the real catch rates (red teaming for guardrails, labelled samples for the judge, agreement studies for reviewers) at least quarterly, recalculate after any incident that got past a layer, and present the risk committee with the residual risk after the AI controls and after the infrastructure controls that also apply.

## How to use the tiers in a review

1. Agree the tier at the start of the review. Most disagreements later are really about the tier.
2. Check the design against the column for that tier. Gaps are either fixed, accepted with a named owner, or justified by something in the threat model.
3. Record what would move the tier: "if this assistant gains the ability to send email, it becomes HIGH". Re-review when it happens.
4. Revisit the tier when the use case changes, not just when the technology does. Scope creep moves systems up tiers quietly.
5. Before giving an agent more autonomy at the same tier, look for evidence: for example, at least 90 days of logged operation with a person approving actions, rejections below about 5% of proposed actions, no security-driven emergency stops in the last 60 days, the team to run the stronger controls, and sign-off from the risk owner.

## Questions for the review

- What is the worst realistic consequence, and how freely does the system act?
- Which factors raise the tier, and were they considered?
- Which controls for the tier are missing, and who has accepted that?
- What change would move the system to a higher tier, and will anyone notice when it happens?

!!! info "References"
    - [NIST AI Risk Management Framework (Map function)](https://www.nist.gov/itl/ai-risk-management-framework)
    - [EU AI Act (Regulation 2024/1689), Annex III high-risk use cases](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32024R1689)
    - [ISO/IEC 42001:2023](https://www.iso.org/standard/81230.html)
    - [ISO/IEC 23894:2023: AI risk management guidance](https://www.iso.org/standard/77304.html)
