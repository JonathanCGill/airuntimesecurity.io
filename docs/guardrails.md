---
title: "Guardrails: What They Catch and What They Miss"
description: "How to choose input and output guardrails for an AI system: start from the threats, enforce outside the model, measure false positives, and know what guardrails cannot catch."
---

# Guardrails: What They Catch and What They Miss

!!! abstract "In one sentence"
    Guardrails are fast filters that stop known-bad input and output; they are worth having, but they only catch what someone thought to describe, so they are the first layer, never the only one.

Guardrails are the control most teams reach for first and configure worst. The usual story: switch on everything the platform offers, block legitimate traffic, lose users' trust, then switch most of it off. This page is how to choose guardrails deliberately, so each one is there because a specific threat at a specific tier put it there, and how to be honest about what they will miss.

## The traditional control

Input validation and output encoding are among the oldest controls in application security. You validate what comes in against what you expect, and you make sure what goes out cannot be misinterpreted downstream. Web application firewalls and data loss prevention apply the same idea at the boundary.

## What AI changes

- **The input is natural language.** There is no schema to validate against. A malicious request can be reworded, translated, encoded, split across turns, or hidden in an image.
- **Instructions arrive inside data.** The attack is often not in what the user typed but in a document, web page or tool result the model reads. An input filter on the user's message never sees it.
- **The output can be an action.** When a model's output becomes a tool call, a database write or an email, output validation is no longer about formatting. It is about whether the action should happen.
- **Filters can be learned.** Attackers test against the same public models and platform filters you use.

## What to add

### Start from threats and tier, not the feature list

Take the threats from your [threat model](threat-modelling.md) and the tier from your [risk classification](risk-tiers.md). For each threat, write one line: *threat, control, where it is enforced, how strict*. If the only enforcement point you can name is "the system prompt tells the model not to", it is not yet a control.

### Use both input and output guardrails

| | Input guardrails | Output guardrails |
|---|---|---|
| **Job** | Stop bad things reaching the model | Stop bad things reaching the user, a tool or a downstream system |
| **Catches** | Known injection patterns, jailbreak attempts, out-of-scope requests, oversized input | Personal data, secrets, policy breaches, malformed or out-of-range actions |
| **If missing** | The model is pushed off course more often | A model that was pushed off course reaches the world |

At HIGH tier and above, never rely on input filtering alone. Injection techniques change faster than input filters, and the output check is what stands between a manipulated model and the consequence.

### Turn things on in order of value

1. **Logging first.** You cannot tune what you cannot see. Record inputs, outputs, guardrail decisions and tool calls ([Logging](logging.md)).
2. **The few filters that matter most:** personal data and secrets detection on output, injection detection on input, and topic or scope limits.
3. **Schema and parameter validation wherever output drives an action.** A tool that writes should accept only well-formed, in-range parameters, checked in code, not by the model.
4. **Anything more in shadow mode first.** Let new filters evaluate without blocking until you know their false-positive rate.

### Choose the right kind of guardrail

These are categories, not product recommendations.

| Category | Good at | Watch out for |
|---|---|---|
| **Deterministic filters**: patterns, deny lists, schema validation | Fast, explainable, cheap; structured checks and known patterns | Easily bypassed by rewording |
| **Small classifier models** trained for one job | Fuzzy categories such as injection attempts or toxicity | Need calibration, add latency, drift over time |
| **Intent classifiers** (sometimes called a semantic firewall) | Recognising a known-bad *intent* even when reworded or translated | Only know the intents they were trained on |
| **Policy engines** | Deterministic decisions about who may do what, outside the model | Only as good as the policy |
| **Platform-managed guardrails** from the model or cloud provider | Fast to adopt, maintained for you | Check their coverage against *your* threats, not the vendor's list |

Most teams should build only the thin layer that encodes their own policy, and use managed or dedicated components for the rest.

### Measure both catch rate and false-positive rate

A guardrail so tight that staff route around the system, or customers abandon it, has reduced security. Track both numbers. Tune to the tier: a LOW-tier FAQ assistant should lean towards letting traffic through; a CRITICAL action should lean towards blocking.

### Treat model output as untrusted input downstream

Whatever a model produces can carry an attacker's text, so any system that consumes it must handle it the way it would handle input from the internet. This is a separate risk from injection into the model: it is injection **from** the model into whatever comes next.

- **Encode for the destination.** Escape output before rendering it in a web page, to prevent cross-site scripting. Render Markdown safely, without external images or raw HTML.
- **Never build queries or commands by string.** Use parameterised queries for SQL, argument lists for commands, and never pass model output to `eval`, a shell, or a template engine that executes expressions. A [self-hosted AI gateway shipped a CVSS 9.9 flaw](news.md#2026-10-02-gitlabs-self-hosted-ai-gateway-ships-a-cvss-99-and-it-is-template-injection) of exactly this kind.
- **Validate structured output** against a strict schema before acting on it, and reject anything that does not fit.
- **Check URLs and file paths** the model produces against allow-lists before fetching or opening them.

### Refuse without explaining the control

When a guardrail or limit blocks something, say that the action is not permitted and stop. Do not let the model explain which control fired or why: helpfulness training pushes models to justify refusals, and a justification about a control is a description of it. Attackers have found hidden parameters and bypasses by asking a model, repeatedly, why it refused. Keep refusals and error messages generic ([Frameworks and Regulation](frameworks-and-regulation.md#transparency-without-handing-attackers-a-map)).

### Decide what happens when the guardrail fails

Every guardrail is a service that can be slow, down or wrong. Decide in advance whether it fails open (traffic passes, other layers carry the load) or closed (traffic stops). Internal, low-consequence systems can usually fail open; customer-facing and high-consequence systems should fail closed. See [Stopping an Agent and Falling Back Safely](stopping.md).

## What guardrails will miss

Be explicit about this in any design review:

- **Novel attacks.** A guardrail recognises what it has seen described. A new phrasing, encoding or delivery route gets through until someone adds it.
- **Indirect injection** that arrives in a document or tool result the input filter never inspects.
- **Fluent, confident, wrong answers.** A response can pass every filter and still be false, or be a plausible but harmful recommendation.
- **Misuse of permitted actions.** An agent that uses an allowed tool for the wrong purpose produces nothing a content filter recognises.
- **Slow, distributed misbehaviour** across many requests, each of which looks fine on its own.

That is why guardrails are layer one of four ([Principle 5](principles.md#p5)). What they miss is the job of [design against injection](prompt-injection.md), [limits on what the agent can do](limiting-agents.md), [monitoring](monitoring.md), and [the ability to stop it](stopping.md).

## Keeping them current

Guardrails go stale as attacks change and as the business changes. Manage them as code, test every change against both attacks and legitimate traffic, and roll changes out in stages: see [Automating Guardrail Changes](guardrails-as-code.md).

## Questions for the review

- Wherever model output reaches a browser, query, command or template, is it encoded, parameterised or validated in code?
- Which threats does each guardrail address, and at what tier depth?
- Is there an output check wherever model output becomes an action, enforced in code rather than in the prompt?
- What is the measured false-positive rate, and who owns tuning it?
- What does each guardrail do when it is unavailable: fail open or fail closed?
- What does the design rely on to catch what the guardrails miss?

!!! info "References"
    - [OWASP Top 10 for LLM Applications 2025](https://genai.owasp.org/resource/owasp-top-10-for-llm-applications-2025/)
    - [OWASP LLM01: Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)
    - [OWASP AI Exchange](https://owaspai.org/)
    - [NIST AI 600-1: Generative AI Profile](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf)
