---
name: product-management
description: Product management for software and hardware products — continuous discovery and customer interviews (The Mom Test), opportunity solution trees, problem framing, prioritization (RICE, Kano, cost of delay, WSJF), now-next-later and outcome-based roadmaps, PRDs and one-pagers, North Star and success metrics, A/B tests and experiments, working with engineering and design, launch checklists, and hardware product constraints. Use when deciding what to build next, interviewing users, writing a PRD or product one-pager, prioritizing a backlog, building a roadmap, defining product metrics, designing an experiment, or planning a launch. Mots-clés FR — gestion de produit, product manager, chef de produit, product owner, roadmap produit, feuille de route, priorisation, backlog, découverte produit, entretiens utilisateurs, PRD, indicateurs produit, North Star, test A/B, lancement produit
license: MIT
---

# Product Management

The job: reduce the risk of building the wrong thing. Four risks (Cagan): **value** (will they
buy/use it), **usability** (can they), **feasibility** (can we), **viability** (does it work for
the business: margin, legal, support, sales). Every bet names which risk is open and how the next
step tests it.

Related: idea-to-business validation `business-strategy-planning`; selling and channels
`go-to-market-sales`; screens and usability tests `ux-ui-design`; turning a decision into a
testable spec `writing-specs`; delivery plans `project-management`; hardware gates
`hardware-product-development`; statistics `data-analysis-statistics`.

## 1. Discovery: continuous, small, weekly

- Talk to at least one user or customer **every week** (Torres). Recruit on a standing basis
  (in-app prompt, support tickets, sales calls), not per project.
- **Interview rules (The Mom Test)**: ask about their life and past behavior, not your idea.
  "When did this last happen? What did you do? What did it cost? What have you tried?" Never
  "Would you use / pay for…?". Compliments and hypotheticals are noise; facts, past spend, and
  commitments (time, money, intro, pilot) are signal.
- Record: verbatim quotes, the triggering situation, workaround, cost, emotion. Two people per
  interview (one asks, one notes); synthesize within 24 h.
- **Opportunity solution tree**: desired outcome (one metric) → opportunities (unmet needs,
  pains, in the customer's words) → solutions (at least 3 per chosen opportunity) →
  assumption tests. Compare solutions, never evaluate one in isolation.
- Test the riskiest assumption first with the cheapest test: fake door, concierge, wizard of
  oz, prototype test with 5 users, pre-order or letter of intent (B2B).

## 2. Problem framing (before any solution)

One paragraph: who (segment), situation/trigger, the job they are trying to do, current
workaround and its cost, evidence (n interviews, data), why now, what success looks like as a
metric change. If you cannot fill "evidence" with facts, it is a hypothesis: say so.

## 3. Prioritization

Default: **RICE** for a mixed backlog, then sanity-check with cost of delay for big bets.

| Method | Use when | Formula / rule |
|---|---|---|
| RICE (Intercom) | Comparing many features | Reach (users/period) × Impact (0.25-3) × Confidence (50/80/100%) ÷ Effort (person-months) |
| Kano | Deciding what is table stakes vs delighter | Survey functional + dysfunctional question pair per feature; must-be, performance, attractive, indifferent |
| Cost of delay / CD3 | Sequencing big items, deadlines, regulatory | CoD per week ÷ duration; do highest first |
| WSJF (SAFe) | Teams already on SAFe | (business value + time criticality + risk reduction) ÷ job size |
| Opportunity scoring | Choosing which need to address | Importance high, satisfaction low |

Traps: scores give false precision (use them to argue, not decide); confidence is the honest
lever, so a 100% without data is a lie; effort without engineering input is fiction;
must-haves (legal, security, outage fixes) skip the queue.

## 4. Roadmaps

- **Now / Next / Later**, items as problems or outcomes ("cut onboarding drop-off from 40% to
  25%") not features with dates. Now = committed and staffed; Next = shaped; Later = directions.
- Dates only where an external commitment exists (contract, trade show, regulation); mark them.
- One roadmap, several views: team, leadership (outcomes, bets), customers (themes, no dates).
- Review monthly; say what moved and why. A roadmap never changed is not being used.

## 5. PRDs and one-pagers

Start with a **one-pager** (fits a screen): problem, who, evidence, outcome metric and target,
non-goals, appetite (time budget, Shape Up style), open questions, risks. Only expand to a PRD
when building is approved. PRD adds: user stories/jobs, requirements with acceptance criteria,
edge cases, analytics events, rollout and rollback, support/docs/legal needs, launch tier. Use
`writing-specs` for the requirement quality bar. Template:
[references/templates.md](references/templates.md) (open when drafting a one-pager, PRD,
experiment brief, or launch checklist).

## 6. Metrics

- **North Star**: one metric capturing value delivered to customers that leads revenue (e.g.
  weekly active teams completing X, nights booked). Not revenue itself, not a vanity count.
- Below it, 3-5 **input metrics** the team can move (activation rate, frequency, breadth).
- Each feature: a primary metric, a guardrail (latency, churn, support tickets, revenue), and
  the decision you will take for each outcome, written **before** launch.
- AARRR funnel for growth; cohort retention curves are the truth (flattening = product-market fit
  signal). Activation = the first moment of real value, defined from data (behaviour that
  predicts retention).

## 7. Experiments and A/B tests

1. Hypothesis: "Because [evidence], changing [X] for [segment] will move [metric] by [MDE]."
2. Compute sample size first (baseline rate, minimum detectable effect, alpha 0.05, power 0.8).
   If you need more traffic than you have in ~4 weeks, do not A/B test: use qualitative tests
   or a bigger change.
3. Randomize by user, not session; run full weeks (weekday effects); fix duration in advance.
4. Check **sample ratio mismatch** (chi-square on group sizes) before reading results.
5. No peeking with fixed-horizon stats; use sequential methods if you must monitor (GrowthBook,
   PostHog and Statsig support them). One primary metric; others are exploratory.
6. Log the result, including nulls, in a shared experiment log.
Consent: in the EU, experiment tracking that uses cookies or device identifiers for analytics
needs consent unless exempt (`digital-marketing` section on analytics, `gdpr-compliance`).

## 8. Working with engineering and design

- Bring problems and constraints, not solutions. Trio (PM, design lead, tech lead) does
  discovery together; engineers join some interviews.
- Engineers estimate and choose the how; PM owns why and what-not. Agree an appetite and cut
  scope, not quality, to fit it.
- Definition of ready: problem, metric, design, acceptance criteria, analytics events.
  Definition of done includes instrumentation, docs, feature flag, and rollback path.
- Protect 15-25% capacity for tech debt and reliability; negotiate it once, openly.
- Decisions in writing (decision log: context, options, decision, owner, date).

## 9. Launch

Tier each launch: **T1** (new product, pricing, press), **T2** (notable feature, email + blog),
**T3** (improvement, changelog). Checklist essentials: feature flag and staged rollout (1% → 10%
→ 50% → 100% with guardrails), monitoring and on-call aware, support trained with FAQ and macros,
docs and changelog, sales enablement (one-pager, demo, objections), pricing and billing tested,
legal (CGV/terms, GDPR record, accessibility statement, consumer info), analytics verified in
production, comms plan (`digital-marketing`), success review date set (2-6 weeks after).

## 10. Hardware product specifics

- Iteration is expensive: discovery and prototypes must kill bad ideas **before** tooling.
  Looks-like and works-like prototypes, then EVT/DVT/PVT (`hardware-product-development`).
- Freeze requirements earlier; changes after DVT cost tooling, certification and months.
- Unit economics drive scope: BOM target set at the start (retail ≈ 3-5× landed BOM for consumer
  products with retail margins; verify for your channel); every feature carries BOM, power,
  and certification cost (`product-compliance-eu`, `emc-compliance`).
- Lead times (components, molds, certification) set the roadmap more than engineering speed.
- Plan the firmware update path (`bootloaders-ota`) and spare/repair policy before launch.
- Crowdfunding validates demand but creates delivery obligations; budget fulfilment, VAT and
  shipping per country.

## Traps

| Trap | Fix |
|---|---|
| Feature factory: output tracked, outcomes ignored | Roadmap of outcomes; post-launch review against the metric |
| Building what the loudest customer asked for | Find the job behind the request; check frequency across segments |
| "Users said they'd love it" | Ask for a commitment; look at past behavior |
| A/B test on 300 visitors a week | Sample size first; qualitative or bigger change instead |
| PRD written alone, handed over | Trio writes it; engineers review feasibility early |
| Launch = deploy | Launch tier checklist; success review date |
| Roadmap dates promised to sales | Now/Next/Later; dates only with external commitment |

Market-level studies (sizing, competitor analysis, surveys, concept tests): `market-research`; packaging and price points: `pricing-strategy`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

- The problem statement cites evidence (interviews or data) and names the outcome metric.
- Prioritization shows the method, inputs, and who estimated effort.
- The roadmap is Now/Next/Later with outcomes; dated items have a named external commitment.
- Each shipped item has a primary metric, guardrail, decision rule, and a review date.
- Any experiment has a precomputed sample size and an SRM check before conclusions.
