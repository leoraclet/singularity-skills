---
name: social-benefits-france
description: Claiming and keeping French social benefits — Sécurité sociale health cover (ameli, carte Vitale, reimbursement, sick leave, ALD), complémentaire santé and C2S, CAF benefits (APL, prime d'activité, allocations familiales, overpayment recovery), unemployment benefits with France Travail (ARE eligibility, duration by age, rupture conventionnelle change of Sept 2026, ARE while creating a business), retirement (legal age, quarters), RSA conditions, disability (MDPH, AAH, RQTH), and simulating rights. Use when someone in France loses a job, has low income, has children, rents, is sick or disabled, approaches retirement, receives a CAF or France Travail decision, or asks which benefits they are entitled to. Mots-clés FR — APL, CAF, aides sociales, prime d'activité, allocations familiales, Pôle emploi, chômage, allocation chômage, RSA, retraite, Sécurité sociale, carte Vitale, mutuelle, arrêt maladie, handicap, droits sociaux
license: MIT
---

# Social Benefits (France)

**Amounts are revalued each April (CAF/RSA/AAH) or January (pensions); rules changed in 2025-2026
(unemployment, retirement suspension): verify current on service-public.gouv.fr, caf.fr,
ameli.fr, francetravail.fr, info-retraite.fr, monparcourshandicap.gouv.fr.** Information, not
legal advice; free help: CCAS of the mairie, France Services offices, social workers,
associations, Défenseur des droits. Contesting a decision: `administrative-procedures-france`
(recours amiable before court for CAF, CPAM, France Travail). General rights overview:
`citizen-rights-france`.

## 0. First step for anyone

1. **Simulate on mesdroitssociaux.gouv.fr** (official, ~60 benefits; FranceConnect pre-fills
   income) and the CAF simulator; non-take-up is massive (a third of RSA-eligible people don't
   claim).
2. Create accounts: ameli, caf.fr (or MSA for agricultural workers), France Travail, info-retraite,
   impots.gouv (the avis d'imposition is a key document). FranceConnect for all.
3. Report every change (income, address, couple, children, job) within a month: late reports
   create **indus** (overpayments) that are recovered, sometimes with penalties for fraud.

## 1. Health insurance (Assurance maladie)

- Coverage via work or residence (PUMa: stable and regular residence over 3 months).
- **Médecin traitant** declared (online by the doctor): otherwise reimbursement drops to ~30%.
  Typical base reimbursement: 70% of a GP visit at the secteur 1 tariff (€30 → €19 after the €2
  participation forfaitaire; service-public F1069), 65% for medicines with a major benefit; franchises médicales capped per year
  (check current amounts).
- **Carte Vitale**: update yearly at a pharmacy; the **appli carte Vitale** is accepted
  progressively nationwide. Lost card: order on ameli.
- **ALD** (long-term illness): 100% of related care at the base tariff, protocol by médecin
  traitant. Maternity: 100% from the 6th month.
- **Sick leave**: send the arrêt within 48 h (e-arrêt by doctor; paper forms are secure Cerfa only).
  Daily allowance after a 3-day waiting period, capped (cap lowered in 2025 to 1.4 SMIC, verify
  current); employer top-up per convention collective.
- **Complémentaire santé (mutuelle)**: mandatory employer plan for private employees (≥ 50%
  paid by employer). **C2S** (complémentaire santé solidaire): free under a low-income ceiling,
  under €1/day above it up to a second ceiling; RSA recipients get it automatically; renew yearly.
  100% Santé baskets: glasses, dental, hearing aids with no out-of-pocket.

## 2. CAF benefits

| Benefit | For | Key rules (verify current) |
|---|---|---|
| **APL / ALF / ALS** (aides au logement) | Tenants, students, some owners | Recomputed quarterly from the last 12 months of income (contemporanéisation); lease and decent home required; paid to landlord in social housing |
| **Prime d'activité** | Workers with modest income (from 18; students/apprentices above an earnings level) | Quarterly declaration, online, every 3 months or it stops; amount depends on household income |
| **Allocations familiales** | From 2 children under 20 | No application if already a CAF beneficiary; amount reduced above two income ceilings; extra at 14 |
| **PAJE** (prime de naissance, allocation de base, CMG) | Young children | Declare pregnancy before the end of the 14th week; CMG for crèche/assistante maternelle |
| **ASF** | Single parent not receiving support | Also paid while ARIPA pursues an unpaid pension alimentaire (`family-succession-france`) |
| **ARS** (rentrée scolaire) | Children 6-18 in school, income ceiling | Paid in August automatically if known |
| **RSA** | See section 5 | |

Amounts after 1 April 2026 revaluation (+0.8%): RSA single person, no other income
€651.69/month before the housing deduction; prime d'activité base amount ~€638 (check caf.fr).

Overpayment notice (notification d'indu): check the calculation, ask for a remise de dette or
payment plan, and contest within 2 months via the commission de recours amiable.

## 3. Unemployment (France Travail, ARE)

1. Register within 12 months of the end of the contract (online); end-of-contract attestation
   from the employer is sent electronically.
2. **Eligibility**: involuntary loss of job (dismissal, end of CDD, rupture conventionnelle,
   legitimate resignation cases, resignation for a reconversion project validated by Transitions
   Pro), at least **6 months worked (130 days / 910 hours) in the last 24 months** (36 months
   from 55 since 2025 rules; verify current).
3. **Duration** (contracts ending since 1 April 2025, with the 0.75 coefficient while
   unemployment is low): max **548 days (~18 months) under 55**, **685 days (~22.5) at 55-56**,
   **822 days (~27) at 57+**. **Since 1 Sept 2026, after a rupture conventionnelle**: max 15
   months under 55 and 20.5 months at 55+ (avenant n°2 of 10 April 2026 to the 2024 convention,
   agreed by arrêté of 19 June 2026; seniors can ask for an extension).
4. **Amount**: ~57-75% of the former daily reference salary; **dégressivité** of 30% from the 7th
   month when the daily allowance exceeds a threshold (~€92/day, i.e. former salaries
   around €4,900+ gross/month; check current), not from age 55; a floor applies. Waiting
   period of 7 days plus differences for paid leave and supra-legal severance.
5. Duties: monthly actualisation, the contrat d'engagement and activity obligations (since
   2025 all registered people sign one, with up to 15 h/week activities for RSA recipients);
   refusing reasonable offers or not attending can lead to suspension (sanction remobilisation).
6. **Creating a business**: keep ARE monthly (reduced by income) or take **ARCE** (60% of
   remaining rights in two installments); see `company-creation-france`.
7. End of rights: ASS (solidarity allowance) under conditions, or RSA.

## 4. Retirement (régime général + Agirc-Arrco)

- 2023 reform raised the legal age by steps to 64 and the required quarters to 172; the **LFSS
  2026 suspended it from 1 Sept 2026 until 2028**: 1964 born → 62 y 9 m and 170 quarters;
  1965 Jan-Mar → 62 y 9 m / 170; 1965 Apr-Dec → 63 y / 171; 1966 → 63 y 3 m; 1967 → 63 y 6 m;
  1968 → 63 y 9 m; from 1969 → 64 y (service-public A18825, verify current: the 2027 political
  calendar can change it again).
- Full rate (taux plein) automatically at 67 whatever the quarters. Long careers (carrière
  longue) can leave earlier: check on the simulator.
- **Check your relevé de carrière** on info-retraite.fr from 50: missing quarters (military
  service, unemployment, abroad, student jobs, children) are fixed with proofs (payslips) years
  ahead, not at the last minute. Apply online 4-6 months before the chosen date (single request
  for all schemes).
- Minimum pension (minimum contributif), ASPA for low-income seniors (recoverable on estate
  above a threshold), pension de réversion for widowed spouses (not PACS).
- Cumul emploi-retraite and retraite progressive: allowed under conditions (verify current).

## 5. RSA

- Age 25+ (or under 25 with children or 2 years of full-time work), legal residence (non-EU:
  5 years of residence permit with work right, exceptions), household resources below the
  amount. Apply via CAF/MSA online.
- Since 1 Jan 2025 (loi plein emploi): automatic registration with France Travail, contrat
  d'engagement with **15 h/week of activities** (training, job search, immersion; adaptable for
  health or family reasons). Non-compliance: graduated suspension (suspension-remobilisation).
- Quarterly declarations of income are mandatory. RSA entitles to C2S and often to local aid
  (transport, energy).

## 6. Disability (MDPH)

- One file (Cerfa 15692) at the departmental **MDPH**, with medical certificate (under 1 year) and
  a life-project section: it opens **AAH**, **RQTH** (worker status: adapted job, Agefiph aid),
  **PCH** (human/technical aid), CMI (mobility, priority, parking card), children's AEEH, school
  aids. Decisions by the CDAPH; processing often 4-6 months: file early, ask for RQTH at the
  same time.
- **AAH**: rate ≥ 80% or 50-79% with a substantial and lasting restriction to access a job;
  max €1,041.59/month after 1 April 2026; **déconjugalisée since Oct 2023** (partner's income no
  longer counted). Paid by CAF, combinable with work income within limits.
- Contest an MDPH decision: recours administratif préalable obligatoire (RAPO) within 2 months,
  then the pôle social of the tribunal judiciaire.

## Traps

| Trap | Fix |
|---|---|
| Forgetting the quarterly declaration (prime d'activité, RSA) | Calendar alert; payment stops |
| Not reporting a couple or income change | Report within a month; indus recovered |
| Registering at France Travail late | Within 12 months of the job end; rights can lapse |
| Assuming retirement age from the 2023 table | Use the 2026 suspension table and the simulator |
| Waiting to check the relevé de carrière until 62 | Check from 50, fix gaps early |
| No médecin traitant | Declare one; reimbursement drops otherwise |

Resignation and rupture conventionnelle letters, and how to word them before checking ARE impact: `career-correspondence`.

Residence conditions and titles for foreigners: `immigration-france`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

The person has simulated their rights on mesdroitssociaux.gouv.fr, filed each applicable claim
with the right body (CAF/MSA, CPAM, France Travail, MDPH, caisse de retraite), set reminders for
quarterly declarations and changes, knows the amounts and durations from official sources dated
for the current period, and has a recourse path with its 2-month deadline for any refusal or
overpayment notice.
