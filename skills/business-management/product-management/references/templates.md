# Product templates

Copy, fill, and delete empty sections. Keep each to one or two screens.

## One-pager (pitch for a bet)
- **Problem**: who, situation, current workaround and its cost.
- **Evidence**: n interviews (quotes), data (funnel, tickets, churn reasons), market signal.
- **Outcome**: metric, baseline, target, by when.
- **Appetite**: time budget (e.g. 2 or 6 weeks, one team).
- **Solution sketch**: 2-3 options considered, the chosen direction, why.
- **Non-goals**: what this will not do.
- **Risks**: value, usability, feasibility, viability; how each is being tested.
- **Open questions**: owner and date for each.

## PRD (after the bet is approved)
1. Summary and links (one-pager, designs, tickets).
2. Users and jobs: segments, primary job stories ("When…, I want to…, so I can…").
3. Requirements: numbered, each with acceptance criteria (Given / When / Then); priority
   must / should / could.
4. Edge and error cases, permissions, limits, empty states, migrations of existing data.
5. Non-functional: performance budgets, accessibility (WCAG 2.2 AA), security, privacy (data
   collected, legal basis, retention), localization.
6. Analytics: events and properties, dashboards, primary metric and guardrails, decision rule.
7. Rollout: flag name, stages, kill switch, rollback, data backfill.
8. Launch tier and dependencies: support, docs, sales, legal, marketing.
9. Decision log and open questions.

## Experiment brief
- Hypothesis: Because [evidence], changing [X] for [segment] will move [metric] by [MDE].
- Primary metric, guardrails, unit of randomization, allocation.
- Baseline, MDE, alpha, power, required sample per arm, planned duration (whole weeks).
- Decision rule for win / lose / flat, written before launch.
- Checks: SRM, instrumentation verified in staging and production, no overlapping tests on
  the same surface.
- Result, learning, next action (logged even if null).

## Launch checklist (T1/T2)
- [ ] Feature flag, staged rollout plan, kill switch tested
- [ ] Dashboards and alerts live; on-call briefed
- [ ] Support: FAQ, macros, known issues, escalation path
- [ ] Docs, changelog, in-app announcement
- [ ] Sales enablement: one-pager, demo script, objection answers, pricing sheet
- [ ] Billing and pricing tested end to end (taxes, invoices, proration)
- [ ] Legal: terms/CGV, privacy notice and processing record, accessibility statement,
      consumer information (EU withdrawal right for B2C distance sales)
- [ ] Marketing: message, assets, email, social, press list, UTMs
- [ ] Hardware: certification marks, user manual, safety info in local language, spares,
      returns process
- [ ] Post-launch review booked (2-6 weeks), with the success metric
