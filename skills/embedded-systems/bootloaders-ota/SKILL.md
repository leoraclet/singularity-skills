---
name: bootloaders-ota
description: MCU bootloader and firmware-update design - flash memory map and linker scripts, vector table relocation, A/B slots vs swap, MCUboot, image signing and anti-rollback, power-fail-safe and delta updates, OTA transport and fleet delivery (Memfault, Mender, RAUC, SWUpdate, hawkBit), U-Boot boot counting on Linux boards, recovery mode, and update testing. Use when writing or choosing a bootloader, partitioning flash for firmware updates, integrating MCUboot or a DFU path, adding OTA to an MCU or embedded Linux product, a device bricks or boot-loops after an update, or planning update rollout and rollback. Mots-clés FR — chargeur d'amorçage, bootloader, mise à jour du micrologiciel, mise à jour à distance OTA, partition flash, signature d'image, retour arrière, carte briquée, boucle de redémarrage, déploiement de flotte, firmware
license: MIT
---

# Bootloaders and OTA updates

Hard rules, in priority order:
1. **Never brick.** At every instant of an update (power cut, reset, corrupt download) there is
   a bootable, verified image or a recovery path that needs no physical access.
2. **Verify before you run.** Signature check on the device, with a public key the attacker
   can't replace (in the bootloader or OTP), before the new image ever executes.
3. **Commit only after self-test.** A new image boots as *tentative*; the app confirms it only
   after its health checks pass. No confirm by next reset = automatic revert.
4. **Keep the bootloader tiny and frozen.** Treat it as unupdatable ROM. If you must update it,
   use a two-stage design (immutable stage 0 + updatable stage 1).

## 1. Choose the scheme

| Constraint | Scheme | Notes |
|---|---|---|
| Internal flash ≥ 2x app + bootloader | **Dual slot, swap** (MCUboot swap-using-move/offset) | Revert possible; app linked for slot 0 only |
| XIP from external flash or no swap time budget | **Direct-XIP A/B** | Two builds (one per slot address) or position-independent code; boot newest valid |
| Flash ≈ 1x app + small staging | **Overwrite-only** + compressed/delta staging | No revert: compensate with a recovery image or serial DFU in the bootloader |
| Image larger than flash, RAM plentiful | **RAM-load** | Bootloader copies to RAM and verifies there |
| Linux SoC | **A/B rootfs** (RAUC, SWUpdate, Mender) + U-Boot boot count | See `embedded-linux` for the build side |

Default for a new Cortex-M product: **MCUboot, dual slot, swap-using-move** (or swap-using-offset
on releases that have it; check the MCUboot docs for your version), ECDSA-P256 or Ed25519
signatures, hardware-backed downgrade prevention if the SoC has it. MCUboot is native in Zephyr
and the nRF Connect SDK; ports exist for ESP-IDF, Mbed TLS-based bare-metal, NuttX, and ST/NXP
SDK packs. Writing your own bootloader is justified only for ROM-size limits under ~16 KB or
exotic transports, and then copy MCUboot's trailer/state-machine design.

## 2. Memory map and linking

1. Draw the map first: `bootloader | slot0 (primary) | slot1 (secondary) | scratch? | NVS/config
   | coredump`. Align every partition to the **erase sector**; on parts with mixed sector
   sizes (e.g. STM32F4: 16/64/128 KB), slots must have the same sector layout or swap fails.
2. Reserve the image header (MCUboot default 0x200; set `--header-size` to match
   `CONFIG_ROM_START_OFFSET` or the app's vector offset) and trailer space at slot end.
3. App linker script: `FLASH ORIGIN = slot0_start + header_size`, `LENGTH = slot_size -
   header - trailer`. A wrong LENGTH links fine and later overwrites the trailer.
4. Vector table: Cortex-M3/4/7/33 set `SCB->VTOR` to the app vector base (align to the table
   size rounded up to a power of 2, minimum 128 bytes; check the core TRM). Cortex-M0 has no
   VTOR: copy vectors to RAM at 0x2000_0000 and remap with SYSCFG. Cortex-M0+ VTOR is optional.
5. Bootloader → app jump: disable and clear all IRQs (NVIC ICER/ICPR), stop SysTick, deinit
   clocks/peripherals the app re-inits, clear caches/MPU you set, then load MSP from word 0 and
   branch to word 1 of the app vector table. Leftover pending interrupts are the #1 cause of
   "works under the debugger, hangs from cold boot".
6. Persisted data (calibration, keys, settings) lives outside slots and survives updates; give it
   a version field and a migration path, because a revert means old firmware reads new data.

## 3. Signing, encryption, anti-rollback

- Sign in CI with `imgtool sign --key ... --version X.Y.Z+B --header-size ... --slot-size ...
  --pad-header`; keep the private key in an HSM or KMS, never in the repo or on build agents
  as a file. Separate dev and production keys; dev-signed images must not boot on production.
- Verify: hash (SHA-256) + signature over header and image. Store the public key hash in
  OTP/eFuse when available, so swapping the bootloader key requires the eFuse too.
- Anti-rollback: a **security counter** in the signed TLV, compared to a monotonic counter in
  OTP/secure storage; bump it only for security fixes (bumping it every release burns fuses).
  Version-number-only downgrade checks (`MCUBOOT_DOWNGRADE_PREVENTION`) are weaker: no hardware
  monotonicity.
- Encrypt images (AES-CTR with ECIES/RSA-OAEP key wrap in MCUboot) only if firmware secrecy
  matters; encryption is not authentication and still needs the signature.
- Post-quantum: for devices in the field past ~2035, plan hash-based (LMS/XMSS) or ML-DSA boot
  signatures; check your bootloader's support. Full security design: `firmware-security`.

## 4. Power-fail safety

- Every state change is an idempotent step recorded in the trailer (magic, swap status,
  image-ok, copy-done). Resume, never restart, after a reset mid-swap.
- Flash writes: respect write granularity (8/16/32-byte ECC rows on STM32L4/H7/U5: one write per
  row), and the endurance budget: swap moves each sector ~2-3 times per update; at 10k cycles,
  plan the update count.
- Test with **random power cuts** (relay or programmable supply) at hundreds of points across
  download, swap, and first boot. Brown-out reset enabled, flash writes refused below the
  safe voltage, no erase/write on a low battery (`low-power-embedded`).

## 5. Delta and compressed updates

Deltas cut airtime 5-20x for small changes but need: the exact base image on the device
(verify its hash before patching), a known-good fallback if patching fails, and a full-image
path for devices that drift. Tools: detools / bsdiff-derived (heatshrink/LZ compression),
Mender delta (Linux, rootfs binary deltas), RAUC adaptive updates (block-hash index, HTTP
range), SWUpdate delta handler (zchunk). Sign the **result** image, not only the patch.

## 6. Transport and delivery

| Need | Use |
|---|---|
| MCU over BLE/UART/USB/UDP | MCUmgr SMP (Zephyr/NCS, `mcumgr`/`smpmgr` CLIs, mobile libs), USB DFU (`dfu-util`) |
| MCU fleet: OTA + crash/coredump + metrics | Memfault (paid SaaS, free tier; check current), Golioth (paid), AWS IoT Jobs, nRF Cloud |
| Linux A/B, self-hosted | RAUC + hawkBit (EPL-2.0 server), SWUpdate + hawkBit/suricatta |
| Linux fleet, managed or self-hosted | Mender (client Apache-2.0; open-source server, paid enterprise/hosted) |

Rollout rules: staged cohorts (1% → 10% → 100%), automatic halt on rising crash/rollback rate,
per-device update log with result codes, download resume (HTTP range), TLS with pinned CA,
and an update check that can't be triggered into a loop. Respect the EU Cyber Resilience Act
for connected products sold in the EU: security updates for the support period and a
vulnerability process (reporting obligations apply from Sep 2026, full obligations from Dec 2027;
verify current).

## 7. Linux boards (U-Boot basics)

- Boot counting: `bootcount` + `bootlimit` + `altbootcmd`; the update agent sets
  `upgrade_available=1`, the healthy system resets the count (`fw_setenv bootcount 0`).
  Redundant U-Boot env (two copies; `CONFIG_SYS_REDUNDAND_ENVIRONMENT`, check the name in your
  U-Boot release) so a cut during `saveenv` doesn't lose it.
- FIT images with signed configurations (`mkimage -k keys -r`), public key in U-Boot's control
  DTB; set `bootdelay` to `-2` or require a key to interrupt in production.
- Build, device tree, rootfs layout: `embedded-linux`.

## 8. Recovery mode

Provide at least one physical-access path that works with both slots dead: ROM bootloader
(STM32 system memory DFU/UART, ESP32 download mode, RP2040/RP2350 BOOTSEL, nRF via SWD), or a
button-held serial/USB DFU in the bootloader. Document it in the service manual; lock it with
signature checks, not obscurity.

## Traps

| Trap | Consequence / fix |
|---|---|
| App linked at slot start, not after header | Hard fault at first boot: link at slot + header size |
| Confirm image at the start of `main()` | Broken app never reverts: confirm after network/sensor self-test |
| Watchdog disabled during swap | A hang is permanent: keep the WDT on, feed it per sector |
| Slot sizes differ or sector maps differ | Swap refuses or corrupts: identical layouts |
| Same signing key for dev and prod | Any leaked dev build is a valid production image |
| Counter bumped every release | OTP exhausted after N releases |
| Settings schema changed, no downgrade path | Revert boots into corrupt config |
| Testing only the happy path | First field power cut bricks devices |

## Testing updates (in CI, on hardware)

Matrix: upgrade from every supported shipped version (not just N-1), downgrade refusal,
bad signature, truncated image, wrong-slot image, power cut at random offsets, failed self-test
→ revert, full flash, and OTA over a lossy link (`tc netem`, BLE interference). Automate on a
hardware-in-the-loop rig with a relay on power and a probe for recovery (`firmware-testing`).

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

The flash map is documented with sector-aligned partitions; an image signed in CI boots, an
unsigned or tampered one is refused; anti-rollback is enforced; a failed self-test reverts
automatically; a power-cut campaign of at least 100 random cuts across download and swap ends
with every device bootable; upgrade from every shipped version passes; a documented recovery
path works with both slots erased.
