---
title: Defending at Machine Speed
description: "Securing infrastructure and applications when attackers use AI agents: shrinking exposure, assuming patch-to-exploit in hours, hardening identity, detecting and containing automatically, and using AI on the defending side."
---

# Defending at Machine Speed

!!! abstract "In one sentence"
    Attackers' agents now find, exploit and spread faster than people can respond, so shrink what is exposed, assume a published fix becomes an exploit within hours, make stolen credentials short-lived and narrow, and let automation contain while people decide.

Most of this site is about securing the AI you run. This page is about the other side: AI used against everything you run. The shift is now documented, not predicted. In the second half of 2026, the [News](news.md) page recorded attackers' agents finding a zero-day and gaining root in [eleven minutes](news.md#2026-11-20-amazon-watches-cairn-agents-find-a-zero-day-in-a-medical-imaging-tool-and-take-root-in-eleven-minutes), a framework turning [patches into working exploits without a human](news.md#2026-11-16-google-finds-an-attackers-exploit_agent-turning-patches-into-exploits-without-a-human), crews reaching a [domain controller in twenty minutes](news.md#2026-10-24-crowdstrike-names-four-crews-running-intrusions-through-ai-agents-one-reaching-a-domain-controller-in-twenty-minutes), and a national agency counting [five agent-run attacks, four of which got in](news.md#2026-11-24-switzerland-counts-five-attacks-run-by-ai-agents-and-four-got-in).

## The traditional control

Vulnerability management on a monthly cycle. Perimeter controls and segmentation. Endpoint detection, a security operations centre triaging alerts, and incident response that starts when an analyst confirms an intrusion. Penetration tests once or twice a year.

## What AI changes

- **Time to exploit collapses.** Diffing a patch and writing a working exploit used to take skilled people days. Agents now do it in a loop. A monthly patch cycle leaves weeks of exposure to a known, weaponised flaw.
- **Discovery is cheap.** Agents scan, fingerprint and try thousands of credential and path combinations without tiring. Obscure, forgotten and "internal" services get found.
- **Attacks run at machine speed after entry.** Lateral movement that used to take days happens in minutes, often faster than an alert is triaged.
- **The volume rises, and so does the noise.** Agent-driven probing is noisy, but there is more of it, and the dangerous attempt hides in the volume.
- **AI infrastructure is a target too.** Model gateways, orchestrators, MCP servers and annotation tools are web applications, often deployed quickly with authentication off by default, and they hold valuable credentials ([Supply Chain](supply-chain.md)).

## What to add

### 1. Shrink what can be found

- **Know your external attack surface** continuously, not from a spreadsheet: every internet-facing host, API, admin panel, storage bucket and AI endpoint, with an owner.
- **Remove what does not need to be exposed.** Put admin interfaces, model-serving endpoints and internal tools behind identity-aware access, not on the internet.
- **Default to authenticated.** Any service, including development and AI tooling, that is reachable from a network must require authentication. "It is only on the internal network" is not a control against an agent that is already inside.

### 2. Assume a fix becomes an exploit within hours

- Treat critical, internet-facing vulnerabilities as an emergency change, measured in hours to days, not a monthly cycle ([Patching and Cryptography](patching-and-crypto.md)).
- Where you cannot patch in time, apply a **compensating control** the same day: a web application firewall rule, a feature disabled, the service taken off the internet.
- Prioritise by exploitation, not just severity: known-exploited lists and exploit prediction scores tell you what attackers are actually using.

### 3. Make stolen credentials worth little

Credentials are the main prize: several of the incidents above were hunts for API keys and cloud credentials.

- Phishing-resistant authentication for people, especially administrators.
- **Short-lived, narrowly scoped credentials** for services and agents; no long-lived keys in code, configuration or environment files ([Agent Identity](agent-identity.md)).
- Secrets scanning on repositories, images and build logs, with automatic revocation of anything found.
- Detection of credential use from unexpected places, and revocation that works in minutes.

### 4. Segment so one foothold is not everything

- Separate networks and identities so a compromised host or service cannot reach the domain controller, the payment systems or the model provider keys.
- Restrict egress from servers, especially those running AI tooling, to named destinations.
- Treat AI platforms as a separate, high-value zone: they hold keys to many providers and broad data access.

### 5. Detect and contain at machine speed

People cannot triage at the speed agents attack. Split the work:

- **Automation contains**: isolate a host, disable an account, revoke a token, block an address, when high-confidence rules fire. These actions should be reversible.
- **People decide**: anything destructive, anything that affects customers, and every return to normal. A wrong automated response is itself an incident ([Stopping](stopping.md)).
- **AI triages and explains**: a model reads the alerts and telemetry across systems, joins them up and tells the analyst what happened and what to look at first ([Monitoring](monitoring.md)). This is the same pattern as monitoring your own agents: AI warns, people and pre-approved automation act.

Measure time to detect and time to contain in minutes, and test them with exercises.

### 6. Use AI on the defending side

- **Find your own vulnerabilities first.** AI-assisted code review, fuzzing and penetration testing are now practical; research systems have found real vulnerabilities in widely used open-source software. Point them at your own code and estate before an attacker points theirs.
- **Speed up fixing.** Coding assistants can draft patches and upgrades for known vulnerabilities, with tests, for people to review.
- **Write detections faster.** Models can turn a threat report into draft detection rules and hunting queries for analysts to tune.
- **Red-team continuously.** Agent-based testing can run far more often than an annual penetration test.

Hold these tools to the same controls as any agent: scoped, sandboxed, logged, and never pointed at systems you do not own or have permission to test.

### 7. Expect attackers to target your agents

Attackers' tools also read content you control. Some defenders have planted prompt injections in their own sites to identify or derail visiting attack agents. Your own agents face the same trick from the sites and documents they read ([Prompt Injection](prompt-injection.md)).

## Questions for the review

- Is the external attack surface known continuously, with an owner for everything exposed?
- How long does it take to patch, or compensate for, a critical internet-facing vulnerability?
- Are credentials short-lived and scoped, and how fast can one be revoked?
- Which containment actions are automated, and which need a person?
- What are the measured times to detect and contain?
- Is AI used to find and fix your own vulnerabilities before attackers do?

!!! info "References"
    - [Google Threat Intelligence: Agentic threat activity crosses a significant threshold](https://cloud.google.com/blog/topics/threat-intelligence/agentic-threat-activity-crosses-a-significant-threshold)
    - [Anthropic: Disrupting the first reported AI-orchestrated cyber espionage campaign](https://www.anthropic.com/news/disrupting-AI-espionage)
    - [CISA Known Exploited Vulnerabilities Catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog)
    - [FIRST: Exploit Prediction Scoring System (EPSS)](https://www.first.org/epss/)
    - [MITRE ATT&CK](https://attack.mitre.org/)
    - [NIST Cybersecurity Framework 2.0](https://www.nist.gov/cyberframework)
