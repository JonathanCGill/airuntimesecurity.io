---
title: AI Runtime Security
description: "Practical guidance for security reviewers and architects who must make fast, accurate risk calls on AI systems that act at speed with real-world impact: how to prevent, detect and respond, building on the controls you already have, and using AI to help."
template: redesign.html
nav_active: home
search:
  boost: 2
---

<section class="airs-section airs-hero airs-section--paper airs-section--first airs-center">
  <div class="airs-wrap--narrow">
    <p class="airs-eyebrow airs-eyebrow--accent airs-hero__eyebrow">For security reviewers and architects</p>
    <h1 class="airs-hero__title">AI acts at machine speed. You have <em class="is-accent">thirty minutes</em> to make the call.</h1>
    <p class="airs-hero__lead">How to secure AI that performs complex tasks, fast, with real-world consequences: what to prevent, how to detect what gets through, how to respond, and how to use AI to help you do it.</p>
    <div class="airs-btns">
      <a class="airs-btn airs-btn--primary" href="assessment/">Assess a design &rarr;</a>
      <a class="airs-btn airs-btn--secondary" href="checklist/">The architect's checklist</a>
      <a class="airs-btn airs-btn--secondary" href="principles/">The principles</a>
    </div>
    <p class="airs-fineprint">Short version: build on the controls you already have, contain AI with infrastructure rather than instructions, record everything, let AI watch and warn, and keep a person who can stop it.</p>
  </div>
</section>

<section class="airs-section airs-section--card">
  <div class="airs-wrap">
    <p class="airs-eyebrow">Prevent</p>
    <h2 class="airs-h2">Start with what you already run. Then add the AI layer.</h2>
    <p class="airs-intro">Most AI failures in the news were traditional failures first: an over-scoped token, an overshared file, a secret in a config file. AI made them faster and easier to find.</p>
    <div class="airs-cards">
      <a class="airs-card" href="traditional-controls/">
        <p class="airs-card__title">Traditional controls</p>
        <p class="airs-card__body">The eight controls every AI system inherits, and who owns them.</p>
      </a>
      <a class="airs-card" href="limiting-agents/">
        <p class="airs-card__title">Limiting what an agent can do</p>
        <p class="airs-card__body">A written purpose that sets the limits, enforced where the model cannot reach.</p>
      </a>
      <a class="airs-card" href="prompt-injection/">
        <p class="airs-card__title">Designing against prompt injection</p>
        <p class="airs-card__body">The lethal trifecta, the Rule of Two, and patterns that limit what a fooled model can do.</p>
      </a>
      <a class="airs-card" href="data/">
        <p class="airs-card__title">Data: exposure, poisoning, leakage</p>
        <p class="airs-card__body">AI surfaces data nobody knew was exposed. Find it first.</p>
      </a>
      <a class="airs-card" href="agent-identity/">
        <p class="airs-card__title">Agent identity and delegation</p>
        <p class="airs-card__body">One identity per agent, short-lived credentials, no authority down a chain.</p>
      </a>
      <a class="airs-card" href="supply-chain/">
        <p class="airs-card__title">Models, tools, skills and MCP</p>
        <p class="airs-card__body">Know what you deploy, pin it, and approve every addition.</p>
      </a>
      <a class="airs-card" href="people/">
        <p class="airs-card__title">People: shadow AI, deepfakes, over-trust</p>
        <p class="airs-card__body">Approved tools, verification a deepfake cannot pass, approvals people actually read.</p>
      </a>
      <a class="airs-card" href="classic-ml/">
        <p class="airs-card__title">Predictive models</p>
        <p class="airs-card__body">Fraud, credit and detection models face evasion, poisoning and extraction.</p>
      </a>
    </div>
  </div>
</section>

<section class="airs-section airs-section--paper">
  <div class="airs-wrap">
    <p class="airs-eyebrow">Detect and respond</p>
    <h2 class="airs-h2">Monitoring agents warn. Judges decide. People stay accountable.</h2>
    <p class="airs-intro">The real value of AI in security is reading logs across agents and applications as fast as agents create them, and pointing out what does not match the intent. Like reading the cockpit voice and flight data recorders live.</p>
    <div class="airs-cards">
      <a class="airs-card" href="logging/">
        <p class="airs-card__title">Logging</p>
        <p class="airs-card__body">Record what every agent does, from sources it cannot alter.</p>
      </a>
      <a class="airs-card" href="monitoring/">
        <p class="airs-card__title">Monitoring agents and judges</p>
        <p class="airs-card__body">Rules first, a model where its inference is worth the cost.</p>
      </a>
      <a class="airs-card" href="stopping/">
        <p class="airs-card__title">Stopping and falling back</p>
        <p class="airs-card__body">Who can stop it at 3am, and what state the business is left in.</p>
      </a>
      <a class="airs-card" href="incident-response/">
        <p class="airs-card__title">Incidents and testing</p>
        <p class="airs-card__body">Contain by cutting access, preserve the trace, rehearse before it happens.</p>
      </a>
    </div>
  </div>
</section>

<section class="airs-section airs-section--card">
  <div class="airs-wrap">
    <p class="airs-eyebrow">Build and operate</p>
    <h2 class="airs-h2">Keep the business running while everything changes.</h2>
    <p class="airs-intro">Attackers' agents turn patches into exploits in hours. Models retire, guardrails go stale, and the application still has to serve customers.</p>
    <div class="airs-cards">
      <a class="airs-card" href="deployment-models/">
        <p class="airs-card__title">SaaS, copilots, platforms or self-hosted</p>
        <p class="airs-card__body">Same risks, different owners for the controls. How to work out the right posture for each.</p>
      </a>
      <a class="airs-card" href="cloud-architecture/">
        <p class="airs-card__title">Architecting AI on cloud platforms</p>
        <p class="airs-card__body">AI gateways, model routers and tool gateways: put the controls where every request passes.</p>
      </a>
      <a class="airs-card" href="design-validation/">
        <p class="airs-card__title">Validating designs with AI</p>
        <p class="airs-card__body">Check every change, and the running system, against what was approved.</p>
      </a>
      <a class="airs-card" href="guardrails-as-code/">
        <p class="airs-card__title">Automating guardrail changes</p>
        <p class="airs-card__body">Version, test against attacks and real traffic, roll out in stages.</p>
      </a>
      <a class="airs-card" href="changing-live-systems/">
        <p class="airs-card__title">Changing a live system</p>
        <p class="airs-card__body">Evaluate, roll out gradually, degrade rather than stop, agree the risk budget.</p>
      </a>
      <a class="airs-card" href="defending-at-speed/">
        <p class="airs-card__title">Defending at machine speed</p>
        <p class="airs-card__body">Shrink exposure, patch by exploitation, contain automatically, and start the post-quantum inventory now.</p>
      </a>
    </div>
  </div>
</section>

<section class="airs-section airs-section--paper airs-rd-news" id="in-the-wild">
  <div class="airs-wrap">
    <div class="airs-rd-news__head">
      <div>
        <p class="airs-eyebrow airs-eyebrow--accent">In the wild</p>
        <h2 class="airs-h2">Why this matters: what is happening now.</h2>
        <p class="airs-intro">AI security incidents and research as they break, each with what went wrong and which controls would have changed the outcome.</p>
      </div>
      <a class="airs-btn airs-btn--secondary" href="news/">All news &rarr;</a>
    </div>
<!-- NEWS_LATEST -->
  </div>
</section>

<section class="airs-section airs-section--card">
  <div class="airs-wrap">
    <div class="airs-split2">
      <div>
        <p class="airs-eyebrow">Make the call</p>
        <h2 class="airs-h2">Decide quickly, and in proportion.</h2>
        <div class="airs-stack">
          <a class="airs-minicard" href="assessment/">
            <p class="airs-minicard__title">Assessing a design end to end</p>
            <p class="airs-minicard__body">Nine integration points, prevent, detect and respond at each, wherever the model is hosted, and a report template.</p>
          </a>
          <a class="airs-minicard" href="checklist/">
            <p class="airs-minicard__title">The architect's checklist</p>
            <p class="airs-minicard__body">All the main frameworks' best practice in one list, by lifecycle stage and tier.</p>
          </a>
          <a class="airs-minicard" href="review/">
            <p class="airs-minicard__title">The 30-minute review</p>
            <p class="airs-minicard__body">Seven things to ask for, six questions to answer, and the red flags that stop a design.</p>
          </a>
          <a class="airs-minicard" href="risk-tiers/">
            <p class="airs-minicard__title">Risk tiers</p>
            <p class="airs-minicard__body">Scale controls to consequence and autonomy, from LOW to CRITICAL.</p>
          </a>
          <a class="airs-minicard" href="threat-modelling/">
            <p class="airs-minicard__title">Threat modelling</p>
            <p class="airs-minicard__body">Five steps that fit inside a design review.</p>
          </a>
          <a class="airs-minicard" href="worked-examples/">
            <p class="airs-minicard__title">Worked examples</p>
            <p class="airs-minicard__body">Five reviews, from a FAQ bot to a payments agent, each ending with the call.</p>
          </a>
        </div>
      </div>
      <div>
        <p class="airs-eyebrow">Work smarter</p>
        <h2 class="airs-h2">Use AI on your side.</h2>
        <div class="airs-stack">
          <a class="airs-minicard" href="ai-for-reviewers/">
            <p class="airs-minicard__title">Using AI as a security reviewer</p>
            <p class="airs-minicard__body">Copilot, coding assistants and dedicated tools for threat models, design review and regulation, with prompts to start from.</p>
          </a>
          <a class="airs-minicard" href="coverage/">
            <p class="airs-minicard__title">Framework coverage map</p>
            <p class="airs-minicard__body">Every OWASP, UK Code, NIST and SAIF item, and the page that covers it.</p>
          </a>
          <a class="airs-minicard" href="frameworks-and-regulation/">
            <p class="airs-minicard__title">Frameworks and regulation</p>
            <p class="airs-minicard__body">Your framework first, the law second, and the standards worth knowing.</p>
          </a>
          <a class="airs-minicard" href="guardrails/">
            <p class="airs-minicard__title">Guardrails</p>
            <p class="airs-minicard__body">What they catch, and what they will miss.</p>
          </a>
          <a class="airs-minicard" href="about/">
            <p class="airs-minicard__title">About and maturity</p>
            <p class="airs-minicard__body">Who writes this, how much weight to put on it, and where the old framework went.</p>
          </a>
        </div>
      </div>
    </div>
  </div>
</section>
