---
title: "People: Shadow AI, Deepfakes and Over-Trust"
description: "The human side of AI security: staff using unapproved AI tools, deepfake and AI-written fraud against your organisation, people over-trusting fluent answers and approving agent actions by reflex, training and awareness, and being open with users about AI."
---

# People: Shadow AI, Deepfakes and Over-Trust

!!! abstract "In one sentence"
    Give staff approved AI tools good enough that they do not need others, make payments and account changes depend on verification rather than recognising a face or voice, design systems so people check AI output instead of trusting it, and train each group for the AI risks they actually meet.

Most AI security guidance is about systems. Many of the AI incidents that cost organisations money are about people: an employee pasting a customer list into a free chatbot, a finance worker paying out after a video call with a fake chief financial officer, an approver clicking "yes" on the hundredth agent request of the day. These risks sit alongside every technical control on this site, and a reviewer should ask about them in every design.

## The traditional control

An acceptable use policy. Security awareness training and phishing exercises. Payment procedures with separation of duties and call-back verification. Four-eyes approval for sensitive changes. Helpdesk identity checks before resetting credentials.

## What AI changes

- **Staff use AI whether or not it is approved.** If the approved tools are missing or poor, people use personal accounts, free tools and browser extensions, with company data.
- **Impersonation got cheap and good.** Voices can be cloned from a few minutes of public audio, video faces generated live, and phishing written in flawless, personalised language at scale.
- **Fluent answers feel true.** Models produce confident, well-written answers that are sometimes wrong. People check them less than they would check a junior colleague's work.
- **Human approval wears out.** An approval step that fires constantly becomes a reflex, and an agent's summary of what it wants to do can be misleading.
- **AI talks to customers.** People have a right to know when they are dealing with AI, and in some places a legal right.

## What to add

### 1. Shadow AI: find it, replace it, bound it

**Find what is in use.** Web proxy and cloud access logs, browser extension inventories, OAuth consents granted to AI apps on mail and file storage, AI features switched on inside existing SaaS products, AI meeting note-takers joining calls, and expense claims for AI subscriptions.

**Offer approved alternatives that are good enough.** Blocking without an alternative drives use underground. An enterprise tenant with proper data terms, single sign-on and logging beats a ban that nobody follows ([SaaS, Copilots, Platforms or Self-Hosted](deployment-models.md)).

**Write a short acceptable use rule people can remember:**

| Data | Consumer AI tools | Approved enterprise AI | Internal or self-hosted AI |
|---|---|---|---|
| Public | Allowed | Allowed | Allowed |
| Internal | Not allowed | Allowed | Allowed |
| Confidential, personal data | Not allowed | Allowed where the tool is approved for it | Allowed where approved |
| Restricted (secrets, regulated, legal privilege) | Not allowed | Case by case | Case by case |

**Bound it technically.** Browser data loss prevention or paste controls for consumer AI sites, restriction of which apps users may grant access to mail and files, blocking unapproved extensions, and rules for AI note-takers in meetings with customers or on sensitive topics.

### 2. Deepfakes and AI-enabled fraud

In early 2024, an employee of the engineering firm Arup in Hong Kong paid out about US$25 million after a video call in which the chief financial officer and other colleagues were all deepfakes built from public footage. The call looked real, and the controls that would have stopped it were procedural, not technical.

- **Verify through a separate channel, always.** Payments, changes to supplier bank details, new payees and urgent requests from executives are confirmed by calling back on a number from your own records, never the number or link in the request.
- **Do not rely on recognising a face, voice or writing style.** Write procedures that assume they can be faked.
- **Split authority.** No single person can make a large payment or change payee details alone, however senior the requester.
- **Harden the helpdesk.** Credential and multi-factor resets need identity verification that a cloned voice cannot pass.
- **Reduce the material.** Executives' public audio and video are training data for impersonation; this is a reason for care, not silence.
- **Expect better phishing.** Train people to judge requests by what they ask for (money, credentials, urgency, secrecy), not by spelling mistakes.
- **Make reporting easy and blame-free.** The Arup loss came to light when the employee checked with head office afterwards. Earlier checking is the control.

Deepfake detection tools exist but are not reliable enough to be the main control.

### 3. Over-trust and automation bias

**For people reading AI output:**

- Show sources and citations with answers, and make checking them one click away ([Data](data.md)).
- Say plainly when the AI is unsure or the answer is generated rather than retrieved.
- Label AI-drafted content before it is sent to customers or used in decisions.
- Sample and check output quality regularly, and tell users how often it is wrong.
- For decisions about people (credit, employment, insurance, health), keep a person who reviews the case, not just the AI's conclusion.

**For people approving agent actions:**

- Show the approver **what the action will do**, taken from the tool call itself, not the agent's description of it. An agent that has been manipulated can describe a harmful action persuasively.
- Keep approvals rare enough to be read. If people approve hundreds a day, raise the threshold or add deterministic checks so only the unusual ones reach a person ([Limiting What an Agent Can Do](limiting-agents.md)).
- Measure the approval rate. Approving 100 percent of requests means the control is not working.
- For high-consequence approvals, require a short reason, or a second person.

### 4. Training and awareness, by group

| Group | What they need |
|---|---|
| **All staff** | Which AI tools are approved, what data may go where, that AI answers can be wrong, how to report a problem |
| **Finance, payments, procurement** | Deepfake and impersonation fraud, the verification procedure, permission to slow down |
| **Helpdesk and identity teams** | Voice cloning, verification for resets |
| **Executives and their assistants** | Impersonation risk, their part in verification procedures |
| **Developers and AI builders** | Prompt injection, secrets out of prompts, least privilege for agents, reviewing AI-generated code ([Supply Chain](supply-chain.md)) |
| **Reviewers and architects** | This site's [principles](principles.md) and [30-minute review](review.md) |
| **Approvers of agent actions** | What they are approving, how to spot a misleading request, when to refuse |

Short, specific and repeated beats long and annual. Use real incidents from the [News](news.md) page.

### 5. Being open with users

- Tell people when they are dealing with an AI system rather than a person, unless it is obvious.
- Label AI-generated images, audio and video, and consider content provenance standards such as C2PA for media you publish.
- Give customers a route to a person, especially for complaints and decisions that affect them.
- Explain in plain language what the system can and cannot do.

In the EU, the AI Act's transparency obligations make several of these legal requirements ([Frameworks and Regulation](frameworks-and-regulation.md)).

## Questions for the review

- Do staff have approved AI tools for this kind of work, and is consumer AI use with company data detected and limited?
- Could this process be defrauded by a convincing fake voice, video or email, and what verification would stop it?
- How do users check the AI's output, and how often is it wrong?
- Do approvers see what an action will actually do, how many approvals do they handle, and what is the approval rate?
- Has each group that uses, builds, approves or is targeted through this system had relevant training?
- Are users told they are dealing with AI, and can they reach a person?

!!! info "References"
    - [UK Code of Practice for the Cyber Security of AI (principle 1: raise awareness)](https://www.gov.uk/government/publications/ai-cyber-security-code-of-practice)
    - [OWASP Top 10 for Agentic Applications (ASI09 Human-Agent Trust Exploitation)](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/)
    - [OWASP Top 10 for LLM Applications 2025 (LLM09 Misinformation)](https://genai.owasp.org/resource/owasp-top-10-for-llm-applications-2025/)
    - [NIST AI 600-1: Generative AI Profile](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf)
    - [Fortune: Arup revealed as victim of US$25 million deepfake scam](https://fortune.com/europe/2024/05/17/arup-deepfake-fraud-scam-victim-hong-kong-25-million-cfo/)
    - [C2PA: Coalition for Content Provenance and Authenticity](https://c2pa.org/)
    - [EU AI Act (Regulation 2024/1689), Article 50](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32024R1689)
