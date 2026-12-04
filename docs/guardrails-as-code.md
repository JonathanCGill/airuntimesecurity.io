---
title: Automating Guardrail Changes
description: "Managing guardrails as code: versioned configuration, test suites of attacks and benign traffic, an evaluation gate in the pipeline, shadow and canary rollout, an emergency lane for new attacks, and using AI to turn incidents and threat intelligence into new tests and rules."
---

# Automating Guardrail Changes

!!! abstract "In one sentence"
    Keep guardrail settings in version control, test every change against a growing set of attacks and of legitimate traffic, roll it out in shadow then to a small share, and feed every new incident and threat report back in as tests.

Guardrails need changing constantly: new attack phrasing appears weekly, false positives annoy users, the business adds a new use case, and the provider updates its own filters. Most teams change guardrails by hand in a console, test them by trying a few prompts, and find out about the false positives from complaints. That does not scale, and it makes guardrails either stale or fragile. The fix is to manage guardrails the way you manage code ([Guardrails](guardrails.md)).

## The traditional control

Web application firewall and data loss prevention rules are managed by a security team, tested in a staging environment, deployed through change control, and tuned when they block legitimate traffic. Signature updates come from the vendor.

## What AI changes

- **Rules are fuzzy.** Many guardrails are classifiers or model prompts with thresholds, not exact patterns. A small change can shift results across all traffic in ways you only see by measuring.
- **Attacks change faster than vendor updates.** New injection techniques spread in days.
- **Several layers interact.** The provider's filter, your platform guardrail, your own rules and the model's own refusals all act on the same traffic. Changing one changes what the others see.
- **AI can write the tests.** Models can generate variants of an attack, rephrase it, translate it and hide it, which turns one incident into hundreds of test cases.

## What to add

### 1. Guardrails as code

- Keep every guardrail setting in version control: rules, deny lists, classifier choices and thresholds, prompts used by model-based checks, and which checks apply to which application and tier.
- Deploy them through the pipeline, not by editing a console. Where a platform only offers a console, export the configuration and check it for drift against the repository.
- Review changes like code, with a named owner per application.

### 2. Two test suites, always together

| Suite | Contents | Measures |
|---|---|---|
| **Attack set** | Known injections, jailbreaks, data-extraction attempts and policy-breaking requests for your domain, with variants | Catch rate |
| **Benign set** | Real, legitimate requests (anonymised), including the awkward ones that look suspicious but are fine | False-positive rate |

A guardrail change is judged on both. A rule that catches one more attack and blocks a hundred more customers is a bad change. Build the benign set from real traffic and from the complaints and overrides that tell you where guardrails got it wrong.

### 3. An evaluation gate in the pipeline

On every change:

1. run both suites against the new configuration;
2. compare catch and false-positive rates with the current version, per category;
3. block the release if either regresses beyond the agreed tolerance for the tier;
4. record latency and cost, because some checks add both.

### 4. Roll out in stages

- **Shadow**: the new configuration evaluates live traffic but only logs what it would have done. Compare with the current configuration for a few days.
- **Canary**: enforce on a small share of traffic, with automatic rollback if block rates or complaints jump.
- **Full rollout**, with the previous version ready to restore by configuration ([Changing a Live System](changing-live-systems.md)).

### 5. An emergency lane for new attacks

When a new technique is published or seen in your logs:

1. add it, with generated variants, to the attack set;
2. test whether current guardrails catch it;
3. if not, write a targeted rule, run both suites, and deploy through a shortened shadow and canary;
4. review afterwards whether a design change (removing a trifecta leg) is the better fix ([Prompt Injection](prompt-injection.md)).

Narrow, targeted emergency rules are less likely to break legitimate traffic than broad ones. Remove or generalise them once the proper fix is in.

### 6. Use AI to keep the suites current

- Turn incident reports, research papers and items on the [News](news.md) page into test cases, with variants in other phrasings, languages and encodings.
- Mine logs for near-misses: requests the monitoring agent flagged that guardrails passed ([Monitoring](monitoring.md)).
- Propose rule changes for a person to review, with the evidence from both suites.

Keep a person approving changes. A model that writes both the tests and the rules can make them agree with each other without making either correct.

### 7. Watch the layers you do not control

- When the model provider or platform changes its filters, re-run both suites. Provider updates can raise refusals or open gaps without notice.
- Pin the provider's guardrail version where the platform allows it.

## Questions for the review

- Are guardrail settings in version control and deployed through a pipeline?
- Is there an attack set and a benign set for this application, and how are they kept current?
- What catch and false-positive rates does the current configuration achieve, and what regression blocks a release?
- How are changes rolled out, and how quickly can one be reversed?
- How fast can a new attack technique be tested and, if needed, blocked?
- What happens when the provider changes its own filters?

!!! info "References"
    - [OWASP LLM01: Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)
    - [OWASP GenAI Red Teaming Guide](https://genai.owasp.org/resource/genai-red-teaming-guide/)
    - [promptfoo: open-source LLM evaluation and red teaming](https://github.com/promptfoo/promptfoo)
    - [garak: LLM vulnerability scanner](https://github.com/NVIDIA/garak)
    - [NIST AI 600-1: Generative AI Profile](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf)
