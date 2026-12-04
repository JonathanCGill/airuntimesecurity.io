---
title: "Architecting AI on Cloud Platforms: Gateways, Routers and Where Controls Sit"
description: "A reference architecture for AI on cloud platforms: an AI gateway and model router for every model call, a tool gateway for every action, workload identity, private networking, permission-aware retrieval, central logging and a circuit breaker, with the choices between managed services and building your own."
---

# Architecting AI on Cloud Platforms

!!! abstract "In one sentence"
    Put every model call through an AI gateway and every action through a tool gateway, give the application no standing keys, keep traffic on private routes with named egress, and send the gateways' records to one log platform, so the controls hold whichever model, cloud or framework sits behind them.

Most organisations will run AI on more than one cloud platform and more than one model provider, through frameworks that change every few months. Controls built into one application, one framework or one provider's console do not survive that. Controls placed at a few **choke points** that every request must pass do. This page sets out where those choke points are and what each enforces.

![Reference architecture for AI on a cloud platform](images/ai-cloud-reference-architecture.svg){ .arch-diagram }

## The traditional control

Cloud landing zones with account structure, central identity, network segmentation, private connectivity, and logging to a central account. API gateways in front of services. Platform teams provide approved, hardened building blocks so application teams do not rebuild security each time.

## What AI changes

- **Every application calls the same few external services**, the model providers, with keys that grant broad, expensive access. Scattering those keys across applications multiplies the risk.
- **Model choice changes often.** Teams want to switch models for cost, quality or availability. Without a routing layer, each switch is an application change and a new security review.
- **The application decides its own actions.** Network and identity controls must assume the application may try to do anything its access allows.
- **The platforms offer overlapping controls.** Cloud model services include guardrails, logging and private endpoints, each slightly different. Relying on each one's version means different controls per platform.

## The building blocks

### 1. AI gateway and model router

Every model call goes through one gateway, run by the platform team. It is the most valuable single control point in an AI architecture.

| It enforces | Why |
|---|---|
| **Approved, pinned models only** | Applications request a model by approved name; the gateway maps it to a pinned version ([Supply Chain](supply-chain.md)) |
| **Routing** | By cost, capability, data classification or region: confidential data only to models approved for it; the least capable model that does the job ([Limiting Agents](limiting-agents.md)) |
| **Guardrails** | Input and output checks applied the same way whatever the model ([Guardrails](guardrails.md)) |
| **Data masking** | Personal or confidential fields masked before they leave for an external provider ([Data](data.md)) |
| **Rate, token and cost limits** | Per application and per agent, which also stop runaway loops |
| **Failover** | To a pre-qualified alternative model when a provider is down ([Changing a Live System](changing-live-systems.md)) |
| **Logging** | Every call, with the trace identifier, application and agent identity ([Logging](logging.md)) |
| **Circuit breaker** | Switch off an application's or agent's model access in one place ([Stopping](stopping.md)) |

Options range from the cloud provider's managed gateway features, to open-source and commercial AI gateways, to an extension of your existing API gateway. Whichever you use: it holds the provider credentials so applications do not; it is itself a high-value target, so harden it, patch it quickly and keep it in a restricted zone; and avoid having it hold long-lived keys for every provider where a credential broker can issue short-lived ones ([Agent Identity](agent-identity.md)).

### 2. Tool gateway

Every action an agent takes, whether a tool call, MCP server request or business API, goes through a tool gateway (or an MCP proxy):

- allow-lists of tools per agent and per session, not per application;
- parameter validation in code, value and volume caps, and an approval step for irreversible actions;
- credentials injected per request, scoped to the task, never visible to the model;
- logging of every call, including refusals;
- a circuit breaker for each tool.

This is where [Limiting What an Agent Can Do](limiting-agents.md) and the Rule of Two per session ([Prompt Injection](prompt-injection.md)) are actually enforced.

### 3. Identity

- **Workload identity** for applications and agents: the platform proves who they are, so no static keys sit in code or configuration.
- **One identity per agent**, with short-lived, task-scoped tokens, and on-behalf-of flows when acting for a user.
- Model provider access through the gateway's identity, or through brokered short-lived credentials, never a shared key in each application.

### 4. Network

- **Private endpoints** to managed model services and data stores, so traffic stays off the public internet.
- **Egress only to named destinations** for applications and agents. An agent that can reach the whole internet has an outbound channel for anything it reads.
- **Separate zones** for the AI platform (gateways, orchestration, vector stores), which holds keys and broad data access, and for sandboxes where agents run code.

### 5. Data and retrieval

- Retrieval enforces the **requesting user's** permissions at query time, not the platform's service account.
- Vector stores and indexes are separated by tenant or classification, and classified like the data in them.
- Regions are chosen to match data residency requirements, and the router keeps confidential data on models approved for it.

### 6. Logging and monitoring

Both gateways, the identity provider and the systems of record send to one log platform, joined by a trace identifier. The [monitoring agent](monitoring.md) reads it and warns the application owner and the security operations centre. Cloud provider audit logs for the model services are a second source, not the only one.

## Managed services or build your own

| Choose managed platform features when | Build or add your own layer when |
|---|---|
| You run mostly on one cloud and its model service | You use several clouds or model providers |
| Its guardrails, logging and private endpoints meet your tier's needs, tested against your threats | You need the same controls applied identically across platforms |
| The team is small | Routing, masking or approval rules are specific to your business |

Most organisations end up with both: managed platform features as the baseline, and a thin layer of their own (often the gateway configuration and policy) that encodes their rules and stays when the platform changes.

## Shared responsibility

The model provider secures the model service and its infrastructure. You remain responsible for what you send it, which models you allow, who can call them, what the application does with the output, what the agent can reach, and the logs. Read each provider's terms for data retention, training use, region and incident notification, and record the answers in the [supply chain](supply-chain.md) inventory. How the split changes between SaaS features, copilots, managed platforms and self-hosted models is set out in [SaaS, Copilots, Managed Platforms or Self-Hosted](deployment-models.md).

## Questions for the review

- Does every model call go through a gateway, and every action through a tool gateway? Is there any way around them?
- Do applications hold model provider keys, or does the gateway or a broker?
- How is model routing controlled, and can confidential data reach a model not approved for it?
- Are model services and data stores reached over private endpoints, and is egress limited to named destinations?
- Where is the circuit breaker, and does it work at the gateway without the application's cooperation?
- Which controls come from the cloud platform, which from your own layer, and would they survive a change of platform or provider?

!!! info "References"
    - [NIST SP 800-207: Zero Trust Architecture](https://csrc.nist.gov/publications/detail/sp/800-207/final)
    - [OWASP Top 10 for Agentic Applications (2026)](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/)
    - [Model Context Protocol: Security Best Practices](https://modelcontextprotocol.io/specification/draft/basic/security_best_practices)
    - [CSA AI Controls Matrix](https://cloudsecurityalliance.org/artifacts/ai-controls-matrix)
    - [NIST AI 600-1: Generative AI Profile](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf)
