---
title: Traditional Controls AI Depends On
description: "The traditional security controls every AI system depends on: identity, secrets, network, data protection, logging, change management, supply chain and incident response, and what AI changes about each."
---

# Traditional Controls AI Depends On

!!! abstract "In one sentence"
    Most AI incidents are traditional control failures that happened faster, so get identity, secrets, network, data, logging, change and incident response right first, then adjust each for what AI changes.

Read the incident record on the [News](news.md) page and a pattern stands out. The failures that do the damage are rarely exotic. An agent held a credential with more access than its task needed. A secret sat in a configuration file the agent could read. Nothing stopped a tool from reaching the internet. Nobody logged the tool calls. The AI made these weaknesses faster to find and faster to exploit, but the weaknesses were already there.

That is good news for an architect. You already know how to build these controls, your organisation already has standards for them, and your auditors already know how to test them. This page lists the eight that AI depends on most, says what each must already do, and what AI changes about it. The AI-specific pages that follow build on these. None of them work without them.

!!! tip "Use your organisation's standards"
    Where your organisation has a standard for any of these, use it. The point of this page is not a new control set; it is the adjustment each existing control needs when the thing using it is an AI system.

## What AI changes, in general

Five things about AI systems put pressure on controls that were designed for people and conventional software:

- **Speed.** An agent can make hundreds of tool calls in the time a person makes one. Controls that rely on someone noticing are too slow.
- **Autonomy.** An agent chooses its own next step. Controls that assume the application only does what its code says no longer hold.
- **Unpredictable output.** The same input can produce different actions. Testing cannot cover every path.
- **Text as instructions.** Anything the model reads, including a document, a web page or a tool result, can try to redirect it.
- **Chains of agents.** One agent calls another, which calls a tool. Authority, data and errors travel down the chain.

Keep these in mind for each control below.

## 1. Identity and access

**What it must already do:** every human and service authenticates; access is granted by role and least privilege; access is reviewed and revoked when it is no longer needed.

**What AI changes:**

- An agent is a new kind of identity. It is not a user and not a conventional service account, because it decides what to do with its access. Give each agent its own identity, never a shared one.
- Least privilege has to be per task, not per application. An agent that needs to read one mailbox for one task should not hold access to every mailbox for every task.
- Agents act on behalf of users. The question "whose authority is this action using?" needs an answer you can see in the logs.

**Go deeper:** [Agent Identity and Delegation](agent-identity.md).

## 2. Secrets and credentials

**What it must already do:** secrets live in a managed store, are rotated, are never in code or configuration files, and are scanned for in repositories.

**What AI changes:**

- A secret the model can see can be talked out of it. Keep secrets out of prompts, context, tool results and model output entirely.
- MCP client configuration files, agent settings and skill packages are new places for secrets to hide, and they are often committed to repositories.
- Gateways and orchestrators tend to accumulate keys for every model provider and tool. Prefer brokering short-lived credentials per request over standing keys held centrally.

**Go deeper:** [Agent Identity and Delegation](agent-identity.md).

## 3. Network and segmentation

**What it must already do:** systems sit in zones with defined routes between them; egress is restricted; administrative interfaces are not exposed.

**What AI changes:**

- Egress is now the main exfiltration path for prompt injection. A rendered image, a link preview, a webhook or a web search can carry data out. Restrict agent egress to named destinations.
- Model endpoints, vector stores, tool servers and agent runtimes each need a zone, so that a compromised agent cannot reach the rest.
- Agent sandboxes need network policy too. A code-executing agent with open internet access is a remote shell.

**Go deeper:** [Limiting What an Agent Can Do](limiting-agents.md).

## 4. Data protection and classification

**What it must already do:** data is classified; access follows classification; sensitive data is encrypted, masked or minimised; data loss prevention watches the main channels.

**What AI changes:**

- AI finds data nobody knew was exposed. Search, assistants and retrieval read everything their identity can reach, so permissions that were wrong but harmless become a disclosure the first time someone asks the right question.
- Context windows, embeddings, vector stores and agent memory are new stores of sensitive data, often outside existing classification and retention.
- Data loss prevention has to cover model output and tool arguments, not just email and file transfer.

**Go deeper:** [Data: Exposure, Poisoning and Leakage](data.md).

## 5. Logging and monitoring

**What it must already do:** security-relevant events are logged centrally, retained, protected from tampering, and reviewed by the SOC.

**What AI changes:**

- The events that matter are new: model calls, prompts and responses, tool calls with their arguments, retrievals, delegations between agents, and approvals.
- Logs must come from the platform (gateway, tool proxy, identity provider), not from the agent's own account of what it did, because an agent can be steered to misreport.
- Volume rises sharply. Reading logs across agents and applications at that volume is exactly where AI itself helps.

**Go deeper:** [Logging and Expected Telemetry](logging.md), [Monitoring Agents and Judges](monitoring.md).

## 6. Change and configuration management

**What it must already do:** changes are reviewed, tested, approved and recorded; configuration is version-controlled; production drift is detected.

**What AI changes:**

- System prompts, tool definitions, guardrail settings, skills and model versions are configuration. A one-line prompt change can alter behaviour as much as a code release. Put them through the same release process.
- Model providers change models under you. Pin versions, and treat a provider's model update as a change that needs testing.
- Agents that can edit their own configuration files, instruction files or memory can change their own behaviour. Make those files read-only to the agent.

**Go deeper:** [Supply Chain](supply-chain.md), [Changing a Live System](changing-live-systems.md), [Automating Guardrail Changes](guardrails-as-code.md).

## 7. Vulnerability and supply chain management

**What it must already do:** components are inventoried; vulnerabilities are tracked and patched; third-party software is assessed before use.

**What AI changes:**

- The inventory grows: models, inference platforms, agent frameworks, MCP servers, plugins, skills and datasets.
- Agent frameworks and gateways have had serious vulnerabilities of their own. They are infrastructure and need patching like any other.
- Marketplaces for skills and tool servers are a new distribution channel for malicious code, with installation often a single click.
- Attackers' agents now turn published patches into working exploits within hours, so patch windows measured in weeks are too slow for exposed systems.

**Go deeper:** [Supply Chain](supply-chain.md), [Patching and Post-Quantum Cryptography](patching-and-crypto.md), [Defending at Machine Speed](defending-at-speed.md).

## 8. Incident response

**What it must already do:** incidents are detected, classified, contained, eradicated and learned from, with defined roles and tested runbooks.

**What AI changes:**

- New incident types: prompt injection, data disclosure through an assistant, an agent acting outside its purpose, a poisoned retrieval source.
- Containment must be fast enough for an agent's speed, and must not leave transactions half-done.
- Evidence is different: you need the prompts, retrieved content, tool calls and model version to reconstruct what happened.

**Go deeper:** [Incident Response, Testing and Red Teaming](incident-response.md), [Stopping an Agent](stopping.md).

## Who owns what

AI systems blur the line between the platform team, the application team and security. Agree it explicitly:

| Area | Usually owned by | AI-specific addition owned by |
|---|---|---|
| Identity provider, network, secrets store | Platform or infrastructure | The application team, for the per-agent identities, scopes and egress rules |
| Logging pipeline and SOC | Security operations | The application team, for what the AI emits and what normal looks like |
| Change management | Engineering governance | The application owner, for prompts, tools, skills and model versions |
| Incident response | Security operations | The application owner, for the stop decision and the fallback |

## Questions for the review

- Which of the eight controls does this system rely on, and does each already meet your organisation's standard?
- Does each agent have its own identity, and are its credentials short-lived?
- Are there any secrets in prompts, configuration files, tool definitions or skill packages?
- Is agent egress restricted to named destinations?
- Are prompts, tool definitions and model versions under change control?
- Will the SOC see AI-specific events, from platform sources?

## Detail

The earlier version of this site specified 85 infrastructure controls across these areas, with policy-as-code examples and platform patterns for AWS, Microsoft and Databricks. It is kept as a frozen reference: [Infrastructure controls](archive/infrastructure/README.md) and the [machine-readable catalogue](archive/infrastructure/catalog/README.md).

!!! info "References"
    - [NIST Cybersecurity Framework 2.0](https://www.nist.gov/cyberframework)
    - [ISO/IEC 27001:2022](https://www.iso.org/standard/27001)
    - [NIST SP 800-53 Rev. 5: Security and Privacy Controls](https://csrc.nist.gov/publications/detail/sp/800-53/rev-5/final)
    - [OWASP Secrets Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html)
    - [OWASP Top 10 for Agentic Applications (2026)](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/)
