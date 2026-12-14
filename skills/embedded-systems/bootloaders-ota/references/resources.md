# Bootloaders and OTA: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [MCUboot documentation](https://docs.mcuboot.com/) — design (swap modes, trailer, direct-XIP, RAM-load), imgtool, encrypted images, release notes.
- [MCUboot design document](https://docs.mcuboot.com/design.html) — image trailer, swap state machine, downgrade prevention; read before writing any bootloader.
- [Zephyr MCUmgr / SMP](https://docs.zephyrproject.org/latest/services/device_mgmt/mcumgr.html) — image upload, test/confirm over BLE, UART, UDP.
- [Arm Cortex-M VTOR and exception model](https://developer.arm.com/documentation/dui0553/latest/) — Cortex-M4 Generic User Guide; vector table offset alignment.
- [U-Boot documentation](https://docs.u-boot.org/) — boot count, environment, FIT signature verification.
- [RAUC documentation](https://rauc.readthedocs.io/) — slots, bundles, adaptive updates, U-Boot/GRUB/barebox integration.
- [SWUpdate documentation](https://sbabic.github.io/swupdate/) — handlers, suricatta (hawkBit), delta updates.
- [Mender documentation](https://docs.mender.io/) — client, server, delta updates, board integration.
- [Eclipse hawkBit](https://eclipse.dev/hawkbit/) — self-hosted rollout server, DDI/DMF APIs, staged rollouts.
- [EU Cyber Resilience Act](https://eur-lex.europa.eu/eli/reg/2024/2847/oj) — security update obligations for connected products (verify application dates).
- [NIST SP 800-193 Platform Firmware Resiliency](https://csrc.nist.gov/pubs/sp/800/193/final) — protect, detect, recover model.
- [IETF SUIT (RFC 9019 architecture)](https://www.rfc-editor.org/rfc/rfc9019) — standard firmware update manifest model for constrained devices.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Secure bootloader | [MCUboot](https://github.com/mcu-tools/mcuboot) | Apache-2.0; de facto standard for Cortex-M, Zephyr, NCS |
| Image signing | imgtool (in MCUboot repo, `pip install imgtool`) | Apache-2.0; sign, encrypt, keygen |
| MCU image upload | [smpmgr](https://github.com/intercreate/smpmgr), mcumgr CLI | Apache-2.0; SMP over serial/BLE/UDP |
| USB DFU | [dfu-util](https://dfu-util.sourceforge.net/) | GPL-2.0; DFU 1.1 and ST DfuSe |
| Linux A/B | [RAUC](https://github.com/rauc/rauc), [SWUpdate](https://github.com/sbabic/swupdate) | LGPL-2.1, GPL-2.0 |
| Linux fleet OTA | [Mender](https://github.com/mendersoftware/mender) | Apache-2.0 client; paid hosted/enterprise tiers |
| Rollout server | [hawkBit](https://github.com/eclipse-hawkbit/hawkbit) | EPL-2.0; self-hosted |
| MCU fleet OTA + crash analytics | [Memfault](https://memfault.com/) (paid, free tier) | SDK on GitHub; coredumps, metrics, OTA cohorts |
| Bootloader for Linux | [U-Boot](https://github.com/u-boot/u-boot) | GPL-2.0; boot count, FIT signing |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Flash slots, read trailer memory, halt/reset via probe | [embedded-debugger-mcp](https://github.com/adancurusul/embedded-debugger-mcp) | Community, MIT; probe-rs or OpenOCD; writes to real hardware |
| Serial DFU console / boot logs | [serial-mcp](https://github.com/qarnet/serial-mcp) | Community, MIT, small project; stdio |

No mature MCP server as of Nov 2026 for MCUboot/imgtool, Mender, RAUC or hawkBit; use their CLIs and REST APIs.

## Learning (books, courses, guides)
- [Memfault Interrupt blog: device firmware update series](https://interrupt.memfault.com/blog/device-firmware-update-cookbook) — DFU architecture, bootloader jump, MCUboot integration.
- [Interrupt: How to write a bootloader from scratch](https://interrupt.memfault.com/blog/how-to-write-a-bootloader-from-scratch) — linker scripts, VTOR, the jump.
- [Bootlin embedded Linux training](https://bootlin.com/training/embedded-linux/) — U-Boot, boot flow (CC-BY-SA: link, don't copy).
- [Nordic DevAcademy](https://academy.nordicsemi.com/) — free nRF Connect SDK courses including DFU/FOTA with MCUboot.

## Quick references and cheat sheets
- [MCUboot imgtool reference](https://docs.mcuboot.com/imgtool.html) — sign/keygen flags.
- [U-Boot boot count](https://docs.u-boot.org/en/latest/api/bootcount.html) — `bootlimit`, `altbootcmd` behavior.

## Communities / where experts answer
- [MCUboot discussions / issues](https://github.com/mcu-tools/mcuboot/discussions) — maintainers answer.
- [Zephyr Discord and forums](https://www.zephyrproject.org/community/) — MCUboot/MCUmgr questions.
- [Mender Hub](https://hub.mender.io/) — board integrations and OTA questions.
- [RAUC Matrix / GitHub discussions](https://github.com/rauc/rauc/discussions) — A/B design questions.
