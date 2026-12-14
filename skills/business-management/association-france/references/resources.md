# Association loi 1901 (France): resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [service-public.gouv.fr, Associations](https://www.service-public.gouv.fr/associations) — creation, declaration, governance, employment, dissolution fiches.
- [Le Compte Asso](https://lecompteasso.associations.gouv.fr/) — online declaration, modifications, grant applications.
- [associations.gouv.fr](https://www.associations.gouv.fr/) — ministry portal: guides, FDVA, contrat d'engagement républicain.
- [JOAFE (Journal officiel des associations)](https://www.journal-officiel.gouv.fr/pages/associations-recherche/) — search publications and published accounts.
- [BOFiP, organismes sans but lucratif](https://bofip.impots.gouv.fr/bofip/2659-PGP.html) — non-profit tax status, 4P test, franchise threshold.
- [impots.gouv.fr, associations](https://www.impots.gouv.fr/professionnel/je-suis-une-association) — taxes, rescrit, receipts declaration.
- [Réduction d'impôt pour dons (economie.gouv.fr)](https://www.economie.gouv.fr/particuliers/reduction-impot-don-associations) — donor rates and ceilings.
- [Mécénat d'entreprise (economie.gouv.fr)](https://www.economie.gouv.fr/entreprises/mecenat-dons-entreprise) — corporate gift reduction rules.
- [Chèque emploi associatif (URSSAF)](https://www.cea.urssaf.fr/) — CEA enrolment and declarations.
- [Légifrance, loi du 1er juillet 1901](https://www.legifrance.gouv.fr/loda/id/LEGITEXT000006069570/) — the founding text.
- [ANC règlement 2018-06](https://www.anc.gouv.fr/) — accounting plan for non-profits.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Members, dues, double-entry accounting | [Paheko](https://paheko.cloud/) | AGPL-3.0; French, associative chart of accounts, self-host or hosted |
| Dues, ticketing, donations with receipts | [HelloAsso](https://www.helloasso.com/) | Free for associations (voluntary tips from payers) |
| Check a partner association or company | [Annuaire des entreprises](https://annuaire-entreprises.data.gouv.fr/) | Free; RNA, SIREN, leaders, published data |
| Payroll for small employers | [CEA](https://www.cea.urssaf.fr/) | Free URSSAF service, limited to small associations |
| Find grants | [Aides-territoires](https://aides-territoires.beta.gouv.fr/) | Free public search of grants by territory and theme |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| RNA, Sirene and other public datasets | [data.gouv.fr MCP](https://github.com/datagouv/datagouv-mcp) | Official (data.gouv.fr), MIT; hosted read-only endpoint `https://mcp.data.gouv.fr/mcp` |

No official MCP server for Le Compte Asso, HelloAsso or Paheko as of Nov 2026; HelloAsso and Paheko expose REST APIs.

## Learning (books, courses, guides)
- [Associathèque](https://www.associatheque.fr/) — practical guides on governance, tax, employment (Crédit Mutuel; verify figures).
- [Guide pratique de la vie associative (associations.gouv.fr)](https://www.associations.gouv.fr/guide-pratique-vie-associative.html) — official handbook.
- [Le Mouvement associatif](https://lemouvementassociatif.org/) — sector representation, studies.

## Quick references and cheat sheets
- [Cerfa 11580 reçu au titre des dons](https://www.service-public.gouv.fr/associations/vosdroits/R17454) — official receipt model.
- [Rescrit fiscal intérêt général, F34246](https://www.service-public.gouv.fr/associations/vosdroits/F34246) — rescrit mécénat vs general rescrit, how to request it.

## Communities / where experts answer
- [Points d'appui à la vie associative (PAVA / Guid'Asso)](https://www.associations.gouv.fr/guid-asso.html) — free local support network.
- [France Bénévolat](https://www.francebenevolat.org/) — volunteering and volunteer management.
