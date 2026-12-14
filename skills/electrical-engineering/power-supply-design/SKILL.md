---
name: power-supply-design
description: Designing and reviewing power conversion — LDOs, buck/boost/buck-boost converters, isolated supplies, battery charging, power-path, and loop compensation — with the component-sizing equations and thermal checks. Use when designing a power supply or voltage regulator, choosing an inductor/capacitor/MOSFET for a converter, debugging ripple, instability, overheating, or brown-outs, or estimating power budget and battery life. Mots-clés FR — alimentation à découpage, convertisseur DC-DC, régulateur linéaire (LDO), convertisseur abaisseur (buck), convertisseur élévateur (boost), alimentation isolée, inductance, ondulation (ripple), rendement, compensation de boucle, chute de tension, bilan de puissance
license: MIT
---

# Power Supply Design

## 1. Requirements and topology

List: Vin range (min/max incl. transients), Vout and tolerance, I_out max and transient steps,
ripple/noise limit, efficiency target, isolation, size, cost, EMI class.

| Situation | Choice |
|---|---|
| Vin − Vout small, I low (<~300 mA), or noise-critical rail | LDO (check `P = (Vin−Vout)·I`) |
| Vin > Vout, higher current or big drop | Buck (synchronous for efficiency) |
| Vin < Vout | Boost |
| Vin spans Vout (e.g. 1-cell Li-ion → 3.3 V) | Buck-boost, or SEPIC |
| Isolation required | Flyback (<~100 W), forward/LLC above |
| Noise-sensitive load (ADC, RF, PLL) | Switcher + post-LDO or LC filter |

Prefer an integrated converter with a vendor design tool (WEBENCH, LTpowerCAD, MPS designer)
and follow the datasheet's application section; deviate only with a reason.

## 2. LDO checks

Dropout at max load **and max temperature** (min Vin − V_dropout ≥ Vout). Dissipation vs.
θ_JA (board-dependent: assume worse than datasheet). Output cap: value and ESR within the
stability range; ceramic DC-bias derating. PSRR at the frequency you need to reject (falls
sharply above 10-100 kHz; an LDO won't remove MHz switcher ripple well). Quiescent current
for battery devices.

## 3. Buck converter sizing

- Duty `D ≈ Vout/(Vin·η)`. Check **minimum on-time**: `D_min·T_sw = Vout/(Vin_max·f_sw)` must
  exceed the datasheet's t_on(min) (with margin), else the part pulse-skips or drops f_sw;
  likewise max duty / t_off(min) at Vin_min. Large step-down ratios force a lower f_sw.
- Inductor: choose ripple `ΔI_L ≈ 20-40% of I_out` at **max Vin**:
  `L = (Vin_max − Vout)·D/(f_sw·ΔI_L)`. Peak current `I_pk = I_out + ΔI_L/2`; require
  `I_sat ≥ 1.2-1.3 × I_pk` (at the current-limit value if the output can be shorted) and
  I_rms rating ≥ I_out.
- Output cap: ripple `ΔV ≈ ΔI_L/(8·f_sw·C) + ΔI_L·ESR`; size also for load-step
  (`C ≥ ΔI_step·t_response/ΔV_allowed`). Use **effective** capacitance after DC bias.
- Input cap: RMS current `I_rms ≈ I_out·√(D(1−D))` (max at D = 0.5); place in the hot loop.
- **Hot-plug ringing**: low-ESR ceramics on the input plus cable inductance form an
  undamped LC; plugging in a live source can overshoot to ~2× Vin and kill the IC. Add a
  damping bulk cap (electrolytic/polymer with ESR) or series-R damper, or a TVS; test by
  hot-plugging with the real cable.
- **Input filter stability** (Middlebrook): a switcher's input looks like a negative
  resistance `−Vin²/P_in`. The input filter's peak output impedance must stay well below
  `|Z_in| = Vin_min²/P_in` at all frequencies; damp the filter (R-C across the filter cap)
  rather than adding more L. Same check for long supply cables.
- Boost: inductor current = input current (higher); output cap sees pulsed current; the
  RHP zero limits loop bandwidth. Boost has no inherent short-circuit protection (the diode path).

## 4. Loop stability

Target crossover ≤ f_sw/10 (≤ RHP zero/5 for boost/flyback), phase margin ≥ 45° (60° typical),
gain margin ≥ 10 dB. Internally compensated parts constrain L and C ranges: stay inside them;
a feedforward capacitor across the upper feedback resistor is the sanctioned way to add phase
boost on such parts (vendor app note), not changing the inductor out of range.
Verify with a load-step test: ringing/overshoot ~ PM (one clean undershoot, no ringing ≈
PM > 60°), or a Bode measurement (injection resistor + network analyzer).

## 5. Losses and thermal

MOSFET: conduction `I_rms²·R_DS(on)(hot)` + switching `≈ ½·V·I·(t_r+t_f)·f_sw` + gate charge
`Q_g·V_gs·f_sw`. Diode: `V_f·I_avg·(1−D)`. Inductor: DCR·I_rms² + core loss. Check junction
temperatures (see `physical-modeling` thermal model). Higher f_sw → smaller L/C, more
switching loss and EMI.

## 6. Protection and system behavior

Soft-start and inrush · UVLO thresholds (so the supply doesn't chatter on a sagging battery) ·
over-current/short-circuit (hiccup vs. latch) · OVP for loads that can't survive overshoot ·
sequencing/power-good · reverse current when output is held up by another source · behavior at
light load (PFM/skip mode ripple and audible noise vs. forced PWM).

## 7. Battery systems

Capacity derating (temperature, aging, discharge rate, cutoff voltage) · battery life =
usable capacity / **average** current (integrate sleep and active profiles; see
`low-power-embedded`) · Li-ion charge: CC/CV, temperature-qualified (NTC, JEITA), protection
IC (OV/UV/OC) · power-path so the system runs while charging.

## Debugging

| Symptom | Likely cause |
|---|---|
| Output oscillates / ringing on load step | Compensation, out-of-range output cap (ESR, effective C), long FB trace |
| Excess ripple | Low effective C (DC bias), high ESR, scope measurement error (use tip-and-barrel, short ground spring) |
| Hot inductor | Saturation (check I_pk vs I_sat) or high DCR/core loss |
| Resets under load | Input sag: source impedance + inadequate input cap, UVLO hysteresis, inrush |
| EMI fail | Hot-loop area, SW-node copper, missing input filter, inductor orientation/shielding |

Measure ripple with ≤20 MHz bandwidth limit (or as specified) and a short ground spring;
a 15 cm ground lead turns the measurement into an antenna.

Simulating the converter (vendor models, startup, `.meas` efficiency, convergence of
switching circuits) in LTspice: `ltspice`.

Regulatory: safety per the end product (IEC 62368-1 for ICT/AV, IEC 61010-1 lab, IEC 60601-1
medical); external power supplies sold in the EU must meet Ecodesign Regulation (EU)
2019/1782 efficiency and no-load limits (US: DoE Level VI). Verify current versions.
Offline (mains) supplies are lethal on the primary side: bench-test through an isolation
transformer and current-limited source, discharge bulk caps before touching, and never
ground-clip a scope to the primary without differential probes.

For heatsinks, copper and via sizing, airflow, and thermal measurement, see `thermal-management`.
For PV arrays, MPPT charge controllers, and grid-tied or off-grid solar systems, see `solar-energy-systems`.

For supplies powered from a 12/24 V vehicle battery (load dump, cold crank, reverse battery), see `automotive-electronics`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

Calculations cover Vin min/max, load min/max, and temperature with derated parts (effective C,
hot R_DS(on), I_sat at current limit); t_on(min)/t_off(min) limits hold at the extremes; a
load-step and (if possible) Bode measurement show ≥ 45° phase margin; ripple measured with the
correct probing meets spec; hot-plug and short-circuit tests pass; and component temperatures
at max load and ambient are within their ratings.
