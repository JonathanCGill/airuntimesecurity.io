---
title: Framework Coverage Map
description: "Where each item of the main AI security frameworks is covered on this site: the OWASP Top 10 for LLM and agentic applications, the UK AI Cyber Security Code of Practice, NIST AI RMF and adversarial ML taxonomy, Google SAIF and MITRE ATLAS, and what the site deliberately leaves out."
---

# Framework Coverage Map

!!! abstract "In one sentence"
    Each item of the main AI security frameworks, and the page on this site that tells you what to do about it, so you can apply best practice from one place and still show which framework requirement you have met.

The site is written so an architect does not need to read a dozen frameworks before making a call. This page is the evidence: for each framework, every item, and where it is covered. Framework names and item titles are summarised; always cite the official text in formal documents. The [Architect's Checklist](checklist.md) turns all of this into one list.

## OWASP Top 10 for LLM Applications (2025)

| Item | Covered on |
|---|---|
| **LLM01** Prompt Injection | [Prompt Injection](prompt-injection.md), [Guardrails](guardrails.md) |
| **LLM02** Sensitive Information Disclosure | [Data](data.md), [Guardrails](guardrails.md) |
| **LLM03** Supply Chain | [Supply Chain](supply-chain.md) |
| **LLM04** Data and Model Poisoning | [Data](data.md), [Predictive Models](classic-ml.md) |
| **LLM05** Improper Output Handling | [Guardrails: treat model output as untrusted](guardrails.md#treat-model-output-as-untrusted-input-downstream) |
| **LLM06** Excessive Agency | [Limiting What an Agent Can Do](limiting-agents.md) |
| **LLM07** System Prompt Leakage | [Agent Identity: secrets out of reach](agent-identity.md#6-keep-secrets-out-of-the-models-reach) |
| **LLM08** Vector and Embedding Weaknesses | [Data](data.md) |
| **LLM09** Misinformation | [People: over-trust](people.md#3-over-trust-and-automation-bias), [Guardrails](guardrails.md) |
| **LLM10** Unbounded Consumption | [Limiting Agents: caps](limiting-agents.md#4-caps-on-blast-radius), [Cloud Architecture](cloud-architecture.md), [Predictive Models: extraction](classic-ml.md) |

## OWASP Top 10 for Agentic Applications (2026 edition)

| Item | Covered on |
|---|---|
| **ASI01** Agent Goal Hijack | [Prompt Injection](prompt-injection.md), [Limiting Agents: purpose](limiting-agents.md#1-a-written-purpose-that-sets-the-limits) |
| **ASI02** Tool Misuse and Exploitation | [Limiting Agents](limiting-agents.md), [Cloud Architecture: tool gateway](cloud-architecture.md#2-tool-gateway) |
| **ASI03** Identity and Privilege Abuse | [Agent Identity](agent-identity.md) |
| **ASI04** Agentic Supply Chain Vulnerabilities | [Supply Chain](supply-chain.md) |
| **ASI05** Unexpected Code Execution | [Limiting Agents: sandboxes](limiting-agents.md#3-sandboxes-for-agents-that-run-code-or-browse), [Supply Chain: AI-written code](supply-chain.md#7-treat-ai-written-code-as-untrusted-code), [Guardrails](guardrails.md#treat-model-output-as-untrusted-input-downstream) |
| **ASI06** Memory and Context Poisoning | [Data: integrity](data.md#integrity-poisoning) |
| **ASI07** Insecure Inter-Agent Communication | [Agent Identity: messages between agents](agent-identity.md#8-secure-the-messages-between-agents) |
| **ASI08** Cascading Failures | [Stopping: multi-agent systems](stopping.md#7-multi-agent-systems), [Monitoring](monitoring.md) |
| **ASI09** Human-Agent Trust Exploitation | [People: over-trust](people.md#3-over-trust-and-automation-bias) |
| **ASI10** Rogue Agents | [Monitoring: agents that go rogue](monitoring.md#watching-for-agents-that-go-rogue), [Stopping](stopping.md) |

## UK AI Cyber Security Code of Practice (2025)

Thirteen principles across secure design, development, deployment, maintenance and end of life. Titles are summarised.

| Principle | Covered on |
|---|---|
| **1** Raise awareness of AI security threats and risks | [People: training](people.md#4-training-and-awareness-by-group) |
| **2** Design for security as well as function and performance | [Principles](principles.md), [Prompt Injection](prompt-injection.md), [Design Validation](design-validation.md) |
| **3** Evaluate the threats and manage the risks | [Threat Modelling](threat-modelling.md), [Risk Tiers](risk-tiers.md) |
| **4** Enable human responsibility for AI systems | [Monitoring](monitoring.md), [Stopping](stopping.md), [People](people.md) |
| **5** Identify, track and protect assets | [Supply Chain: inventory](supply-chain.md#1-an-inventory-that-covers-the-ai-parts), [Data](data.md) |
| **6** Secure the infrastructure | [Traditional Controls](traditional-controls.md), [Cloud Architecture](cloud-architecture.md) |
| **7** Secure the supply chain | [Supply Chain](supply-chain.md) |
| **8** Document data, models and prompts | [Supply Chain](supply-chain.md), [Design Validation: manifest](design-validation.md#1-make-the-design-machine-readable) |
| **9** Conduct appropriate testing and evaluation | [Changing a Live System](changing-live-systems.md), [Incident Response: red teaming](incident-response.md#testing-before-it-happens) |
| **10** Communicate with end users and affected parties | [People: being open with users](people.md#5-being-open-with-users) |
| **11** Maintain regular security updates, patches and mitigations | [Defending at Machine Speed](defending-at-speed.md), [Guardrail Changes](guardrails-as-code.md) |
| **12** Monitor system behaviour | [Logging](logging.md), [Monitoring](monitoring.md) |
| **13** Ensure proper data and model disposal | [Data: end of life](data.md#end-of-life) |

## NIST AI Risk Management Framework and Generative AI Profile

| Function | What it asks | Covered on |
|---|---|---|
| **Govern** | Policies, roles, accountability, inventory, culture | [Risk Tiers](risk-tiers.md), [Review](review.md), [People](people.md), [Frameworks and Regulation](frameworks-and-regulation.md) |
| **Map** | Context, intended purpose, impacts, risks | [Principles](principles.md), [Limiting Agents: purpose](limiting-agents.md), [Threat Modelling](threat-modelling.md) |
| **Measure** | Testing, evaluation, metrics, monitoring | [Changing a Live System](changing-live-systems.md), [Guardrail Changes](guardrails-as-code.md), [Monitoring](monitoring.md) |
| **Manage** | Prioritise, respond, recover, decommission | [Stopping](stopping.md), [Incident Response](incident-response.md), [Data: end of life](data.md#end-of-life) |

The generative AI profile's security-relevant risks (information security, data privacy, information integrity, value chain and component integration, human-AI configuration) are covered by the pages above.

## NIST AI 100-2: adversarial machine learning

| Attack class | Covered on |
|---|---|
| **Evasion** | [Predictive Models](classic-ml.md) |
| **Poisoning** | [Predictive Models](classic-ml.md), [Data](data.md) |
| **Privacy attacks** (membership inference, inversion, extraction) | [Predictive Models](classic-ml.md) |
| **Direct and indirect prompt injection** | [Prompt Injection](prompt-injection.md) |
| **Misuse** | [Guardrails](guardrails.md), [Monitoring](monitoring.md) |
| **Supply chain** | [Supply Chain](supply-chain.md) |
| **Agent security** | [Limiting Agents](limiting-agents.md), [Agent Identity](agent-identity.md) |

## Google Secure AI Framework (SAIF)

| Core element | Covered on |
|---|---|
| Expand strong security foundations to the AI ecosystem | [Traditional Controls](traditional-controls.md) |
| Extend detection and response to bring AI into the threat universe | [Logging](logging.md), [Monitoring](monitoring.md), [Incident Response](incident-response.md) |
| Automate defences to keep pace with new and existing threats | [Defending at Machine Speed](defending-at-speed.md), [Guardrail Changes](guardrails-as-code.md) |
| Harmonise platform-level controls for consistent security | [Cloud Architecture](cloud-architecture.md), [Deployment Models](deployment-models.md) |
| Adapt controls and create faster feedback loops | [Changing a Live System](changing-live-systems.md), [Design Validation](design-validation.md) |
| Contextualise AI system risks in surrounding business processes | [Risk Tiers](risk-tiers.md), [Stopping: safe state](stopping.md#6-design-the-safe-state), [Worked Examples](worked-examples.md) |

## MITRE ATLAS

ATLAS catalogues real adversary tactics and techniques against AI systems. Use it in [Threat Modelling](threat-modelling.md) to pick realistic attack paths, in [Incident Response](incident-response.md) to plan red-team scenarios, and in [Monitoring](monitoring.md) to name what detections look for.

## Management system standards

**ISO/IEC 42001** sets out an AI management system: policy, roles, risk assessment, impact assessment, lifecycle controls and continual improvement. This site does not replace it. Its system-level practices give an organisation running ISO/IEC 42001 the technical content for the security controls; the [Checklist](checklist.md) can serve as evidence for the relevant Annex A controls.

## What this site deliberately leaves out

- **Model safety research and alignment**: how model developers make models refuse harmful requests. Here, model behaviour is treated as something to contain, not something you control.
- **Fairness, bias and wider ethics**: important, and covered by the NIST AI RMF and the EU AI Act, but outside a security reviewer's usual remit.
- **Catastrophic misuse** (chemical, biological, nuclear): the concern of model developers and governments.
- **Certification**: nothing here is an audit standard or evidence of compliance on its own ([About](about.md)).

!!! info "References"
    - [OWASP Top 10 for LLM Applications 2025](https://genai.owasp.org/resource/owasp-top-10-for-llm-applications-2025/)
    - [OWASP Top 10 for Agentic Applications (2026)](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/)
    - [UK Code of Practice for the Cyber Security of AI](https://www.gov.uk/government/publications/ai-cyber-security-code-of-practice)
    - [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework)
    - [NIST AI 600-1: Generative AI Profile](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf)
    - [NIST AI 100-2 E2025: Adversarial Machine Learning](https://csrc.nist.gov/pubs/ai/100/2/e2025/final)
    - [Google Secure AI Framework (SAIF)](https://safety.google/cybersecurity-advancements/saif)
    - [MITRE ATLAS](https://atlas.mitre.org/)
    - [ISO/IEC 42001:2023](https://www.iso.org/standard/81230.html)
