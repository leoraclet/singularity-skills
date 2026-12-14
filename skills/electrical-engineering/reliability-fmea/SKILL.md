---
name: reliability-fmea
description: Hardware reliability engineering — DFMEA and PFMEA per the AIAG-VDA handbook (action priority instead of RPN), fault tree analysis, reliability prediction and its limits (MTBF, FIDES, SN 29500, IEC 61709, MIL-HDBK-217 obsolescence), component derating rules, physics of failure (electrolytic capacitors, solder fatigue, MLCC cracks, ESD/EOS), HALT/HASS, accelerated life testing (Arrhenius, Peck, Coffin-Manson), test sample sizing, and field data with Weibull analysis. Use when running an FMEA, building a fault tree, computing or questioning an MTBF, setting derating rules, planning HALT or a life test, analysing field returns, or explaining why a board fails after a few years. Mots-clés FR — fiabilité, AMDEC, AMDEC produit, AMDEC process, arbre de défaillances, MTBF, taux de défaillance, FIDES, déverminage, HALT, essai accéléré, loi d'Arrhenius, Weibull, retours terrain, sous-dimensionnement (derating), durée de vie condensateur
license: MIT
---

# Reliability and FMEA

Reliability = probability of performing the function, for a mission profile, for a time.
Write the **mission profile** first: lifetime (years, operating hours), temperature (ambient +
internal rise, cycles per day), humidity, vibration/shock, power cycles, storage. Every number
below is meaningless without it. Safety-integrity metrics built on these numbers belong in
`functional-safety`; thermal design in `thermal-management`.

## 1. FMEA (AIAG-VDA 2019, also IEC 60812:2018)

Seven steps: 1 planning (scope, team, 5T: intent, timing, team, task, tools) · 2 structure
analysis (system, subsystem, component tree) · 3 function analysis (functions and requirements
per element) · 4 failure analysis (failure chain: effect at higher level, mode, cause at lower
level) · 5 risk analysis (current prevention and detection controls, rate S/O/D) · 6
optimization (actions, owner, date, re-rate) · 7 results documentation.

- **Action Priority (AP) replaces RPN.** AP = High/Medium/Low from the S, O, D combination,
  weighted S first, then O, then D. High: must act or justify; Medium: should act; Low: could
  act. RPN (S x O x D) hides severity 9-10 behind low products; do not use it for decisions.
- S is fixed by the effect; only design change lowers it. Lower O by prevention (derating,
  proven design, simulation); lower D by better verification before release, not by "final
  inspection".
- DFMEA causes are design characteristics (wrong rating, missing margin, tolerance stack);
  PFMEA causes are process (wrong part placed, insufficient solder, ESD at station).
- FMEA-MSR (monitoring and system response) supplements DFMEA for diagnostics in operation.
- Link PFMEA to the control plan and to 8D problem solving (`operations-supply-chain`).
- Hold sessions of 2-3 h with a cross-functional team; a solo FMEA filled from a template is theater.

## 2. Fault tree analysis (IEC 61025)

Top event = one undesired system state (from HARA or FMEA). Decompose with AND/OR gates down to
basic events with failure rates and exposure times. Compute **minimal cut sets**: single-event
cut sets are single points of failure. Model common-cause failures explicitly (beta factor).
Use FTA for top-down "how can X happen", FMEA for bottom-up "what does this part's failure do";
they cross-check each other.

## 3. Reliability prediction: use it, do not believe it

- Units: FIT = failures per 1e9 device-hours. Constant-rate model: `R(t) = exp(-λt)`,
  `MTBF = 1/λ`. At t = MTBF only 37% survive. An MTBF of 200,000 h does **not** mean a 23-year
  life: it describes random failures in the flat part of the bathtub, not wear-out.
- Good uses: comparing architectures, spares planning, FMEDA inputs, finding dominant parts.
- Handbooks (verify current edition):

| Source | Status | Use |
|---|---|---|
| MIL-HDBK-217F Notice 2 (1995) | Obsolete parts data, pessimistic, no modern packages | Only when a contract demands it |
| Telcordia SR-332 (Issue 4) | Telecom; can merge lab/field data | Telecom customers |
| SN 29500 (Siemens) / IEC 61709 | Reference failure rates + stress conversion models | Industrial; accepted by ISO 26262 and IEC 61508 |
| FIDES 2022 Edition A | French (IMDR), free; physics-based factors, mission profile, process quality factor | Aerospace/defense/industrial in France; best for mission-profile sensitivity |
| Manufacturer data (FIT at stated conditions, JEDEC HTOL) | Real test data, often low confidence | Convert with Arrhenius to your temperature |

- Field data beats every handbook once you have it.

## 4. Derating rules of thumb (check the customer or ECSS/NASA rule set)

| Part | Derate to (of rating) |
|---|---|
| Ceramic capacitor voltage | 50-80% (and check DC-bias capacitance loss) |
| Aluminium electrolytic | voltage 80%, ripple current 70-80%, life calculated at hot-spot temperature |
| Tantalum MnO2 | voltage 50% (surge failure is short-circuit, can ignite); polymer 80% |
| Resistor power | 50-60%; pulse rating checked separately; thick-film voltage limit |
| Semiconductor junction | Tj at most 80% of Tj(max) in °C or 110-125 °C, whichever is lower |
| MOSFET/diode voltage | 75-80% including spikes |
| Connector contact current | 50-70% at max ambient; plating and mating cycles checked |
| Relay contacts | 50% current for inductive/lamp loads; arc suppression |

Aerospace/space references: NASA EEE-INST-002 and ECSS-Q-ST-30-11C (stricter than above).

## 5. Physics of failure (what actually kills boards)

- **Aluminium electrolytics**: electrolyte dry-out. Life roughly doubles per 10 °C below rated
  temperature: `L = L0 · 2^((T_rated − T_hotspot)/10)`; ripple self-heating counts. End of
  life = ESR up / capacitance down 20-30%. Most common wear-out part in power supplies.
- **Solder fatigue**: CTE mismatch under thermal cycling (Coffin-Manson,
  `N ∝ ΔT^−n`, n about 2-2.5 for SAC solder; Norris-Landzberg adds frequency and T_max).
  Large ceramic packages, QFN/BGA corners, heavy parts under vibration. Mitigate: smaller ΔT,
  underfill/corner bond, compliant leads, IPC-9701 tests.
- **MLCC flex cracks**: board bending at depaneling, screws, connectors; shows as leakage or
  short later. Keep large MLCCs away from edges and screw holes, orient parallel to the bend
  line, use soft-termination or series pairs on supply rails.
- **ESD/EOS**: ESD gives small latent damage (leakage increase, later failure); EOS (over-
  voltage/current from supply transients, hot-plug, inductive kick) gives large melted areas.
  Failure analysis decapsulation distinguishes them; vendors reject EOS warranty claims.
- Others: electromigration and TDDB (ICs at high Tj), tin whiskers (pure tin finishes), CAF and
  dendritic growth (humidity + bias + flux residues), creep corrosion (sulfur environments,
  silver), connector fretting (micromotion), flash memory wear (P/E cycles, retention vs
  temperature), fan bearings, battery aging (`battery-systems`), optocoupler CTR decay, LED
  lumen depreciation.

## 6. Accelerated tests

- **Arrhenius**: `AF = exp[(Ea/k)(1/T_use − 1/T_test)]`, k = 8.617e-5 eV/K, temperatures in
  kelvin. Ea depends on the mechanism (0.3-1.1 eV; 0.7 eV is a common default, state it). Do not
  exceed a temperature that triggers a new mechanism (plastic Tg, electrolyte boiling).
- **Peck** (temperature-humidity-bias, e.g. 85 °C/85% RH, HAST): `AF = (RH_test/RH_use)^n ·
  Arrhenius`, n about 2.7.
- **Coffin-Manson** for thermal cycling (above).
- **Zero-failure sample size** (success run): `n = ln(1 − C)/ln(R)`; R = 90% at C = 90% needs 22
  units with no failure. Demonstrating high reliability needs acceleration or many units.
- **HALT** (design): step-stress cold, hot, fast thermal transitions, 6-DoF repetitive-shock
  vibration, then combined, plus power/voltage margining. Goal: find operating and destruct
  limits and fix weak points; it is not pass/fail and gives no life number.
- **HASS** (production screen): stresses inside HALT limits. Do a proof-of-screen (run 10-20
  HASS cycles on good units) to show the screen removes defects without consuming useful life.
- Burn-in/ESS: only while infant mortality (Weibull β < 1) is observed; stop when data shows none.
- Component qualification references: JEDEC JESD47 (ICs), AEC-Q100/Q200 (`automotive-electronics`).

## 7. Field data and Weibull

1. Collect per failure: serial, ship/install date, failure date, operating hours, failure mode
   after analysis. Record **suspensions** (units still working); ignoring them biases life low.
2. Separate failure modes before fitting; a mixed population gives a meaningless β.
3. Fit 2-parameter Weibull: β < 1 infant mortality (process/screening), β about 1 random,
   β > 1 wear-out (β 2-4 typical for fatigue). Report B10 life with confidence bounds.
4. Fit method: MLE with censoring for field data; rank regression for small complete test
   samples. Fewer than 3-5 failures: use Weibayes with a known β.
5. Track no-fault-found (NFF) rate separately; high NFF means intermittents or a diagnosis gap.
6. Non-parametric check: Kaplan-Meier curve before trusting any model.

## Traps

| Trap | Fix |
|---|---|
| Quoting handbook MTBF as lifetime | State random-failure MTBF and wear-out life (capacitors, fans, solder) separately |
| One Ea for everything | Per-mechanism Ea, stated and justified |
| HALT used as qualification | HALT finds margins; qualification uses defined standard tests |
| Weibull on returns without suspensions | Include the whole shipped population with ages |
| RPN ranking | AIAG-VDA action priority, severity first |
| Derating ignores internal temperature rise | Use measured hot-spot temperatures at max ambient |

Related: `pcb-manufacturing-assembly` (process defects), `datasheet-component-selection`,
`data-analysis-statistics` (censored data), `hardware-debugging` (failure analysis on bench).

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

A mission profile is written; DFMEA/PFMEA follow the 7 steps with AP and every High item has an
owned action; dominant failure contributors are identified (prediction or FTA cut sets) with
the handbook and edition stated; every part meets the chosen derating rules at measured hot-spot
temperatures; wear-out parts have calculated life over the mission; accelerated tests state
mechanism, model, Ea/exponent and acceleration factor; and field data is analysed with
suspensions, per failure mode, with confidence bounds.
