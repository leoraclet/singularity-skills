---
name: esp32-development
description: ESP32 family development with ESP-IDF and Arduino-ESP32 — choosing a chip (ESP32 classic, S3, C3, C5, C6, H2, P4), idf.py workflow, menuconfig and sdkconfig.defaults, components and the Component Registry, partition tables, NVS, OTA with rollback, secure boot v2 and flash encryption, sleep and power management, Wi-Fi/BLE/Thread coexistence, PSRAM, panics and core dumps, USB-Serial-JTAG debugging, and brownout and strapping-pin traps. Use when starting or reviewing an ESP32 project, picking an Espressif chip or module, writing a partition table, adding OTA or secure boot, a board boot-loops or prints Guru Meditation or brownout errors, migrating to ESP-IDF 6, or deciding between Arduino and ESP-IDF. Mots-clés FR — carte ESP32, développement ESP32, micrologiciel, firmware, table de partitions, mise à jour OTA, démarrage sécurisé, chiffrement de la flash, mode veille profonde, redémarrage en boucle, carte de développement, Wi-Fi Bluetooth, débogage
license: MIT
---

# ESP32 development

Generic firmware rules: `embedded-c-firmware`, `rtos-concurrency` (FreeRTOS). Probe and boot
basics: `mcu-bringup-debug`. Sleep budgets: `low-power-embedded`. Build system wrapper:
`platformio`. Device security design: `firmware-security`. This skill is the Espressif layer.

## Version check (do first)

`idf.py --version`, `esptool version`, and the `idf_component.yml` lock file. Seen Nov 2026
(check current on GitHub releases and the ESP-IDF support-period page):

| Item | Latest seen | Notes |
|---|---|---|
| ESP-IDF | v6.1.1 (Nov 2026) | v5.5.x and v5.4.x still get bugfix releases; new projects start on 6.x |
| Arduino-ESP32 | 4.0.0 (Nov 2026, built on IDF 6.1) | 3.3.x (IDF 5.5) is the conservative choice while libraries catch up |
| esptool | v5.x | Commands are hyphenated (`esptool write-flash`, `espefuse burn-efuse`); old `esptool.py write_flash` names are deprecated aliases |

Install with the ESP-IDF Installation Manager (EIM, CLI or GUI) or the VS Code ESP-IDF
extension. One IDF version per project, pinned in docs and CI (`espressif/idf` Docker image tag).

## IDF 6 migration traps (from 5.x)

- Legacy drivers removed: `driver/adc.h`, `timer.h`, `rmt.h`, `i2s.h`, `pcnt.h`, `mcpwm.h`,
  `dac.h`, `sigmadelta.h`. Use `esp_adc/adc_oneshot.h`, `gptimer.h`, `rmt_tx.h`/`rmt_rx.h`,
  `i2s_std.h`, `pulse_cnt.h`, `mcpwm_prelude.h`, `dac_oneshot.h`, `sdm.h`. Legacy I2C
  (`driver/i2c.h`) is end-of-life, removed in 7.0: move to `i2c_master.h` now.
- Mbed TLS 4 with PSA Crypto as the main API: most `mbedtls_*` crypto calls are gone; weak
  TLS 1.2 suites (static RSA, FFDHE) and curves under 250 bits dropped, which breaks old servers.
  PSA key storage sits in NVS, so `nvs_flash_init()` must run first. Expect 3-6% more flash.
- PicolibC replaces Newlib by default; core dump ELF+SHA256 only; FreeRTOS functions moved to
  flash (`CONFIG_FREERTOS_IN_IRAM` if an ISR path needs them); `EXT_RAM_ATTR` removed
  (`EXT_RAM_BSS_ATTR`). Read the per-area migration guide before bumping.

## Chip selection

| Need | Pick | Why / limits |
|---|---|---|
| Bluetooth Classic (A2DP audio, SPP) | ESP32 (classic) | Only family member with BR/EDR; dual Xtensa 240 MHz, Wi-Fi 4, BLE 4.2 |
| Camera, display, ML, USB device, lots of RAM | ESP32-S3 | Dual LX7 240 MHz, vector ops, up to 8 MB octal PSRAM in module, USB OTG + USB-Serial-JTAG, Wi-Fi 4 + BLE 5 |
| Cheap Wi-Fi + BLE node | ESP32-C3 (or C2 for lowest cost, small RAM) | Single RISC-V 160 MHz, USB-Serial-JTAG on C3 |
| Matter over Wi-Fi or Thread, Zigbee, Wi-Fi 6 | ESP32-C6 | Wi-Fi 6 2.4 GHz, BLE 5, 802.15.4, LP core for sleep tasks |
| 5 GHz Wi-Fi (crowded 2.4 GHz) | ESP32-C5 | Dual-band Wi-Fi 6, BLE 5, 802.15.4 |
| Battery Thread/Zigbee end device, Thread RCP | ESP32-H2 | BLE 5 + 802.15.4, no Wi-Fi |
| HMI, MIPI camera/display, H.264, USB HS, Ethernet | ESP32-P4 | Dual RISC-V up to 400 MHz, no radio: pair with a C6/C5 via ESP-Hosted |

Use certified modules (WROOM/WROVER/MINI), not bare chips, unless you budget RF design and
radio testing (`rf-design`, `emc-compliance`). Check the module's flash/PSRAM suffix
(e.g. `N16R8` = 16 MB flash, 8 MB PSRAM) and the chip revision (`esptool chip-id`).

## Project workflow

```bash
idf.py create-project app && cd app
idf.py set-target esp32s3            # wipes sdkconfig: set target before configuring
idf.py menuconfig                    # then: idf.py save-defconfig -> sdkconfig.defaults
idf.py add-dependency "espressif/led_strip^3"   # writes main/idf_component.yml
idf.py build && idf.py -p /dev/ttyACM0 flash monitor
idf.py size-components               # who eats flash/IRAM
```

- Commit `sdkconfig.defaults` (plus `sdkconfig.defaults.<target>`) and
  `dependencies.lock`; treat `sdkconfig` as generated. Reproducible = same IDF tag + lock file.
- Components: project code in `components/<name>/` with its own `CMakeLists.txt`
  (`idf_component_register(SRCS ... REQUIRES ...)`); declare `REQUIRES`/`PRIV_REQUIRES` explicitly.
- Keep the ELF of every shipped build: monitor and core-dump decoding need the exact match.

## Partition table and NVS

- Custom `partitions.csv` (`CONFIG_PARTITION_TABLE_CUSTOM`). For OTA: `nvs`, `otadata`,
  `phy_init`, `ota_0`, `ota_1` (equal size, 64 KB aligned), optional `coredump` (64 KB+) and
  `nvs_keys` (with NVS encryption). Leave 25-30% free in each app slot for future releases;
  the layout cannot change after field deployment without a risky repartition.
- NVS: keys ≤ 15 chars; store small config, not logs (wear). On `ESP_ERR_NVS_NO_FREE_PAGES` or
  `ESP_ERR_NVS_NEW_VERSION_FOUND`, erase-and-reinit only if losing stored config is acceptable.
- Factory data (per-device credentials, serials) goes in a separate NVS partition generated with
  `nvs_partition_gen` and flashed in production, not compiled in.

## OTA

1. `esp_https_ota` over TLS with the server CA bundle; image signed (secure boot) or at least
   validated by the bootloader.
2. Enable `CONFIG_BOOTLOADER_APP_ROLLBACK_ENABLE`; the new app self-tests (network up, cloud
   reachable) then calls `esp_ota_mark_app_valid_cancel_rollback()`, else reboot rolls back.
3. Anti-rollback (`secure_version` in eFuse) once security fixes must not be downgraded.
4. Staged rollout and fleet strategy: `iot-connectivity`.

## Secure boot v2 and flash encryption (irreversible eFuses)

- Practice on a sacrificial board. Burned eFuses cannot be undone; a lost signing key means no
  more OTA for the fleet. Keep keys offline/HSM, backed up, never in the repo.
- Signing: `idf.py secure-generate-signing-key` (RSA-3072 or ECDSA P-256/P-384; P-192 is
  deprecated). Enable in menuconfig, `idf.py bootloader` then flash once by hand.
- Flash encryption: **Development** mode while iterating (reflash with `idf.py encrypted-flash`),
  **Release** mode for products (disables plaintext UART download). Pair with NVS encryption.
- Production: use the documented host-side workflow (keys generated and eFuses burned by the
  factory script, not on first boot), disable JTAG and ROM download where possible, and check
  with `idf.py efuse-summary`.

## Power

| Mode | Typical chip current | Notes |
|---|---|---|
| Active + Wi-Fi TX | 200-350 mA, peaks ~500 mA | Size the regulator for peaks |
| Modem sleep (STA, DTIM) | ~15-30 mA avg | Default in station mode |
| Auto light sleep | ~1-3 mA avg with Wi-Fi associated | `CONFIG_PM_ENABLE` + `CONFIG_FREERTOS_USE_TICKLESS_IDLE` + `esp_pm_configure()` |
| Deep sleep | ~5-15 µA chip only | Dev boards draw mA (LDO, USB-UART, LED): measure your own board |

Deep sleep is a reset: state survives only in `RTC_DATA_ATTR` variables; wake by timer, RTC/LP
GPIO only (check which pins), touch, or ULP/LP core. Use `esp_sleep_get_wakeup_causes()` (IDF 6).

## Radio coexistence

- One 2.4 GHz radio is time-shared: Wi-Fi + BLE together cut throughput and add latency;
  keep coexistence enabled and prefer NimBLE (much less RAM than Bluedroid) when BLE-only.
- Wi-Fi + Thread on one C6/C5 is fine for end devices; a Thread border router should be
  two chips (Wi-Fi SoC + H2/C6 as RCP, see `esp-thread-br`).
- Matter: `esp-matter` SDK; Zigbee: `esp-zigbee-sdk`; both need their own partition layouts.

## PSRAM

- Enable `CONFIG_SPIRAM` with the right mode (quad vs octal); a wrong mode boot-loops with
  PSRAM ID errors. Octal PSRAM on S3 takes GPIO35-37.
- Large `malloc` goes to PSRAM above `CONFIG_SPIRAM_MALLOC_ALWAYSINTERNAL`; DMA buffers, ISR
  data and stacks of tasks that run with cache disabled must be internal
  (`heap_caps_malloc(n, MALLOC_CAP_DMA | MALLOC_CAP_INTERNAL)`). PSRAM is ~5-10x slower than SRAM.

## Crashes, core dumps, monitor

- `idf.py monitor` decodes backtraces (needs matching ELF); `CONFIG_ESP_COREDUMP_ENABLE_TO_FLASH`
  + `coredump` partition, then `idf.py coredump-info` / `coredump-debug` after a field crash.
  Upload the core dump on next boot for fleet crash analytics.
- Read the panic reason first: see [references/panic-decoder.md](references/panic-decoder.md)
  when a Guru Meditation, watchdog, or reset reason needs interpreting.

## Debugging

S3, C3, C5, C6, H2, P4 have a built-in USB-Serial-JTAG: `idf.py openocd` then `idf.py gdb`
(or the VS Code extension), no probe needed. Classic ESP32 and S2 need an external probe
(ESP-Prog) on the JTAG pins, which are also strapping/GPIO pins. The USB-JTAG port vanishes in
deep sleep or if firmware reuses the USB pins: keep a UART fallback during bring-up.

## Hardware traps

| Symptom | Cause / fix |
|---|---|
| `Brownout detector was triggered`, reset loop on Wi-Fi start | Supply sags at TX peaks: ≥500 mA regulator with low dropout (an AMS1117 from a Li-ion cell is too close), 10-22 µF + 100 nF at the module, short thick USB cable. Do not disable the BOD to "fix" it |
| Boots only with USB unplugged / random download mode | Strapping pin pulled by external circuit at reset (classic: GPIO0, 2, 5, 12, 15; S3: GPIO0, 3, 45, 46; C3: GPIO2, 8, 9): move the load or add the right pull; check the datasheet strapping table |
| Classic ESP32 boot fails with 3.3 V flash | GPIO12 high at reset selects 1.8 V flash: keep it low or burn the flash-voltage eFuse (`espefuse set-flash-voltage 3.3V`) |
| Random crashes when using GPIO6-11 (classic) or 26-32 (S3) | Those pins drive the module's flash/PSRAM: never use them |
| No auto-reset into bootloader on a custom board | EN needs RC (10 kΩ pull-up + 1 µF) and the DTR/RTS transistor pair, or a BOOT button |
| ADC readings wrong while Wi-Fi runs (classic) | ADC2 is unusable with Wi-Fi: use ADC1 pins; calibrate with `adc_cali` |

## Arduino-ESP32 vs ESP-IDF (decision rule)

- Arduino (`arduino-development`, `platformio` with the pioarduino platform): prototypes,
  library-driven projects, one-person hobby builds.
- ESP-IDF: products, secure boot/flash encryption, custom partitions, tuned power, Matter/Thread.
- Hybrid: Arduino as an IDF component (`idf.py add-dependency "espressif/arduino-esp32"`) to
  keep Arduino libraries while gaining Kconfig and IDF APIs. Match Arduino core and IDF versions.
- Home automation devices without custom firmware: ESPHome (`home-automation`).

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

- IDF version and `dependencies.lock` pinned; `sdkconfig.defaults` committed; clean build in CI.
- Partition table has OTA slots with headroom; rollback tested by flashing a deliberately
  failing image and watching it revert.
- Supply tested at Wi-Fi TX peak with no brownout; strapping pins verified at reset.
- For products: secure boot and release-mode flash encryption verified on a test unit with
  `idf.py efuse-summary`, signing key backed up offline, core dump path tested.
