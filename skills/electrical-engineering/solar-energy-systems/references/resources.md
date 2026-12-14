# Solar Energy Systems: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [PVGIS (EU JRC)](https://re.jrc.ec.europa.eu/pvg_tools/en/) — irradiance, monthly/hourly yield, horizon shading.
- [photovoltaique.info: arrêté tarifaire en vigueur](https://www.photovoltaique.info/fr/tarifs-dachat-et-autoconsommation/tarifs-dachat/arrete-tarifaire-en-vigueur/) — current S21 tariff and conditions (HESPUL, for ADEME).
- [photovoltaique.info: normes électriques](https://www.photovoltaique.info/fr/realiser-une-installation/regles-conception-mise-en-oeuvre/normes-electriques-applicables-aux-systemes-pv/) — NF C 15-100, UTE C 15-712 guides explained.
- [service-public: autoconsommation avec vente du surplus](https://www.service-public.gouv.fr/particuliers/vosdroits/F36490/1) — steps, contracts, tax, insurance.
- [service-public: autoconsommation totale](https://www.service-public.gouv.fr/particuliers/vosdroits/F36490/0) — CACSI path.
- [service-public: urbanisme pour panneaux solaires](https://www.service-public.gouv.fr/particuliers/vosdroits/F36798) — déclaration préalable.
- [Enedis: autoconsommer la totalité](https://www.enedis.fr/autoconsommer-la-totalite-de-lenergie-produite-par-vos-panneaux) — no-injection declaration and CACSI.
- [Arrêté du 1er juin 2026 modifiant l'arrêté du 6 octobre 2021 (S21), JORF n°0129 du 4 juin 2026](https://www.legifrance.gouv.fr/jorf/article_jo/JORFARTI000054190685) — official text (title and articles verified 2026-11-30; the tariff values sit in the annex, read via the CRE opinion below).
- [CRE délibération 2026-92 (29 April 2026), avis sur le projet S21](https://cre.fr/fileadmin/Documents/Deliberations/2026/290426_2026-92_Avis_S21.pdf) — regulator: surplus tariff 1.1 c€/kWh paid when spot price ≥ 0, support for self-consumption only, total sale removed for 0-9 and 9-100 kWc (verified 2026-11-30).
- BOFiP BOI-TVA-LIQ-30-20-97 version of 10 June 2026 (link below) read directly 2026-11-30: 5.5 % for ≤ 9 kWc in dwellings, the four cumulative module criteria, battery example taxed at 20 % for the whole job.
- [BOFiP BOI-TVA-LIQ-30-20-97](https://bofip.impots.gouv.fr/bofip/14817-PGP.html) — 5.5 % TVA conditions for ≤ 9 kWc.
- [Assemblée nationale QE 10336 (plug & play kits)](https://www.assemblee-nationale.fr/dyn/17/questions/QANR5L17QE10336) — ministerial answer of 26 May 2026.
- [Consuel](https://www.consuel.com/) — conformity attestation, NF C 15-100 2024 notes.

- [UTE C 15-712-1 (3rd ed., July 2013)](https://www.photovoltaique.info/fr/realiser-une-installation/regles-conception-mise-en-oeuvre/normes-electriques-applicables-aux-systemes-pv/guide-ute-c-15-712-1/) — French PV guide, free from AFNOR. String-protection rule verified 2026-11-30 in §8.1 (Figure 6) of a public copy of the 2010 edition: protection needed when Nc > Ncmax = 1 + I_RM/Isc_STC; 1.4 × Isc_STC ≤ In ≤ I_RM; string cable Iz ≥ 1.25 × Isc_STC. Confirm against the free 2013 text.
- IEC 62548-1:2023+AMD1:2025 (paid; [IEC webstore](https://webstore.iec.ch/en/publication/110893)) — PV array design, replaces IEC 62548:2016. Fuse window 1.5 × Isc_STC ≤ In ≤ 2.4 × Isc_STC (and ≤ I_MOD_MAX_OCPR) is taken from vendor paraphrases of IEC 62548 (Weidmüller and SIBA fuse fact sheets, Sterling & Wilson note); not verifiable from public sources, check clause on overcurrent protection in the standard.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| PV modelling in Python | [pvlib-python](https://github.com/pvlib/pvlib-python) | BSD-3; irradiance, temperature, string models |
| Detailed system simulation | [SAM](https://github.com/NatLabRockies/SAM) | BSD-3 (US national lab); free; hourly performance and finance |
| Pro simulation | [PVsyst](https://www.pvsyst.com/) | Paid; industry standard for bankable reports |
| Hoymiles micro-inverter local monitoring | [OpenDTU](https://github.com/tbnobody/OpenDTU) | GPL-2; ESP32 DTU replacement, MQTT |
| Home energy dashboard | [Home Assistant](https://www.home-assistant.io/docs/energy/) | Apache-2.0; Energy dashboard, local integrations |
| EV / heat-pump surplus charging | [evcc](https://github.com/evcc-io/evcc) | MIT; PV-surplus control |
| DIY sensors, Linky TIC, BMS bridges | [ESPHome](https://esphome.io/) | Open source; YAML firmware for ESP32 |
| Off-grid design and monitoring | [Victron toolkit and VRM](https://www.victronenergy.com/support-and-downloads/software) | Free; MPPT sizing calculator, Venus OS |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Read solar/battery/grid sensors, run automations | [Home Assistant MCP Server integration](https://www.home-assistant.io/integrations/mcp_server/) | Official (Home Assistant core), Apache-2.0; exposes only entities you mark as exposed to Assist; give it a dedicated user |

No mature MCP server for PVGIS or inverters; call the PVGIS API or pvlib from Python.

## Learning (books, courses, guides)
- [ADEME: guide kit photovoltaïque plug & play](https://librairie.ademe.fr/) — reference guide cited by the ministry (search "plug & play").
- [pvlib documentation and examples](https://pvlib-python.readthedocs.io/) — modelling worked examples.
- [PVEducation](https://www.pveducation.org/) — free textbook on cells, modules, temperature effects.

## Quick references and cheat sheets
- [PVGIS API docs](https://joint-research-centre.ec.europa.eu/photovoltaic-geographical-information-system-pvgis/getting-started-pvgis/api-non-interactive-service_en) — scripted yield queries.
- [Victron MPPT calculator](https://www.victronenergy.com/mppt-calculator) — string vs controller check.

## Communities / where experts answer
- [Forum photovoltaïque](https://forum-photovoltaique.fr/) — French installs, Enedis/EDF OA paperwork.
- [Home Assistant community: energy](https://community.home-assistant.io/) — integrations and dashboards.
- [DIY Solar Power Forum](https://diysolarforum.com/) — off-grid, LFP batteries, BMS.
