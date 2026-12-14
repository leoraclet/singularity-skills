# IoT connectivity: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [MQTT 5.0 specification (OASIS)](https://docs.oasis-open.org/mqtt/mqtt/v5.0/mqtt-v5.0.html) — normative protocol text.
- [RFC 7252 CoAP](https://www.rfc-editor.org/rfc/rfc7252) — plus [RFC 8613 OSCORE](https://www.rfc-editor.org/rfc/rfc8613) and [RFC 9146 DTLS Connection ID](https://www.rfc-editor.org/rfc/rfc9146).
- [LoRa Alliance resource hub](https://resources.lora-alliance.org/) — LoRaWAN specs and regional parameters (RP002).
- [ERC Recommendation 70-03 (ECO Documentation Database)](https://docdb.cept.org/document/845) — EU SRD bands, power, duty cycle.
- [ETSI EN 303 645](https://www.etsi.org/deliver/etsi_en/303600_303699/303645/) — consumer IoT security baseline (free download).
- [EU RED delegated regulation 2022/30](https://eur-lex.europa.eu/eli/reg_del/2022/30/oj) — cybersecurity essential requirements, amended by [2023/2444](https://eur-lex.europa.eu/eli/reg_del/2023/2444/oj).
- [Cyber Resilience Act (EU) 2024/2847](https://eur-lex.europa.eu/eli/reg/2024/2847/oj) — product security obligations and dates.
- [Matter specification (CSA)](https://csa-iot.org/developer-resource/specifications-download-request/) — Matter core spec download.
- [OMA LwM2M](https://www.openmobilealliance.org/specifications/lwm2m) — device management spec.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| MQTT broker | [Mosquitto](https://github.com/eclipse-mosquitto/mosquitto) | EPL-2.0/EDL-1.0; single-node default |
| Clustered broker | [EMQX](https://github.com/emqx/emqx) | BSL 1.1 since 5.9: single node free, clusters licensed |
| Broker (Java) | [HiveMQ CE](https://github.com/hivemq/hivemq-community-edition) | Apache-2.0 |
| Edge broker | [NanoMQ](https://github.com/nanomq/nanomq) | MIT; gateways and bridging |
| MQTT client GUI | [MQTT Explorer](https://github.com/thomasnordquist/MQTT-Explorer) | CC-BY-4.0; topic tree browser |
| LoRaWAN network server | [ChirpStack](https://github.com/chirpstack/chirpstack) | MIT; self-hosted LNS |
| LoRa airtime | [TTN airtime calculator](https://www.thethingsnetwork.org/airtime-calculator) | Free; per SF and payload |
| LwM2M server | [Eclipse Leshan](https://github.com/eclipse-leshan/leshan) | BSD-3-Clause/EPL-2.0 |
| OTA rollout server | [Eclipse hawkBit](https://github.com/eclipse-hawkbit/hawkbit) | EPL-2.0; campaigns, staged rollout |
| IoT platform | [ThingsBoard CE](https://github.com/thingsboard/thingsboard) | Apache-2.0; devices, dashboards, rules |
| Packet capture | `wireshark` skill | MQTT, CoAP, DTLS dissectors |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

No mature MQTT or IoT-platform MCP server as of Nov 2026 (the ones found are tiny, several unlicensed); use `mosquitto_pub`/`mosquitto_sub` or a client library via shell.

## Learning (books, courses, guides)
- [HiveMQ MQTT Essentials](https://www.hivemq.com/mqtt/) — clear series on MQTT 3/5 features.
- [The Things Network documentation](https://www.thethingsnetwork.org/docs/) — LoRaWAN concepts, duty cycle, ADR.
- [Thread primer (OpenThread)](https://openthread.io/guides/thread-primer) — mesh roles, border routers.
- [GSMA LTE-M and NB-IoT deployment map](https://www.gsma.com/iot/deployment-map) — networks by country.

## Quick references and cheat sheets
- [Mosquitto man pages](https://mosquitto.org/documentation/) — `mosquitto.conf`, ACL file patterns.
- [MQTT topic best practices (HiveMQ)](https://www.hivemq.com/blog/mqtt-essentials-part-5-mqtt-topics-best-practices/) — naming rules.

## Communities / where experts answer
- [The Things Network forum](https://www.thethingsnetwork.org/forum/) — LoRaWAN practitioners.
- [Eclipse Mosquitto GitHub issues](https://github.com/eclipse-mosquitto/mosquitto/issues) — broker bugs and questions; search first.
- [r/IOT](https://www.reddit.com/r/IOT/) — architecture questions.
