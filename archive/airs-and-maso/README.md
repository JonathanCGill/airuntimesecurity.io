---
title: Archive
description: "The earlier version of this site: the AIRS framework, MASO (Multi-Agent Security Operations), insights, infrastructure controls and supporting material, kept unmaintained in the repository."
---

# Archive

This is the earlier version of the site, as it stood in December 2026: the **AI Runtime Security (AIRS)** framework, **MASO (Multi-Agent Security Operations)**, insights, infrastructure controls and supporting material. It is **not maintained**, is not part of the published site, and may contradict the current guidance in places. It is kept in the repository for anyone who wants the detail:

```bash
git clone https://github.com/JonathanCGill/airuntimesecurity.io.git
cd airuntimesecurity.io/archive/airs-and-maso
```

The pages are Markdown and read directly on GitHub or in any editor. Links between archived pages, and to the images and PDFs in `images/` and `downloads/`, resolve within this folder. Links to the current guidance point into `docs/`.

Also here: `MASO-CONTROL-AUDIT.md` (the control index), `maso-mas-trm.md` (the MAS TRM crosswalk), `CHANGELOG-before-2026-12.md` (the change history of the framework), `sdk-package/` (the reference Python SDK: code, tests, examples and `pyproject.toml`), and `tooling/` (the build hooks, PDF config and catalog script the old site used; they are kept for reference and are not wired into anything).

The current guidance starts at [the home page](../../docs/README.md) and [the principles](../../docs/principles.md).

## What is here

| Section | What it contains |
|---|---|
| [Old home page](old-home.md) | The previous landing page for the AIRS framework |
| [MASO](maso/README.md) | Multi-Agent Security Operations: control domains, tiers, essentials, red-team playbook, threat intelligence, stress tests |
| [Incident tracker](maso/threat-intelligence/incident-tracker.md) | Public AI incidents mapped to controls |
| [Core](core/README.md) | The single-system framework: risk tiers, controls, judge assurance, PACE sections, checklist |
| [ASO](aso/index.md) | The single-agent view of the framework |
| [Insights](insights/README.md) | Essays on why runtime security matters: guardrails, containment, MCP, memory, supply chain |
| [Infrastructure](infrastructure/README.md) | Infrastructure controls, agentic controls, policy templates and standard mappings |
| [Extensions](extensions/technical/README.md) | Technical deep dives, templates, worked examples and regulatory alignment |
| [Strategy](strategy/README.md) | Use-case selection, maturity, business alignment |
| [Stakeholders](stakeholders/README.md) | Guidance by role |
| [SDK](sdk/README.md) | The reference SDK documentation |

## Where the ideas went

| Earlier material | Now covered by |
|---|---|
| Three-layer pattern, ASO, MASO principles | [Principles](../../docs/principles.md) |
| Risk tiers and control selection | [Risk Tiers](../../docs/risk-tiers.md) |
| Guardrails, practical guardrails | [Guardrails](../../docs/guardrails.md) |
| Agentic task mandate, objective intent, execution control, formal verification | [Limiting What an Agent Can Do](../../docs/limiting-agents.md) |
| Identity and access, IAM governance, delegation chains, NHI lifecycle | [Agent Identity](../../docs/agent-identity.md) |
| Data protection, RAG security, memory and context | [Data](../../docs/data.md) |
| Supply chain, MCP | [Supply Chain](../../docs/supply-chain.md) |
| Observability, expected telemetry, Comoverlay | [Logging](../../docs/logging.md) and [Monitoring](../../docs/monitoring.md) |
| Model-as-judge, judge assurance, anomaly detection, SOC integration | [Monitoring Agents and Judges](../../docs/monitoring.md) |
| PACE resilience, circuit breakers, kill switch | [Stopping](../../docs/stopping.md) |
| Incident response, red-team playbook | [Incident Response](../../docs/incident-response.md) |
| Regulatory mappings | [Frameworks and Regulation](../../docs/frameworks-and-regulation.md) |
| Maturity, validated against, glossary | [About](../../docs/about.md) |

!!! info "References"
    - [Current principles](../../docs/principles.md)
    - [Source repository on GitHub](https://github.com/JonathanCGill/airuntimesecurity.io)
