---
name: embedded-linux
description: Embedded Linux system development — Yocto and Buildroot builds, cross-compilation, bootloaders (U-Boot), device tree, kernel drivers and modules, userspace hardware access, rootfs, and OTA updates. Use when building a Linux image for an SoC or SBC (i.MX, STM32MP, Raspberry Pi, BeagleBone, Rockchip), writing a device tree overlay or kernel driver, debugging boot, or accessing GPIO/I2C/SPI from Linux. Mots-clés FR — Linux embarqué, image Linux, compilation croisée, arborescence de périphériques, device tree, pilote noyau, système de fichiers racine, démarrage, carte de développement, accès GPIO, mise à jour OTA, Raspberry Pi
license: MIT
---

# Embedded Linux

## Boot chain (debug it in order)

ROM bootloader → SPL/TF-A → U-Boot → kernel + DTB (+ initramfs) → rootfs → init (systemd/
BusyBox). **Get a serial console first** (tools, timestamped logs, WSL2: `serial-terminals`): it's the only window into early boot. No output →
boot media/mode pins, ROM boot config, SPL DDR init; U-Boot runs but kernel silent →
`console=` bootarg, wrong DTB, earlycon (`earlycon=` or `earlyprintk`), load addresses
overlapping.

## Build systems

| | Buildroot | Yocto/OpenEmbedded |
|---|---|---|
| Learning curve | Low | High |
| Output | Single image | Images + package feeds, SDK |
| Best for | Small, fixed-function devices | Products with many variants, long maintenance, vendor BSP layers |

Yocto rules: your changes go in **your own layer** (`bitbake-layers create-layer`), via
`.bbappend` files, never edits to vendor/poky layers. Pin all layer revisions (repo manifest or
kas). `devtool modify/build/finish` for iterative recipe work; `bitbake -e <recipe> | grep ^VAR=`
to see final variable values; `-c cleansstate` when caching misleads you. Use
`IMAGE_INSTALL:append`, the new `:` override syntax (not `_append`) on current releases.

Yocto versions (verify on the releases page): current LTS is **6.0 Wrynose** (Apr 2026, to
Apr 2030; kernel 6.18 LTS); previous LTS 5.0 Scarthgap (to Apr 2028). Start new products on an LTS and
match the vendor BSP's supported release. From Wrynose on, set up builds with `bitbake-setup`
(layers from separate openembedded-core/bitbake repos, not the combined poky checkout); kas
still works. Wrynose migration traps: SPDX 2.2 removed (SPDX 3 only), `.wks` files must live in
`files/wic/`, `*_FEATURES_BACKFILL` replaced by `*_DEFAULTS`/`*_OPTED_OUT`, recipes using
pkg-config must `inherit pkgconfig`; read the migration guide before bumping.

Cross-compiling: use the generated SDK/toolchain (`source environment-setup-*`), and set
`--sysroot`; never link against host libraries. CMake toolchain files for apps.

## Device tree

- Describe hardware the kernel can't discover: buses, addresses, interrupts, GPIOs, clocks,
  regulators, pinctrl. The `compatible` string binds the driver; check the binding docs
  (`Documentation/devicetree/bindings/`, YAML schemas) for required properties.
- Overlays (`/dts-v1/; /plugin;`) for add-on hardware; apply in the bootloader (U-Boot
  `fdt apply` / FIT overlay configs, Raspberry Pi `dtoverlay=`) or at build time with
  `fdtoverlay`. Runtime loading via configfs is an out-of-tree patch (carried by the Raspberry
  Pi and some vendor kernels), not mainline: don't design a product around it.
- Verify what the kernel actually got: `/proc/device-tree` or `/sys/firmware/devicetree/base`
  (`dtc -I fs -O dts /sys/firmware/devicetree/base`). Validate with `make dtbs_check`.
- Pinmux conflicts silently leave a device unprobed: check `dmesg` for probe errors
  (`-EPROBE_DEFER` means a dependency like a regulator/clock isn't ready).

## Kernel drivers

- Prefer existing drivers and subsystems (IIO for sensors/ADCs, input, hwmon, regmap,
  GPIO/pinctrl, LED, PWM, spidev/i2c-dev for prototyping). Writing a new driver: platform/
  I2C/SPI driver model, `devm_*` managed resources, `regmap` for register access, proper
  error paths, no busy waits in atomic context, `of_match_table`.
- Out-of-tree modules: build against the exact kernel headers/config of the target
  (`make -C $KDIR M=$PWD`); version magic must match.
- Debug: `dmesg -w`, `dynamic_debug`, `ftrace`/`trace-cmd`, `/sys/kernel/debug/`, KGDB for hard cases.

## Userspace hardware access

GPIO: **libgpiod** (`gpioget`, `gpioset`, `gpiomon`) on the character device. The sysfs GPIO
interface is deprecated. libgpiod 2.x changed both the C API and the tools (lines by name,
`-c chip`; `gpioset` keeps holding the line until killed); check which major version the
target ships before copying examples. I2C: `i2cdetect -y 1`, `i2cget/i2cset`, `/dev/i2c-N` with
`I2C_RDWR`. SPI: `/dev/spidevX.Y`. Real-time needs: PREEMPT_RT (`CONFIG_PREEMPT_RT`, mainline
since 6.12 for x86, arm64, RISC-V; 32-bit Arm only from 7.1, so on 6.18 LTS and older it still
needs the out-of-tree RT patch),
`SCHED_FIFO` with `mlockall`, CPU isolation (`isolcpus`, `nohz_full`); measure worst-case
latency with `cyclictest` under load (`stress-ng`, network, storage) for hours, not minutes.
Drivers on RT: `spinlock_t` sleeps and all IRQs are threaded; use `raw_spinlock_t` only for
tiny non-preemptible sections, never allocate memory (even `GFP_ATOMIC`) with preemption or
IRQs disabled, and replace bare `preempt_disable()` per-CPU protection with `local_lock_t`.

## Production concerns

- **Updates**: A/B (dual rootfs) with automatic rollback (SWUpdate, RAUC, Mender); never
  update in place without a fallback. Bootloader counts boot attempts and rolls back.
- Read-only rootfs + separate writable data partition (overlayfs) to survive power loss;
  flash wear (eMMC/SD lifetime, logs to tmpfs or rate-limited).
- Security: secure boot chain (signed SPL/U-Boot/kernel/FIT), disable U-Boot console
  interruption in production, remove debug tools, unique per-device credentials (see
  `firmware-security`).
- Reproducibility and licensing: Yocto produces license manifests; ship GPL source obligations.

For A/B update design, U-Boot boot counting and rollout, see `bootloaders-ota`; for kernel driver code and upstreaming, see `linux-kernel-development`.
Raspberry Pi specifics (Raspberry Pi OS, config.txt, Pi 5 GPIO, NVMe boot, cameras): see `raspberry-pi-sbc`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

The image builds from pinned layer revisions on a clean machine; the serial console shows a
clean boot with no unexpected probe failures in `dmesg`; the live device tree
(`/sys/firmware/devicetree/base`) matches the hardware; an update was installed and a forced
failed boot rolled back; license manifest and SBOM are produced.
