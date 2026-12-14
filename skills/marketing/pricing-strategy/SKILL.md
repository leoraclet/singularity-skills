---
name: pricing-strategy
description: Setting and changing prices for products, services and SaaS — value-based vs cost-plus vs competitor pricing, willingness to pay, packaging and tiers (good-better-best), value metric, freemium vs free trial, B2B discount rules and approval, psychological pricing within ethical limits, announcing a price increase, and France/EU price rules (prix TTC display, Omnibus 30-day reference price for promotions, unit price, personalised and dynamic pricing information, B2B payment terms). Use when someone asks how much to charge, builds a pricing page or tiers, wants to raise prices without losing customers, sets a discount policy for sales reps, plans a promotion or sale, considers freemium, or wants to A/B test prices. Mots-clés FR — stratégie de prix, fixer un prix, tarification, grille tarifaire, combien facturer, augmentation de prix, hausse de tarifs, remise, promotion, soldes, prix barré, freemium, offre d'essai, pricing SaaS, prix TTC
license: MIT
---

# Pricing Strategy

Price is the fastest profit lever and the most avoided decision. Default order: understand
value → choose the value metric → package → set price points → govern discounts → review at
least yearly. Information, not legal advice; check current texts on Légifrance and DGCCRF.

Related: research methods for willingness to pay `market-research`; unit economics, CAC, LTV,
payback `business-strategy-planning`; SaaS metrics and forecasts `financial-planning-analysis`;
billing implementation `payments-integration`; shop price display and promotions engine
`e-commerce-store`; deal tactics `negotiation`; contracts and CGV `contracts-france`.

## 1. Choose the anchor

| Approach | Use when | Risk |
|---|---|---|
| **Value-based** (default) | You can quantify the customer's gain or avoided cost | Needs customer evidence |
| Competitor-based | Commodity, buyers compare line by line | Race to the bottom; copies their mistakes |
| Cost-plus | Regulated, custom work, public tenders, floor check | Leaves money on the table; ignores value |
Cost sets the **floor** (gross margin after all variable costs), the alternative sets the
**reference**, value sets the **ceiling**. Economic value to customer = price of the next best
alternative + value of your differences (positive and negative). Price so the customer keeps a
clear share of the gain (often quoted as capturing 10-30% of the value created; practitioner
heuristic, not a law).

## 2. Willingness to pay

- B2B: interview 10-20 buyers (current spend, who owns the budget, cost of the problem), then
  test real proposals. B2C: Van Westendorp or Gabor-Granger surveys, then a live test. Methods
  and sample sizes: `market-research` section 8.
- Segment WTP: the same product is worth different amounts to different segments; packaging
  (not secret prices) is how you capture that.
- Signals you are too cheap: near-100% close rate, no price objections, buyers asking "what's
  the catch?". Target some price pushback (often ~20-30% of deals, practitioner heuristic).

## 3. Value metric and packaging

- **Value metric**: the unit that grows with value received (seats, active users, contacts,
  transactions, GB, locations). Good metric: customer understands it, can predict the bill,
  and it grows with their success. Avoid metrics that punish adoption.
- **Good-better-best**: 3 tiers. Entry tier = core job for small buyers; middle = target
  tier, the one most should pick (mark it "recommended"); top = power and compliance features
  (SSO, audit logs, SLA) and an anchor. Enterprise = "contact us" above it.
- Fence features by segment need, not randomly; each tier upgrade must have a reason a buyer can
  state in one sentence.
- Add-ons for needs only some segments have; avoid more than ~10 add-ons.
- Annual prepay discount usually 15-20% (≈ 2 months free); state both monthly and annual price.

## 4. Freemium vs free trial vs demo

| Model | Fits | Watch |
|---|---|---|
| Freemium | Low marginal cost, viral or network effects, self-serve, huge market | Free users cost support and infra; free-to-paid conversion is often low single digits (verify against your segment) |
| Free trial (14-30 days) | Value visible quickly, self-serve | Activation in the first days decides conversion; card upfront raises conversion rate but cuts sign-ups |
| Demo / pilot | Complex B2B, integration needed | Paid pilot with success criteria beats free POC |
| Money-back guarantee | B2C, low-touch | Reduces risk without devaluing |
Subscription traps are banned: clear renewal terms, easy cancellation (France: "résiliation en
trois clics", Code de la consommation L215-1-1 since 1 June 2023), reminders before auto-renewal
for consumers on tacitly renewed contracts (L215-1). The EU Digital Fairness Act proposal (11 Nov
2026) targets trial-to-subscription traps and auto-renewals: track its adoption.

## 5. B2B discount governance

1. **Price waterfall**: list price → on-invoice discounts → off-invoice (rebates, free months,
   payment terms, free services) = pocket price. Measure pocket price per deal; leakage hides
   off-invoice.
2. **Approval matrix**: e.g. rep ≤ 10%, manager ≤ 20%, finance/CEO above; any non-standard
   term (payment terms, caps, free months) counts as discount.
3. **Give-get**: every discount trades for something (longer term, prepay, volume, case study,
   faster signature). No discount for nothing; no end-of-quarter panic discounts.
4. Review discount distribution quarterly per rep and segment; a high spread means price is
   negotiated, not set.
France B2B specifics (verify current, `contracts-france`): CGV are the basis of commercial
negotiation (Code de commerce L441-1); supplier-distributor annual written agreement (L441-3);
significant imbalance and abusive practices (L442-1); resale below cost banned (L442-5);
imposing a minimum resale price banned (L442-6), recommended prices allowed.
**Payment terms** (L441-10): max 60 days from invoice date, or 45 days end of month if agreed;
late penalties at least 3× the legal interest rate plus €40 fixed recovery indemnity; details
and invoicing mentions in `accounting-tax-france`.

## 6. Psychological pricing and ethical limits

Allowed and effective: charm endings (€49 vs €50) for consumer, round numbers for premium and
B2B; anchoring with a visible top tier; decoy tier that makes the target tier obvious; price per
day/month framing when true; bundles.
**Not allowed** (unfair commercial practices, Code de la consommation L121-1 et seq., EU
Directive 2005/29): fake reference prices or permanent "promotions", false scarcity or countdown
timers that reset, drip pricing (mandatory fees revealed at checkout), hidden pre-ticked add-ons,
bait offers with no real stock. DGCCRF actively checks online promotions.

## 7. France/EU price display (B2C)

- **Prix TTC** in euros, all mandatory fees included, visible before purchase (Code de la
  consommation L112-1 and implementing arrêtés); delivery costs shown before checkout. B2B
  offers may be HT if clearly marked and aimed only at professionals.
- **Unit price** (per kg, litre, metre) for goods sold by quantity.
- **Price reductions (Omnibus)**: any announced reduction must show as reference the lowest
  price applied in the **30 days** before the reduction (L112-1-1); successive reductions keep the
  first reference; specific exceptions (perishable goods, new products, verify). Comparisons
  with "recommended" or competitor prices must be true and verifiable.
- Soldes: only in the legal periods (fixed by décret/arrêté, verify the dates for the year);
  outside them, use "promotion".
- **Personalised prices**: tell the consumer when a price is personalised by automated
  decision-making (Omnibus Directive 2019/2161, transposed in the Code de la consommation,
  L221-5; verify); GDPR article 22 and profiling rules apply.
- **Dynamic pricing** (price varies with demand for everyone) is allowed, but: no announcing
  it as a reduction, show the final price clearly, no discrimination on nationality or
  residence (Geo-blocking Regulation 2018/302). Digital Fairness Act proposal (Nov 2026): virtual
  queues must show the current and highest possible price; personalised pricing targeting minors
  restricted; verify progress.

## 8. Price increases

1. Check the contract: consumer contracts cannot let the seller change the price unilaterally
   (black-listed clause, R212-1 3°), except in open-ended contracts with prior notice and a right
   to terminate (R212-4; telecom-specific notice rules too; verify). B2B: follow the contract
   (indexation clause, notice period).
2. Segment: grandfather or phase for long-standing or at-risk customers; new prices for new
   customers first.
3. Announce 30-90 days ahead (B2B: before renewal and budget cycle): what changes, when, why
   (value added, costs), what they can do (lock annual price, switch tier). No apology tone, no
   euphemism.
4. Equip sales and support with an FAQ and a small, time-boxed retention offer.
5. Measure churn, downgrades and win rate for 90 days against a pre-set threshold.

## 9. Testing prices

- Price A/B tests on live consumer traffic risk unfair or discriminatory pricing complaints,
  personalised-price disclosure duties, and support headaches when users compare. Prefer:
  sequential tests by period or market, new-visitor cohorts only, packaging tests, painted-door
  tests (show price, measure clicks, then explain), or B2B proposal tests across reps.
- Power: price tests need conversions, not visits; with < ~100 conversions per arm per week, run
  longer or test bigger differences (`product-management` section 7).
- Judge on revenue per visitor and retention after 60-90 days, not conversion alone.

## Traps

| Trap | Fix |
|---|---|
| Cost-plus because it feels fair | Cost = floor; price from value and alternatives |
| Five tiers with unclear differences | Three tiers, one sentence per upgrade reason |
| Discounts as default closing tool | Approval matrix and give-get |
| Permanent "-50%" banner | 30-day lowest price rule; real promotions only |
| HT price shown to consumers | TTC, all mandatory fees in |
| Silent price rise on subscribers | Notice + termination right; follow the contract |
| Price A/B test judged on conversion only | Revenue per visitor and retention |

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

- Floor (margin after variable costs), reference (alternative) and ceiling (value) are written
  with evidence; the value metric is chosen and explained in one sentence.
- Tiers have one reason to upgrade each; annual and monthly prices shown.
- Discount matrix, give-get list and pocket-price tracking exist for B2B.
- Consumer prices TTC with fees; promotions keep 30-day reference history; personalised pricing
  disclosed or not used.
- Any price change has a contract check, notice plan, FAQ and a 90-day metric with threshold.
