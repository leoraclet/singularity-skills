---
name: low-power-embedded
description: Minimizing energy in battery-powered embedded devices — power budgets, sleep modes, wake sources, peripheral and GPIO leakage, radio duty cycling, and measuring µA currents. Use when designing or optimizing a battery-powered device, sleep current is higher than expected, estimating battery life, or configuring MCU low-power modes (STM32 Stop/Standby, ESP32 deep sleep, nRF System OFF). Mots-clés FR — basse consommation, faible consommation, autonomie de batterie, mode veille, veille profonde, courant de fuite, mesure de microampères, budget énergétique, appareil sur pile, microcontrôleur, réveil
license: MIT
---

# Low-Power Embedded Design

## 1. Budget first

Average current = Σ (current_i × time_i) / period, over a whole duty cycle (sleep, wake,
sensing, processing, radio TX/RX, peaks). Battery life = usable capacity / I_avg, where
usable = nominal × derating (temperature, cutoff voltage, self-discharge, aging, high-pulse
losses: often 0.6-0.8 for coin cells under pulsed load). Spreadsheet it; the biggest term is
the one to attack. Usually it's sleep current × time or radio on-time.

## 2. Measure correctly

DMM in µA mode has burden voltage and can't follow fast pulses; use a power analyzer
(Nordic PPK2, Joulescope, Otii) or SMU. Measure **with the debugger disconnected** (debug
keeps clocks/domains alive; on many MCUs, also power-cycle after detaching since debug
enable persists until reset). Measure the board, then subtract to find each consumer.

## 3. The sleep-current checklist (where the µA hide)

- [ ] Deepest mode that keeps what you need (RAM retention, RTC, wake sources). Check the
      datasheet's mode table for current **and wake-up time**.
- [ ] **Every GPIO** in a defined state: no floating inputs (they oscillate and draw current);
      unused pins as analog/disabled or output low; no pull-up fighting an external pull-down
      or driving into an unpowered device.
- [ ] Peripheral clocks off; ADC/comparators/reference/brown-out detector off or in low-power
      config; debug blocks off (`DBGMCU`).
- [ ] External parts: regulators' quiescent current (an LDO with 50 µA I_q dominates a 2 µA MCU);
      sensors in their power-down mode or power-gated with a load switch; pull-up resistors on
      I2C/buttons (a 10 kΩ pull-up held low draws 330 µA); LED indicators; resistor dividers
      for battery measurement (switch them, or use ≥1 MΩ with a cap).
- [ ] Flash in deep power-down (external SPI flash: ~1 µA vs ~20 µA standby).
- [ ] Radio fully off between events; crystal choices (32.768 kHz LSE for RTC vs LSI drift).
- [ ] Leakage through ESD diodes when a connected device is powered and you are not.

## 4. Active-time optimization

Race to sleep (run fast, finish, sleep) vs. lower clock. Measure: often race-to-sleep wins on
modern MCUs with a DC/DC enabled. Use DMA and hardware triggers (timer → ADC → DMA) so the CPU
sleeps during acquisition. Batch work: wake once and do everything. Use the DC/DC converter
mode if the chip has one (nRF, STM32U/L).

## 5. Radio duty cycling

BLE: longer advertising/connection intervals, peripheral latency (called slave latency
before Core 5.3), lower TX power where link budget allows, short payloads and fewer, larger
packets (data length extension); the central decides the final parameters, so request them
and verify what was granted. Wi-Fi: DTIM/listen interval, light sleep with modem sleep,
Wi-Fi 6 Target Wake Time if the AP supports it, or full deep sleep + reconnect (connection
time 100s of ms to seconds can dominate; static IP and cached BSSID/channel shorten it). LoRa:
spreading factor (airtime) vs. range; regulatory duty cycle limits. Cellular (LTE-M/NB-IoT):
PSM/eDRX, but the network grants the timers: read back the granted values and budget for the
worst case. Model radio energy with the vendor tool (Nordic Online Power Profiler, Espressif
power numbers) before building, then measure.

## 6. Wake sources and robustness

RTC alarm, GPIO/EXTI, comparator, UART/LPUART wake, sensor interrupt lines. After wake:
restore clocks (on STM32 Stop mode, system clock reverts to MSI/HSI: reconfigure PLL),
re-init peripherals not retained, and handle the wake cause. Brown-out during radio TX
peaks on aged coin cells: bulk capacitor + check supply sag under load. Coin cells (CR2032)
lose much of their rated capacity under 10-20 mA pulses and in the cold; derate from the
vendor's pulse-load curves, not the nominal mAh. In an RTOS, let the idle/PM subsystem pick
the sleep state (FreeRTOS tickless idle `configUSE_TICKLESS_IDLE`, Zephyr PM with device
runtime PM) instead of hand-calling WFI from tasks.

For energy per inference and on-device ML budgets, see `edge-ai-tinyml`.
ESP32 sleep modes and power management settings in ESP-IDF: see `esp32-development`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

Measured sleep current is within ~20% of the sum of datasheet figures for the configured
state, and the measured duty-cycle profile meets the battery-life target with margin.
