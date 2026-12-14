---
name: sensors-instrumentation
description: Choosing, conditioning, and calibrating sensors and building measurement systems — temperature (thermistor, RTD, thermocouple, digital ICs), strain gauges and load cells, pressure, IMUs, current and voltage sensing, light, and distance; excitation and bridge circuits, ADC selection and anti-aliasing, 4-20 mA loops, calibration and traceability, uncertainty budgets per the GUM, and DAQ hardware and software (NI-DAQmx, LabJack, PyVISA, PyMeasure). Use when selecting a sensor for a quantity, wiring a load cell or thermocouple, picking an ADC or DAQ device, writing an uncertainty budget, calibrating an instrument, or debugging noisy, drifting, or offset sensor readings. Mots-clés FR — capteur, instrumentation, mesure, thermocouple, sonde PT100, jauge de contrainte, cellule de charge, boucle 4-20 mA, étalonnage, calibration, incertitude de mesure, acquisition de données, conditionnement du signal, convertisseur analogique-numérique, dérive
license: MIT
---

# Sensors and Instrumentation

Amplifier, filter and noise design of the front-end: `analog-circuit-design`. Digital filtering
and spectra: `signal-processing`. Sensor buses (I2C/SPI): `embedded-protocols`. Bench probing:
`hardware-debugging`.

## 1. Requirements before parts

Write: quantity and range (incl. overload), required **accuracy** (not resolution), bandwidth or
sample rate, environment (temperature span, vibration, EMI, wet), distance sensor-to-electronics,
isolation, lifetime and recalibration interval, budget. Accuracy target drives everything:
size the sensor + electronics error to ≤ ~1/3 of it (leave room for installation errors).

## 2. Sensor choice by quantity

**Temperature**

| Sensor | Range / accuracy (typical) | Use when | Traps |
|---|---|---|---|
| Digital IC (TMP117, MCP9808, Sensirion SHT4x) | −40..125 °C, ±0.1-0.5 °C | Board/air temperature, no analog design | Measures its own die: self-heating, board heat, slow to air |
| NTC thermistor (10 kΩ, β ≈ 3435-3950) | −40..150 °C, ±0.1-1 °C over narrow span | Cheap, high sensitivity, battery chargers | Strongly nonlinear: use Steinhart-Hart or a table, not β over a wide span |
| RTD Pt100/Pt1000 (IEC 60751) | −200..600 °C; class A ±(0.15 + 0.002·\|t\|) °C | Process, lab, wide range with accuracy | Lead resistance: 3- or 4-wire; self-heating (≤ 1 mA for Pt100, ≤ 0.3 mA for Pt1000) |
| Thermocouple (type K, T, N; IEC 60584) | up to ~1250 °C (K); ±1-2.5 °C standard limits | High temperature, small, fast, rugged | ~41 µV/°C (K): needs cold-junction compensation and µV-clean wiring; same-alloy extension wire only |

Thermocouple: use a dedicated IC (MAX31856, ADS1118, LTC2983) that does CJC and linearization
(NIST ITS-90 polynomials); keep the CJC sensor isothermal with the terminal block.

**Force and strain**: foil strain gauges in a Wheatstone bridge; load cells output ~1-3 mV/V
at full scale (so 10 V excitation → 10-30 mV). Drive the bridge **ratiometrically** (ADC
reference = bridge excitation) so excitation drift cancels; 6-wire cells with sense lines on
long cables. ADC: 24-bit delta-sigma with PGA (ADS1220/ADS1232/AD7124; HX711 for hobby
scales: 10/80 SPS, no reference input other than excitation). Creep, temperature and
mounting (off-axis loads) dominate errors beyond the ADC.

**Pressure**: piezoresistive bridge die (raw, needs compensation), compensated digital barometers
(BMP390/BMP585 class, Pa-level relative resolution, abs. accuracy much worse), industrial
transmitters (4-20 mA, 0.1-0.5% FS). Specify gauge vs absolute vs differential, and media
compatibility.

**IMU**: MEMS accel + gyro (ST LSM6DSx, Bosch BMI270, TDK ICM-426xx class). Gyro bias drifts:
integrate with sensor fusion; characterize with Allan variance. Mount rigidly near the center
of rotation, decouple from vibration, configure the on-chip low-pass filter below fs/2.
Calibrate accel offsets with the 6-position method; magnetometer hard/soft iron in its
final enclosure.

**Current**: shunt + current-sense amp (cheapest, accurate, not isolated; Kelvin connect,
tempco of shunt); Hall-effect ICs (isolated, offset and drift 0.5-2%); fluxgate/closed-loop
modules (DC accurate, isolated); current transformer (AC only); Rogowski (AC, large currents).
Mains-side sensing requires an isolated sensor and the rules in `electrical-safety`.

**Voltage**: divider into ADC (high-voltage dividers: resistor voltage rating and creepage);
isolated amplifiers (AMC1311/ACPL-C87 class) for mains or floating measurements.

**Light**: photodiode in photovoltaic mode + TIA for linearity and speed; integrated ambient
light sensors (lux, I2C) for UI; check spectral response vs your source (LEDs, IR).

**Distance**: ultrasonic (cm-m, soft targets fail, temperature affects speed of sound: 0.17%/°C);
IR triangulation (short, color-dependent); ToF laser (VL53Lx class, cm to a few m, sunlight
degrades); LiDAR for long range; capacitive/inductive/LVDT for µm-mm industrial gaps.

## 3. Signal conditioning checklist

- Excitation: constant current for RTDs (or ratiometric with reference resistor), constant
  voltage ratiometric for bridges. Bridge excitation current × resistance = self-heating.
- Long cables: differential or 4-20 mA (250 Ω burden → 1-5 V; detect under 3.6 mA as fault per
  NAMUR NE 43), twisted pair, shield grounded at one end (the measurement end) for low
  frequency, input protection (TVS, series R) at the connector.
- Ground loops: one ground reference per sensor; isolated DAQ or isolated amp when sensor and
  DAQ grounds differ by more than the input common-mode range.
- Offsets in µV circuits from thermal EMFs: symmetric, isothermal wiring; chopper or
  excitation reversal for bridges.

## 4. ADC and anti-aliasing

| Need | ADC type |
|---|---|
| DC/slow (temperature, weight, pressure), high resolution | Delta-sigma 24-bit; pick a data rate with 50/60 Hz notch rejection (e.g. 10-20 SPS sinc filter settings) |
| Multiplexed channels, kHz-MHz, waveforms | SAR 12-18 bit |
| Vibration/audio | Delta-sigma audio/vibration ADC with built-in digital AA filter |

- Resolution is not accuracy: ENOB = (SINAD − 1.76)/6.02; noise-free bits from the datasheet
  noise table at your data rate and gain.
- SAR: analog anti-alias filter must attenuate content above fs/2 to below 1 LSB (or your noise
  floor); combine with the ADC-driver RC (`analog-circuit-design`). Delta-sigma
  oversampling relaxes it to a simple RC, but check the modulator-rate alias band.
- Multiplexed inputs: settling after channel switch (source impedance × sampling cap),
  and delta-sigma digital-filter settling (conversions lost after a channel change).
- Sample at ≥ 2.5-10× the highest frequency of interest; for control loops see `control-systems`.

## 5. Calibration and traceability

1. Calibrate the whole chain (sensor + cable + electronics) where practical, at ≥ 3 points
   across the range (zero, mid, span), more if nonlinear; fit and keep the residuals.
2. Use references traceable to national standards: an ISO/IEC 17025 accredited calibration
   (in France COFRAC-accredited labs; LNE is the national metrology institute), with
   certificate giving value and expanded uncertainty.
3. Record: date, reference IDs and their certificates, environmental conditions, as-found and
   as-left data, coefficients, next due date. Store coefficients with the device serial.
4. Recalibrate on an interval set by drift history (start at 12 months), after shock or repair,
   and check with a quick field verification (ice point 0 °C, known mass) between calibrations.

## 6. Uncertainty budget (GUM, JCGM 100)

Current set (BIPM GUMsuite:2026): JCGM 100:2008 with Amd.1:2026 (nonlinear models), GUM-1:2023
(introduction), GUM-6:2020 (building the measurement model), JCGM 106 for pass/fail decisions.

1. Model: `y = f(x1, x2, ...)` including corrections (CJC, lead resistance, reference).
2. For each input, standard uncertainty u(xi):
   - Type A: repeated readings, `u = s/√n`.
   - Type B: cal certificate `U/k`; spec limit ±a with no other info → rectangular `a/√3`;
     resolution of a display with step d → `d/√12`; triangular `a/√6`.
3. Sensitivity coefficients `ci = ∂f/∂xi` (or numerically by perturbing each input).
4. Combined `u_c = √(Σ (ci·u(xi))²)` (add covariance terms for correlated inputs, e.g. same
   reference used twice).
5. Expanded `U = k·u_c` with k = 2 (~95% for near-normal); state as `y ± U (k = 2)`.
6. Check the budget: the largest 1-2 terms usually dominate; reduce those, ignore the rest.
   Monte Carlo (JCGM 101, NIST Uncertainty Machine) when the model is strongly nonlinear.

Present the budget as a table: source, value, distribution, divisor, u, ci, ci·u, % of total.

## 7. DAQ hardware and software

| Budget / need | Hardware |
|---|---|
| Hobby, few slow channels | MCU + external ADC (ADS1115, ADS1220, HX711, MAX31856) logging to SD or USB serial |
| Lab, tens of channels, kHz | LabJack T-series, MCC (Measurement Computing), Digilent Analog Discovery |
| Industrial / synchronized / high channel count | NI CompactDAQ or PXI, Dewesoft, HBK QuantumX |
| Instruments (DMM, SMU, scopes) | SCPI over USB/LAN/GPIB with VISA |

Software: Python first (`nidaqmx`, LabJack `ljm`, `pyvisa`, `pymeasure` for instrument
procedures), `uncertainties` package for propagation. Log raw values plus timestamps,
channel config, calibration coefficients, and units; store in CSV/Parquet/HDF5 with metadata;
never log only the converted value. Timestamps from one clock; record sample-rate actuals.

## Traps

| Symptom | Likely cause |
|---|---|
| Thermocouple reads room temperature or jumps when touched | Open junction, wrong extension wire, CJC not isothermal |
| RTD reads high by a few °C | 2-wire lead resistance (0.39 Ω/°C for Pt100), or self-heating |
| Load cell drifts over minutes | Creep, thermal gradient across bridge, excitation not ratiometric |
| 50 Hz on every reading | Ground loop, unshielded high-impedance input, data rate without mains notch |
| Digital temp sensor reads 5-10 °C high | Board self-heating; isolate it thermally (slots, remote probe) |
| IMU heading wanders | Gyro bias integration; magnetometer not calibrated in final assembly |
| "24-bit" ADC gives 16 stable bits | That is its noise-free resolution at that rate/gain; read the noise table |

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

The sensor and ADC meet the accuracy target with a written uncertainty budget (k = 2) whose
dominant terms are identified; the chain is calibrated against traceable references with as-
found/as-left records and an interval; anti-aliasing and mains rejection are verified with a
real input; long-cable, grounding and protection measures are in place; and the DAQ logs raw
data with timestamps, configuration, calibration coefficients and units.
