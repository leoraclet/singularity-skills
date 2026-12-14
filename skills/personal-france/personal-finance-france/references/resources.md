# Personal Finance and Investing (France): resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [Épargne réglementée: taux en vigueur (service-public)](https://www.service-public.gouv.fr/particuliers/actualites/A15818) — Livret A, LDDS, LEP, PEL rates, updated each 1 Feb / 1 Aug.
- [Livret A, F2365](https://www.service-public.gouv.fr/particuliers/vosdroits/F2365), [LDDS, F2368](https://www.service-public.gouv.fr/particuliers/vosdroits/F2368), [LEP, F2367](https://www.service-public.gouv.fr/particuliers/vosdroits/F2367) — caps and eligibility.
- [PEA, F2385](https://www.service-public.gouv.fr/particuliers/vosdroits/F2385) — caps, withdrawals, taxation.
- [PER, F34982](https://www.service-public.gouv.fr/particuliers/vosdroits/F34982) — deduction, early release cases, exit taxation.
- [Assurance-vie: imposition, F22414](https://www.service-public.gouv.fr/particuliers/vosdroits/F22414).
- [AMF Espace épargnants](https://www.amf-france.org/fr/espace-epargnants) — guides, product warnings, Épargne Info Service.
- [AMF listes noires et mises en garde](https://www.amf-france.org/fr/espace-epargnants/proteger-son-epargne/listes-noires-et-mises-en-garde) — unauthorized sites and offers.
- [ORIAS](https://www.orias.fr/) — check any intermediary, CIF, credit broker, insurance agent.
- [REGAFI](https://www.regafi.fr/) — check banks and payment institutions authorized in France.
- [Banque de France: surendettement](https://surendettement.banque-france.fr/) — file online, procedure, FICP.
- [Banque de France](https://www.banque-france.fr/fr) — taux d'usure each quarter (bot-blocked to scripts).
- [Crédit à la consommation en difficulté, F34972](https://www.service-public.gouv.fr/particuliers/vosdroits/F34972) — options before surendettement.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Budget, envelopes | [Actual Budget](https://www.actualbudget.org/) | MIT; local-first, self-hostable |
| Double-entry household books | [GnuCash](https://www.gnucash.org/) | GPL; handles securities |
| Portfolio tracking, performance, rebalancing | [Portfolio Performance](https://www.portfolio-performance.info/) | EPL-1.0; local, imports broker CSVs |
| Compare ETFs (TER, size, replication, PEA eligibility) | [justETF](https://www.justetf.com/fr/) | Free tier; check the KID/prospectus too |
| Simulate taxes on investment income | [Simulateurs impots.gouv.fr](https://www.impots.gouv.fr/simulateurs) | Free, official |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| French public open data (DVF property sales, tax and benefit datasets, Sirene) | [data.gouv.fr MCP](https://github.com/datagouv/datagouv-mcp) | Official (data.gouv.fr), MIT; public hosted endpoint `https://mcp.data.gouv.fr/mcp`, no auth, read-only; searches datasets and queries tabular files |

No official MCP server as of Nov 2026 for French retail banks or brokers; use CSV exports. Bank-aggregation servers need full account access: avoid unless official and read-only.

## Learning (books, courses, guides)
- [La finance pour tous (IEFP)](https://www.lafinancepourtous.com/) — neutral, non-commercial courses on budget, savings, credit, investing.
- [Mes questions d'argent (Banque de France)](https://www.mesquestionsdargent.fr/) — official financial education portal (bot-blocked to scripts).

## Quick references and cheat sheets
- [Taux d'usure du trimestre (Banque de France)](https://www.banque-france.fr/fr) — current APR ceilings by loan type.
- [Points conseil budget and over-indebtedness procedure](https://surendettement.banque-france.fr/) — steps and timelines.

## Communities / where experts answer
- [AMF Épargne Info Service](https://www.amf-france.org/fr/espace-epargnants) — phone 01 53 45 62 00, questions and scam reports.
- [r/vosfinances](https://www.reddit.com/r/vosfinances/) — large French personal-finance community and wiki (bot-blocked to scripts; peer advice, verify).
