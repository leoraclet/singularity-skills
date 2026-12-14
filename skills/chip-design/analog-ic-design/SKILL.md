---
name: analog-ic-design
description: Transistor-level analog and mixed-signal IC design — gm/ID sizing methodology, amplifiers and OTAs, current mirrors and references, comparators, data converters, PVT/Monte Carlo verification, and layout matching. Use when sizing transistors, designing an OTA, bandgap, LDO, PLL block, or ADC/DAC at circuit level, running Spectre/ngspice/Xyce corner and mismatch simulations, or reviewing analog IC layout. Also for op-amp stability, phase margin, Miller compensation, gain-bandwidth and slow/fast process corners. Mots-clés FR — conception de circuits intégrés analogiques, dimensionnement des transistors, amplificateur OTA, référence bandgap, miroir de courant, comparateur, convertisseur CAN/CNA, simulation Monte-Carlo, coins de process, dessin des masques (layout), appariement, amplificateur opérationnel, ampli-op deux étages, marge de phase, compensation Miller, stabilité, bande passante
license: MIT
---

# Analog IC Design

## Sizing with gm/ID (preferred over square-law hand calcs)

Square-law equations are wrong by large factors in modern short-channel nodes. Use
precomputed lookup tables from the PDK's device models (sweep each device type and L).

- **gm/ID** is the design variable: ~20-25 V⁻¹ weak inversion (efficient, slow), ~10-15
  moderate (good compromise), ~5-8 strong inversion (fast, matching-friendly). Usable range
  roughly 4-24 V⁻¹; the physical ceiling is 1/(n·U_T) ≈ 25-30 V⁻¹ at room temperature, so a
  sizing that asks for more is an error, not an aggressive design.
- Lookup tables must come from the same model files, corner, temperature, and V_DS/V_SB bias
  as the circuit; regenerate them when the PDK release changes.
- Per device: choose L (longer → higher intrinsic gain `gm·ro`, better matching, slower) and
  gm/ID from specs → `ID = gm/(gm/ID)` from the required gm → `W = ID/(ID/W)` from the table.
- Charts per L: gm/ID vs V_ov, ID/W vs gm/ID, f_T vs gm/ID, gm·ro vs gm/ID. Mask non-monotonic
  regions of the curves before inverting the lookup.
- Tools: Python (pygmid-style) or MATLAB lookup scripts against ngspice/Spectre sweeps.

## Topology fundamentals

- **Two-stage Miller OTA**: GBW ≈ gm1/Cc; non-dominant pole gm6/C_L must be ≳ 2-3× GBW for
  ~60° PM; RHP zero from Cc. Kill it with nulling resistor (`Rz ≈ 1/gm6` or larger) or
  indirect compensation.
- Folded cascode / telescopic: higher gain per stage, limited swing; cascodes need headroom
  (count V_DSsat stack vs. supply).
- Fully differential needs **CMFB**. Check its loop stability too.
- Current mirrors: accuracy needs equal V_DS (cascode) and long L; matching ∝ 1/√(WL)
  (Pelgrom: σ(ΔV_T) = A_VT/√(WL)).
- Bandgap: PTAT + CTAT; startup circuit mandatory (zero-current state); curvature; opamp
  offset multiplies into output; trim.
- Comparators: preamp + latch; kickback, offset (calibrate or size), metastability time.
- LDO: pass device size for dropout, loop stability across load range (load pole moves),
  PSRR vs frequency, transient response.

## Verification plan (simulation sign-off)

1. DC operating point: every device in its intended region with margin (V_DS > V_DSsat + 50-
   100 mV), no device near cutoff.
2. AC: gain, GBW, PM (≥ 60° across corners), CMRR, PSRR. Use `stb` analysis (Spectre) or
   Middlebrook/Tian loop-gain probing.
3. Transient: settling, slew, large-signal stability, startup at every supply ramp, power-down.
4. Noise (integrated over band; check sampled kT/C noise sets the minimum capacitor size),
   distortion (THD via PSS/HB or long transient + FFT; coherent sampling, enough cycles).
5. **PVT corners**: process (TT/FF/SS/FS/SF), voltage ±10%, temperature range. Then **Monte
   Carlo** (mismatch + process) ≥ 200 runs for offset/yield; report mean ± 3σ. 200 runs only
   estimates σ to roughly ±10% (95% chi-square interval, ≈ ±1.96/√(2N)); to claim a yield
   directly, size the run count from the failure rate you must resolve: zero fails in N runs
   bounds the fail rate below ≈ 3/N at 95% confidence ("rule of three"), so 3σ-level (0.27%)
   needs ~1,100 clean runs; beyond that use a high-sigma/importance-sampling method. Run
   mismatch-only MC for offset and process+mismatch for spread, and run MC at the worst corner
   too, not only at TT.
6. Post-layout extraction (PEX) and re-run key tests: parasitics shift poles and offsets.

## Layout for matching

Common-centroid and interdigitation for matched pairs/mirrors, same orientation, dummy
devices at array edges, symmetric routing, guard rings around sensitive devices, keep
matched devices away from well edges (WPE) and stress sources (STI/LOD effects), avoid
routing digital lines over analog. Separate analog and digital supplies/grounds with
deliberate substrate strategy. LVS/DRC clean, plus antenna checks.

## Mixed-signal

Behavioral models (Verilog-A/AMS, real-number models in SV) for top-level verification;
verify the digital control interface and power-up sequences; check the models against
transistor-level sims.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

Every device is in its intended region with margin at all corners; AC/stb, transient, noise,
and startup results meet spec across PVT and Monte Carlo (mean ± 3σ inside spec); post-layout
(PEX) re-simulation of the key tests still meets spec; DRC, LVS, and antenna are clean.
