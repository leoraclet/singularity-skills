---
name: company-creation-france
description: Starting a business in France — choosing between micro-entreprise, entreprise individuelle, EURL/SARL, and SASU/SAS; the founder's social status (TNS vs assimilé salarié) and tax regime (IR vs IS, micro vs réel); statuts, capital deposit, domiciliation, registration through the guichet unique (INPI), Kbis, bank, insurance; start-up aids (ACRE, ARCE/ARE maintenance, prêts d'honneur, BPI); and the first-year obligations calendar. Use when someone wants to go self-employed, start out on their own, create, register, or choose a legal form for a business in France, compare statuses, or understand obligations after registration. Mots-clés FR — créer sa boîte, créer son entreprise, auto-entrepreneur, micro-entrepreneur, statut juridique, SASU, SARL, Kbis, immatriculation, domiciliation, aides à la création, ACRE, devenir indépendant, se mettre à son compte, se lancer, quel statut choisir, choisir son statut
license: MIT
---

# Creating a Company in France

**Verify every threshold, rate, and procedure on official sources before acting**: they change
yearly. Primary sources: entreprendre.service-public.gouv.fr, formalites.entreprises.gouv.fr
(guichet unique), urssaf.fr / autoentrepreneur.urssaf.fr, impots.gouv.fr, bpifrance-creation.fr.
This is information, not legal or tax advice: for real stakes, an expert-comptable or avocat.

## 1. Choose the legal form

| Form | Fits | Key traits |
|---|---|---|
| **Micro-entreprise** (EI under the micro regime) | Testing an activity, low costs, solo | Simple; social contributions as % of turnover; turnover ceilings €203,100 sales / €83,600 services (2026-2028); expenses not deductible; often VAT franchise |
| **EI au réel** | Solo with real expenses | Professional assets separated from personal by default (since 2022); TNS |
| **EURL / SARL** | Solo or small team wanting a company; family businesses | Gérant majoritaire = TNS (lower social charges, less coverage); rigid share transfers |
| **SASU / SAS** | Plans to raise money, add partners, or pay the founder as an employee-like officer | Président = assimilé salarié (higher charges, better coverage, no unemployment insurance); flexible statuts; BSPCE possible |

Decision drivers: expected profit and expenses, need for partners/investors, how the founder
wants to be paid (salary vs dividends), social protection wanted, unemployment benefits being
received (ARE), and administrative cost. Simulate with the URSSAF / BPI simulators and an
accountant: the "best" choice is a numbers question.

## 2. Tax regime

- Micro: micro-BIC (sales / services) or micro-BNC (liberal professions) with flat allowance
  (71% sales, 50% BIC services, 34% BNC); option for **versement libératoire** of income tax if
  the household's revenu fiscal de référence N-2 per part is under the limit (€29,315 for 2026 on the 2024 RFR; €29,579 for 2027).
- Micro social rates 2026 (urssaf.fr / bpifrance-creation.fr, verify current), plus CFP 0.1-0.3%
  and versement libératoire if opted:

| Activity | Social contributions | VL |
|---|---|---|
| Sales of goods (BIC) | 12.3% | 1% |
| Commercial / craft services (BIC) | 21.2% | 1.7% |
| Other services (BNC, SSI) | 25.6% | 2.2% |
| Regulated liberal professions (Cipav) | 23.2% | 2.2% |

- Companies: IS by default (15% up to €42,500 of profit for qualifying SMEs, 25% above; verify
  current), or temporary IR option (5 years) for young small companies.
- Founder pay: SAS dividends bear the flat tax (PFU) of 31.4% since 2026 (12.8% IR + 18.6%
  social levies) and no social contributions; SARL/EURL gérant majoritaire dividends above 10%
  of capital + premiums + current-account balances bear TNS social contributions. Model both.
- VAT: franchise en base below thresholds (invoices mention "TVA non applicable, art. 293 B du
  CGI"); otherwise collect and file (`accounting-tax-france`).

## 3. Steps

1. Validate the project (`business-strategy-planning`); check if the activity is regulated
   (diploma, licence, card: e.g. building trades, food, transport, finance, health).
2. Choose name (check INPI trademark base and data.inpi.fr), registered office (home,
   domiciliation company, or lease).
3. Write **statuts** (companies): object, capital, governance, decision rules, share transfer
   clauses. Models are a start; adapt clauses on governance and exits with care.
4. Deposit capital (bank, notary, or Caisse des dépôts) → certificate.
5. Publish the legal notice (annonce légale) for companies.
6. File on the **guichet unique** (formalites.entreprises.gouv.fr): forms, statuts, ID, proof of
   address, declaration of non-conviction, beneficial owners (RBE).
7. Receive SIREN/SIRET and **Kbis** (companies) or registration; open/unblock the business account.
8. Insurance: RC pro (mandatory in some activities), décennale for construction, premises, cyber.

## 4. Aids

**ACRE** (since 1 Jan 2026, verify current on urssaf.fr / service-public F11677): no longer
automatic; only listed profiles qualify (ARE/ASP recipients, long-term jobseekers, RSA/ASS,
18-25 year olds, under-30s not eligible for ARE, QPV or rural-zone creators, etc.); request the
URSSAF **within 60 days** of the start date. Micro-entrepreneurs: contributions cut by 25% (50%
before 1 July 2026) until the end of the 3rd civil quarter after the start, so start at a quarter
start. Other founders: 25% cut for 12 months if income ≤ €36,045, phased out at €48,060 (PASS).
Also: maintaining ARE or ARCE (lump sum)
for job seekers via France Travail, prêts d'honneur at 0% (Initiative France, Réseau Entreprendre,
France Active), BPI loans and guarantees, regional aids, incubators. Check eligibility before
registering: some aids must be requested before or at creation.

## 5. First-year calendar (typical)

Bookkeeping from day one; a plateforme agréée to receive e-invoices (mandatory since 1 Sept
2026; issuing from 1 Sept 2027 for PME/micro, `accounting-tax-france`); VAT returns per regime; URSSAF declarations (monthly/quarterly for
micro); CFE (creation year exempt; file 1447-C-SD by 31 Dec of that year); annual accounts and approval for
companies; trademark filing if the name matters.

Before choosing a company name, run a trademark clearance search (`intellectual-property-france`); for a non-profit project, see `association-france`.
Keeping unemployment benefits (ARE/ARCE) and other household benefits while starting out: `social-benefits-france`.

Working solo as a freelancer (status comparison by net income, TJM, platforms, requalification risk): see `freelancing-france`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

The form is chosen from simulated numbers for the founder's situation, regulated-activity
requirements are checked, registration produced a SIRET (and Kbis), the bank and insurance are
in place, and an obligations calendar exists, with each figure verified on an official site.
