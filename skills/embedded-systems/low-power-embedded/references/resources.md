# Low-Power Embedded Design: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- MCU datasheet and reference manual power chapters — mode tables (current and wake-up time), retention, wake sources; the only authoritative numbers.
- ST application notes on STM32 low-power modes (Documentation tab of each STM32L/U part on [st.com](https://www.st.com/)) — mode tables, wake-up and measurement tips per series.
- [ESP-IDF Sleep Modes](https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-reference/system/sleep_modes.html) — light/deep sleep, wake sources, RTC GPIO retention.
- [ESP-IDF Power Management](https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-reference/system/power_management.html) — DFS, automatic light sleep, Wi-Fi/BLE modem sleep.
- [Nordic nRF Connect SDK docs](https://docs.nordicsemi.com/) — System ON/OFF, power optimization guides, DC/DC configuration.
- [Bluetooth Core Specification](https://www.bluetooth.com/specifications/specs/) — connection interval, peripheral latency, advertising timing.
- [LoRa Alliance specifications](https://lora-alliance.org/resource_hub/) — LoRaWAN classes, regional duty-cycle parameters.
- [GSMA Mobile IoT (LTE-M/NB-IoT)](https://www.gsma.com/) — cellular low-power features.
- [Zephyr power management](https://docs.zephyrproject.org/latest/services/pm/index.html) — system PM states, device runtime PM, policy; how the idle thread picks sleep states.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| µA-to-A current profiling (budget) | [Nordic Power Profiler Kit II](https://www.nordicsemi.com/Products/Development-hardware/Power-Profiler-Kit-2) | Low-cost hardware; free nRF Connect Power Profiler software |
| High-precision profiling | [Joulescope](https://www.joulescope.com/) (paid hardware) | Wide dynamic range, open-source software and Python API |
| Profiling + automation | [Qoitech Otii](https://www.qoitech.com/) (paid) | Battery emulation and scripted tests |
| Energy estimation | [Nordic Online Power Profiler for BLE](https://devzone.nordicsemi.com/power/w/opp) | Free web estimator for BLE/LTE configurations |
| Battery modeling | Cell datasheets (capacity vs. load/temperature curves) | Use derating, not nominal mAh |
| STM32 estimation | [STM32CubeMX Power Consumption Calculator](https://www.st.com/en/development-tools/stm32cubemx.html) | Free; per-mode current estimate |

## MCP servers
No mature MCP server as of Nov 2026 for power profilers (PPK2, Joulescope, Otii); script them via the Joulescope Python API, Otii TCP/Python API or nRF Connect / ppk2 Python libraries.

## Learning (books, courses, guides)
- [Memfault Interrupt blog](https://interrupt.memfault.com/) — measuring and debugging sleep current, power-aware firmware.
- [Nordic DevAcademy](https://academy.nordicsemi.com/) — free courses on BLE and cellular IoT including power optimization.
- Making Embedded Systems, 2nd ed. (Elecia White) — chapter on reducing power consumption.
- [Joulescope blog/app notes](https://www.joulescope.com/blogs/blog) — measurement technique, burden voltage, dynamic range.

## Quick references and cheat sheets
- Battery life = usable capacity / I_avg (see SKILL.md); check the cell vendor's pulse-load and temperature curves (e.g. [Energizer/Panasonic coin-cell datasheets](https://data.energizer.com/)).
- [TI LDO basics (SLVA079)](https://www.ti.com/lit/an/slva079/slva079.pdf) — quiescent current and dropout trade-offs.

## Communities / where experts answer
- [Nordic DevZone](https://devzone.nordicsemi.com/) — very active; Nordic engineers answer power questions.
- [ESP32 forum](https://esp32.com/) — Espressif-hosted forum for sleep and Wi-Fi power issues.
- [ST Community](https://community.st.com/) — STM32 low-power mode questions.
- [Electrical Engineering Stack Exchange](https://electronics.stackexchange.com/) — measurement and leakage analysis.
