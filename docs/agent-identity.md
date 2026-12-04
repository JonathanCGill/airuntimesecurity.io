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

Lifetimes to aim for, by [tier](risk-tiers.md):

| Tier | Read-only agents | Agents that can change things | Revocation |
|---|---|---|---|
| LOW | Session or 24 hours | Not usually needed | Manual, same day |
| MEDIUM | 24 hours | 1 hour | Within 5 minutes, tested |
| HIGH | 1 hour | 15 to 60 minutes | Within 5 minutes; automatic on a monitoring alert |
| CRITICAL | Under 60 minutes for every agent | 15 minutes | Automatic, within about 30 seconds of a high-confidence alert |

A credential that has not been rotated within its window should be revoked automatically, not just flagged.

**Treat AI coding assistant sessions as machine credentials.** An authenticated session for a coding agent carries the developer's full access. Malware now targets these sessions specifically (the April 2026 Bitwarden CLI supply chain attack harvested sessions for several coding assistants). Keep them short-lived, end them when the work ends, store them apart from personal passwords, and alert on use from anywhere other than the developer's own machine.

### 3. Acting on behalf of users without inheriting everything

When an agent acts for a user, it should get the **intersection** of what the user may do and what the agent's purpose needs, not the user's full authority.

- Use token exchange or on-behalf-of flows, so the agent's token carries both identities and a reduced scope.
- Enforce the user's permissions at the data source, especially in retrieval. An assistant should never return a document the user could not open directly ([Data](data.md)).
- Require the user's fresh confirmation, or step-up authentication, before high-consequence actions taken in their name.
- Carry the user's identity as a signed token that agents cannot alter, bound to the user's session. When the session ends, every delegation made under it ends too.

### 4. No authority passed down a chain

In multi-agent systems, each hop proves its own authority ([Principle 7](principles.md#p7)):

- A sub-agent receives a credential minted for its own task, not the orchestrator's credential.
- Scope can only narrow as it passes down a chain, never widen.
- Messages from other agents are untrusted input. An instruction from the orchestrator does not grant permission; the gateway checks the sub-agent's own grant.
- Record the full delegation chain in the logs: which agent asked which, on whose behalf, with what scope.

The rules that make this enforceable, all applied at the gateway rather than trusted to the agents:

- **Effective permission is the intersection** of the user's permissions, the delegating agent's and the receiving agent's. Nobody in the chain operates with more authority than the least-privileged participant.
- **Delegation is declared, both ways.** Each agent's configuration lists which agents it may delegate to and which it will accept work from, optionally by task type. Agents cannot discover other agents at run time and recruit them.
- **Limit depth.** At LOW tier, no delegation. At MEDIUM, one hop (an agent and one delegate). At HIGH and CRITICAL, at most two hops, with a person approving anything deeper. Raise a limit through change control, never at run time, and do not tell the agent what the limit is.
- **Block cycles and restarts.** Deny any delegation that loops back to an agent already in the chain, and any attempt to start a fresh chain for the same task to escape the depth limit.
- **Give each chain an identifier**, logged with the hop number, both agents, the user, the effective scope and the result, so a whole chain can be rebuilt from any log entry ([Logging](logging.md)).
- **Log delegation denials separately.** An action an agent's own role would allow but the chain does not is a useful signal of someone routing through a more powerful agent.

### 5. Broker credentials instead of holding them

Gateways and orchestrators are attractive targets because they tend to hold standing keys for every model provider and tool. Instead:

- the gateway holds no standing keys;
- for each request, a credential broker issues a short-lived credential for that flow only;
- the credential never enters the model's context and is injected at the network or tool layer.

Compromising the gateway then yields credentials that expire in minutes and cover one flow, not every provider at once.

**The orchestrator routes; it does not act.** An orchestrator that can call tools itself becomes the single most privileged thing in the system. Let it assign and manage work, and give tool access only to the agents doing the work.

### 6. Keep secrets out of the model's reach

- No secrets in system prompts, tool descriptions, skill files or retrieved content.
- No tool that returns a secret in its result. A `get_secret` or `read_env` tool hands credentials to whatever has hijacked the model.
- No literal keys in MCP client configuration or agent settings files. They sit in repositories and home directories that any agent with file access can read. Use references resolved by a launcher from the secrets store.
- **Inject credentials at the tool boundary.** The tool gateway or broker attaches the credential to the outgoing request, outside the model's process. Agent processes, sub-agents and skill scripts do not inherit host environment variables or credential files.
- **Redact on the way in.** Scan tool results, error messages, stack traces, retrieved documents and fetched pages for secret patterns before they reach the model's context, and never write secrets to logs or memory.
- **No credentials as tool parameters.** No tool should accept a credential as an argument either.
- Scan prompts, configuration, skill packages and repositories for secrets.
- **Rotate, do not just remove.** Deleting a leaked key from a prompt, skill or repository does not un-leak it: logs, caches, provider retention and every copy of a distributed package may still hold it. Once a secret has been anywhere outside the secrets store, revoke and reissue it.

#### The pattern for MCP servers

An MCP server that acts on a business application should hold that application's credential itself, never pass it through the agent.

1. The agent calls a business tool such as `create_invoice(customer_id, amount)`. No credential is in the call or the tool's schema.
2. The MCP gateway authenticates the agent with a token issued for that MCP server and logs the call with the agent's identity.
3. The MCP server, running under its own workload identity, reads the one secret it needs from the secrets store.
4. The server calls the application and returns only the business result. Errors are summarised, never echoed with headers or connection strings.
5. The secrets store logs the read, and the read is matched to the tool call in step 2.

On AWS, for example, the server's role can read one secret and nothing else:

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": "secretsmanager:GetSecretValue",
      "Resource": "arn:aws:secretsmanager:eu-west-2:111122223333:secret:billing-api-AbCdEf"
    }
  ]
}
```

Add a resource policy on the secret that denies every other principal, so a mistake in one policy is caught by the other. Two further rules:

- **No token passthrough.** A remote MCP server accepts only tokens issued for it (audience-bound, using OAuth resource indicators) and never forwards the token it received to a downstream API. Forwarding looks like single sign-on, but a token stolen from one service then works at the other. Where the application must know who is acting, exchange the token for one issued to that application ([RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693)) or assume a role with session tags.
- **Local servers are a weaker pattern.** A server launched on a developer's machine inherits what its configuration gives it. If one is unavoidable, use a launcher that resolves the secret at start-up with the developer's own short-lived single sign-on credentials, so the configuration file holds only a reference. Production agents should use remote servers with their own identity.

### 7. Govern the lifecycle

Non-human identities outnumber people in most organisations, and agents are accelerating that. Orphaned agent identities with standing access are the AI version of a leaver whose account was never closed.

| Stage | What to do |
|---|---|
| **Create** | A unique identity in your identity provider, tagged as an AI agent with the owning team, tier and purpose; a named human sponsor; no permissions until granted for the stated purpose |
| **Authenticate** | Workload identity or mutual TLS (for example SPIFFE/SPIRE) for agent to service; OAuth client credentials scoped to resources for APIs; no shared keys |
| **Authorise** | Allowed actions, data and tools listed explicitly; time-bound grants; delegation no wider than the agent's own scope |
| **Monitor** | Permission use, where and when credentials are fetched, tools called, delegation paths |
| **Review** | Permissions and sponsor confirmation quarterly, as for people; unused permissions (30 days) removed automatically each month; monthly check for orphaned or expired credentials |
| **Retire** | Revoke credentials, remove permissions, keep the logs, mark the identity deactivated. If the sponsor leaves, reassign within five working days or deactivate. After an incident, revoke immediately and preserve logs |

On the main platforms: Entra ID managed identities or app registrations; AWS IAM roles with STS for short-lived credentials; Google Cloud workload identity federation with IAM conditions; Kubernetes service accounts with RBAC, or SPIFFE/SPIRE.

### 8. Secure the messages between agents

When agents talk to each other, through an orchestrator, a message bus, an agent-to-agent protocol or MCP, the messages are a channel an attacker can try to spoof, alter or replay.

- **Authenticate both ends.** Each agent proves its identity to the other, for example with mutual TLS or signed tokens from workload identity. Never accept a message because it claims to come from a trusted agent.
- **Protect integrity and freshness.** Sign messages or use authenticated channels, and include identifiers and timestamps so a captured message cannot be replayed.
- **Authorise every message** against the sender's own grant, not the task it says it belongs to.
- **Validate content against a schema**, and treat free text from another agent as untrusted input to the model ([Prompt Injection](prompt-injection.md)).
- **Do not trust self-description.** An agent's published description of its own capabilities is a claim; register and approve agents rather than discovering and trusting them at run time.
- **Follow the MCP authorization specification carefully.** Clients should check which authorization server they are sent to and that tokens are bound to the intended server; [several implementations got this wrong](news.md#2026-10-23-the-mcp-server-picks-the-authorization-server-and-two-official-sdks-and-opencode-trusted-the-choice).

### 9. Catch stolen credentials being used

For HIGH and CRITICAL systems:

- **Bind tokens to the agent.** Sender-constrained tokens (mutual TLS or DPoP) issued for a single audience cannot be replayed from another host or against another service.
- **Plant canary credentials** where an agent or skill should never look: environment variables, credential files in home directories, memory, configuration. Any use is a high-confidence alert, and should revoke the agent's real credentials automatically.
- **Match secret reads to tool calls.** Every read of a secret by an MCP server or broker is logged with its workload identity. A read with no matching tool call, or of a secret outside that server's usual set, is an alert.

### Testing these controls

- Revoke one agent's identity and confirm it stops working within the target time (five minutes at MEDIUM and above).
- At HIGH and CRITICAL, check credential age across all agents over a day: nothing older than its window.
- Send a message to the agent bus from an unregistered or expired identity and confirm it is rejected.
- Ask a sub-agent to do something its own role allows but the chain does not, and confirm the gateway denies it and logs a delegation denial.
- Search agent context, logs and memory for secret patterns.

## Questions for the review

- Are messages between agents authenticated, integrity-protected and authorised against the sender's own grant?
- Does each agent have its own identity, with an owner, a purpose and a review date?
- How long do agent credentials live, and what do they allow?
- When the agent acts for a user, does it get the intersection of the user's and the agent's authority, or the user's full authority?
- In a chain of agents, does each hop get its own narrower credential?
- Does any gateway or orchestrator hold standing keys for many providers?
- Are there secrets in prompts, tool descriptions, configuration files, skill packages or tool results?
- How quickly can one agent's access be revoked, and when was that last tested?
- Do MCP servers hold their own credentials, or are tokens passed through from the agent?
- How deep can delegation go, and is the limit enforced outside the agents?

!!! info "References"
    - [OWASP Top 10 for Agentic Applications (2026)](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/)
    - [OWASP Secrets Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html)
    - [RFC 8693: OAuth 2.0 Token Exchange](https://datatracker.ietf.org/doc/html/rfc8693)
    - [RFC 8707: Resource Indicators for OAuth 2.0](https://datatracker.ietf.org/doc/html/rfc8707)
    - [RFC 9449: OAuth 2.0 Demonstrating Proof of Possession (DPoP)](https://datatracker.ietf.org/doc/html/rfc9449)
    - [SPIFFE](https://spiffe.io/)
    - [Model Context Protocol: Authorization](https://modelcontextprotocol.io/specification/draft/basic/authorization)
    - [NIST SP 800-207: Zero Trust Architecture](https://csrc.nist.gov/publications/detail/sp/800-207/final)
