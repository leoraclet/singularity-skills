---
name: linux-kernel-development
description: Linux kernel development - configuring and building kernels, in-tree vs out-of-tree modules, the device driver model (platform, I2C, SPI, GPIO, IIO, input, regmap, devm), device tree bindings and dt-schema, DMA and memory allocation, locking and context rules, debugging (printk, dynamic debug, ftrace, kgdb, KASAN, lockdep), Rust in the kernel, coding style and checkpatch, submitting patches upstream with b4 and git send-email, and LTS kernel choice. Use when writing or porting a kernel driver or module, a driver fails to probe, writing a DT binding YAML, debugging a kernel oops, hang or memory corruption, preparing a patch series for a mailing list, or choosing a kernel version for a product. Mots-clés FR — noyau Linux, développement de pilote, module noyau, compilation du noyau, arborescence de périphériques, plantage du noyau, kernel panic, soumission de correctif, liste de diffusion, débogage noyau, pilote qui ne se charge pas
license: MIT
---

# Linux kernel development

Board images, Yocto/Buildroot, U-Boot and userspace hardware access: `embedded-linux`. Host
crash triage on servers: `linux-troubleshooting`. This skill is the kernel code itself.

## 1. Pick the kernel

- Products: a **longterm (LTS)** kernel. At Nov 2026, kernel.org lists 6.18 (EOL Dec 2028),
  6.12 (Dec 2028), 6.6 and 6.1 (Dec 2027), 5.15 and 5.10 (Dec 2026): verify on
  kernel.org/category/releases.html; one new LTS is picked per year, usually the last release of
  the year. Need longer: CIP SLTS (10 years, verify which versions) or a vendor/distro kernel.
- Vendor BSP kernels lag and carry thousands of patches: prefer mainline support for your SoC;
  check `MAINTAINERS` and `arch/*/boot/dts/` for the board before choosing silicon.
- Upstream work: develop against the subsystem maintainer's tree (`-next` branch listed in
  `MAINTAINERS` under `T:`), not Linus's latest tag.

## 2. Build and iterate

```sh
make ARCH=arm64 CROSS_COMPILE=aarch64-linux-gnu- defconfig   # or <board>_defconfig
scripts/config -e CONFIG_MY_DRIVER -m CONFIG_IIO               # scriptable config edits
make ARCH=arm64 CROSS_COMPILE=aarch64-linux-gnu- -j$(nproc) Image modules dtbs
make LLVM=1 ...                                                # clang build; required for Rust
```

- Save configs with `make savedefconfig`, not a full `.config`. `make olddefconfig` after
  bumping versions. Debug kernels: enable `CONFIG_DEBUG_INFO_DWARF5`, `CONFIG_KASAN`,
  `CONFIG_PROVE_LOCKING`, `CONFIG_DEBUG_ATOMIC_SLEEP`, `CONFIG_DYNAMIC_DEBUG`, `CONFIG_KFENCE`
  (KFENCE is cheap enough for production).
- Fast loop: QEMU (`virtme-ng`: `vng -b` builds, `vng` boots the tree in seconds) for non-hardware
  logic; real board over TFTP/NFS root for drivers.
- `make W=1` and `make C=1` (sparse) on the files you touch; fix all new warnings.

## 3. Out-of-tree vs in-tree

Out-of-tree (`obj-m := foo.o`, `make -C $KDIR M=$PWD modules`) is for prototyping or
vendor-only hardware. It breaks on every kernel API change, taints the kernel, and needs
rebuilds per kernel (DKMS or Yocto recipe). The internal API has **no stability guarantee**:
plan to upstream, or budget porting effort for each kernel bump. Never use `EXPORT_SYMBOL_GPL`
symbols from a non-GPL module.

## 4. Driver model rules

- Bind via the subsystem: `platform_driver` (MMIO SoC blocks), `i2c_driver`, `spi_driver`,
  matched by `of_match_table` (DT `compatible`) plus `i2c_device_id`/ACPI tables where needed.
  `module_platform_driver()`/`module_i2c_driver()` macros, not hand-written init/exit.
- Use the right subsystem instead of a char device: sensors/ADCs → **IIO**; buttons, touch →
  **input**; GPIO expanders → **gpio_chip**/pinctrl; temps/fans → hwmon; LEDs, PWM, regulator,
  RTC, watchdog have their own. Custom ioctl ABIs are rejected upstream when a subsystem fits.
- Registers through **regmap** (`devm_regmap_init_i2c/spi/mmio`): caching, locking, debugfs dump.
- Resources with **devm_*** (`devm_kzalloc`, `devm_clk_get_enabled`, `devm_regulator_get_enable`,
  `devm_request_threaded_irq`, `devm_gpiod_get`); use `dev_err_probe()` for probe errors so
  `-EPROBE_DEFER` stays quiet and is recorded in `/sys/kernel/debug/devices_deferred`.
- Power: runtime PM (`pm_runtime_*`) and system sleep ops (`DEFINE_SIMPLE_DEV_PM_OPS`).
- Userspace ABI (sysfs attributes, ioctls) is forever: document it in `Documentation/ABI/`.

## 5. Device tree bindings

- New `compatible` = vendor prefix (`Documentation/devicetree/bindings/vendor-prefixes.yaml`)
  + specific part name, never generic (`acme,tmp117`, not `acme,sensor`).
- Write the binding as YAML dt-schema **before** the driver patch, describing hardware, not
  driver settings. Validate: `make dt_binding_check DT_SCHEMA_FILES=path.yaml` and
  `make CHECK_DTBS=y <vendor>/<board>.dtb` (install `dtschema` via pip in a venv).
- Binding patch goes first in the series, separate from driver and DTS patches, CC the DT
  maintainers (`get_maintainer.pl` does it).

## 6. Memory, DMA, context

- Allocation: `kmalloc`/`kzalloc` (physically contiguous, small), `kvmalloc` (large, may be
  vmalloc), `GFP_KERNEL` in process context only; `GFP_ATOMIC` in IRQ/spinlock context and
  handle failure.
- DMA: `dma_alloc_coherent` for long-lived descriptor rings; streaming `dma_map_single`/
  `dma_map_sg` for buffers, check `dma_mapping_error`, sync before CPU access. Set
  `dma_set_mask_and_coherent(dev, DMA_BIT_MASK(n))`. Never DMA to stack or vmalloc memory.
  Use the dmaengine API for SoC DMA controllers.
- Context: no sleeping (mutex, `msleep`, I2C/SPI transfers, `GFP_KERNEL`) in hard IRQ,
  softirq, or with a spinlock held. Slow-bus devices (I2C/SPI) use threaded IRQs
  (`IRQF_ONESHOT`). `CONFIG_DEBUG_ATOMIC_SLEEP` catches violations. PREEMPT_RT notes:
  `embedded-linux`.
- Locking: mutex by default, spinlock only for IRQ-shared data; lockdep (`PROVE_LOCKING`)
  on every dev build.

## 7. Debugging

| Problem | Tool |
|---|---|
| Driver not probing | `dmesg`, `/sys/kernel/debug/devices_deferred`, `/sys/bus/*/drivers/`, DT check via `/sys/firmware/devicetree/base` |
| Need logs without rebuild | `dev_dbg` + dynamic debug: `echo 'module foo +p' > /sys/kernel/debug/dynamic_debug/control` |
| Timing, call flow, latency | ftrace via `trace-cmd record -p function_graph -g foo_probe`, tracepoints, `perf` |
| Use-after-free, out-of-bounds | KASAN (dev), KFENCE (production sampling) |
| Deadlock, bad lock order | lockdep; hung task detector; `echo l > /proc/sysrq-trigger` |
| Oops/panic | Decode with `scripts/decode_stacktrace.sh vmlinux < oops.txt`; kdump/pstore/ramoops for embedded |
| Step through code | kgdb over serial (`kgdboc=ttyS0,115200 kgdbwait`) or QEMU `-s` + gdb with `scripts/gdb` helpers |
| Regressions | `git bisect` on a minimal reproducer |

## 8. Rust in the kernel

The "experimental" label was dropped after the 2025 Maintainers Summit: Rust is a supported
kernel language, but bindings exist only for some subsystems (check `rust/kernel/` in your
target version for the abstractions you need: PCI, platform, I2C, DRM/GPU, network PHY, block
are progressing). Build needs `LLVM=1`, a matching `rustc`/`bindgen` (`make rustavailable`),
and `CONFIG_RUST=y`. Good fit: new drivers in subsystems that already have abstractions, and
maintainers who accept Rust. On an LTS product kernel, check that your version has the
abstractions you need before committing. Writing new C-to-Rust bindings means working with
both the Rust-for-Linux and the subsystem maintainers.

## 9. Style and submission

1. One logical change per patch; each patch builds and works (bisectable). Subject:
   `subsys: component: imperative summary` (copy the prefix style from `git log --oneline` of
   that file). Body says why, and what was tested on which hardware.
2. `Signed-off-by:` (DCO) on every patch (`git commit -s`); `Fixes: <12-char sha> ("subject")`
   plus `Cc: stable@vger.kernel.org` for bug fixes that should be backported.
3. `scripts/checkpatch.pl --strict` clean (judgment allowed, but explain exceptions);
   `make W=1`, sparse, `dt_binding_check` clean; build-test other arches if you touched shared
   code.
4. Use **b4**: `b4 prep -n topic` (branch with cover letter), `b4 prep --auto-to-cc` (runs
   `get_maintainer.pl`), `b4 prep --check`, `b4 send --reflect` (send to yourself first), then
   `b4 send`. b4 can send through the kernel.org web endpoint without SMTP setup. Without b4:
   `git format-patch --cover-letter -v2` and `git send-email`, plain text, no attachments.
5. Reviews: reply inline, bottom-posted; next version adds a changelog under `---`
   (`v2: ...`); collect `Reviewed-by`/`Acked-by` (`b4 trailers -u`). Wait about a week before
   pinging; don't resend unchanged during the merge window.
6. Never send patches generated or rewritten by a tool without understanding every line;
   check `Documentation/process/` for the current policy on AI-assisted contributions and
   disclose tool use as it requires.

## Traps

| Trap | Fix |
|---|---|
| Sleeping call under spinlock | Mutex or threaded IRQ; enable DEBUG_ATOMIC_SLEEP |
| Error path leaks or double frees | devm_* resources, single-exit `goto` unwind for the rest |
| Ignoring `-EPROBE_DEFER` | `dev_err_probe()`, never retry with sleeps |
| Generic `compatible` or driver knobs in DT | Specific part names; policy belongs in sysfs/userspace |
| Big all-in-one patch | Split: binding, driver core, features, DTS |
| Basing on an old tag | Rebase on the subsystem `-next` tree before sending |
| Out-of-tree module "for now" | Budget per-kernel porting or upstream it |

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

The driver builds with `W=1` and sparse clean, probes on hardware with no warnings in `dmesg`,
survives unbind/bind and module unload/reload with KASAN and lockdep enabled and silent;
the binding passes `dt_binding_check` and the board DTB passes `CHECK_DTBS`; `checkpatch.pl
--strict` is clean or exceptions are justified; for upstream, `b4 prep --check` passes and the
series was reflected to yourself before sending to the lists `get_maintainer.pl` named.
