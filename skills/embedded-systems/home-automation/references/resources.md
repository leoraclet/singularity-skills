# Home automation: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [Home Assistant installation](https://www.home-assistant.io/installation/) — supported install types and hardware.
- [Automation YAML](https://www.home-assistant.io/docs/automation/yaml/) — triggers, conditions, actions, modes.
- [Templating](https://www.home-assistant.io/docs/configuration/templating/) — Jinja, defaults, availability.
- [Energy management](https://www.home-assistant.io/docs/energy/) — sensor requirements for the energy dashboard.
- [Backups](https://www.home-assistant.io/common-tasks/general/#backups) — automatic encrypted backups, restore.
- [Deprecation of Core and Supervised installs](https://www.home-assistant.io/blog/2025/05/22/deprecating-core-and-supervised-installation-methods-and-32-bit-systems/) — timeline and migration.
- [ESPHome documentation](https://esphome.io/) — components, `teleinfo`, security settings.
- [Zigbee2MQTT docs](https://www.zigbee2mqtt.io/) — supported adapters and devices, configuration.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Hub | [Home Assistant Core](https://github.com/home-assistant/core) | Apache-2.0 |
| Appliance OS | [HA Operating System](https://github.com/home-assistant/operating-system) | Apache-2.0 |
| DIY devices | [ESPHome](https://github.com/esphome/esphome) | MIT/GPL-3.0 parts; YAML firmware for ESP32/RP2040 |
| Zigbee via MQTT | [Zigbee2MQTT](https://github.com/Koenkk/zigbee2mqtt) | GPL-3.0 |
| Zigbee built in | [ZHA](https://github.com/zigpy/zha) | Apache-2.0; zigpy-based |
| Matter controller | [matter.js server](https://github.com/matter-js/matterjs-server) | Apache-2.0; behind the Matter Server add-on |
| Thread border router | [OpenThread Border Router](https://github.com/openthread/ot-br-posix) | BSD-3-Clause |
| Custom integrations | [HACS](https://github.com/hacs/integration) | MIT; unreviewed third-party code, vet each |
| Coordinator | [Home Assistant Connect ZBT-2](https://www.home-assistant.io/connect/zbt-2/) | Hardware (paid); Zigbee or Thread |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Control and query HA entities from an agent | [Model Context Protocol Server integration](https://www.home-assistant.io/integrations/mcp_server/) | Home Assistant core, Apache-2.0; exposes only entities you expose to Assist; use a dedicated non-admin user token |

## Learning (books, courses, guides)
- [Home Assistant getting started](https://www.home-assistant.io/getting-started/) — onboarding and concepts.
- [Blueprint exchange](https://community.home-assistant.io/c/blueprints-exchange/53) — reviewed patterns to read before writing your own.

## Quick references and cheat sheets
- [Zigbee2MQTT supported adapters](https://www.zigbee2mqtt.io/guide/adapters/) — coordinator firmware and status.
- [Zigbee device compatibility (Z2M)](https://www.zigbee2mqtt.io/supported-devices/) — check before buying.

## Communities / where experts answer
- [Home Assistant community forum](https://community.home-assistant.io/) — main support channel.
- [r/homeassistant](https://www.reddit.com/r/homeassistant/) — setups and troubleshooting.
- [ESPHome Discord](https://discord.gg/KhAMKrd) — device firmware help.
