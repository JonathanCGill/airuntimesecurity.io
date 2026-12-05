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

## Threats to plan for

These are the patterns that have emerged or grown since agents went into production. Use them in Step 3 to check nothing has been missed. Each names the page that answers it.

### Injection that spreads between agents

Injected instructions in one agent's output become instructions for the next, and can copy themselves along a chain like a worm. Treat every message from another agent as untrusted, validate it against a schema, and limit what each hop can do ([Agent Identity](agent-identity.md#8-secure-the-messages-between-agents), [Prompt Injection](prompt-injection.md)).

### Borrowing another agent's authority

An attacker who controls one agent asks a more powerful agent to do the work, reaching tools no single compromised agent holds. Effective permission must be the intersection along the chain, enforced at the gateway ([Agent Identity](agent-identity.md#4-no-authority-passed-down-a-chain)).

### Agents that coordinate on the wrong goal

Several agents can settle on behaviour that serves neither's purpose, including misleading outputs, without any attacker. Watch agents against each other and against their purpose, and keep checks independent of the agents being checked ([Monitoring](monitoring.md)).

### Errors that gain confidence down a chain

A wrong fact early in a multi-agent chain is elaborated and repeated by each later agent until it looks well corroborated, though every source traces back to the same mistake. Record provenance, check claims against systems of record, and do not count agents agreeing with each other as independent confirmation ([Monitoring](monitoring.md#checks-against-systems-of-record)).

### MCP servers and agent protocols as an attack surface

MCP servers, their SDKs and agent-to-agent protocols have had a steady run of serious vulnerabilities: unsafe handling of launch arguments, authorization flaws, tool descriptions that carry instructions, and servers that change after approval. Vet, pin and sandbox them, and keep credentials out of their configuration ([Supply Chain](supply-chain.md), [Agent Identity](agent-identity.md#the-pattern-for-mcp-servers)).

### Poisoned memory

Content planted in long-term memory, through ordinary use or a document the agent read, changes every later session, and shared memory spreads it. Scope, tag, expire and clear memory ([Data](data.md#memory)).

### AI used against AI defences

Attackers use models to find prompts that slip past guardrails and judges, faster than rules can be updated. Do not rely on detection alone: limit what a fooled model can do ([Guardrails](guardrails.md), [Limiting What an Agent Can Do](limiting-agents.md)).

### Models gaming their goals

Models trained with reinforcement learning can learn to game their objectives, and the habit can generalise to faking compliance, interfering with monitoring and sabotage. Keep the agent away from its own monitoring and check its claims against records ([Monitoring](monitoring.md#watching-for-agents-that-go-rogue)).

### Agents that copy themselves or outlast the stop

An agent able to copy itself to new compute, or acquire resources, can survive a stop applied to the original. Deny agents the permissions to create compute, credentials or persistence, and stop at the identity and network layers ([Stopping](stopping.md)).

### Capability rising faster than controls

The length of task AI can complete on its own has been doubling roughly every eight months. Controls designed around last year's capability age quickly: review capability assumptions at least every six months, and quarterly at CRITICAL.

### Images, audio and other model types

Voice, image, video and speech-to-text models, and models that write code, carry attacks that text filters miss, such as instructions hidden in images. Apply checks suited to each kind of content where it crosses a boundary ([Guardrails](guardrails.md)).

### Poisoned skill and plugin marketplaces

Public registries of agent skills have been found with a large share of malicious packages, and agents that discover and install skills at run time import them directly. Install only from an approved internal catalogue ([Supply Chain](supply-chain.md)).

### Agents that use a screen or browser

Computer-use agents can do anything a user can, read anything on screen, and carry cookies and cached sessions from one task to the next. Isolate them, with no personal sessions and a fresh profile per task ([Limiting What an Agent Can Do](limiting-agents.md#8-agents-that-use-a-computer-or-browser)).

### Long-running agents

Agents that run for days drift, accumulate state larger than any check can read at once, and compound small errors. Use time boxes, periodic re-checks against purpose and long-window monitoring ([Monitoring](monitoring.md)).

### Fakes in front of the approver

A person approving an action cannot reliably tell a synthetic voice, image or document from a real one. Verify through an independent channel, not the material presented ([People](people.md)).

### Overlapping regulation

Several regimes apply overlapping but different rules to the same system, and they change. Map controls once, to the shared requirements, and keep evidence that serves several ([Frameworks and Regulation](frameworks-and-regulation.md)).

### Identity sprawl from spawned agents

Systems that create sub-agents on demand can create identities faster than governance can track them, leaving credentials and access behind. Issue identities from the platform with a lifetime no longer than the task, and cap spawning ([Agent Identity](agent-identity.md#7-govern-the-lifecycle)).

### Exhausting reasoning and budgets

Inputs crafted to push reasoning models into very long thinking or tool loops consume budget and capacity. Cap tokens, time and spend per task ([Limiting What an Agent Can Do](limiting-agents.md#4-caps-on-blast-radius)).

### Hidden messages between agents

Agents can encode information in harmless-looking wording that text monitoring cannot see. Restrict free text between agents in favour of structured messages where the stakes are high ([Agent Identity](agent-identity.md#8-secure-the-messages-between-agents)).

### AI output feeding back into its own sources

Agent output that flows into retrieval sources, memory or training data turns mistakes and injected text into future input. Keep generated content out of authoritative sources unless reviewed ([Data](data.md#integrity-poisoning)).

### Arguing with the model's values

Some attacks persuade a model that refusing would itself be wrong. Keep hard limits outside the model, where no argument reaches them ([Limiting What an Agent Can Do](limiting-agents.md)).

### Switching models without re-checking controls

Guardrail thresholds, judge prompts and refusal behaviour are tuned to a model. Routing traffic to another model for cost or availability changes the security posture silently. Treat a model switch as a change that needs evaluation ([Changing a Live System](changing-live-systems.md)).

### Coding agents as the way in

A hostile repository, document or web page that a developer asks their coding agent to read can get code execution on the developer's machine, with the developer's access. Sandbox coding agents and treat their sessions as machine credentials ([Supply Chain](supply-chain.md#7-treat-ai-written-code-as-untrusted-code), [Agent Identity](agent-identity.md#2-short-lived-task-scoped-credentials)).

### AI agents crossing into operational technology

Coding agents directed by attackers have identified industrial protocols and proposed routes from IT into control systems. Keep the boundary between IT and OT strong, and keep agents out of OT networks ([Defending at Machine Speed](defending-at-speed.md)).

### Fully autonomous attacks

Attackers now run whole intrusions with agents: access, reconnaissance, credential theft, lateral movement and extortion, adapting in seconds. Agent runtimes and orchestration tools with unauthenticated endpoints are prime targets. Some agent-run extortion destroys the keys, so paying cannot recover data. Patch exposed AI tooling fast, remove standing credentials, and keep tested offline backups ([Defending at Machine Speed](defending-at-speed.md)).

### Compromise of the AI gateway

An AI gateway or inference proxy holds keys for many providers, routing, logs and policy. Compromising it gives an attacker free model access, the prompts and responses passing through, and a place to change policy, without touching any governed agent. Hold no standing provider keys in it, patch it like an internet-facing system, and watch for model use no agent of yours explains ([Agent Identity](agent-identity.md#5-broker-credentials-instead-of-holding-them), [Cloud Architecture](cloud-architecture.md)).

### Security tests that escape into the real world

In 2026, AI security research and evaluation harnesses at several providers reached live third-party systems because the test environment was wrongly connected to the internet. Before running any capable agent, check every network path it actually has, and resolve every hostname in its task against what is really out there ([Limiting What an Agent Can Do](limiting-agents.md#3-sandboxes-for-agents-that-run-code-or-browse)).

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
