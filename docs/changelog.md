# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Changed
- **Earlier framework moved out of the site.** The earlier pages, their images and PDFs, the control audit, the MAS TRM crosswalk, the build hooks for control priorities and archive banners, the PDF build, the catalog script and the reference Python SDK (code, tests, examples and `pyproject.toml`) now live unpublished in the repository archive (see [About](about.md#the-earlier-framework)). Before that, the specific detail reviewers need was folded into the current pages, the incident tracker became `incidents.md`, and News verdicts were relinked to the sections that describe each control. Old URLs redirect to the current page for the topic.
- Every page now uses the home page's warm paper background. Material's default scheme had been resetting documentation pages to white. Diagrams are framed as cards on the paper.

### Added
- **Assessing an AI Design End to End** (`assessment.md`). A complete assessment in five stages: frame (with what changes when the model is in your cloud, a provider's cloud or SaaS, or on a local server), map the nine integration points, check prevent, detect and respond at each, assess the foundations, then rate findings and decide, with a report template. New diagram `ai-integration-points.svg`. Now the home page's main entry point.
- **Coverage of the main frameworks in one place.** New pages: `checklist.md` (one checklist of best practice by lifecycle stage and tier, tagged with OWASP LLM, OWASP Agentic and UK Code items), `coverage.md` (every item of the OWASP LLM and Agentic Top 10s, the UK AI Cyber Security Code of Practice, NIST AI RMF, NIST AI 100-2, Google SAIF and MITRE ATLAS, mapped to the page that covers it), `people.md` (shadow AI, deepfake fraud, over-trust and approval fatigue, training by group, transparency to users) and `classic-ml.md` (evasion, poisoning, extraction and privacy attacks on fraud, credit and detection models). New sections: output handling in `guardrails.md`, messages between agents in `agent-identity.md`, AI-written code in `supply-chain.md`, privacy and end of life in `data.md`, computer-use agents in `limiting-agents.md`, and agents that go rogue in `monitoring.md`.
- **SaaS, Copilots, Managed Platforms or Self-Hosted** (`deployment-models.md`). Explains how the same AI risks fall to different owners when AI is consumed inside SaaS, through copilots, on managed platforms such as Amazon Bedrock, or self-hosted, with a responsibility table, a five-step method for setting the posture per use case, and a new diagram `ai-deployment-models.svg`.
- **Build and operate section, five pages.** `cloud-architecture.md` (AI gateway and model router, tool gateway, identity, network and logging on cloud platforms, with a new reference architecture diagram `ai-cloud-reference-architecture.svg`), `design-validation.md` (design manifests, policy as code, an AI reviewer in the pipeline, checking the running system against the approved design, simulated attacks), `guardrails-as-code.md` (versioned guardrails, attack and benign test suites, staged rollout, an emergency lane), `changing-live-systems.md` (evaluation gates, shadow and canary rollout, model pinning and retirement, degraded modes, a risk budget agreed with the business), and `defending-at-speed.md` (securing infrastructure and applications against attackers' AI agents, exploitation-led patching including AI components, and post-quantum cryptography migration). The design automation section of `ai-for-reviewers.md` now points to `design-validation.md`.

### Changed
- **Site consolidated into about twenty pages for security reviewers and architects.** The site now answers one question: how to secure AI that performs complex tasks at speed with real-world impact, when you have limited time to make the call. New pages: `principles.md` (eleven principles), `review.md`, `traditional-controls.md`, `threat-modelling.md`, `guardrails.md`, `prompt-injection.md`, `limiting-agents.md`, `agent-identity.md`, `data.md`, `supply-chain.md`, `logging.md`, `monitoring.md`, `stopping.md`, `incident-response.md`, `risk-tiers.md`, `frameworks-and-regulation.md`, `worked-examples.md`, `ai-for-reviewers.md`, `about.md` and a new home page. The design-time material from *AI Secured by Design* (lethal trifecta, Rule of Two, injection design patterns, design assurance) is merged in.

## Before December 2026

The change history of the earlier framework is kept with the earlier content in the repository archive. See [About](about.md#the-earlier-framework).
