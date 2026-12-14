# Vehicle Administration (France): resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [ANTS](https://ants.gouv.fr/) — carte grise, permis, points (Mon espace conducteur); [immatriculation portal](https://immatriculation.ants.gouv.fr/).
- [Vendre ou donner son véhicule, F1707](https://www.service-public.gouv.fr/particuliers/vosdroits/F1707) and [immatriculer un véhicule d'occasion, F1050](https://www.service-public.gouv.fr/particuliers/vosdroits/F1050).
- [Coût de la carte grise, F19211](https://www.service-public.gouv.fr/particuliers/vosdroits/F19211) and [véhicule modifié, F1478](https://www.service-public.gouv.fr/particuliers/vosdroits/F1478).
- [Contrôle technique voiture, F33354](https://www.service-public.gouv.fr/particuliers/vosdroits/F33354) and [catégorie L (motos), F37538](https://www.service-public.gouv.fr/particuliers/vosdroits/F37538).
- [Amende forfaitaire, F34207](https://www.service-public.gouv.fr/particuliers/vosdroits/F34207) and [contester une amende majorée, F2740](https://www.service-public.gouv.fr/particuliers/vosdroits/F2740).
- [Crit'Air, F10332](https://www.service-public.gouv.fr/particuliers/vosdroits/F10332) — sticker and ZFE rules.
- [Coup de pouce véhicules électriques, F34014](https://www.service-public.gouv.fr/particuliers/vosdroits/F34014).
- [Conseil constitutionnel, décision 2026-903 DC (21 May 2026)](https://www.conseil-constitutionnel.fr/decisions) — censure of the ZFE abolition (cavalier législatif).
- [Échange de permis hors UE, F1460](https://www.service-public.gouv.fr/particuliers/vosdroits/F1460).
- [Sécurité routière](https://www.securite-routiere.gouv.fr/) — points, offences, stages.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Vehicle history and non-gage | [Histovec](https://histovec.interieur.gouv.fr/) | Free, official; seller shares the report link |
| Fines: pay, contest, designate driver | [ANTAI](https://www.antai.gouv.fr/) | Free, official |
| Crit'Air sticker | [certificat-air.gouv.fr](https://www.certificat-air.gouv.fr/) | Only official site |
| Points balance | [Télépoints](https://www.telepoints.info/) via ANTS | Free, FranceConnect |
| Digital licence | [France Identité](https://www.france-identite.gouv.fr/) | Free official app |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| French public open data (vehicle registrations, charging points, ZFE perimeters datasets) | [data.gouv.fr MCP](https://github.com/datagouv/datagouv-mcp) | Official (data.gouv.fr), MIT; hosted endpoint `https://mcp.data.gouv.fr/mcp`, read-only |

No MCP server for ANTS or ANTAI personal accounts; never give an agent FranceConnect credentials.

## Learning (books, courses, guides)
- [Sécurité routière](https://www.securite-routiere.gouv.fr/) — guides on the point system and probationary licence.

## Quick references and cheat sheets
- Cession declared within 15 days; buyer registers within 1 month; change of address within 1 month.
- CT: car at 4 years then every 2; motorbike at 5 years then every 3. Fines: contest within 45 days.

## Communities / where experts answer
- [France Services](https://www.france-services.gouv.fr/) — help with ANTS online steps.
