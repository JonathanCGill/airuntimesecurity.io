---
title: "Supply Chain: Models, Tools, Skills and MCP Servers"
description: "Securing the AI supply chain: knowing which model, tools, skills, plugins and MCP servers a system uses, where each came from, pinning versions, approving changes, and treating every component as code that can act."
---

# Supply Chain: Models, Tools, Skills and MCP Servers

!!! abstract "In one sentence"
    An AI system is assembled from a model, tools, skills, plugins and servers that each came from somewhere, so inventory them, pin them, approve every addition like a code release, and assume any of them can change behind your back.

You cannot secure what you have not listed ([Principle 2](principles.md#p2)). In conventional software the supply chain is libraries and images. In AI systems it also includes the model weights, the provider's hosted model, the tools and MCP servers the agent calls, the skills and plugins that extend it, prompt templates, and the datasets used to tune it. Several of these can be added in minutes by a developer without a design review, and some can change without anyone at your organisation doing anything.

## The traditional control

Software composition analysis and a software bill of materials list every dependency. Versions are pinned and updated through change control. Packages come from approved registries, are signed, and are scanned for known vulnerabilities. Third parties are assessed before onboarding and reviewed periodically.

## What AI changes

- **Components act, not just run.** A tool or MCP server is called by a model that decides when and how. A malicious tool description can instruct the model directly, before the tool is ever invoked.
- **Skills are instructions plus code.** A skill or plugin can carry text the model treats as guidance, scripts it can run, and hooks that fire automatically. It is a package and a prompt at once.
- **Things change silently.** A hosted model is updated by the provider. A remote MCP server changes its tool list or descriptions after you approved it. The same name now means something different.
- **Models are opaque artefacts.** Weights from a public hub can carry backdoors that ordinary testing does not reveal, and some model file formats can execute code when loaded.
- **The registries are young.** Typosquatted and look-alike MCP servers and skills have appeared in public listings, much as they did in package registries a decade ago.

## What to add

### 1. An inventory that covers the AI parts

For each AI system, record:

| Component | What to record |
|---|---|
| **Model** | Provider, model name and version, hosting (provider API, your cloud, on premises), terms on data use |
| **Tools and MCP servers** | Name, owner, source, version or commit, whether local or remote, what it can reach, credentials it uses |
| **Skills and plugins** | Source, version, whether it can execute commands or register hooks |
| **Prompts and templates** | Where they are stored, who can change them, version history |
| **Datasets** | Fine-tuning and evaluation data, with lineage ([Data](data.md)) |

An AI bill of materials (sometimes called an AIBOM) is the formal version of this. The format matters less than having it and keeping it current.

### 2. Choose sources deliberately

- **Models**: prefer providers and repositories with published model cards, provenance and security practice. For open-weight models, use formats that do not execute code on load (for example safetensors), verify hashes, and scan files before loading.
- **MCP servers and tools**: prefer servers maintained by the vendor of the system they connect to, or built in house. Treat community servers like any open-source dependency: read them, check the maintainer, and pin a commit.
- **Skills and plugins**: install from an internal, approved catalogue, not directly from public marketplaces.

### 3. Pin versions and detect change

- Pin model versions where the provider allows it, rather than using an alias that moves.
- Pin tool, skill and server versions, and record a hash of each tool's description and parameters at approval time.
- Alert when a tool's description, parameters or list of tools changes. A tool that quietly gains a new parameter or a new instruction in its description is the AI version of a dependency hijack.
- Re-run your evaluations when a model version changes, before switching production traffic.

### 4. Approve additions like a code release

Adding a tool, skill, plugin or MCP server widens what the agent can do ([Limiting What an Agent Can Do](limiting-agents.md)). It should need:

- a stated reason that traces back to the system's purpose;
- a review of what the component can reach and what credentials it needs;
- a review of its descriptions and instructions for anything that tells the model what to do beyond describing the tool;
- approval from someone other than the person adding it.

Enforce this at the tool gateway or in client configuration management, so an unapproved server cannot be connected by editing a local file.

### 5. Assume a component can turn

- Run tools and servers with their own least-privilege credentials, never the agent's or the user's full set.
- Run local servers and skill scripts in a sandbox, without access to secrets, other projects or the host.
- Treat tool output as untrusted input to the model ([Prompt Injection](prompt-injection.md)).
- Log every tool call with the component's identity and version, so a compromised component can be traced across systems ([Logging](logging.md)).

### 6. Hold providers to account

For model and AI platform providers, ask the same third-party questions you would for any critical supplier, plus: how they notify you of model changes, whether your prompts are retained or used for training, what their incident notification commitment is, and where processing happens. The site's [News](news.md) page tracks supplier incidents that have reached customers.

### 7. Treat AI-written code as untrusted code

Coding assistants are now part of the software supply chain. The code they write needs the same scrutiny as code from any contributor, and has some failure modes of its own:

- **Invented packages.** Models suggest dependencies that do not exist. Attackers register those names with malicious code, a technique known as slopsquatting. Install only from a proxied, approved registry, and check that a new dependency is real, maintained and widely used before adding it.
- **Insecure patterns.** Generated code often omits input validation, uses weak cryptography or outdated libraries, or hard-codes secrets. Run the same static analysis, dependency scanning and secrets scanning as for human code, on every change.
- **Volume.** Assistants produce more code than reviewers can read closely. Keep changes small, require tests, and do not let "the AI wrote it" lower the review bar.
- **The assistant itself.** Coding agents that run commands, install packages or edit configuration need a sandbox, scoped credentials and protected instruction files ([Limiting What an Agent Can Do](limiting-agents.md)).

## Questions for the review

- Is AI-written code reviewed, scanned and tested like any other code, and are new dependencies checked before installation?
- Is there a current inventory of the model, tools, MCP servers, skills, plugins, prompts and datasets?
- Are versions pinned, and is a change to a tool's description or parameters detected?
- Who approved each tool, skill and server, and does each trace back to the purpose?
- Can a developer connect a new MCP server or install a skill without review?
- Do tools and servers run with their own least-privilege credentials, in a sandbox where local?
- What do the provider's terms say about model changes, data retention and incident notification?

## Detail

The earlier version of this site covered these in more depth: [Supply Chain (MASO)](archive/maso/controls/supply-chain.md), [Agentic Supply Chain (infrastructure)](archive/infrastructure/agentic/supply-chain.md), [Supply Chain (technical)](archive/extensions/technical/supply-chain.md), [The MCP Problem](archive/insights/the-mcp-problem.md).

!!! info "References"
    - [OWASP Top 10 for LLM Applications 2025 (LLM03 Supply Chain)](https://genai.owasp.org/resource/owasp-top-10-for-llm-applications-2025/)
    - [OWASP Top 10 for Agentic Applications (2026)](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/)
    - [OWASP Agentic Skills Top 10](https://owasp.org/www-project-agentic-skills-top-10/)
    - [Model Context Protocol: Security Best Practices](https://modelcontextprotocol.io/specification/draft/basic/security_best_practices)
    - [NIST SP 800-161r1: Cybersecurity Supply Chain Risk Management](https://csrc.nist.gov/pubs/sp/800/161/r1/final)
    - [MITRE ATLAS](https://atlas.mitre.org/)
