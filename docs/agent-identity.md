---
title: Agent Identity and Delegation
description: "Identity for AI agents: one identity per agent, short-lived scoped credentials, acting on behalf of users without inheriting their full authority, no authority passed down a chain of agents, and secrets kept out of the model's reach."
---

# Agent Identity and Delegation

!!! abstract "In one sentence"
    Give every agent its own identity and short-lived credentials scoped to the task, make each hop in a chain prove its own authority, and keep every secret out of anything the model can read.

Scoped permissions and short-lived credentials are the two controls cited most often in the incident verdicts on the [News](news.md) page. That is not because identity is a new problem. It is because AI agents break the assumptions most identity designs were built on, and attackers have noticed.

## The traditional control

Every person and service authenticates with its own identity. Access is granted by role, kept to least privilege, reviewed periodically and revoked when no longer needed. Service accounts are owned, secrets are vaulted and rotated, and privileged access is time-limited.

## What AI changes

- **An agent is a new kind of identity.** It is not a person, and it is not a conventional service that only does what its code says. It decides how to use its access, so the access itself is the limit.
- **Agents act for people.** An assistant reading a user's mail acts on that user's behalf. The question "whose authority is this?" has two answers at once, and both need to be visible.
- **Agents call agents.** An orchestrator delegates to a sub-agent, which calls a tool, which calls an API. If each hop simply passes along the credential it received, one compromise anywhere reaches everything the first credential could.
- **Credentials pile up in new places.** Model gateways, orchestrators and MCP client configurations tend to accumulate long-lived keys for every provider and tool.
- **Secrets in context leak.** Anything in the model's context can be repeated, summarised or sent out by an injected instruction.

## What to add

### 1. One identity per agent

- Every agent has its own identity in your identity provider, never a shared service account and never a borrowed human account.
- Each identity has a named owner, a stated purpose and an expiry or review date, like any other non-human identity.
- Agents created dynamically at run time get identities from the platform, with a lifetime no longer than the task.
- Logs record the agent's identity on every action, so you can tell agents apart and revoke one without touching the rest.

### 2. Short-lived, task-scoped credentials

- Prefer workload identity (the platform proves who the agent is) over static keys.
- Issue credentials for the task, scoped to the resources the task needs, expiring in minutes or hours, not months.
- Separate read from write. A session that only needs to read should never hold a token that can write.
- Revocation must work in minutes. Test it.

### 3. Acting on behalf of users without inheriting everything

When an agent acts for a user, it should get the **intersection** of what the user may do and what the agent's purpose needs, not the user's full authority.

- Use token exchange or on-behalf-of flows, so the agent's token carries both identities and a reduced scope.
- Enforce the user's permissions at the data source, especially in retrieval. An assistant should never return a document the user could not open directly ([Data](data.md)).
- Require the user's fresh confirmation, or step-up authentication, before high-consequence actions taken in their name.

### 4. No authority passed down a chain

In multi-agent systems, each hop proves its own authority ([Principle 7](principles.md#p7)):

- A sub-agent receives a credential minted for its own task, not the orchestrator's credential.
- Scope can only narrow as it passes down a chain, never widen.
- Messages from other agents are untrusted input. An instruction from the orchestrator does not grant permission; the gateway checks the sub-agent's own grant.
- Record the full delegation chain in the logs: which agent asked which, on whose behalf, with what scope.

### 5. Broker credentials instead of holding them

Gateways and orchestrators are attractive targets because they tend to hold standing keys for every model provider and tool. Instead:

- the gateway holds no standing keys;
- for each request, a credential broker issues a short-lived credential for that flow only;
- the credential never enters the model's context and is injected at the network or tool layer.

Compromising the gateway then yields credentials that expire in minutes and cover one flow, not every provider at once.

### 6. Keep secrets out of the model's reach

- No secrets in system prompts, tool descriptions, skill files or retrieved content.
- No tool that returns a secret in its result. A `get_secret` or `read_env` tool hands credentials to whatever has hijacked the model.
- No literal keys in MCP client configuration or agent settings files. They sit in repositories and home directories that any agent with file access can read. Use references resolved by a launcher from the secrets store.
- Scan prompts, configuration, skill packages and repositories for secrets, and rotate anything found rather than just moving it.

### 7. Govern the lifecycle

Non-human identities outnumber people in most organisations, and agents are accelerating that. For each agent identity: create it through a request with an owner and purpose; review it on a schedule; detect when it has not been used; and decommission it when the agent is retired. Orphaned agent identities with standing access are the AI version of a leaver whose account was never closed.

### 8. Secure the messages between agents

When agents talk to each other, through an orchestrator, a message bus, an agent-to-agent protocol or MCP, the messages are a channel an attacker can try to spoof, alter or replay.

- **Authenticate both ends.** Each agent proves its identity to the other, for example with mutual TLS or signed tokens from workload identity. Never accept a message because it claims to come from a trusted agent.
- **Protect integrity and freshness.** Sign messages or use authenticated channels, and include identifiers and timestamps so a captured message cannot be replayed.
- **Authorise every message** against the sender's own grant, not the task it says it belongs to.
- **Validate content against a schema**, and treat free text from another agent as untrusted input to the model ([Prompt Injection](prompt-injection.md)).
- **Do not trust self-description.** An agent's published description of its own capabilities is a claim; register and approve agents rather than discovering and trusting them at run time.
- **Follow the MCP authorization specification carefully.** Clients should check which authorization server they are sent to and that tokens are bound to the intended server; [several implementations got this wrong](news.md#2026-10-23-the-mcp-server-picks-the-authorization-server-and-two-official-sdks-and-opencode-trusted-the-choice).

## Questions for the review

- Are messages between agents authenticated, integrity-protected and authorised against the sender's own grant?
- Does each agent have its own identity, with an owner, a purpose and a review date?
- How long do agent credentials live, and what do they allow?
- When the agent acts for a user, does it get the intersection of the user's and the agent's authority, or the user's full authority?
- In a chain of agents, does each hop get its own narrower credential?
- Does any gateway or orchestrator hold standing keys for many providers?
- Are there secrets in prompts, tool descriptions, configuration files, skill packages or tool results?
- How quickly can one agent's access be revoked, and when was that last tested?

## Detail

The earlier version of this site specified these as controls, with more on non-human identity lifecycle and delegation chains: [Identity & Access (MASO)](archive/maso/controls/identity-and-access.md), [IAM Governance](archive/core/iam-governance.md), [Delegation Chains](archive/infrastructure/agentic/delegation-chains.md), [NHI Lifecycle](archive/extensions/technical/nhi-lifecycle.md).

!!! info "References"
    - [OWASP Top 10 for Agentic Applications (2026)](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/)
    - [OWASP Secrets Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html)
    - [RFC 8693: OAuth 2.0 Token Exchange](https://datatracker.ietf.org/doc/html/rfc8693)
    - [Model Context Protocol: Authorization](https://modelcontextprotocol.io/specification/draft/basic/authorization)
    - [NIST SP 800-207: Zero Trust Architecture](https://csrc.nist.gov/publications/detail/sp/800-207/final)
