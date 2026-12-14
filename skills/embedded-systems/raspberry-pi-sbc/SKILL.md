---
name: raspberry-pi-sbc
description: Raspberry Pi single-board computers and Pico microcontrollers — choosing a board (Pi 5, CM5, Pi 4, Zero 2 W, Pico 2 / RP2350) or alternative SBC, Raspberry Pi OS, headless setup with Imager and cloud-init, power supply and undervoltage, GPIO with gpiozero and libgpiod (RPi.GPIO fails on Pi 5), config.txt and overlays, SD card wear, NVMe boot, read-only root, cooling, cameras with libcamera and Picamera2, and Pico SDK and MicroPython. Use when setting up or troubleshooting a Raspberry Pi, undervoltage or throttling, SD corruption, GPIO code failing on a Pi 5, enabling I2C/SPI/UART, booting from NVMe, using a Pi camera, or programming a Pico. Mots-clés FR — Raspberry Pi, carte Raspberry, ordinateur monocarte, Pico, installation sans écran, carte SD corrompue, sous-tension, GPIO, démarrage sur NVMe, caméra Raspberry, refroidissement, micrologiciel, MicroPython, carte de développement
license: MIT
---

# Raspberry Pi and Pico

Custom images, kernel drivers, Yocto/Buildroot: `embedded-linux`. Bus debugging (I2C/SPI/UART):
`embedded-protocols`. General Linux faults: `linux-troubleshooting`. Pico firmware rules:
`embedded-c-firmware`, `mcu-bringup-debug` (RP2040/RP235x flash/XIP pitfalls).

## Version check (do first)

`cat /etc/os-release`, `uname -r`, `cat /proc/device-tree/model`, `rpi-eeprom-update`.
Seen Nov 2026 (check current at raspberrypi.com/software):

- Raspberry Pi OS is based on **Debian 13 Trixie** (since Oct 2025; images now on kernel 6.18).
  Bookworm is "Legacy". Upgrading Bookworm to Trixie in place is not recommended: reflash and
  restore config. 32-bit images remain, but use 64-bit on Pi 3/4/5/Zero 2 W.
- Raspberry Pi Imager 2.x generates cloud-init files (`user-data`, `network-config`) on the
  boot partition of Trixie images; edit them before the first boot only.
- Pico SDK 2.3.x; MicroPython 1.29; Picamera2 0.3.x.
- Boot partition is `/boot/firmware/` (`config.txt`, `cmdline.txt`); `/boot/config.txt` is an
  old path. Networking is NetworkManager (`nmcli`); desktop is Wayland (labwc).

## Board choice

| Need | Pick | Notes |
|---|---|---|
| General server, desktop, vision, NVMe | Pi 5 (4-16 GB) | BCM2712 4x A76 2.4 GHz, PCIe x1, RTC, power button; needs 5 V 5 A and active cooling under load |
| Product / custom carrier board | CM5 (eMMC or Lite) | Same SoC; design the carrier from the CM5 IO board files |
| Keyboard computer, classroom | Pi 500 / 500+ | Pi 5 inside a keyboard |
| Lowest power Linux, camera node | Zero 2 W | 4x A53, 512 MB RAM: Lite OS only, no desktop work |
| Real-time I/O, µA sleep, cheap | Pico 2 / Pico 2 W (RP2350) | 2x Cortex-M33 or Hazard3 RISC-V 150 MHz, 520 KB SRAM, PIO, secure boot; W adds Wi-Fi 4 + BLE |
| Home Assistant, NAS, many containers | x86 mini PC (Intel N-series) | Often cheaper than Pi 5 + NVMe + PSU + case, faster I/O, no SD wear |
| NPU, 8K, more PCIe | RK3588 boards (Radxa Rock 5 etc.) | Vendor kernels, weaker long-term support: check mainline status |
| CUDA AI | NVIDIA Jetson Orin Nano | Different ecosystem (JetPack) |
| PRU / industrial real time on Linux | BeagleBone / BeaglePlay | TI Sitara with real-time co-processors |

AI accelerators for Pi 5: AI HAT+ (Hailo) and AI Camera (IMX500) are supported in Raspberry Pi OS
packages; check the current model lineup and supported networks.

## Headless setup

1. Imager: choose device, OS (Lite for servers), then customization: hostname, user + password
   (no default `pi` user), **SSH public key** (disable password login), Wi-Fi with the
   correct **country** (Wi-Fi stays blocked without it), locale/timezone.
2. Boot, then `ssh user@hostname.local` (mDNS); if not found, check the router's DHCP list.
3. First steps: `sudo apt update && sudo apt full-upgrade`, `sudo rpi-eeprom-update -a`
   (Pi 4/5 bootloader), set static DHCP reservation on the router, enable unattended security
   updates, firewall (nftables/ufw) if exposed beyond the LAN.
4. Scripted config: `sudo raspi-config nonint do_i2c 0` (0 = enable), same for `do_spi`,
   `do_serial_hw`, `do_ssh`. Remote access without port forwarding: Raspberry Pi Connect,
   Tailscale, or WireGuard.

## Power (most "random" Pi faults)

| Board | Supply |
|---|---|
| Pi 5 / Pi 500 | 5 V 5 A USB-C PD (official 27 W). With a 3 A supply USB ports are limited to 600 mA total and USB/NVMe boot may be refused |
| Pi 4 | 5.1 V 3 A USB-C |
| Zero 2 W | 5 V 2.5 A micro-USB |
| Pico 2 | 1.8-5.5 V on VSYS; USB 5 V |

- Check: `vcgencmd get_throttled` (`0x0` is healthy; bit 0 = undervoltage now, bit 16 =
  undervoltage occurred since boot, bit 2/18 = throttled). `vcgencmd pmic_read_adc` on Pi 5.
- `usb_max_current_enable=1` in `config.txt` only when the supply really delivers 5 A
  (e.g. a non-PD 5 A bench supply); otherwise power hungry USB devices brown out the Pi.
- Feeding 5 V into the header pins bypasses the input protection: use a proper PD supply or a
  HAT designed for power input. Cutting power during writes corrupts SD cards: add a UPS HAT or
  a read-only root for devices that lose power.

## GPIO from Linux

- 3.3 V logic, **not 5 V tolerant**. Keep pin current to a few mA; drive relays, motors, LEDs
  strings through transistors/MOSFETs or driver boards with flyback protection.
- Python: **gpiozero** (default; on Pi 5 uses the lgpio backend). Install in a venv created with
  `python3 -m venv --system-site-packages .venv` so apt packages (`python3-gpiozero`,
  `python3-picamera2`) stay visible; plain `pip install` system-wide is blocked (PEP 668).
- C/C++/shell: **libgpiod v2** on the character device. `gpiodetect`, `gpioinfo`,
  `gpioset -c gpiochip0 17=1` (holds until killed in v2), `gpioget`, `gpiomon`.
- **Pi 5**: header GPIO is on the RP1 chip. Current kernels expose it as `gpiochip0`; older Pi 5
  kernels used `gpiochip4`. Look up the chip by label (`pinctrl-rp1`) or line name, not number.
- `RPi.GPIO` and `pigpio` do not work on Pi 5 (use gpiozero/lgpio, or the `rpi-lgpio` drop-in
  for old code). sysfs GPIO (`/sys/class/gpio`) is deprecated. `pinctrl get|set` replaces `raspi-gpio`.
- PWM for servos/motors: hardware PWM overlay (`dtoverlay=pwm-2chan`), not software PWM.
  Hard real-time (µs timing, encoders, WS2812 at scale): offload to a Pico or MCU.

## config.txt and overlays

```ini
# /boot/firmware/config.txt
dtparam=i2c_arm=on
dtparam=spi=on
enable_uart=1
dtoverlay=w1-gpio,gpiopin=4
dtoverlay=disable-bt        # frees the PL011 UART on Pi 3/4/Zero 2 W
[pi5]
dtparam=pciex1_gen=3        # PCIe Gen 3: not officially certified, test stability
[all]
```

- Parameters per overlay: `dtoverlay -h <name>` or `/boot/firmware/overlays/README`.
- Use conditional sections (`[pi4]`, `[pi5]`, `[all]`) when one card serves several models.
- Use the `/dev/serial0` alias rather than `ttyAMA0`/`ttyS0` (mapping differs by model;
  Pi 5 has a separate 3-pin debug UART connector). Remove `console=serial0,...` from
  `cmdline.txt` when the UART is for a device, not a login console.
- Custom overlays: write and compile a `.dtbo` (`embedded-linux`).

## Storage, boot, read-only root

- SD: A1/A2 rated, endurance cards from known brands; image-and-verify with Imager. Reduce writes:
  `noatime`, journald `Storage=volatile` or limited size, logs to tmpfs, databases off the SD.
- NVMe (Pi 5): M.2 HAT+ or compatible; set boot order with `sudo rpi-eeprom-config --edit`,
  e.g. `BOOT_ORDER=0xf416` (NVMe, then SD, then USB; read digits right to left). Copy the
  system with Imager or `dd` to the NVMe, then remove the SD to test.
- Read-only root for appliances: `raspi-config` → Performance → Overlay File System (root on a
  tmpfs overlay; changes lost on reboot) and make boot read-only too. Keep writable data on a
  separate partition or remote. Disable the overlay to update, then re-enable.
- Backups: image the card periodically or rebuild from scripts (`infrastructure-as-code`,
  `backup-disaster-recovery`).

## Cooling

Pi 5 throttles around 80-85 °C: use the Active Cooler or a case with a fan for sustained load.
`vcgencmd measure_temp`, `vcgencmd get_throttled`. Mount vertically/ventilated in enclosures;
an enclosed Pi 5 under load without a fan throttles within minutes.

## Cameras

- Stack: libcamera + **rpicam-apps** (`rpicam-hello --list-cameras`, `rpicam-still`,
  `rpicam-vid`; formerly `libcamera-*`) and **Picamera2** for Python. Legacy `raspistill`,
  `raspivid` and picamera v1 do not work on current OS.
- Pi 5 and Zero use the 22-pin mini connector: Pi 4-style 15-pin cameras need the adapter cable.
- Pi 5 has **no hardware H.264 encoder**: encoding is software (CPU load, heat); plan for it or
  stream MJPEG/raw. Third-party sensors need a matching overlay (`dtoverlay=imx219` etc.) with
  `camera_auto_detect=0`.

## Pico (RP2040 / RP2350)

- C/C++: Pico SDK via the official VS Code Pico extension (installs toolchain, SDK, picotool).
  Flash: hold BOOTSEL, plug in, copy the `.uf2`, or `picotool load -x app.uf2 -f`.
  Debug: Raspberry Pi Debug Probe (CMSIS-DAP) with OpenOCD and GDB.
- MicroPython: flash the UF2 for the exact board (Pico 2 W differs from Pico 2), then `mpremote`
  or Thonny. `main.py` runs at boot; a crash loop in `main.py` needs `mpremote` interrupt or a
  flash nuke UF2. CircuitPython is an alternative with more drivers for hobby sensors.
- RP2350 A2 stepping erratum E9 (input leakage latches pins pulled low reading high; affects
  internal pull-downs): A4 stepping fixes it. On A2, use external pull-downs of 8.2 kΩ or less,
  or invert logic to use pull-ups. Check the stepping marked on the chip.
- On Pico W/2 W the on-board LED is wired to the wireless chip (`Pin("LED")`, `cyw43_arch`).
- PIO state machines for custom protocols (WS2812, extra UARTs, quadrature) before bit-banging.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

- `vcgencmd get_throttled` reads `0x0` after a full-load test (e.g. `stress-ng` 10 minutes).
- GPIO code uses gpiozero or libgpiod, finds the chip by label, and runs on the target model.
- Overlays verified by the device appearing (`i2cdetect -y 1`, `ls /dev/spidev*`, `/dev/serial0`).
- Unattended devices: power-loss test passes (pull the plug during use, reboots cleanly), SSH
  key-only login, updates enabled, and a restore path (image or script) tested.
