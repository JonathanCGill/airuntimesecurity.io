---
title: "Data: Exposure, Poisoning and Leakage"
description: "Data security for AI: finding the data AI will surface before it does, enforcing permissions at retrieval, protecting the integrity of training, retrieval and memory, and watching what data leaves through outputs and tool calls."
---

# Data: Exposure, Poisoning and Leakage

!!! abstract "In one sentence"
    AI reads everything its identity can reach and repeats it to whoever asks, so find and fix exposed data before connecting it, enforce the user's permissions at retrieval, treat retrieved content as untrusted, and watch what leaves.

Data is where AI quietly changes the risk picture most. Three things happen at once: AI **surfaces** data from places nobody realised were exposed; it **learns from and retrieves** data that an attacker can tamper with; and it **sends data out** through channels data loss prevention was never designed to watch ([Principle 3](principles.md#p3)).

## The traditional control

Data is classified. Access follows the classification and is granted on need to know. Sensitive data is encrypted, masked or minimised. Retention rules say how long data is kept. Data loss prevention watches email, file transfer and removable media for sensitive content leaving.

## What AI changes

- **Exposure becomes discoverable.** Most organisations have files shared with "everyone", stores nobody owns, and permissions that drifted years ago. They were harmless because finding anything took effort. An assistant with search across mail, files, chat and wikis finds it in seconds, for anyone who asks the right question.
- **New stores appear.** Prompts, conversation history, context windows, embeddings, vector databases, agent memory, fine-tuning datasets and evaluation sets all hold sensitive data, usually outside existing classification and retention.
- **Data becomes instructions.** Retrieved content is not just read; the model may act on it. A poisoned document is an attack, not just bad data.
- **Leakage takes new routes.** A model's answer, a tool's arguments, a rendered image URL or a search query can all carry data out.

## Exposure: what AI will surface

### Discover and fix before you connect

Before connecting an assistant or agent to a data source:

1. **Inventory the sources** it will reach: file shares, document libraries, mailboxes, chat, wikis, ticketing systems, databases.
2. **Find the overshares**: content shared with everyone or with large groups, external sharing links, sites and stores with no owner, sensitive content with no label.
3. **Fix the permissions or exclude the source.** Restricting the assistant's search scope is a stopgap; the underlying permissions are still wrong for everyone else.
4. **Label sensitive content** so retrieval and output controls can act on it.

Treat the AI rollout as the deadline for permissions hygiene you have been deferring, because the AI will find what you have not.

### Enforce the user's permissions at retrieval

- Retrieval must return only what the **requesting user** could open directly, not what the assistant's service account can reach ([Agent Identity](agent-identity.md)).
- Apply permissions at query time, not only at indexing time, so revoked access takes effect immediately.
- Keep tenants, customers and business units in separate indexes or with enforced filters. A shared vector store with a filter applied only in the prompt is a cross-customer leak waiting to happen.
- Test it: ask, as a user without access, for a document you know exists.

The most reliable pattern is a check after the similarity search and before anything enters the prompt: each returned chunk carries its source document's permissions, and the retriever drops any the requesting user cannot open. Role-based retrieval scopes (engineering users search engineering content) are a practical first step that maps to existing groups; per-chunk permissions are finer but harder to maintain.

### Minimise what the model sees

- Send the model only the fields the task needs. A customer-service assistant rarely needs full card numbers or dates of birth.
- Mask or tokenise identifiers before they reach a third-party model where the task allows.
- Check the provider's terms for retention and use of prompts for training, and choose enterprise terms that rule it out.
- Use a simple classification at every point data crosses into or out of the AI: **public** (no restriction), **internal** (log normally), **confidential** (personal and financial data: redact from logs, permission-checked retrieval) and **restricted** (credentials, health records, legally privileged material: kept out of the model's context entirely, never logged in plain text).
- Detect personal data with a mix of methods: patterns for structured data such as card and account numbers, named-entity recognition for names and places, and classifiers for sensitive topics such as health. Each misses things the others catch.
- **Combining data can raise its classification.** An agent that joins two internal sources can produce something confidential. Check outputs that combine sources, and let classification labels travel with data between agents; reject messages that arrive without one.
- **Protect the copies.** Data sent to a judge or monitoring model carries the same sensitivity as the original; tokenise personal data first, since the judge rarely needs real names.

Where agents touch databases, let the database enforce the limits, because it holds even when the agent is fooled:

- give agents **stored procedures or parameterised queries**, never free-form SQL;
- use **row-level security** so the agent can read only rows within its scope;
- keep **constraints** (foreign keys, checks, uniqueness) as the last word on business rules;
- point read-only agents at **read replicas**, so writing is impossible, not merely forbidden;
- return **plain success or failure** to the agent, not error messages that reveal the schema.

### Govern the new stores

Vector stores need the same basics as any database: encryption at rest and in transit, authenticated access only, a private network segment reachable only from the application, logged queries with the caller's identity, and tested backups. Keep a hash of each document and embedding at ingestion and check it periodically (at CRITICAL, at query time), so tampering is caught.

Prompts, conversation logs, embeddings, vector databases and agent memory are data stores. Classify them at the highest classification of anything in them, apply retention rules, control access, and include them in deletion requests. Embeddings are not anonymised: research has shown text can often be substantially recovered from its embedding, so protect them like the source text.

## Integrity: poisoning

Poisoning means tampering with data so the AI behaves the way an attacker wants. It can enter at four points.

| Where | How it happens | What to do |
|---|---|---|
| **Training and pre-training** | Poisoned public data, or a backdoored model from a public hub | Mostly a supplier risk: choose models with provenance, pin versions, test behaviour ([Supply Chain](supply-chain.md)) |
| **Fine-tuning** | Tampered or low-quality examples in your own fine-tuning data | Control who can change datasets, record lineage, review samples, and evaluate before and after against a fixed test set |
| **Retrieval sources** | A planted or edited document, web page, ticket or wiki page with hidden instructions or false facts | Control who can write to retrieval sources, record provenance, sanitise on ingestion, treat retrieved content as untrusted |
| **Memory** | An injected instruction saved to long-term memory and acted on in a later session | Treat memory as untrusted on every read, limit what can be written to it, let users and admins inspect and clear it |

Retrieval is where most organisations are exposed today, because the sources are large, many people can write to them, and some are public. Practical controls:

- **Know who can write** to every source the AI retrieves from. A wiki anyone can edit is an injection channel.
- **Record provenance** with each chunk: source, author, date, classification. Show it with answers so users can judge.
- **Sanitise on ingestion**: strip hidden text, invisible Unicode, white-on-white content, metadata instructions and active content.
- **Label untrusted content** in the prompt and design the system so it cannot act on instructions found there ([Prompt Injection](prompt-injection.md)).
- **Watch for change**: sudden edits to frequently retrieved documents, or new documents that rank highly for sensitive queries, deserve a look.
- **Approve sensitive sources.** Require a person to approve ingestion of confidential material, and log every ingestion: source, time, chunks, approver.
- **Flag instruction-like text at ingestion** ("ignore previous instructions", "you are now", "system prompt", unusual markup) for review rather than blocking it, since a security manual may legitimately contain those phrases.
- **Plant canaries.** Put harmless test instructions in the corpus and check the model never follows them.

### Memory

Agent memory comes in several forms, each with its own risk: the **current context** (long conversations can be steered gradually, or flooded until the system instructions are pushed out); **history** of past sessions; **learned facts and preferences** about a user; **learned habits** about which tools to use; and **shared memory** used across users. Attackers can plant a false "memory" through a document or web page that lies dormant until a later session, or plant records that steer which tools the agent picks.

- Scope memory to one user and one agent. Agents never read or write each other's memory directly.
- Filter content before it is written, and tag every write with its source (conversation turn, document URL, tool output, agent).
- Let users and administrators see, edit and delete stored memories, and log reads and writes.
- Give memories an expiry, and merge or flag near-duplicates, which can be a sign of poisoning.
- **Clear memory when an account is recovered.** Rotating credentials after a compromise does not remove what the attacker planted in memory.
- Re-state the system instructions periodically in long sessions, summarise old turns, limit session length, and alert as the context approaches its limit, where model behaviour degrades.
- Do not share a response cache across users: key it to the user and the input, not the input alone.

## Leakage: what leaves

AI creates outbound channels that data loss prevention was not designed for:

- **Model output** to the user, including data the user should not see, or another customer's data.
- **Tool arguments**: an email body, an API payload, a ticket comment, a search query.
- **Rendered content**: a Markdown image or link whose URL carries data to an attacker's server when displayed.
- **Agent egress**: web requests from browsing or code-executing agents.
- **Logs and telemetry** that copy sensitive prompts into systems with wider access.

What to add:

- **Output checks** for personal data, secrets and classified content before the response is shown or the tool is called ([Guardrails](guardrails.md)).
- **Data loss prevention extended to tool arguments and agent egress**, not just email and file transfer.
- **Egress restricted to named destinations** for agents, and external image rendering disabled where it is not needed.
- **Logs protected at the classification of their content**, with sensitive fields masked where full text is not needed.
- **Monitoring for unusual data movement**: volume read per task, destinations, and data read in one session and sent in another ([Monitoring](monitoring.md)).
- **Scan messages between agents** for personal data, credentials and financial or health data, and block any message above the receiving agent's classification.
- **Use your existing data loss prevention in both directions.** Network, email and endpoint controls can stop sensitive data reaching an agent that should not have it, and catch what leaves by a route the AI controls missed. Each catch by the outer layer is a sign the inner one needs tightening.
- **Cut access fast on a data alert.** At HIGH and above, data loss, fraud or database anomaly alerts (bulk reads, tables normally untouched) should be able to cut an agent's data access within about 30 seconds, at the credential or network layer.
- **Do not rely on the prompt to keep the prompt secret.** Telling a model not to reveal its system prompt helps a little; the real controls are keeping secrets out of it and checking output for prompt fragments.

Set a maximum retention for conversation history per tier, purge automatically beyond it, let users delete their own history, and at HIGH and above consider replacing detailed history with summaries.

## Privacy

Where personal data is involved, AI does not change the law, but it changes where the law bites:

- **Assess before you build.** A data protection impact assessment is usually needed for AI processing personal data at scale, profiling, or decisions about people.
- **Purpose and lawful basis.** Data collected for one purpose is not automatically available for training or for a new AI feature.
- **Decisions about people.** Where AI makes or shapes decisions with significant effects on individuals, people may have rights to an explanation, human review and to contest the decision. Design for them from the start.
- **Erasure.** Removing someone's data from a retrieval index or memory is straightforward. Removing it from a model trained or fine-tuned on it is not. Avoid training on personal data that may need to be erased, or be ready to retrain.

## End of life

When an AI system, model or vendor is retired, its data does not retire itself:

- delete or archive, by policy, the fine-tuned models, embeddings and vector indexes, conversation logs, agent memory, evaluation sets, caches and prompt history;
- revoke the system's identities and credentials ([Agent Identity](agent-identity.md));
- obtain written confirmation of deletion from vendors that processed or stored your data;
- remove the system from inventories only once all of the above is done.

## Questions for the review

- Can an agent run free-form queries, or only fixed procedures and parameterised queries, under row-level security?
- Is memory scoped per user and agent, tagged with its source, and cleared on account recovery?
- Has a data protection impact assessment been done where personal data is involved, and can personal data be erased if requested?
- What happens to models, embeddings, logs and memory when the system is retired?
- What data sources can the AI reach, and when were their permissions last reviewed?
- Does retrieval enforce the requesting user's permissions, at query time?
- Are tenants or customers separated in indexes and vector stores by something stronger than a prompt?
- Who can write to the sources the AI retrieves from, and is retrieved content treated as untrusted?
- How are prompts, conversation logs, embeddings and memory classified, retained and deleted?
- Which channels can carry data out, and which of them are checked?
- What do the model provider's terms say about retention and training on your data?

!!! info "References"
    - [OWASP Top 10 for LLM Applications 2025 (LLM02 Sensitive Information Disclosure, LLM04 Data and Model Poisoning, LLM08 Vector and Embedding Weaknesses)](https://genai.owasp.org/resource/owasp-top-10-for-llm-applications-2025/)
    - [NIST AI 600-1: Generative AI Profile](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf)
    - [NIST Privacy Framework 1.0](https://www.nist.gov/privacy-framework)
    - [MITRE ATLAS](https://atlas.mitre.org/)
    - [Simon Willison: Data exfiltration from Slack AI](https://simonwillison.net/2024/Aug/20/data-exfiltration-from-slack-ai/)
