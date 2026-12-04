---
title: "Defending at Machine Speed: Exposure, Patching and Cryptography"
description: "Securing infrastructure and applications when attackers use AI agents: shrinking exposure, patching by exploitation rather than severity including AI components, hardening identity, detecting and containing automatically, using AI on the defending side, and preparing for post-quantum cryptography."
---

# Defending at Machine Speed: Exposure, Patching and Cryptography

!!! abstract "In one sentence"
    Attackers' agents now find, exploit and spread faster than people can respond, so shrink what is exposed, patch what is exposed and exploited first, make stolen credentials short-lived and narrow, let automation contain while people decide, and start the post-quantum move now with an inventory of where cryptography is used.

Most of this site is about securing the AI you run. This page is about the other side: AI used against everything you run. The shift is now documented, not predicted. In the second half of 2026, the [News](news.md) page recorded attackers' agents finding a zero-day and gaining root in [eleven minutes](news.md#2026-11-20-amazon-watches-cairn-agents-find-a-zero-day-in-a-medical-imaging-tool-and-take-root-in-eleven-minutes), a framework turning [patches into working exploits without a human](news.md#2026-11-16-google-finds-an-attackers-exploit_agent-turning-patches-into-exploits-without-a-human), crews reaching a [domain controller in twenty minutes](news.md#2026-10-24-crowdstrike-names-four-crews-running-intrusions-through-ai-agents-one-reaching-a-domain-controller-in-twenty-minutes), and a national agency counting [five agent-run attacks, four of which got in](news.md#2026-11-24-switzerland-counts-five-attacks-run-by-ai-agents-and-four-got-in).

Patching and cryptography are the two maintenance jobs that never finish, and both have just become more urgent. Exploits now follow patches within hours, and post-quantum cryptography standards are published, with government dates for moving off today's public-key algorithms.

## The traditional control

Vulnerability scanning and a severity-based patch policy (for example critical within 14 or 30 days) on a monthly cycle, with change approval and exceptions for systems that cannot be patched. Perimeter controls and segmentation. Endpoint detection, a security operations centre triaging alerts, and incident response that starts when an analyst confirms an intrusion. Penetration tests once or twice a year. Cryptography set by standards and policy, with certificates and keys managed centrally.

## What AI changes

- **Time to exploit collapses.** Diffing a patch and writing a working exploit used to take skilled people days. Agents now do it in a loop. A monthly patch cycle leaves weeks of exposure to a known, weaponised flaw.
- **Discovery is cheap.** Agents scan, fingerprint and try thousands of credential and path combinations without tiring. Obscure, forgotten and "internal" services get found.
- **Attacks run at machine speed after entry.** Lateral movement that used to take days happens in minutes, often faster than an alert is triaged.
- **The volume rises, and so does the noise.** Agent-driven probing is noisy, but there is more of it, and the dangerous attempt hides in the volume.
- **AI infrastructure is a target too.** Model gateways, orchestrators, MCP servers and annotation tools are web applications, often deployed quickly with authentication off by default, and they hold valuable credentials ([Supply Chain](supply-chain.md)).
- **AI stacks change weekly.** Orchestration frameworks, model gateways, MCP servers and agent SDKs release often, carry many dependencies, and are frequently deployed outside normal patch processes. Google counted [2,076 AI-related CVEs, about half in the orchestration layer](news.md#2026-09-30-google-counts-2076-ai-related-cves-and-half-of-them-are-in-the-orchestration-layer).
- **Upstream can be poisoned.** A compromised release of a popular AI library can [arrive through your own update process](news.md#2026-10-23-litellms-poisoned-11070-release-traces-back-to-a-master-key-nobody-revoked-in-may), so "patch fast" has to be balanced with "check what you install".

## What to add

### 1. Shrink what can be found

- **Know your external attack surface** continuously, not from a spreadsheet: every internet-facing host, API, admin panel, storage bucket and AI endpoint, with an owner.
- **Remove what does not need to be exposed.** Put admin interfaces, model-serving endpoints and internal tools behind identity-aware access, not on the internet.
- **Default to authenticated.** Any service, including development and AI tooling, that is reachable from a network must require authentication. "It is only on the internal network" is not a control against an agent that is already inside.

### 2. Patch at the speed of exploitation

Monthly cycles and severity-based deadlines measured in weeks are too slow for vulnerabilities that attackers' agents can weaponise within hours. You cannot patch everything fast, so patch what is exposed and exploited first, compensate the same day when you cannot patch, and automate the rest.

#### Know what you run

You cannot patch what you have not listed. Keep a software inventory (a software bill of materials, SBOM) for every application and image, including AI components: frameworks, gateways, MCP servers, model-serving software ([Supply Chain](supply-chain.md)). The test: when an advisory lands, can you list every affected system within an hour?

#### Prioritise by exposure and exploitation

Severity scores alone produce too long a list. Rank by:

1. **Known exploited** (for example, on a government known-exploited list).
2. **Likely to be exploited** soon (exploit prediction scores).
3. **Exposed**: internet-facing, or reachable from untrusted content, including AI systems that read external input.
4. **Consequence**: what the system holds and can reach.

| Situation | Target |
|---|---|
| Known exploited, internet-facing | Hours to days; compensate the same day |
| Critical, exposed, not yet exploited | Days |
| Critical, internal only | Within the normal emergency window |
| Everything else | Normal cycle, automated where possible |

#### Compensate when you cannot patch in time

A same-day compensating control buys time: a web application firewall or gateway rule, disabling the vulnerable feature, removing internet exposure, or tightening egress. Record it and remove it when the patch lands.

#### Automate the routine

- Automated dependency updates with tests, merged automatically for low-risk changes that pass.
- Immutable images rebuilt on a schedule, so patching is redeployment, not hand-editing servers.
- Canary or staged rollout so a bad patch is caught on a small share of traffic ([Changing a Live System](changing-live-systems.md)).
- Evaluations run when an AI framework or model changes, because a "minor" upgrade can change behaviour.

#### Do not let speed open the supply chain

- Pin versions and verify signatures or hashes; let the update tool propose, not silently apply, new versions of high-trust components.
- Hold brand-new releases of critical dependencies for a short soak period unless they fix an exploited vulnerability.
- Build from trusted sources with provenance (for example SLSA-style build attestations).

#### Use AI to go faster

- Match new advisories against the inventory and say which systems are affected and how they are exposed.
- Draft the upgrade or fix, with tests, as a pull request for a person to review.
- Summarise vendor advisories into "do we need to act, and by when".

Treat its output as a draft: models misread version ranges and invent package names.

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

## Post-quantum cryptography

### Why it matters now

A large enough quantum computer would break today's public-key cryptography (RSA and elliptic curve), which protects key exchange, signatures and certificates. Nobody knows when that will exist, but two things make it urgent today:

- **Harvest now, decrypt later.** Data captured today can be decrypted when the capability arrives. Anything that must stay confidential for ten years or more is already at risk.
- **Migration takes years.** Cryptography is embedded in products, protocols, hardware and contracts. Previous migrations (away from SHA-1, for example) took a decade.

### What is settled

- **Standards exist.** NIST published the first post-quantum standards in August 2024: **ML-KEM** (FIPS 203) for key establishment, and **ML-DSA** (FIPS 204) and **SLH-DSA** (FIPS 205) for signatures. More are in progress.
- **Timelines exist.** NIST has proposed deprecating today's quantum-vulnerable public-key algorithms from 2030 and disallowing them from 2035. The UK NCSC suggests discovery and planning by 2028, high-priority migration by 2031, and completion by 2035. Check the official sources for your jurisdiction and sector; some set earlier dates.
- **Hybrid key exchange is shipping.** Major browsers and content delivery networks already combine a classical and a post-quantum key exchange in TLS, so much web traffic is already protected against harvest-now attacks.

### What to do about it

1. **Inventory your cryptography.** Where is public-key cryptography used: TLS, VPNs, code signing, certificates, identity tokens, databases, hardware security modules, embedded devices, third-party products? A cryptographic bill of materials is the goal. AI-assisted code search helps find algorithm use in your own code.
2. **Rank by data lifetime and exposure.** Long-lived confidential data in transit over public networks comes first, then long-lived signatures (firmware, documents), then the rest.
3. **Build crypto agility.** Make algorithms configuration, not code. Centralise cryptographic libraries and certificate management so a change is a rollout, not a rewrite.
4. **Ask suppliers** for their post-quantum roadmap and dates, and put them in contracts and procurement requirements.
5. **Turn on hybrid key exchange** where your platforms support it, starting with external TLS.
6. **Test**: post-quantum keys and signatures are larger, which can break protocols, packet sizes and old devices.

AI systems are not special here: model API traffic, agent-to-tool connections and stored conversation data use the same TLS and storage encryption, and belong in the same inventory.

## Questions for the review

- Is the external attack surface known continuously, with an owner for everything exposed?
- When an advisory lands, how quickly can you list every affected system, including AI components?
- How long does it take to patch, or compensate for, a known-exploited, internet-facing vulnerability?
- Are AI frameworks, gateways and MCP servers inside the normal patch process?
- Are credentials short-lived and scoped, and how fast can one be revoked?
- Which containment actions are automated, and which need a person?
- What are the measured times to detect and contain?
- Is AI used to find and fix your own vulnerabilities before attackers do?
- Is there an inventory of where public-key cryptography is used, and a plan with dates for post-quantum migration?
- Can algorithms be changed by configuration, and what do critical suppliers say about their roadmaps?

!!! info "References"
    - [Google Threat Intelligence: Agentic threat activity crosses a significant threshold](https://cloud.google.com/blog/topics/threat-intelligence/agentic-threat-activity-crosses-a-significant-threshold)
    - [Anthropic: Disrupting the first reported AI-orchestrated cyber espionage campaign](https://www.anthropic.com/news/disrupting-AI-espionage)
    - [CISA Known Exploited Vulnerabilities Catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog)
    - [FIRST: Exploit Prediction Scoring System (EPSS)](https://www.first.org/epss/)
    - [MITRE ATT&CK](https://attack.mitre.org/)
    - [NIST Cybersecurity Framework 2.0](https://www.nist.gov/cyberframework)
    - [NIST SP 800-218: Secure Software Development Framework](https://csrc.nist.gov/pubs/sp/800/218/final)
    - [SLSA: Supply-chain Levels for Software Artifacts](https://slsa.dev/)
    - [NIST Post-Quantum Cryptography project](https://csrc.nist.gov/projects/post-quantum-cryptography)
    - [NIST FIPS 203: ML-KEM](https://csrc.nist.gov/pubs/fips/203/final)
    - [NIST FIPS 204: ML-DSA](https://csrc.nist.gov/pubs/fips/204/final)
    - [NIST FIPS 205: SLH-DSA](https://csrc.nist.gov/pubs/fips/205/final)
    - [NIST IR 8547: Transition to Post-Quantum Cryptography Standards (draft)](https://csrc.nist.gov/pubs/ir/8547/ipd)
    - [UK NCSC: Timelines for migration to post-quantum cryptography](https://www.ncsc.gov.uk/guidance/pqc-migration-timelines)
