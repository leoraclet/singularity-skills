# Contracts (French Law): resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [Légifrance](https://www.legifrance.gouv.fr/) — Code civil art. 1101+ (contract law), Code de commerce L441/L442 (CGV, déséquilibre significatif), Code de la consommation, CPI (copyright assignment).
- [entreprendre.service-public.gouv.fr](https://entreprendre.service-public.gouv.fr/) — CGV, commercial lease, payment terms, mise en demeure models for businesses.
- [service-public.gouv.fr](https://www.service-public.gouv.fr/) — consumer-side contract rules and model letters.
- [Commission des clauses abusives](https://www.clauses-abusives.fr/) — recommendations and case law on unfair consumer terms.
- [DGCCRF (economie.gouv.fr)](https://www.economie.gouv.fr/dgccrf) — commercial practice rules, B2B payment delay enforcement.
- [Judilibre (Cour de cassation)](https://www.courdecassation.fr/acces-rapide-judilibre) — free case law search on clauses (limitation of liability, clause pénale).
- [CNIL: sous-traitance, exemple de clauses](https://www.cnil.fr/fr/sous-traitance-exemple-de-clauses) — art. 28 GDPR clauses to attach as a DPA.
- [INPI](https://www.inpi.fr/) — IP basics, trademarks, Soleau envelope for proving prior creation.
- [EUR-Lex](https://eur-lex.europa.eu/) — eIDAS regulation (electronic signature).

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| E-signature (open source) | [Documenso](https://documenso.com/) | AGPL-3.0; self-host or cloud free tier |
| E-signature (open source) | [DocuSeal](https://www.docuseal.com/) | AGPL-3.0; self-host |
| E-signature (industry standard) | [DocuSign](https://www.docusign.com/) | (paid); qualified signature options |
| Registered letter for mise en demeure | [La Poste lettre recommandée en ligne](https://www.laposte.fr/lettre-recommandee-en-ligne), [AR24](https://www.ar24.fr/) | (paid per letter) |
| Check counterparty (SIREN, directors, procedures) | [Annuaire des entreprises](https://annuaire-entreprises.data.gouv.fr/) | Free official |
| Kbis and filings | [Infogreffe](https://www.infogreffe.fr/) | (paid per document) |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Counterparty data (Sirene, BODACC datasets and APIs) | [data.gouv.fr MCP](https://github.com/datagouv/datagouv-mcp) | Official (data.gouv.fr), MIT; public hosted endpoint `https://mcp.data.gouv.fr/mcp`, no auth, read-only; searches datasets and APIs, queries tabular files |

No mature Légifrance MCP server as of Nov 2026; for one SIREN the [Annuaire Entreprises API](https://recherche-entreprises.api.gouv.fr/docs/) is simpler. Legal text returned by any MCP server must still be checked against the official source (Légifrance, Judilibre) before it is cited.

## Learning (books, courses, guides)
- [Village de la Justice](https://www.village-justice.com/articles/) — practitioner articles on clauses and recent case law (free).
- [Dalloz](https://www.dalloz.fr/), [Lexis 360 Intelligence](https://www.lexis360intelligence.fr/) — (paid) doctrine and annotated codes; often via university or bar access.

## Communities / where experts answer
- [CNB, find an avocat](https://cnb.avocat.fr/) — avocat for review of high-stakes contracts.
- [Médiateur des entreprises](https://www.economie.gouv.fr/mediateur-des-entreprises) — free B2B mediation (payment, contract execution).
- [Conciliateurs de justice](https://www.conciliateurs.fr/) — free conciliation for small claims.
