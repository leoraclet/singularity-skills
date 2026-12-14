# Drones and UAV: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [Regulation (EU) 2019/947](https://eur-lex.europa.eu/eli/reg_impl/2019/947/oj) — UAS operations: open, specific, certified categories.
- [Regulation (EU) 2019/945](https://eur-lex.europa.eu/eli/reg_del/2019/945/oj) — C0-C6 class products and remote ID.
- [EASA drones (UAS)](https://www.easa.europa.eu/en/domains/drones-air-mobility/operating-drone) — EU guidance, FAQs, AMC/GM.
- [DGAC: exploitation en catégorie ouverte](https://www.ecologie.gouv.fr/politiques-publiques/exploitation-drones-categorie-ouverte) — French open-category rules, 800 g signalement, training.
- [AlphaTango](https://www.ecologie.gouv.fr/politiques-publiques/alphatango) — operator and drone registration portal info.
- [Géoportail drone restrictions map](https://www.geoportail.gouv.fr/donnees/restrictions-uas-categorie-ouverte-et-aeromodelisme) — where you may fly, 0-120 m.
- [service-public: règles de pilotage](https://www.service-public.gouv.fr/particuliers/vosdroits/F34630) — "Drone de loisir": citizen summary by class, 800 g signalement, night ban.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| FPV flight controller firmware | [Betaflight](https://github.com/betaflight/betaflight) | GPL-3; web configurator at app.betaflight.com |
| GPS FPV quads and planes | [INAV](https://github.com/iNavFlight/inav) | GPL-3; navigation, RTH, missions |
| Autonomous vehicles | [ArduPilot](https://github.com/ArduPilot/ardupilot) | GPL-3; Copter, Plane, Rover, VTOL |
| Autonomous research stack | [PX4](https://github.com/PX4/PX4-Autopilot) | BSD-3; ROS 2 via uXRCE-DDS |
| Ground station (ArduPilot) | [Mission Planner](https://github.com/ArduPilot/MissionPlanner) | GPL-3; Windows |
| Ground station (PX4/ArduPilot) | [QGroundControl](https://github.com/mavlink/qgroundcontrol) | Apache-2.0/GPL; cross-platform |
| Control link | [ExpressLRS](https://github.com/ExpressLRS/ExpressLRS) | GPL-3; 2.4 GHz / 900 MHz |
| Radio firmware | [EdgeTX](https://github.com/EdgeTX/edgetx) | GPL-2; open transmitter OS |
| ESC firmware | [AM32](https://github.com/am32-firmware/AM32) / [Bluejay](https://github.com/bird-sanctuary/bluejay) | GPL-3; replace discontinued BLHeli_32 / BLHeli_S |
| Blackbox log review | [Blackbox Explorer](https://github.com/betaflight/blackbox-log-viewer) | GPL-3; spectrum and step response |
| Power system estimate | [eCalc](https://www.ecalc.ch/) | Paid (limited free); motor/prop/battery sizing |
| Open digital FPV | [OpenIPC](https://github.com/openipc/firmware) | MIT; low-cost digital video |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Send MAVLink commands to ArduPilot/PX4 | [MAVLinkMCP](https://github.com/ion-g-ion/MAVLinkMCP) | Small community project, MIT; can arm and fly a vehicle: use only against SITL or with props off |

For logs and parameters prefer pymavlink or MAVSDK scripts; no mature MCP server for Betaflight/INAV.

## Learning (books, courses, guides)
- [Oscar Liang](https://oscarliang.com/) — FPV build, ELRS, Betaflight and LiPo guides.
- [ArduPilot Copter docs: tuning process](https://ardupilot.org/copter/docs/tuning-process-instructions.html) — notch, autotune, first flights.
- [PX4 user guide](https://docs.px4.io/main/en/) — setup, tuning, Flight Review.
- [ExpressLRS docs](https://www.expresslrs.org/) — binding, regulatory domains, telemetry.

## Quick references and cheat sheets
- [Betaflight docs: tuning](https://betaflight.com/docs/wiki) — filters, sliders, failsafe.
- [ArduPilot FilterReview tool](https://firmware.ardupilot.org/Tools/WebTools/FilterReview/) — notch setup from logs.

## Verification sources (adversarial review 2026-11-30)
- [EUR-Lex: Implementing Regulation (EU) 2019/947](https://eur-lex.europa.eu/eli/reg_impl/2019/947/oj) — Art. 14: operator registration at MTOM of 250 g or more.
- [ecologie.gouv.fr: exploitation en catégorie ouverte](https://www.ecologie.gouv.fr/politiques-publiques/exploitation-drones-categorie-ouverte) — min age 14, 800 g signalement, night ban, sworn-declaration BAPD invalid since 1 Jan 2026.

## Communities / where experts answer
- [ArduPilot Discourse](https://discuss.ardupilot.org/) — autopilot tuning and log review.
- [r/Multicopter](https://www.reddit.com/r/Multicopter/) — builds and troubleshooting.
- [FFAM (Fédération française d'aéromodélisme)](https://www.ffam.asso.fr/) — French clubs, model-aircraft rules.
