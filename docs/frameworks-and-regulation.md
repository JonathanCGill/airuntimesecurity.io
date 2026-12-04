---
title: Frameworks, Standards and Regulation
description: "How to fit AI security into the framework your organisation already uses, which standards are worth knowing (OWASP, NIST, ISO, CSA, MITRE), and where to find the regulation that applies in your region, from the official sources."
---

# Frameworks, Standards and Regulation

!!! abstract "In one sentence"
    Use your organisation's own framework first and the regulation where you operate second, and use the principles on this site and the public standards to fill the AI-specific gaps, not to replace either.

This site deliberately does not offer its own framework. If you are an architect or reviewer, your organisation's control framework, risk taxonomy and policies come first, and the law where you operate comes before any of them. What you need from outside is a way to cover what those were not written for: agents that decide, data that becomes instructions, and actions at machine speed.

## Start with what your organisation already has

1. **Map the principles to your control framework.** Most of the [eleven principles](principles.md) land on controls you already have (identity, logging, change, third parties, continuity). Note where they extend them rather than create new ones ([Traditional Controls](traditional-controls.md)).
2. **Find the gaps.** Typically: AI system inventory, written purpose for agents, permissions at retrieval, injection-aware design, tool and skill approval, monitoring of agent behaviour, and AI incident types.
3. **Add them as requirements in your own framework's language**, owned by the teams that own the neighbouring controls.
4. **Use the public standards as evidence of coverage**, mapping your requirements to them where your auditors or regulators expect it.

## Standards worth knowing

| Standard | What it is | Use it for |
|---|---|---|
| **OWASP Top 10 for LLM Applications** | The most common risks in LLM applications | Threat checklist for design reviews |
| **OWASP Top 10 for Agentic Applications** | Risks specific to agents: goal hijack, tool misuse, identity abuse, cascading failure | Threat checklist for agent reviews |
| **OWASP AI Exchange** | Broad, open guidance on AI security threats and controls | Depth on specific controls |
| **NIST AI RMF and AI 600-1** | Risk management framework (Govern, Map, Measure, Manage) and its generative AI profile | Structuring AI risk management in US-aligned organisations |
| **ISO/IEC 42001** | Certifiable AI management system standard | Organisation-level governance and certification |
| **CSA AI Controls Matrix** | Cloud Security Alliance control set for AI | Cloud and supplier control mapping |
| **MITRE ATLAS** | Adversary tactics and techniques against AI systems | Threat modelling, red teaming, detection engineering |
| **CSA MAESTRO** | Layered threat modelling for agentic AI | Structuring threat models of agent systems ([Threat Modelling](threat-modelling.md)) |

You do not need all of them. Pick the one your organisation already aligns to (often NIST or ISO), plus OWASP for day-to-day reviews.

## Regulation by region

Regulation changes faster than any website. Use this as a map to the official sources, and check them, or your legal team, before relying on a date or an obligation.

### European Union

The **EU AI Act** (Regulation 2024/1689) classifies AI systems by risk and puts obligations on providers and deployers. Prohibited practices and AI literacy duties apply from February 2025, and general-purpose AI model obligations from August 2025. Transparency duties for certain systems (such as telling people they are dealing with AI) follow from August 2026. After the Digital Omnibus deferral, obligations for stand-alone high-risk systems listed in Annex III apply from December 2027, and for AI embedded in regulated products from August 2028. High-risk obligations include risk management, data governance, logging, human oversight, accuracy, robustness and cybersecurity, and serious incident reporting.

Alongside it: the **GDPR** for personal data in AI systems, **NIS2** for essential and important entities, **DORA** for financial entities' operational resilience, and the **Cyber Resilience Act** for products with digital elements.

### United Kingdom

The UK has no single AI law. Existing regulators apply their own rules to AI in their sectors, guided by cross-sector principles (safety, transparency, fairness, accountability, contestability). The government's **AI Cyber Security Code of Practice** sets baseline security expectations for AI systems. UK GDPR and the Information Commissioner's guidance on AI and data protection apply to personal data.

### United States

There is no comprehensive federal AI law. The **NIST AI RMF** is the common reference. Sector regulators (financial, health, consumer protection) apply existing rules to AI, and several states have passed their own AI laws, with different scopes and dates. Check federal and state positions for the states you operate in, as this area has been changing quickly.

### Elsewhere

Several other jurisdictions have AI-specific laws or formal frameworks, including South Korea's AI Basic Act, China's rules on generative AI services, and Singapore's Model AI Governance Framework with guidance for agentic AI. Most jurisdictions also apply existing data protection, consumer and sector law to AI. Where no AI-specific law exists, data protection law is usually the one that bites first.

### Finding what applies to you

Ask four questions:

1. **Where are the users and data subjects?** Not just where the system runs.
2. **What sector is the use case in?** Financial services, health, employment, critical infrastructure and the public sector usually carry extra rules.
3. **Are you the provider, the deployer, or both?** Obligations differ.
4. **Is it a high-risk use case under the applicable law?** Many of the heaviest obligations depend on this, and the lists differ by jurisdiction.

An AI assistant can help you shortlist the regulations and articles worth reading ([Using AI as a Reviewer](ai-for-reviewers.md)), but treat its answer as a starting point and check the official text.

## Questions for the review

- Which internal framework and policies govern this system, and where do they leave gaps for AI?
- Which jurisdictions and sectors apply, and is the organisation provider, deployer or both?
- Is the use case high risk under any applicable law?
- Which standard will the organisation use to evidence coverage?

## Detail

The earlier version of this site mapped its controls to each of these standards and regulations: [OWASP LLM mapping](archive/infrastructure/mappings/owasp-llm-top10.md), [Framework Tensions](archive/strategy/framework-tensions.md), [Compliance and Legal](archive/stakeholders/compliance-and-legal.md).

!!! info "References"
    - [EU AI Act (Regulation 2024/1689), official text](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32024R1689)
    - [European Commission: AI Act overview](https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai)
    - [UK Government: AI Cyber Security Code of Practice](https://www.gov.uk/government/publications/ai-cyber-security-code-of-practice)
    - [ICO: Guidance on AI and data protection](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/artificial-intelligence/)
    - [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework)
    - [ISO/IEC 42001:2023](https://www.iso.org/standard/81230.html)
    - [OWASP GenAI Security Project](https://genai.owasp.org/)
    - [OWASP AI Exchange](https://owaspai.org/)
    - [CSA AI Controls Matrix](https://cloudsecurityalliance.org/artifacts/ai-controls-matrix)
    - [MITRE ATLAS](https://atlas.mitre.org/)
