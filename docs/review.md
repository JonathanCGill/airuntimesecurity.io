---
title: Reviewing an AI System Under Time Pressure
description: "A time-boxed security review for AI systems and agents: what to ask for before you start, the questions for the first 30 minutes, the red flags that stop a design, and how to land the call."
search:
  boost: 3
---

# Reviewing an AI System Under Time Pressure

!!! abstract "In one sentence"
    In 30 minutes you can find out what the system can reach, what happens when it reads something hostile, whether anyone will see it misbehave, and who can stop it, and that is enough to make a defensible call.

You will rarely get the time a full assessment needs. A delivery team wants an answer this week, the design is half written, and the system will run faster than any person can watch. This page is the review you can do anyway. It will not find everything. It is designed to find the things that turn into incidents, and to give you a clear decision with conditions that can be checked.

Each question links to the page that explains what good looks like.

## Before the meeting: ask for seven things

Ask for these in advance. If the team cannot produce one, that is a finding in itself.

| Ask for | Why it matters | If it is missing |
|---|---|---|
| **A purpose statement**: what the system is for, who uses it, what it must never do | Every permission and tool should trace back to it ([Principle 8](principles.md#p8)) | Nobody can say what is out of scope, so nothing is |
| **A diagram with trust boundaries**: users, models, data stores, tools, other agents, external services | Shows where untrusted text enters and where actions leave | Ask the team to draw it in the meeting. It takes ten minutes and usually finds the first problem |
| **The data the AI can reach**: sources, classification, how permissions are enforced at retrieval | AI surfaces data nobody knew was exposed ([Principle 3](principles.md#p3)) | Assume it can reach everything its service account can |
| **The tools and permissions**: each tool, what it can change, which identity it runs as | Defines the worst case | Assume the worst case is everything the credential allows |
| **The logging design**: what is recorded, where, for how long, who reads it | Decides whether misbehaviour will ever be noticed | Assume it will not be |
| **The stop and fallback plan**: who can stop it, how, and what state it leaves behind | Decides how bad a bad day gets | A condition of approval, without exception |
| **The risk classification** and the reasoning behind it | Sets how deep the rest of the review goes | Classify it yourself in the first five minutes |

## The 30-minute review

Work through the six blocks in order. The times are a guide. If a block turns up a red flag, stop and spend the remaining time there.

### 1. Purpose and consequence (5 minutes)

- What is this system for, in one sentence? Why does it need AI rather than rules or search? ([Principle 1](principles.md#p1))
- What is the worst thing it could do if it were confidently wrong, or fully controlled by an attacker? Who would have to report or pay for that?
- How much can it do without a person approving each action? Read only, draft for a person, act with approval, or act alone?
- Which risk tier does that put it in? ([Classifying Risk and Scaling Controls](risk-tiers.md))

The answers set the depth for everything that follows. A LOW-tier system that only drafts text for a person needs a lighter review than a HIGH-tier agent that changes records.

### 2. What it can reach (8 minutes)

- Which identity does each agent run as? Is it its own, or shared with other agents, the orchestrator or a user? ([Agent Identity and Delegation](agent-identity.md))
- Are credentials short-lived and scoped to the task, or long-lived keys in configuration?
- List the tools. For each, what can it change, and is that limited by the tool gateway or only by the prompt? ([Limiting What an Agent Can Do](limiting-agents.md))
- What data can it read? Has anyone checked the permissions on those sources recently? Does retrieval enforce the user's permissions or the service account's? ([Data](data.md))
- Where can it send data? Email, web requests, rendered images and links, webhooks, tickets, code pushes?

### 3. What happens when it reads something hostile (5 minutes)

- Where does untrusted content enter: user input, documents, web pages, email, tool results, other agents, memory?
- In any one session, does the system hold all three of: untrusted input, access to sensitive data or systems, and a way to change state or send data out? ([Designing Against Prompt Injection](prompt-injection.md))
- If it does, what removes one of the three, or what human approval sits in front of the action?
- Is that enforced by infrastructure, or by an instruction in the prompt?

### 4. Whether anyone will see it misbehave (5 minutes)

- Are model calls, tool calls, data access and decisions logged, from platform sources the agent cannot edit? ([Logging and Expected Telemetry](logging.md))
- Has anyone written down what normal looks like: expected tools, volumes, destinations, sequences?
- Who or what reads the logs, and how quickly? Is there a monitoring agent, a SOC rule, or nobody? ([Monitoring Agents and Judges](monitoring.md))
- Do the AI-specific alerts reach the people who run incident response?

### 5. Who can stop it (4 minutes)

- Who has the authority to stop the system, and can they do it without the AI stack's cooperation? ([Stopping an Agent](stopping.md))
- What state does stopping leave the business process in? Half-completed transactions, orphaned approvals, customers waiting?
- What is the fallback: a simpler model, a human queue, a static page, nothing?
- Has the stop been tested?

### 6. What it is built from (3 minutes)

- Is there a list of models, tools, plugins, skills and MCP servers, with versions pinned? ([Supply Chain](supply-chain.md))
- Who approves a new tool or skill, and is the definition checked when it loads?
- What happens when the model provider changes or retires the model?

## Red flags that stop a design

Any one of these is enough to reject, or to approve only with a condition that removes it before go-live.

- **Shared or inherited credentials** across agents, or an agent running with a user's or administrator's full authority.
- **The lethal trifecta in one session** (untrusted input, sensitive access and an outbound channel) with no human approval and no isolation pattern.
- **Limits that exist only in the prompt**: "the agent is told not to", with nothing in the gateway, identity or network to enforce it.
- **Long-lived secrets** in prompts, configuration files, MCP client settings or code.
- **No logs of tool calls**, or logs that only the agent itself writes.
- **No named person who can stop it**, or a stop that depends on the AI platform working.
- **Retrieval over data nobody has permission-checked**, especially broad sources such as file shares, mail or wikis.
- **Irreversible actions without a check before them** at HIGH or CRITICAL tier: payments, deletions, access grants, external messages sent in the organisation's name.
- **Unpinned models or tools** pulled at run time from a registry or marketplace with no review.
- **An AI judge as the only control** on a high-consequence action, with nothing deterministic behind it.

## Evidence to ask for

Claims are cheap. Ask for evidence proportionate to the tier.

| The team says | Ask for |
|---|---|
| "The agent can only use approved tools" | The gateway configuration, and a log showing a refused call |
| "Each agent has its own identity" | The identity provider entries and the token lifetime |
| "Retrieval respects permissions" | A test where a user without access asks for a restricted document |
| "We log everything" | A sample trace of one task, end to end, from the platform logs |
| "We can switch it off" | The runbook, the name of who runs it, and the date it was last tested |
| "It is resistant to prompt injection" | The red team results, or the design pattern that removes a trifecta leg |
| "The model is pinned" | The deployment manifest with the version |

## Landing the call

Make one of three decisions, write it down, and give a reason a non-specialist can follow.

| Decision | When | What to write |
|---|---|---|
| **Approve** | No red flags; controls match the tier; evidence seen for the important claims | The tier, the residual risks accepted, and who owns them |
| **Approve with conditions** | Red flags that can be removed before go-live or within a short, dated window; or controls that are designed but not yet evidenced | Each condition with an owner, a date, and how it will be verified. Conditions on red flags must be met before go-live, not after |
| **Reject** | A red flag the team cannot remove without redesign; or no answer to "who can stop it" | What would need to change for approval, so the rejection is a route forward rather than a dead end |

Keep the record short: one page, the decision, the conditions, the accepted risks, the owner, and the date it should be reviewed again. Re-review when the purpose, the tools, the data sources or the model change.

!!! tip "Use AI to go faster, not to decide"
    An AI assistant can read the design pack before the meeting, list the trust boundaries and outbound channels, and draft questions. It cannot make the call. See [Using AI in Your Own Review Work](ai-for-reviewers.md).

## If you have more time

The 30-minute review is a floor. For the complete version, use [Assessing an AI Design End to End](assessment.md). For HIGH and CRITICAL systems, follow it with a [threat model](threat-modelling.md), a look at the [expected telemetry](logging.md), a test of the stop, and the [worked examples](worked-examples.md) for systems like the one in front of you.

!!! info "References"
    - [OWASP Top 10 for LLM Applications 2025](https://genai.owasp.org/resource/owasp-top-10-for-llm-applications-2025/)
    - [OWASP Top 10 for Agentic Applications (2026)](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/)
    - [Simon Willison: The lethal trifecta for AI agents](https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/)
    - [Meta AI: Agents Rule of Two](https://ai.meta.com/blog/practical-ai-agent-security/)
    - [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework)
