---
title: Designing Against Prompt Injection
description: "Prompt injection cannot be filtered out, so design limits what it can achieve: the lethal trifecta, the Agents Rule of Two, and isolation patterns such as dual LLM, plan-then-execute and CaMeL."
---

# Designing Against Prompt Injection

!!! abstract "In one sentence"
    Assume any model that reads untrusted content will follow instructions hidden in it, and design the system so that following them cannot reach sensitive data and an outbound channel in the same session.

Prompt injection has no reliable fix at the model level. Guardrails and monitoring catch a lot of it, but they are probabilistic, and an attacker only needs one attempt to get through. The decision that does most to limit the damage is made before any guardrail is configured: **what is the system allowed to do once it has read untrusted text?**

The patterns on this page do not stop a model from being fooled. They make sure that when it is fooled, there is little it can do about it.

## The traditional control

Separating code from data is one of the oldest lessons in security: parameterised queries for SQL injection, output encoding for cross-site scripting, least privilege so a compromised component cannot do much. Each works by making sure that data can never be executed as an instruction.

## What AI changes

A language model has no separation between instructions and data. The system prompt, the user's request, a retrieved document and a tool result all arrive as text in the same context, and the model decides what to treat as an instruction. There is no equivalent of a parameterised query. The defence has to move from the model to the architecture around it.

| Approach | What it relies on | How it fails |
|---|---|---|
| **Input and output guardrails** | Recognising malicious text | New phrasing, encoding, images, or content split across turns |
| **A judge or monitoring model** | A second model spotting the problem | It reads the same injected content and can be fooled too |
| **Architectural isolation** | Data flow and permissions that hold regardless of what the model believes | Mistakes in the design itself, such as an outbound channel nobody mapped |

Architectural controls are also the cheapest to apply early and the most expensive to retrofit. Splitting an agent into a privileged planner and a quarantined reader after launch usually means a rewrite.

## The lethal trifecta

Simon Willison's **lethal trifecta** names the combination that turns prompt injection from a nuisance into a data breach. A system is exposed when it has all three of:

1. **Access to private data**, such as a mailbox, a document store or a customer record.
2. **Exposure to untrusted content**, meaning any text or image an attacker can influence: web pages, inbound email, uploaded files, issue comments, tool output.
3. **A way to communicate externally**, such as sending email, calling an API, posting a comment, or rendering an image whose URL carries data.

With all three present, an instruction planted in the untrusted content can tell the model to read private data and send it out. Remove any one and that path closes.

The third leg is the one teams miss most often. Rendering a Markdown image is an outbound request. So is a link preview, a webhook, a git push or a query to a public search engine. When you map outbound channels, include every way the system can cause a request to leave your boundary. Several of the incidents on the [News](news.md) page, including zero-click data exfiltration from enterprise assistants, used exactly this channel.

![The lethal trifecta and the Rule of Two](images/lethal-trifecta.svg){ .arch-diagram }

## The Agents Rule of Two

Meta's **Agents Rule of Two** turns the trifecta into a design rule. Within a single session, an agent should have no more than two of:

- **[A]** It processes untrustworthy inputs.
- **[B]** It has access to sensitive systems or private data.
- **[C]** It can change state or communicate externally.

If a use case genuinely needs all three, the agent should not run autonomously. It needs human approval, or another reliable check, before acting. Leg C is broader than the trifecta: an agent that can delete records counts, even if it cannot send anything out.

### Apply it per session, not per system

A system can hold all three capabilities, as long as no single session holds them at once. Common ways to achieve that:

| Technique | Example |
|---|---|
| **Drop a capability once untrusted data enters** | After the agent opens an external web page, its outbound tools are disabled for the rest of the session |
| **Split into separate sessions** | One session reads inbound email and writes a structured summary. A second session, which never sees the raw email, acts on the summary |
| **Fix the outbound channel** | The agent can only send to addresses on a fixed list, or only post to an internal ticket queue |
| **Reduce data access** | The session that reads untrusted documents gets a read-only, low-sensitivity view rather than the full store |

Enforce these in infrastructure: the tool gateway decides which tools a session holds, the network decides where it can reach. A prompt that says "do not send email after reading a web page" is exactly the instruction an injection overrides ([Principle 6](principles.md#p6)).

## Design patterns

Beurer-Kellner and colleagues (2025) set out six patterns that give agents resistance to prompt injection, each trading some flexibility for isolation. They share one idea: once a model has read untrusted input, it must not be able to trigger consequential actions.

| Pattern | How it works | What injection can still do | Fits |
|---|---|---|---|
| **Action selector** | The model maps a request to one of a fixed set of actions. Tool output is never fed back to the model | Very little | Routing, command dispatch |
| **Plan then execute** | The model writes a fixed plan from the trusted request before reading any untrusted data. Execution follows the plan | Change values inside planned steps, not add new actions | Workflows with predictable steps |
| **Map-reduce** | Each untrusted item is handled by an isolated sub-agent that returns a constrained result, such as a yes or no. Results are combined by code | Affect the result for its own item only | Screening many documents, CVs or tickets |
| **Dual LLM** | A privileged model holds the tools but never reads untrusted content. A quarantined model reads it but has no tools. They exchange references, not text | Corrupt a value the privileged model handles without reading | Assistants that act on email, documents or web content |
| **Code then execute** | The model writes a program in a restricted language; untrusted data flows through variables, not through the model's context | Corrupt data values, which data-flow policy can block | Complex agents that need strong guarantees |
| **Context minimisation** | Content no longer needed is removed from context before later steps | Less, because earlier injected text is gone | Multi-step flows mixing trusted and untrusted stages |

![Dual LLM and plan-then-execute patterns](images/injection-design-patterns.svg){ .arch-diagram }

### CaMeL

**CaMeL** (Google DeepMind, 2025) is the most complete version of code then execute. A privileged model turns the trusted request into a program. A quarantined model, with no tools, parses untrusted data into typed values. An interpreter runs the program and attaches a record to every value saying where it came from and who may receive it. Before each tool call, the interpreter checks policy against those records. An email address extracted from an untrusted document, for example, cannot become the recipient of a message containing private data.

The cost is usefulness: CaMeL completes fewer tasks than an unprotected agent on the AgentDojo benchmark, and writing the policies takes real effort. For high-risk agents that need flexibility and strong guarantees, it is the reference design to study.

## Choosing by tier

| Tier | Minimum expectation |
|---|---|
| **LOW** | Map the three trifecta legs. Remove outbound rendering channels you do not need, such as external images in chat output |
| **MEDIUM** | Rule of Two enforced per session in infrastructure. Untrusted content labelled as such wherever it enters context |
| **HIGH** | An isolation pattern for any flow where untrusted content meets sensitive data. Human approval where a session must hold all three |
| **CRITICAL** | Isolation pattern plus data-flow policy (CaMeL-style or equivalent), with evidence that no untrusted value can reach a sensitive action unreviewed. Independent design review |

## What design does not solve

These patterns limit what an injection can *do*. They do not stop it from:

- Producing a misleading summary or wrong answer within the actions the system is allowed to take.
- Exploiting a user who is themselves the attacker, which is a permissions problem rather than an isolation one.
- Using a channel the design missed.

Runtime controls still matter for those. Hand the design over with a clear statement of which legs each session holds, so whoever runs [monitoring](monitoring.md) knows where to look.

## Questions for the review

- Is every input source classified as trusted or untrusted? Tool output, retrieved documents, memory and messages from other agents count as untrusted unless proven otherwise.
- Is every outbound channel listed, including rendered images, links, previews, webhooks and search queries?
- For each session type, which of A, B and C does it hold?
- Does any session hold all three without human approval or an isolation pattern?
- Is the restriction enforced by the tool gateway, credentials or network, rather than the prompt?

!!! info "References"
    - [Simon Willison: The lethal trifecta for AI agents](https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/)
    - [Simon Willison: The Dual LLM pattern](https://simonwillison.net/2023/Apr/25/dual-llm-pattern/)
    - [Meta AI: Agents Rule of Two](https://ai.meta.com/blog/practical-ai-agent-security/)
    - [Beurer-Kellner et al.: Design Patterns for Securing LLM Agents against Prompt Injections (arXiv:2506.08837)](https://arxiv.org/abs/2506.08837)
    - [Debenedetti et al.: Defeating Prompt Injections by Design (CaMeL, arXiv:2503.18813)](https://arxiv.org/abs/2503.18813)
    - [AgentDojo benchmark](https://agentdojo.spylab.ai/)
    - [OWASP LLM01: Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)
