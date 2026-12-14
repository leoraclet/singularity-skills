# Social Benefits (France): resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [mesdroitssociaux.gouv.fr](https://www.mesdroitssociaux.gouv.fr/accueil) — official all-benefits simulator and dashboard of your rights.
- [ameli.fr assuré](https://www.ameli.fr/assure) — reimbursements, carte Vitale, sick leave, ALD.
- [Remboursement d'une consultation, F1069](https://www.service-public.gouv.fr/particuliers/vosdroits/F1069) — base rates and participation forfaitaire.
- [Rupture conventionnelle et chômage (code.travail.gouv.fr)](https://code.travail.gouv.fr/actualite/rupture-conventionnelle-et-chomage-les-nouvelles-durees-dindemnisation-a-partir-du-1er-septembre-2026) — durations since 1 Sept 2026.
- [Complémentaire santé solidaire](https://www.complementaire-sante-solidaire.gouv.fr/) and [C2S, F10027](https://www.service-public.gouv.fr/particuliers/vosdroits/F10027).
- [caf.fr: estimer vos droits](https://www.caf.fr/allocataires/mes-services-en-ligne/estimer-vos-droits) — APL, prime d'activité, RSA, family benefits simulators.
- [Prime d'activité, F33402](https://www.service-public.gouv.fr/particuliers/vosdroits/F33402), [RSA, F19778](https://www.service-public.gouv.fr/particuliers/vosdroits/F19778), [allocations familiales, F13213](https://www.service-public.gouv.fr/particuliers/vosdroits/F13213).
- [Prestations versées à tort (indus), F2269](https://www.service-public.gouv.fr/particuliers/vosdroits/F2269) — recovery and remise.
- [ARE dossier N178 (service-public)](https://www.service-public.gouv.fr/particuliers/vosdroits/N178) and [2025 new rules, A17953](https://www.service-public.gouv.fr/particuliers/actualites/A17953).
- [France Travail](https://www.francetravail.fr/) and [Unédic](https://www.unedic.org/) — rules texts, simulators, rupture conventionnelle change of Sept 2026.
- [Suspension de la réforme des retraites, A18825](https://www.service-public.gouv.fr/particuliers/actualites/A18825) and [âge de départ, F14043](https://www.service-public.gouv.fr/particuliers/vosdroits/F14043).
- [AAH, F12242](https://www.service-public.gouv.fr/particuliers/vosdroits/F12242) and [Mon parcours handicap](https://www.monparcourshandicap.gouv.fr/) — MDPH, AAH, RQTH, PCH.

- [Unédic: ce qui change le 1er septembre 2026](https://www.unedic.org/actualites/assurance-chomage-ce-qui-change-le-1er-septembre-2026) — rupture conventionnelle caps (15 / 20.5 months), avenant n°2 and arrêté of 19 June 2026.
- [Revalorisation des prestations au 1er avril 2026 (solidarites.gouv.fr)](https://solidarites.gouv.fr/revalorisation-annuelle-des-prestations-sociales-au-1er-avril-2026) — RSA €651.69, AAH €1,041.59, prime d'activité €638.28.
## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| All-benefits eligibility | [mesdroitssociaux.gouv.fr](https://www.mesdroitssociaux.gouv.fr/accueil) | Free, official, FranceConnect |
| Career statement and retirement simulation | [info-retraite.fr](https://www.info-retraite.fr/) | Free, all schemes; single online retirement request |
| Benefit rules in code | [OpenFisca France](https://github.com/openfisca/openfisca-france) | AGPL-3.0; powers official simulators; check legislation date |
| In-person help with online files | [France Services](https://www.france-services.gouv.fr/) | Free local offices |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| French public open data (DVF property sales, tax and benefit datasets, Sirene) | [data.gouv.fr MCP](https://github.com/datagouv/datagouv-mcp) | Official (data.gouv.fr), MIT; public hosted endpoint `https://mcp.data.gouv.fr/mcp`, no auth, read-only; searches datasets and queries tabular files |

No MCP server as of Nov 2026 for CAF, ameli or France Travail personal accounts; never give an agent FranceConnect credentials.

## Learning (books, courses, guides)
- [L'Assurance retraite](https://www.lassuranceretraite.fr/portail-info/home.html) and [Agirc-Arrco](https://www.agirc-arrco.fr/) — how base and complementary pensions are computed.
- [Agefiph](https://www.agefiph.fr/) — job aids for workers with RQTH.

## Quick references and cheat sheets
- [Suspension table by birth year, A18825](https://www.service-public.gouv.fr/particuliers/actualites/A18825) — legal age and quarters from 1 Sept 2026.

## Communities / where experts answer
- [France Services](https://www.france-services.gouv.fr/) — advisors trained on CAF, CPAM, retraite, France Travail files.
- [CNSA](https://www.cnsa.fr/) — national body for autonomy; directory of MDPH by département.
