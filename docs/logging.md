---
title: "Logging: Record What Every Agent Does"
description: "What to log for AI systems so you can detect, investigate and prove: prompts, retrieved content, tool calls, decisions and delegation chains, from sources the agent cannot shape, plus the expected behaviour to compare them against."
---

# Logging: Record What Every Agent Does

!!! abstract "In one sentence"
    Prevention will fail, so record every input, retrieval, tool call, decision and hand-off with the identity behind it, from sources the agent cannot alter, and write down what normal looks like so the records can be checked against it.

Every other runtime control depends on this one ([Principle 4](principles.md#p4)). Monitoring has nothing to read, incident response has nothing to reconstruct, and an auditor has nothing to check if the system did not record what it did. In the incident verdicts on the [News](news.md) page, missing or partial logs are one of the most common reasons an organisation could not say what an agent had done, or for how long.

## The traditional control

Applications and infrastructure send security events to a central log platform. Logs are timestamped, attributed to an identity, protected from tampering and kept for a defined period. The security operations team builds detections on them and uses them in investigations.

## What AI changes

- **The interesting events are new.** A conventional application log shows a request and a response. For an AI system, what matters is what the model was given, what it retrieved, which tools it called with which arguments, and what it decided, and none of that appears in a web server log by default.
- **One request becomes many actions.** An agent may make dozens of tool calls and model calls to complete one task, across several systems. Without a shared trace identifier, those records cannot be joined.
- **Agents call agents.** A single outcome can pass through several agents. The log must show the chain: who asked whom, on whose behalf, with what authority.
- **The agent can describe itself wrongly.** An agent's own account of what it did ("I only read the file") is a claim. The record that counts comes from the platform, the gateway and the system of record.
- **The logs contain sensitive data.** Full prompts and responses can hold personal data, secrets and confidential content.

## What to record

| Event | What to capture |
|---|---|
| **Request** | Trace ID, user identity, agent identity, session, channel, time |
| **Context assembled** | System prompt version, retrieved documents with their source and classification, memory read, tool results fed back |
| **Model call** | Model and version, parameters, input and output (or a protected reference to them), tokens, latency, cost |
| **Guardrail decisions** | Which check ran, result, score, and the action taken |
| **Tool call** | Tool name and version, arguments, result, the credential used, allowed or refused by the gateway |
| **Delegation** | Calling agent, called agent, on whose behalf, the scope passed |
| **Human decisions** | Approvals, rejections and overrides, with who decided and what they were shown |
| **Monitoring and judge results** | What was flagged or decided, and why |
| **Outcome** | What changed in the world: records written, messages sent, payments made |

Log a hash of the system prompt and keep the prompt itself in version control; never log credentials that appear in prompts. Expect volume: one agent task can produce thousands of tokens of logged content, so plan storage and query costs.

For agents, each step in the chain gets its own entry, linked to the one before. A workable format:

```json
{
  "trace_id": "tr-7f3c",
  "chain_id": "ch-91a2",
  "sequence": 4,
  "timestamp": "2026-11-02T14:23:01.456Z",
  "agent_id": "agent-refunds-01",
  "on_behalf_of": "u-48213",
  "action_type": "tool_call",
  "tool": "payments.issue_refund",
  "tool_parameters": {"order_id": "ORD-5521", "amount_gbp": 40},
  "gateway_decision": "allowed",
  "approval": "auto",
  "monitor_flags": [],
  "accountable_human": "owner-refunds",
  "input_hash": "sha256:...",
  "output_hash": "sha256:...",
  "previous_entry_hash": "sha256:..."
}
```

The `previous_entry_hash` field chains entries together so that a deleted or altered entry is detectable. The `accountable_human` field names who owns the workflow; a judge's approval does not replace it.

Use one trace identifier from the first request to the last tool call, carried across agents. Standard tracing formats (for example OpenTelemetry, which has conventions for generative AI) make this far easier to join up across platforms.

## Where to record it

Record from sources the agent cannot shape:

- the **model gateway or proxy** for model calls;
- the **tool gateway** for tool calls and refusals;
- the **identity provider** for tokens issued and exchanged;
- the **systems of record** for what actually changed;
- the **network** for egress.

Joining AI logs with the rest of your security telemetry is where much of the value is:

| AI event | Other telemetry | Together |
|---|---|---|
| Unusual prompts from a user | That user's device shows signs of compromise | A stolen session probing the AI |
| Agent calls an unexpected external API | Network logs show data leaving | The agent used as an exfiltration channel |
| Token use spikes | Cost alert | Injected content inflating context, or a runaway loop |
| Judge flags responses guardrails passed | No guardrail blocks | A guardrail evasion technique to add to the rules |
| System prompt hash changes | No matching change request | An unauthorised configuration change |

Platform audit logs from AI providers and cloud services are a useful second source; check what they include and how long they are kept, because both vary. The agent's own narrative of its work is useful context, never the evidence.

## Write down what normal looks like

Logs only become a detection when someone can say what they should show. For each AI system, derive the **expected behaviour** from its written purpose ([Limiting What an Agent Can Do](limiting-agents.md)):

1. **The losses you care about**: money moved wrongly, data disclosed, records destroyed, customers misled.
2. **The steps of the task** and, for each, which tools, data and destinations are expected.
3. **The limits for each step**: volumes, values, rates, durations, destinations.
4. **The unsafe actions** that lead to each loss: an action taken when it should not be, not taken when it should be, taken too early, too late, too long, or out of order. This is the core of system-theoretic safety analysis (STPA), and it works well for agents.
5. **The chains**: sequences of individually acceptable actions that together lead to a loss, such as reading customer data in one step and sending an external email in the next.
6. **The detector for each**: a fixed rule for hard limits, a statistical check for unusual volume or timing, a model for meaning and context.

This becomes the reference that [monitoring](monitoring.md) compares the logs against. Without it, monitoring can only spot what is unusual, not what is wrong.

## Protect and keep the logs

- Classify the logs at the classification of their content, and restrict access accordingly ([Data](data.md)).
- **Redact as logs are written.** Detect personal data and secrets (names, emails, phone numbers, national IDs, card and account numbers) and replace them with consistent tokens such as `[PERSON_1]`, so a session still reads coherently. For HIGH and CRITICAL systems, keep an encrypted, unredacted copy for investigations, opened only with two approvals. Sample the logs periodically to check redaction works: personal data leaking into logs is itself a data protection incident.
- **Make logs tamper-evident** for HIGH and CRITICAL systems: append-only storage, entries chained by hash, replicated to a separate failure domain. Store them where the AI system's identities cannot write, and give those identities no read access to past logs, so an attacker or a misbehaving agent cannot erase or study its tracks.
- **Set retention by type and regulation.** Starting points, to adjust for your sector and privacy law:

| Record | Keep for at least |
|---|---|
| Full model inputs and outputs | 90 days |
| Metadata of model calls | 1 year |
| Guardrail, judge and monitor decisions | 1 year |
| Agent action chains and human decisions | 1 year |
| Detected injection attempts | 2 years |
| Access and configuration changes | 3 years |

- **Monitor for gaps.** A source that stops sending is a lost control, not a quiet day.
- **Know what the logs prove.** For EU AI Act high-risk systems, these records are the evidence for record-keeping (Article 12), human oversight (Article 14) and accuracy (Article 15) ([Frameworks and Regulation](frameworks-and-regulation.md)).

### Baselines and when to alert

Baseline the guardrail block rate per category, judge and monitor flag rates, response length, request topics, tool calls per task type, tokens per session and error rates. Typical starting thresholds, to tune on evidence:

- guardrail block rate more than two standard deviations above the 7-day average: alert;
- one user's token volume more than three standard deviations above normal: investigate;
- an agent's tool calls more than twice the baseline for that task type: alert.

Freeze baselines per release and approve changes to them, with a diff; a baseline that drifts quietly can absorb an attack. Look at 30- and 90-day trends at HIGH and above to catch drift too slow for a weekly view. At LOW tier, where there is no automated detection, have someone review a sample of actions weekly.

## Questions for the review

- Can you reconstruct a single task end to end, across every agent and tool, from one trace identifier?
- Are tool calls, arguments and gateway decisions logged, including refusals?
- Is the delegation chain recorded, with on whose behalf each agent acted?
- Do the records come from the platform and systems of record, or only from the agent?
- Is there a written description of expected behaviour that the logs can be compared against?
- How are the logs protected, how long are they kept, and who is alerted if a source goes silent?
- Is personal data redacted as logs are written, and is that checked?
- Can any AI identity write to, delete or read back its own logs?

!!! info "References"
    - [OpenTelemetry: Semantic conventions for generative AI](https://opentelemetry.io/docs/specs/semconv/gen-ai/)
    - [NIST SP 800-92: Guide to Computer Security Log Management](https://csrc.nist.gov/pubs/sp/800/92/final)
    - [Leveson and Thomas: STPA Handbook (MIT)](https://psas.scripts.mit.edu/home/get_file.php?name=STPA_handbook.pdf)
    - [OWASP Top 10 for Agentic Applications (2026)](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/)
    - [NIST AI 600-1: Generative AI Profile](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf)
