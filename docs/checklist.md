---
title: The Architect's Checklist
description: "One checklist of AI security best practice for architects and reviewers, from deciding to use AI through to retiring it, consolidated from OWASP, NIST, the UK AI Cyber Security Code of Practice, Google SAIF, MITRE ATLAS and the incidents on this site, with a link to the page that explains each item."
---

# The Architect's Checklist

!!! abstract "In one sentence"
    Everything the main AI security frameworks expect an architect to check, in one list, in the order a system is built and run, scaled by tier, with each item linked to the page that explains it.

This list consolidates the published guidance so you do not have to read it all: the OWASP Top 10 lists for LLM and agentic applications, the NIST AI Risk Management Framework and its generative AI profile, NIST's adversarial machine learning taxonomy, the UK AI Cyber Security Code of Practice, Google's Secure AI Framework, MITRE ATLAS, and the lessons of the incidents on the [News](news.md) page. The [Framework Coverage Map](coverage.md) shows, item by item, where each framework's requirements are covered.

**How to use it.** Set the tier first. Items marked **All** apply to every AI system. Items marked **M+**, **H+** or **C** apply from MEDIUM, HIGH or CRITICAL upwards ([Risk Tiers](risk-tiers.md)). Anything that applies and is not met is either fixed, accepted by a named owner, or justified by the threat model. For a time-boxed review, use [The 30-Minute Review](review.md). To assess one design from start to finish, use [Assessing an AI Design End to End](assessment.md), which applies this list point by point.

The tags in brackets show the main framework items each line satisfies: **LLM01** to **LLM10** (OWASP LLM Top 10), **ASI01** to **ASI10** (OWASP Agentic Top 10), **UK1** to **UK13** (UK Code principles).

## 1. Decide and scope

| | Check | Tier | Page |
|---|---|---|---|
| ☐ | AI is the right tool: a simpler, deterministic approach would not do | All | [Principles](principles.md#p1) |
| ☐ | The purpose is written in one sentence, with what the system must never do (ASI01, ASI10) | All | [Limiting Agents](limiting-agents.md) |
| ☐ | The tier is set from consequence and autonomy, and what would raise it is recorded | All | [Risk Tiers](risk-tiers.md) |
| ☐ | The deployment model is chosen, and who owns each control is clear: build, configure, verify or compensate | All | [Deployment Models](deployment-models.md) |
| ☐ | Applicable law, sector rules and the organisation's own framework are identified | All | [Frameworks and Regulation](frameworks-and-regulation.md) |
| ☐ | A named owner is accountable for the system and its risks (UK4) | All | [Review](review.md) |

## 2. Design

| | Check | Tier | Page |
|---|---|---|---|
| ☐ | A threat model covers injection, data exposure, excessive agency, supply chain and misuse (UK3) | M+ | [Threat Modelling](threat-modelling.md) |
| ☐ | Every input is classed as trusted or untrusted, and every outbound channel is listed, including rendered images and links (LLM01) | All | [Prompt Injection](prompt-injection.md) |
| ☐ | No session holds untrusted input, sensitive access and external actions together without approval (Rule of Two) (LLM01, ASI01) | M+ | [Prompt Injection](prompt-injection.md) |
| ☐ | An isolation pattern is used where untrusted content meets sensitive data | H+ | [Prompt Injection](prompt-injection.md) |
| ☐ | Tools, skills and data sources each trace back to the purpose; read and write are separated (LLM06, ASI02) | All | [Limiting Agents](limiting-agents.md) |
| ☐ | Limits on volume, value, time and cost are set in the platform (LLM10) | M+ | [Limiting Agents](limiting-agents.md) |
| ☐ | Irreversible actions have a rule check, and a person or judge above a threshold | M+ | [Limiting Agents](limiting-agents.md) |
| ☐ | Rules that can be stated precisely are checked deterministically or proven | H+ | [Limiting Agents](limiting-agents.md) |
| ☐ | Approvers see what an action will do, not the agent's description; approval volumes are manageable (ASI09) | M+ | [People](people.md) |
| ☐ | Model calls go through an AI gateway and actions through a tool gateway, with no way around them (UK6) | M+ | [Cloud Architecture](cloud-architecture.md) |
| ☐ | The design is machine-readable and checked automatically on every change (UK2) | H+ | [Design Validation](design-validation.md) |

## 3. Identity and access

| | Check | Tier | Page |
|---|---|---|---|
| ☐ | Each agent has its own identity, owner, purpose and review date (ASI03) | All | [Agent Identity](agent-identity.md) |
| ☐ | Credentials are short-lived and scoped to the task; no standing provider keys in applications | M+ | [Agent Identity](agent-identity.md) |
| ☐ | When acting for a user, the agent gets the intersection of the user's and its own authority (ASI03) | All | [Agent Identity](agent-identity.md) |
| ☐ | Authority narrows down a chain of agents and is never passed on whole (ASI03) | M+ | [Agent Identity](agent-identity.md) |
| ☐ | Messages between agents are authenticated, integrity-protected and authorised (ASI07) | M+ | [Agent Identity](agent-identity.md) |
| ☐ | No secrets in prompts, tool descriptions, configuration files or tool results (LLM07) | All | [Agent Identity](agent-identity.md) |
| ☐ | Revocation works in minutes and has been tested | H+ | [Agent Identity](agent-identity.md) |

## 4. Data

| | Check | Tier | Page |
|---|---|---|---|
| ☐ | Permissions on every connected source were reviewed and overshares fixed before connecting (LLM02) | All | [Data](data.md) |
| ☐ | Retrieval enforces the requesting user's permissions at query time; tenants are separated (LLM08) | All | [Data](data.md) |
| ☐ | The model sees only the fields the task needs; identifiers are masked where possible (LLM02) | M+ | [Data](data.md) |
| ☐ | Prompts, logs, embeddings and memory are classified, retained and deleted by policy (UK5, UK8) | M+ | [Data](data.md) |
| ☐ | Write access to retrieval sources is controlled, content is sanitised on ingestion, provenance recorded (LLM04, ASI06) | M+ | [Data](data.md) |
| ☐ | Memory is treated as untrusted on every read and can be inspected and cleared (ASI06) | M+ | [Data](data.md) |
| ☐ | Fine-tuning data has controlled access, lineage and before-and-after evaluation (LLM04) | M+ | [Data](data.md) |
| ☐ | Output and tool arguments are checked for sensitive data; egress is limited (LLM02) | M+ | [Data](data.md) |
| ☐ | A data protection impact assessment is done where personal data is involved | All | [Data](data.md) |
| ☐ | The provider's retention and training terms are known and acceptable | All | [Deployment Models](deployment-models.md) |

## 5. Build

| | Check | Tier | Page |
|---|---|---|---|
| ☐ | Input and output guardrails are chosen from the threats and tuned to the domain | All | [Guardrails](guardrails.md) |
| ☐ | Model output is encoded, parameterised or validated before reaching browsers, queries, commands or templates (LLM05) | All | [Guardrails](guardrails.md) |
| ☐ | Answers show sources; uncertainty and AI-generated content are labelled (LLM09) | M+ | [People](people.md) |
| ☐ | An inventory lists models, tools, MCP servers, skills, prompts and datasets, with versions pinned (LLM03, ASI04, UK5, UK7) | All | [Supply Chain](supply-chain.md) |
| ☐ | Every new tool, skill or server is approved; changes to tool descriptions are detected (ASI04) | M+ | [Supply Chain](supply-chain.md) |
| ☐ | Model files come from approved sources in safe formats, with hashes checked (LLM03) | All | [Supply Chain](supply-chain.md) |
| ☐ | AI-written code is reviewed, scanned and tested; new dependencies are checked (ASI05) | All | [Supply Chain](supply-chain.md) |
| ☐ | Agents that run code, browse or use a computer run in a sandbox with restricted egress and no real sessions (ASI05) | All | [Limiting Agents](limiting-agents.md) |
| ☐ | Predictive models have rate-limited, authenticated access and adversarial testing | M+ | [Predictive Models](classic-ml.md) |

## 6. Test before release

| | Check | Tier | Page |
|---|---|---|---|
| ☐ | An evaluation suite covers real tasks, known attacks and legitimate traffic that must not be blocked (UK9) | M+ | [Changing a Live System](changing-live-systems.md) |
| ☐ | Red teaming covers injection through every untrusted input, data extraction and reaching outside the purpose (UK9) | H+ | [Incident Response](incident-response.md) |
| ☐ | Guardrail catch rate and false-positive rate are measured | M+ | [Guardrail Changes](guardrails-as-code.md) |
| ☐ | Retrieval permissions are tested as a user without access | All | [Data](data.md) |
| ☐ | The stop and the fallback have been tested | M+ | [Stopping](stopping.md) |

## 7. Deploy and operate

| | Check | Tier | Page |
|---|---|---|---|
| ☐ | Every request, retrieval, tool call, delegation and decision is logged with one trace identifier, from sources the agent cannot alter (UK12) | All | [Logging](logging.md) |
| ☐ | Expected behaviour is written down for monitoring to compare against | H+ | [Logging](logging.md) |
| ☐ | A monitoring agent or rules watch behaviour against intent and warn the owner (ASI10) | M+ | [Monitoring](monitoring.md) |
| ☐ | The agent cannot reach or change its own monitoring; telemetry gaps raise alerts (ASI10) | H+ | [Monitoring](monitoring.md) |
| ☐ | Judges are used only where risk earns them, and their failure mode is defined | H+ | [Monitoring](monitoring.md) |
| ☐ | A named person can stop the system at any time, with a switch outside the AI stack (UK4) | All | [Stopping](stopping.md) |
| ☐ | Each control has a fail-open or fail-closed posture set by tier; a PACE fallback plan exists (ASI08) | M+ | [Stopping](stopping.md) |
| ☐ | Changes are evaluated, rolled out gradually and reversible by configuration; models are pinned (UK11) | M+ | [Changing a Live System](changing-live-systems.md) |
| ☐ | Guardrails are managed as code and updated through an evaluation gate | M+ | [Guardrail Changes](guardrails-as-code.md) |
| ☐ | AI components are in the patch process; exposed, exploited flaws are fixed or mitigated in days (UK11) | All | [Defending at Machine Speed](defending-at-speed.md) |
| ☐ | AI incident types, containment steps and evidence collection are in the incident process | All | [Incident Response](incident-response.md) |

## 8. People

| | Check | Tier | Page |
|---|---|---|---|
| ☐ | Staff have approved AI tools, and consumer AI use with company data is detected and limited | All | [People](people.md) |
| ☐ | Payments and account changes need verification that a deepfake cannot pass | All | [People](people.md) |
| ☐ | Each group that uses, builds, approves or is targeted through the system is trained for its risks (UK1) | All | [People](people.md) |
| ☐ | Users are told they are dealing with AI and can reach a person (UK10) | All | [People](people.md) |

## 9. Retire

| | Check | Tier | Page |
|---|---|---|---|
| ☐ | Models, embeddings, logs, memory and caches are deleted or archived by policy (UK13) | All | [Data](data.md) |
| ☐ | Identities and credentials are revoked; vendors confirm deletion (UK13) | All | [Data](data.md) |
| ☐ | The inventory is updated only after the above | All | [Supply Chain](supply-chain.md) |

## Across the estate

Some checks are about the organisation, not one system:

| | Check | Page |
|---|---|---|
| ☐ | An inventory of all AI systems, including SaaS features, copilot agents and shadow AI, with owners and tiers | [Supply Chain](supply-chain.md), [People](people.md) |
| ☐ | Platform controls (gateways, logging, identity) are shared so each team does not rebuild them | [Cloud Architecture](cloud-architecture.md) |
| ☐ | The external attack surface, including AI endpoints, is known and authenticated | [Defending at Machine Speed](defending-at-speed.md) |
| ☐ | A post-quantum cryptography inventory and plan exist | [Defending at Machine Speed](defending-at-speed.md) |
| ☐ | Lessons from incidents, yours and public ones, feed back into threat models and monitoring | [Incident Response](incident-response.md) |

!!! info "References"
    - [OWASP Top 10 for LLM Applications 2025](https://genai.owasp.org/resource/owasp-top-10-for-llm-applications-2025/)
    - [OWASP Top 10 for Agentic Applications (2026)](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/)
    - [UK Code of Practice for the Cyber Security of AI](https://www.gov.uk/government/publications/ai-cyber-security-code-of-practice)
    - [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework)
    - [NIST AI 600-1: Generative AI Profile](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf)
    - [NIST AI 100-2 E2025: Adversarial Machine Learning](https://csrc.nist.gov/pubs/ai/100/2/e2025/final)
    - [Google Secure AI Framework (SAIF)](https://safety.google/cybersecurity-advancements/saif)
    - [MITRE ATLAS](https://atlas.mitre.org/)
