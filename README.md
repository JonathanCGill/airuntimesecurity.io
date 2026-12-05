# AI Runtime Security

**Practical AI security for security reviewers and architects.** Read it at [airuntimesecurity.io](https://airuntimesecurity.io/).

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=flat-square)](https://opensource.org/licenses/MIT)

## The question this site answers

As a security reviewer or architect, how do you secure AI that performs complex tasks, at high speed, with real-world impact, when you have limited time to make a decisive and accurate risk-based call? How do you prevent, detect and respond? Which traditional controls do you need, and how do you build on them?

## The short answer

- **Build on the controls you already run.** Most AI failures in the news were traditional failures first: an over-scoped token, an overshared file, a secret in a config file.
- **Contain AI with infrastructure, not instructions.** Write down what the system is for, and let that purpose set its access, tools and skills, enforced where the model cannot reach.
- **Record everything, and let AI watch.** Monitoring agents read logs across agents and applications and warn when behaviour does not match intent. Judges, which decide, are kept for high-risk applications.
- **Keep a person who can stop it,** and a safe state to fall back to.
- **Use AI on your side** to review designs, draft threat models and find the regulation that applies.

## What is on the site

About thirty pages covering the key topics of the main AI security frameworks (OWASP, NIST, the UK AI Cyber Security Code of Practice, Google SAIF, MITRE ATLAS) in one place, built around [eleven principles](docs/principles.md). Start with [assessing a design end to end](docs/assessment.md) or [the architect's checklist](docs/checklist.md); the [framework coverage map](docs/coverage.md) shows where each framework item is covered.

| Start | Prevent | Detect and respond | Apply |
|---|---|---|---|
| [Principles](docs/principles.md), [Assessing a design](docs/assessment.md), [Checklist](docs/checklist.md) | [Traditional controls](docs/traditional-controls.md) | [Logging](docs/logging.md) | [Worked examples](docs/worked-examples.md) |
| [The 30-minute review](docs/review.md) | [Limiting agents](docs/limiting-agents.md) | [Monitoring agents and judges](docs/monitoring.md) | [Using AI as a reviewer](docs/ai-for-reviewers.md) |
| [Risk tiers](docs/risk-tiers.md) | [Prompt injection](docs/prompt-injection.md) | [Stopping and falling back](docs/stopping.md) | [Frameworks and regulation](docs/frameworks-and-regulation.md) |
| [Threat modelling](docs/threat-modelling.md) | [Guardrails](docs/guardrails.md) | [Incidents and testing](docs/incident-response.md) | [About and maturity](docs/about.md) |
| | [Data](docs/data.md), [Agent identity](docs/agent-identity.md), [Supply chain](docs/supply-chain.md), [People](docs/people.md), [Predictive models](docs/classic-ml.md) | | [Framework coverage map](docs/coverage.md) |

**Build and operate:** [SaaS, copilots, platforms or self-hosted](docs/deployment-models.md), [Architecting AI on cloud platforms](docs/cloud-architecture.md), [Validating designs with AI](docs/design-validation.md), [Automating guardrail changes](docs/guardrails-as-code.md), [Changing a live system](docs/changing-live-systems.md), [Defending at machine speed: patching and post-quantum cryptography](docs/defending-at-speed.md).

Plus the [News](docs/news.md) page, updated continuously with AI security incidents and research, and the [Incident Register](docs/incidents.md).

## The earlier framework

Until December 2026 this repository published the AIRS framework and MASO (Multi-Agent Security Operations), and a companion site covered design-time security. Both have been consolidated here. The specific detail a reviewer needs has been folded into the current pages, and old URLs redirect to the page that now covers the topic. The earlier content is kept, unmaintained and unpublished, in [`archive/airs-and-maso/`](archive/airs-and-maso/README.md) for anyone who clones the repository.

## Maturity

The guidance draws on established practice and public work by OWASP, NIST, Meta, Google DeepMind and others, and has been checked retrospectively against public incidents. It has not been validated in a measured deployment, and it is not a certification or compliance framework. See [About and maturity](docs/about.md).

## Building locally

```bash
pip install "mkdocs>=1.6,<2" "mkdocs-material[imaging]" mkdocs-git-revision-date-localized-plugin mkdocs-redirects
mkdocs serve
```

## Author and feedback

[Jonathan Gill](docs/about.md). Feedback to [feedback@airuntimesecurity.io](mailto:feedback@airuntimesecurity.io). This is a personal project, not affiliated with any employer. Licensed under MIT.
