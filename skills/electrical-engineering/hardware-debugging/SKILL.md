---
name: hardware-debugging
description: Bench debugging and bring-up of electronic hardware — safe first power-on, measurement technique with scopes, logic analyzers, and multimeters, and isolating faults in power, clocks, signals, and firmware-hardware interaction. Use when bringing up a new board, a board doesn't power on or behaves erratically, measuring signals, diagnosing noise, glitches, or a dead peripheral, or interpreting oscilloscope/logic-analyzer captures. Mots-clés FR — débogage matériel, mise sous tension, bring-up, carte qui ne démarre pas, oscilloscope, analyseur logique, multimètre, panne, dépannage, recherche de panne, bruit, parasites, carte électronique en défaut
license: MIT
---

# Hardware Debugging and Bring-Up

## First power-on of a new board

1. **Visual inspection** under magnification: solder bridges, part orientation (pin 1,
   polarity), missing/wrong parts vs. BOM.
2. **Resistance checks unpowered**: each rail to GND (expect not ~0 Ω; compare to a known-good
   board or an estimate; low-ohm = short or very large load).
3. **Current-limited bench supply**: start at the expected current + margin (e.g. 100 mA),
   ramp voltage slowly, watch current. Unexpected current → stop; find the hot part (finger,
   thermal camera, freeze spray, or inject current into the short and measure mV drops).
4. Verify each rail voltage and ripple, in sequence order; power-good signals.
5. Then clocks (oscillator running at right frequency/amplitude), reset deasserted, then
   debug connection to the MCU/FPGA. Then peripherals one by one.

Bring up one subsystem at a time and keep a log (what, measured value, expected value).

## Measuring correctly

- **Scope probe ground**: the long ground lead (~15 cm) forms a loop that rings and picks up
  noise; for fast edges or ripple use a ground spring at the tip. Bandwidth: probe + scope
  ≥ 3-5× the signal's edge bandwidth (0.35/t_rise) for accurate rise-time measurement.
- Measured rise time ≈ √(t_signal² + t_scope² + t_probe²), with t_scope ≈ 0.35/BW (up to
  ~0.45/BW on flat-response scopes). A scope 5× faster than the edge reads it ~2% slow; 1×
  reads it ~41% slow.
- Use 10× probes (1× has low bandwidth and loads the circuit). Compensate the probe on the
  scope's cal output. Passive-probe loading is mostly its ~10-15 pF tip capacitance: at
  100 MHz that is ~100-150 Ω. For fast low-impedance nodes use a low-C active probe or a
  50 Ω-terminated transmission-line probe (scope input set to 50 Ω).
- Probe voltage ratings derate with frequency, and the CAT rating limits where on mains you
  may connect; check both on the probe's derating curve before switch-node or mains work.
- Power-rail ripple: AC-couple (or offset), 20 MHz bandwidth limit unless the spec says
  otherwise, tip-and-barrel or a coax pigtail at the output cap; a 1:1 path or a dedicated
  rail probe for mV-level noise (a 10× probe adds its noise floor ×10).
- Measure **differential/floating** signals (high-side gate, switch node) with a differential
  probe. Never float the scope by defeating its mains ground.
- Current: current probe (degauss and zero it before each session, mind its DC/bandwidth
  limits), or shunt + differential measurement. For µA sleep currents use a
  source-measure unit/power analyzer (Joulescope, Nordic PPK2, Otii), not a DMM with a burden
  voltage that resets the MCU.
- Logic analyzer for protocols: sample ≥ 4-10× the bit rate; use protocol decoders; trigger on
  the error condition. For analog-quality issues (edges, levels, ringing), use the scope.
  PulseView/sigrok and Saleae Logic 2 workflows, decoders and scripted captures: `logic-analyzers`.
- Trigger on the anomaly (runt, glitch, pulse width, serial pattern) rather than staring at
  free-running traces; use segmented memory/persistence for rare events.

## Fault isolation strategy

1. Reproduce; note conditions (temperature, supply voltage, load, time since power-on, which
   boards). One board → assembly/part defect; all boards → design.
2. Split the system: power → clock → reset → debug access → peripherals → firmware. Confirm
   each layer before going up.
3. Swap/compare: known-good board, known-good firmware, known-good cable, a different supply.
4. **Change one thing** and re-measure. Keep before/after captures.

## Classic symptoms

| Symptom | Check |
|---|---|
| Random resets | Brown-out (scope the rail at the MCU, trigger on dip), watchdog, ESD, reset pin noise (missing cap/pull) |
| Works on bench, fails in enclosure/field | Temperature, ground loops, cable length/ESD, EMI from motors/radios, mechanical stress on BGA/crystals |
| Peripheral dead | Clock enabled? Pin mux? Supply/enable pin? Chip-select level? Pull-ups present? Logic-analyzer it |
| I2C NACK/hang | Address (7- vs 8-bit), pull-ups and rise time, SDA stuck low (clock out 9 pulses), level mismatch |
| SPI garbage | Mode (CPOL/CPHA), clock too fast for wiring, CS timing, MISO tristate, signal integrity at edges |
| UART garbage | Baud mismatch (clock source accuracy, oversampling), TX/RX swap, levels (RS-232 vs TTL), framing |
| Hot part | Back-powering via IO, wrong orientation, short, oscillating regulator |
| Noise on ADC | Ground return through analog area, switching noise coupling, missing anti-alias, reference noise, sampling at the wrong time |
| Crystal not starting | Load caps wrong, high ESR, drive level, PCB leakage/flux residue, probe loading (measure the buffered output) |

## Firmware-assisted debugging

Toggle a GPIO at code points and scope it with the signal of interest (timing truth); output
internal values on a DAC; use SWO/ITM or RTT for low-overhead logging; read fault registers
before reset (see `mcu-bringup-debug`).

## Safety

Mains and high voltage: isolation transformer, one hand rule, discharge caps (and verify with
a meter), differential probes. Li-ion: current-limit, never short, fireproof container for
abuse tests.

For bench safety on mains and batteries, CAT ratings, isolation, and ESD control, see `electrical-safety`.
For solder-joint inspection, rework and BGA X-ray, see `pcb-manufacturing-assembly`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

The fault is reproduced on demand, the root cause is shown by a measurement that changes when
the fix is applied (before/after captures saved), the fix is confirmed on more than one board
and at the condition extremes that exposed it (temperature, supply, load), and the bring-up
log records expected vs measured values for every rail and clock.
