---
name: home-automation
description: Local-first home automation with Home Assistant — choosing an install type (HA OS, Container) and hardware, integrations and HACS, ESPHome devices, Zigbee with ZHA or Zigbee2MQTT and the right coordinator, Matter and Thread border routers, automations, scripts and blueprints in YAML, dashboards, energy monitoring (including French Linky TIC), backups and restore, network isolation with an IoT VLAN and safe remote access, and safety rules for mains-switching devices. Use when setting up or migrating Home Assistant, adding Zigbee, Thread or Matter devices, writing or debugging an automation, building an ESPHome sensor or relay, configuring the energy dashboard, planning backups, or securing smart home devices on the network. Mots-clés FR — domotique, maison connectée, Home Assistant, ESPHome, Zigbee, passerelle Matter, scénarios d'automatisation, tableau de bord, suivi de consommation électrique, compteur Linky, sauvegarde, sécurité du réseau domestique, relais secteur
license: MIT
---

# Home automation (Home Assistant)

Custom ESP firmware beyond ESPHome: `esp32-development`. Pi hardware and power: `raspberry-pi-sbc`.
Radio and protocol theory, MQTT topics: `iot-connectivity`. Mains wiring: `electrical-safety`.
Network faults: `network-debugging`. Backup strategy: `backup-disaster-recovery`.

## Version check (do first)

Settings → About (or `ha core info`). Seen Nov 2026: Home Assistant 2026.11.x (monthly
releases, read the release notes' "backward-incompatible changes" before updating), ESPHome
2026.11.x, Zigbee2MQTT 2.x. Update monthly, a few days after the `.0`, after a backup.

## 1. Install type and hardware

| Install | Status | Use |
|---|---|---|
| **HA OS** | Recommended | Appliance with Supervisor, add-ons, one-click backups. On Green, Pi 5 + SSD, x86 mini PC, or a VM (Proxmox) |
| **HA Container** | Supported | Docker on your own server; no add-ons (run Mosquitto, Z2M, ESPHome as separate containers) |
| Core (venv), Supervised | Deprecated, unsupported since 2025.12 | Migrate: Core → Container, Supervised → HA OS |

- 32-bit systems are no longer supported. Pi 4/5 on SSD (not SD) or an x86 mini PC with 8 GB.
- VM: pass the radio via network coordinator (Ethernet/PoE Zigbee or Thread) instead of USB
  passthrough when possible; USB passthrough breaks on host updates.

## 2. Integrations

- Prefer local push over cloud polling (the integration page shows its IoT class). A cloud
  integration stops when the vendor's server or API changes.
- Configure via UI; YAML only where the integration requires it.
- HACS custom integrations run unreviewed code with full access: install only maintained,
  widely used ones; pin versions; expect breakage on HA updates.
- MQTT: Mosquitto add-on, a dedicated user per client; devices use MQTT discovery.

## 3. ESPHome devices

```yaml
esphome:
  name: garage-sensor
esp32:
  board: esp32-c6-devkitc-1
  framework:
    type: esp-idf          # be explicit; pin ESPHome version in the dashboard
wifi:
  ssid: !secret wifi_ssid
  password: !secret wifi_password
  ap: {}                   # fallback hotspot if Wi-Fi fails
captive_portal:
api:
  encryption:
    key: !secret garage_api_key
ota:
  - platform: esphome
    password: !secret ota_password
logger:
sensor:
  - platform: dht            # example: replace with your sensor
    pin: GPIO4
    temperature: { name: "Garage temperature" }
    humidity: { name: "Garage humidity" }
    update_interval: 60s
```

- Every device: API encryption key, OTA password, secrets in `secrets.yaml` (not in git).
  `web_server` off unless needed. Use `filters` (median, throttle, delta) to cut chatter.
- Respect strapping and flash pins (`esp32-development`); relays switched by an ESP need a
  driver transistor and flyback diode, or a ready-made relay board.
- Prefer certified commercial devices for mains (Shelly, Sonoff with ESPHome/Tasmota support
  documented) over self-built mains boards (section 9).

## 4. Zigbee

| Choice | Pick when |
|---|---|
| **ZHA** (built in) | Simpler setup, common devices, no MQTT broker |
| **Zigbee2MQTT** | Widest device support, fine control, MQTT already in use |

- Coordinator: Home Assistant Connect ZBT-2 (EFR32MG24), Sonoff Dongle Plus MG24 / Dongle-P
  (CC2652P), or a network coordinator (SLZB-06 family) for VMs and central placement. Check
  Z2M's supported adapter list and use the recommended firmware.
- One radio per protocol: a dedicated stick for Zigbee and another for Thread (multiprotocol
  on one stick is deprecated).
- Placement: USB extension cable (50 cm+), away from USB 3 ports, SSDs and Wi-Fi APs; these
  jam 2.4 GHz.
- Channel: pick 15, 20 or 25 (between Wi-Fi 1/6/11) at creation; changing later can force
  re-pairing. Mesh needs mains-powered routers spread across the house; bulbs switched off at the
  wall are bad routers.
- Back up the coordinator (network key, PAN ID): Z2M `coordinator_backup.json`, ZHA backups in
  HA backups. Migrating coordinators without it means re-pairing every device.

## 5. Matter and Thread

- Matter Server add-on (matter.js-based; the old python-matter-server repo is archived) +
  OpenThread Border Router add-on with a Thread-flashed ZBT-2, or reuse an Apple/Google/Amazon
  border router and share Thread credentials with HA (Thread 1.4 improves cross-vendor sharing).
- One Thread network per home: sync credentials into the HA Companion app before
  commissioning, or devices land on separate meshes.
- Matter needs IPv6 and mDNS on the same L2 segment as HA: HA must have an interface in the
  IoT VLAN; multicast filtering and IGMP snooping misconfigurations break it.
- Matter multi-admin: add the device to its vendor app only if needed, then share to HA.

## 6. Automations, scripts, blueprints

```yaml
- id: hall_light_motion
  alias: Hall light on motion (night)
  mode: restart               # choose: single | restart | queued | parallel
  triggers:
    - trigger: state
      entity_id: binary_sensor.hall_motion
      to: "on"
  conditions:
    - condition: state
      entity_id: sun.sun
      state: below_horizon
  actions:
    - action: light.turn_on
      target: { entity_id: light.hall }
    - wait_for_trigger:
        - trigger: state
          entity_id: binary_sensor.hall_motion
          to: "off"
          for: { minutes: 2 }
    - action: light.turn_off
      target: { entity_id: light.hall }
```

- Current syntax: plural `triggers:`/`conditions:`/`actions:`, `trigger: state` (not
  `platform:`), `action:` (not `service:`). Old forms still load but new docs use these.
- Always set `mode` and a stable `id`; target areas/labels or entity IDs, not device IDs (device
  IDs change when hardware is replaced).
- Guard against `unavailable`/`unknown` (`not_from`/`not_to` in state triggers); templates with
  defaults: `states('sensor.x') | float(0)`.
- Long waits (`delay`, `for:`) do not survive restarts: use `timer` helpers (with restore)
  or `input_datetime` + time trigger for anything beyond minutes.
- Debug with automation traces before editing; test with Developer tools → Actions.
- Repeated logic → blueprint; reusable action sequences → script with `fields`.
- Config in git (exclude `secrets.yaml`, `.storage/`); split with `packages:`; run the config
  check before restarting.
- Safety-critical functions (heating limits, frost protection, smoke alarms, water shutoff)
  must work without HA: keep the device's own thermostat/limit, and use HA only to adjust it.

## 7. Dashboards

Sections view, areas-first layout, one dashboard per use (wall tablet, phone, admin). Hide admin
entities from household users; non-admin users for family accounts.

## 8. Energy monitoring

- Energy dashboard needs sensors with `device_class: energy`, `state_class: total_increasing`
  (or `total`), unit kWh/Wh. A power (W) sensor needs an Integral (Riemann sum) helper, method
  `left` for loads that switch in steps.
- France: Linky TIC port read with an ESPHome `teleinfo` module or a Zigbee TIC module;
  historic mode 1200 baud, standard mode 9600 baud (7E1). Check which mode the meter is in
  (Enedis can switch it on request).
- Whole-house clamp meters (Shelly EM/Pro 3EM) mount in the consumer unit: electrician work.
- Solar/battery: integrate the inverter locally (Modbus TCP) where possible.

## 9. Mains-switching devices (safety)

- Work on fixed wiring (switch boxes, consumer unit, DIN modules) only with the circuit breaker
  off and absence of voltage verified with a proper tester; in France follow NF C 15-100 and use
  a qualified electrician for anything in the consumer unit. See `electrical-safety`.
- Use CE-marked devices from known brands, rated for the load with margin: resistive heaters
  near the relay limit, motors and LED drivers (inrush) need derating or a contactor.
- French electric heaters: control via **fil pilote** modules rather than switching the heater's
  mains supply.
- Self-built mains PCBs (ESP + relay + 230 V) in walls: no creepage/clearance review, no
  insurance cover. Prefer certified modules with ESPHome support.

## 10. Network isolation and remote access

- IoT VLAN/SSID: devices cannot reach the main LAN; HA reaches the IoT VLAN; block internet
  for devices that work locally (DHCP reservations, firewall per device group). Allow only the
  mDNS/multicast that Matter, HomeKit, Chromecast need (HA on that VLAN instead of reflectors).
- Disable UPnP on the router. Remote access via Home Assistant Cloud (Nabu Casa), Tailscale or
  WireGuard; never port-forward HA without a reverse proxy, TLS and MFA. Behind a proxy set
  `http: use_x_forwarded_for` and `trusted_proxies`.
- MFA for all admin users; keep long-lived access tokens few and named.

## 11. Backups

- Built-in backups: automatic daily, encrypted; **store the encryption key (emergency kit)
  outside HA**, or backups are useless. Keep copies off the box (NAS, cloud location).
- Include Zigbee coordinator backups, ESPHome configs and `secrets.yaml`.
- Test restore on a spare machine or VM at least once; restore is the only proof.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

- Supported install type (HA OS or Container) on SSD or VM; updates applied after a backup.
- Every automation has `id`, `mode`, handles `unavailable`, and survives an HA restart (tested).
- Zigbee/Thread radios on extension cables, one per protocol, coordinator backup stored.
- Encrypted backup restored successfully once; key stored outside HA.
- IoT devices on an isolated network; no port forwarding; MFA on admin accounts.
- Mains devices are certified and installed per NF C 15-100 (electrician for the consumer unit);
  safety limits work with HA down.
