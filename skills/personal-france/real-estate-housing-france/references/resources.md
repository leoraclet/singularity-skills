# Housing: Renting, Buying, Owning (France): resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [ANIL / ADIL](https://www.anil.org/) — free legal, financial and tax housing advice; up-to-date analyses of every reform.
- [Rédaction du bail d'habitation, F920](https://www.service-public.gouv.fr/particuliers/vosdroits/F920) — bail type, annexes, mandatory mentions.
- [Révision du loyer, F1311](https://www.service-public.gouv.fr/particuliers/vosdroits/F1311) — IRL, rent control, frozen rents for F/G.
- [Logement décent, F2042](https://www.service-public.gouv.fr/particuliers/vosdroits/F2042) — DPE thresholds and rental bans calendar.
- [PTZ, F10871](https://www.service-public.gouv.fr/particuliers/vosdroits/F10871) — conditions, zones, ceilings in force.
- [Déclaration préalable, F17578](https://www.service-public.gouv.fr/particuliers/vosdroits/F17578) and [permis de construire, F1986](https://www.service-public.gouv.fr/particuliers/vosdroits/F1986).
- [notaires.fr](https://www.notaires.fr/fr) — buying steps, fee simulator, copropriété, PTZ guide.
- [France Rénov'](https://france-renov.gouv.fr/) — MaPrimeRénov' conditions, advisors, RGE contractor directory, simulator.
- [Encadrement des loyers, F1314](https://www.service-public.gouv.fr/particuliers/vosdroits/F1314) — communes concerned and the 2026 two-year extension status.
- [Légifrance](https://www.legifrance.gouv.fr/) — loi du 6 juillet 1989, loi du 10 juillet 1965 (copropriété), Code de l'urbanisme (bot-blocked to scripts).

- [Sénat: loi pour retrouver la confiance et l'équilibre dans les rapports locatifs](https://www.senat.fr/travaux-parlementaires/textes-legislatifs/la-loi-en-clair/proposition-de-loi-pour-retrouver-la-confiance-et-lequilibre-dans-les-rapports-locatifs.html) — loi n° 2026-1072 du 21 novembre 2026: two-year extension of encadrement des loyers.
## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Real property sale prices | [DVF (app.dvf.etalab.gouv.fr)](https://app.dvf.etalab.gouv.fr/), [explore.data.gouv.fr immobilier](https://explore.data.gouv.fr/fr/immobilier) | Free, official open data (Licence Ouverte); price the offer |
| Natural and industrial risks at an address | [Géorisques](https://www.georisques.gouv.fr/) | Free, official; feeds the ERP diagnostic |
| Parcel boundaries | [cadastre.gouv.fr](https://www.cadastre.gouv.fr/) | Free; not proof of boundaries (bornage by géomètre) |
| Check a DPE / get a new-coefficient attestation | [Observatoire DPE-Audit (ADEME)](https://observatoire-dpe-audit.ademe.fr/) | Free, official (bot-blocked to scripts) |
| Free rent guarantee | [Visale](https://www.visale.fr/) | Free (Action Logement) (bot-blocked to scripts) |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| French public open data (DVF property sales, tax and benefit datasets, Sirene) | [data.gouv.fr MCP](https://github.com/datagouv/datagouv-mcp) | Official (data.gouv.fr), MIT; public hosted endpoint `https://mcp.data.gouv.fr/mcp`, no auth, read-only; searches datasets and queries tabular files |

No MCP server as of Nov 2026 for notaire, syndic or planning-permission portals.

## Learning (books, courses, guides)
- [ANIL: acheter, faire construire](https://www.anil.org/votre-projet/vous-achetez-vous-construisez/) — step guides with financing simulations.
- [notaires.fr guides](https://www.notaires.fr/fr) — plain-language guides on avant-contrats, copropriété, diagnostics.

## Quick references and cheat sheets
- [Logement décent, F2042](https://www.service-public.gouv.fr/particuliers/vosdroits/F2042) — DPE ban dates in one table.
- [Déclaration préalable, F17578](https://www.service-public.gouv.fr/particuliers/vosdroits/F17578) — surface thresholds.

## Communities / where experts answer
- [Your ADIL (find via anil.org)](https://www.anil.org/) — free consultations by phone or in person.
- [Conciliateurs de justice](https://www.conciliateurs.fr/) — free settlement of landlord-tenant and neighbor disputes.
