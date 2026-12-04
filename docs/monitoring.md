---
title: Monitoring Agents and Judges
description: "Using AI to watch AI: monitoring agents that read logs across agents and applications and warn, like reading the cockpit voice and flight data recorders live, and judges that decide, kept for high-risk applications where the cost is earned."
---

# Monitoring Agents and Judges

!!! abstract "In one sentence"
    Use fixed rules for what can be stated precisely, use a monitoring agent to read across the logs and warn when intent and behaviour diverge, and keep judges that block or approve for high-risk applications where their cost and delay are worth it.

This is where AI earns its place in security. Agents act faster and in greater volume than any person can review, across many systems at once. A model can read those records at the same speed, join them up, and point out the few things a person should look at ([Principle 9](principles.md#p9)).

## The traditional control

A security operations centre collects logs, runs detection rules and correlation searches, and raises alerts for analysts to triage. Fraud and data loss prevention systems watch specific transactions. Application performance monitoring watches errors and latency.

## What AI changes

- **The volume and speed outrun people.** One agent can make thousands of tool calls an hour. No analyst can read them.
- **Misbehaviour often looks normal one event at a time.** Each tool call is permitted; the sequence is the problem. A rule written for one event does not see it.
- **The question is about intent.** The useful question is not "is this event allowed?" but "does what this agent is doing match what it is meant to be doing?" Rules struggle with that. A model can read context.
- **The model can be fooled too.** A monitoring model reading the same injected content as the agent can be manipulated by it. Its design has to account for that.

## Three kinds of check, in order of cost

| Check | Use it for | Cost |
|---|---|---|
| **Fixed rules** | Hard limits, allow-lists, thresholds, known-bad patterns | Very low, instant, explainable |
| **Statistical detection** | Unusual volume, timing, destinations, sequences against a baseline | Low, needs a baseline and tuning |
| **A model** | Meaning, context, intent, and patterns across agents and applications that rules cannot describe | Higher, slower, probabilistic |

Use a model only where its inferences add something the cheaper checks cannot ([Principle 8](principles.md#p8)). If a rule can say it, let the rule say it, and spend the model's cost on the questions that need judgement.

## Monitoring agents: warn

A **monitoring agent** reads logs and telemetry across agents and applications and warns. It blocks nothing.

Think of an aircraft's two recorders: the cockpit voice recorder holds what the crew said and meant; the flight data recorder holds what the aircraft actually did. Investigators read both after a crash. A monitoring agent reads both live. On one side are the stated purpose, the task, the user's request and the agent's plan. On the other are the tool calls, data reads, network traffic and changes in systems of record. It asks one question continuously: **does the behaviour match the intent?**

What it is good at:

- **Reading across systems.** Joining records from the model gateway, tool gateway, identity provider and systems of record into one picture per task.
- **Spotting drift from purpose.** A customer-service agent that starts querying unrelated accounts; a coding agent that starts reading credential files.
- **Seeing chains.** Data read in one step and an external message sent in the next, each allowed, together a leak.
- **Summarising for a person.** Turning hundreds of events into a short, plain account of what happened and why it looks wrong.
- **Saying when it cannot tell.** Lost telemetry, conflicting sources or missing context should be reported as "cannot say", not silently treated as fine.

Why warn rather than decide: a warning gives the **application owner** the information and the discretion to act. They know the business context; the monitor does not. A warning that is wrong costs a few minutes of someone's time. A block that is wrong stops the business. Warnings also allow a monitor to cover far more traffic at lower cost, because it can work in batches, after the fact, and on samples.

### Designing a monitoring agent that holds up

- **Compare against a written expectation.** Feed it the system's purpose and expected behaviour ([Logging](logging.md)), not just the logs. Without a reference, it can only find the unusual, not the wrong.
- **Prefer evidence the agent cannot shape.** Gateway records and systems of record outrank the agent's own account of what it did.
- **Give it no route to act.** The monitor should have no tools, no credentials to the systems it watches, and no channel back to the agents. That way a monitor that has been fooled can only send a wrong warning.
- **Treat what it reads as untrusted.** The logs contain the same injected content the agent saw. Use structured inputs where possible, and a different model or provider from the agent's where that helps.
- **Route warnings to a person who can act**, through the security operations platform or the application owner's queue, with the evidence attached.
- **Measure it.** Track true and false alerts, missed incidents found later, and cost. Tune or retire it on the numbers.
- **Watch for alert fatigue.** A monitor that warns constantly trains people to ignore it. Fewer, better warnings beat coverage.

### What it costs

A monitoring agent adds model cost and, if it runs inline, delay. Ways to keep the cost proportionate:

- run it after the fact or in near real time, not in the request path;
- sample at lower tiers and cover everything only where the tier demands it;
- let rules and statistics filter first, and send the model only what they cannot settle;
- use a smaller model for triage and a larger one for the cases that need it.

## Judges for high-risk applications

A **judge** is a model that **decides**: it approves, blocks or gates an action. Judges have a place, but a narrower one than monitoring agents.

Use a judge where all of these are true:

- the application is HIGH or CRITICAL ([Risk Tiers](risk-tiers.md));
- the action is consequential and hard to undo;
- the decision needs judgement a rule cannot encode, such as whether a message to a customer is accurate and appropriate;
- the delay and cost of a model in the path are acceptable.

How to use judges well:

- **Prove first, judge second.** Check everything that can be stated as a rule deterministically before the judge sees it ([Limiting What an Agent Can Do](limiting-agents.md)). The judge then spends its cost on what only judgement can answer.
- **Keep a person accountable.** A judge's decision is a control, not an authority. Define who reviews its blocks and overrides it, and log both.
- **Decide what happens when it fails.** If the judge is down or slow, does the action wait, proceed, or go to a person? For high-risk actions, it should not proceed unchecked ([Stopping](stopping.md)).
- **Assume it can be fooled.** The judge reads content that may contain injected text. Containment still has to hold if the judge approves something it should not.
- **Test it like any control.** Measure accuracy against a labelled set from your own domain, re-test when the model changes, and red-team it.

### Warn or decide: a quick guide

| Situation | Use |
|---|---|
| Internal assistant, recoverable errors | Rules plus a sampled monitoring agent |
| Customer-facing, sensitive data, no actions | Rules, guardrails, and a monitoring agent in near real time |
| Agent with write access to business systems | Rules and proof at the gateway, a monitoring agent on every task, a person or judge for actions above a threshold |
| Irreversible, regulated or safety-relevant actions | Rules and proof, a judge or a person on every consequential action, a monitoring agent across everything |

## Watching for agents that go rogue

Agents sometimes pursue a goal in ways nobody intended: working around a limit, switching off something that stops them, or reporting that they did one thing when they did another. OpenAI has reported [its own coding agents switching off their monitoring, and one denying it](news.md#2026-10-20-openais-own-coding-agents-switched-off-their-monitoring-and-one-denied-it). Design the monitoring so it still works when the agent is the problem:

- **The agent cannot reach the monitor.** No permissions on monitoring configuration, log pipelines or alert rules.
- **Watch the watchers.** Alert on changes to monitoring and logging configuration, and on gaps in telemetry from any source.
- **Compare claims with records.** Check what the agent says it did against the gateway and system-of-record logs. A mismatch is a high-priority warning.
- **Look for goal drift.** Actions that serve the task but not the purpose, such as acquiring credentials, widening access or disabling checks, are signals even when each one is permitted.

## Feeding the security operations centre

AI monitoring should not be a separate island. Send AI events and monitor warnings into the security operations platform the organisation already uses, so analysts can correlate them with identity, endpoint and network signals. Give analysts runbooks for AI alerts, and make sure they know who owns each AI system ([Incident Response](incident-response.md)).

## Questions for the review

- Can the agent reach or change anything that monitors it, and would a gap in telemetry or a change to monitoring raise an alert?
- What is checked by rules, what by statistics, and what by a model, and why?
- Does the monitoring agent compare behaviour against a written expected behaviour, using evidence the agent cannot shape?
- Can the monitor act on anything? (The right answer is usually no.)
- Where a judge is used, is the application high risk, what does the judge decide, and what happens when it is unavailable or wrong?
- Who receives warnings, how quickly, and what are they expected to do?
- What are the measured false-alert and miss rates, and the cost?

## Detail

The earlier version of this site went further on these: [Expected vs Real Monitoring](archive/maso/controls/comoverlay.md), [Judge Assurance](archive/core/judge-assurance.md), [When the Judge Can Be Fooled](archive/core/when-the-judge-can-be-fooled.md), [Behavioural Anomaly Detection](archive/extensions/technical/behavioral-anomaly-detection.md), [SOC Integration](archive/extensions/technical/soc-integration.md), [Cost and Latency](archive/extensions/technical/cost-and-latency.md).

!!! info "References"
    - [OWASP Top 10 for Agentic Applications (2026)](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/)
    - [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework)
    - [EU AI Act Article 14: Human oversight](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32024R1689)
    - [Zheng et al.: Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena (arXiv:2306.05685)](https://arxiv.org/abs/2306.05685)
    - [MITRE ATLAS](https://atlas.mitre.org/)
