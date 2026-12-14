---
name: personal-finance-france
description: Managing a French household's money and savings — budgeting and an emergency fund, livrets réglementés (Livret A, LDDS, LEP rates and caps), PEA and PEA-PME, assurance-vie (fonds euros vs unités de compte, 8-year taxation, beneficiary clause), PER (deduction vs exit taxation), ETFs and fee control, consumer and mortgage credit with the taux d'usure, spotting investment scams with AMF blacklists and ORIAS, and over-indebtedness (surendettement) at the Banque de France. Use when someone in France wants to build a budget, choose where to put savings, open or compare a PEA, assurance-vie, PER or brokerage account, pick ETFs, take or restructure a loan, check if an investment offer is legitimate, or is struggling with debt. Mots-clés FR — budget, épargne, épargne de précaution, Livret A, PEA, assurance-vie, PER, placement, investir, crédit immobilier, prêt, surendettement, arnaque investissement, bourse, ETF
license: MIT
---

# Personal Finance and Investing (France)

**Rates and caps change (livrets every 1 Feb and 1 Aug, usure every quarter): verify current on
service-public.gouv.fr, economie.gouv.fr, AMF and Banque de France.** Information, not
investment advice; for personalized advice use a conseiller en investissements financiers (CIF)
registered at ORIAS, preferably fee-only. Taxation details: `personal-tax-france`. Estate side
of assurance-vie: `family-succession-france`. Buying a home: `real-estate-housing-france`.

## 1. Order of operations

1. **Budget**: list net income and fixed costs (rent/loan, insurance, energy, transport,
   subscriptions); track 2-3 months of actual spending (bank app categories or a spreadsheet).
   Rule of thumb 50/30/20 (needs/wants/savings); automate a transfer to savings on payday.
2. **Pay off expensive debt first** (revolving credit, overdraft: often 15-22% APR).
3. **Emergency fund**: 3 months of expenses (6 for self-employed, single income, or unstable job)
   on livrets, available in 24 h.
4. **Short-term projects (under 3-5 years)**: livrets, fonds euros, term accounts. No equities.
5. **Long-term (8+ years)**: diversified equity ETFs in PEA and/or assurance-vie, PER if the tax
   math works.
6. Check insurance (habitation, RC, prévoyance/death cover if dependents or a mortgage).

## 2. Livrets réglementés (tax-free, capital guaranteed)

| Account | Rate from 1 Aug 2026 (verify) | Cap | Who |
|---|---|---|---|
| Livret A | 1.7% | €22,950 | Anyone, one per person |
| LDDS | 1.7% | €12,000 | Adult taxpayer resident, one per person |
| LEP | 2.5% | €10,000 | Revenu fiscal de référence under a ceiling (check annually); best risk-free rate |
| Livret jeune (12-25) | ≥ Livret A, set by bank | €1,600 | Young people |

Interest is computed by quinzaine (deposit before the 1st or 16th). Fill the LEP first if
eligible, then Livret A/LDDS. PEL/CEL: rate fixed at opening; PEL now taxed (PFU) from the first
year for plans opened since 2018.

## 3. Long-term envelopes compared

| | PEA | Assurance-vie | Compte-titres (CTO) | PER |
|---|---|---|---|---|
| Invest in | EU shares, ETFs eligible PEA (many world ETFs use synthetic replication) | Fonds euros + unités de compte (ETFs, funds, SCPI) | Anything | Fonds euros, UC, ETFs; locked until retirement |
| Cap | €150,000 payments (PEA + PEA-PME €225,000 combined); PEA jeune €20,000 | None | None | None (deduction capped) |
| Tax on gains | After 5 years: IR-free, social charges only (18.6% in 2026); withdrawal before 5 years closes it (exceptions) | After 8 years: allowance €4,600 / €9,200 couple per year on gains, then 7.5% (premiums ≤ €150,000) + 17.2% social charges | PFU 31.4% or barème | Deposits deductible from taxable income; at exit capital taxed at barème, gains at PFU |
| Estate | Closed at death, enters succession | Outside succession within limits | In succession | Like assurance-vie (insurance PER) |
| Best for | Equity core, lowest cost | Flexibility, estate planning, safe bucket | Non-EU assets, bonds, anything else | High marginal rate (30%+) now and lower in retirement |

- Open a PEA early (just €10) to start the 5-year clock; assurance-vie same for the 8 years.
- Assurance-vie: choose an online contract with no entry fees, management fees ≤ 0.6%/year,
  a wide ETF list; avoid bank contracts with 2-3% entry fees. Fonds euros returns vary by insurer
  (check last year's net rate) and some require a minimum UC share. Write the **clause
  bénéficiaire** yourself (named people, ranks, "à défaut mes héritiers").
- PER: deducting at 11% marginal rate and paying barème at exit rarely pays off; at 30-41% it
  often does. Early exit allowed for main-residence purchase and accidents of life.
- Transfer: PEA can move between banks (fees capped); assurance-vie cannot move without
  closing (taxable), except within the same insurer (loi PACTE) — choose well at the start.

## 4. ETFs and fees

- A low-cost diversified core: MSCI World / ACWI / All-World (developed + emerging), or a
  World + Emerging split. Check TER (≤ 0.3%), fund size, replication, accumulating vs
  distributing (accumulating avoids yearly tax on a CTO), currency of the index not the share.
- **Fees compound**: 1.5% extra a year costs ~25-30% of the final capital over 30 years. Compare
  broker order fees, custody fees, and the contract's annual fee.
- Invest regularly (monthly DCA) and rebalance once a year or at ±5-10 points of drift.
- Allocation by horizon: money needed within 3-5 years stays out of equities; equities can
  fall 30-50% and take years to recover. Diversify across regions, sectors, issuers; don't hold
  more than ~5-10% in a single stock or in crypto.
- Real estate exposure via SCPI: high fees (8-12% entry), illiquidity, capital not guaranteed.

## 5. Credit

- **Taux d'usure** (legal APR ceiling) set quarterly by Banque de France; Q4 2026 mortgages fixed
  rate: 4.09% (under 10 years), 4.68% (10-20), 5.40% (20+) (verify current). A loan with an APR
  (TAEG, including insurance and fees) above it cannot be granted.
- Consumer credit: 14-day withdrawal period; compare TAEG, not the nominal rate; avoid revolving
  credit and buy-now-pay-later stacking. Loan insurance on a mortgage can be changed any time
  (loi Lemoine) with equivalent cover: often saves thousands.
- Rachat/regroupement de crédits: only if the total cost drops; longer duration usually raises it.
  Intermediaries must be ORIAS-registered and cannot charge before the loan is signed.
- Debt ratio for a mortgage: see `real-estate-housing-france` (HCSF 35%).

## 6. Scams (arnaques financières)

Red flags: guaranteed high return, urgency, contact via social media/WhatsApp/"advisor" calling,
crypto/forex/wine/diamonds/parking/livestock, a site cloning a real bank (usurpation), request to
pay to unlock "your gains", recovery services after a scam.

1. Check the seller: **AMF listes noires** and **REGAFI** (banks, payment), **ORIAS**
   (intermediaries, CIF), AMF register of PSAN/CASP for crypto (MiCA authorization).
2. Never give codes, never install remote-access software, never validate a strong-auth
   request you didn't start.
3. Victim: stop paying, contact your bank immediately (fraud dispute), file a complaint
   (police, or online for some frauds), report on AMF Épargne Info Service (01 53 45 62 00) and
   signal-arnaques/Pharos. Beware second-wave "recovery" scammers.

## 7. Over-indebtedness (surendettement)

When debts can no longer be paid in good faith:
1. Talk to creditors early; ask the bank for a payment plan; free help from Points conseil budget.
2. File a **dossier de surendettement** at the Banque de France (free, online or at a branch).
3. Once admissible: enforcement procedures suspended (up to 2 years), the commission sets a plan
   (up to 7 years), rate reduction, or rétablissement personnel (debt write-off) if the
   situation is hopeless. Listed in the FICP file during the measures.
4. Don't take new credit; keep paying rent and essential bills.

## Traps

| Trap | Fix |
|---|---|
| Saving in a current account (0%) | Livrets for cash, envelopes for long-term |
| Bank's own assurance-vie with entry fees and expensive funds | Online contract, ETFs, ≤ 0.6%/year fees |
| Equities for a purchase in 2 years | Match horizon to risk |
| Selling at the bottom of a crash | Write an investment policy beforehand; automate |
| Forgetting the PEA 5-year / AV 8-year clocks | Open both early with small amounts |
| PER at low marginal rate | Compare deduction now vs taxation at exit |
| "Guaranteed 10%/month" offers | AMF blacklist check; walk away |

Car insurance bonus-malus, buying a used car and EV aid: `vehicle-admin-france`; bank card fraud and fake-advisor scams: `personal-cybersecurity`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

A monthly budget and automatic savings exist, expensive debt is being paid off, an emergency fund
of 3-6 months sits on livrets (LEP first if eligible), long-term money is in low-fee diversified
ETFs inside the right envelopes with fees checked, every provider was verified on
AMF/REGAFI/ORIAS, and anyone in debt trouble has a plan or a Banque de France file.
