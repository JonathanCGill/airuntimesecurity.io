# AI Runtime Security News Research

You are updating the AI Runtime Security News page at `docs/news.md`.

## Your task

1. **Search** for recent news, articles, research papers, blog posts, and incident reports related to AI runtime security from the past two weeks. Focus on:
   - AI security incidents (prompt injection, jailbreaks, data leakage, agent misuse)
   - New AI safety and security research
   - Regulatory developments affecting AI runtime controls
   - Platform and vendor security announcements (guardrails, filters, model cards)
   - Agentic AI security developments
   - Multi-agent system risks and controls
   - LLM supply chain and model integrity news
   - AI observability and monitoring developments

2. **Select** the 3 to 8 most significant items. Prioritise items that directly relate to runtime security (not training-time or general AI ethics unless they have runtime implications). Apply strict source quality filters (see below).

3. **Decide the verdict** for each item before writing it. Judge it for an organisation that has put the controls on this site in place as described, and be conservative:
   - Incidents and vulnerabilities get a **verdict**:
     - `Prevented` (admonition type `success`): the named controls break the attack chain before harm.
     - `Contained` (`warning`): the first step still happens, but the controls limit what it reaches or stop it early.
     - `Not prevented` (`danger`): the controls would not have stopped it. Say so plainly in the first sentence. Do not soften it, and do not list controls as if they would have helped when they would not.
   - Research, guidance, reports, and product launches get a **coverage** rating: `Covered` (`success`), `Partly covered` (`warning`), or `Not covered` (`danger`), depending on whether the controls on this site already do what the item calls for.
   - Name each control in plain words and link it to the section of the site that describes it, for example `[Vaulted per-flow credential brokering](agent-identity.md#5-broker-credentials-instead-of-holding-them)`. Read the section before citing it. Never invent a control, never use control IDs, and never link into the repository archive.
   - Every verdict ends with an **Owned by** line naming, in plain text, who owns what the controls do not cover. Use the functions in the owner table under "Who owns what" in `docs/traditional-controls.md`. If nobody owns the gap, write "Nobody yet. This is an open gap." rather than assigning it to someone it does not fit.

4. **Write each entry** in this format, inserting new items directly after the `<!-- NEWS_START -->` marker. Existing entries remain; newest items go at the top:

```markdown
### YYYY-MM-DD: Title of the news item

**Tags**: Guardrails, Judge, Agentic (whatever applies)

Summary of what happened or was published (2 to 4 sentences), with dates, versions, CVEs, and the people responsible.

!!! danger "Verdict: Not prevented"
    **The controls would not have prevented this.** One or two sentences saying why, in plain terms.

    | Failure point | Control | Effect |
    |---|---|---|
    | What went wrong at this step | [Vaulted per-flow credential brokering](agent-identity.md#5-broker-credentials-instead-of-holding-them) | What the control does about it, honestly |
    | Another step | None | Say "None" where no control applies |

    **Not covered**: What the controls would not have caught, and where that belongs instead if known.

    **Owned by**: Vulnerability management and application security.

**Why it matters**: The fuller reasoning. Link the relevant threat in `threat-modelling.md#...` (the "Threats to plan for" section), entries in `incidents.md`, and the sections of the site that apply.

**Source**: [Article title](https://example.com/article) &middot; [Second source](https://example.com)

---
```

The verdict block is parsed at build time (`hooks/news.py`) to feed the home page, the news page summaries, and the Atom feed, so keep its shape exactly: the `!!!` line with `Verdict:` or `Coverage:`, a bold first sentence, the three-column table with at least one linked control, the **Not covered** line and the **Owned by** line. Run `python .github/scripts/check-news.py` after editing; it must pass.

## Source quality

Only include items from credible, verifiable sources. Prefer:

- Peer-reviewed research and preprints from known institutions (e.g. arXiv, USENIX, IEEE, ACM)
- Official advisories and announcements from platform providers
- Reporting from established outlets (e.g. The Record, Krebs on Security, Ars Technica, Wired, MIT Technology Review)
- Government and standards bodies (NIST, CISA, ENISA, OWASP)
- Reputable security research blogs (e.g. Trail of Bits, Google Project Zero, company engineering blogs with technical depth)

Do **not** include:

- Vendor marketing or product announcements disguised as news
- Alarmist, sensationalist, or hype-driven coverage
- SEO content farms or AI-generated aggregator sites
- Sources that lack named authors, citations, or technical detail
- Social media posts or unverified claims without corroborating evidence

When summarising, stick to the facts. Do not editorialize or inflate the significance of an item. If a story is only covered by low-quality sources, skip it.

## Writing guidelines

- Never use em dashes or double hyphens. Use commas, colons, full stops, or rephrase instead.
- Write like a human. Match the existing tone of the site.
- Bold for key terms, backticks for code and config, italics for citations.
- Keep summaries concise. Two to four sentences per item.
- Use the exact tag names from the table in `docs/news.md`.
- Always credit the people behind the work. Name researchers, authors, and teams responsible. For example: "Researchers at Trail of Bits, led by *Jane Smith*, found..." or "A paper by *Doe et al.* from Stanford..."

## Site reference

The site is built around eleven principles (`docs/principles.md`): prevention will fail, so record everything; build on the traditional controls; contain with infrastructure, not instructions; every agent has its own identity; monitoring agents warn and judges decide; know who can stop it; scale the controls to consequence and autonomy.

Pages to link to (paths relative to `docs/`):
- Principles: `principles.md`
- Traditional controls and owners: `traditional-controls.md`
- Threats to plan for: `threat-modelling.md`
- Guardrails: `guardrails.md`
- Prompt injection: `prompt-injection.md`
- Limiting what an agent can do: `limiting-agents.md`
- Agent identity and delegation: `agent-identity.md`
- Data, memory and retrieval: `data.md`
- Supply chain: `supply-chain.md`
- Logging: `logging.md`
- Monitoring agents and judges: `monitoring.md`
- Stopping an agent: `stopping.md`
- Incident response and red teaming: `incident-response.md`
- Risk tiers: `risk-tiers.md`
- Incident register: `incidents.md`

## After updating

- Do not commit or push. The CI workflow handles git operations after you finish.
