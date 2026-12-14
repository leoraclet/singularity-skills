---
name: conversion-optimization
description: Conversion rate optimisation (CRO) for sites, shops, SaaS — research with analytics, heatmaps, recordings (with consent), user tests; hypotheses and prioritisation (PIE, ICE); A/B test design with sample size, duration, peeking and sample ratio mismatch; landing page, form and checkout practice (Baymard), page speed, trust signals, SaaS onboarding and activation, accessibility, and dark patterns banned under the DSA, UCPD and French law; GrowthBook, PostHog. Use when a landing page or checkout converts poorly, many visitors abandon the cart or a form, signups do not activate, planning or reading an A/B test, choosing a testing tool, or checking whether urgency, popups or cancellation flows are legal. Mots-clés FR — optimisation du taux de conversion, CRO, taux de conversion, test A/B, landing page, page de vente, tunnel de conversion, abandon de panier au paiement, clients abandonnent le panier, formulaire, onboarding, activation, heatmap, dark patterns, interface trompeuse
license: MIT
---

# Conversion Optimization

Order of work: find where and why people drop (research) → write hypotheses tied to evidence →
prioritise → fix obvious problems directly → A/B test only what is uncertain and has the
traffic → log every result. The usual failures: testing button colours with too little
traffic, stopping tests early, and "optimising" with tricks that are illegal in the EU.

Related: test statistics `data-analysis-statistics`; experiment process and product metrics
`product-management`; page speed and Core Web Vitals `frontend-engineering`; UX research and
design `ux-ui-design`; accessibility `web-accessibility`; shop setup, payments and consumer
rules `e-commerce-store`; tracking and funnels `marketing-analytics`; traffic quality
`paid-advertising`; copy and messaging `digital-marketing`; consent `gdpr-compliance`.

## 1. Research (before any test)

| Method | Answers | Notes |
|---|---|---|
| Funnel analytics | Where do people drop? By device, source, new vs returning | Start with the step with the largest absolute loss × value |
| Heatmaps, scroll maps, session recordings | What do they do on the page? | Consent required in France (not covered by the audience-measurement exemption); mask form fields and personal data; Microsoft Clarity enforces consent signals for EEA/UK/CH since 31 Oct 2025 |
| User tests (5 users per segment) | Why do they struggle? | Think-aloud on the real task; finds most severe usability problems (Nielsen Norman Group) |
| On-site and post-purchase surveys | What almost stopped you? What else did you consider? | One open question; 100-200 answers suffice for themes |
| Support tickets, chat logs, sales calls, reviews | Objections in customers' words | Feed copy and FAQ |
| Heuristic review | Clarity, friction, trust, distraction | Checklist in section 3; fix obvious bugs now |
| Technical QA | Broken browsers, devices, speed | Conversion by browser and device often reveals bugs |

Output: a list of problems, each with evidence and the affected traffic and value.

## 2. Hypotheses and prioritisation

Template: *Because we saw [evidence], we believe [change] for [segment] will [effect on primary
metric], measured by [metric] over [duration].*

Prioritise with **ICE** (impact, confidence, ease, 1-10 each) or **PIE** (potential,
importance = traffic × value, ease). Confidence must reflect evidence strength (research
finding > opinion). Then route:
- Clear bug or best-practice gap with strong evidence → **just do it**, monitor before/after.
- Uncertain and enough traffic → **A/B test**.
- Uncertain and low traffic → user test, prototype test, or ship and monitor with a holdback.

## 3. Landing pages, forms and checkout

Landing page: message match with the ad or email; headline = outcome for a specific person;
one primary call to action, visible without scrolling on mobile and repeated; proof next to
the claim (numbers, named testimonials, logos, ratings with source); objections answered
(price, risk, effort); no navigation leaks on paid landing pages.

Forms: ask only what the next step needs (each field must justify itself); single column;
labels above fields (not placeholders); inline validation after the field is left; correct
input types and `autocomplete` attributes; clear error messages next to the field; phone
optional unless needed; say why sensitive data is asked.

Checkout (Baymard research; verify current figures):
- Average documented cart abandonment ≈ **70%** (Baymard list, 2025). Top checkout reasons:
  extra costs too high (~40%), slow delivery, distrust with card details, forced account
  creation (~18%), long or complicated checkout.
- Show **total cost incl. delivery early** (product page or cart); offer **guest checkout**;
  aim for ~7-8 form fields (Baymard; average US checkout shows ~15); address autocomplete;
  local payment methods (Carte Bancaire, PayPal, Apple Pay / Google Pay; consider BNPL with
  consumer credit rules); visible returns policy and delivery dates; keep the cart persistent.
- Baymard estimates a ~35% conversion gain is available to an average large site from
  checkout design alone: checkout UX is usually the highest-value research area for shops.

Trust signals: real reviews with dates (and how they are checked: Code de la consommation
L111-7-2), secure payment marks, company identity and legal mentions, contact options, clear
delivery and returns. Fake or bought reviews are banned outright.

Page speed: aim for Core Web Vitals "good" at the 75th percentile (LCP ≤ 2.5 s, INP ≤ 200 ms,
CLS ≤ 0.1); measure with field data (CrUX, RUM). Fixes in `frontend-engineering`.

Accessibility as conversion: keyboard-usable forms, visible focus, sufficient contrast, labels
and error text readable by screen readers, no CAPTCHA without alternative. The European
Accessibility Act applies to most e-commerce and consumer services since 28 June 2025
(micro-enterprises exempt for services); checks in `web-accessibility`.

## 4. SaaS onboarding and activation

1. Define the **activation event** from data: the early action most associated with
   retention (e.g. "invited a teammate and created 3 projects within 7 days"). Validate it on
   cohorts, not intuition.
2. Measure time to value and the signup → activated → retained funnel per cohort.
3. Remove steps before activation (card upfront, long profile forms, email verification
   blocking the product); use templates, sample data, checklists, and lifecycle emails tied
   to the next step (`email-marketing`).
4. Test pricing page and trial length only with enough signups; otherwise interview churned
   and activated users.

## 5. A/B test design and reading

- **Primary metric** chosen before launch (conversion, revenue per visitor, activation), plus
  guardrails (refunds, page speed, unsubscribes). One primary metric per test.
- **Sample size** from baseline rate, minimum detectable effect (MDE), α = 0.05, power 0.8.
  Rule of thumb per arm: n ≈ 16 × p(1−p) / (absolute MDE)². Example: 3% baseline, +10%
  relative (0.3 pt) → ≈ 16 × 0.0291 / 0.000009 ≈ **52,000 visitors per arm**. If you cannot
  reach it in ~4 weeks, do not run that test.
- **Duration**: whole weeks (at least 1-2 full business cycles); fixed in advance.
- **No peeking**: do not stop when it first looks significant. Use a fixed horizon, or a
  sequential method built for continuous monitoring (sequential tests in GrowthBook, Bayesian
  with pre-set decision rules).
- **SRM check** first: chi-square of observed vs planned split; p < 0.001 → the test is broken
  (redirect issues, bots, consent filtering); do not read results.
- Variance reduction (CUPED) when the tool supports it; segment analysis only as hypothesis
  generation; correct for multiple metrics.
- Flicker: client-side tools can flash the original; prefer server-side or edge assignment.
- Consent: experiment cookies and per-user assignment are not covered by the analytics
  exemption; with consent refused, run the default experience or use a non-tracking design
  (verify with your DPO).
- Log every test (hypothesis, screenshots, dates, sample, result with CI, decision), including
  losers and nulls. Statistics: `data-analysis-statistics`.

## 6. Dark patterns: banned (information, not legal advice; verify current texts)

| Practice | Rule |
|---|---|
| Fake urgency or scarcity (false countdowns, "only 2 left" when untrue) | Misleading commercial practice (UCPD 2005/29/EC; Code de la consommation L121-2, L121-4); DGCCRF sanctions |
| Fake reviews, hidden incentivised reviews | Banned (UCPD Annex I as amended by Omnibus Directive 2019/2161; L121-4) |
| Fake reductions | Reference price = lowest price of the previous 30 days (L112-1-1) |
| Drip pricing, hidden fees revealed at the end | Misleading omission; show total price early |
| Pre-ticked add-ons, insurance or donations | Extra payments need express consent (Consumer Rights Directive art. 22; L121-17) |
| Hard-to-cancel subscriptions | Online cancellation "in 3 clicks" required (L215-1-1, since 1 June 2023) |
| Confirmshaming, nagging, obstructing choices, cookie walls with unequal buttons | Online platforms: DSA art. 25 bans deceptive interface design; cookie banners: CNIL (refusing as easy as accepting) |

DSA art. 25 applies to online platforms (marketplaces, social networks), not every website;
the UCPD and Code de la consommation apply to every trader. The EU Digital Fairness Act was
proposed by the Commission in Nov 2026 and would add explicit dark-pattern and subscription
rules: verify its status before relying on it.

## Tools

| Need | FOSS first | Paid / hosted |
|---|---|---|
| A/B testing and feature flags | GrowthBook (MIT core, self-host, warehouse-native stats), PostHog (MIT core) | Optimizely, VWO, AB Tasty (French), Kameleoon (French) |
| Heatmaps, recordings | PostHog, OpenReplay (self-host), Matomo plugins | Hotjar, Contentsquare (French), Microsoft Clarity (free) |
| Surveys | PostHog surveys, LimeSurvey | Hotjar, Typeform |
| User tests | Recorded video calls | Maze, Lyssna |
| Speed | Lighthouse, PageSpeed Insights, WebPageTest | SpeedCurve |

## Traps

| Trap | Fix |
|---|---|
| Testing with 2,000 visitors/month | Research and just-do-it fixes; test only big changes |
| Stopping at "95% significant" after 3 days | Fixed sample and whole weeks, or a sequential method |
| Ignoring SRM | Check split first; broken tests are discarded |
| Copying a competitor's page | Research your own users' objections |
| Recordings without consent | Consent-gated, masked fields |
| Fake countdown "to boost urgency" | Only true deadlines and stock levels |
| Winner declared on clicks, revenue fell | Primary metric = value metric; guardrails |

- Lab, field or user experiments beyond web A/B tests (controls, blinding, factorial designs, ethics approval): `experimental-design`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

- Research evidence exists for each problem worked on (analytics + at least one qualitative source).
- Hypotheses are written in the template and prioritised with ICE or PIE.
- Each A/B test has a pre-registered primary metric, sample size, duration and SRM check.
- Checkout shows total cost early, offers guest checkout and has a minimal form.
- Pages meet Core Web Vitals "good" and basic accessibility checks.
- No urgency, review, price, add-on or cancellation pattern breaches section 6.
- Every test result, including nulls, is logged with the decision.
