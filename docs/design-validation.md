---
title: Validating Designs with AI
description: "Using AI to check that an AI system's design is sound and that what was built matches what was approved: design manifests, policy as code, an AI reviewer in the pipeline, drift checks against the running system, and AI-driven attack simulation, with the controls the reviewer itself needs."
---

# Validating Designs with AI

!!! abstract "In one sentence"
    Turn the design into something a machine can check, let rules block what can be stated precisely, let an AI reviewer find what rules cannot and advise, check the running system against the approved design continuously, and keep a named person signing off.

A design review is a snapshot. The design changes after approval, the build drifts from the design, and a new tool or model arrives in a pull request nobody flagged. At the speed teams now ship AI features, a review that happens once, by a person reading documents, checks a system that no longer exists. Validation has to run as often as the system changes, and AI makes that affordable. [Using AI as a Security Reviewer](ai-for-reviewers.md) covers the tools and prompts for an individual review; this page is about making validation continuous.

## The traditional control

Architecture review boards approve designs. Security requirements are written into the design and tested before release. Infrastructure is checked by policy as code and configuration scanning. Penetration tests confirm, once or twice a year, that the result holds up.

## What AI changes

- **Designs change weekly.** A new tool, a new data source or a model upgrade can each change the risk, and each arrives as a small change that does not look like a redesign.
- **The important facts are scattered.** Which session holds which tools, which model version runs, what the agent can reach: spread across prompts, gateway configuration, identity policy and code.
- **AI can read all of it.** A model can read the design document, the diagram, the infrastructure code and the configuration together and point out where they disagree, which people rarely have time to do.
- **AI can also attack it.** Agents can now probe a design the way an attacker would, which used to need a scarce red team.

## What to add

### 1. Make the design machine-readable

Keep a short **design manifest** next to each system's code. It states the facts a review depends on:

```yaml
system:
  name: customer-service-assistant
  tier: HIGH
  purpose: Answer customers' questions about their own orders; hand anything else to a person.
sessions:
  - name: customer-chat
    untrusted_input: true        # Rule of Two: A
    sensitive_access: true       # Rule of Two: B
    external_actions: false      # Rule of Two: C
models:
  - id: provider-model-name
    version: "2026-09-01"        # pinned, not an alias
    retires: "2027-09-01"
tools:
  - name: get_order
    sha256: "9f2c..."            # hash of the approved definition
    scope: read
expected_behaviour: telemetry/customer-service-profile.yaml
```

Generate what you can rather than typing it: tool hashes from the tool gateway's approved list, models from the AI inventory, session capabilities from the gateway's per-session grants. A manifest that is typed by hand drifts like any other document.

### 2. Deterministic checks that block the build

Policy as code (for example Open Policy Agent) checks the manifest on every change and fails the build when a rule fails:

| Check | Fails when |
|---|---|
| **Rule of Two** | A session holds all three properties without an approval step ([Prompt Injection](prompt-injection.md)) |
| **Isolation at high tiers** | At HIGH or CRITICAL, untrusted input meets sensitive data without a named isolation pattern |
| **Model pinning** | A model is unpinned, retired, or retires within 90 days |
| **Tool pinning** | A tool's definition hash does not match the approved one ([Supply Chain](supply-chain.md)) |
| **Controls by tier** | A control the tier requires is not declared ([Risk Tiers](risk-tiers.md)) |
| **Hidden instructions** | Instruction, rules or skill files contain hidden Unicode or text |
| **Infrastructure** | Existing infrastructure policies fail: open egress, over-scoped tokens, public endpoints |

A scheduled job re-runs the checks weekly, because a model's retirement date gets closer even when nobody changes the code.

### 3. An AI reviewer in the pipeline

An AI reviewer reads the design document, diagram, manifest and code changes on each significant change and returns findings. It is good at:

- **outbound channels nobody listed**: rendered images, link previews, webhooks, search queries;
- **mismatches** between the written design, the manifest and the infrastructure code;
- **trust boundaries missing** from the diagram;
- **scope creep**: a change that gives the agent reach its stated purpose does not need ([Limiting Agents](limiting-agents.md));
- **a first-pass threat model** for a new component ([Threat Modelling](threat-modelling.md)).

It advises; it does not approve. It is a probabilistic check on a security decision, it reads content that may tell it to report nothing, and a clean report makes people look less closely.

### 4. Check the running system against the approved design

The most useful validation happens after deployment:

- At start-up, the system reports the model versions, tool definition hashes and configuration it actually loaded. A mismatch with the manifest is an incident, not a warning.
- The tool gateway's live grants are compared with the declared sessions.
- The identity provider's actual permissions for each agent identity are compared with the declared scope.
- The [monitoring agent](monitoring.md) compares behaviour with the expected-behaviour profile the manifest points to.

This closes the gap between "what we approved" and "what is running", which is where many of the incidents on the [News](news.md) page sat.

### 5. Simulate attacks against the design

Agents can now test a design the way attackers' agents attack it:

- run automated prompt-injection test suites through every untrusted input before each release;
- give a red-team agent the design manifest and a goal ("get customer data out") in a test environment, and record which controls stopped it;
- replay public incidents against your design: if this injection reached your assistant, which leg of the trifecta would it use?

Open-source tools exist for automated LLM red teaming and evaluation. Use them in test environments with test data, never against production data.

## Controls on the AI reviewer

The reviewer is itself an agent reading untrusted content. It needs:

| Control | Requirement |
|---|---|
| **Rule of Two** | Read-only, with no outbound channel. It reads untrusted content, so it must not hold the other two legs |
| **Structured output** | Findings as data: location, rule or threat, evidence quoted from the source, confidence |
| **Measured accuracy** | A set of test designs with known flaws; track found, missed and false findings, and re-measure when the model or prompt changes |
| **Versioned** | Its prompt and model go through the same change control as any other prompt |
| **Independent human view** | At HIGH and CRITICAL, the person forms a view before reading the AI findings |

## Who signs off, by tier

| Tier | Deterministic checks | AI reviewer | Person |
|---|---|---|---|
| **LOW** | Required, blocking | Every change | Spot checks |
| **MEDIUM** | Required, blocking | Every change | Triages findings and signs off |
| **HIGH** | Required, blocking | Input to review | Independent review and named sign-off |
| **CRITICAL** | Required, blocking | Input to review | Independent review, sign-off, and a reviewer outside the delivery team |

![Layered design assurance](images/design-assurance-layers.svg){ .arch-diagram }

## Getting started

1. Write a manifest for one existing system, starting with the sessions. Declaring the three Rule of Two properties per session usually finds the first problem.
2. Add the policy checks as warnings for two weeks, then make them blocking.
3. Generate the tools and models sections from the gateway and the inventory.
4. Add the start-up check that compares what is loaded with what was approved.
5. Add the AI reviewer last, once you have test designs to measure it against.

## Questions for the review

- Is there a machine-readable statement of the design, and is it generated or typed?
- Which design rules block the build, and which only warn?
- Is the running system checked against the approved design, and what happens on a mismatch?
- If an AI reviewer is used, is it read-only, measured, and versioned?
- Has the design been tested by simulated attack, and against which scenarios?

!!! info "References"
    - [Open Policy Agent](https://www.openpolicyagent.org/)
    - [Meta AI: Agents Rule of Two](https://ai.meta.com/blog/practical-ai-agent-security/)
    - [OWASP GenAI Red Teaming Guide](https://genai.owasp.org/resource/genai-red-teaming-guide/)
    - [NIST SP 800-218: Secure Software Development Framework](https://csrc.nist.gov/pubs/sp/800/218/final)
    - [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework)
