---
title: "Predictive Models: Fraud, Credit and Detection"
description: "Security for predictive machine learning models such as fraud scoring, credit decisions and threat detection: evasion, poisoning through feedback loops, model extraction and privacy attacks, with the controls an architect should expect."
---

# Predictive Models: Fraud, Credit and Detection

!!! abstract "In one sentence"
    Predictive models face attackers who probe them to find the way past, poison the data they learn from, copy them through their outputs, or extract the personal data they were trained on, so limit and watch who can query them, return as little as possible, protect the training and feedback data, and test them against an adversary, not just for accuracy.

Most of this site is about language models and agents. In many organisations, though, the AI with the most direct consequences is older and quieter: the fraud model that approves or blocks payments, the credit model, the anti-money-laundering model, the model that decides which security alerts a person sees. These are attacked differently, by people with a strong financial motive and plenty of chances to try.

## The traditional control

Model risk management: models are inventoried, validated independently before use, monitored for performance, and reviewed periodically. In banking this is a long-standing supervisory expectation. Access to models and training data is controlled like any other sensitive system.

## What AI changes

Model risk management was built to catch models that are wrong. Adversarial machine learning is about models that are **made** wrong, or used against you, by someone who is trying:

- **Evasion**: the attacker adjusts inputs until the model gives the answer they want. A fraudster splits a payment, changes timing or merchant, and learns what passes.
- **Poisoning**: the attacker influences what the model learns. Fraud models retrain on labels from disputes and investigations; an attacker who builds a "good" history, or influences labels, shifts the boundary.
- **Model extraction**: the attacker queries the model enough to copy it, or learns its decision boundary well enough to evade it offline.
- **Privacy attacks**: the attacker infers whether a person's record was in the training data (membership inference), or reconstructs training data from the model (inversion).
- **Supply chain**: pre-trained models and libraries from public sources can carry backdoors or code that runs on load ([Supply Chain](supply-chain.md)).

## What to add

| Attack | Controls |
|---|---|
| **Evasion** | Rules and limits alongside the model, so one weakness is not enough; monitor for inputs clustering just below thresholds; vary or delay feedback so attackers cannot learn quickly; adversarial testing before release |
| **Poisoning** | Provenance and access control for training data and labels; review where labels come from and who can influence them; hold out a trusted, fixed test set and compare every retrained model against it; human approval before a retrained model goes live |
| **Extraction** | Authenticate and rate-limit query access per identity; return a decision rather than a precise score where possible; detect query patterns that map the boundary (many near-identical queries, systematic variation) |
| **Privacy attacks** | Minimise personal data in training; restrict who can query; return coarse outputs; consider privacy-preserving training (for example differential privacy) where the data is sensitive and the model is widely exposed |
| **Supply chain** | Approved sources, safe file formats, hashes and scanning for model artefacts; inventory every model in production |

### Monitor in production, for attack as well as drift

- Track input distributions, score distributions and outcomes. A sudden change can be drift or an attack; investigate either way.
- Watch for **probing**: one identity or a group of related identities sending many queries that vary systematically.
- Compare the model's decisions with outcomes that arrive later (chargebacks, defaults, confirmed fraud).
- Run a challenger model or rules in parallel, so a degrading champion is noticed.

### Fit it into model risk management

Add adversarial questions to model validation: how would someone evade this model, poison it, or copy it, and what limits that? Make the model's exposure (who can query it, how often, what they get back) part of the validation record, because a model that is safe behind an internal batch process may not be safe behind a public API.

### Language models have these risks too

A fine-tuned or proprietary language model can be probed to extract its behaviour or training data in the same way. The same controls apply: authenticated, rate-limited access, monitoring for systematic probing, and care about what personal data goes into fine-tuning ([Data](data.md)).

## Questions for the review

- Which predictive models make or influence consequential decisions, and are they in the model inventory?
- Who can query each model, how often, and what do they get back: a decision, a score, or an explanation?
- Where do training labels come from, and could an attacker influence them?
- Is every retrained model compared against a trusted test set and approved before going live?
- Is probing detected, and are rules or limits in place alongside the model?
- Has the model been tested against evasion by someone trying to beat it?

!!! info "References"
    - [NIST AI 100-2 E2025: Adversarial Machine Learning, A Taxonomy and Terminology of Attacks and Mitigations](https://csrc.nist.gov/pubs/ai/100/2/e2025/final)
    - [MITRE ATLAS](https://atlas.mitre.org/)
    - [Federal Reserve SR 11-7: Guidance on Model Risk Management](https://www.federalreserve.gov/supervisionreg/srletters/sr1107.htm)
    - [OWASP Machine Learning Security Top 10](https://owasp.org/www-project-machine-learning-security-top-10/)
    - [OWASP AI Exchange](https://owaspai.org/)
