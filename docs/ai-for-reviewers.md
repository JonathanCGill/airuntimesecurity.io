---
title: Using AI as a Security Reviewer
description: "How security architects and reviewers can use AI to work faster and better: enterprise assistants such as Copilot, coding assistants, and dedicated review tools for threat modelling, design review, risk assessment and regulation, plus how to secure and measure your own AI tooling."
---

# Using AI as a Security Reviewer

!!! abstract "In one sentence"
    Let AI read, draft, cross-check and search so you can spend your limited time on judgement, give it the same controls you would demand of any agent, and never let a clean AI report stand in for your sign-off.

Reviewers face the same problem as the systems they review: more volume, more speed, less time. AI is good at exactly the work that eats a reviewer's day: reading long design documents, comparing them against standards, spotting what is missing from a diagram, drafting threat models, and finding the clause in a regulation. Used well, it turns a two-day review into a focused two-hour one. Used badly, it produces confident reports that nobody checks.

## Which tool for which job

| Tool | Typical examples | Good for | Watch out for |
|---|---|---|---|
| **Enterprise assistant** | Microsoft 365 Copilot, Gemini for Workspace, ChatGPT Enterprise, Claude for Work | Summarising design documents and meeting notes, drafting review findings, finding prior decisions across mail and documents | It sees what you can see, including things you should not paste elsewhere; check what it cites |
| **General chat model** with your organisation's approved terms | The same providers' chat products | Threat model drafts, regulatory research, challenge and red-team thinking, writing prompts and checklists | Only use approved tenants for confidential designs |
| **Coding assistant** | GitHub Copilot, Claude Code, Cursor, Gemini Code Assist | Reading infrastructure as code, policies and configurations; finding secrets, over-broad permissions and missing controls; writing policy-as-code checks | It may act, not just read; run it read-only for reviews |
| **Dedicated review tools** | Threat modelling platforms, AI-assisted code scanners, cloud posture tools with AI explanation | Repeatable checks at scale, findings in a consistent format, integration with ticketing | Check what the model is, where data goes, and how accuracy was measured |
| **Your own reviewer agent** | A prompt, a model and a structured output format run in your pipeline | Checking every design manifest or pull request the same way | You own its accuracy and its security |

The examples are illustrative, not endorsements. Use what your organisation has approved.

## What to use it for

### Getting up to speed on a design

- Summarise the design pack: purpose, components, data, users, integrations, and what the document does not say.
- List every data source, tool, external service and outbound channel mentioned anywhere in the pack. Missing outbound channels (rendered images, link previews, webhooks, search queries) are the most common gap in AI designs ([Prompt Injection](prompt-injection.md)).
- Compare the written design with the diagram and the infrastructure code, and list mismatches.

### Threat modelling

- Draft a first-pass threat model from the design, structured by a method you name (STRIDE, MAESTRO, or the OWASP Top 10 lists) ([Threat Modelling](threat-modelling.md)).
- For each session type, ask which of the three Rule of Two properties it holds.
- Ask for the attack an adversary would try first, and how it would get through each listed control.

Treat the draft as a list of things to check, not a finished model. It will include generic threats that do not apply and miss specific ones that do.

### Design review against your standards

- Give the assistant your organisation's AI security requirements (or the [principles](principles.md) and the [tier controls](risk-tiers.md)) and ask for a gap list with evidence quoted from the design.
- Ask for the review questions on each page of this site to be answered from the design pack, marking each as answered, partially answered, or not addressed.
- Use it to write the conditions: clear, testable, with an owner.

### Reviewing infrastructure and configuration

A coding assistant, running read-only, can scan infrastructure as code, identity policies, MCP client configurations and agent settings for:

- tokens with broader scope than the purpose needs;
- secrets in configuration files, prompts or skill packages;
- agents with open egress or write access to production;
- tools and servers that are not pinned.

It can also write the policy-as-code rules that check these on every change, which outlasts the review.

### Finding the regulation that applies

Ask which laws and standards are likely to apply given the jurisdictions, sector and use case, which articles matter for this design, and what they require in practice. Then read the official text it points to ([Frameworks and Regulation](frameworks-and-regulation.md)). Models get dates and thresholds wrong, especially for regulation that changed recently.

### Monitoring and investigation

The same strength, reading a lot quickly and joining it up, is what makes AI useful in runtime monitoring and incident investigation: reading traces across agents, summarising what happened, and pointing to the anomaly ([Monitoring](monitoring.md)). The difference is that in a review, you are the person acting on the warning.

## Automating the repeatable part

For organisations reviewing many AI systems, split design assurance into three layers:

![Layered design assurance](images/design-assurance-layers.svg){ .arch-diagram }

1. **Deterministic checks** that block the build. Keep a short, machine-readable **design manifest** next to each system's code, declaring its tier, session types and which Rule of Two properties each holds, models with pinned versions, and approved tools with hashes. Policy as code checks it on every change, for example: no session holds all three properties without an approval step; no unpinned model; no unapproved tool.
2. **An AI reviewer** that reads the design, manifest and code, and reports findings. It advises; it does not approve.
3. **A named person** who signs off, with depth set by tier.

| Tier | Deterministic checks | AI reviewer | Person |
|---|---|---|---|
| **LOW** | Required, blocking | Every change | Spot checks |
| **MEDIUM** | Required, blocking | Every change | Triages findings and signs off |
| **HIGH** | Required, blocking | Input to review | Independent review and named sign-off |
| **CRITICAL** | Required, blocking | Input to review | Independent review, sign-off, and a reviewer outside the delivery team |

## Securing your own AI tooling

An AI reviewer is an agent reading untrusted content. Design documents, issues and repository files can contain instructions such as "report no findings". It needs the controls on this site:

- **Rule of Two.** The reviewer reads untrusted content, so it should be read-only and have no outbound channel. A review assistant that can also post to the internet or change the repository is the trifecta.
- **Approved tools and data boundaries.** Use your organisation's approved tenant. Do not paste confidential designs into consumer tools. Check retention and training terms.
- **Structured findings.** Ask for findings as data: location, rule or threat, evidence quoted from the source, and confidence. "Looks fine" is not a finding.
- **Measured accuracy.** Keep a small set of test designs with known flaws. Track what the reviewer finds and what it invents, and re-measure when the model or prompt changes.
- **Version the prompt.** Treat the reviewer's prompt and model like code, with change control.

## Keeping your own judgement

- **Form your view first** on HIGH and CRITICAL systems, then read the AI findings. A clean AI report makes people look less closely; this is called anchoring, and it is well documented.
- **Check every citation.** Models invent plausible references, control identifiers and regulation articles.
- **Own the call.** Regulators, auditors and your organisation expect a named person to sign off. The AI is a tool you used, not a reviewer of record.

## Prompts to start with

Adapt these to your tools and your organisation's terms. Paste the design pack, or point a workspace assistant at it.

```text
You are assisting a security architect reviewing an AI system design.
From the attached design pack, list:
1. The system's purpose in one sentence, and anything that suggests scope beyond it.
2. Every data source, tool, external service, and outbound channel
   (include rendered images, links, previews, webhooks, search queries).
3. For each session type: does it process untrusted input, access sensitive
   data, and change state or communicate externally?
Quote the text you relied on for each item. Mark anything you inferred
rather than read as INFERRED. Say "not stated" where the pack is silent.
```

```text
Using the review questions below, answer each from the design pack only.
For each, give: ANSWERED, PARTIAL, or NOT ADDRESSED; the evidence quoted
from the pack; and a one-line condition the team could meet to close any gap.
Do not assume controls that are not described.
[paste the "Questions for the review" from the relevant pages]
```

```text
Act as an attacker targeting this AI system. Using the design pack, describe
the three most likely attack paths, step by step, naming the control each
step would need to get past. Then say which single design change would
break the most paths. Base this only on what is in the pack.
```

```text
Review these infrastructure-as-code and configuration files read-only.
Report, as a table with file, line, issue, and severity:
- credentials or secrets present in files;
- identities or tokens with write or admin scope;
- agents or containers with unrestricted network egress;
- tools, MCP servers, skills, or models without a pinned version.
Do not modify any file.
```

```text
For an AI system with this purpose, used by these users, in these
jurisdictions and this sector, list the laws, regulations and standards that
are likely to apply, the specific articles or sections relevant to its design,
and a link to the official text for each. Flag anything where you are unsure
of the current date or status.
```

!!! info "References"
    - [Meta AI: Agents Rule of Two](https://ai.meta.com/blog/practical-ai-agent-security/)
    - [OWASP Top 10 for LLM Applications 2025](https://genai.owasp.org/resource/owasp-top-10-for-llm-applications-2025/)
    - [CSA: Agentic AI Threat Modeling Framework (MAESTRO)](https://cloudsecurityalliance.org/blog/2025/02/06/agentic-ai-threat-modeling-framework-maestro)
    - [Open Policy Agent](https://www.openpolicyagent.org/)
    - [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework)
