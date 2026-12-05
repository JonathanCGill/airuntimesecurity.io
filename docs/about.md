---
title: About, Maturity and Terms
description: "Who writes this site, how mature the guidance is and how much weight to put on it, the terms it uses, and where to find the earlier AIRS and MASO frameworks."
---

# About, Maturity and Terms

!!! abstract "In one sentence"
    This is one practitioner's guidance, checked against public incidents but not validated in a measured deployment, written to help security reviewers and architects make faster, better calls on AI systems.

## The author

<div style="float: right; margin: 0 0 1em 1.5em; max-width: 120px;">
  <img src="../images/Jonathan%20Gill.jpg" alt="Jonathan Gill" style="border-radius: 8px; width: 100%;">
</div>

**Jonathan Gill** is a cybersecurity practitioner with over 30 years in information technology and more than 20 in enterprise security, now focused on the security of generative and agentic AI in regulated environments. His day job is assessing AI solutions, designing AI security controls and defining guardrails for cloud AI platforms in a major financial institution. Earlier roles include head of cybersecurity consulting and penetration testing, security architecture, and security engineering at one of the UK's first online banks.

He holds CISSP and CCSP certifications and a BSc (Hons) in Information Technology from The Open University.

- **GitHub**: [@JonathanCGill](https://github.com/JonathanCGill)
- **LinkedIn**: [Jonathan Gill](https://www.linkedin.com/in/jonathancgill/)
- **Feedback**: [feedback@airuntimesecurity.io](mailto:feedback@airuntimesecurity.io)

This is a personal project. It is not affiliated with, endorsed by, or representative of any employer or other organisation.

## Who the site is for

Security reviewers and architects who have to make a risk-based call on an AI system, often with little time, where the AI performs complex tasks at speed with real-world consequences. The site answers four questions:

- How do I **prevent** harm: what traditional controls are needed, and what to add for AI?
- How do I **detect** it when prevention fails?
- How do I **respond**: stop it, fall back, investigate?
- How do I use **AI to help me** do all of this faster?

## How mature this is

Be clear-eyed about the weight to put on this guidance:

- **The principles draw on established practice**: least privilege, zero trust, logging, resilience planning, system safety analysis, and the published AI security work of OWASP, NIST, Meta, Google DeepMind, Simon Willison and others. The references on each page say where.
- **They have been checked against public incidents, retrospectively.** The [News](news.md) page and the [Incident Register](incidents.md) ask whether the controls would have prevented or contained each incident. That shows the controls address real attack patterns. It does not prove they work in your environment.
- **They have not been validated in a measured deployment.** There is no study showing these controls reduce incidents by a known amount. Treat the guidance as a well-reasoned starting point, not a proven standard.
- **They are not a certification or a compliance framework.** Use your organisation's framework and the applicable regulation first ([Frameworks and Regulation](frameworks-and-regulation.md)).

## The earlier framework

Until December 2026 this site published the **AI Runtime Security (AIRS)** framework and its multi-agent extension, **MASO (Multi-Agent Security Operations)**, with numbered controls across eleven domains and three autonomy tiers. A companion site, *AI Secured by Design*, covered design-time security.

The two have been merged into this site and cut down to about thirty pages, built around principles rather than a framework of its own. The reasoning: an architect will use their own organisation's framework and the regulation where they operate before any external one, and has no time to read a dozen published frameworks. So the site covers the key topics those frameworks share in one place, in practical terms, and points to them as references. The [Framework Coverage Map](coverage.md) shows where each framework item is covered, and [The Architect's Checklist](checklist.md) turns them into one list.

The specific detail a reviewer needs from the earlier pages, such as credential lifetimes, delegation rules, monitoring profiles, threat descriptions and the incident record, has been folded into the current pages. Old URLs redirect to the page that now covers the topic.

The earlier framework is no longer published, but it is kept, unmaintained, in the repository under `archive/airs-and-maso/`: the MASO control domains, tiers, red-team playbook and threat intelligence, the AIRS core pages, insights, infrastructure controls, the PDFs, the change history, and the reference Python SDK with its code, tests and examples (`sdk-package/`). If you want it, clone the repository:

```bash
git clone https://github.com/JonathanCGill/airuntimesecurity.io.git
cd airuntimesecurity.io/archive/airs-and-maso
```

The pages are Markdown and read directly on GitHub or in any editor. Start with `README.md` in that folder, which maps the earlier material to the current page that covers it.

## Terms used on this site

**Agent**
:   An AI system that decides its own next steps and acts through tools, rather than only producing text for a person.

**Circuit breaker**
:   A mechanism outside the AI stack that stops or reroutes an AI system ([Stopping](stopping.md)).

**Fail open / fail closed**
:   What a control does when it is unavailable: let traffic through, or stop it.

**Guardrail**
:   A fast filter on input or output that stops known-bad content ([Guardrails](guardrails.md)).

**Judge**
:   A model that **decides**: approves, blocks or gates an action. Kept for high-risk applications ([Monitoring](monitoring.md#judges-for-high-risk-applications)).

**Lethal trifecta**
:   Private data, untrusted content and an outbound channel in one system: the combination that turns prompt injection into a breach ([Prompt Injection](prompt-injection.md)).

**MCP (Model Context Protocol)**
:   An open protocol for connecting AI applications to tools and data through servers.

**Monitoring agent**
:   A model that reads logs and telemetry across agents and applications and **warns**. It blocks nothing ([Monitoring](monitoring.md)).

**PACE**
:   Primary, Alternate, Contingency, Emergency: a four-step fallback plan ([Stopping](stopping.md)).

**Prompt injection**
:   Instructions hidden in content an AI reads, which it then follows.

**Purpose**
:   The written statement of what an AI system is for, which sets its limits ([Limiting What an Agent Can Do](limiting-agents.md)).

**Rule of Two**
:   No session should both process untrusted input, access sensitive data, and change state or communicate externally, without approval ([Prompt Injection](prompt-injection.md)).

**Skill**
:   A package of instructions, and sometimes scripts, that extends what an agent can do.

**Tier**
:   LOW, MEDIUM, HIGH or CRITICAL: how much control a system needs, set by consequence and autonomy ([Risk Tiers](risk-tiers.md)).

## AI assistance

This site is written with AI assistance (Claude and ChatGPT) for drafting, structuring, research and the news research. The positions, the control design and the editorial judgement are the author's. The [Using AI as a Security Reviewer](ai-for-reviewers.md) page describes the same approach for reviewers.

!!! info "References"
    - [OWASP GenAI Security Project](https://genai.owasp.org/)
    - [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework)
    - [Source repository on GitHub](https://github.com/JonathanCGill/airuntimesecurity.io)
