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

## How to use the tiers in a review

1. Agree the tier at the start of the review. Most disagreements later are really about the tier.
2. Check the design against the column for that tier. Gaps are either fixed, accepted with a named owner, or justified by something in the threat model.
3. Record what would move the tier: "if this assistant gains the ability to send email, it becomes HIGH". Re-review when it happens.
4. Revisit the tier when the use case changes, not just when the technology does. Scope creep moves systems up tiers quietly.

## Questions for the review

- What is the worst realistic consequence, and how freely does the system act?
- Which factors raise the tier, and were they considered?
- Which controls for the tier are missing, and who has accepted that?
- What change would move the system to a higher tier, and will anyone notice when it happens?

## Detail

The earlier version of this site had full control matrices per tier and a mapping to three autonomy tiers for multi-agent systems: [Risk Tiers and Control Selection](archive/core/risk-tiers.md), [Risk Assessment](archive/core/risk-assessment.md), [Risk Tier Is a Use Case](archive/insights/risk-tier-is-use-case.md), [MASO Tier 1](archive/maso/implementation/tier-1-supervised.md).

!!! info "References"
    - [NIST AI Risk Management Framework (Map function)](https://www.nist.gov/itl/ai-risk-management-framework)
    - [EU AI Act (Regulation 2024/1689), Annex III high-risk use cases](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32024R1689)
    - [ISO/IEC 42001:2023](https://www.iso.org/standard/81230.html)
    - [ISO/IEC 23894:2023: AI risk management guidance](https://www.iso.org/standard/77304.html)
