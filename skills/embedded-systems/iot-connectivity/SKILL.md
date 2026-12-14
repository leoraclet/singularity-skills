---
name: iot-connectivity
description: Connecting IoT devices end to end — choosing a link (BLE, Wi-Fi, Thread/Matter, Zigbee, LoRaWAN, NB-IoT, LTE-M) from power, range, data rate and cost, provisioning, MQTT 5 broker and topic design, CoAP and LwM2M, fleet OTA, cloud vs self-hosted platforms, device security (mutual TLS, ETSI EN 303 645, EU RED, Cyber Resilience Act), and EU 868 MHz duty-cycle limits. Use when designing a connected product or sensor network, picking a radio or protocol, designing MQTT topics, planning provisioning or OTA for a fleet, estimating battery life or airtime, or checking IoT security and EU radio rules. Mots-clés FR — objets connectés, Internet des objets, IoT, réseau de capteurs, LoRaWAN, Bluetooth basse consommation, courtier MQTT, appairage, mise à jour à distance OTA, autonomie de batterie, cybersécurité, directive RED, cycle d'utilisation 868 MHz
license: MIT
---

# IoT connectivity

Radio hardware and link budgets: `rf-design`. Sleep budgets: `low-power-embedded`. Device-side
security (secure boot, debug lock): `firmware-security`; system threats: `threat-modeling`.
ESP32 specifics: `esp32-development`. Consumer smart home: `home-automation`. Personal data
from devices: `gdpr-compliance`.

## 1. Choose the link (decide from the hard constraints first)

| Link | Range (typical) | Data rate | Device power | Infra / cost | Fits |
|---|---|---|---|---|---|
| BLE 5 | 10-50 m indoor; Coded PHY to a few hundred m LoS | 125 kbps-2 Mbps | µA avg, coin cell years | Phone or gateway needed | Wearables, phone-configured devices, beacons |
| Wi-Fi 4/6 | 30-50 m indoor | Mbps | 100-350 mA TX; mA avg even with power save (Wi-Fi 6 TWT helps) | Existing AP, free | Mains-powered, cameras, high data |
| Thread (802.15.4) | 10-30 m per hop, mesh | 250 kbps | µA (sleepy end devices) | Border router; IPv6 native | Matter devices, battery sensors in buildings |
| Zigbee 3.0 | 10-30 m per hop, mesh | 250 kbps | µA | Coordinator; not IP | Existing smart-home ecosystems, cheap sensors |
| LoRaWAN EU868 | 2-5 km urban, 10-15+ km rural LoS | 0.3-11 kbps; payload 51-222 B | µA sleep, years on AA | Gateway or public network (TTN, operators) | Few small messages per hour, wide areas |
| NB-IoT | Cellular, deep indoor (+20 dB vs LTE) | tens of kbps | PSM: µA sleep; attach costs mAh | SIM, operator coverage, roaming gaps | Static meters, deep basements |
| LTE-M | Cellular | ~1 Mbps, mobility, handover | PSM/eDRX | SIM; wider EU roaming than NB-IoT | Trackers, FOTA over the air |
| LTE Cat-1 bis | Cellular | ~10 Mbps | Higher than LTE-M | SIM; LTE everywhere | 2G/3G replacement, gateways |

Rules:
- Need years on a battery and a few messages per hour → LoRaWAN, NB-IoT/LTE-M, Thread, or BLE. Wi-Fi only with
  long deep sleep and accepting connection cost (~1-3 s at 100+ mA per wake).
- No local infrastructure and outdoor/wide area → LoRaWAN or LTE-M/NB-IoT. Check operator coverage
  maps per site and roaming agreements per country; plan for 2G/3G shutdowns (French operators
  are retiring both: verify per-operator dates).
- Consumer smart home → Matter over Thread (battery) or Wi-Fi (mains), see `home-automation`.
- Sigfox-type single-vendor networks: accept only with an exit plan (operator changes have happened).
- Always prototype the real site: walls, metal cabinets and water (people, tanks) kill 2.4 GHz.

## 2. EU 868 MHz regulatory limits (SRD, ERC Rec 70-03 / EN 300 220)

| Sub-band | Max power | Duty cycle |
|---|---|---|
| 868.0-868.6 MHz (LoRaWAN default channels) | 25 mW ERP | 1% |
| 868.7-869.2 MHz | 25 mW ERP | 0.1% |
| 869.4-869.65 MHz (LoRaWAN RX2) | 500 mW ERP | 10% |
| 869.7-870.0 MHz | 5 mW (no DC) or 25 mW (1%) | see note |

- 1% = 36 s of airtime per hour per sub-band, per device. An SF12 frame of ~50 bytes takes about
  2.5-3 s, so roughly a dozen per hour at best; SF7 is ~100 ms. Compute airtime with a calculator,
  never guess. Duty cycle can be replaced by LBT + AFA only per the standard's conditions.
- The Things Network fair use adds: 30 s uplink airtime per device per day, 10 downlinks per day.
- Verify the current tables (ERC Rec 70-03 Annex 1, ANFR/ARCEP for France) before a product:
  band plans get revised. Radio transmitting equipment needs CE marking under RED
  (`emc-compliance`); modifying antenna or power of a certified module voids its certification.
- LoRaWAN practice: OTAA join (not ABP), ADR on for static nodes, confirmed uplinks rarely
  (each one costs gateway downlink duty cycle), unique DevEUI/AppKey per device.

## 3. Provisioning and commissioning

- **Per-device identity is mandatory**: unique key pair or certificate (or at least unique
  secret) injected at manufacturing, stored in eFuse/secure element/encrypted NVS. Never one
  shared key for the fleet, never default passwords (EN 303 645 and RED require this).
- Wi-Fi onboarding: BLE provisioning (Espressif `network_provisioning`, Improv Wi-Fi) beats
  SoftAP captive portals (phones drop the AP); always proof-of-possession or QR-code secret.
- Matter: QR code / manual pairing code, commissioning over BLE, device attestation certificate
  (DAC) from a CSA-approved PAA chain for certified products; multi-admin lets several
  ecosystems control one device. Matter version seen: 1.5.x (verify current at csa-iot.org).
- Cellular: test SIM lifecycle (activation, suspension) and APN config in the factory flow.
- Factory flow: generate credentials in a controlled station, register the device in the backend
  (claiming), print the label/QR, then lock debug ports.

## 4. MQTT 5 design

**Broker choice**

| Broker | License | Use |
|---|---|---|
| Mosquitto | EPL-2.0/EDL-1.0 | Single node, up to roughly 100k connections, simplest; default for self-hosting |
| EMQX | BSL 1.1 since 5.9 (single node free, cluster needs a license; check current terms) | Clustering, rule engine, large fleets |
| HiveMQ CE | Apache-2.0 | Java shops; enterprise edition (paid) for cluster |
| NanoMQ | MIT | Edge gateways, bridging to cloud |
| Managed (AWS IoT Core, Azure Event Grid MQTT, HiveMQ Cloud) | Paid | No ops team; accept lock-in of identity/rules |

**Topic and session rules**
- Shape: `{tenant}/{site}/{device-id}/{kind}/{name}`, kinds such as `telemetry`, `state`, `cmd`,
  `evt`, `status`. No leading `/`, no spaces, no PII or secrets in topics. Device IDs opaque.
- ACL per client: a device may publish and subscribe only under its own `device-id` subtree
  (Mosquitto ACL patterns with `%u`/`%c`). Wildcards only for backend subscribers.
- Liveness: Last Will on `.../status` = `offline` (retained) plus a retained `online` birth
  message on connect. Retain current state, never telemetry streams or commands.
- QoS 1 by default with idempotent consumers (duplicates happen); QoS 0 for high-rate
  disposable telemetry; QoS 2 rarely worth its cost.
- MQTT 5 features to use: session expiry (not clean-session hacks), message expiry for commands
  that go stale, shared subscriptions `$share/group/topic` to scale backend workers,
  request/response (response topic + correlation data) for commands, user properties for
  schema version, reason codes in logs, maximum packet size.
- Keepalive below the carrier/NAT idle timeout (cellular NATs can drop idle TCP within minutes).
  On NB-IoT with PSM, a permanent TCP session wastes energy: use CoAP/LwM2M or MQTT-SN, or
  connect-publish-disconnect.
- Payload: JSON with a schema version for small fleets; CBOR or Protobuf on constrained links;
  Sparkplug B for industrial SCADA integration. Timestamps in UTC from a synced clock.

## 5. CoAP and LwM2M

CoAP (RFC 7252) over UDP: Observe (RFC 7641) for subscriptions, block-wise transfer (RFC 7959)
for firmware, security with DTLS 1.2/1.3 (use Connection ID, RFC 9146, to survive NAT
rebinding) or OSCORE (RFC 8613). LwM2M (OMA) adds standard objects for device management,
firmware update and connectivity monitoring: good for NB-IoT/LTE-M fleets (server: Eclipse
Leshan; clients in Zephyr and vendor SDKs).

## 6. Device management and fleet OTA

- Every device reports: firmware version, uptime, reset reason, RSSI/SNR, battery, last error.
- OTA: signed images, A/B slots with automatic rollback, anti-rollback counter, resumable
  download (block-wise/HTTP range), power and battery checks before installing.
- Rollout: canary group (1%) → 10% → 100%, gated on crash and reconnect metrics; a kill switch;
  never update all devices at the same hour (thundering herd on servers and cellular cells).
- Tools: Linux devices `embedded-linux` (Mender, RAUC, SWUpdate); MCU fleets: Eclipse hawkBit
  (self-hosted), LwM2M firmware object, vendor platforms (AWS IoT Jobs, ESP RainMaker), Memfault
  or Golioth (paid) for crash analytics and OTA.

## 7. Cloud platform vs self-hosted

- Self-hosted reference stack: Mosquitto or EMQX → Telegraf/Node-RED → TimescaleDB or InfluxDB →
  Grafana; ThingsBoard CE (Apache-2.0) as an all-in-one. You own ops, backups and patching.
- Cloud (AWS IoT Core, Azure IoT Hub): device registry, X.509 fleet provisioning, rules, scale.
  Cost grows per message and per connection-minute: model it at 10x the pilot fleet.
- Platforms shut down (Google Cloud IoT Core ended 2023): keep device protocols standard
  (MQTT/LwM2M), keep root CA and device identities under your control, and make the endpoint
  reconfigurable by OTA.

## 8. Security baseline and regulation (EU)

- TLS 1.2+ (prefer 1.3) with mutual TLS (per-device certs) or PSK per device; validate server
  certs against a pinned CA, not a pinned leaf; devices need valid time (SNTP) before TLS.
- Store keys in a secure element (ATECC608, SE050, OPTIGA Trust M) or MCU key storage; disable
  debug ports in production; signed updates; no open ports on the device.
- **ETSI EN 303 645** (consumer IoT baseline, V3.1.3 current as seen): no universal default passwords,
  vulnerability disclosure policy, security updates for a stated period, secure storage and
  communication, minimal attack surface, resilience, telemetry and data deletion.
- **RED delegated regulation (EU) 2022/30**: cybersecurity essential requirements for
  internet-connected radio equipment apply since 1 Aug 2025; harmonised standards EN 18031-1/-2/-3
  (cited with restrictions: some options need a notified body). Check the current OJ citation.
- **Cyber Resilience Act (EU) 2024/2847**: vulnerability and incident reporting obligations from
  11 Sep 2026, full application 11 Dec 2027 (verify current). Plan SBOM, support period and
  vulnerability handling now (`vulnerability-disclosure`). UK market: PSTI regime.
- This is engineering guidance, not legal advice: confirm conformity routes with a notified body
  or compliance consultant before placing a product on the market.

Bridging MQTT into a backend broker (Kafka, NATS, RabbitMQ) and consumer design: see `message-queues-streaming`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

- Link choice justified against range, power budget (battery life computed), data volume,
  infrastructure and per-device cost; site test done on the real premises.
- For 868 MHz: airtime per message computed and duty cycle plus network fair use respected.
- Topic tree, ACLs, LWT/birth messages, QoS and payload schema written down and enforced by broker
  config; a device cannot read or write another device's topics (tested).
- Each device has unique credentials; OTA has signed images, rollback, and a staged rollout plan.
- EN 303 645 / EN 18031 checklist and CRA obligations reviewed for products sold in the EU.
