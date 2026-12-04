---
title: Stopping an Agent and Falling Back Safely
description: "Who can stop an AI system, how, and what state it leaves the business in: a named owner, a circuit breaker outside the AI stack, fail-open or fail-closed by tier, PACE fallback planning, and stopping agents mid-transaction without causing a second loss."
---

# Stopping an Agent and Falling Back Safely

!!! abstract "In one sentence"
    Name the person who can stop the system, give them a switch that works when the AI stack is failing, decide in advance what each control does when it breaks, and design the safe state the business falls back to.

When something goes wrong at machine speed, the first question is not "why?" but "can we stop it, and what happens when we do?" ([Principle 10](principles.md#p10)). Many teams discover the answer during the incident. Stopping an agent halfway through a refund run, a data migration or a customer conversation can cause a second loss, so the stop has to be designed, not improvised.

## The traditional control

Business continuity and disaster recovery plans define how critical services keep running or recover. Change control has rollback plans. Operations teams can disable features with flags, take services out of rotation, and fail over to standby. Incident commanders have the authority to make those calls.

## What AI changes

- **It acts faster than people respond.** By the time someone notices, an agent may have completed hundreds of actions.
- **It holds work in flight.** Agents run long tasks across several systems. Stopping one mid-task can leave half-written records, partial payments or messages sent without their follow-up.
- **Agents depend on each other.** Stopping one agent in a chain can leave others waiting, retrying or acting on stale results.
- **The controls are services too.** Guardrails, judges and monitors can be slow, down or wrong. Each needs a defined behaviour when it fails.
- **There may be no manual process left.** If the AI replaced a team, falling back to "people do it" may not be possible at short notice.

## What to add

### 1. A named owner with the authority to stop it

Every AI system needs a named person, and a deputy, who can stop it without asking permission, at any time of day. Write their names in the design and the runbook. The security operations team should know who they are.

### 2. A circuit breaker outside the AI stack

The stop mechanism must not depend on the thing being stopped:

- a feature flag, routing rule or gateway switch that removes the AI path;
- credential revocation for the agent's identities, effective in minutes ([Agent Identity](agent-identity.md));
- network rules that cut the agent's egress.

A stop that works by telling the agent to stop is not a stop. Test the real one, on a schedule, in production or a faithful copy.

### 3. Automatic triggers for the obvious cases

Some conditions should trip the breaker without waiting for a person: a blast-radius cap reached ([Limiting What an Agent Can Do](limiting-agents.md)), a cost or loop limit hit, a monitoring source gone silent at a high tier, a run of judge failures. Notify the owner when it trips. At higher tiers, automatic containment that pauses activity is usually right; automatic responses that destroy or reverse things should still need a person, because a wrong automated response is itself an incident.

### 4. A fail posture for every control

For each control, decide in advance what happens when it is unavailable:

- **Fail open**: traffic continues and other layers carry the load. Accepts risk for continuity.
- **Fail closed**: traffic through that path stops. Accepts disruption for safety.

| Tier | Default fail posture |
|---|---|
| **LOW** | Fail open, log everything, fix in working hours |
| **MEDIUM** | Fail open for low-consequence paths, closed for anything that writes or reaches customers |
| **HIGH** | Fail closed by default, automatic switch to the fallback path |
| **CRITICAL** | Fail closed always, immediate escalation |

### 5. Plan the fallback in four steps (PACE)

**PACE** comes from military communications planning: **Primary, Alternate, Contingency, Emergency**. Each step should depend on a different mechanism, so one failure cannot take out the next step too.

| Step | What it looks like for an AI system |
|---|---|
| **Primary** | Normal operation, all controls working |
| **Alternate** | A control or agent is degraded: tighten permissions (for example read-only), require human approval for writes, switch to a backup model or provider |
| **Contingency** | Several controls degraded or a correlated failure: suspend autonomy, a person approves every action, reduced capacity |
| **Emergency** | Confirmed compromise or cascading failure: the circuit breaker fires, agent sessions end, the non-AI fallback takes over, incident response starts |

Also define how to step back up. Returning from Emergency to Primary means checking that nothing the failed agent wrote (records, memory, retrieval content, messages to other agents) is still poisoning the system.

### 6. Design the safe state

For each AI-driven process, answer:

- **What does the business do while the AI is off?** A manual process, a simpler rule-based system, a queue that waits, or a polite "this service is unavailable".
- **What happens to work in flight?** Complete, roll back, or park for review, decided per action type. Prefer designs where each step is reversible or recorded so it can be reconciled.
- **What do customers see?** A clear message, not a half-finished transaction.
- **How long can the business run like that?** That is the recovery time the AI system has to meet.

### 7. Multi-agent systems

When agents work together, stopping one is not enough:

- isolate the faulty agent and quarantine its recent outputs across the chain;
- stop downstream agents acting on its results;
- make sure the orchestrator cannot simply restart it or hand its work to another agent with the same access.

## Questions for the review

- Who can stop this system at 3am, and do they know it?
- Does the stop work without the AI stack, and when was it last tested?
- What trips the breaker automatically, and what needs a person?
- What does each control do when it fails: open or closed, and is that right for the tier?
- What is the fallback at each PACE step, and what happens to work in flight?
- How long can the business run without the AI, and what do customers see?

## Detail

The earlier version of this site covered these in more depth: [PACE Resilience](archive/pace-resilience.md), [PACE for agentic systems](archive/core/pace-agentic-section.md), [Execution Control (MASO)](archive/maso/controls/execution-control.md), [Environment Containment](archive/maso/environment-containment.md).

!!! info "References"
    - [EU AI Act Article 14: Human oversight](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32024R1689)
    - [NIST Cybersecurity Framework 2.0 (Respond and Recover)](https://www.nist.gov/cyberframework)
    - [ISO 22301: Business continuity management systems](https://www.iso.org/standard/75106.html)
    - [OWASP Top 10 for Agentic Applications (2026)](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/)
