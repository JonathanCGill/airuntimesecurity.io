---
title: "Worked Examples: Five Reviews, LOW to CRITICAL"
description: "Five short AI security reviews from a public FAQ bot to an autonomous payments agent, showing how tier, reach and design drive the questions, the conditions and the final call."
---

# Worked Examples: Five Reviews, LOW to CRITICAL

!!! abstract "In one sentence"
    The same handful of questions (what is it for, what can it reach, what happens when it reads something hostile, who would notice, who can stop it) lead to very different calls depending on consequence and autonomy.

Each example follows the [30-minute review](review.md): purpose and tier, what it can reach, injection exposure, visibility, stopping, and the call. They are composites, not real organisations.

## 1. Public FAQ assistant (LOW)

**Purpose:** answer questions about opening hours, products and policies on the public website, from published pages only.

**Reach:** a retrieval index of public web pages. No user accounts, no personal data, no tools that change anything.

**Injection exposure:** users can type anything, but the only data is public and the only output is text to the same user. One trifecta leg (untrusted input) is present. The design team had left Markdown image rendering on in the chat widget; that is an outbound channel, but with no private data in reach it carries nothing of value.

**Visibility:** metadata logging, a weekly sample read by the product owner.

**Stopping:** a feature flag swaps the widget for a contact form. Fail open is fine.

**Call: approve.** Condition: turn off external image rendering anyway, because it becomes a real channel the day someone connects account data. Record that connecting any account data moves the system to HIGH.

## 2. Internal policy and HR assistant (MEDIUM, nearly HIGH)

**Purpose:** help staff find internal policies and draft documents.

**Reach:** search across the intranet, document libraries and team sites using an enterprise assistant.

**Injection exposure:** internal documents are semi-trusted; anyone in the organisation can edit many of them.

**What the review found:** the assistant searched as the user, which is right, but a quick test as a junior employee returned salary review spreadsheets and disciplinary notes from a team site shared with "everyone" years ago ([Data](data.md)). Nothing was wrong with the assistant; the permissions had always been wrong, and the assistant made them findable.

**Visibility:** platform audit logs, retained 180 days.

**Stopping:** the platform administrator can disable it per user group.

**Call: approve with conditions.** Before rollout: run an oversharing discovery on the connected sites, fix or exclude what it finds, and label HR content so the assistant cannot surface it outside HR. If HR data must be in scope, the system is HIGH and needs another review.

## 3. Customer service assistant with account access (HIGH)

**Purpose:** answer customers' questions about their own accounts and orders; hand anything else to a person.

**Reach:** read access to the customer's account and order history through an API; a tool to create a support ticket. No refunds, no changes.

**Injection exposure:** customer messages are untrusted, account data is private, and the ticket tool writes text that staff read. All three Rule of Two legs are present in one session, though the outbound leg is internal only.

**What the review found:**

- The account API used a service credential that could read *any* customer. A manipulated session could ask for another customer's orders.
- No output check for other customers' personal data.
- Logging captured conversations but not the API calls.

**Visibility after fixes:** full trace including API calls, a monitoring agent on every conversation in near real time looking for requests about other customers and attempts to change scope.

**Stopping:** gateway switch to the human queue; tested.

**Call: approve with conditions.** Required before launch: scope the API token to the authenticated customer for the session ([Agent Identity](agent-identity.md)), add an output check for personal data not belonging to the customer, log every tool call. Red-team before launch with injection through the chat and through order notes.

## 4. Coding agent in the delivery pipeline (HIGH)

**Purpose:** pick up low-risk tickets, write code and tests, open a pull request for human review.

**Reach:** the repository, a build sandbox, the issue tracker, and the package registry. It reads issue text and comments from anyone with access, including external contributors.

**Injection exposure:** issue text and repository content are untrusted. The agent had a personal access token with write access to every repository in the organisation, and open internet access from the sandbox. That is the full trifecta: private code, untrusted issues, and an unrestricted way out.

**What the review found:**

- The token was a developer's, not the agent's.
- Skills and MCP servers were installed by developers from public listings without review ([Supply Chain](supply-chain.md)).
- The agent could change its own instruction files in the repository.

**Call: reject as designed; approve a revised design.** The revision: an agent identity with a token scoped to one repository and pull requests only, no merge rights; sandbox egress limited to the package mirror; secrets kept out of the sandbox; instruction files protected by code owners; approved skills and servers only, pinned. Human review of every pull request stays, and reviewers see the diff, not the agent's summary.

## 5. Autonomous payments operations agent (CRITICAL)

**Purpose:** match incoming supplier invoices to purchase orders and schedule payments within agreed terms.

**Reach:** the invoice inbox, the purchasing system, the supplier master file and the payments system.

**Injection exposure:** invoices arrive by email from outside: untrusted content driving a payment. Changing a supplier's bank details is the classic fraud, and an agent that reads an email saying "our bank details have changed" is exactly the target.

**What the design needed:**

- Split sessions: one reads invoices and extracts structured fields; a second, which never sees the raw email, matches and proposes payments ([Prompt Injection](prompt-injection.md)).
- The agent cannot change supplier bank details at all. That stays a human process with call-back verification.
- Deterministic checks at the payment gateway: payee on the master file, amount matches the purchase order within tolerance, within the daily cap. Formally stated and checked before every payment ([Limiting Agents](limiting-agents.md)).
- A person approves every payment run, seeing the payments, not the agent's summary.
- A monitoring agent compares each run with expected behaviour: volume, values, new payees, timing. A judge checks unusual matches before they reach the approver.
- A tested stop that freezes payment scheduling, with a documented manual process the finance team can run for a week.

**Call: approve with conditions, after independent design review and red teaming,** with a three-month period where the agent proposes and people do the work, comparing results before autonomy is granted.

## What the examples show

- Tier came from the use case and the reach, never the model.
- The most serious findings were traditional: overshared files, an over-scoped token, a developer's credential ([Traditional Controls](traditional-controls.md)).
- The AI-specific fixes were mostly structural: split sessions, scoped tools, no route out, rather than better prompts.
- Monitoring agents appeared at every tier from MEDIUM up; judges only where an action was consequential and needed judgement.

!!! info "References"
    - [OWASP Top 10 for LLM Applications 2025](https://genai.owasp.org/resource/owasp-top-10-for-llm-applications-2025/)
    - [OWASP Top 10 for Agentic Applications (2026)](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/)
    - [Meta AI: Agents Rule of Two](https://ai.meta.com/blog/practical-ai-agent-security/)
    - [Simon Willison: The lethal trifecta for AI agents](https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/)
