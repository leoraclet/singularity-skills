---
name: firmware-security
description: Security engineering and assessment of embedded, IoT, and firmware-based devices — secure boot chains, signed updates, debug-port lockdown, key storage, hardware attack surface (UART, JTAG/SWD, SPI flash), radio and network interfaces, and device threat models. Use when designing security for an embedded/IoT product, assessing a device's firmware or hardware (authorized), reviewing an OTA update mechanism, or hardening MCU/embedded Linux devices. Mots-clés FR — sécurité du firmware, sécurité embarquée, objets connectés (IoT), démarrage sécurisé, mise à jour OTA signée, port de débogage, audit matériel, microcontrôleur, durcissement, stockage des clés, test d'intrusion matériel
license: MIT
---

# Firmware and Embedded Device Security

## Device threat surface (map it first)

Physical: debug ports (JTAG/SWD, UART consoles, test pads), external flash (SPI NOR/NAND, eMMC:
readable with a clip or by desoldering), boot mode pins, removable media, glitching
(voltage/clock/EM fault injection) and side channels if high-value. Logical: network services,
radios (BLE, Wi-Fi, Zigbee, LoRa, cellular), update channel, companion app/cloud APIs,
USB. Supply chain: manufacturing provisioning, factory test modes.

## Design requirements (defender checklist)

**Boot and code integrity**
- [ ] Hardware root of trust: immutable ROM verifies the first-stage bootloader with a key
      hash in OTP/eFuses; each stage verifies the next (bootloader → app/kernel → rootfs via
      dm-verity or signed images).
- [ ] Anti-rollback: monotonic version counters (eFuse/secure storage) so old vulnerable signed
      images can't be installed.
- [ ] Firmware resiliency per NIST SP 800-193: protect (authenticated updates), detect (verify
      before boot), recover (known-good image) for every mutable firmware store.
- [ ] Field life past 2030: plan PQ-capable boot signing (LMS/XMSS per SP 800-208, or ML-DSA);
      the ROM/first stage can't be changed later (see `crypto-review`).
- [ ] Private signing keys in an HSM/offline, never in the build server or repo; separate dev
      and production keys; documented revocation.

**Updates (OTA)**
- [ ] Images signed (Ed25519/ECDSA) and verified **on the device** before install, over the
      whole image + metadata (version, hardware ID); transport encryption is not a substitute.
- [ ] A/B slots or a recovery partition; automatic rollback on failed boot; power-loss safe.
- [ ] Update metadata prevents downgrade, freeze, and mix-and-match attacks (TUF/Uptane concepts
      for fleets).

**Debug and production lockdown**
- [ ] JTAG/SWD disabled or authenticated in production (STM32 RDP level, nRF APPROTECT, ESP32
      eFuse JTAG disable, i.MX/STM32MP secure JTAG). Understand that some RDP levels have known
      bypasses on certain parts; check the part's security advisories.
- [ ] UART consoles: no root shell, no bootloader interrupt (U-Boot `bootdelay=-2`/disabled
      autoboot keys, environment locked), no verbose secrets in logs.
- [ ] Factory/test modes removed or authenticated.

**Secrets and identity**
- [ ] Unique per-device credentials (keys/certs provisioned at manufacture); no shared default
      passwords or fleet-wide secret keys (one extraction breaks every device).
- [ ] Keys in secure storage: secure element (ATECC608, SE050), TPM, TrustZone/TEE, MCU key
      storage with read protection; flash encryption (ESP32, STM32 OTFDEC, i.MX) for data at
      rest bound to the device.
- [ ] Hardware RNG used properly (see `crypto-review`).

**Runtime**
- [ ] Memory safety in parsers of radio/network input (fuzz them: `fuzzing`); MPU/MMU
      enforcement (no-execute RAM, stack guards); least-privilege services on embedded
      Linux (no root daemons, seccomp, read-only rootfs).
- [ ] Network: TLS with certificate validation and proper time source; mutual auth to cloud;
      BLE: LE Secure Connections pairing, no Just Works for sensitive operations.
- [ ] Secure defaults; no unauthenticated local APIs (UPnP, debug HTTP endpoints, telnet).

## Assessment workflow (authorized devices only)

1. Recon: FCC ID database (internal photos, test reports), datasheets of main chips, open-
   source components and versions (SBOM), public advisories.
2. Hardware: identify test points (multimeter, logic analyzer: UART baud detection), try
   debug access, dump external flash (flashrom + SOIC clip, with the device unpowered or the
   SoC held in reset).
3. Firmware: extract and analyze (`reverse-engineering`): credentials, keys, certificates,
   outdated components (match versions to CVEs), unsafe binaries, update verification code.
4. Interfaces: network scan of services, radio analysis (BLE GATT enumeration, sniffers), app
   and cloud API review (authorization between users/devices).
5. Report with reproduction steps, affected versions, and mitigations; coordinate disclosure
   (`vulnerability-disclosure`).

## Standards and references

ETSI EN 303 645 (consumer IoT baseline), NIST IR 8259, IEC 62443 (industrial), OWASP IoT/ISVS,
PSA Certified. EU market (verify current): radio equipment that connects to the internet must meet
RED Delegated Regulation (EU) 2022/30 since 1 Aug 2025, presumption of conformity via EN
18031-1/-2/-3 (harmonised with restrictions); the Cyber Resilience Act requires manufacturers to
report actively exploited vulnerabilities and severe incidents via ENISA's Single Reporting
Platform since 11 Sep 2026 (early warning 24 h, notification 72 h, final report 14 days after a
fix for vulnerabilities / 1 month for incidents); its remaining obligations apply from 11 Dec 2027.

For bootloader memory maps, MCUboot integration and power-fail-safe OTA implementation, see `bootloaders-ota`.
ESP32 secure boot v2, flash encryption and eFuse workflows: see `esp32-development`.

For OT/ICS security per IEC 62443, see `industrial-automation-plc`; for vehicle cybersecurity (ISO/SAE 21434, UN R155/R156), see `automotive-electronics`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

Every checklist item is met or has a recorded, accepted risk; boot, update, and debug
lockdown were verified on a production-configured device; and applicable market
regulations (RED, CRA) are mapped to evidence.
