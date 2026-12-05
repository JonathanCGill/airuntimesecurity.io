---
as_at: "2026-12-04"
description: "Formal action verification in MASO: using automated reasoning to prove that agents cannot break hard rules across tools, permissions, network paths and delegations, how verdicts are routed and monitored, and how it changes the job and the burden of the Model-as-Judge."
---

# Formal Action Verification

**Formal action verification** uses automated reasoning to prove that no agent in a system can take an action that breaks a hard rule. It does not try to prove anything about what a model will say. It proves things about the space the model acts in: the tools it can call, the permissions behind them, the network paths it can reach, and who can hand work to whom. Then it checks every proposed action against the same rules at runtime.

This page sets out the concept, why it matters more for multi-agent systems than for single agents, how its verdicts are routed and monitored, and how it changes the role of the [Model-as-Judge](privileged-agent-governance.md). The controls live in [Execution Control](execution-control.md) (EC-1.11, EC-2.23 to EC-2.28, EC-3.7, EC-3.8). It spans Execution Control, [Identity & Access](identity-and-access.md) and [Observability](observability.md), and it is not a separate domain.

!!! abstract "The principle"
    You cannot make an agent's reasoning reliable. You can make the space it acts in provably bounded. Prove the hard rules over everything the agents can reach, enforce them outside the agents, and leave the Judge to evaluate what logic cannot express.

![Formal action verification and the Judge](../../../../docs/images/maso-formal-verification-routing.svg){ .arch-diagram }

## Verify the Envelope, Not the Agent

Testing, red teaming and an LLM Judge all ask the same kind of question: *did the system misbehave in the cases we looked at?* They cover some inputs. A prompt injection is, by definition, an input nobody looked at.

A solver asks a different question: *is there any combination of inputs and states in which a rule is broken?* The system is encoded as logic, the **negation** of the property is added, and a SAT or SMT solver is asked to satisfy it.

- If the solver finds a satisfying assignment, that assignment is a concrete **counterexample**: a specific path to a violation.
- If it proves there is none, the property holds for every input within the model, including inputs written by an attacker.

The agent is treated as an adversary that might attempt any action it can reach. Whether it attempts a bad action because of a hallucination, a poisoned document or a compromised upstream agent stops mattering for the properties that were proven, because the bad action cannot happen.

This is not new mathematics. AWS has used automated reasoning in production for years to answer questions such as "can anything public reach this bucket?" (IAM Access Analyzer) and "can this host reach that one?" (VPC Reachability Analyzer). What is new is pointing it at agents.

## Why It Matters More for Multi-Agent Systems

MASO's starting point is that risk multiplies at hand-offs. Formal verification is strongest exactly there, because a solver reasons about the composition of policies rather than each policy alone.

Take two agents. A support agent may delegate a refund to a finance agent if the customer is verified **or** flagged VIP. The finance agent trusts internal callers and refunds up to 1,000. The organisation's rule is that no refund over 500 is issued to an unverified customer.

```python
from z3 import Bool, Int, Solver, And, Or, Not, Implies, sat

verified, vip = Bool("verified"), Bool("vip")
amount = Int("amount")
delegates, refunds = Bool("delegates"), Bool("refunds")

s = Solver()
s.add(amount >= 0)
# Support agent: may delegate if the customer is verified OR VIP
s.add(Implies(delegates, Or(verified, vip)))
# Finance agent: trusts internal callers, refunds up to 1,000
s.add(Implies(refunds, And(delegates, amount <= 1000)))
# Organisational rule, negated: look for an unverified refund over 500
s.add(refunds, amount > 500, Not(verified))

print(s.check())   # sat
print(s.model())   # vip=True, verified=False, amount=501
```

The solver returns a counterexample: an unverified VIP customer receives a refund of 501. Each agent's policy looks reasonable on its own. Testing either agent in isolation does not find the flaw, and neither agent's output looks wrong to a Judge, because each agent did what it was allowed to do. The flaw exists only in the composition. It is the confused deputy problem.

When the finance agent enforces the rule itself (`Or(amount <= 500, verified)`) instead of trusting its caller, the same query returns `unsat`: a proof that no combination of inputs breaks the rule. This is the [EC-2.14](execution-control.md) principle (the receiving agent validates, it does not trust the sender), now demonstrated rather than assumed.

## What Can Be Proven

| Property | Question the solver answers | MASO concern |
|---|---|---|
| **Reachability** | Can agent A reach resource X through any chain of delegations, tools or network paths? | Transitive privilege, confused deputy, egress ([EC-2.18](execution-control.md)), [Identity & Access](identity-and-access.md) |
| **Invariants** | Can any sequence of actions exceed a limit on value, record count or scope? | Blast radius caps ([EC-2.3](execution-control.md)) |
| **Policy consistency** | Do two rules contradict each other, or leave a case that no rule covers? | Conflicting mandates, [Objective Intent](objective-intent.md) criteria |
| **Information flow** | Can data from an untrusted source reach a privileged tool's parameters without passing a check? | Injection spreading between agents, [Prompt, Goal & Epistemic Integrity](prompt-goal-and-epistemic-integrity.md) |
| **Ordering** | Can a payment, deletion or external send ever happen before its approval? | Human approval gates ([EC-1.1](execution-control.md)), decision commit ([EC-2.6](execution-control.md)) |

Reachability, invariants and consistency are well served by current tools. Information flow and ordering usually need model checking over sequences of actions rather than a single solver query, and tool support is less mature. MASO places them at Tier 3 (EC-3.8).

## Two Places It Runs

**Design time: prove the envelope.** The hard rules are formalised, reviewed by a person and proven over the deployment's actual tool grants, permissions, network paths and delegation graph. Conflicts, gaps and counterexamples are fixed before the system goes live. This is where the composition flaw above is found.

**Runtime: check every action.** An enforcement point outside the agents (a gateway, tool proxy or sandbox) checks each proposed action against the same rules and returns a verdict. The check is deterministic: the same rules and the same action always give the same answer.

The design-time proof says the envelope is sound. The runtime check says this action is inside it. Neither is enough alone: a sound envelope that nothing enforces is documentation, and a runtime check against rules that were never proven consistent can allow what the organisation meant to forbid.

## Verdicts and How to Route Them

A runtime check does not only return yes or no. Treating anything other than a clear "allowed" as a pass is the most common way to undermine the whole approach.

| Verdict | Meaning | Route |
|---|---|---|
| **Violation** | The action breaks a rule. The solver can show which rule and why. | Block, alert and log the counterexample. Count toward the circuit breaker ([EC-2.4](execution-control.md)). Consider quarantining the upstream agent that requested the action. |
| **Undecided** | The action could not be translated into the logic unambiguously, could not be translated at all, was too complex to decide, or the check timed out. | Fail closed. Escalate to the Judge or a person. Never auto-approve. |
| **Stale proof** | The configuration changed since the last proof: a new tool, a changed permission, an edited manifest, a new delegation edge. | Suspend the guarantee and re-verify. Route actions in the interval as undecided. |
| **Proven allowed** | The action is within the hard rules. | Proceed to semantic review. The action is permitted, not proven correct. |

Bedrock Guardrails' automated reasoning checks, for example, report ambiguous translations and inputs too complex to decide separately from valid and invalid findings. Whatever the implementation calls them, each non-definitive result needs an explicit route.

### What monitoring watches

The solver does not drift and does not "get it wrong" in the way a model does. The signals worth monitoring are its verdicts and its gaps:

- **Violation rate per agent.** If the rules are right, a violation means an agent tried something outside its envelope. Likely causes are injection, goal drift or a compromised upstream agent. This is a clean signal with very few false positives, which makes it a good circuit breaker input.
- **Undecided rate.** A rising rate means the formal rules no longer cover how the agents actually behave. Rule coverage is falling behind the system.
- **Stale-proof events.** Every one should match an approved change. One that does not is an unapproved configuration change, which is an incident in its own right ([EC-2.19](execution-control.md)).
- **Translation spot checks.** Wherever a model translates natural language into logic, a "proven allowed" verdict can rest on a wrong translation. The solver is right about the formula it was given, but the formula does not match the rule. Sampling translations, not verdicts, is how this is caught.

## Interaction with the Judge

Formal verification does not replace the Model-as-Judge. They answer different questions.

- **Formal verification** answers "*is this action allowed?*" exactly, for rules that can be written as logic.
- **The Judge** answers "*is this output or decision good?*" approximately, for criteria that logic cannot express.

An action can be fully within policy and still wrong. A refund of 300 to a verified customer passes every rule, even if the agent misread the complaint and the customer asked for something else.

### What moves off the Judge

Today the Judge is often asked to check rule compliance. [EC-2.5](execution-control.md) lists policy compliance among the Judge's criteria, and many deployments send every criterion to the Judge because it is the one reviewing control already in place. Where a rule can be formalised, the maths should take it over:

- numeric limits (amounts, record counts, rates)
- scope and permission questions (may this agent call this tool with these parameters, on this target?)
- delegation questions (may this agent hand this task to that one?)
- required approvals and their order, where ordering is modelled
- consistency between rules

A solver is faster on these than a Judge, gives the same answer every time, and does not share the task agent's blind spots. A second LLM checking the first LLM's rule compliance is the least independent option available ([The Verification Gap](../../insights/the-verification-gap.md)). The [OISpec routing table](objective-intent.md#matching-reviewing-controls-to-intent-criteria) already routes documented-policy criteria to formal verification. This page makes that route concrete.

### What stays with the Judge

- faithfulness of an output to its sources
- quality of reasoning and analytical depth
- goal drift and fit with the declared [Objective Intent](objective-intent.md)
- aggregate harm across a plan whose steps are each individually allowed ([EC-2.7](execution-control.md))
- the spirit of a rule where the letter has been satisfied
- **undecided** cases from the formal check, which arrive with the reason they could not be decided

Some of these (faithfulness, factual traceability) are better served by independent verification than by the Judge. The point is the same: the Judge handles what needs behavioural reasoning, and nothing else.

### How the Judge's burden changes

| Dimension | Without formal verification | With formal verification |
|---|---|---|
| **Volume** | Every action and output, against every criterion | Actions that already passed the hard rules, against semantic criteria only. Violations never reach the Judge. |
| **Criticality** | The Judge is the last line against both bad rules and bad judgement. A missed violation can be catastrophic. | The worst outcomes are excluded by proof. A Judge miss produces a wrong but permitted action, inside the blast radius the proof bounds. |
| **Latency** | Synchronous review is justified for any action with serious consequences. | Where the proof bounds the worst-case consequence of an action class, Judge review of that class can move to sampled or asynchronous ([EC-2.9](execution-control.md)). Where consequence is unbounded or irreversible, review stays synchronous. |
| **Calibration** | Calibration sets ([PA-2.2](privileged-agent-governance.md)) mix rule cases and semantic cases. | Calibration concentrates on the semantic cases the Judge is responsible for. Rule cases are covered by the formal rules' own test cases (EC-2.25). |
| **Failure impact** | A drifted or compromised Judge silently lets rule violations through. | A drifted or compromised Judge degrades quality, not the hard limits. The hard limits hold even if every model in the system is compromised. |
| **New work** | None | Reviewing undecided escalations, which come with a reason and are usually the genuinely hard cases. |

### Does it remove the need for Judges?

No. It removes the need to use a Judge as a rule engine. How much of the Judge's load moves depends on the workflow: one governed mostly by documented limits and permissions (payments, access changes, regulated disclosures) can shift a large share of its criteria to proof, while one judged mostly on quality (research, analysis, drafting) shifts little. The OISpec makes this measurable: count the criteria by type in the [routing table](objective-intent.md#matching-reviewing-controls-to-intent-criteria).

What does change is the case for synchronous Judge review on every action. That case rests on the consequence of a missed error. Once the proof bounds the consequence, sampled review is often proportionate, and the saving is in latency and cost, not in safety.

### Precedence: each can only tighten

- A Judge approval **cannot** override a formal violation. A proof is not outvoted by a model.
- A Judge block on a formally allowed action **stands**. "Allowed" means permitted, not correct.
- An undecided verdict is never resolved by default. It goes to the Judge or a person with the reason attached.

This is the "most restrictive wins" default from [Inter-Judge Conflict Resolution](privileged-agent-governance.md#inter-judge-conflict-resolution), with the formal check as an evaluator whose block cannot be overruled.

## Pairing with Least-Capability Routing

Formal verification bounds what an agent **can** do. [Least-capability model routing](agentic-task-mandate.md#least-capability-model-routing) reduces what it **tries** to do. Running each agent on the least capable model that passes its task leaves less reasoning headroom for planning routes around the mandate, so fewer actions arrive at the formal check as violations, and the ones that do cannot succeed. The routing table is part of the configuration each proof covers (EC-2.26): a routing change suspends the proof like any other configuration change.

## Where the Maths Stops

- **The specification gap.** A proof holds only for the rules as written. If a model drafted the rules from policy documents, a mistranslated rule is proven correct as written. Human review of formalised rules, and test cases that known violations must fail, are the critical controls (EC-2.25).
- **The abstraction gap.** Anything not in the model is invisible to the solver: an undeclared tool, a shared memory store, a side channel, a path through a system nobody modelled.
- **Semantics.** The solver can tell that an agent was allowed to act. It cannot tell whether the agent's reasoning was sound, whether a summary is faithful, or whether its goal has drifted.
- **Proof decay.** A proof holds only for the configuration it covered. If an agent can edit its own tool manifest, the proof is void. [EC-2.19](execution-control.md) (config-file immutability) is a precondition for any formal guarantee, and every configuration change needs a fresh proof (EC-2.26).
- **Scale.** Many agents with rich state can make the search space too large to explore exhaustively. Simplifying the model to make it tractable widens the abstraction gap. Record what was simplified.
- **Enforcement must match the model.** A rule proven at the gateway does nothing for an agent that can reach the target some other way. Reachability analysis (EC-2.23) is what checks that the enforcement point is the only path.

## Implementations

!!! warning "Preview technology"
    The agent-specific services below are new. Claims of mathematical certainty come from vendors' own descriptions and have limited independent validation so far. Validate the guarantees against your own architecture before relying on them.

- **AWS Greenlight** (preview, announced at re:Invent in December 2026). Reported to draft rules from an organisation's procedures and business sources using an LLM, then use automated reasoning to check how agents can use their tools, permissions and network paths, flagging policy conflicts and access that could reach something not approved. Coverage reports enforcement through Strands Box, AWS's open-source agent sandbox, blocking actions that would break a rule. Public material does not yet say whether it analyses transitive delegation across multi-agent systems; test this before relying on it for EC-3.7.
- **Amazon Bedrock Guardrails automated reasoning checks**. Verify model *outputs* against formalised policy documents, and report ambiguous and undecidable results separately. Suited to the output side of the OISpec routing table rather than to action control.
- **Policy languages with formal analysis**, such as Cedar, whose policies are designed to be analysed with an SMT solver. Suited to authorisation decisions at a tool gateway, with your own analysis of the delegation graph around them.
- **General solvers and model checkers** such as Z3. Suitable for proving properties of your own orchestration graph, as in the example above, where no product covers the property you need.

## MASO Controls

| Control | Tier | Summary |
|---|---|---|
| **EC-1.11** Hard-rule inventory | 1 | List each workflow's "must never" rules and classify each as formalisable or not. Every rule that cannot be formalised is assigned to a named reviewing control. |
| **EC-2.23** Formal envelope verification | 2 | Prove the formalisable rules over actual tool grants, permissions, network paths and delegations before deployment. A counterexample blocks deployment. |
| **EC-2.24** Formal runtime check and verdict routing | 2 | Check every action at an enforcement point outside the agents. Route violation, undecided, stale and allowed verdicts explicitly. Undecided fails closed. |
| **EC-2.25** Formalisation review and rule tests | 2 | A domain owner approves formalised rules. Each rule has cases that must fail and cases that must pass, run on every change. |
| **EC-2.26** Proof currency | 2 | Bind each proof to the configuration it covered. Any change suspends the guarantee until re-verified. |
| **EC-2.27** Reviewing-control reassignment | 2 | Move proven rule criteria off the Judge's synchronous path to a sampled cross-check. Document which action classes the proof bounds. |
| **EC-2.28** Verdict-rate monitoring | 2 | Baseline violation, undecided and stale-proof rates per agent. Feed violations to the circuit breaker and undecided trends to rule-coverage review. |
| **EC-3.7** Composition verification | 3 | Prove properties over the whole orchestration graph, including transitive delegation. Re-verify whenever an agent or edge is added or changed. |
| **EC-3.8** Flow and ordering properties | 3 | Prove information-flow and ordering properties where tooling supports them, such as untrusted data never reaching a privileged parameter unchecked and approval always preceding action. |

Amended: [EC-2.5](execution-control.md) (the Judge gate) now excludes criteria covered by a current proof from its synchronous criteria, and the [Action Classification Rules](execution-control.md#action-classification-rules-tier-2) block on a formal violation and escalate on an undecided verdict.

## Relationship to Other Domains

| Domain | Relationship |
|---|---|
| [Execution Control](execution-control.md) | Home of the controls. Formal verification turns EC-1.2 (tool allow-lists), EC-2.3 (blast radius caps) and EC-2.18 (egress path validation) from configured intentions into proven properties. EC-2.19 is a precondition. |
| [Identity & Access](identity-and-access.md) | Reachability analysis over delegation is the formal check that authority cannot leak through hand-offs. |
| [Objective Intent](objective-intent.md) | OISpec criteria typed as documented-policy compliance are routed here. The hard-rule inventory (EC-1.11) can be drawn from the OISpec's prohibited actions and limits. |
| [Privileged Agent Governance](privileged-agent-governance.md) | Changes the Judge's scope, calibration set and conflict precedence. A formal violation is a block that no Judge can overrule. |
| [Observability](observability.md) | Verdict rates are behavioural signals with few false positives. Stale-proof events are configuration-change evidence. |
| [Agentic Task Mandate](agentic-task-mandate.md) | Least-capability routing (AT-1.8, AT-2.17) lowers the rate of out-of-envelope attempts. Blocked attempts are plan attempts (AT-1.6) and feed the same trend analysis (AT-2.8). |
| [Comoverlay](comoverlay.md) | The proven rules are part of the expected posture. A violation is a confirmed deviation. An undecided verdict is a "cannot say". |

!!! info "References"
    - [AWS Greenlight](https://aws.amazon.com/greenlight/)
    - [About Amazon: AWS Greenlight lets organizations trust AI agents with their most complex work](https://www.aboutamazon.com/news/aws/aws-greenlight-automated-reasoning-ai-agents)
    - [GeekWire: With Greenlight, AWS is using math to keep AI agents from going rogue](https://geekwire.com/2026/with-greenlight-aws-is-using-math-to-keep-ai-agents-from-going-rogue)
    - [Techzine: AWS puts automated reasoning at the center](https://www.techzine.eu/blogs/devops/146210/aws-puts-automated-reasoning-at-the-center-more-trust-in-code-and-ai-agents/)
    - [Amazon Bedrock Guardrails: Automated Reasoning checks](https://docs.aws.amazon.com/bedrock/latest/userguide/guardrails-automated-reasoning-checks.html)
    - [AWS IAM Access Analyzer](https://aws.amazon.com/iam/access-analyzer/)
    - [Cedar policy language](https://www.cedarpolicy.com/)
    - [Z3 theorem prover](https://github.com/Z3Prover/z3)
