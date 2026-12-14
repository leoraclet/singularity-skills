# Raspberry Pi and Pico: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [Raspberry Pi documentation](https://www.raspberrypi.com/documentation/) — OS, config.txt, hardware, cameras, Pico.
- [config.txt reference](https://www.raspberrypi.com/documentation/computers/config_txt.html) — every option and conditional section.
- [Raspberry Pi OS downloads and release notes](https://www.raspberrypi.com/software/operating-systems/) — current base and kernel.
- [Bootloader EEPROM configuration](https://www.raspberrypi.com/documentation/computers/raspberry-pi.html#raspberry-pi-bootloader-configuration) — BOOT_ORDER, PSU_MAX_CURRENT.
- [Camera software](https://www.raspberrypi.com/documentation/computers/camera_software.html) — rpicam-apps, libcamera, tuning.
- [Picamera2 manual (PDF)](https://datasheets.raspberrypi.com/camera/picamera2-manual.pdf) — Python camera API.
- [Pico SDK documentation](https://www.raspberrypi.com/documentation/pico-sdk/) — API reference.
- [RP2350 datasheet (PDF)](https://datasheets.raspberrypi.com/rp2350/rp2350-datasheet.pdf) — errata section (E9 and others).

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Flash and customize images | [Raspberry Pi Imager](https://github.com/raspberrypi/rpi-imager) | Open source (see repo license); cloud-init customization |
| Python GPIO | [gpiozero](https://github.com/gpiozero/gpiozero) | BSD-3-Clause; default high-level API |
| GPIO character device | [libgpiod](https://git.kernel.org/pub/scm/libs/libgpiod/libgpiod.git/) | LGPL-2.1 library, GPL-2.0 tools; `gpioset`/`gpiomon` |
| Pin inspection | [raspberrypi/utils (pinctrl)](https://github.com/raspberrypi/utils) | BSD-3-Clause; `pinctrl`, `dtoverlay`, `vclog` |
| Camera apps | [rpicam-apps](https://github.com/raspberrypi/rpicam-apps) | BSD-2-Clause |
| Python camera | [Picamera2](https://github.com/raspberrypi/picamera2) | BSD-2-Clause |
| Bootloader | [rpi-eeprom](https://github.com/raspberrypi/rpi-eeprom) | Pi 4/5 EEPROM images and tools |
| Pico C/C++ | [pico-sdk](https://github.com/raspberrypi/pico-sdk) | BSD-3-Clause |
| Pico IDE setup | [Pico VS Code extension](https://github.com/raspberrypi/pico-vscode) | MPL-2.0; toolchain + SDK manager |
| Pico flashing | [picotool](https://github.com/raspberrypi/picotool) | BSD-3-Clause |
| Pico debug | [Debug Probe firmware](https://github.com/raspberrypi/debugprobe) | CMSIS-DAP for OpenOCD |
| MicroPython IDE | [Thonny](https://github.com/thonny/thonny) | MIT; beginner friendly; `mpremote` for CLI |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

No mature Raspberry Pi or Pico MCP server as of Nov 2026: drive the Pi over SSH from the shell, and the Pico with `picotool`/`mpremote`. For a Pico serial console, [serial-mcp](https://github.com/qarnet/serial-mcp) (community, MIT, small project) works.

## Learning (books, courses, guides)
- [Raspberry Pi Press books (free PDFs)](https://magazine.raspberrypi.com/books) — official Pico and Pi guides, incl. Getting Started with MicroPython.
- [MicroPython RP2 quick reference](https://docs.micropython.org/en/latest/rp2/quickref.html) — pins, PIO, PWM.
- [cloud-init on Raspberry Pi OS](https://www.raspberrypi.com/news/cloud-init-on-raspberry-pi-os/) — first-boot config files.

## Quick references and cheat sheets
- [pinout.xyz](https://pinout.xyz/) — 40-pin header functions and HAT pinouts.
- [Overlays README](https://github.com/raspberrypi/firmware/blob/master/boot/overlays/README) — every overlay and parameter.

## Communities / where experts answer
- [Raspberry Pi forums](https://forums.raspberrypi.com/) — engineers post regularly.
- [Raspberry Pi Stack Exchange](https://raspberrypi.stackexchange.com/) — specific questions.
- [r/raspberry_pi](https://www.reddit.com/r/raspberry_pi/) — projects and troubleshooting.
