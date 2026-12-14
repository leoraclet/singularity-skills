---
name: accounting-tax-france
description: Running the finances of a French business — bookkeeping obligations and the plan comptable général, choosing an expert-comptable, invoicing rules and mandatory mentions, the mandatory e-invoicing reform and its calendar, VAT regimes and returns, corporate tax (IS) and CFE, payment terms and late-payment penalties, annual accounts approval and filing, cash-flow forecasting, and reading a balance sheet and income statement. Use when setting up accounting for a French company, small business or micro-entreprise, issuing invoices, handling TVA, preparing year-end accounts, managing cash, or interpreting financial statements. Mots-clés FR — comptabilité, bilan, compte de résultat, facture, facturation électronique, déclaration de TVA, impôt sur les sociétés, liasse fiscale, trésorerie, comptable, clôture des comptes, auto-entrepreneur, facturer, facture électronique obligatoire, à partir de quand, calendrier de la réforme, petite entreprise, TPE, ma boîte
license: MIT
---

# Accounting, Tax, and Cash (France)

**Rates, thresholds, and deadlines change: confirm on impots.gouv.fr (espace professionnel),
economie.gouv.fr, and with the expert-comptable.** Information, not tax advice.

## 1. Bookkeeping

- Companies: double-entry accounting per the plan comptable général (PCG), journals, general
  ledger, annual accounts (bilan, compte de résultat, annexe); keep documents 10 years.
- Micro-entreprise: chronological record of receipts (and purchases register for sales
  activities); separate bank account above a turnover level (dedicated account required after
  two consecutive years over €10,000).
- Use accounting software with bank feeds and the FEC export (Fichier des écritures comptables,
  required in a tax audit). Reconcile bank monthly.
- Expert-comptable: compare on scope (bookkeeping vs review only, payroll, legal secretariat),
  price, sector experience; get a lettre de mission.

## 2. Invoices

Mandatory mentions include: date, unique sequential number, seller and buyer identity (SIREN,
address), description, quantity, unit price excluding VAT, VAT rate and amount (or the
exemption mention), totals, payment due date, late-payment penalty rate, the €40 fixed
recovery indemnity (B2B), and four mentions added by the e-invoicing reform: client SIREN,
delivery address if different, nature of the operation (goods / services / both), and
"Option pour le paiement de la taxe d'après les débits" if opted.

**E-invoicing and e-reporting** (verify current: impots.gouv.fr, entreprendre.service-public.gouv.fr F31808):

| Date | Obligation |
|---|---|
| 1 Sept 2026 (in force) | Every VAT-registered business in France must be able to **receive** e-invoices (micro-entreprises in VAT franchise included); large companies and ETI must **issue** and e-report |
| 1 Sept 2027 | PME and micro-entreprises must **issue** e-invoices and e-report (B2C and cross-border transaction data, payment data) |

- Choose a **plateforme agréée** from the official list now (reception is already mandatory),
  check your entry in the annuaire, and make sure the platform carries the new mentions.
- Penalties (loi de finances 2026): €50 per invoice not issued electronically (cap €15,000/year);
  €500 per missing e-reporting transmission (cap €15,000/year); no platform for reception →
  formal notice with 3 months to comply, then €500, then €1,000 every further 3 months.
- Invoices to public bodies already go through Chorus Pro.

## 3. VAT (TVA)

- Franchise en base (2026, art. 293 B CGI, verify current): goods/accommodation €85,000
  (tolerance €93,500), services and most liberal professions €37,500 (€41,250). Above the base
  threshold in year N-1, or the tolerance threshold during year N, VAT applies (from the day of
  exceeding the tolerance). The 2025 plan for a single €25,000 threshold was repealed (loi du
  3 nov. 2025). No VAT charged; mention "TVA non applicable, art. 293 B du CGI".
- Otherwise: standard rate 20%, reduced 10%, 5.5%, 2.1% for listed goods/services; regime
  réel simplifié (annual return + installments) or réel normal (monthly CA3).
- VAT collected − VAT deductible (on compliant invoices) = due. Intra-EU B2B services/goods:
  reverse charge rules and the buyer's VAT number on the invoice.

## 4. Taxes and contributions

- **IS** (verify current): 15% on the first €42,500 of profit (prorated for non-12-month years)
  if turnover ≤ €10M and capital fully paid up and ≥ 75% held by individuals (or by companies meeting these conditions; group turnover
  counts: CE 13 March 2025); 25% above. Quarterly installments once IS exceeds €3,000.
  The contribution exceptionnelle on IS only hits turnover ≥ €1.5bn.
- **CFE** (local business tax; creation year exempt, file form 1447-C-SD by 31 Dec of the creation
  year), **CVAE** (phase-out postponed to 2030; nil below €500k turnover), payroll taxes if
  employees. Tax calendar in the professional space on impots.gouv.fr.

## 5. Payment terms (B2B)

Legal maximum: 60 days from invoice date, or 45 days end of month if agreed (sector exceptions).
Late penalties at least 3× the legal interest rate and the €40 indemnity are due automatically.
Chase early: reminder at due date → formal reminder → mise en demeure (`administrative-procedures-france`)
→ injonction de payer. Credit insurance or factoring for large receivables.

## 6. Year-end

Close (inventory, accruals, depreciation) → accounts → approval by partners within 6 months of
year-end → filing at the greffe (with option of confidentiality for small companies) → tax return (liasse fiscale).

## 7. Cash management

13-week rolling cash forecast (receipts by expected payment date, payments, VAT, social charges,
taxes, loan repayments). Watch: working capital need (BFR) from customer terms vs supplier terms,
stock. Cash, not profit, kills companies: act at the first projected negative week (negotiate
terms, BPI short-term financing, overdraft authorization before you need it).

## 8. Reading statements

Income statement: revenue, gross margin, EBITDA (EBE), operating result, net result. Balance
sheet: equity (must stay ≥ half of share capital or a procedure applies), debt, BFR, cash.
Ratios: gross margin %, EBE %, DSO (days sales outstanding), debt/equity, months of runway.

Budgets, forecasts, plan de financement and unit economics: `financial-planning-analysis`.
Invoicing public buyers via Chorus Pro, avance and intérêts moratoires on public contracts: see `public-procurement-france`; non-profit bookkeeping and tax status: see `association-france`.
The owner's household side (income tax return, PFU, LMNP, IFI): `personal-tax-france`.

Payment reminders, mise en demeure de payer and injonction de payer for unpaid invoices: `complaints-claims-correspondence`.

PSP payouts, fees and refunds reconciliation, SEPA mandates and payment webhooks: see `payments-integration`; online shop VAT (OSS) and consumer-law obligations: see `e-commerce-store`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

Books are kept to the applicable standard with monthly bank reconciliation, invoices carry all
mandatory mentions (including the four reform mentions), a plateforme agréée is receiving
e-invoices and the issuing date (Sept 2026 or Sept 2027) is known, VAT and tax deadlines are calendared, and a
rolling cash forecast is updated at least monthly.
