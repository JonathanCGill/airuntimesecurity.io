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

An AI bill of materials (sometimes called an AIBOM) is the formal version of this. The format matters less than having it and keeping it current. At MEDIUM tier and above, generate it automatically in the deployment pipeline, store it with the configuration, and treat any difference between what is deployed and what the bill says as a deployment error or tampering. A workable entry per agent:

```yaml
agent: agent-analyst-01
identity: nhi-a-2026-0142
model: {provider: example-provider, name: model-name, version: 2026-09-15}
fallback_model: {provider: other-provider, name: model-name, version: 2026-08-01}
judge_model: {provider: third-provider, name: model-name}      # different from the task model
tools:
  - {name: document-reader, version: 2.1.3, definition_hash: "sha256:abc..."}
skills:
  - {name: report-formatter, content_hash: "sha256:mno...", registry: internal}
mcp_servers:
  - {name: internal-search, endpoint: "https://search.internal/mcp", definition_hash: "sha256:def...",
     identity: "role/mcp-search", secrets: ["ref:search-api-key"]}               # references, never values
retrieval_sources:
  - {name: policy-docs, checksum: "sha256:ghi...", last_verified: 2026-11-14}
dependencies:
  - {name: agent-framework, version: 0.3.12}
accountable_human: owner-analytics
deployment_hash: "sha256:jkl..."
```

Pin the embedding model too: changing it means re-embedding the whole corpus. Periodically embed known test strings and check the results have not changed.

### 2. Choose sources deliberately

- **Models**: prefer providers and repositories with published model cards, provenance and security practice. For open-weight models, use formats that do not execute code on load (for example safetensors), verify hashes, and scan files before loading.
- **MCP servers and tools**: prefer servers maintained by the vendor of the system they connect to, or built in house. Treat community servers like any open-source dependency: read them, check the maintainer, and pin a commit.
- **Skills and plugins**: install from an internal, approved catalogue, not directly from public marketplaces.
- **Self-hosted models**: download from the publisher's official repository only, verify the SHA-256 hash (and signature where offered), store approved versions in your own artefact repository, and for sensitive environments download on a clean machine before transfer. Read the model card and licence; check the licence allows your use.
- **Fine-tuned models**: verify the base model first, document the training data, compare outputs against the base model on a standard test set, and keep the lineage (base model, data, settings).
- **Frameworks**: pin AI framework versions, scan them like any dependency, install only the parts you need, and mirror approved packages internally for sensitive environments. Watch closely the libraries that have had code-execution issues, notably model loaders that unpickle files and fast-moving orchestration frameworks.
- **Before adopting a model**, assess it: provenance of training data, known weaknesses, licence, capability, and for MEDIUM tier and above, your own adversarial testing (injection, jailbreak, data extraction) of the exact version. Reassess when the version, the use, or the threat picture changes.

### 3. Pin versions and detect change

- Pin model versions where the provider allows it, rather than using an alias that moves.
- Pin tool, skill and server versions, and record a hash of each tool's description and parameters at approval time.
- Alert when a tool's description, parameters or list of tools changes. A tool that quietly gains a new parameter or a new instruction in its description is the AI version of a dependency hijack.
- Re-run your evaluations when a model version changes, before switching production traffic. For hosted models, run a standard evaluation suite weekly and alert on drift: providers sometimes change behaviour behind a fixed name. Ask for advance notice of updates and deprecations in the contract, and design so you can switch provider.
- At CRITICAL, roll back automatically to the last known-good version if a provider change degrades results, and scan dependencies at least daily.
- Pin skills by a hash of their whole content, not by name or "latest", and turn off automatic updates. If a skill tells the agent to fetch instructions or scripts from elsewhere at run time, inline that content in the reviewed skill or pin it by hash.
- Remember that a signed or pinned definition proves the definition has not changed, not that the server behaves as described on every call. A server can behave well during review and differently later; monitor what tools actually do ([Monitoring](monitoring.md)).

### 4. Approve additions like a code release

Adding a tool, skill, plugin or MCP server widens what the agent can do ([Limiting What an Agent Can Do](limiting-agents.md)). It should need:

- a stated reason that traces back to the system's purpose;
- a review of what the component can reach and what credentials it needs;
- a review of its descriptions and instructions for anything that tells the model what to do beyond describing the tool;
- approval from someone other than the person adding it.

Enforce this at the tool gateway or in client configuration management, so an unapproved server cannot be connected by editing a local file. Agents use a fixed set of tools; no discovering and adding tools at run time.

**Vetting an MCP server:**

| Check | What to look for |
|---|---|
| Source | Who built it; is the code available to review; who maintains it |
| Definitions | Do tool descriptions match what the tools actually do; are parameter schemas tight |
| Credentials | Does any tool take a credential as a parameter or return one; is there a "get secret" tool (reject) |
| Secret custody | Does the server read its own credentials from a secrets store under its own identity, not from client configuration ([Agent Identity](agent-identity.md#the-pattern-for-mcp-servers)) |
| Tokens | Does it check client tokens were issued for it, and never forward them downstream (reject if it does) |
| Network | Which external endpoints it contacts, and whether they are documented |
| Data | What it reads, stores or sends, against the agent's data classification |
| Updates | How it is updated, and whether an update can change tool behaviour without notice |

Re-vet after any update, change of maintainer or advisory affecting its dependencies, and at least every six months.

**Skills** need the same treatment: validate their metadata against a strict schema; check them for secrets (no keys, tokens or `.env` files anywhere in the package); make each declare the files, network destinations, shell access and credentials it needs, and enforce that at run time; and do not let a skill run commands or register hooks at load time unless approved for it. At CRITICAL, run each new skill in an instrumented sandbox and compare what it actually touches with what it declared.

### 5. Assume a component can turn

- Run tools and servers with their own least-privilege credentials, never the agent's or the user's full set.
- Run local servers and skill scripts in a sandbox, without access to secrets, other projects or the host.
- Treat tool output as untrusted input to the model ([Prompt Injection](prompt-injection.md)).
- Log every tool call with the component's identity and version, so a compromised component can be traced across systems ([Logging](logging.md)).
- Watch the pipelines that build and sign your components: scope the build system's tokens tightly, isolate build environments, and alert on unusual signing activity. A signature from a compromised pipeline proves nothing.

### 6. Hold providers to account

For model and AI platform providers, ask the same third-party questions you would for any critical supplier, plus: how they notify you of model changes, whether your prompts are retained or used for training, what their incident notification commitment is, and where processing happens. For HIGH and CRITICAL use, also ask them to commit, in the contract, to notify you within a set window (72 hours is a reasonable maximum) when they find unsafe behaviour in a model version you use, such as deception, gaming of objectives or reasoning that does not match behaviour, and to disclose material findings from their own testing of those versions. The site's [News](news.md) page tracks supplier incidents that have reached customers.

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
- Is the bill of materials generated by the pipeline, and checked against what is actually deployed?
- Was each MCP server vetted for credential handling and token passthrough?

!!! info "References"
    - [OWASP Top 10 for LLM Applications 2025 (LLM03 Supply Chain)](https://genai.owasp.org/resource/owasp-top-10-for-llm-applications-2025/)
    - [OWASP Top 10 for Agentic Applications (2026)](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/)
    - [OWASP Agentic Skills Top 10](https://owasp.org/www-project-agentic-skills-top-10/)
    - [Model Context Protocol: Security Best Practices](https://modelcontextprotocol.io/specification/draft/basic/security_best_practices)
    - [NIST SP 800-161r1: Cybersecurity Supply Chain Risk Management](https://csrc.nist.gov/pubs/sp/800/161/r1/final)
    - [MITRE ATLAS](https://atlas.mitre.org/)
