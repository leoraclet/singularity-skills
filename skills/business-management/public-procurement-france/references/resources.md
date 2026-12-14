# Public Procurement (France): resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [Code de la commande publique (Légifrance)](https://www.legifrance.gouv.fr/codes/texte_lc/LEGITEXT000037701019/) — the CCP, with annexes on thresholds.
- [DAJ, commande publique (economie.gouv.fr)](https://www.economie.gouv.fr/daj/commande-publique) — official guides, fiches techniques, CCAG, forms.
- [Formulaires DC1, DC2, DC4, ATTRI1](https://www.economie.gouv.fr/daj/formulaires-declaration-du-candidat) — candidate and award forms with notices.
- [Seuils et taux (collectivites-locales.gouv.fr)](https://www.collectivites-locales.gouv.fr/commande-publique/seuils-et-taux-applicables-aux-contrats-de-la-commande-publique) — thresholds in force.
- [Procédures de marchés publics, F32049](https://entreprendre.service-public.gouv.fr/vosdroits/F32049) — plain-language fiches for companies (candidature, offer, submission).
- [Chorus Pro](https://portail.chorus-pro.gouv.fr/) — mandatory invoicing to public buyers, DUME service.
- [TED (Tenders Electronic Daily)](https://ted.europa.eu/) — EU-level notices.
- [Directive 2014/24/EU (EUR-Lex)](https://eur-lex.europa.eu/eli/dir/2014/24/oj) — the EU source of formalized procedures.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| National tender notices and alerts | [BOAMP](https://www.boamp.fr/) | Free; alerts by CPV, region, keyword; open data API |
| State tenders | [PLACE](https://www.marches-publics.gouv.fr/) | Free; State and public bodies' profil acheteur |
| Past awards and prices | [DECP on data.gouv.fr](https://www.data.gouv.fr/fr/datasets/donnees-essentielles-de-la-commande-publique-fichiers-consolides/) | Free; données essentielles of awarded contracts |
| Supplier certificates in one place | [e-Attestations](https://www.e-attestations.com/) | Free for suppliers; buyers fetch your URSSAF and fiscal attestations |
| Check partners and subcontractors | [Annuaire des entreprises](https://annuaire-entreprises.data.gouv.fr/) | Free; SIREN, filings, leaders |
| Planning in the mémoire | [ProjectLibre](https://www.projectlibre.com/) | Open source; Gantt charts for the planning section |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| DECP, BOAMP open data, Sirene | [data.gouv.fr MCP](https://github.com/datagouv/datagouv-mcp) | Official (data.gouv.fr), MIT; hosted read-only endpoint `https://mcp.data.gouv.fr/mcp` |

No official MCP server for PLACE, profils acheteurs or Chorus Pro as of Nov 2026; Chorus Pro exposes APIs via PISTE.

## Learning (books, courses, guides)
- [Guide pratique PME (DAJ)](https://www.economie.gouv.fr/daj/guide-pme-commande-publique) — the official guide to answering tenders as an SME.
- [marche-public.fr](https://www.marche-public.fr/) — annotated CCP and case law summaries (private site; verify figures).
- [Médiateur des entreprises](https://www.economie.gouv.fr/mediateur-des-entreprises) — free mediation for disputes with public buyers.

## Quick references and cheat sheets
- [CCAG 2021 (DAJ)](https://www.economie.gouv.fr/daj/cahiers-clauses-administratives-generales-et-techniques) — the six general administrative clause books.
- [Intérêts moratoires (DAJ)](https://www.economie.gouv.fr/daj/delais-de-paiement-et-interets-moratoires) — payment deadlines and late-interest rules.

## Communities / where experts answer
- [CCI France, commande publique](https://www.cci.fr/) — local CCIs run tender workshops and alerts.
- [Achatpublic.info](https://www.achatpublic.info/) — buyer and supplier community news (paid parts).
