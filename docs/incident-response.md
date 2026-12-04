---
title: "Responding to AI Incidents, and Testing Before They Happen"
description: "Incident response for AI systems: the new incident types, containing an agent without causing a second loss, preserving evidence from non-deterministic systems, red teaming before release, and learning from other organisations' incidents."
---

# Responding to AI Incidents, and Testing Before They Happen

!!! abstract "In one sentence"
    Extend your incident process with AI incident types and an owner for each system, contain by cutting access rather than arguing with the model, preserve the trace before it disappears, and rehearse with red teaming and public incidents so the first real one is not the first time.

AI incidents fit inside the incident process the organisation already has. What differs is what counts as an incident, how you contain it, and what evidence exists. The [News](news.md) page and the [incident tracker](archive/maso/threat-intelligence/incident-tracker.md) show how other organisations' AI incidents unfolded; most of the lessons are about response as much as prevention.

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

Severity should follow consequence, not technique. A blocked but novel injection is worth analysis; a successful injection that reached customer data is a breach.

## Containment

Contain by cutting access, not by instructing the model ([Stopping](stopping.md)):

1. **Trip the circuit breaker** or move to the appropriate PACE step.
2. **Revoke the agent's credentials** and tokens, including any delegated to sub-agents.
3. **Disable the affected tools, servers or skills** at the gateway.
4. **Quarantine poisoned content**: retrieval documents, memory entries, and outputs passed to other agents.
5. **Decide what to do with work in flight**: complete, roll back or park, per the designed safe state.
6. **Check for spread**: other agents that consumed the faulty agent's output, and other systems using the same component.

## Evidence

Preserve quickly, because some of it is short-lived:

- the full trace: prompts, context, retrieved content, tool calls and results, delegation chain ([Logging](logging.md));
- the versions of the model, system prompt, tools and skills at the time;
- gateway, identity and network logs;
- the state of systems of record, to establish what actually changed;
- monitoring and judge outputs, including warnings that were raised and not acted on.

Do not rely on reproducing the incident by replaying the prompt. Treat the logged trace as the primary evidence.

## Recovery and notification

- Fix the design, not just the phrasing. If an injection worked, ask which leg of the [lethal trifecta](prompt-injection.md#the-lethal-trifecta) made it matter, and remove it.
- Clean up before stepping back to normal: poisoned memory, retrieval content and downstream records.
- Check notification duties: personal data breach rules, sector regulators, and, for some systems in the EU, serious incident reporting under the AI Act ([Frameworks and Regulation](frameworks-and-regulation.md)).
- Tell customers plainly if they were misled or affected.

## Testing before it happens

### Red teaming

Test AI systems against realistic attacks before release and after significant change: prompt injection through every untrusted input, attempts to reach tools and data outside the purpose, data extraction, delegation abuse, and whether the stop and the monitors actually work. Scale frequency to tier, for example annually at LOW and before every significant release plus quarterly at HIGH and CRITICAL. Use the [threat model](threat-modelling.md) to pick the scenarios.

### Exercises

Run tabletop exercises using real public incidents: "If this happened to our assistant, who would notice, who would stop it, what would we tell customers?" The [News](news.md) page gives a steady supply of current scenarios.

### Test the controls themselves

- Trip the circuit breaker on a schedule.
- Feed known-bad events to the monitoring agent and check it warns.
- Measure guardrail and judge accuracy on your own data, and re-measure when the model changes.

## Learning from incidents

After every AI incident, yours or one in the news, ask which principle failed and which control would have changed the outcome. Use a blame-free review that looks at the whole control structure, not just the last action. Feed what you learn into the threat model, the expected-behaviour description, and the monitoring rules.

## Questions for the review

- Are AI incident types in the incident process, and does the security operations team know who owns this system?
- Can the team contain it by revoking access and disabling tools, without the AI stack's cooperation?
- Is there enough logged evidence to reconstruct what the model saw and did?
- Has the system been red-teamed, against which scenarios, and when?
- Have the stop and the monitoring been tested?
- Are regulatory notification duties for this system known?

## Detail

The earlier version of this site covered these in more depth: [Incident Response (infrastructure)](archive/infrastructure/controls/incident-response.md), [Red Team Playbook](archive/maso/red-team/red-team-playbook.md), [Incident Tracker](archive/maso/threat-intelligence/incident-tracker.md), [Emerging Threats](archive/maso/threat-intelligence/emerging-threats.md).

!!! info "References"
    - [NIST SP 800-61r3: Incident Response Recommendations](https://csrc.nist.gov/pubs/sp/800/61/r3/final)
    - [OWASP GenAI Red Teaming Guide](https://genai.owasp.org/resource/genai-red-teaming-guide/)
    - [MITRE ATLAS](https://atlas.mitre.org/)
    - [AI Incident Database](https://incidentdatabase.ai/)
    - [EU AI Act Article 73: Reporting of serious incidents](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32024R1689)
