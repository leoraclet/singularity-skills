# Employment and HR (France): resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [Code du travail numérique](https://code.travail.gouv.fr/) — official plain-language answers personalized by convention collective; model letters.
- [Find your convention collective](https://code.travail.gouv.fr/outils/convention-collective) — by company name, SIRET, or IDCC.
- [Code du travail numérique, outils](https://code.travail.gouv.fr/outils) — simulators: notice, severance, salary gross/net, trial period.
- [Légifrance](https://www.legifrance.gouv.fr/) — Code du travail and conventions collectives (version en vigueur).
- [travail-emploi.gouv.fr](https://travail-emploi.gouv.fr/) — ministry fiches (contracts, CSE, apprenticeship, health and safety).
- [entreprendre.service-public.gouv.fr](https://entreprendre.service-public.gouv.fr/) — employer fiches (DPAE, registre du personnel, DSN, mutuelle).
- [URSSAF](https://www.urssaf.fr/) — DPAE, contributions, hiring aids, first-hire guidance.
- [net-entreprises.fr](https://www.net-entreprises.fr/) — file the DSN; [DSN-info](https://www.net-entreprises.fr/declaration/dsn-info/) for the norm and help (dsn-info.fr moved here).
- [TéléRC](https://www.telerc.travail.gouv.fr/) — mandatory online filing of ruptures conventionnelles.
- [France Travail](https://www.francetravail.fr/) — attestation employeur, recruiting help, hiring aids.
- [INRS](https://www.inrs.fr/) — DUERP method and sector risk guides; [OiRA](https://oira.osha.europa.eu/en) free online risk-assessment tools.
- [SMIC, entreprendre.service-public A15164](https://entreprendre.service-public.gouv.fr/actualites/A15164) — current and upcoming minimum wage amounts.
- [Aides à l'embauche d'un apprenti, F23556](https://entreprendre.service-public.gouv.fr/vosdroits/F23556) — amounts by size and diploma level, contract dates.
- [Entretien de parcours professionnel, F32040](https://entreprendre.service-public.gouv.fr/vosdroits/F32040) — periodicity and 8-year review.
- [Congé supplémentaire de naissance, F39685](https://www.service-public.gouv.fr/particuliers/vosdroits/F39685) — duration, timing, pay.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Gross/net and employer cost | [mon-entreprise.urssaf.fr](https://mon-entreprise.urssaf.fr/) | Free official salary simulator |
| Payroll (small companies) | [PayFit](https://payfit.com/) | (paid) SaaS, DSN included |
| Payroll (accountants, mid-size) | [Silae](https://www.silae.fr/) | (paid) market standard among expert-comptables |
| HR admin (leave, expenses) | [Lucca](https://www.lucca.fr/) | (paid) |
| Apprentices and young hires | [1jeune1solution](https://www.1jeune1solution.gouv.fr/) | Free official hiring aids and offers |
| Compare model letters | [Code du travail numérique](https://code.travail.gouv.fr/) | Free official templates |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

No mature MCP server as of Nov 2026 for French payroll or labour law; use the [mon-entreprise API](https://mon-entreprise.urssaf.fr/d%C3%A9veloppeur/api) for salary costs and the Légifrance API via [PISTE](https://piste.gouv.fr/) for Code du travail and conventions collectives (KALI). Legal text returned by any MCP server must still be checked against the official source (Légifrance, Judilibre) before it is cited.

## Learning (books, courses, guides)
- [ANACT](https://www.anact.fr/) — working conditions, QVT, prevention methods.
- [ameli.fr entreprise](https://www.ameli.fr/entreprise) — work accidents, sick leave employer obligations.
- [Bpifrance Création, synthèse LFSS 2026](https://bpifrance-creation.fr/boiteaoutils/loi-financement-securite-sociale-2026) — employer measures of the 2026 social security finance law.

## Quick references and cheat sheets
- [Code du travail numérique](https://code.travail.gouv.fr/) — search a question and pick the convention: fastest reliable answer.

## Communities / where experts answer
- [CNB, find an avocat](https://cnb.avocat.fr/) / [avocat.fr](https://www.avocat.fr/) — labor lawyer for dismissals and disputes.
- DREETS (inspection du travail renseignements) — free employer and employee information; contact via [travail-emploi.gouv.fr](https://travail-emploi.gouv.fr/).

## Adversarial review sources (2026-11-30)
- [entreprendre.service-public.gouv.fr A18837](https://entreprendre.service-public.gouv.fr/actualites/A18837) — aide exceptionnelle apprentissage (décret 2026-168); not cumulable with the €5,000 aide unique (< 250 staff, up to bac).
