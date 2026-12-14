---
name: financial-planning-analysis
description: Financial planning and analysis (FP&A) for SMEs and startups — integrated 3-statement models, annual budget and rolling forecast, 13-week cash-flow forecast, unit economics (CAC, LTV, payback, contribution margin), break-even, pricing models, scenario and sensitivity analysis, KPI dashboards, valuation basics (DCF, multiples), and French specifics (BFR, plan de financement for a bank loan, Bpifrance guarantees). Use when building or reviewing a financial model, budget, forecast or cash plan, computing unit economics or break-even, preparing a bank loan file or investor model, valuing a small company, or setting up a monthly KPI and variance review. Mots-clés FR — plan de trésorerie, budget prévisionnel, prévisionnel financier, plan de financement, tableau de bord, point mort, marge, besoin en fonds de roulement, valorisation, tableau de flux, modèle financier, écarts budgétaires
license: MIT
---

# Financial Planning and Analysis

Cash decides survival, the P&L decides value, the balance sheet proves the model is consistent.
Idea validation and business plan narrative: `business-strategy-planning`. French bookkeeping,
VAT and tax: `accounting-tax-france`. Equity rounds and term sheets: `fundraising-france`.
Spreadsheet mechanics and model hygiene: `spreadsheets-modeling`. Figures for France change:
verify current on bpifrance.fr, banque-france.fr, impots.gouv.fr. Information, not financial
advice; a bank loan or valuation for a transaction needs an expert-comptable or adviser.

## 1. Pick the right model for the question

| Question | Model | Horizon / grain |
|---|---|---|
| Will we run out of cash soon? | 13-week direct cash forecast | Weekly, 13 weeks rolling |
| What should we spend next year? | Budget (P&L + headcount + capex) | Monthly, fiscal year |
| Where will we land this year? | Rolling forecast (actuals + reforecast) | Monthly, 12-18 months rolling |
| Can we borrow / raise / survive? | Integrated 3-statement model | Monthly 24-36 months, then annual to 5 years |
| Is each customer profitable? | Unit economics / cohort model | Per cohort per month |
| What is the company worth? | DCF + multiples cross-check | Annual, 5-10 years + terminal |

Build the smallest model that answers the question. A 13-week cash forecast beats a 5-year
model when runway is under 6 months.

## 2. Integrated 3-statement model

Order of build: assumptions → revenue drivers → costs (COGS, payroll with employer charges,
opex) → P&L → working capital (DSO, DIO, DPO in days) → capex and depreciation → debt and
interest → cash flow statement (indirect) → balance sheet.

Checks that must pass every period:
- Balance sheet balances (assets − liabilities − equity = 0) with **no plug**.
- Closing cash on the balance sheet = closing cash from the cash flow statement.
- Retained earnings roll: opening + net income − dividends = closing.
- Debt roll: opening + drawdowns − repayments = closing; compute interest on the opening
  balance (interest on the average balance creates a circular reference; if you must, add a
  circuit-breaker switch cell and enable iterative calculation deliberately).
- VAT is a cash timing item, not revenue: model collected and deductible VAT and the monthly
  or quarterly payment, or the cash forecast will be wrong by up to 20% of sales.

## 3. Budget and rolling forecast

1. Drivers, not lines: revenue = volume × price × conversion; payroll = headcount plan × loaded
   cost (France: employer charges roughly 40-45% of gross for a cadre, lower with reductions on
   low wages; use the URSSAF simulator, verify current).
2. Top-down target meets bottom-up build; reconcile the gap explicitly, don't average.
3. Monthly close + variance review within 10 working days: actual vs budget vs last forecast,
   split into volume, price and mix effects; comment only variances above a threshold
   (e.g. > 5% and > €5k).
4. Reforecast quarterly (or monthly when cash is tight); keep the original budget frozen for
   comparison.

## 4. 13-week cash forecast (direct method)

- Rows: opening cash; receipts by customer/invoice at the date you **expect** to be paid
  (history of actual DSO, not terms); payroll and social charges on their real dates (URSSAF
  on the 5th or 15th, verify); suppliers; rent; VAT; corporate tax installments; loan
  repayments; capex; closing cash; minimum cash threshold; undrawn facilities.
- Roll weekly: replace week 1 with actuals, add week 14, explain every variance > 10%.
- Trigger: first week below threshold → act now (collect, delay non-critical spend, negotiate
  supplier terms, draw facilities, short-term financing). Arrange lines before you need them.

## 5. Unit economics

| Metric | Formula (be explicit about what is included) |
|---|---|
| Contribution margin | Price − all variable costs (COGS, payment fees, shipping, variable support, commissions) |
| CAC | Sales + marketing cost of period (incl. salaries, tools) / new customers of the period; blended and paid-only separately |
| LTV | Contribution margin per customer per month × expected lifetime (1 / monthly churn), optionally discounted; cap lifetime at 3-5 years |
| CAC payback | CAC / monthly contribution margin per customer (months) |
| Net revenue retention | Revenue this period from last year's cohort / their revenue last year |
| Burn multiple | Net burn / net new ARR |

Rules of thumb (subscription): LTV/CAC ≥ 3, payback ≤ 12 months (SMB) to 18-24 (enterprise),
gross margin ≥ 70% for software. LTV on revenue instead of margin, or churn from a 3-month-old
cohort, inflates LTV: show cohorts.

## 6. Break-even and pricing

- Break-even volume = fixed costs / unit contribution margin; break-even revenue = fixed costs /
  contribution margin ratio. Margin of safety = (forecast − break-even) / forecast.
- Cash break-even differs: add loan principal, capex, BFR build-up; remove depreciation.
- Pricing models: cost-plus (floor only), value-based (anchor), tiered/good-better-best,
  usage-based (metric the customer controls and understands), freemium (needs conversion data),
  annual prepay discount (improves cash, ~10-20% off is common). Model each price change's effect
  on volume with an explicit elasticity assumption; a 1% price rise usually beats a 1% volume rise.

## 7. Scenarios and sensitivity

- Three named scenarios (base, downside, upside) switched by one selector cell; downside must
  include slower sales **and** later payments.
- Tornado / data table on the 5-8 drivers that matter (price, volume growth, churn, DSO, hiring
  pace, gross margin); report which driver moves cash low point most.
- Reverse stress test: what has to go wrong for cash to hit zero, and how likely is it?

## 8. KPI dashboard

One page, monthly: revenue and growth, gross margin %, EBITDA (EBE), net burn, runway in months
(cash / average net burn of last 3 months), cash low point date, DSO, BFR in days of sales,
headcount, pipeline coverage, and 3-5 unit-economics metrics. Show trend and target, not only
the value. Each KPI has an owner and a formula written once.

## 9. Valuation basics (SME / startup)

- **DCF**: free cash flow to firm = EBIT × (1 − tax) + D&A − capex − ΔBFR; discount at WACC;
  terminal value by Gordon growth (g ≤ long-run nominal GDP, ~2%) or exit multiple; check the
  terminal value share (> 75% of value means the forecast is doing little work). Small private
  companies carry a size/illiquidity premium: discount rates of 12-20%+ are normal; early
  startups are not valued by DCF.
- **Multiples**: EV/EBITDA, EV/revenue (recurring revenue), P/E, from comparable transactions of
  similar size and sector; SME transaction multiples are well below listed peers. Equity value =
  EV − net debt (± BFR normalization).
- Always triangulate two methods and show the range, not a point.

## 10. French specifics

- **BFR** (besoin en fonds de roulement) = stocks + créances clients − dettes fournisseurs −
  dettes fiscales et sociales; express in days of revenue. Growth consumes BFR: model it monthly.
- **Plan de financement** (bank loan file): table over 3 years of **besoins** (investissements,
  frais d'établissement, BFR de départ, remboursements d'emprunt) and **ressources** (apport,
  capital, prêts d'honneur, emprunts, subventions, CAF/capacité d'autofinancement); resources ≥
  needs every year. Banks look at apport (often 20-30% of the project, verify), CAF covering
  annual loan repayments with margin, personal guarantees asked.
- **Compte de résultat prévisionnel** and **plan de trésorerie** 12 months accompany it.
- **Bpifrance guarantee**: the bank (not you) requests a Bpifrance guarantee covering a share
  of its loan (quotité typically 40-70% depending on the fund, e.g. création, développement,
  transmission; verify current product sheets); it lowers the personal guarantee the bank asks.
  Prêts d'honneur (Initiative France, Réseau Entreprendre) are personal 0% loans that leverage a
  bank loan. The pandemic PGE is closed to new loans; existing PGE repayments belong in the plan.
- Reading statements and ratios (EBE, CAF, DSO): see `accounting-tax-france`.

## 11. Traps

| Trap | Fix |
|---|---|
| Hockey stick with flat costs | Tie hiring and opex to revenue drivers |
| Revenue recognized = cash received | Separate invoicing date, revenue period, payment date |
| VAT and social charges ignored in cash | Model them on their real payment dates |
| One scenario | Base / downside / upside with one switch |
| Plugs to make the balance sheet balance | Find the missing flow; a balanced sheet with a plug is wrong |
| Churn from early, small cohorts | Show cohort curves; use conservative churn |
| Valuation from listed-company multiples | Use transaction multiples of similar-size private deals |

For statistical demand or revenue forecasting with backtests, see `time-series-forecasting`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

The model answers the stated question at the right horizon; the balance sheet balances with no
plug and cash ties across statements; every number traces to a written assumption; a downside
scenario and a sensitivity on the key drivers exist; the 13-week cash forecast shows the low
point and the action trigger; unit economics are computed with explicit inclusions; and for a
French bank file, the plan de financement balances every year and BFR is modeled.
