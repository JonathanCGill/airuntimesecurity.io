---
title: "Keeping Up: Patching and Post-Quantum Cryptography"
description: "How to keep up with patching when exploits arrive in hours, including AI components that change weekly, and how to prepare for post-quantum cryptography with an inventory, crypto agility and a migration plan aligned to official timelines."
---

# Keeping Up: Patching and Post-Quantum Cryptography

!!! abstract "In one sentence"
    You cannot patch everything fast, so know what you run, patch what is exposed and exploited first, compensate the same day when you cannot patch, automate the rest, and start the post-quantum move now with an inventory of where cryptography is used.

Patching and cryptography are the two maintenance jobs that never finish, and both have just become more urgent. Exploits now follow patches within hours ([Defending at Machine Speed](defending-at-speed.md)). Post-quantum cryptography standards are published, and governments have set dates for moving off today's public-key algorithms. AI adds new components to patch, and also new help with the work.

## The traditional control

Vulnerability scanning, a severity-based patch policy (for example critical within 14 or 30 days), monthly patch cycles, change approval, and exceptions for systems that cannot be patched. Cryptography is set by standards and policy, with certificates and keys managed by a central team.

## What AI changes

- **The patch window shrinks.** Severity-based deadlines measured in weeks are too slow for vulnerabilities that are known to be exploited.
- **AI stacks change weekly.** Orchestration frameworks, model gateways, MCP servers and agent SDKs release often, carry many dependencies, and are frequently deployed outside normal patch processes. Google counted [2,076 AI-related CVEs, about half in the orchestration layer](news.md#2026-09-30-google-counts-2076-ai-related-cves-and-half-of-them-are-in-the-orchestration-layer).
- **Upstream can be poisoned.** A compromised release of a popular AI library can [arrive through your own update process](news.md#2026-10-23-litellms-poisoned-11070-release-traces-back-to-a-master-key-nobody-revoked-in-may), so "patch fast" has to be balanced with "check what you install".
- **AI helps with the work.** Models can triage advisories against your inventory, draft upgrades and fixes, and find where cryptography is used in code.

## Patching at speed

### 1. Know what you run

You cannot patch what you have not listed. Keep a software inventory (a software bill of materials, SBOM) for every application and image, including AI components: frameworks, gateways, MCP servers, model-serving software ([Supply Chain](supply-chain.md)). The test: when an advisory lands, can you list every affected system within an hour?

### 2. Prioritise by exposure and exploitation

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

### 3. Compensate when you cannot patch in time

A same-day compensating control buys time: a web application firewall or gateway rule, disabling the vulnerable feature, removing internet exposure, or tightening egress. Record it and remove it when the patch lands.

### 4. Automate the routine

- Automated dependency updates with tests, merged automatically for low-risk changes that pass.
- Immutable images rebuilt on a schedule, so patching is redeployment, not hand-editing servers.
- Canary or staged rollout so a bad patch is caught on a small share of traffic ([Changing a Live System](changing-live-systems.md)).
- Evaluations run when an AI framework or model changes, because a "minor" upgrade can change behaviour.

### 5. Do not let speed open the supply chain

- Pin versions and verify signatures or hashes; let the update tool propose, not silently apply, new versions of high-trust components.
- Hold brand-new releases of critical dependencies for a short soak period unless they fix an exploited vulnerability.
- Build from trusted sources with provenance (for example SLSA-style build attestations).

### 6. Use AI to go faster

- Match new advisories against the inventory and say which systems are affected and how they are exposed.
- Draft the upgrade or fix, with tests, as a pull request for a person to review.
- Summarise vendor advisories into "do we need to act, and by when".

Treat its output as a draft: models misread version ranges and invent package names.

## Post-quantum cryptography

### Why it matters now

A large enough quantum computer would break today's public-key cryptography (RSA and elliptic curve), which protects key exchange, signatures and certificates. Nobody knows when that will exist, but two things make it urgent today:

- **Harvest now, decrypt later.** Data captured today can be decrypted when the capability arrives. Anything that must stay confidential for ten years or more is already at risk.
- **Migration takes years.** Cryptography is embedded in products, protocols, hardware and contracts. Previous migrations (away from SHA-1, for example) took a decade.

### What is settled

- **Standards exist.** NIST published the first post-quantum standards in August 2024: **ML-KEM** (FIPS 203) for key establishment, and **ML-DSA** (FIPS 204) and **SLH-DSA** (FIPS 205) for signatures. More are in progress.
- **Timelines exist.** NIST has proposed deprecating today's quantum-vulnerable public-key algorithms from 2030 and disallowing them from 2035. The UK NCSC suggests discovery and planning by 2028, high-priority migration by 2031, and completion by 2035. Check the official sources for your jurisdiction and sector; some set earlier dates.
- **Hybrid key exchange is shipping.** Major browsers and content delivery networks already combine a classical and a post-quantum key exchange in TLS, so much web traffic is already protected against harvest-now attacks.

### What to do

1. **Inventory your cryptography.** Where is public-key cryptography used: TLS, VPNs, code signing, certificates, identity tokens, databases, hardware security modules, embedded devices, third-party products? A cryptographic bill of materials is the goal. AI-assisted code search helps find algorithm use in your own code.
2. **Rank by data lifetime and exposure.** Long-lived confidential data in transit over public networks comes first, then long-lived signatures (firmware, documents), then the rest.
3. **Build crypto agility.** Make algorithms configuration, not code. Centralise cryptographic libraries and certificate management so a change is a rollout, not a rewrite.
4. **Ask suppliers** for their post-quantum roadmap and dates, and put them in contracts and procurement requirements.
5. **Turn on hybrid key exchange** where your platforms support it, starting with external TLS.
6. **Test**: post-quantum keys and signatures are larger, which can break protocols, packet sizes and old devices.

AI systems are not special here: model API traffic, agent-to-tool connections and stored conversation data use the same TLS and storage encryption, and belong in the same inventory.

## Questions for the review

- When an advisory lands, how quickly can you list every affected system, including AI components?
- How is patching prioritised, and what is the target for known-exploited, exposed vulnerabilities?
- What is the compensating control when a patch cannot be applied in time?
- Are AI frameworks, gateways and MCP servers inside the normal patch process?
- Is there an inventory of where public-key cryptography is used, and a plan with dates for post-quantum migration?
- Can algorithms be changed by configuration, and what do critical suppliers say about their roadmaps?

!!! info "References"
    - [CISA Known Exploited Vulnerabilities Catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog)
    - [FIRST: Exploit Prediction Scoring System (EPSS)](https://www.first.org/epss/)
    - [NIST SP 800-218: Secure Software Development Framework](https://csrc.nist.gov/pubs/sp/800/218/final)
    - [SLSA: Supply-chain Levels for Software Artifacts](https://slsa.dev/)
    - [NIST Post-Quantum Cryptography project](https://csrc.nist.gov/projects/post-quantum-cryptography)
    - [NIST FIPS 203: ML-KEM](https://csrc.nist.gov/pubs/fips/203/final)
    - [NIST FIPS 204: ML-DSA](https://csrc.nist.gov/pubs/fips/204/final)
    - [NIST FIPS 205: SLH-DSA](https://csrc.nist.gov/pubs/fips/205/final)
    - [NIST IR 8547: Transition to Post-Quantum Cryptography Standards (draft)](https://csrc.nist.gov/pubs/ir/8547/ipd)
    - [UK NCSC: Timelines for migration to post-quantum cryptography](https://www.ncsc.gov.uk/guidance/pqc-migration-timelines)
