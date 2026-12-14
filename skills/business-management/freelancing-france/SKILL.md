---
name: freelancing-france
description: Working as a freelancer or independent consultant in France — choosing micro-entreprise vs EURL or SASU vs portage salarial by net income and social protection, setting a day rate (TJM) and estimating net, platforms (Malt, Crème de la Crème, Comet, Upwork, Free-Work) and their fees, service contracts and CGV, IP assignment clauses, client acquisition, quotes, invoicing and payment terms, RC Pro insurance, requalification risk (salariat déguisé) and the client's vigilance duty, and URSSAF and CFE basics. Use when going freelance, comparing statuses, pricing a mission, signing a client or platform contract, invoicing, or checking if a long mission looks like disguised employment. Mots-clés FR — freelance, indépendant, auto-entrepreneur, micro-entrepreneur, portage salarial, TJM, taux journalier, consultant, mission, Malt, SASU, EURL, facturer, RC Pro, requalification, salariat déguisé
license: MIT
---

# Freelancing in France

**Rates and thresholds change every year: confirm on urssaf.fr, autoentrepreneur.urssaf.fr,
entreprendre.service-public.gouv.fr, impots.gouv.fr. Figures below are 2026, verify current.**
Information, not legal/tax advice; consult an expert-comptable before choosing a status above
about €60k turnover, and a lawyer for a contested contract or requalification.

Related: registering and statuts in depth `company-creation-france`; bookkeeping, VAT, invoices
`accounting-tax-france`; clause-by-clause contract review `contracts-france`; writing quotes and
answering inquiries `business-inquiries-quotes`; IP `intellectual-property-france`.

## 1. Choose the status

| | Micro-entreprise | EURL at IS (gérant TNS) | SASU (président assimilé salarié) | Portage salarial |
|---|---|---|---|---|
| Setup / running cost | Free / near zero | Statuts, accountant ~€1.5-3k/yr | Same, payroll adds cost | None; management fee ~5-10% of billed HT |
| Social charges | % of turnover: BNC 25.6%, BIC services 21.2% (2026) | ~40-45% of net pay | ~75-80% of net pay; none on dividends | Full employee charges deducted |
| Expenses deductible | No (flat allowance for tax only) | Yes | Yes | Yes, as professional expenses |
| Turnover ceiling | €83,600 services (2026-2028) | None | None | None |
| Unemployment insurance | No (ATI only, narrow) | No (ATI) | No | **Yes** (France Travail) |
| Pension / sickness | Weak at low turnover | Medium | Good if paid salary | Good (employee) |
| Rough net / billed HT | ~70-75% before income tax | ~50-60% | ~45-55% | ~50% |
| Best for | Start, test, under ~€50k with few costs | €60k+ with costs, low cash needs | Raising cash, dividends, mixed pay | Keep employee rights, short missions, transition |

Rules of thumb:
- Start in micro unless expenses exceed ~25% of turnover or turnover will pass the ceiling.
- Above ~€80-100k billed, model EURL vs SASU with an accountant (salary/dividend mix; PFU on
  dividends 31.4% since 2026; EURL gérant dividends above 10% of capital bear TNS charges).
- Leaving a CDI with ARE rights: ARE can be maintained or taken as ARCE capital in micro,
  EURL or SASU; portage keeps you salaried and builds new rights. Decide before registering.
- ACRE for creations from 1 July 2026 (micro): 25% reduction, not 50% (décret 2026-69); must be
  requested from URSSAF within 60 days.
- Portage requires an autonomous expert finding their own clients; minimum gross pay is set by
  the branch convention (IDCC 3219) as a % of the PMSS (verify current), and management fees
  must be written in the contract.

## 2. Set the TJM (day rate)

1. Billable days: ~228 working days (after weekends, public holidays, 5 weeks off) − 40-60
   non-billable (prospecting, admin, training, sickness, gaps) = **150-170 in year one**,
   170-190 when established. Never plan on 218-228.
2. Target annual net (what you want to live on, before income tax) + business costs (laptop,
   software, RC Pro, accountant, coworking, travel) = required margin.
3. Gross-up by status: micro → divide by (1 − 0.256 − 0.002 CFP − 0.022 if versement libératoire)
   for BNC; company or portage → divide by the "net / billed" ratio above.
4. TJM = required turnover / billable days. Cross-check with market (Malt rate pages, Free-Work
   barometer, peers). Round up; quote per day, not per hour, for missions.

Worked example (BNC micro, 2026, verify rates): want €48k net, €5k costs, 170 days.
(48,000 + 5,000) / (1 − 0.28) ≈ €73,600 turnover → TJM ≈ €435. Under the €83,600 ceiling.

Raise the rate at each new client and every January (written notice); fixed-price only with a
tight spec and a change-request clause. Platform fees (section 3) come off the TJM: price them in.

## 3. Platforms and channels (fees: check current, they changed several times in 2026)

| Channel | Model | Fee to freelancer |
|---|---|---|
| Malt | Marketplace, France leader | Service fee on missions: 5% HT standard, up to 10% on some new client relations (2026); client pays its own fee |
| Crème de la Crème | Curated, selection test | Commission on missions (check current) |
| Comet | Tech, curated | Margin taken on client side (check current) |
| Upwork | Global, USD/EUR | Variable 0-15% per contract since May 2025, plus Connects to bid |
| Free-Work | IT job board | No commission; contracts often via ESN (intermediated, margin taken) |
| ESN / sociétés de conseil | Subcontracting | ESN keeps 10-30% margin; check payment terms and non-solicitation |
| Network, referrals, LinkedIn content | Direct | 0%; best margins after year one |

Client acquisition: niche + proof (case studies with numbers), a portfolio page, 3-5 warm
contacts per week, ask every happy client for an intro and a written recommendation. Aim to
reduce any single client to under 50% of turnover (economic dependence is also a requalification
indicator).

## 4. Contract and CGV

Never start without a signed quote or contract. Minimum contents (see `contracts-france`):
- Parties (SIREN), scope and deliverables, acceptance criteria and deadline for acceptance
  (silence = accepted after N days), timeline, rate, expenses, payment terms.
- **Means vs results obligation** (obligation de moyens for consulting/dev by default; say it).
- Liability cap (e.g. fees paid in the last 12 months), exclusion of indirect damages.
- Change requests: written, priced before work.
- Termination: notice (e.g. 15-30 days), payment of work done.
- Non-solicitation (12 months max, proportionate) rather than non-compete.
- Confidentiality; GDPR art. 28 clauses if you process client personal data (`gdpr-compliance`).
- **IP**: you own what you create until assigned in writing. A copyright assignment must list
  each right assigned, field, place and duration (CPI L131-3); a global assignment of future
  works is void (L131-1). Unlike employees (L113-9), freelance software is not automatically
  the client's. Assign on full payment; keep reusable tools and know-how licensed, not assigned.
- CGV: if you have them, you must communicate them to any B2B buyer who asks; they are the
  basis of negotiation (C. com. L441-1). Include late penalties and the €40 recovery indemnity.

## 5. Invoicing and getting paid

- Invoice per `accounting-tax-france` (mandatory mentions; "TVA non applicable, art. 293 B du
  CGI" in franchise; services VAT franchise base threshold €37,500 in 2026, verify).
- E-invoicing: receiving is mandatory since 1 Sept 2026; issuing from 1 Sept 2027 for micro and
  PME. Pick a plateforme agréée now.
- Terms: default 30 days after service if nothing agreed; contractual max 60 days from invoice
  (or 45 days end of month). Ask a 30% deposit for new clients and fixed-price work; invoice
  monthly on time-and-materials.
- Chase at D+1, D+15 (formal reminder), D+30 mise en demeure, then injonction de payer.

## 6. Requalification risk (salariat déguisé)

Registered independents are presumed non-employees (C. trav. L8221-6), but the presumption falls
if a **lien de subordination** is shown: the client gives orders, controls execution, and can
sanction. Courts look at facts, not the contract label (Cass. soc. Take Eat Easy 2018, Uber 2020).
Consequences for the client: back pay and charges, travail dissimulé penalties; for you,
possible loss of the independence you priced.

Red flags: fixed hours set by the client, manager approves leave, company email signature as
staff, annual reviews, a single client for years, work identical to employees', no freedom to
refuse tasks or work for others. Keep: your own tools, your own schedule, deliverable-based
invoices, several clients, written change requests.

Client side: for contracts of at least €5,000 HT the client must obtain your URSSAF
**attestation de vigilance** at signature and every 6 months (L8222-1, D8222-5); download it from
your URSSAF space before they ask.

## 7. Insurance and social basics

- **RC Pro**: mandatory for some regulated activities (e.g. health, accounting, some advisory,
  construction has décennale); for others legally optional but often required by clients and
  platforms. IT consulting typical €200-600/yr; check the cover amount, exclusions (cyber,
  "obligation de résultat"), and retroactive cover.
- Also consider prévoyance (sickness/disability; micro coverage is thin) and a PER for pension.
- URSSAF (micro): declare turnover monthly or quarterly on autoentrepreneur.urssaf.fr, even at
  zero. Versement libératoire option if household income allows (BNC 2.2%, BIC services 1.7%).
- **CFE**: exempt in the creation year; then due each December; micro below €5,000 turnover is
  exempt (verify). Create your impots.gouv professional space to receive the notice.
- Training rights: CFP contribution (0.2% BNC) funds training through FIF PL or Agefice.

## Traps

| Trap | Fix |
|---|---|
| TJM = former salary / 218 days | Use the method in section 2; usually 1.6-2× that |
| Micro with high expenses | Model EURL/SASU or portage |
| Passing the micro ceiling unnoticed | Track monthly; plan the switch with an accountant |
| No contract, "we'll sort it out" | Signed quote with scope and change clause |
| Code delivered without IP clause | Written, itemised assignment on payment |
| One client 100% for 3 years, fixed hours | Diversify; deliverable-based work |
| Forgetting platform fee and VAT in price | Price net of fees; check VAT status |

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

Status chosen with a written net-income comparison; TJM computed from billable days and
status charges and checked against market; every mission has a signed contract or quote with
scope, acceptance, payment terms, liability cap and an itemised IP assignment; invoices carry
mandatory mentions and a plateforme agréée receives e-invoices; RC Pro is in place where
required or requested; URSSAF declarations and CFE are calendared; no mission shows the
subordination red flags, and the attestation de vigilance is ready for clients.
