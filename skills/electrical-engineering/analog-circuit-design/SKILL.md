---
name: analog-circuit-design
description: Designing and analyzing analog circuits — op-amp stages, filters, references, sensor front-ends, ADC/DAC drive, noise and error budgets, and stability — with SPICE verification. Use when designing an amplifier, filter, sensor interface, current sense, or ADC input stage, choosing an op-amp, analyzing noise or offset errors, or simulating with SPICE/LTspice/ngspice. Mots-clés FR — circuit analogique, amplificateur opérationnel, filtre actif, montage, bruit, tension de décalage (offset), mesure de courant, référence de tension, conditionnement du signal, stabilité, simulation SPICE, dimensionnement
license: MIT
---

# Analog Circuit Design

## Workflow

1. Specify the signal: range, bandwidth, source impedance, required accuracy (absolute,
   relative, linearity), noise floor, output load.
2. Choose topology and parts; compute nominal behavior by hand first.
3. **Error budget**: list offset, gain error, noise, drift, nonlinearity; sum (RSS for
   uncorrelated, worst-case for safety-critical).
4. Simulate (SPICE) including vendor models, tolerances (Monte Carlo), temperature, and
   startup/saturation transients. Hand calc and simulation must agree; investigate if not.
5. Verify on the bench (see `hardware-debugging`).

## Op-amp selection checks (the usual misses)

- **Input common-mode range** and **output swing** at your supply and load. "Rail-to-rail" often
  means within 50-200 mV, and less under load; "RRI" vs "RRO" are different claims. Many
  inputs have a crossover region with offset shift.
- **GBW**: need ≥ ~10-20 × (noise gain × signal bandwidth) for accuracy; noise gain, not
  signal gain, sets bandwidth (inverting gain −1 has noise gain 2).
- **Slew rate** ≥ 2π·f·V_peak (full-power bandwidth).
- **Stability**: decompensated parts need minimum gain; capacitive loads (cables, ADC
  inputs, MOSFET gates) need an isolation resistor (10-100 Ω) or a dedicated stable part.
- Input bias current × source resistance → offset (matters for high-Z sensors: use CMOS/JFET).
- **Max differential input voltage**: many bipolar and some CMOS parts have internal back-to-back
  clamps (often ±0.7 V); large steps or comparator use pull current through them. Check the
  abs-max table, not only the CM range.
- Near radios, motors, or long cables: prefer parts with a specified **EMIRR**; RF rectifies in
  the input stage into a DC offset. Add a small differential/CM RC at the input.
- Datasheet traps: "typical" columns aren't guarantees (design to min/max); test conditions in
  footnotes (supply, load, temperature); absolute maximum ratings aren't operating ratings.

## Noise

- Sum noise sources in V/√Hz, RSS: op-amp e_n, i_n × source impedance, resistor thermal noise
  `√(4kTR)` (≈ 4 nV/√Hz for 1 kΩ at 25 °C), referred to input; integrate over the bandwidth
  (multiply by √(1.57·f_c) for a first-order rolloff). Include 1/f noise below the corner for
  DC-precision work (or use zero-drift amps).
- Keep impedances low in low-noise paths; band-limit to what the signal needs.

## Building blocks: key rules

- **Filters**: Sallen-Key/MFB from a calculator (TI Filter Designer, Analog Filter Wizard).
  Use C0G/NP0 caps (X7R changes with voltage → distortion). Anti-alias before ADCs: attenuate at
  fs − f_signal by enough for your resolution.
- **ADC driving**: the sampling cap kicks back charge; an RC (R ≈ 10-100 Ω, C0G C ≥ ~20× the
  sampling cap, TI Precision Labs method) at the input plus an amplifier that settles within acquisition time to ½ LSB.
  Check the ADC's recommended driver circuit.
- **References**: initial accuracy, tempco (ppm/°C × ΔT), long-term drift, noise; reference
  buffer if the ADC's REF input is dynamic. Ratiometric measurement cancels reference error
  (bridges, potentiometers).
- **Current sensing**: low-side is simple but lifts ground; high-side needs a CM-capable
  amp/INA. Shunt power, Kelvin layout, and tempco of the shunt.
- **Discrete difference amp** CMRR is set by resistor matching: CMRR ≈ (1 + G)/(4·t) for
  tolerance t (0.1%, G = 1 → ~54 dB). For more, use a matched resistor network or an INA.
- **Instrumentation amps** for small differential signals with CM: check CM range vs. gain
  (the "hexagon" plots), and provide a bias path for input currents.
- **Comparators** need hysteresis (positive feedback) to avoid chatter; don't use op-amps as
  comparators unless the datasheet allows it.
- **High-Z / pA inputs** (> ~10 MΩ, electrometers, pH, photodiodes): guard ring around the input
  node driven at the input potential, no solder mask over the guard, washed board (flux leaks
  nA). Board leakage, not the op-amp, usually sets the error.
- **µV-level DC**: dissimilar-metal junctions (connectors, solder, relay contacts) make
  thermocouple EMFs; keep the input pair symmetric and isothermal; use thin-film resistors
  with matched tempco (ratio tempco matters more than absolute).
- Protect inputs from the outside world: series resistor + clamp diodes/TVS within the abs-max
  input current.

## SPICE practice

Use manufacturer models, check the model includes what you need (noise, output swing,
temperature). Run: `.op` (bias points sane?), `.ac` (gain/phase; stability with a loop
gain probe, aim ≥ 45° PM), `.tran` (startup, overload recovery), `.noise`, Monte Carlo and
temperature sweeps. Sanity-check against a hand calc; ngspice/LTspice convergence problems
usually mean an unrealistic circuit (ideal switches, no series R on caps/sources).
LTspice directives, convergence options, model import and Python automation: `ltspice`.

For sensor selection, calibration, uncertainty budgets (GUM), and DAQ hardware, see `sensors-instrumentation`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

Hand analysis, simulation, and the error budget agree with the spec over tolerance and
temperature, with margin; the stage is stable with the real load (≥ 45° phase margin from a
loop-gain probe, or a small-signal step with ≤ ~25% overshoot); input protection keeps fault
current within abs-max; bench noise and offset match the budget within ~2×.
