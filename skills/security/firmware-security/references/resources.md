# Firmware and Embedded Device Security: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid). Assessment tools are for devices you own or are authorized to test.

## Official docs and standards
- [ETSI EN 303 645](https://www.etsi.org/technologies/consumer-iot-security) — consumer IoT security baseline (default passwords, updates, disclosure).
- [NIST IR 8259](https://csrc.nist.gov/pubs/ir/8259/final) — IoT device cybersecurity capabilities for manufacturers.
- [ISA/IEC 62443](https://www.isa.org/standards-and-publications/isa-standards/isa-iec-62443-series-of-standards) — industrial automation security (component and system levels) (paid standard).
- [EU Cyber Resilience Act](https://digital-strategy.ec.europa.eu/en/policies/cyber-resilience-act) — mandatory requirements and vulnerability reporting for products sold in the EU.
- [OWASP ISVS](https://owasp.org/www-project-iot-security-verification-standard/) — IoT verification requirements by level.
- [PSA Certified](https://www.psacertified.org/) — security goals and certification levels for MCU/IoT chips.
- [The Update Framework](https://theupdateframework.io/) and [Uptane](https://uptane.org/) — update metadata designs resisting rollback, freeze, and mix-and-match.
- Your SoC vendor's security reference manual and advisories (RDP/APPROTECT/eFuse behavior and known bypasses).
- [RED Delegated Regulation (EU) 2022/30](https://eur-lex.europa.eu/eli/reg_del/2022/30/oj/eng) — cybersecurity essential requirements for internet-connected radio equipment.
- [Implementing Decision (EU) 2025/138](https://eur-lex.europa.eu/eli/dec_impl/2025/138/oj/eng) — EN 18031-1/-2/-3 harmonised references and restrictions.
- [CRA reporting obligations](https://digital-strategy.ec.europa.eu/en/policies/cra-reporting) — European Commission: 24 h / 72 h / final report deadlines.
- [NIST SP 800-193 Platform Firmware Resiliency](https://csrc.nist.gov/pubs/sp/800/193/final) — protect, detect, recover guidelines.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Secure boot for MCUs | [MCUboot](https://www.trustedfirmware.org/projects/mcuboot) | Apache-2.0; signed images, A/B swap, rollback protection (Zephyr, Mbed, ESP-IDF) |
| Embedded Linux OTA (A/B) | [RAUC](https://github.com/rauc/rauc), [SWUpdate](https://github.com/sbabic/swupdate), [Mender](https://github.com/mendersoftware/mender) | LGPL-2.1 / GPL-2.0 / Apache-2.0; signed bundles, atomic updates |
| Firmware extraction | [unblob](https://unblob.org/) (MIT), [binwalk v3](https://github.com/ReFirmLabs/binwalk) (MIT) | Carve and extract filesystems/archives |
| Automated firmware analysis | [EMBA](https://github.com/e-m-b-a/emba), [FACT](https://github.com/fkie-cad/FACT_core) | GPL-3.0; SBOM, CVE matching, hardcoded credentials, binary hardening |
| SPI flash dumping | [flashrom](https://www.flashrom.org/) | GPL-2.0; with a SOIC clip and a programmer (CH341A, Bus Pirate, FT2232) |
| Debug access (JTAG/SWD) | [OpenOCD](https://openocd.org/) | GPL-2.0; verify lockdown is effective on production units |
| Logic analysis, UART baud | [sigrok / PulseView](https://sigrok.org/) | GPL-3.0; protocol decoders for UART/SPI/I2C |
| BLE analysis | [Wireshark](https://www.wireshark.org/) + nRF Sniffer for Bluetooth LE | GPL-2.0 / free Nordic firmware |
| Fault injection and side channels | [ChipWhisperer](https://github.com/newaetech/chipwhisperer) | Open source (GPL-3.0 software) + paid hardware; for high-value threat models |
| Device recon | [FCC ID search](https://www.fcc.gov/oet/ea/fccid) | Free; internal photos, test reports, chip identification |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Analyze extracted firmware binaries | [GhidraMCP](https://github.com/LaurieWired/GhidraMCP) | Community, Apache-2.0, ~12k stars; Ghidra plugin + Python bridge; GUI session |
| Headless Ghidra, many binaries | [pyghidra-mcp](https://github.com/clearbluejar/pyghidra-mcp) | Community, Apache-2.0; headless or `--gui`; beta |

No mature MCP server as of Nov 2026 for extraction, flashing or debug (unblob, EMBA, flashrom, OpenOCD); drive them via CLI.

## Learning (books, courses, guides)
- [OWASP Firmware Security Testing Methodology](https://github.com/scriptingxss/owasp-fstm) — stage-by-stage assessment workflow.
- *The Hardware Hacking Handbook* (van Woudenberg, O'Flynn; No Starch, 2021) — fault injection and side channels.
- *Practical IoT Hacking* (Chantzis et al.; No Starch, 2021) — UART/JTAG/SPI, radios, firmware analysis.

## Communities / where experts answer
- [Hardwear.io](https://hardwear.io/) — hardware security conference; talks archived.
