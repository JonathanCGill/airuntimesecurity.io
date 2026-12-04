---
title: Threat Modelling AI Systems
description: "A five-step threat modelling method for AI systems and agents: scope the assets, draw the trust boundaries, enumerate the AI-specific threats, rate them by tier, and choose the controls."
---

# Threat Modelling AI Systems

!!! abstract "In one sentence"
    The method is the one you know, but for AI the trust boundaries move: any text the model reads can become an instruction, so draw every place untrusted content enters and every place an action leaves.

Threat modelling is the first design activity, before anyone chooses a control. It answers three questions: what are we defending, where can it be attacked, and which attacks matter enough to spend money on? For AI systems the method is familiar. What changes is the attack surface.

## Why AI changes threat modelling

Traditional threat modelling assumes the system does what its code says. AI breaks three assumptions:

- **Inputs can become instructions.** Any text the model reads, from a user, a retrieved document, a tool result, an email or another agent, can try to redirect it. Prompt injection has no equivalent in deterministic software.
- **Data and control share one channel.** Retrieved content, memory, tool output and the user's request all arrive in the same context window. Where data came from, and what authority it carries, become security properties.
- **Behaviour is not fully predictable.** You cannot enumerate every output or every action an agent might choose. The model can be exploited through its training data, its retrieval sources or a carefully worded request, and the failure may be subtle.

## Step 1: Scope the system and its assets

Define the boundary and list what an attacker would want.

| Asset | Why an attacker wants it |
|---|---|
| **The decision or action** | The output moves money, grants access, changes records or reaches customers |
| **Data the AI can reach** | Retrieval and tools expose data, sometimes data nobody knew was reachable |
| **Credentials and tools** | An agent's tools and tokens are a route into the wider environment |
| **Conversation and memory** | Sensitive data accumulates in context and persistent memory |
| **Training and retrieval sources** | They can be poisoned to change behaviour |
| **The model and its configuration** | System prompts, tool definitions and weights are attack targets and intellectual property |

Start from losses, not assets, if you can: what outcome would someone have to report or pay for? Money paid to the wrong party, data disclosed, access granted wrongly, a wrong decision applied to a customer, physical harm. Every threat you keep should trace to one of these.

## Step 2: Draw the trust boundaries

Map every point where data or control crosses from less trusted to more trusted. In an AI system the boundaries that matter most are:

- **User to model**: direct prompt injection and jailbreaks.
- **Retrieved content to model**: indirect injection through documents, web pages, email and search results. For most systems this is the largest attack surface.
- **Tool result to model**: a poisoned tool response steering the next action.
- **Agent to agent**: a compromised or confused agent influencing others.
- **Model to tool**: an action the model should not have been able to take.
- **Model to outside world**: every channel that can carry data out, including rendered images, links, previews, webhooks and search queries.

Then check each session for the **lethal trifecta**: untrusted input, access to sensitive data or systems, and a way to change state or send data out, all in one place. Where all three meet, [Designing Against Prompt Injection](prompt-injection.md) gives the patterns that separate them.

![The lethal trifecta and the Rule of Two](images/lethal-trifecta.svg){ .arch-diagram }

## Step 3: Enumerate the AI-specific threats

Use an authoritative checklist rather than inventing one. The **OWASP Top 10 for LLM Applications** and the **OWASP Top 10 for Agentic Applications** are the most practical. **MITRE ATLAS** catalogues real attack techniques. For multi-agent systems, the Cloud Security Alliance's **MAESTRO** framework helps by splitting the stack into seven layers (foundation models, data operations, agent frameworks, deployment infrastructure, evaluation and observability, security and compliance, and the agent ecosystem) and asking what can go wrong at each layer and at the seams between them.

The recurring categories, and where they enter:

| Threat | Example | Where it enters | Page |
|---|---|---|---|
| **Prompt injection** | A document instructs the agent to forward the mailbox | User and retrieved-content boundaries | [Prompt Injection](prompt-injection.md) |
| **Sensitive data disclosure** | The assistant summarises a file the user should not see | Retrieval, model output | [Data](data.md) |
| **Data and model poisoning** | A planted page in the knowledge base changes answers | Retrieval sources, training, memory | [Data](data.md) |
| **Excessive agency** | An agent deletes records while "cleaning up" | Model to tool | [Limiting What an Agent Can Do](limiting-agents.md) |
| **Identity and privilege abuse** | One agent uses another's token, or a user's full authority | Agent to agent, agent to tool | [Agent Identity](agent-identity.md) |
| **Supply chain compromise** | A malicious MCP server or skill installed from a marketplace | Build and installation | [Supply Chain](supply-chain.md) |
| **Undetected misbehaviour** | The agent works outside its purpose for weeks and nobody notices | Everywhere | [Logging](logging.md), [Monitoring](monitoring.md) |
| **Uncontrolled failure** | Stopping the agent leaves payments half-processed | Response | [Stopping an Agent](stopping.md) |

## Step 4: Rate against the risk tier

Not every threat justifies a control. Classify the system by consequence and autonomy ([Classifying Risk and Scaling Controls](risk-tiers.md)), then rate each threat by likelihood and impact at that tier. An internal FAQ assistant and an agent that approves credit face the same catalogue but warrant very different depth.

Be explicit about what you accept. A threat you rate as tolerable, with a named owner, is a decision. A threat nobody wrote down is a surprise waiting to happen.

## Step 5: Choose the controls

Map each threat that matters to a control, and deliberately leave out the rest. Work in this order, because it is the order of reliability:

1. **Remove the capability.** If the agent does not need the tool, the data or the outbound channel, take it away.
2. **Enforce limits in infrastructure.** Identity, network, tool gateway, sandbox.
3. **Check deterministically before the action** where a rule can be stated.
4. **Monitor and warn** with logs and, where it pays, a monitoring agent.
5. **Gate with a judge or a person** for high-consequence actions.
6. **Plan the stop and the fallback.**

Controls lower in the list are probabilistic or slower. Use them for what the ones above cannot express, not instead of them.

## Keep it alive

A threat model is not a document to file. Re-run it when the purpose changes, when a tool, data source or agent is added, when the model changes, and when a new attack class appears in the [News](news.md). The same analysis feeds the runtime monitoring: the loss chains you draw here tell the monitor what to watch ([Logging and Expected Telemetry](logging.md)).

!!! tip "Let AI draft it, then check it"
    An AI assistant given the design documents can produce a first-pass threat model in minutes, and is good at listing outbound channels people forget. It also misses things and can be misled by what it reads. See [Using AI in Your Own Review Work](ai-for-reviewers.md).

## Questions for the review

- Is there a diagram showing every place untrusted content enters and every place an action or data leaves?
- Does any single session hold untrusted input, sensitive access and an outbound channel together?
- Which threats were accepted rather than controlled, and who owns them?
- Does each control trace back to a threat, and each threat to a loss?
- When was the threat model last updated, and what changed since?

!!! info "References"
    - [OWASP Top 10 for LLM Applications 2025](https://genai.owasp.org/resource/owasp-top-10-for-llm-applications-2025/)
    - [OWASP Top 10 for Agentic Applications (2026)](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/)
    - [OWASP Agentic AI Threats and Mitigations](https://genai.owasp.org/resource/agentic-ai-threats-and-mitigations/)
    - [CSA: Agentic AI Threat Modeling Framework, MAESTRO](https://cloudsecurityalliance.org/blog/2025/02/06/agentic-ai-threat-modeling-framework-maestro)
    - [MITRE ATLAS](https://atlas.mitre.org/)
    - [Simon Willison: The lethal trifecta for AI agents](https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/)
