---
title: "SaaS, Copilots, Managed Platforms or Self-Hosted: Choosing the Security Posture"
description: "How the security of AI differs when it is consumed inside SaaS, through enterprise copilots, built on managed platforms such as Amazon Bedrock, or self-hosted on your own servers: the same risks, different owners for the controls, and a method for working out the right posture for each."
---

# SaaS, Copilots, Managed Platforms or Self-Hosted

!!! abstract "In one sentence"
    The risks are the same however you consume AI; what changes is who can implement each control and what evidence you can get, so set the tier from the use case, list the controls it needs, and for each one decide whether you build it, configure it, verify the vendor does it, or compensate for its absence.

An architect is rarely choosing between "secure" and "insecure" AI. They are choosing between four ways of getting the same capability, each of which moves controls between the organisation and its vendors. A summarisation feature in a CRM, a copilot over the organisation's mail, an application on Amazon Bedrock and an open-weight model on the organisation's own GPUs all face prompt injection, data exposure and agents doing more than they should. They differ in which levers you hold.

![Four ways to consume AI, and who holds the controls](images/ai-deployment-models.svg){ .arch-diagram }

## The traditional control

Cloud shared responsibility models: the provider secures the cloud, the customer secures what they put in it, with the split depending on whether the service is infrastructure, platform or software. Third-party risk management assesses suppliers, with contracts, certifications and audit reports standing in for controls the customer cannot see.

## What AI changes

- **The split is less familiar.** Who owns the model's behaviour, its guardrails, the prompts, the logs of what it was told? The answers differ by product and are often not where you expect.
- **The vendor's product reaches your data.** A copilot or SaaS AI feature acts on your data with your users' permissions, so a weakness in your permissions becomes a weakness in their product.
- **Features arrive without a project.** Vendors switch on AI features in existing SaaS products, and business users build agents in low-code copilot tools. AI arrives without a design review.
- **Managed does not mean secured.** Managed model platforms give you guardrail, logging and network features, but many are configured by you and some are off by default.
- **Self-hosted means everything.** Running an open-weight model makes you the model provider: weights provenance, serving software, safety behaviour and abuse monitoring are yours.

## The four models

### 1. AI inside SaaS

AI features in products you already use: CRM, service management, HR, finance, collaboration.

- **The vendor owns:** the model, the prompts, the guardrails, the application logic, the infrastructure, and most of the logging.
- **You own:** whether the feature is enabled and for whom, which data it can reach inside the product, the product's permissions and sharing, and what the feature is allowed to do (draft only, or act).
- **You usually cannot:** see the prompts, add your own guardrails inside the product, or get full logs of what the AI was given.
- **Typical gaps:** features enabled by default in a release; AI actions running with broad integration accounts; limited audit logs.

### 2. Copilots and enterprise assistants

Assistants that work across your mail, files, chat and business systems, such as Microsoft 365 Copilot, Gemini for Google Workspace, ChatGPT Enterprise or Claude for Work.

- **The vendor owns:** the model, the orchestration, the platform's guardrails and the service's security.
- **You own:** identity and access, **the permissions on everything the assistant can search** (it surfaces whatever each user can already reach, [Data](data.md)), sensitivity labels and data loss prevention, which connectors, plugins and agents are allowed, retention, and audit configuration.
- **Watch for:** low-code agent builders inside the copilot platform. An agent a business user builds there, connected to your systems with actions, is a custom AI application, even though no developer wrote it. Put it through the same tiering and review ([Risk Tiers](risk-tiers.md)).
- **Typical gaps:** overshared content surfacing; connectors and plugins added without review; agents published to many users with the builder's permissions.

### 3. Managed model platforms

Models consumed by API from a cloud platform, such as Amazon Bedrock, Azure AI Foundry or Google Vertex AI, usually with agent, retrieval and guardrail services alongside.

- **The provider owns:** the infrastructure, the hosted models, the isolation between customers, and the platform features.
- **You own:** the application, prompts, tools and their permissions, retrieval and its access control, agent identity, which models are allowed, guardrail configuration, network setup, and logging. Most of this site applies in full.
- **Check the defaults:** whether model invocation logging is on, whether guardrails are attached to every call, whether traffic uses private endpoints, which regions process data, whether prompts are retained for abuse monitoring and whether you can opt out.
- **Typical gaps:** guardrails configured for some applications and not others; prompt logging never switched on; broad IAM permissions to invoke any model; agents built on platform agent services with wide tool access.

### 4. Self-hosted

Open-weight models served on your own servers, cluster or GPUs, or a model you trained or fine-tuned.

- **You own:** everything above, plus the model weights and where they came from, the serving software and its patching, the hardware and its isolation, the model's safety behaviour, and any abuse monitoring a provider would otherwise do.
- **You gain:** data never leaves your environment, full logs, full control of versions and configuration, and no dependence on a provider's terms or retirement schedule.
- **Typical gaps:** model servers exposed without authentication; serving frameworks left unpatched; weights downloaded without provenance checks, or in formats that run code on load ([Supply Chain](supply-chain.md)); no guardrails, because the provider's safety layer is not there; no one watching for misuse.

Self-hosting an open-weight model is a deliberate trade, and often a legitimate one (data residency, latency, cost at scale). Make it explicitly:

- **Nobody can recall or patch it for you.** A provider can withdraw or fix a hosted model; weights you hold are yours to maintain, and nobody pushes safety updates to them.
- **Safety training is fragile.** Safeguards on open-weight models can be removed quickly and cheaply, and fine-tuning, quantisation or converting formats can weaken them by accident. Re-test safety behaviour after any of these.
- **Your guardrails are the only guardrails.** Run them as a separate service in front of the model, not as instructions inside it.
- **You see only what you instrument.** Hosted services come with usage dashboards and abuse signals; a self-hosted model shows nothing you have not built.
- **Keep the judge independent.** A common pattern is to serve the main workload on a self-hosted model for sovereignty or cost, and run the judge on a different model. A judge on a weakened open-weight model is worse than none, because it gives false assurance.
- **Budget for it.** A HIGH use case on a self-hosted model needs more people, tooling and testing than the same use case on a managed platform.

Fine-tuning a model on a managed platform sits between 3 and 4: the provider runs the infrastructure, but the training data and the resulting model's behaviour are yours ([Data](data.md)).

## Who owns what

| Control | AI inside SaaS | Copilots | Managed platform | Self-hosted |
|---|---|---|---|---|
| Infrastructure and tenant isolation | Vendor | Vendor | Provider | **You** |
| Model weights, provenance, safety tuning | Vendor | Vendor | Provider (you choose the model) | **You** |
| Serving software and its patching | Vendor | Vendor | Provider | **You** |
| Prompts and application logic | Vendor | Vendor | **You** | **You** |
| Guardrails | Vendor | Vendor, some settings yours | **You configure** platform or your own | **You** |
| Tools, actions and their limits | Vendor, you enable | Shared: you approve connectors and agents | **You** | **You** |
| Identity and permissions | **You** (in the product) | **You** | **You** | **You** |
| What data it can reach | **You** | **You** (permissions and labels) | **You** | **You** |
| Logging of prompts and actions | Vendor, limited access | Shared: you configure audit | **You** switch it on | **You** |
| Monitoring for misuse | Vendor, limited | Shared | Shared: provider abuse checks, your monitoring | **You** |
| Data retention and training use | Contract | Contract and settings | Contract and settings | **You** |
| Ability to stop it | **You**: switch feature off | **You**: disable for users or agents | **You** | **You** |
| Use-case fitness and accountability | **You** | **You** | **You** | **You** |

The last rows never move. **What you build, you own. What you consume, you verify and bound.** And whatever you consume, the decision to use it, the data you connect and the accountability stay with you.

## Working out the posture

Use the same method for any of the four.

### 1. Set the tier from the use case, not the product

Tier comes from consequence and autonomy ([Risk Tiers](risk-tiers.md)). A copilot drafting internal notes and a copilot agent that can send customer emails are different tiers on the same product. "It is from a major vendor" does not lower the tier.

### 2. List the controls the tier needs

Take the controls for that tier: data permissions, injection design, limits on actions, logging, monitoring, the ability to stop, and so on.

### 3. For each control, decide how it is met

| How the control is met | What you do | Evidence |
|---|---|---|
| **You build it** | Implement and test it | Your own tests and logs |
| **You configure it** | Switch on and set the vendor's feature correctly | Configuration export, tests against your threats |
| **The vendor provides it** | Verify through assessment and contract | Certifications (for example ISO/IEC 42001, ISO 27001, SOC 2), documentation, contract terms, your own testing where allowed |
| **Nobody provides it** | Compensate, reduce scope, or accept | A recorded decision with an owner |

Behind this sit five parties, whatever the deployment model: the **cloud provider** (infrastructure and tenancy isolation), the **model provider** (training, model integrity, safety evaluation), the **orchestrator** (the layer joining models to tools, memory and other agents), the **application provider** (prompts, guardrails, business logic, the actions available) and you, the **AI customer** (fitness for the use case, the data you feed in, monitoring outcomes, and accountability to your own customers and regulators). When you build, you hold most of these roles; when you consume, you hold the last one, and the control does not disappear, it changes hands. A vendor owning a control reduces what you implement, not what you are accountable for.

### Questions for the vendor

Scale the depth to the tier: the basics at LOW, most of this at MEDIUM, all of it at HIGH, and all of it with independent verification at CRITICAL.

| Area | Ask |
|---|---|
| **Assurance** | Certifications and their scope (ISO/IEC 27001, ISO/IEC 42001, SOC 2 Type II); last penetration test and open critical or high findings; any independent AI security assessment |
| **Data** | What is processed, and where; encryption; who at the vendor can see it and how that is logged; retention of inputs, outputs and logs, whether it can be turned off, and the deletion process and timescale; whether your data trains or improves models or is shared, and whether that can be ruled out in the contract |
| **Model** | Which models, from whom, and which version; whether the version can be pinned; built-in safety measures, whether you can configure them, and their known error rates; how drift is monitored |
| **Access and logs** | Single sign-on and MFA; how API keys are issued, scoped and rotated; what is logged, whether logs are tamper-evident and can be exported to your SIEM, and for how long |
| **Change** | How model and behaviour changes are announced, the notice period for breaking changes, whether you can opt out or stay on a version, and the deprecation policy |
| **Incidents** | Notification commitment and how it is delivered; breaches in the last three years and what changed; vulnerability disclosure or bug bounty programme |
| **AI-specific** | Protection against prompt injection and testing against adversarial input; output filtering; how it behaves when it does not know; source attribution for retrieval; whether decision rationale can be logged |
| **Continuity and exit** | Availability commitment and record; recovery time and point; failover and regions; what data comes back on exit, in what format, and how hard migration would be |
| **Contract** | Liability for outputs; IP indemnity; audit rights; data processing agreement; governing jurisdiction |

Score each area, note critical issues, and record the decision and any conditions. The CSA AI Consensus Assessment Initiative Questionnaire (AI-CAIQ) covers similar ground if your organisation uses CSA material.

### 4. Close the gaps

When a control the tier needs is not available in the deployment model:

- **Bound the reach.** Restrict which data the feature or copilot can access, and which actions it can take. This works in every model and is usually the strongest option you have.
- **Add a layer in front.** Put managed-platform or self-hosted calls through your own AI gateway for guardrails, masking and logging ([Architecting AI on Cloud Platforms](cloud-architecture.md)). For SaaS and copilots, use data loss prevention, conditional access and labels around the product.
- **Reduce autonomy.** Draft rather than act, or require approval for actions.
- **Change model.** If a HIGH or CRITICAL use case needs controls a SaaS feature cannot give you, building on a managed platform may be the right answer. If you cannot run a self-hosted model to the standard a provider would, a managed platform may be safer.
- **Accept, explicitly**, with a named owner, if the residual risk fits the appetite.

### 5. Keep it under review

Vendors change features, defaults and terms. Re-check when the vendor releases major AI changes, when you connect new data or actions, and at least annually for HIGH and CRITICAL systems.

## A rough guide to fit

| Situation | Usually fits best |
|---|---|
| Productivity on existing content, internal users, LOW to MEDIUM | Copilot or SaaS feature, with permissions cleaned up first |
| A business process inside one SaaS product, low autonomy | The SaaS product's AI feature, bounded |
| Customer-facing, sensitive data, or actions on core systems | Managed platform, where you own the controls |
| Data that must not leave your environment, or very high volume at low cost | Self-hosted, if you can operate it to standard |
| A business user wants an agent with actions | Treat as a custom application, whatever tool builds it |

Most organisations use all four at once. The goal is not one model for everything, but the right posture for each use case, recorded so a reviewer can see why.

## Questions for the review

- Which deployment model is this, and which controls does it leave with you, with the vendor, and with nobody?
- Was the tier set from the use case, independent of the vendor?
- For each control the tier needs, is it built, configured, verified, or compensated, and what is the evidence?
- What data can the AI reach, and are the permissions on that data right?
- For copilots and SaaS: which AI features, connectors and user-built agents are enabled, and who approved them?
- For managed platforms: are logging, guardrails and private networking actually switched on for this application?
- For self-hosted: who patches the serving software, where did the weights come from, and what replaces the provider's safety and abuse monitoring?
- What do the contract and settings say about data retention, training use, region and incident notification?

!!! info "References"
    - [AWS: Generative AI Security Scoping Matrix](https://aws.amazon.com/ai/generative-ai/security/scoping-matrix/)
    - [AWS: Shared Responsibility Model](https://aws.amazon.com/compliance/shared-responsibility-model/)
    - [Microsoft: AI shared responsibility model](https://learn.microsoft.com/en-us/azure/security/fundamentals/shared-responsibility-ai)
    - [CSA AI Controls Matrix](https://cloudsecurityalliance.org/artifacts/ai-controls-matrix)
    - [OWASP Top 10 for LLM Applications 2025](https://genai.owasp.org/resource/owasp-top-10-for-llm-applications-2025/)
    - [ISO/IEC 42001:2023](https://www.iso.org/standard/81230.html)
