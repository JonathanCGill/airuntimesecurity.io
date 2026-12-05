---
title: MASO Essentials
description: "Every MASO control ranked must, should, or would have, with the 25 must-haves on one page. Start here to secure agents that act with real authority without reading 245 controls."
search:
  boost: 3
---

# MASO Essentials: Must, Should, Would

MASO has grown to 245 active controls across eleven domains. Nobody adopts 245 controls, so this page ranks them. **25 are must-haves.** They are the minimum for any agent that acts with real authority, and they are where the incident record says the protection comes from. The rest are should-haves to add next, and would-haves for higher autonomy, larger scale, or specific use cases.

The full control text stays in the [domain pages](controls/index.md), where each control now carries its priority as a badge. Nothing has been deleted. Controls that are not valued now are archived with their full text and the reason, so they can return.

!!! abstract "How to use this page"
    1. **Put the must-haves in place.** All 25, before an agent gets write access to anything that matters.
    2. **Add the should-haves** as the agent moves into production, starting with the domains your agents touch most.
    3. **Pick would-haves by use case.** Regulated decisions, document extraction, nested orchestration, and high autonomy each have their own.

## The Ranking at a Glance

<!-- MASO_PRIORITY_COUNTS -->

## How Controls Were Ranked

A control is a **must-have** when it meets all three tests:

- **It holds when the model is fooled.** It is enforced by identity, network, platform, or process, not by the model behaving well.
- **It earns its cost.** It is cheap relative to the harm it prevents, and works for a single agent as well as a fleet.
- **There is evidence for it.** It is cited in incident verdicts on the [News](../../../docs/news.md) page, or other controls that are cited depend on it. The two most-cited controls in the record, scoped permissions and short-lived credentials, are both here.

**Should-haves** give material risk reduction once agents are in production, but either cost more to run, depend on a must-have being in place first, or address risks with less evidence behind them so far. **Would-haves** are valuable in particular contexts, and many of them are where MASO goes beyond what other frameworks cover: epistemic integrity, formal verification, intent specification, and model cognition. Their rank reflects how widely they apply today, not whether the thinking behind them is sound.

**Priority and tier are different questions.** The [tier](reference.md) says when a control applies, as autonomy grows from supervised to autonomous. The priority says how much it is worth. Several must-haves are Tier 2 controls, such as short-lived credentials, egress validation, and config-file immutability, because the incidents show they matter as soon as an agent acts with real authority, whatever the tier label on the deployment.

## Must-Haves

The 25 controls to put in place first, grouped by what they do.

<!-- MASO_MUST -->

## Should-Haves

Add these as agents move into production.

<!-- MASO_SHOULD -->

## Would-Haves

Valuable at higher autonomy, larger scale, or for specific use cases. Open a domain to see its controls.

<!-- MASO_WOULD -->

## Archived Controls

These controls are not valued now. Most depend on evidence model providers do not give deployers today, duplicate another control, or are not yet operable. Each is kept, with its full text, in an **Archived Controls** section at the foot of its domain page. To bring one back, move its row back into its tier table and change its priority in [`priorities.yaml`](controls/priorities.yaml).

<!-- MASO_ARCHIVED -->

## Keeping the Ranking Honest

The ranking is a judgement, made in December 2026 from the incident record on the [News](../../../docs/news.md) page and the [archive](https://github.com/JonathanCGill/airuntimesecurity.io/blob/main/archive/2026-03-31/news-archive.md). It should move when the evidence does:

- A should-have that keeps appearing in incident verdicts is a candidate for promotion.
- A must-have that no incident has needed in a year is a candidate for review.
- An archived control returns when the reason it was archived no longer holds, for example when providers start supplying interpretability evidence.

The machine-readable ranking is in [`priorities.yaml`](controls/priorities.yaml). The build checks that every control has exactly one priority and that archived controls are not still in an active table.

!!! info "References"
    - [MASO Control Domains](controls/index.md), the full specification of every control
    - [AI Runtime Security News](../../../docs/news.md), the incident verdicts behind the ranking
    - [Under the Headlines](../insights/under-the-headlines.md), the patterns across the incident record
    - [Maturity & Validation](../maturity.md), what the framework has and has not been validated against
