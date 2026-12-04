---
title: Assessing an AI Design End to End
description: "A complete security assessment of a design that includes AI, wherever the model is hosted: frame the use case, map the nine points where AI meets your systems, check prevent, detect and respond at each, assess the foundations, rate the findings and write the report."
search:
  boost: 3
---

# Assessing an AI Design End to End

!!! abstract "In one sentence"
    Frame the use case and hosting, map the nine points where the AI meets users, content, models, data, tools, other agents, the outside world, its builders and its monitoring, check prevent, detect and respond at each one, then check the foundations everything rests on, and land the call with findings someone can act on.

This is the page for when a design is on your desk and you need a complete assessment, not a quick view: the AI, how it integrates with your systems, and whether the whole solution can prevent, detect and respond. It works the same whether the model runs in your cloud, in a provider's cloud or SaaS product, or on a local server; where hosting changes the answer, it says so. If you only have half an hour, start with [The 30-Minute Review](review.md) and come back here for HIGH and CRITICAL systems.

The assessment has five stages:

1. **Frame**: purpose, tier, hosting and scope.
2. **Map**: the integration points, on a diagram with trust boundaries.
3. **Assess each integration point**: prevent, detect, respond.
4. **Assess the foundations**: the traditional controls everything rests on.
5. **Rate and decide**: findings, conditions and the call.

## Stage 1: Frame

Agree these before looking at any control. Most disagreements later in an assessment are really about one of them.

| Question | Why it matters | Page |
|---|---|---|
| What is the system for, in one sentence, and what must it never do? | Every permission must trace back to it | [Limiting Agents](limiting-agents.md) |
| Who uses it, and who is affected by it? | Sets exposure and transparency duties | [People](people.md) |
| What is the worst realistic consequence, and how freely does it act? | Sets the tier and the depth of everything else | [Risk Tiers](risk-tiers.md) |
| Where is each component hosted: your cloud, a provider's cloud or SaaS, a local server? | Decides who can implement each control | [Deployment Models](deployment-models.md) |
| What data does it touch, at what classification? | Sets data controls and privacy duties | [Data](data.md) |
| Which laws, sector rules and internal standards apply? | Some controls are mandatory, not optional | [Frameworks and Regulation](frameworks-and-regulation.md) |
| Who owns it, and who can stop it? | Without an owner, nothing else gets fixed | [Stopping](stopping.md) |

### What hosting changes

| Area | Your cloud (managed platform) | Someone else's cloud or SaaS | Local server |
|---|---|---|---|
| **Network path** | Private endpoints, your egress rules | Over the internet or a vendor link; check encryption and allow-listing | Inside your network; check segmentation and who can reach it |
| **Identity to the model** | Workload identity, IAM policies you write | API keys or OAuth issued by the vendor; you protect and rotate them | Your own authentication, often missing by default |
| **Logs of prompts and actions** | You switch them on and keep them | What the vendor gives you, often partial; contract for more | Everything, if you build it |
| **Patching the AI stack** | Provider patches the service; you patch your application | Vendor patches; you track their advisories | You patch the serving software, drivers and models |
| **Model behaviour and safety** | Provider's model, your guardrails | Vendor's model and guardrails, little visibility | Open-weight model, no provider safety layer, your guardrails |
| **Evidence** | Your own configuration and tests | Certifications, documentation, contract terms, your tests where allowed | Your own configuration and tests |
| **Stopping it** | Gateway, IAM or flag you control | Disable the feature or integration; revoke the key | Shut the service or network path |
| **Physical and host security** | Provider | Vendor | You: the server, GPUs, disks holding weights and data |

## Stage 2: Map the integration points

Get a diagram of the solution with trust boundaries: users, the AI application or agent, the model, data stores, tools and business systems, other agents, external services, and the people and pipelines that change it. If none exists, draw it with the team. Then number every point where data or control crosses a boundary. Almost every AI design has the same nine.

![The nine integration points of an AI design](images/ai-integration-points.svg){ .arch-diagram }

| # | Integration point | The question |
|---|---|---|
| **1** | Users and channels into the AI | Who can use it, and can they make it do what they could not do directly? |
| **2** | Untrusted content into the AI | What happens when it reads something written by an attacker? |
| **3** | The AI to the model | Is the model call controlled, private and logged, wherever the model runs? |
| **4** | The AI to data and retrieval | Can it reach or reveal data the user should not see, and can its sources be poisoned? |
| **5** | The AI to tools and business systems | What can it change, with whose authority, and what stops a harmful action? |
| **6** | The AI to other agents | Can a message be spoofed, and does authority leak down the chain? |
| **7** | The AI to the outside world | How could data leave, or a message go out in the organisation's name? |
| **8** | Builders and admins into the AI | Who can change its prompts, tools, models and configuration, and is that controlled? |
| **9** | The AI to monitoring and its owner | Will anyone see it misbehave, and can they stop it? |

Some designs add more, such as fine-tuning pipelines or a second model used as a judge. Number them too.

## Stage 3: Assess each integration point

For each point on the diagram, check the three questions: what **prevents** harm, what would **detect** it if prevention failed, and how would the team **respond**. A point with prevention but no detection fails silently. A point with detection but no response raises alerts nobody can act on.

### 1. Users and channels into the AI

| | What to check |
|---|---|
| **Prevent** | Single sign-on and multi-factor authentication for staff; strong authentication for customers; the AI acts with the user's permissions, never more ([Agent Identity](agent-identity.md)); rate and size limits; input guardrails tuned to the domain ([Guardrails](guardrails.md)); sessions isolated from each other |
| **Detect** | Every request logged against a user and session; probing and abuse patterns (many similar attempts, repeated guardrail hits) raise alerts |
| **Respond** | Block a user or session; disable a channel; switch to a human service; tell affected users |

### 2. Untrusted content into the AI

| | What to check |
|---|---|
| **Prevent** | Every source of content classed as trusted or untrusted, including tool results, retrieved documents and memory; no session holds untrusted input, sensitive access and external actions together without approval ([Prompt Injection](prompt-injection.md)); an isolation pattern where untrusted content meets sensitive data at HIGH and above; files scanned and sanitised |
| **Detect** | Injection detection on content as well as user input; actions taken shortly after reading untrusted content are watched closely ([Monitoring](monitoring.md)) |
| **Respond** | Purge the content from indexes, memory and caches; block the source; review what the AI did after reading it |

### 3. The AI to the model

| | What to check |
|---|---|
| **Prevent** | Calls go through an AI gateway; only approved, pinned models ([Cloud Architecture](cloud-architecture.md)); the application holds no provider keys (workload identity or brokered short-lived credentials); private endpoints or encrypted, allow-listed connections; sensitive fields masked before external providers; no secrets in prompts; model output treated as untrusted downstream ([Guardrails](guardrails.md#treat-model-output-as-untrusted-input-downstream)). **Local server:** authentication on the model endpoint, the serving software patched, weights from a verified source in a safe format ([Supply Chain](supply-chain.md)). **Provider or SaaS:** data retention, training use and region acceptable ([Deployment Models](deployment-models.md)) |
| **Detect** | Model invocation logging switched on; token, cost and error anomalies; unannounced model or behaviour changes caught by evaluations |
| **Respond** | Circuit breaker at the gateway; fail over to a qualified alternative model; revoke credentials |

### 4. The AI to data and retrieval

| | What to check |
|---|---|
| **Prevent** | Permissions on connected sources reviewed and overshares fixed first; retrieval enforces the requesting user's permissions at query time; tenants separated by more than a prompt; the model sees only the fields it needs; write access to retrieval sources controlled, content sanitised on ingestion; memory treated as untrusted ([Data](data.md)) |
| **Detect** | Unusual retrieval volumes or access to sensitive classes; edits to frequently retrieved documents; data loss prevention on outputs |
| **Respond** | Remove a source from the index; quarantine poisoned content and rebuild; clear memory; follow data breach procedures where personal data was exposed |

### 5. The AI to tools and business systems

| | What to check |
|---|---|
| **Prevent** | A tool gateway enforces an allow-list per session and validates parameters in code; tools use their own short-lived, scoped credentials; read and write are separated; caps on volume and value; a rule check, and a person or judge above a threshold, before irreversible actions ([Limiting Agents](limiting-agents.md)); output encoded or parameterised before it reaches queries, commands or templates; actions are idempotent or reversible where possible |
| **Detect** | Every tool call and refusal logged with identity and trace; outcomes reconciled against systems of record; behaviour compared with expected behaviour ([Logging](logging.md), [Monitoring](monitoring.md)) |
| **Respond** | Disable a tool at the gateway; revoke the credential; reverse or reconcile transactions; decide per action type what happens to work in flight ([Stopping](stopping.md)) |

### 6. The AI to other agents

| | What to check |
|---|---|
| **Prevent** | Each agent has its own identity; messages are authenticated, integrity-protected and authorised against the sender's grant; authority narrows down the chain; content from other agents treated as untrusted ([Agent Identity](agent-identity.md#8-secure-the-messages-between-agents)) |
| **Detect** | The delegation chain is in the trace; unexpected hops, new agents or widened scope raise alerts |
| **Respond** | Isolate an agent; quarantine its recent outputs downstream; stop the orchestrator handing its work to another agent with the same access |

### 7. The AI to the outside world

| | What to check |
|---|---|
| **Prevent** | Egress limited to named destinations; external images and link previews off where not needed; outbound messages go only to fixed or verified recipients; data loss prevention on tool arguments and messages ([Data](data.md#leakage-what-leaves)); customer-facing content labelled as AI where required ([People](people.md#5-being-open-with-users)) |
| **Detect** | Egress logs and alerts on new destinations; data loss prevention alerts; complaints and feedback monitored |
| **Respond** | Block the destination; cut egress; correct and notify where a message went out wrongly |

### 8. Builders and admins into the AI

| | What to check |
|---|---|
| **Prevent** | Prompts, tool definitions, guardrails and model versions in version control, reviewed, and released through an evaluation gate ([Changing a Live System](changing-live-systems.md)); new tools, skills and MCP servers approved ([Supply Chain](supply-chain.md)); admin access with multi-factor authentication and privileged access controls; the agent cannot edit its own instructions or configuration; AI-written code reviewed and scanned |
| **Detect** | Configuration drift detection; the running system reports what it loaded and is compared with what was approved ([Design Validation](design-validation.md)); admin activity logged |
| **Respond** | Roll back by configuration; revoke admin access; re-run evaluations after an unauthorised change |

### 9. The AI to monitoring and its owner

| | What to check |
|---|---|
| **Prevent** | Logs come from gateways and systems of record, not just the agent; logs are protected at the classification of their content and immutable at HIGH and above; the agent cannot reach its own monitoring ([Monitoring](monitoring.md#watching-for-agents-that-go-rogue)) |
| **Detect** | A monitoring agent or rules compare behaviour with intent and warn; telemetry gaps and monitoring changes raise alerts; AI events reach the security operations centre |
| **Respond** | A named owner and deputy who can stop it; a circuit breaker outside the AI stack, tested; a PACE fallback and safe state; AI incident types in the incident process ([Stopping](stopping.md), [Incident Response](incident-response.md)) |

## Stage 4: Assess the foundations

The AI controls rest on the organisation's ordinary security. Check that the solution actually inherits it, especially where the AI was built quickly or outside the normal path ([Traditional Controls](traditional-controls.md)).

| Foundation | What to check |
|---|---|
| **Identity and privileged access** | Joiner, mover, leaver covers agent identities; admin access to AI platforms is privileged and monitored |
| **Secrets and keys** | Vaulted, rotated, scanned for; no keys in code, configuration or environment files; key management for data at rest |
| **Network and segmentation** | The AI platform in its own zone; no unauthenticated endpoints; egress controlled |
| **Hosts, containers and GPUs** | Hardened images, patched drivers and serving stack; for local servers, physical security and encrypted disks holding weights and data |
| **Vulnerability and patching** | AI frameworks, gateways and MCP servers in scope; exposed, exploited flaws fixed or mitigated in days ([Defending at Machine Speed](defending-at-speed.md)) |
| **Cryptography** | Current TLS everywhere, including to model providers and tools; the system is in the post-quantum inventory |
| **Resilience and continuity** | Backups of indexes, configuration and models; a tested fallback the business can run on; recovery time agreed |
| **Third parties** | Model, platform and tool vendors assessed; contracts cover data use, region, change notice and incident notification |
| **People** | Users trained, approved tools available, payment and account changes verified out of band where the AI touches them ([People](people.md)) |
| **Privacy and compliance** | Impact assessment done where personal data is involved; regulatory duties for the use case identified |
| **Testing** | Red teaming against the integration points before release, and repeated by tier ([Incident Response](incident-response.md)) |

## Stage 5: Rate and decide

### Rate each finding

Rate a gap by what it would let happen, not by how unusual it sounds.

| Rating | Typical finding |
|---|---|
| **Critical** | A path from untrusted input (point 1 or 2) to an irreversible action, sensitive data leaving (point 7) or another customer's data, with no effective prevent control; no way to stop the system |
| **High** | Prevention missing but detection in place; detection or response missing on a HIGH or CRITICAL system; standing broad credentials; unauthenticated model endpoint |
| **Medium** | A control present but not evidenced or tested; logging incomplete; fail posture undefined; supplier evidence missing |
| **Low** | Hygiene and documentation gaps with no direct path to harm |

Raise a rating if the system is customer-facing, handles regulated data, or acts autonomously; lower it if a strong control elsewhere on the same path closes it.

### Write findings people can act on

Each finding should state: the **integration point**, the **gap**, a **scenario** in one or two sentences ("an attacker emails the shared inbox with instructions to forward invoices"), the **fix**, the **owner**, and **when** it must be done. Fixes that remove a path (drop a capability, scope a credential, split a session) beat fixes that try to spot an attack.

### Land the call

Approve, approve with conditions, or reject, as set out in [Landing the call](review.md#landing-the-call). Critical findings are fixed before go-live, without exception.

## Report template

Copy this into your organisation's template or tooling.

```markdown
# AI security assessment: <system name>

**Assessor:** <name>    **Date:** <date>    **Re-assess by:** <date or trigger>

## 1. Frame
- Purpose: <one sentence>; must never: <...>
- Users and affected parties: <...>
- Tier: <LOW | MEDIUM | HIGH | CRITICAL>; autonomy: <assists | approves | within limits | autonomous>
- Hosting: model <your cloud | provider/SaaS | local>; application <...>; data <...>
- Data and classification: <...>
- Applicable regulation and standards: <...>
- Owner: <name>; who can stop it: <name, how>

## 2. Integration points
<diagram reference; list of numbered points, including any beyond the standard nine>

## 3. Assessment by integration point
| # | Point | Prevent | Detect | Respond | Findings |
|---|-------|---------|--------|---------|----------|
| 1 | Users and channels | | | | |
| 2 | Untrusted content | | | | |
| 3 | Model | | | | |
| 4 | Data and retrieval | | | | |
| 5 | Tools and business systems | | | | |
| 6 | Other agents | | | | |
| 7 | Outside world | | | | |
| 8 | Builders and admins | | | | |
| 9 | Monitoring and owner | | | | |

## 4. Foundations
<one line per foundation: met | gap (finding ref) | not applicable>

## 5. Findings
| Ref | Point | Rating | Gap | Scenario | Fix | Owner | Due |
|-----|-------|--------|-----|----------|-----|-------|-----|

## 6. Decision
<Approve | Approve with conditions | Reject>, with the reason in plain language.
Conditions: <ref, owner, date, how verified>
Residual risks accepted: <risk, accepted by, until>
```

## Using AI to speed this up

An AI assistant can read the design pack and draft stages 1 and 2: the purpose, the hosting, the numbered integration points and the questions the pack does not answer. It can then draft the prevent, detect and respond rows for each point from the pack, marking what it inferred. You check, decide and sign. See [Using AI as a Security Reviewer](ai-for-reviewers.md) for prompts and for keeping your own judgement, and [The Architect's Checklist](checklist.md) for the full list of best-practice items behind this page.

!!! info "References"
    - [OWASP Top 10 for LLM Applications 2025](https://genai.owasp.org/resource/owasp-top-10-for-llm-applications-2025/)
    - [OWASP Top 10 for Agentic Applications (2026)](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/)
    - [UK Code of Practice for the Cyber Security of AI](https://www.gov.uk/government/publications/ai-cyber-security-code-of-practice)
    - [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework)
    - [NIST Cybersecurity Framework 2.0](https://www.nist.gov/cyberframework)
    - [MITRE ATLAS](https://atlas.mitre.org/)
