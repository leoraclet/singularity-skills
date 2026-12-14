---
name: digital-logic-design
description: Board-level and discrete digital logic design — logic families and input/output thresholds, level shifting between 1.8/3.3/5 V, fan-out and edge rates, pull-ups and open-drain buses, metastability, switch debouncing, crystals and oscillators and jitter, reset supervisors, choosing glue logic vs a small MCU vs a CPLD/GreenPAK. Use when connecting chips at different voltages, picking a 74-series or single-gate part, sizing an I2C pull-up, debouncing a button, choosing or loading a crystal, adding a reset supervisor, or checking setup/hold margins of a board-level bus. RTL and on-chip CDC belong to chip-design skills. Also for driving 5V parts (74HC/HCT) from a 3.3V microcontroller, or a button firing multiple interrupts. Mots-clés FR — logique numérique, portes logiques, translation de niveau, pull-up, anti-rebond, quartz, oscillateur, reset, métastabilité, bus I2C, CPLD, marges de timing, microcontrôleur 3,3 V vers 5 V, bouton, rebonds, appui multiple, interruptions parasites
license: MIT
---

# Digital Logic Design (board level)

Scope: chips talking to chips on a PCB. RTL coding is `systemverilog-rtl`; FPGA flow is
`fpga-development`; on-chip clock-domain crossing is `cdc-reset-design`; transmission-line
effects are `signal-integrity`; bus protocols (I2C/SPI/UART timing) are `embedded-protocols`.

## 1. Thresholds first: every interface gets a margin check

For each driver to receiver pair, write the four numbers from both datasheets, at the actual
supply and temperature, and check:
`V_OH(min, at the load current) ≥ V_IH(min) + margin` and `V_OL(max) ≤ V_IL(max) − margin`.

| Family (typical) | V_IL max | V_IH min | Notes |
|---|---|---|---|
| 5 V CMOS (HC, AC) | 0.3·Vcc = 1.5 V | 0.7·Vcc = 3.5 V | A 3.3 V output **does not** reliably drive it |
| 5 V TTL-input (HCT, AHCT, ACT, LS) | 0.8 V | 2.0 V | Accepts 3.3 V outputs; use as the 3.3 → 5 V up-translator |
| LVCMOS 3.3 V (LVC, JESD8) | 0.8 V | 2.0 V | LVC inputs are 5 V tolerant; outputs swing only to 3.3 V |
| LVCMOS 1.8 V | 0.35·Vdd | 0.65·Vdd | Never drive from 3.3 V without a translator |

Rules:
- "5 V tolerant" means the input survives 5 V, not that the output reaches 5 V.
- **Back-powering**: an unpowered chip with input clamp diodes is powered through its inputs
  (latch-up, rails that never reach 0 V, brown-out weirdness). Use parts with `I_off`
  (partial power-down) on any signal that can be driven while the receiver is off.
- **Floating CMOS inputs** sit mid-rail, draw shoot-through current and oscillate. Tie every
  unused input to a rail (directly or via 10-100 kΩ); unused gate outputs stay open.
- Slow edges (RC, optocoupler, long cable, sensor comparator) on a non-Schmitt input oscillate
  in the transition band. Check the datasheet max input transition rate (e.g. ~10 ns/V for
  LVC); otherwise use a Schmitt-trigger part (LVC1G14/LVC1G17) or the MCU's Schmitt GPIO.

## 2. Level shifting: pick by signal type

| Signal | Use | Avoid |
|---|---|---|
| Push-pull, one direction, any speed | Dual-supply buffer (74LVC1T45, 74AVC, SN74LXC) with DIR tied | Resistor dividers above ~1 MHz or with capacitive loads |
| 3.3 V → 5 V, one direction | One HCT/AHCT gate on the 5 V rail | Hoping 3.3 V meets HC's 3.5 V V_IH |
| 5 V → 3.3 V, slow | LVC input (5 V tolerant) or a divider | Divider on a fast or bidirectional line |
| Open-drain bidirectional (I2C, SMBus, 1-Wire) | PCA9306/TXS-family, or BSS138 MOSFET + pull-ups per side | Auto-direction push-pull translators (TXB-family) |
| Push-pull bidirectional, no DIR signal | TXB-family auto-direction | TXB with pull-ups below ~50 kΩ or heavy loads: it latches or fails |

Check: max data rate at your load capacitance, I_off on both sides, power-up order (most
dual-supply parts tri-state when either rail is down; verify).

## 3. Open-drain and pull-ups

- `R_min = (Vcc − V_OL) / I_OL` (I2C standard/fast: 3 mA → ≈ 1 kΩ at 3.3 V).
- `R_max = t_r / (0.8473 · C_bus)` (I2C t_r: 1000 ns at 100 kHz, 300 ns at 400 kHz). Estimate
  C_bus at ~10 pF per device plus ~1 pF/cm trace, or measure the rise time on a scope.
- One set of pull-ups per bus segment; module boards often add their own, which stack.
- Wired-OR (reset, IRQ, enable shared by several sources) requires open-drain on every source.

## 4. Fan-out and edges

DC fan-out of CMOS is effectively unlimited; the real limits are capacitance and edge
rate: each input ~3-5 pF; a fast driver into a long trace rings. Route clocks and strobes
point-to-point or through a fan-out buffer, put a 22-33 Ω series resistor at the source when
the trace is electrically long (see `signal-integrity`), and use the slowest logic family
that meets timing (AHC/LVC rather than AUC/AVC) to cut ringing and EMI.

## 5. Asynchronous inputs and metastability on a board

Any signal not timed to the receiving clock (button, sensor alert, another board's output)
can drive a flip-flop metastable. MCU GPIOs already synchronize; discrete flip-flop logic and
CPLDs do not.
- Pass single-bit async signals through two flip-flops on the destination clock.
  `MTBF = e^(t_res/τ) / (T0 · f_clk · f_data)`, using the device's τ and T0 if published.
- Never synchronize a multi-bit bus bit-by-bit: use a handshake, a FIFO, Gray code, or latch
  the bus on a strobe that is itself synchronized. Detail: `cdc-reset-design`.

## 6. Debouncing

Mechanical contacts bounce for ~1-10 ms typically, sometimes 20 ms or more on worn or cheap
switches; measure your switch on a scope if timing matters.
- **Hardware**: RC (e.g. 10 kΩ + 100 nF, τ = 1 ms; size τ to a few times the bounce) into a
  **Schmitt** input; add a series resistor to limit cap discharge current through the contact.
  SPDT switch: SR latch (or a 74LVC1G with feedback) is bounce-free by construction.
- **Software**: sample every 1-5 ms, accept a state after N identical samples (≥ 10-20 ms
  total); don't debounce in an edge-triggered ISR (bounce floods it). Wake-from-sleep: use an
  interrupt to wake, then debounce by polling.
- Buttons on cables leaving the box need ESD/TVS protection, not only debouncing (`emc-compliance`).

## 7. Clocks: crystals, oscillators, jitter

Crystal on an MCU (Pierce oscillator):
- Load capacitors: `C1 = C2 = 2·(C_L − C_stray)`, with C_stray ≈ 2-5 pF. Wrong caps shift
  frequency (ppm) and can stop start-up.
- Check **gain margin** = |negative resistance| / ESR ≥ 5 (ST AN2867 method) and the crystal's
  max drive level; 32.768 kHz crystals are fragile on both counts.
- Layout: crystal and caps next to the pins, a ground guard, no signals routed underneath.
- Choose an oscillator (XO/MEMS) over a crystal when: several chips share the clock, start-up
  must be guaranteed across temperature, or the MCU's oscillator margin is thin.
- Frequency budget: initial tolerance + temperature + aging (+ load-cap error); UART needs
  roughly ±2% total between both ends, USB full speed ±0.25%, Ethernet ±100 ppm, BLE ±50 ppm.

Jitter matters for ADC/DAC sampling clocks, SerDes and PLL references, not for an MCU
running firmware. ADC limit: `SNR_jitter = −20·log10(2π · f_in · t_j,rms)` (100 MHz input
at 1 ps rms → ~64 dB). Spread-spectrum clocking helps EMI but adds jitter.

## 8. Reset and power-up

- Use a voltage supervisor when the MCU's internal BOR threshold is below the voltage where
  external chips still work, when the rail ramps slowly, or when several chips must come out of
  reset together. Threshold above the lowest rail's minimum operating voltage; delay ~
  100-200 ms if oscillators or regulators need it.
- Open-drain supervisor output, so button, debugger and supervisor can wire-OR the reset line.
- Supervisor with watchdog (TPS3823-class) when firmware hang must reset the system and
  the internal watchdog can be disabled by a fault.
- Define every control line's state while the driver is still in reset (pins float): pull
  enables to the safe state (motor drivers off, regulators sequenced).

## 9. Gates vs CPLD/GreenPAK vs small MCU

| Need | Choose |
|---|---|
| 1-5 static functions (invert, AND, buffer, level change) | Single-gate 74LVC1G/2G parts |
| Small combinational + a counter/delay, low cost, few I/O, mixed-signal | Renesas GreenPAK (configurable, NVM/OTP) |
| ns-deterministic logic, many I/O, address decode, state machines without firmware | CPLD or small FPGA (Lattice MachXO2/3, iCE40; Microchip ATF15xx for 5 V legacy) |
| Sequencing, timing in µs-ms, protocols, configurability | Small MCU (CH32V003, ATtiny, STM32C0 class) |

Choosing an MCU means boot time (ms) before outputs are valid, firmware to version, and pins that
float in reset: add pull resistors. Choosing programmable logic means a programming header
and a bitstream under version control. HDL for both goes to `systemverilog-rtl`.

## 10. Board timing budget (synchronous bus between chips)

Use worst-case datasheet values (max for setup, min for hold), at temperature:
- Setup: `T_clk ≥ t_co,max + t_flight,data,max − t_flight,clk,min + t_su + t_jitter + t_skew`
- Hold: `t_co,min + t_flight,data,min − t_flight,clk,max ≥ t_h`
- Flight time ≈ 6-7 ps/mm on FR-4 microstrip/stripline (~150-180 ps/inch); add load
  capacitance slowdown from the driver's datasheet derating (ns/pF).
- Source-synchronous buses (clock travels with data): match clock and data lengths and
  budget only the skew. FPGA I/O constraints for the same budget: `static-timing-sdc`.

## Traps

| Trap | Fix |
|---|---|
| 3.3 V MCU into 5 V HC logic "works on the bench" | HCT/AHCT, or a translator; margin fails hot or at low 3.3 V |
| TXB auto-translator on I2C | PCA9306/TXS or MOSFET + pull-ups |
| Module boards each adding 4.7 kΩ pull-ups | Remove extras; recompute R_min with the parallel value |
| Button straight to an edge-triggered interrupt | Debounce; Schmitt input or software filter |
| Unused gates in a quad package left floating | Tie inputs to a rail |
| Crystal caps copied from another design | Compute from this crystal's C_L and your stray capacitance |
| Reset line driven push-pull by two sources | Open-drain everywhere on a shared reset |

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

Every driver-receiver pair has a threshold margin check at supply and temperature extremes;
no input floats (including in reset and power-down); level shifters match their signal type;
pull-ups lie between R_min and R_max for the measured bus capacitance; async inputs are
synchronized and buttons debounced; the crystal has computed load caps and gain margin ≥ 5;
reset has a defined threshold and delay; setup and hold have positive slack with worst-case
values; and rise times, clocks, and reset were confirmed on a scope on the real board.
