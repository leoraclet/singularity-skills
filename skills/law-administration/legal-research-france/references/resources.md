# Legal Research (France): resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [service-public.gouv.fr](https://www.service-public.gouv.fr/) — practical answers citing texts (formerly service-public.fr); business side at [entreprendre.service-public.gouv.fr](https://entreprendre.service-public.gouv.fr/).
- [Légifrance](https://www.legifrance.gouv.fr/) — codes, lois, décrets, JO, conventions collectives, CE and Cass. case law; always check "version en vigueur".
- [Judilibre (Cour de cassation)](https://www.courdecassation.fr/acces-rapide-judilibre) — open judicial case law, including courts of appeal.
- [Conseil d'État](https://www.conseil-etat.fr/) — administrative case law (ArianeWeb), opinions, studies.
- [Conseil constitutionnel](https://www.conseil-constitutionnel.fr/) — decisions including QPC.
- [EUR-Lex](https://eur-lex.europa.eu/) — EU treaties, regulations, directives, consolidated versions.
- [CURIA](https://curia.europa.eu/) — CJEU case law.
- [Code du travail numérique](https://code.travail.gouv.fr/) — labor law in plain language with conventions collectives.
- [BOFiP-Impôts](https://bofip.impots.gouv.fr/) — tax doctrine opposable to the administration.
- [DGCCRF (economie.gouv.fr)](https://www.economie.gouv.fr/dgccrf) and [INC](https://www.inc-conso.fr/) — consumer law.
- [vie-publique.fr](https://www.vie-publique.fr/) — context of reforms and bills in progress.
- [justice.fr](https://www.justice.fr/) — procedures, forms, court directory, aide juridictionnelle simulator.
- [Assemblée nationale, dossiers législatifs](https://www.assemblee-nationale.fr/dyn/17/dossiers) — whether a bill is adopted, pending, or promulgated.
- [EP Legislative Observatory](https://oeil.europarl.europa.eu/) — stage of pending EU legislation.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Légifrance and Judilibre APIs | [PISTE](https://piste.gouv.fr/) | Free with registration; official API gateway |
| Case law search engine | [Doctrine](https://www.doctrine.fr/) | (paid); broad case law coverage |
| Doctrine and annotated codes | [Dalloz](https://www.dalloz.fr/), [Lexis 360 Intelligence](https://www.lexis360intelligence.fr/), [Lexbase](https://www.lexbase.fr/) | (paid); professional standard, often via university/bar access |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| DILA bulk datasets (LEGI, JORF, CASS, JADE) and their APIs | [data.gouv.fr MCP](https://github.com/datagouv/datagouv-mcp) | Official (data.gouv.fr), MIT; public hosted endpoint `https://mcp.data.gouv.fr/mcp`, no auth, read-only; searches datasets and APIs, queries tabular files |

No mature MCP server as of Nov 2026 for Légifrance or Judilibre: community servers are stale or have under 70 stars. Call the official APIs through [PISTE](https://piste.gouv.fr/). Legal text returned by any MCP server must still be checked against the official source (Légifrance, Judilibre) before it is cited.

## Learning (books, courses, guides)
- [Village de la Justice](https://www.village-justice.com/articles/) — free practitioner articles on recent decisions.

## Communities / where experts answer
- [Point-justice](https://www.justice.gouv.fr/point-justice) — free legal information; phone 3039.
- [avocat.fr](https://www.avocat.fr/) / [CNB](https://cnb.avocat.fr/) — find an avocat; many bars offer free consultations.
- [notaires.fr](https://www.notaires.fr/fr) — property, family, inheritance; find a notaire.
- [Défenseur des droits](https://www.defenseurdesdroits.fr/) — discrimination, public services, children's rights.
- [Conciliateurs de justice](https://www.conciliateurs.fr/) — free amicable resolution.
- [ADIL / ANIL](https://www.anil.org/) — housing law.
