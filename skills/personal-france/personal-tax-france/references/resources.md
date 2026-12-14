# Personal Income Tax and Local Taxes (France): resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [impots.gouv.fr, espace particulier](https://www.impots.gouv.fr/particulier) — declaration, withholding management, secure messaging (réclamations), payment.
- [Barème de l'impôt sur le revenu, F1419](https://www.service-public.gouv.fr/particuliers/vosdroits/F1419) — current bands, quotient familial, décote.
- [Frais professionnels: forfait ou frais réels, F1989](https://www.service-public.gouv.fr/particuliers/vosdroits/F1989) — 10% min/max, what counts as frais réels.
- [Crédit d'impôt emploi à domicile, F12](https://www.service-public.gouv.fr/particuliers/vosdroits/F12) — ceilings, eligible services, avance immédiate.
- [Garde d'enfant hors du domicile, F8](https://www.service-public.gouv.fr/particuliers/vosdroits/F8) — 50% credit, €3,500 ceiling.
- [Revenus locatifs location nue, F1991](https://www.service-public.gouv.fr/particuliers/vosdroits/F1991) — micro-foncier vs réel, déficit foncier.
- [Revenus d'une location meublée, F32744](https://www.service-public.gouv.fr/particuliers/vosdroits/F32744) — micro-BIC thresholds, réel, LMNP/LMP.
- [Assurance-vie: imposition des revenus, F22414](https://www.service-public.gouv.fr/particuliers/vosdroits/F22414) — 8-year rules, allowances.
- [Taxe foncière, F59](https://www.service-public.gouv.fr/particuliers/vosdroits/F59) and [taxe d'habitation résidences secondaires, F42](https://www.service-public.gouv.fr/particuliers/vosdroits/F42).
- [IFI: personnes et biens concernés, F563](https://www.service-public.gouv.fr/particuliers/vosdroits/F563) and [calcul, F138](https://www.service-public.gouv.fr/particuliers/vosdroits/F138).
- [Formulaire 3916 (comptes à l'étranger)](https://www.impots.gouv.fr/formulaire/3916/declaration-par-un-resident-dun-compte-letranger-ou-dun-contrat-de-capitalisation-o) — foreign accounts, life insurance, crypto accounts.
- [BOFiP-Impôts](https://bofip.impots.gouv.fr/) — official doctrine (barèmes BOI-BAREME), enforceable against the administration.
- [Légifrance](https://www.legifrance.gouv.fr/) — Code général des impôts, Livre des procédures fiscales (bot-blocked to scripts; opens in a browser).
- [Calendrier de la déclaration (economie.gouv.fr)](https://www.economie.gouv.fr/particuliers/impot-sur-revenu-calendrier) — dates of the current campaign (bot-blocked to scripts).

- [Sanctions en cas de déclaration en retard (service-public F34175)](https://www.service-public.gouv.fr/particuliers/vosdroits/F34175) — 10% / 20% / 40% / 80% majorations (CGI 1758 A, 1728).
- [Délai général de réclamation (BOFiP BOI-CTX-PREA-10-30)](https://bofip.impots.gouv.fr/bofip/597-PGP.html/identifiant=BOI-CTX-PREA-10-30-20260422) — N+2 for income tax, N+1 for local direct taxes (LPF R*196-2).
- [Dispense du prélèvement forfaitaire non libératoire (impots.gouv)](https://www.impots.gouv.fr/particulier/questions/puis-je-beneficier-dune-dispense-du-prelevement-forfaitaire-non-liberatoire) — RFR thresholds: interest €25k/€50k, dividends €50k/€75k.
- [Modulation du PAS (BOFiP BOI-IR-PAS-20-30-20-10)](https://bofip.impots.gouv.fr/bofip/11263-PGP.html/identifiant=BOI-IR-PAS-20-30-20-10-20230706) — 5% threshold since LF 2023; €200 condition removed by LF 2020.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Simulate income tax, PAS rate, IFI | [Simulateurs impots.gouv.fr](https://www.impots.gouv.fr/simulateurs) | Free, official; use before signing the declaration |
| Model the French tax-benefit system in code | [OpenFisca France](https://github.com/openfisca/openfisca-france) | AGPL-3.0; Python rules engine used by government simulators; check the legislation date |
| Track household income and spending | [Actual Budget](https://www.actualbudget.org/), [GnuCash](https://www.gnucash.org/) | MIT / GPL; keep the records that back frais réels and credits |
| Crypto gain computation (2086) | Waltio, Koinly (paid) | Commercial; verify the portfolio formula and export the 2086 detail |
| Declare home employees, get the credit monthly | [CESU URSSAF](https://www.cesu.urssaf.fr/) | Free; avance immédiate du crédit d'impôt |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| French public open data (DVF property sales, tax and benefit datasets, Sirene) | [data.gouv.fr MCP](https://github.com/datagouv/datagouv-mcp) | Official (data.gouv.fr), MIT; public hosted endpoint `https://mcp.data.gouv.fr/mcp`, no auth, read-only; searches datasets and queries tabular files |

No MCP server as of Nov 2026 for impots.gouv.fr personal accounts (no public API for individuals); never give an agent your FranceConnect credentials.

## Learning (books, courses, guides)
- [La finance pour tous (IEFP)](https://www.lafinancepourtous.com/) — neutral explanations of income tax, PAS, investment taxation.
- [Brochure pratique IR (impots.gouv.fr)](https://www.impots.gouv.fr/particulier) — yearly official guide to every box of the 2042 (published each spring).

## Quick references and cheat sheets
- [Calcul des droits et barèmes (service-public, IR dossier)](https://www.service-public.gouv.fr/particuliers/vosdroits/F1419) — one-page bands and quotient caps.

## Communities / where experts answer
- [Secure messaging of the espace particulier](https://www.impots.gouv.fr/particulier) — written answers from your SIP; keep them as proof (rescrit for binding positions).
- [Médiateur des ministères économiques et financiers](https://www.economie.gouv.fr/mediateur) — free mediation after a rejected réclamation (bot-blocked to scripts).
