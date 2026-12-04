---
title: Changing a Live AI System Without Stopping the Business
description: "How to keep an AI application serving the business while you patch it, change models, tighten controls and respond to incidents: separate change from release, gate on evaluations, roll out gradually, degrade rather than stop, and agree the risk budget with the business in advance."
---

# Changing a Live AI System Without Stopping the Business

!!! abstract "In one sentence"
    Make change routine and reversible (evaluate before release, roll out to a small share first, keep the previous version ready), design the service to degrade rather than stop, and agree with the business in advance how much risk and disruption each kind of change may cause.

Security wants the system changed: a patch, a tighter guardrail, a new model that fixes a weakness. The business wants it to keep serving customers. With AI the tension is sharper, because changes arrive more often (models retire, providers update, attacks change) and a change can alter behaviour in ways tests do not predict. The answer is not fewer changes. It is changes that are small, measured and easy to undo.

## The traditional control

Change management with approval boards and change windows. Test environments, release plans and rollback plans. Service level objectives agreed with the business, and business continuity plans for outages.

## What AI changes

- **Some change is not yours.** Providers update hosted models, retire versions on their own schedule, and change safety behaviour. If you use an alias such as "latest", behaviour can change with no release at your end.
- **Behaviour changes are not bugs you can test for exactly.** A new model version may answer slightly differently across thousands of cases. You need evaluation on representative data, not a pass or fail unit test.
- **Small changes have big effects.** A one-line prompt change or a new guardrail threshold can change refusal rates, tone or tool use across all traffic.
- **Security changes are urgent.** A new injection technique or a vulnerable component may need a change today, not at the next window.

## What to add

### 1. Separate deploying from releasing

Deploy the new version alongside the old one and switch traffic with a flag or routing rule. Releasing then becomes a configuration change that can be reversed in seconds, without a redeployment. This is what makes frequent change safe.

### 2. Gate every change on evaluations

Treat models, prompts, tool definitions and guardrail settings as code ([Automating Guardrail Changes](guardrails-as-code.md)):

- version them, and review changes;
- run an **evaluation suite** on every change: representative real tasks (with expected outcomes), known attacks, and known-benign cases that should not be blocked;
- compare with the current version and block the release if quality, safety or cost regresses beyond an agreed tolerance.

### 3. Roll out gradually

| Method | How it works | Good for |
|---|---|---|
| **Shadow** | The new version runs on real traffic, but its output is only logged, not used | Model changes, new guardrails: see the effect with no customer risk |
| **Canary** | A small share of traffic (say 1 to 5 percent) uses the new version, with automatic rollback if metrics breach | Most changes |
| **Blue/green** | Two full environments; switch all traffic, switch back if needed | Infrastructure and platform changes |
| **Feature flag by segment** | Turn the change on for internal users, then one customer group, then all | New capabilities and tools |

Watch the metrics that matter to both sides: task success, escalation rate, refusal and block rates, complaints, latency, cost, and security signals.

### 4. Pin models and plan their retirement

- Pin model versions rather than using aliases, so you choose when behaviour changes.
- Track each model's retirement date and start qualifying its successor months before ([Supply Chain](supply-chain.md)).
- Keep an approved fallback model from a different provider or family where the service is critical, already evaluated, so a provider outage or forced retirement is a routing change.

### 5. Degrade rather than stop

Design the service so that when something must change urgently, it can run in a reduced mode instead of going down ([Stopping](stopping.md)):

- turn off one tool or capability, not the whole assistant;
- switch from acting to suggesting: the agent drafts, a person sends;
- route to a fallback model or to human handling for one category of request;
- tighten a guardrail for one risky category while leaving the rest open.

Agree these modes with the business in advance, so the decision during an incident is "move to mode B", not a debate.

### 6. Agree a risk budget with the business

Borrow the site reliability idea of an error budget. Agree with the business owner, per system:

- the service levels the business needs, and how much disruption a security change may cause;
- which changes security may make without asking (for example, emergency guardrail rules and compensating controls), and which need the owner;
- the reduced modes and who may switch to them;
- how a security fix is weighed against a feature release when both need the same window.

This turns a recurring argument into a standing agreement, and gives the application owner the discretion and the information to make the call.

### 7. Keep an emergency lane

A fast path for security changes, with lighter approval but the same evaluation gate and gradual rollout, and a review afterwards. Emergency changes that skip evaluation are how a fix becomes the next outage.

## Questions for the review

- Can a new version be released and rolled back by configuration, without redeploying?
- Is every model, prompt, tool and guardrail change evaluated against real tasks, attacks and benign cases?
- How are changes rolled out, and what metrics trigger automatic rollback?
- Are model versions pinned, retirement dates tracked, and a fallback model qualified?
- What reduced modes exist, and who may switch to them?
- Is there an agreement with the business on which security changes can be made without asking?

!!! info "References"
    - [Google SRE Book: Embracing Risk (error budgets)](https://sre.google/sre-book/embracing-risk/)
    - [NIST SP 800-218: Secure Software Development Framework](https://csrc.nist.gov/pubs/sp/800/218/final)
    - [NIST AI Risk Management Framework (Measure and Manage)](https://www.nist.gov/itl/ai-risk-management-framework)
    - [ISO 22301: Business continuity management systems](https://www.iso.org/standard/75106.html)
