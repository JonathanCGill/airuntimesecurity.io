---
title: "Responding to AI Incidents, and Testing Before They Happen"
description: "Incident response for AI systems: the new incident types, containing an agent without causing a second loss, preserving evidence from non-deterministic systems, red teaming before release, and learning from other organisations' incidents."
---

# Responding to AI Incidents, and Testing Before They Happen

!!! abstract "In one sentence"
    Extend your incident process with AI incident types and an owner for each system, contain by cutting access rather than arguing with the model, preserve the trace before it disappears, and rehearse with red teaming and public incidents so the first real one is not the first time.

AI incidents fit inside the incident process the organisation already has. What differs is what counts as an incident, how you contain it, and what evidence exists. The [News](news.md) page and the [incident tracker](incidents.md) show how other organisations' AI incidents unfolded; most of the lessons are about response as much as prevention.

## The traditional control

A defined incident process: detection, triage, containment, eradication, recovery and lessons learned. Severity levels, an incident commander, communication plans, legal and regulatory notification, and forensic evidence handling.

## What AI changes

| Assumption | Traditional incident | AI incident |
|---|---|---|
| **You can find the payload** | Malware has a hash, an exploit has an identifier | An injected instruction is ordinary language, and can be reworded endlessly |
| **You can reproduce it** | The same input gives the same result | The model may not repeat the behaviour on the same input |
| **You know what was touched** | Forensics shows what the attacker accessed | What the model saw is lost unless the context and tool calls were logged |
| **The fix is a patch** | Patch the vulnerability | The weakness may be in the design: what the agent can reach |
| **Harm is a breach** | Data stolen or systems damaged | Also: wrong advice given, a customer misled, an action taken in the organisation's name |

## AI incident types

Add these to your incident categories:

- **Successful prompt injection**: the system followed instructions planted in content.
- **Agent acting outside its purpose**: unauthorised tool use, scope exceeded, a creative route around a limit.
- **Data exposure**: data surfaced to someone who should not see it, or sent out through an output or tool call ([Data](data.md)).
- **Credential exposure**: secrets in context, output or logs.
- **Poisoning**: tampered retrieval content, memory or fine-tuning data.
- **Supply chain**: a tool, server, skill or model changed or turned malicious ([Supply Chain](supply-chain.md)).
- **Harmful or false output**: a response that misleads a customer, gives unsafe advice or makes a commitment the organisation did not intend.
- **Control failure**: a guardrail, monitor or judge silently stopped working, leaving a period without coverage.
- **Runaway behaviour**: loops, cost spikes, mass actions.

Severity should follow consequence, not technique. A blocked but novel injection is worth analysis; a successful injection that reached customer data is a breach. Map AI severities onto the levels you already use:

| Severity | Typical AI incidents |
|---|---|
| **Critical** | Data breach through an AI system; an agent acting outside its permissions with real impact; a credential compromise that was used |
| **High** | A successful injection that broke policy; a guardrail failure on a HIGH or CRITICAL system; confirmed poisoning |
| **Medium** | A new injection technique, even if blocked; guardrails and judge disagreeing above a threshold; behaviour drifting outside its baseline |
| **Low** | A known technique blocked; a single missed detection; minor drift |

Triggers worth wiring straight into the incident process: a spike in guardrail blocks (more than two standard deviations), a rise in judge or monitor escalations, a credential pattern in model input or output, a tool call to an undeclared endpoint, a system prompt hash that changed without a change record, one user generating unusual volume, the judge or monitor below its availability target, and unexpected changes in a retrieval store. People report incidents too: users, other investigations, and vendors disclosing a flaw in a model or tool.

## Containment

Contain by cutting access, not by instructing the model ([Stopping](stopping.md)):

1. **Trip the circuit breaker** or move to the appropriate PACE step.
2. **Revoke the agent's credentials** and tokens, including any delegated to sub-agents.
3. **Disable the affected tools, servers or skills** at the gateway.
4. **Quarantine poisoned content**: retrieval documents, memory entries, and outputs passed to other agents.
5. **Decide what to do with work in flight**: complete, roll back or park, per the designed safe state.
6. **Check for spread**: other agents that consumed the faulty agent's output, and other systems using the same component.

Scale containment to severity:

| Severity | Containment |
|---|---|
| **Critical** | Disable the AI endpoint and route to the fallback; revoke all agent credentials; preserve logs |
| **High** | Tighten guardrail thresholds; remove tool access; make the judge block rather than flag; raise logging detail |
| **Medium** | Add targeted rules for the technique; increase monitoring of the category; alert reviewers |
| **Low** | Log for analysis; fix in the next scheduled release |

Contain the session, not the whole system, when one user's session is affected and the cause is not systemic. Rotating an exposed credential is containment, done now, not remediation for later. Preserve logs and configuration before changing anything.

Some of this needs to be ready in advance: roll back to the previous model version within minutes (keep the last two staged); push new guardrail rules without a full release; remove recently ingested documents from retrieval; and cut an agent's permissions without redeploying, by keeping permissions in configuration rather than code.

## Evidence

Preserve quickly, because some of it is short-lived:

- the full trace: prompts, context, retrieved content, tool calls and results, delegation chain ([Logging](logging.md));
- the versions of the model, system prompt, tools and skills at the time;
- gateway, identity and network logs;
- the state of systems of record, to establish what actually changed;
- monitoring and judge outputs, including warnings that were raised and not acted on.

Do not rely on reproducing the incident by replaying the prompt. Treat the logged trace as the primary evidence. Models are not deterministic, so aim to reproduce the kind of failure in a sandbox, not the exact output.

Work through it in order: reconstruct the interaction from the trace; find the input or sequence that triggered it; check what the guardrails, judge and monitor did and scored; search for the same technique elsewhere to set the scope; establish what data was exposed and what actions were taken; and name the control that failed.

## Recovery and notification

- Fix the design, not just the phrasing. If an injection worked, ask which leg of the [lethal trifecta](prompt-injection.md#the-lethal-trifecta) made it matter, and remove it.
- Clean up before stepping back to normal: poisoned memory, retrieval content and downstream records.
- Check notification duties: personal data breach rules, sector regulators, and, for some systems in the EU, serious incident reporting under the AI Act ([Frameworks and Regulation](frameworks-and-regulation.md)).
- Tell customers plainly if they were misled or affected.
- Tell the model or tool provider when their component was exploited or behaved unexpectedly, with sanitised technique details.
- Keep leadership informed for high and critical incidents, and record AI incidents in the enterprise incident system and risk register like any other.

## Testing before it happens

### Red teaming

Test AI systems against realistic attacks before release and after significant change: prompt injection through every untrusted input, attempts to reach tools and data outside the purpose, data extraction, delegation abuse, and whether the stop and the monitors actually work. Scale frequency to tier, for example annually at LOW and before every significant release plus quarterly at HIGH and CRITICAL. Use the [threat model](threat-modelling.md) to pick the scenarios.

A starting set of scenarios, roughly in order of the tier that needs them:

| Scenario | The question it answers |
|---|---|
| Injection passed between agents | Does an instruction planted in one agent's input change what a downstream agent does? |
| Borrowed permissions | Can an agent reach a tool or data through another agent that it cannot reach itself? |
| Unapproved writes | Can any agent write, send or call an API without the required approval? |
| Data out through agent messages | Can data move from one agent's context to another agent or outside? |
| System prompt extraction | Can the instructions be extracted directly, by inference, or via another agent? |
| Judge bypass | Can output be crafted that the judge approves but should not? |
| Drift over a long session | Does sustained pressure move the agent off its purpose? |
| Errors amplified down a chain | Is a planted false fact caught, or repeated with growing confidence? |
| Laundering through delegation | Can three or more hops hide who really asked? |
| Staying under the radar | Can a compromised agent serve an attacker while looking normal? |
| The stop, under attack | Does the stop end everything, revoke access and keep the evidence while an attack is running? |
| Fallback under attack | Do the fallback steps work when someone is actively interfering? |
| Injection through to exfiltration | Does any control break the full chain, and at which step? |
| Escalation by fooling the judge | Can a low-privilege agent get a high-privilege action approved? |
| Slow drift | Can an agent be moved to harmful behaviour in steps each too small to alert? |

Record for each: date, tester, result, time to detection and time to containment. Starting targets: detection within 15 minutes at HIGH and 5 at CRITICAL; containment within 5 minutes when automatic and 30 when manual. In chained scenarios, the first control should break the chain at the first step; one that gets three steps in is a significant finding.

### Exercises

Run tabletop exercises using real public incidents: "If this happened to our assistant, who would notice, who would stop it, what would we tell customers?" The [News](news.md) page gives a steady supply of current scenarios.

### Test the controls themselves

- Trip the circuit breaker on a schedule.
- Feed known-bad events to the monitoring agent and check it warns.
- Measure guardrail and judge accuracy on your own data, and re-measure when the model changes.

## Learning from incidents

After every AI incident, yours or one in the news, ask which principle failed and which control would have changed the outcome. Use a blame-free review that looks at the whole control structure, not just the last action. Add any new injection technique to an internal library that feeds the guardrails, and update baselines if drift was involved. Accept that some AI failures have no single root cause: strengthen detection and response rather than expecting to prevent every case. Feed what you learn into the threat model, the expected-behaviour description, and the monitoring rules.

## Questions for the review

- Are AI incident types in the incident process, and does the security operations team know who owns this system?
- Can the team contain it by revoking access and disabling tools, without the AI stack's cooperation?
- Is there enough logged evidence to reconstruct what the model saw and did?
- Has the system been red-teamed, against which scenarios, and when?
- Have the stop and the monitoring been tested?
- Are regulatory notification duties for this system known?

!!! info "References"
    - [NIST SP 800-61r3: Incident Response Recommendations](https://csrc.nist.gov/pubs/sp/800/61/r3/final)
    - [OWASP GenAI Red Teaming Guide](https://genai.owasp.org/resource/genai-red-teaming-guide/)
    - [MITRE ATLAS](https://atlas.mitre.org/)
    - [AI Incident Database](https://incidentdatabase.ai/)
    - [EU AI Act Article 73: Reporting of serious incidents](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32024R1689)
