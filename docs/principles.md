---
title: The Principles
description: "Eleven principles for securing AI that acts quickly and with real-world impact: build on the traditional controls, contain with infrastructure, monitor what the system does, and know who can stop it."
search:
  boost: 3
---

# The Principles

!!! abstract "In one sentence"
    Prevention will fail, so secure AI by building on the controls you already run, containing what it can reach with infrastructure, watching what it actually does, and knowing who can stop it.

These eleven principles are the position this site takes. They are not a framework to adopt in place of your organisation's own, and they do not replace your regulator's requirements. Use them to read any framework, review any design, and argue for the controls that matter when an AI system runs at speed with real-world consequences.

Each principle is numbered so it can be cited. Each has a one-line check, the authoritative references, and the page that puts it into practice. The **Seen in the wild** links go to incidents on the [News](news.md) page where the principle would have made the difference.

## Before you build

### 1. Decide whether AI is the right tool before securing it { #p1 }

The cheapest control is not deploying AI where a deterministic system would do. If the task needs the same answer every time, has a small set of valid outputs, or cannot tolerate a plausible wrong answer, a rule engine, a search index or a form is safer and cheaper. AI earns its place where the input is open-ended and an approximately right answer, checked, is good enough.

**Check:** can the owner say why AI, and not a simpler system, is needed, and what happens when it is confidently wrong?

**In practice:** [Reviewing an AI System Under Time Pressure](review.md) · **References:** NIST AI RMF *Map* function; ISO/IEC 42001 clause 6.1.

### 2. Know what you deploy: the model, the tools, the skills, and where each came from { #p2 }

An AI system is assembled from parts you did not write: a model, an inference platform, tool servers, plugins, skills, prompt templates and libraries. Any of them can be compromised, changed silently by the supplier, or retired. You cannot secure what you have not listed, and you cannot respond to a supplier's incident if you do not know you depend on them.

**Check:** is there an inventory of every model, tool and skill, with versions pinned and an owner for each?

**In practice:** [Supply Chain](supply-chain.md) · **References:** OWASP LLM03 Supply Chain; OWASP Agentic Top 10 supply chain risk; SLSA.

### 3. Know the data the AI can reach, and protect its integrity { #p3 }

AI surfaces data from sources nobody realised were exposed: overshared files, forgotten stores, and permissions that were always wrong but never mattered, because nobody looked. An AI assistant looks, at machine speed. It also learns from and retrieves data that can be poisoned, in training, fine-tuning, retrieval and memory. Find and classify the data before the AI reaches it, enforce the user's own permissions at retrieval, treat retrieved content as untrusted, and watch what data leaves.

**Check:** has the data the AI can reach been discovered, classified and permission-checked, and is retrieved content treated as untrusted input?

**In practice:** [Data: Exposure, Poisoning and Leakage](data.md) · **References:** OWASP LLM02 Sensitive Information Disclosure, LLM04 Data and Model Poisoning, LLM08 Vector and Embedding Weaknesses.

## While it runs

### 4. Prevention will fail, so record what every agent and application does { #p4 }

Testing cannot enumerate the inputs of a system that takes natural language, and guardrails catch only what someone has thought to describe. The protection that is left is runtime: seeing what the system did, comparing it with what it should have done, and acting on the difference. That starts with logs that record every model call, tool call, data access and decision, across agents and applications, from sources the agent cannot edit.

**Check:** could you reconstruct, from platform logs alone, what an agent did, why, and on whose authority, for any action in the last 90 days?

**In practice:** [Logging and Expected Telemetry](logging.md) · **References:** EU AI Act Article 12 (record-keeping); NIST AI RMF *Measure* and *Manage*.

### 5. Build on the traditional controls, then add the AI layer: prevent, monitor, decide, contain { #p5 }

Most AI incidents are traditional failures at machine speed: an over-privileged credential, an unsegmented network, a secret in a config file, a missing log. Get those right first. Then add the AI-specific layer. **Guardrails** prevent known-bad input and output. **Monitoring agents** read what the system does and warn. The **owner**, or at high risk a **judge**, decides. A **circuit breaker** contains. Each layer catches what the others miss, and each fails differently.

**Check:** are the traditional controls in place and tested before AI-specific ones are discussed?

**In practice:** [Traditional Controls AI Depends On](traditional-controls.md) · **References:** NIST CSF 2.0; ISO/IEC 27001 Annex A.

### 6. Contain with infrastructure, not instructions, and prove what you can before the action { #p6 }

A model can be talked out of any instruction in its prompt. It cannot be talked out of a permission it was never given, a network route that does not exist, or a tool that is not provisioned. Put limits where the model cannot reach them: identity, network, tool gateway, sandbox. Where a rule can be stated precisely, such as "no payment above this amount" or "no data to this destination", check it deterministically before the action runs.

**Check:** if the model were fully compromised, what is the worst it could do, and is that enforced by something other than the model?

**In practice:** [Limiting What an Agent Can Do](limiting-agents.md), [Designing Against Prompt Injection](prompt-injection.md) · **References:** OWASP LLM06 Excessive Agency; OWASP LLM01 Prompt Injection.

### 7. Every agent has its own identity, and authority does not pass down a chain { #p7 }

Agents that share a credential cannot be told apart, scoped or revoked individually. Agents that inherit their caller's authority turn one compromise into many. Give every agent its own identity and short-lived, narrowly scoped credentials, and make each hop in a chain of agents prove its own authority rather than borrow the one above it.

**Check:** can you revoke one agent's access in minutes without affecting any other agent or user?

**In practice:** [Agent Identity and Delegation](agent-identity.md) · **References:** OWASP Agentic Top 10 identity and privilege abuse; NIST SP 800-207 (zero trust).

### 8. Define what the system is for, and let that purpose set its limits { #p8 }

Write down what the system is for: its purpose, the outcomes it may produce, the data and tools it needs, and what it must never do. Then enforce that purpose through structure first: access rights, tool allow-lists, skill limits and data scope. What the system is not given, it cannot misuse. Watch behaviour against the purpose through the logs, and add model-based monitoring only where its inferences add value enough to justify the cost.

**Check:** is there a written purpose, and does every permission, tool and data source trace back to it?

**In practice:** [Limiting What an Agent Can Do](limiting-agents.md) · **References:** ISO/IEC 42001 Annex A (intended use); EU AI Act Article 13 (intended purpose).

### 9. Monitoring agents warn; judges decide, and only where the risk earns it { #p9 }

The value of AI in security is reading logs quickly, across agents and applications, and pointing out the anomalies that need attention. It is like reading the cockpit voice recorder and the flight data recorder together, live, and asking whether what the crew meant to do matches what the aircraft did. A **monitoring agent** does that and warns. It gives the application owner the discretion, and the reasons, to make a choice. A **judge** is a model that gates or blocks an action itself. It costs more, adds delay and makes the call, so it belongs in high-risk applications. Either way, a person remains accountable.

**Check:** does each AI control in the design say whether it warns or decides, who acts on its output, and what it costs to run?

**In practice:** [Monitoring Agents and Judges](monitoring.md) · **References:** EU AI Act Article 14 (human oversight); NIST AI RMF *Manage* 2.

### 10. Know who can stop it, and what happens when they do { #p10 }

Every AI system needs a named person with the authority to stop it, a mechanism that works when the AI stack itself is failing, and a defined safe state to fall back to. Stopping an agent halfway through a transaction can cause its own loss, so the fallback has to be designed, not improvised. Plan it in four steps: primary, alternate, contingency and emergency.

**Check:** who can stop this system at 3am, how long does it take, and what state does it leave the business process in?

**In practice:** [Stopping an Agent and Falling Back Safely](stopping.md) · **References:** EU AI Act Article 14(4)(e); NIST CSF 2.0 *Respond* and *Recover*.

### 11. Scale the controls to consequence and autonomy { #p11 }

An internal FAQ bot and an agent that moves money face the same threat catalogue but need very different depth. Classify by what a wrong action costs and how much the system can do without a person. Monitoring suits most systems. Judges, human approval before action, and proof before action are added as the consequence rises. Spending the same on every system wastes budget on the low-risk ones and starves the high-risk ones.

**Check:** is the system's risk classification written down, and do its controls match it?

**In practice:** [Classifying Risk and Scaling Controls](risk-tiers.md) · **References:** EU AI Act risk categories; NIST AI RMF *Govern* 1.

## Two terms used throughout

**Monitoring agent:** a model that reads logs and telemetry across agents and applications and **warns**. It does not block anything. This is the default use of AI in runtime security.

**Judge:** a model that **decides**: it gates, blocks or approves an action. Kept for high-risk applications.

## What these principles are not

They are not a certification, an audit standard, or evidence of compliance with any regulation. They have been applied retrospectively to public incidents, not validated in a measured deployment. See [About and Maturity](about.md) for what that means for how much weight to put on them.

!!! info "References"
    - [OWASP Top 10 for LLM Applications 2025](https://genai.owasp.org/resource/owasp-top-10-for-llm-applications-2025/)
    - [OWASP Top 10 for Agentic Applications (2026)](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/)
    - [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework)
    - [ISO/IEC 42001:2023](https://www.iso.org/standard/81230.html)
    - [EU AI Act (Regulation 2024/1689)](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32024R1689)
    - [NIST SP 800-207: Zero Trust Architecture](https://csrc.nist.gov/publications/detail/sp/800-207/final)
