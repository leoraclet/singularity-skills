---
name: paid-advertising
description: Paid ads that pay back — Google Ads (Search, Performance Max, Demand Gen, YouTube), Meta, LinkedIn, TikTok and Microsoft Ads. Account structure, bidding strategies and learning phases, budgets and minimum spend, broad targeting vs audiences, creative tests, conversion tracking (Google tag, Meta Conversions API, offline conversions) with consent mode v2, negative keywords, quality score, frequency, incrementality and geo tests, pacing, agency vs in-house, and ad rules for alcohol (loi Evin), health, finance and EU political ads. Use when launching or auditing an ad account, ad spend brings no sales, CPA or ROAS is too high, a campaign is stuck in learning, choosing a bid strategy or budget, setting up conversion tracking, ads disapproved, or briefing an agency. Mots-clés FR — publicité en ligne, campagne Google Ads, Meta Ads, Facebook Ads, LinkedIn Ads, TikTok Ads, SEA, achat média, CPC, coût par acquisition, ROAS, enchères, budget pub, mots-clés négatifs, pixel de conversion, ciblage
license: MIT
---

# Paid Advertising

Order of work: conversion tracking verified → one campaign per goal with enough budget to
learn → creative and offer testing → scale what is incremental. Most wasted spend comes from
optimising on a broken or low-volume conversion, too many campaigns splitting the budget, and
judging results before the learning phase ends.

Related: channel choice, positioning and copy basics `digital-marketing`; ICP and funnel
`go-to-market-sales`; measurement, attribution and MMM `marketing-analytics`; landing page
conversion `conversion-optimization`; consent and processing records `gdpr-compliance`;
organic search `seo-optimization`; product feeds and shop `e-commerce-store`; video editing
`media-processing`.

## 1. Before spending: unit economics and tracking

1. Compute the **maximum CPA** = gross margin per customer over the payback window (from
   `marketing-analytics` LTV/payback). Target CPA starts at ~60-70% of that to leave room.
2. Define **one primary conversion** per campaign (purchase, qualified lead, trial started),
   with a value when possible. Micro-conversions (add to cart, page view) are secondary
   (observation only) unless volume is too low (see 3).
3. Tracking stack, all behind the consent banner (`gdpr-compliance`):
   - Google: Google tag (gtag or GTM) + **consent mode v2** (`ad_storage`, `analytics_storage`,
     `ad_user_data`, `ad_personalization`); required for audience and measurement features on
     EEA traffic since March 2024. Advanced mode sends cookieless pings when refused, which
     enables modelling; basic mode sends nothing. Enhanced conversions (hashed email) improve
     match; only with consent.
   - Meta: pixel + **Conversions API** (server-side) with `event_id` deduplication; aim for an
     Event Match Quality the Events Manager rates "good" or better.
   - Microsoft: UET tag with **UET consent mode** (mandatory for EEA, UK, CH traffic since
     5 May 2025). LinkedIn: Insight Tag + Conversions API. TikTok: pixel + Events API.
   - B2B or offline sales: import **offline conversions** (GCLID/GBRAID/WBRAID or hashed email
     + CRM stage) so bidding learns qualified leads, not form spam.
4. Test conversion before launch (Tag Assistant, Meta Test Events, platform diagnostics) and
   compare platform conversions with your backend for one week. Gap > 20-30% → fix first.

France: ad and analytics tags need prior consent (article 82 loi Informatique et Libertés);
refusing must be as easy as accepting; server-side tagging does not remove the consent
requirement, it only changes where the tag runs.

## 2. Choosing the network

| Network | Use for | Watch out |
|---|---|---|
| Google Search | Existing demand (people search the problem or brand) | Exact/phrase first, then broad match only with Smart Bidding and solid conversions |
| Performance Max | E-commerce with a feed, or lead gen with offline conversion import | Cannibalises branded search and remarketing; use brand exclusions, negative keywords (account level), channel and search-term reports |
| Demand Gen / YouTube | Creating demand with video and image on YouTube, Discover, Gmail | Video Action campaigns were folded into Demand Gen (auto-upgrade from July 2025) |
| Meta | B2C demand creation, impulse and visual products, retargeting | Creative is the targeting; Advantage+ automation needs clean CAPI data |
| LinkedIn | B2B by job title, company, industry | CPCs often several times Meta's; use lead gen forms and document ads; tight audience |
| TikTok | B2C under ~35, native vertical video | Creative fatigue in days; Spark Ads (creator posts) beat polished ads |
| Microsoft | Extra search volume, older and desktop B2B audiences | Import Google campaigns, then fix bids and negatives separately |

Start with one or two networks. Add a network only when the first is profitable or saturated.

## 3. Structure, budgets and learning

- **Consolidate.** Fewer campaigns with more conversions each learn faster. One campaign per
  goal and margin tier; split by geography or language only when budgets or targets differ.
- **Learning volume** (verify current in each platform's help):
  - Meta: ~**50 optimisation events per ad set per 7 days** to exit learning; "Learning
    limited" → merge ad sets, raise budget, or optimise a higher-funnel event.
  - Google Smart Bidding: target ROAS typically needs ≥ 15 conversions in 30 days; Google
    advises ≥ 30/month per campaign to hit targets consistently; allow ~2 weeks or 3
    conversion cycles of learning before judging.
- **Minimum viable test budget** ≈ target CPA × 50 per ad set (Meta) or per campaign per
  month (Google). Below that, use a higher-funnel conversion or do not run the test.
- Platform minimums (verify current): LinkedIn ~$10/day per campaign; TikTok ~$50/day per
  campaign and ~$20/day per ad group; Meta and Google have low floors but low budgets never exit
  learning.
- **Bid strategy ladder**: maximise clicks or manual CPC (no data) → maximise conversions →
  target CPA → value-based (max conversion value / target ROAS) once conversion values are
  real. Change targets by ≤ 15-20% at a time; bigger jumps restart learning.
- Meta: a budget change > ~20%, a new ad, or a targeting edit can reset learning. Batch edits.
- **Budget pacing**: Google may spend up to 2× the daily budget on a day but not more than
  30.4 × daily per month; Meta campaign budgets pace across the week. Check spend vs plan
  weekly; set account-level spending limits.

## 4. Search specifics

- Keyword research from search terms, Keyword Planner and customer words. One theme per ad
  group; responsive search ads with 10+ headlines, pins only for legal mentions.
- **Negative keywords**: shared lists (jobs, free, definition, competitors you will not bid on,
  irrelevant products); review the search-terms report weekly at first, then monthly.
- **Quality score** (1-10) = expected CTR + ad relevance + landing page experience. It is a
  diagnostic, not a goal: fix message match and landing page speed.
- Bid on your brand when competitors do or when PMax would otherwise take it; measure with a
  brand-pause holdout (section 6).

## 5. Audiences and creative

- Default to **broad targeting + strong creative + good conversion data**; Meta and Google
  automation now finds buyers better than stacked interests. Use audiences as signals
  (customer lists, site visitors) and exclusions (existing customers when acquiring).
- Customer Match / Custom Audiences: upload only contacts collected with a legal basis that
  covers ad matching, hashed; disclose in the privacy notice.
- **Creative testing**: test concepts (angle, hook, offer, format) before variants (colours,
  wording). 3-5 concepts per ad set; judge on cost per result after enough spend (≥ 1-2 × target
  CPA per ad), not CTR alone. Refresh when frequency rises and CPA climbs.
- Frequency guide for prospecting (practitioner range, not a rule): watch performance once
  weekly frequency passes ~2-3 on Meta; use frequency caps on YouTube and display.
- Video: hook in the first 2-3 s, captions (most views are muted), vertical 9:16 for Reels,
  Shorts and TikTok, brand visible early. Use the Meta Ad Library and Google Ads Transparency
  Center to study competitors.

## 6. Measuring what is incremental

Platform-reported ROAS over-credits (view-through, retargeting people who would buy anyway).
- Compare platform conversions with backend revenue (blended CAC = total spend / new customers).
- **Conversion lift** tests (Meta, Google) or **geo tests**: split comparable regions (French
  départements or regions), turn spend on/off or up/down for 4-6 weeks, compare with a
  synthetic control (Meta GeoLift, Google Meridian, `marketing-analytics`).
- Holdouts for brand search and retargeting: pause in some regions for 2-4 weeks.
- Scale a channel only while incremental CAC stays below the maximum CPA.

## 7. Policies and French/EU law (information, not legal advice; verify current texts)

| Area | Rule |
|---|---|
| Alcohol (loi Evin, CSP L3323-2 to L3323-4) | Online allowed except on youth or sport sites and if not intrusive or interstitial; content limited to objective information (origin, composition, production, consumption mode); mandatory health message; no association with success, sport, seduction or partying. Platforms add age targeting 18+ and country certification |
| Medicines and health | Public ads for medicines need prior ANSM authorisation (visa GP) and only for non-reimbursed, non-prescription products; health claims on food only from the EU authorised list (Reg. 1924/2006); Google and Meta restrict pharmacies, supplements and telehealth (certification) |
| Finance | Crypto-asset services need MiCA (CASP) authorisation; electronic advertising for certain high-risk products (forex, binary options, some CFDs) is banned (Code de la consommation L222-16-1, loi Sapin II); Google financial services verification (verify current country list); check AMF blacklists |
| Gambling | ANJ-licensed operators only; minors excluded; mandatory warning |
| Political and issue ads | EU TTPA Regulation 2024/900 applies from 10 Oct 2025; Google and Meta stopped serving political, electoral and social-issue ads in the EU from October 2025. Advocacy campaigns need other channels |
| Language and claims | Loi Toubon: French version of ad text; misleading-claim and comparative-ad rules (Code de la consommation L121-1 ff.); green claims (`digital-marketing` section 9) |
| Influencers and creators | Label "Publicité" or "Collaboration commerciale" (loi 2023-451); Spark Ads and whitelisting reuse creator content under the same rules |

Disapproval: read the exact policy cited, fix the ad or landing page, then appeal once; repeated
circumvention gets the account suspended (and linked accounts).

## 8. Agency vs in-house

| Situation | Choose |
|---|---|
| < ~€3-5k/month spend, one network | In-house or a freelancer with hourly fee |
| Several networks, creative production, > ~€10k/month | Agency or specialist freelancers |
| Strategic channel, long term | In-house lead plus agency for production |

Contract rules: the **advertiser owns the ad accounts**, pixels and data (agency gets access,
never ownership); fee as fixed or % of spend with a floor, not % only (incentive to overspend);
monthly report with backend-reconciled CPA; loi Sapin (93-122) governs media buying on behalf
of advertisers in France (mandate, invoices to the advertiser, rebates passed on), including
digital.

## Traps

| Trap | Fix |
|---|---|
| Optimising on "page view" or a form full of spam | Primary conversion = qualified outcome; import offline stages |
| Ten campaigns at €10/day each | Consolidate until each gets ≥ 50 conversions/week (Meta) or ≥ 30/month (Google) |
| Daily edits during learning | Batch changes weekly; ≤ 20% budget and target moves |
| PMax "great ROAS" from brand and returning customers | Brand exclusions, new-customer goal, holdout test |
| Tags firing before consent | Consent mode / CMP integration tested with refusal |
| Judging creative on CTR | Judge on cost per qualified result after enough spend |
| Agency owns the account | Advertiser-owned accounts from day one |

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

- Max CPA and target CPA are written down from margin and payback.
- Primary conversion fires once per real outcome, deduplicated, consent-gated, and matches
  backend counts within ~20%.
- Each campaign has a budget that can reach the learning volume, or a higher-funnel event.
- Negative keyword lists exist; search terms are reviewed on a schedule.
- At least one incrementality check (lift, geo or holdout) is planned for the largest channel.
- Every ad in a regulated category was checked against section 7 and the platform policy.
- Ad accounts, pixels and data are owned by the advertiser.
