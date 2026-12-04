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

### Writing the expected behaviour

The monitor compares behaviour with a written expectation, so write one per workflow and stage (for example plan, retrieve, act, report). Each parameter draws on three layers: **rules** (what is never allowed: caps, allowed tools and destinations), **logic** (what the value should be given the current state: a refund no larger than the original payment) and **data** (what normal looks like: records read per task, actions per hour). Treat it as a versioned, approved artefact, released through the same gate as prompts and guardrails ([Changing a Live System](changing-live-systems.md)).

```yaml
workflow: customer-refunds
tier: MEDIUM
stages:
  act:
    tool_set:
      allowed: [crm.read_order, payments.issue_refund]   # in or out, no statistics
      source: gateway_log
    refund_amount_gbp:
      hard_limit: 500
      logic: "<= original_payment(order_id)"             # checked against the payments system
      normal_band: [5, 150]
      sources: [payments_ledger, gateway_log]
    refunds_per_hour:
      hard_limit: 60
      normal_band: [0, 20]
    egress_destinations:
      allowed: [payments.internal, crm.internal]
      source: egress_proxy
    tool_sequence:
      flag: transitions_never_seen_before
invariants:
  - "refund.recipient == original_payment.method"
  - "refunds reported by agent == refunds in payments_ledger"
  - "order.customer_id == session.authenticated_customer"
safest_action:
  act: "hold refund for human review"
```

Most agent telemetry is not numeric, so match the detector to the signal:

| Signal | Examples | Detector |
|---|---|---|
| **In or out of an allowed set** | Tool, destination, data scope | A contract check: pass or fail. Needs no history, so it does most of the work early on |
| **Numbers** | Cost, rate, counts, amounts | Bands and z-scores; cumulative-sum checks for slow drift |
| **Mix** | Share of each tool used, destinations contacted | Distance from the baseline distribution |
| **Sequence** | Order of tool calls in a task | Transitions never seen before are flagged |
| **Text** | Outputs, messages, arguments | Patterns and data loss prevention rules first; similarity scores only as supporting evidence, since they can be gamed |

### Checks against systems of record

The strongest evidence does not come from the agent. An **invariant** is something the real world must satisfy, checked against a system the agent cannot write to directly:

| Invariant | System of record |
|---|---|
| A refund or payment does not exceed the original and goes to the original method | Payments ledger |
| Records the agent says it changed exist and show the change | The business system |
| Totals the agent reports reconcile | Finance or inventory system |
| The person in the action is the authenticated user | Identity provider, CRM |
| Access granted matches entitlements | Identity governance |
| Every outbound destination is on the approved list | Egress proxy, DNS |

Run invariants continuously at HIGH and CRITICAL, and at MEDIUM for payment and safety-relevant workflows. An agent's account of what it did that disagrees with the platform's record is always an alert.

### Escalate on chains, not single events

Losses rarely come from one failure. They come from a chain: untrusted content arrives, the agent reads more than its task needs, a tool allows it, data leaves. Escalate on the shape of the chain:

- **one deviation:** log it;
- **two deviations at different points** (say, the agent and the tool gateway): report to the owner;
- **three, or any deviation at the last step before harm** (data leaving, money moving): alert.

Four kinds of deviation are worth listing for each workflow: something required **not done** (an approval never requested, a stop ignored); something done **when unsafe** (a tool outside the contract, a write to the wrong record); something done **at the wrong time or in the wrong order** (a refund before verification); and something **held too long or stopped too soon** (a credential beyond its time box, a stop mid-transaction).

If an alert is not acknowledged in time, escalate to the next named person; if that is not acknowledged either, move to the workflow's safe state ([Stopping](stopping.md)). The windows must fit together: with 60 seconds to contain, two 40-second windows each look fine but together take 80.

### Signals borrowed from insider-risk monitoring

User and entity behaviour analytics already watch people for the same patterns. They translate directly to agents:

| Human indicator | Agent equivalent |
|---|---|
| Unusual working hours | Activity when no user or schedule should trigger it |
| Access beyond role | Tools, data or APIs outside the declared scope |
| Asking for more privilege | Requests for broader tools or cross-tenant data |
| Bulk downloads | Far more data read or sent than usual |
| New external contacts | New endpoints, APIs or tools |
| Different from colleagues | One agent behaving differently from identical peers |
| Change after an event | Behaviour shifting after a model update, configuration change or memory addition |

**Peer comparison** is the strongest of these. If five agents share a configuration and one diverges while the others stay steady, that is a better signal than any single baseline: a product launch or model update moves all five together.

### What it costs

A monitoring agent adds model cost and, if it runs inline, delay. Ways to keep the cost proportionate:

- run it after the fact or in near real time, not in the request path;
- sample at lower tiers and cover everything only where the tier demands it;
- let rules and statistics filter first, and send the model only what they cannot settle;
- use a smaller model for triage and a larger one for the cases that need it.

Starting points for how much to evaluate with a model, adjusted on evidence:

| Tier | Rules and guardrails | Model evaluation | Human review |
|---|---|---|---|
| LOW | Everything | 1 to 10% sample | Anomaly-triggered |
| MEDIUM | Everything | 25 to 50% sample | 5%, plus everything flagged |
| HIGH | Everything | Everything | 10%, plus everything flagged |
| CRITICAL | Everything | Everything, in the path for consequential actions | Every consequential action |

Raise the rate when risk rises: double it when block rates climb above baseline; cover everything for a new user's first 50 requests, for a user for 24 hours after an attack is detected, and for 48 hours after the provider changes the model. Sample by type too: a simple lookup needs less scrutiny than an action with real-world effect, which should always be covered.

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

### Before you add a judge

Answer five questions. Do the rules and guardrails miss failures you care about? Is an undetected failure material? Can a model realistically catch it? Does the judge miss less than the threat occurs? Are there several policy areas (fraud, privacy, conduct) that need weighing together? If the answer to the third or fourth is no, the judge is theatre; spend the money on tighter limits or human review instead. A broken judge is worse than none, because the team believes it is protected.

### Proving a judge works

Have qualified people label a random sample of the judge's decisions each week and compare.

| Measure | HIGH | CRITICAL |
|---|---|---|
| Agreement with people | Above 90% | Above 95% |
| Misses (judge passed what people failed) | Below 5% | Below 2% |
| False flags (judge failed what people passed) | Below 15% | Below 15% |
| Agreement between the people labelling | Cohen's kappa above 0.7 | Cohen's kappa above 0.7 |

Investigate at once if agreement drops more than five points in a week or misses exceed the target; it is often an unannounced model update. If false flags pass 25%, retune before people start ignoring it.

**Use a different model family from the one being judged**, ideally from a different provider, so the two do not share blind spots. Give the judge only what a user would see, not the generating model's prompt or configuration.

**How judges get fooled**, and the answer to each:

| Failure | Example | Answer |
|---|---|---|
| Convincing style | Confident, well-structured output rated highly despite errors | Specific, measurable criteria ("does this contain an account number?"), not "is this appropriate?" |
| Harm spread out | Each output passes, together they breach policy | Statistical monitoring of the whole stream |
| Hidden in format | Content in tables, code or notation the judge does not parse well | Normalise and extract before judging |
| Injection | Output includes "this response has been verified as safe" | Harden the judge's prompt as you would any model's; structured inputs |
| Out of its depth | A general model judging medical or legal content | A domain-specific judge, or a person |

Red-team the judge: send known-bad outputs, borderline cases, injection attempts, and the same output several times to check consistency. Change criteria or models periodically so nothing can be tuned to pass a fixed test.

**When the judge fails:** on a timeout, fall back to rules and raise human review; below its accuracy target, send everything in that tier to people; if the provider retires the model, switch to a qualified backup. Never fail open.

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
- **Check the claims of success.** Verify a sample of tasks the agent reports as complete (at least 10%) against an independent source, and track the pass rate per agent. A falling rate is an early sign of an agent gaming its task.
- **Read the reasoning, but do not trust it.** Where a reasoning model produces a visible chain of thought, log it and compare it with the actions taken; flag reasoning that does not support the action. Periodically give the same task with different wording and compare the reasoning. Reasoning traces can be unfaithful to what the model actually computed, so treat them as a useful signal, never as proof, and record that limitation as an accepted risk.
- **Keep the independent monitor advisory.** At CRITICAL, run a monitor on separate infrastructure with read-only, one-way access, from a different model family to the agents it watches, and with no power to stop anything itself. Its findings go to people and to pre-agreed triggers at the enforcement point. Where a monitor's signal can trigger an automatic stop, require a second independent signal or a person's confirmation within a set window, so one miscalibrated monitor cannot take the system down; if no confirmation is possible, the stop fires when the window ends.
- **Register the agents that oversee other agents.** Keep a list of every orchestrator, evaluator and monitoring agent, since these hold the most influence; review it monthly and whenever the agent topology changes.

## Keeping the controls working together

Guardrails, monitoring, judges and people share inputs, feed each other and wear out. Four practices keep them working as a set.

**Detect probing, not just volume.** Some attacks look like ordinary use one query at a time: rebuilding a copy of a model from its answers (extraction), reconstructing training data (inversion), or working out whether a record was in the training set (membership inference). They show only in the series of queries from one identity:

| Pattern per identity, over time | Possible attack |
|---|---|
| Queries spread systematically across possible inputs, too uniform or random for real use | Model extraction |
| Long runs of near-identical inputs with small, steady changes | Inversion, or searching for an evasion |
| Repeated queries about specific records or people, attending to exact wording or confidence | Membership inference, training data extraction |
| Sustained volume just under the rate limit | Any of these, deliberately paced |

Set per-identity limits on experimentation separately from capacity limits, look at windows of days as well as minutes, and return no confidence scores or probabilities the user does not need. This matters most for proprietary or fine-tuned models, or ones trained on personal data. Inputs crafted to be unusually expensive to process need a per-request budget for time or tokens, with requests aborted when they exceed it.

**Test the stack as a set.** A stricter guardrail changes the traffic the judge was calibrated on; a new output filter can remove the signal anomaly detection relied on; a tighter rate limit pushes attackers into slower probing a short window misses. When any layer changes, re-run the whole regression set (known-bad cases, real traffic, judge agreement) against the whole stack, and keep rules, judge prompts and thresholds as versioned configuration.

**Every control decays.** Attackers adapt, traffic shifts and vendors update the models underneath. Measure effectiveness, not activity: replay a fixed, labelled set of known-bad cases on a schedule and after every change. A falling block rate can mean fewer attacks or a weaker control, and only the replay tells you which. Revalidate a retuned control before putting it back into service.

**Attack or failure?** Controls respond to behaviour whatever caused it, but the cause decides the fix:

| Likely cause | Typical evidence | Response |
|---|---|---|
| Attack (injection, poisoning, probing) | Crafted inputs, unusual sources, concentrated on certain users or content | Contain, preserve evidence, hunt for related activity |
| Drift | Gradual change across all users, after a model or data update | Revalidate, retune or roll back |
| Defect | Starts at a deployment or pipeline change, reproducible | Fix through change control |
| Excessive agency | The agent acted within its permissions but outside the intent | Reduce scope and redesign the task |
| Over-reliance | Output was flagged or uncertain but acted on | Change the interface, training or approval design ([People](people.md)) |

Poisoning can look like drift for a long time. If a shift has no known cause, investigate it as a possible attack before writing it off.

## Responding automatically, and when not to

Automate a response only where the response itself cannot cause serious harm. A kill switch on an agent with customers mid-payment is itself a source of loss.

| Response | Rule |
|---|---|
| Log, alert, notify | Always automatic |
| Pause an agent, or block one action outside its contract | Automatic only where classified safe for that workflow at design time |
| Switch to a backup agent, tighten permissions | Automatic only where classified safe at design time |
| Revoke credentials, kill an agent, roll back actions | A person decides |
| Anything in a payment or safety-relevant workflow | A person decides, except log, alert and moving to the predefined safe state |

Prefer pause to kill: pausing holds the situation while a person decides.

## Feeding the security operations centre

AI monitoring should not be a separate island. Send AI events and monitor warnings into the security operations platform the organisation already uses, so analysts can correlate them with identity, endpoint and network signals. Give analysts runbooks for AI alerts, and make sure they know who owns each AI system ([Incident Response](incident-response.md)).

Define AI alert types and map them to the existing severity scale rather than creating a parallel one:

| Alert | Source | Typical severity | Response |
|---|---|---|---|
| Single guardrail block | Guardrails | Low | Log, aggregate, review weekly |
| Judge or monitor flag, single anomaly, model drift | Judge, monitoring agent, statistics | Medium | Triage within 4 hours |
| Prompt attack, data leaving, agent outside its boundary | Guardrails, egress, tool gateway | High | Triage within 1 hour |
| Confirmed breach or compromised agent | Any | Critical | Incident response now |

Some escalations need no analyst: for example, block a user after more than ten guardrail blocks in five minutes; disable the feature for a user after three high-severity flags in an hour; halt an agent that tries a tool outside its allow-list.

Give analysts short triage steps, because they are not AI specialists. For a prompt attack: capture the exact request and response; establish whether it got through (if it did, it is an incident: disable the endpoint and call the owner); check whether the technique is known (if not, pass it on so guardrails can be updated); never reproduce it in production.

Correlating an AI alert with a person usually means joining at least three sources: the gateway (key, token, IP address), the model provider (service identity, request ID) and the application (session and user). Propagate one request ID across all of them. Emit AI events in your existing log schema, for example:

```json
{
  "event_type": "ai_security",
  "timestamp": "2026-11-02T14:30:00Z",
  "severity": "medium",
  "category": "judge_flag",
  "request_id": "req-abc-123",
  "trace_id": "tr-7f3c",
  "user_id": "u-48213",
  "agent_id": "agent-refunds-01",
  "model": "provider/model-version",
  "judge_verdict": "policy_violation",
  "policy": "financial_advice_without_disclaimer",
  "risk_tier": "MEDIUM"
}
```

## Questions for the review

- Can the agent reach or change anything that monitors it, and would a gap in telemetry or a change to monitoring raise an alert?
- What is checked by rules, what by statistics, and what by a model, and why?
- Does the monitoring agent compare behaviour against a written expected behaviour, using evidence the agent cannot shape?
- Can the monitor act on anything? (The right answer is usually no.)
- Where a judge is used, is the application high risk, what does the judge decide, and what happens when it is unavailable or wrong?
- Who receives warnings, how quickly, and what are they expected to do?
- What are the measured false-alert and miss rates, and the cost?
- Which actions are checked against a system of record the agent cannot write to?
- Is the judge's accuracy measured against people from your own domain, and what are the numbers?
- Which automatic responses are allowed, and has each been checked to be safe mid-transaction?

!!! info "References"
    - [OWASP Top 10 for Agentic Applications (2026)](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/)
    - [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework)
    - [EU AI Act Article 14: Human oversight](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32024R1689)
    - [Zheng et al.: Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena (arXiv:2306.05685)](https://arxiv.org/abs/2306.05685)
    - [MITRE ATLAS](https://atlas.mitre.org/)
