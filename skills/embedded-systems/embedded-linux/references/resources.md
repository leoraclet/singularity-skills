# Embedded Linux: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [Yocto Project documentation](https://docs.yoctoproject.org/) — reference manual, BitBake variables, dev-manual (layers, `devtool`), release migration notes (override syntax).
- [BitBake User Manual](https://docs.yoctoproject.org/bitbake/) — recipe syntax, tasks, overrides.
- [OpenEmbedded Layer Index](https://layers.openembedded.org/) — find existing recipes and BSP layers before writing your own.
- [Buildroot manual](https://buildroot.org/docs.html) — configuration, packages, external trees (`BR2_EXTERNAL`).
- [U-Boot documentation](https://docs.u-boot.org/) — boot commands, FIT images, `fdt apply`, verified boot.
- [Linux kernel documentation](https://docs.kernel.org/) — driver model, `devm_*`, regmap, IIO, GPIO, ftrace, dynamic debug.
- [Devicetree Specification](https://www.devicetree.org/specifications/) — DT syntax and semantics; bindings live in the kernel tree under `Documentation/devicetree/bindings/`.
- [Trusted Firmware-A docs](https://trustedfirmware-a.readthedocs.io/) — Arm boot stages (BL1/BL2/BL31) on Cortex-A SoCs.
- [Yocto 6.0 (Wrynose) migration guide](https://docs.yoctoproject.org/migration-guides/migration-6.0.html) — removed/renamed variables and layout changes; read before every release bump.
- [bitbake-setup manual](https://docs.yoctoproject.org/bitbake/bitbake-user-manual/bitbake-user-manual-environment-setup.html) — the layer/build-directory setup tool introduced for Wrynose.
- [Yocto Project releases wiki](https://wiki.yoctoproject.org/wiki/Releases) — release dates, LTS status and EOL per codename.
- [Linux kernel releases (kernel.org)](https://www.kernel.org/category/releases.html) — longterm kernels and projected EOL; `arch/<arch>/Kconfig` `select ARCH_SUPPORTS_RT` shows which architectures can build PREEMPT_RT (32-bit Arm from 7.1).
- [Linux real-time (PREEMPT_RT) docs](https://docs.kernel.org/core-api/real-time/index.html) — theory, differences for driver code (sleeping spinlocks, threaded IRQs), hardware and config.
- [Linux GPIO userspace API](https://docs.kernel.org/userspace-api/gpio/index.html) — character-device v2 uAPI that libgpiod 2.x wraps; sysfs deprecation.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Reproducible Yocto setups | [kas](https://kas.readthedocs.io/) | MIT; pins layers and config in one YAML |
| Image build (simple) | [Buildroot](https://buildroot.org/) | GPL-2.0; fastest path for fixed-function devices |
| Userspace GPIO | [libgpiod](https://git.kernel.org/pub/scm/libs/libgpiod/libgpiod.git/) | LGPL-2.1; replaces deprecated sysfs GPIO |
| I2C tools | [i2c-tools](https://git.kernel.org/pub/scm/utils/i2c-tools/i2c-tools.git/) | GPL-2.0; `i2cdetect`, `i2cget`, `i2cset` |
| Tracing | [trace-cmd / KernelShark](https://www.trace-cmd.org/) | GPL; front end for ftrace |
| RT latency | [rt-tests (cyclictest)](https://wiki.linuxfoundation.org/realtime/documentation/howto/tools/rt-tests) | GPL; measure PREEMPT_RT latency |
| A/B OTA | [RAUC](https://rauc.io/), [SWUpdate](https://sbabic.github.io/swupdate/), [Mender](https://mender.io/) | RAUC LGPL-2.1, SWUpdate GPL-2.0, Mender Apache-2.0 client (hosted server has paid tiers) |
| SBOM/licensing | Yocto `create-spdx` / license manifests | Built in; GPL source obligations |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| UART / USB serial console | [serial-mcp](https://github.com/qarnet/serial-mcp) | Community, MIT, small community project; list/open ports, read/write; stdio |
| GDB session (attach, breakpoints, backtrace) | [gdb-mcp](https://github.com/Ipiano/gdb-mcp) | Community, MIT, small community project; drives GDB/MI; point it at `arm-none-eabi-gdb` + OpenOCD/gdbserver |

No mature MCP server as of Nov 2026 for Yocto/BitBake, kas or Buildroot; drive them via their CLIs and reach the target over SSH.

## Learning (books, courses, guides)
- [Bootlin training materials](https://bootlin.com/training/) — free slides and labs: embedded Linux, Yocto, Buildroot, kernel drivers, boot time.
- Mastering Embedded Linux Development, 4th ed. (Frank Vasquez, Chris Simmonds, Packt) — end-to-end toolchain, bootloader, kernel, rootfs, updates.
- Linux Device Drivers Development, 2nd ed. (John Madieu, Packt) — current driver model, regmap, IIO.
- [Linux Foundation Real-Time wiki](https://wiki.linuxfoundation.org/realtime/start) — PREEMPT_RT setup and tuning.
- [eLinux.org](https://elinux.org/) — board pages, boot-time and flash-wear notes (community wiki; verify age of pages).
- [Bootlin training materials](https://bootlin.com/docs/) — free slides and labs for embedded Linux, Yocto, Buildroot, kernel drivers (CC-BY-SA 3.0: link, don't copy).

## Quick references and cheat sheets
- [Bootlin Elixir cross-referencer](https://elixir.bootlin.com/) — browse kernel/U-Boot source by version to find drivers and bindings.
- [Yocto variable glossary](https://docs.yoctoproject.org/ref-manual/variables.html) — meaning and defaults of every variable.
- [Raspberry Pi config.txt / overlays docs](https://www.raspberrypi.com/documentation/computers/config_txt.html) — `dtoverlay=` usage.

## Communities / where experts answer
- [Yocto Project community](https://www.yoctoproject.org/community/) — mailing lists and chat; weekly technical calls.
- [Buildroot mailing list](https://buildroot.org/support.html) — maintainers answer directly.
- [Linux kernel mailing lists (lore)](https://lore.kernel.org/) — searchable archive; ask subsystem lists per MAINTAINERS.
- [r/embeddedlinux](https://www.reddit.com/r/embeddedlinux/) — practitioner questions.
