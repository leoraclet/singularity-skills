---
name: personal-tax-france
description: Handling a French household's personal taxes — the annual income tax return, prélèvement à la source and rate choices, barème and quotient familial, frais réels vs the 10% deduction, main credits and reductions (emploi à domicile, garde d'enfants, dons), rental income (micro-foncier, LMNP), capital gains on securities and crypto (PFU 31.4% in 2026), taxe foncière and taxe d'habitation on second homes, IFI, correcting a return, and contesting a tax. Use when someone in France prepares or checks their déclaration de revenus, chooses a withholding rate, declares rental, investment, or crypto income, receives an avis d'impôt or taxe foncière, owes IFI, or wants to fix or dispute a tax. Mots-clés FR — impôt sur le revenu, déclaration d'impôts, déclaration de revenus, prélèvement à la source, quotient familial, avis d'imposition, crédit d'impôt, réduction d'impôt, revenus fonciers, plus-values, taxe foncière, location meublée
license: MIT
---

# Personal Income Tax and Local Taxes (France)

**Figures below are for the 2026 campaign (revenus 2025) unless stated; they change every
finance law: verify current on impots.gouv.fr, service-public.gouv.fr and BOFiP.** Information,
not tax advice; consult an avocat fiscaliste, expert-comptable or notaire for complex cases
(non-residents, LMNP réel, large gains, IFI, international situations). Business taxes:
`accounting-tax-france`. Contesting procedure in general: `administrative-procedures-france`.

## 1. Annual calendar (typical; dates shift each year)

| When | What |
|---|---|
| January | 60% advance on recurring credits (emploi à domicile, garde, dons, EHPAD) paid ~mid-January |
| Early-mid April | Online declaration opens (9 April in 2026); paper deadline ~19-20 May |
| Late May - early June | Online deadlines by département: 2026 was 21 May (01-19, non-residents), 28 May (20-54), 4 June (55-976) |
| Late July - early August | Avis d'impôt; balance of credits paid or remaining tax collected (≤ €300 in one go in September, more spread Sept-Dec) |
| August - mid December | Online correction service (corriger ma déclaration en ligne) |
| September | New withholding rate applied from the declaration |
| Oct - Nov | Taxe foncière (15 Oct paper / ~20 Oct online in 2026, check avis), taxe d'habitation on second homes (15 Dec) |
| By 30 June each year | "Gérer mes biens immobiliers": declare occupancy only if something changed |

Late filing penalty: 10%; 20% if filed within 30 days of a mise en demeure; 40% if still not
filed 30 days after it (80% for occult activity), plus interest 0.20%/month. File even if no tax is due: the avis d'imposition is needed
for benefits, LEP, social housing, PTZ.

## 2. Prélèvement à la source (PAS)

- Taux personnalisé (default, household rate), **individualisé** (couples with unequal income:
  same total, split by individual income), **neutre** (non-personalized grid; employer doesn't see
  your rate; you pay the top-up yourself monthly).
- **Modulate** in "Gérer mon prélèvement à la source" when income changes (new job, retirement, birth,
  divorce, loss of income); downward only if the estimated tax is over 5% lower (no euro minimum
  since 2020). An error over 10% in a downward modulation triggers a penalty: estimate honestly.
- Life events (marriage/PACS, birth, death, divorce) must be reported within 60 days.
- Acomptes (monthly or quarterly) cover income without an employer/payer: rental income, micro-BNC/BIC,
  pensions alimentaires received, foreign income.

## 3. How the tax is computed

1. Revenu net imposable per category (salaries after 10% or frais réels, pensions after 10%,
   rental, BIC/BNC), minus deductible charges (pension alimentaire paid, PER contributions,
   CSG déductible) = revenu net global.
2. Divide by the number of parts (single 1, couple 2, +0.5 for each of the first two children,
   +1 from the third; +0.5 parent isolé case T, disability).
3. Apply the barème per part, multiply back.
4. Cap the benefit of each extra half-part (plafonnement du quotient familial: about €1,807 per
   half-part for 2025 income, verify current).
5. Décote for low tax, then reductions, then credits (credits are refunded if above tax).

Barème 2026 (revenus 2025, indexed +0.9%, loi de finances 19 Feb 2026), per part: 0% up to
€11,600; 11% to €29,579; 30% to €84,577; 41% to €181,917; 45% above. Check current each year.
High income: contribution exceptionnelle sur les hauts revenus (3-4% above €250k single / €500k
couple); a minimum effective rate surcharge (CDHR) applies to very high incomes (verify current).

## 4. Salaries: 10% vs frais réels

- Default 10% deduction: min €509, max €14,555 per person (2025 income, verify current).
- Choose **frais réels** when actual costs are higher: commuting (barème kilométrique; up to 40 km
  each way unless justified), meals (above a set value of a home meal), training, home office,
  professional double residence. Keep receipts 3 years; each household member chooses
  separately. Declared amount replaces the 10%; never both.

## 5. Main credits and reductions

| Item | Benefit (verify current) | Notes |
|---|---|---|
| Emploi à domicile (ménage, garde à domicile, jardinage, soutien scolaire) | Credit 50%, ceiling €12,000 + €1,500 per child/dependent (max €15,000; first year €15,000-18,000; disability €20,000) | Sub-caps for jardinage, bricolage, computer help; avance immédiate via URSSAF CESU+ gives it monthly |
| Garde d'enfant under 6 outside home (crèche, assistante maternelle) | Credit 50% of up to €3,500 per child, net of CMG aid | Meals excluded; split in garde alternée |
| Dons to organizations of public interest | Reduction 66% within 20% of taxable income | Carry over excess 5 years |
| Dons aide aux personnes en difficulté ("Coluche") | 75% up to €1,000, then 66% | Keep reçus fiscaux |
| PER contributions | Deductible from income within the plafond épargne retraite (on the avis) | See `personal-finance-france` |
| Pension alimentaire to adult child / parent | Deductible within a cap (child) or need-based | Recipient declares it |
| Frais de scolarité, EHPAD, cotisations syndicales | Fixed reductions/credits | Check boxes 7EA-7GZ |

Plafonnement global des niches fiscales: €10,000/year (higher for some overseas/Sofica). Pre-filled
amounts (CESU, CAF, URSSAF) can be wrong: check them against your own records.

## 6. Rental income

- **Location nue**: micro-foncier if gross rents ≤ €15,000 (30% flat allowance, box 4BE); otherwise
  or by option (3-year lock-in) **réel** on form 2044: deduct interest, works, charges,
  taxe foncière, insurance; déficit foncier offsets global income up to €10,700/year (excluding
  interest), the rest carries 10 years; keep the property let 3 years after using it.
- **Location meublée (LMNP)**: BIC. Micro-BIC: long-term furnished and classified tourist rentals
  €77,700 / 50% allowance; **unclassified meublé de tourisme €15,000 / 30%** (loi Le Meur,
  from 2025 income). Réel (accountant usually needed, form 2031): depreciation can zero the tax.
  **Since 15 Feb 2025**, depreciation deducted under réel is added back to the capital gain on
  sale (student/senior residences and EHPAD excluded); compare before choosing. LMP status when
  furnished receipts over €23,000 and over other activity income (social charges differ).
- Register a furnished activity via the guichet unique (INPI) for a SIRET; tourist lets may need
  a mairie registration number and have local day caps.
- Real-estate capital gains: 19% + 17.2% social charges, allowances by holding period (IR exempt
  after 22 years, social charges after 30); main residence exempt; the notaire computes and pays.

## 7. Securities, savings and crypto

- **PFU (flat tax) 31.4% in 2026**: 12.8% IR + 18.6% social charges (CSG raised to 10.6% by
  LFSS 2026, applied to gains of 2025 declared in 2026; verify current). Option for the barème
  (global, all investment income of the year) when the marginal rate is 0% or 11% — worth it
  with dividends because of the 40% allowance.
- Excluded from the CSG rise: assurance-vie (17.2%), livrets réglementés (tax-free), real estate
  income and gains. PEA after 5 years: IR-free, social charges at the new rate.
- Dividends/interest: 12.8% is withheld by the bank as an advance; request exemption by 30 Nov
  for next year if RFR (N-2) is below €50,000 single / €75,000 couple for dividends, €25,000 /
  €50,000 for interest.
- Losses on securities offset gains of the same year and the next 10 years.
- **Crypto**: gains computed on the whole portfolio at each sale to fiat or purchase of goods
  (crypto-to-crypto exchanges are not taxable) on form 2086; exempt if total disposals ≤ €305 in
  the year; PFU 31.4% or barème option. Mining/staking/frequent trading may be BNC/BIC.

## 8. Foreign accounts and assets

Declare every account opened, held or closed abroad (bank, broker, PayPal, Revolut, Wise,
crypto exchanges: 3916-bis) on **form 3916** each year, even if dormant or zero balance
(a payment account like PayPal used only for purchases or receiving under €10,000/year is exempt). Penalty
€1,500 per undeclared account (€10,000 in a non-cooperative state), €750 per crypto account.
Foreign life-insurance contracts too. Foreign income is declared even if taxed abroad
(2047, tax treaty credit).

## 9. Local taxes and IFI

- **Taxe foncière**: owner on 1 January; exemptions/relief for low-income seniors and disabled
  people, new builds (2-year exemption, check local deliberation), some energy works. Taxe
  d'habitation remains only on second homes (and vacant-housing taxes in tense zones).
- **IFI**: net real-estate assets over €1.3M on 1 January (verify current); 30% allowance on the main
  residence; declare with the income return (2042-IFI), bands 0.5-1.5%.

## 10. Fix or contest

1. Error found after filing: online correction (August-mid December). Later: **réclamation** in
   the secure messaging of your espace particulier until 31 December of the 2nd year after the
   tax (N+2) for income tax; only until 31 December N+1 for taxe foncière and taxe d'habitation.
2. Disagreement on a reassessment (proposition de rectification): answer within 30 days
   (extendable 30 on request), ask for the interlocuteur départemental, then the commission.
3. Rejected réclamation: conciliateur fiscal départemental, then médiateur des ministères
   économiques et financiers, then tribunal administratif within 2 months.
4. Can't pay: ask the SIP for a payment plan (délais de paiement) before the due date; remise
   gracieuse for hardship.
5. Good faith: the droit à l'erreur (loi ESSOC) waives penalties on first spontaneous correction.

## Checks before filing

- [ ] Pre-filled salaries, pensions, CAF/CESU amounts match payslips and statements
- [ ] Situation (parts, children, garde alternée, rattachement of adult children) is right
- [ ] 10% vs frais réels compared; rental and investment income declared on the right forms
- [ ] Foreign accounts (3916/3916-bis) listed; crypto disposals computed
- [ ] Simulate on impots.gouv.fr before signing; download the accusé de réception

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

The return is filed before the household's département deadline with pre-filled data verified,
the most favorable options chosen (10% vs réel, PFU vs barème, micro vs réel) with the numbers
compared, foreign accounts and crypto declared, the withholding rate is right for the coming
year, and any error has been corrected or contested within its deadline with proof kept.
