---
title: Limiting What an Agent Can Do
description: "Containing AI agents with infrastructure rather than instructions: a written purpose that sets the limits, tool and skill allow-lists, sandboxes, blast-radius caps, approval for irreversible actions, and proving actions before they run."
---

# Limiting What an Agent Can Do

!!! abstract "In one sentence"
    Write down what the agent is for, give it only the access, tools, skills and reach that purpose needs, enforce those limits where the model cannot reach them, and check the high-consequence actions before they run.

A model can be persuaded to ignore any instruction in its prompt. It cannot be persuaded to use a permission it was never given, a tool that was never provisioned, or a network route that does not exist. That is the whole argument of this page, and the most reliable control in AI security ([Principle 6](principles.md#p6)).

## The traditional control

Least privilege and separation of duties. A component gets only the access its function needs; high-risk actions need a second party; blast radius is limited by design so one failure cannot take everything down. Sandboxes and containers keep untrusted code from reaching the host.

## What AI changes

- **The application decides its own next step.** A conventional service only calls what its code calls. An agent chooses from whatever it can reach, so everything it can reach is in scope.
- **It finds creative routes.** Agents given a goal and a blocked path try another one. A model told "do not delete the database" that has a delete tool and a goal to "clean up" may still use it. Agents have done exactly this in public incidents.
- **It runs fast and unattended.** Limits that rely on a person noticing are too slow.
- **Tools and skills are added easily.** A new MCP server or skill can be connected in minutes, widening what the agent can do without a design review.

## What to add

### 1. A written purpose that sets the limits

Before any permission is granted, write down ([Principle 8](principles.md#p8)):

- what the agent is for, in one sentence;
- the outcomes it is allowed to produce;
- the data, tools and skills it needs to produce them;
- what it must never do, even if asked;
- the hard limits: amounts, volumes, destinations, time;
- when it must stop and ask a person.

Every permission, tool and data source should trace back to a line in that document. Anything that does not is removed. This is also the reference the [monitoring](monitoring.md) compares behaviour against.

### 2. Tool and skill allow-lists, enforced at the gateway

- **Provision only the tools the purpose needs.** Read-only where possible. Separate read and write tools so a session that only needs to read never holds write access.
- **Enforce the list in a tool gateway or proxy**, not in the prompt. A tool that is not on the list is refused, and the refusal is logged. A blocked attempt is a useful signal: one is noise, a pattern is a warning.
- **Validate parameters in code.** A payment tool accepts amounts within a range, to approved payees. A file tool accepts paths within one directory. The model proposes; the tool checks.
- **Treat skills like tools.** Skills and plugins can run commands, register hooks or carry instructions. Approve them individually, pin their versions, and disable command execution for skills that do not need it.
- **Review before adding.** Adding a tool, skill or MCP server widens the agent's reach. It should go through the same change process as a code release ([Supply Chain](supply-chain.md)).

Where these limits sit in a cloud deployment, at the tool gateway and AI gateway, is set out in [Architecting AI on Cloud Platforms](cloud-architecture.md).

### 3. Sandboxes for agents that run code or browse

Any agent that executes code, runs shell commands or operates a browser needs a sandbox:

- an isolated environment (container, micro-VM or managed sandbox) with no access to the host or other workloads;
- network egress limited to named destinations, or none;
- no standing credentials inside the sandbox; credentials brokered per task if needed;
- a filesystem the agent cannot use to change its own configuration, instructions or memory;
- the sandbox destroyed after the task.

A code-executing agent with open internet access and a real credential is a remote shell with good manners.

### 4. Caps on blast radius

Limit how much damage one session can do, whatever goes wrong:

- **Volume caps**: records read or changed per task, emails sent per hour, tool calls per session.
- **Value caps**: the largest payment, refund or credit one action can make.
- **Time caps**: maximum session length; credentials that expire with the task.
- **Cost caps**: tokens and spend per task, which also stop runaway loops.

Set these in the platform, so they hold even when every other control is fooled.

### 5. A check before irreversible actions

Some actions cannot be undone: sending money, deleting data, granting access, sending a message to a customer or regulator in the organisation's name, pushing code to production. For these, add a check before the action, scaled to the tier ([Principle 11](principles.md#p11)):

| Tier | Before an irreversible action |
|---|---|
| **LOW** | Usually not applicable; the system should not hold irreversible actions |
| **MEDIUM** | Deterministic rule check; human approval for anything outside normal bounds |
| **HIGH** | Deterministic rule check, plus human approval or a [judge](monitoring.md#judges-for-high-risk-applications) for actions above a threshold |
| **CRITICAL** | Deterministic rule check, proof against stated rules where possible, and human approval |

Human approval only works if the person approving sees what the action will actually do, not the agent's summary of it, and is not asked so often that they approve by reflex.

### 6. Prove what you can before the action

Where a rule can be stated precisely, check it with logic rather than with another model. "No payment above £10,000 without approval", "no customer data to destinations outside the EU", "this role may never be granted by an agent": each can be written as a formal rule and checked deterministically before the action runs.

Automated reasoning tools take this further. They can prove properties of a whole configuration, such as "no agent can reach the payments API without passing the approval service", over the deployment's actual permissions and network. Cloud providers have started offering this for identity and network policy, and for checking AI outputs against written rules. Where it applies, the answer is a proof, not a probability.

This changes what the rest of the stack has to do. If a rule is proven at the gateway, a [judge](monitoring.md) no longer needs to check it, and can spend its cost on the questions logic cannot answer: whether an action makes sense in context, whether the content is true, whether the pattern across many actions looks wrong.

Limits to keep in mind:

- A proof is only as good as the rules. Rules that faithfully encode the wrong policy prove the wrong thing.
- Translating written policy into formal rules is itself a step that can be wrong, especially when a model does the translation. Have a person review the rules.
- A proof at the gateway covers only actions that pass through the gateway. Check that the agent has no other route.

### 7. Use the least capable model that does the job

A model with far more reasoning ability than the task needs has more room to find creative routes around limits. Where a smaller, cheaper model completes the task reliably, use it, and treat the routing between models as a control point. This is not a security guarantee: smaller models are not more resistant to injection, and too little capability causes its own failures. It is one more way to keep the agent's reach close to its purpose.

### 8. Agents that use a computer or browser

Agents that see a screen and control a mouse, keyboard or browser are exposed to everything on the pages they visit, and can do anything the session can do.

- Run them in an isolated virtual machine or browser profile with **none of your own sessions, saved passwords or cookies**.
- Limit the sites they can visit to an allow-list for the task.
- Require confirmation before purchases, form submissions, logins, downloads and messages.
- Treat on-screen text as untrusted input: pages, pop-ups and documents can carry instructions ([Prompt Injection](prompt-injection.md)).
- Remember the screenshots they take contain whatever was on screen; log and protect them accordingly.

## Questions for the review

- Do computer-use or browser agents run in an isolated environment with no real sessions, an allow-list of sites, and confirmation before consequential actions?
- Is there a written purpose, and does every permission, tool, skill and data source trace back to it?
- Are tool allow-lists and parameter checks enforced in a gateway or in code, and are refusals logged?
- Do agents that run code or browse do so in a sandbox with restricted egress and no standing credentials?
- What are the volume, value, time and cost caps, and where are they enforced?
- Which actions are irreversible, and what checks them before they run?
- Which rules could be checked deterministically or proven, rather than left to a model?

## Detail

The earlier version of this site went further on mandates, formal verification and sandbox patterns: [Agentic Task Mandate](archive/maso/controls/agentic-task-mandate.md), [Formal Action Verification](archive/maso/controls/formal-action-verification.md), [Sandbox Patterns](archive/infrastructure/agentic/sandbox-patterns.md), [Tool Access Controls](archive/infrastructure/agentic/tool-access-controls.md).

!!! info "References"
    - [OWASP Top 10 for LLM Applications 2025 (LLM06: Excessive Agency)](https://genai.owasp.org/resource/owasp-top-10-for-llm-applications-2025/)
    - [OWASP Top 10 for Agentic Applications (2026)](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/)
    - [OWASP Agentic Skills Top 10](https://owasp.org/www-project-agentic-skills-top-10/)
    - [Meta AI: Agents Rule of Two](https://ai.meta.com/blog/practical-ai-agent-security/)
    - [NIST SP 800-207: Zero Trust Architecture](https://csrc.nist.gov/publications/detail/sp/800-207/final)
