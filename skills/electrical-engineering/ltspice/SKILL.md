---
name: ltspice
description: LTspice expert workflow — .asc/.asy/.net/.raw/.log files, directives .tran/.ac/.dc/.noise/.step/.meas/.param/.lib, convergence fixes, importing vendor SPICE models and .subckt to symbol, behavioural B/E/G sources and Laplace, Monte Carlo and worst-case with mc()/flat()/gauss(), batch and command-line runs (-b, wine on Linux), and Python automation with spicelib/PyLTSpice. Use when simulating a circuit in LTspice, a simulation fails to converge or is slow, adding a manufacturer model, writing .meas/.step sweeps, scripting LTspice runs or parsing .raw files, or porting a deck between LTspice, ngspice and KiCad. Also for timestep too small errors and switching converters. Mots-clés FR — LTspice, simulation de circuit, schéma, analyse transitoire, analyse fréquentielle, non-convergence, modèle SPICE, Monte-Carlo, balayage de paramètres, fichier .raw, automatisation Python, ngspice, simulation électronique, pas de temps trop petit, simulation qui échoue, convertisseur à découpage
license: MIT
---

# LTspice

This skill covers driving the tool. What a good design is lives in `analog-circuit-design`
and `power-supply-design`; fault finding on the bench lives in `hardware-debugging`.

## Version check

- Current line as of Nov 2026: **LTspice 26.1.x** on Windows x64 (26.1.1); macOS and Windows
  ARM64 listed at 26.0.2. Check the installed one with Help > About, or `LTspice.exe -version`
  (24.0.5+). Release notes: `https://ltspice.analog.com/download/updates.txt`.
- Changes that alter results or scripts when moving from XVII/24 to 26:
  - Default integration is **trapezoidal** (since 24.1). Switch to Gear when trap rings.
  - Inductors default to Rser=1 mΩ; 26.0 removed the Settings > Hacks "Rser=0" switch.
    Add `.options thev_induc=1` to get Rser=0 for all inductors as before.
  - **Waveform compression is off by default** in 26.0: exact data, much larger `.raw`.
  - `.savestate`/`.loadstate` (24.1+) and `.tran ... convreport` (26.0) exist; `.meas`
    results also go to an SQLite file (24.1.9+).
  - 26.1 bundles an MCP server for AI tools (see resources).
- Run Tools > Update Components (or `-sync`) after an install so the model library matches.

## Setup for professional use

- Install path (24+): `%LOCALAPPDATA%\Programs\ADI\LTspice\LTspice.exe`; settings in
  `%APPDATA%\LTspice.ini`. Check library and search paths in Settings > Search Paths
  rather than assuming them.
- Keep each project self-contained: `.asc` schematic, local `.asy` symbols, a `models/`
  folder with vendor `.lib`/`.sub` files referenced by **relative** `.lib models/x.lib`.
  Never edit the shipped library; ADI updates overwrite it.
- Version control: commit `.asc`, `.asy`, `.lib/.sub/.mod`, `.plt` (plot setup), and a
  generated `.net` only if CI runs the netlist. Ignore `*.raw`, `*.log`, `*.op.raw`,
  `*.fft`, `*.db`/SQLite outputs and the `.exe.log` files spicelib writes.
- `.asc` is text but diffs are noisy (coordinates). Review the netlist instead:
  `LTspice.exe -netlist x.asc` and diff the `.net`. Check encoding with `file`; older
  files can be UTF-16LE, which git treats as binary unless you set a working-tree encoding.
- One analysis per schematic is cleaner than commenting directives on and off: keep `tb_ac.asc`,
  `tb_tran.asc` that place the same hierarchical block.

## Core workflow

1. **Models first.** Get the vendor model, read its header (what it models: noise, temperature,
   output swing, quiescent current). Attach it (see Models below) and simulate the part alone
   in a vendor test circuit before using it.
2. **`.op`** and read the operating point (Ctrl-click / View > SPICE Error Log). Bias wrong →
   stop here.
3. **`.ac`** for gain/phase and loop stability. Use a loop-gain probe (Middlebrook/Tian
   injection) rather than opening the loop; read phase margin with a cursor or `.meas`.
4. **`.tran`** for startup, steps, overload. Set `maxstep` only where needed for resolution.
5. **`.noise V(out) Vin dec 100 1 10meg`** then integrate: Ctrl-click the trace label gives the
   RMS over the plotted range.
6. **Sweeps**: `.step` over parameters, temperature, and Monte Carlo (below), with `.meas` turning
   every run into numbers.
7. Compare every headline number to a hand calculation. A disagreement of more than ~20% is a
   bug in one of them until explained.

## Directives that matter

```spice
.tran 0 10m 9m 100n startup   ; Tstop=10m, save from 9m, maxstep 100n, ramp supplies
.ac dec 100 1 100meg
.dc V1 0 5 10m                ; nested: .dc V1 0 5 10m V2 0 3 1
.noise V(out) V1 dec 50 10 1meg
.step param Rload list 1 10 100
.step oct param C 1n 1u 3
.step temp -40 125 55
.param Rf=10k Gain={1+Rf/1k}
.func Zc(C,f) {1/(2*pi*f*C)}
.lib models/opa.lib            ; loads only the subckts used
.include models/params.inc     ; pastes the whole file
.four 1k 9 V(out)              ; needs .tran; read THD in the log
.wave out.wav 16 48k V(out)    ; export trace as audio (use a WAV as a source with wavefile=)
.meas TRAN vpp PP V(out) FROM 9m TO 10m
.meas TRAN tr TRIG V(out) VAL=0.1 RISE=1 TARG V(out) VAL=0.9 RISE=1
.meas AC g0 FIND mag(V(out)) AT 10
.meas AC f3db WHEN mag(V(out))=g0/sqrt(2) FALL=1
.meas AC pm FIND 180+ph(V(loop)) WHEN mag(V(loop))=1
```

- `.meas` in `.ac` returns complex values; wrap with `mag()`, `ph()`, `db()` or results look wrong.
- `.four` and FFT accuracy: no compression (`.options plotwinsize=0` on pre-26 builds), a
  small `maxstep`, an integer number of periods after settling, and `numdgt=15` for low THD.
- Plot `.meas` results versus a stepped parameter: open the error log, right-click,
  "Plot .step'ed .meas data".
- Use `**` for power in expressions; `^` handling has changed between builds.

## Models and symbols

- `.lib file` + a symbol whose `Value` (or `SpiceModel`) matches the `.subckt` name.
- Fastest route: open the `.lib` in LTspice, right-click the `.subckt` line, **Create Symbol**.
  The auto-generated symbol's pin order follows the subckt port order; move it into your project
  folder and fix the drawing. Or use a generic symbol (`opamp2`, `nmos`) and set Value to the
  subckt name; then **check the pin order** in the subckt header against the symbol's
  `SpiceOrder` (Symbol editor > View > Pin Table).
- Discrete MOSFETs/diodes as `.model` cards: put them in a `.lib` and set the part's Value to
  the model name; LTspice `VDMOS` cards run in recent ngspice too, but compare a test circuit before trusting them.
- PSpice-encrypted models will not run; use the vendor's LTspice or unencrypted version.
  PSpice syntax (e.g. `VALUE={}`, `TABLE`) usually works; check the error log for
  "unknown parameter" warnings, which are silent since 24.1.8 and hide broken models.

## Behavioural sources and magnetics

- `B1 out 0 V=limit(V(in)*10,0,5)` or `I=...`. Keep expressions smooth: hard `if()` steps
  cause time-step-too-small; use `tanh`, `limit`, or set `tripdv`/`tripdt` on the B-source.
  Add `Rpar` on current-output B-sources.
- `E`/`G` with `Laplace=` for ideal transfer functions:
  `E1 out 0 in 0 Laplace=1/(1+s/(2*pi*1k))`. In `.tran` LTspice computes an impulse response by
  FFT: slow and can be non-causal. Prefer an RLC equivalent for long transients.
- Transformer: draw inductors, add `K1 L1 L2 L3 0.998`. Inductance ratio = turns ratio
  squared. Use k below 1 to model leakage (k=1 hides snubber needs). Every winding needs a DC
  path to ground or the solver reports a floating node. Phasing dots follow the symbol pin.
- Saturating cores: the LTspice nonlinear core (Chan model via inductor `Hc`, `Bs`, `Br`, `A`,
  `Lm`, `N`) is LTspice-only.

## Convergence and speed (in this order)

1. Read the error log: the named node or device is usually the culprit.
2. Add realistic parasitics: `Rser` on voltage sources, capacitors and inductors, `Cpar`
   on inductors, finite rise times on pulses, switch `Ron/Roff` ratio under ~1e9.
3. `.tran ... startup` (ramps sources) or `uic` with `.ic` to skip a DC point that fails.
4. Solver: Control Panel > SPICE, Alternate solver for accuracy/hard circuits, Normal for speed.
   `.options method=gear` to damp trapezoidal ringing.
5. Tolerances for power circuits with large currents: `.options abstol=1n reltol=0.003
   vntol=1u chgtol=1e-12`; `.options gmin=1e-10` for leaky high-impedance nodes; `cshunt=1e-15`
   adds tiny node caps. Loosen one at a time and record why.
6. Diagnose with `.options debugtran` (24.1+) or `convreport` (26.0+) to find which node stalls.
7. Long switching startup: run once with `.savestate`, then `.loadstate` for the steady-state
   experiments.
8. Speed: avoid tiny `maxstep` globally; use `.save V(out) I(L1)` to cut `.raw` size; use
   `.step` over `.param` rather than many separate runs.

## Monte Carlo and worst case

```spice
.param tolR=0.01 tolC=0.05
R1 a b {mc(10k,tolR)}        ; uniform in nominal*(1±tol)
C1 b 0 {100n*(1+flat(tolC))} ; flat(x): uniform in -x..x; gauss(x): normal, sigma x
.step param run 1 500 1
.meas AC fc WHEN mag(V(out))=0.7071 FALL=1
```

Worst case (deterministic, 2^N runs for N toleranced parts):

```spice
.func binary(run,i) {floor(run/(2**i)) - 2*floor(run/(2**(i+1)))}
.func wc(nom,tol,i) {if(run<0, nom, if(binary(run,i), nom*(1+tol), nom*(1-tol)))}
.step param run -1 7 1       ; run=-1 is nominal; 3 parts -> 0..7
R1 a b {wc(10k,0.01,0)}
R2 b c {wc(20k,0.01,1)}
C1 c 0 {wc(10n,0.05,2)}
```

Tolerance the parts that matter (sensitivity first), include op-amp offset via a series
`V` source with `{mc(0,Vos)}`-style parameters, and run temperature as a separate `.step temp`.

## Automation (batch, CLI, Python)

```bat
LTspice.exe -b deck.net            :: batch: writes deck.raw + deck.log, no GUI
LTspice.exe -Run -b circuit.asc    :: netlists then runs the schematic
LTspice.exe -netlist circuit.asc   :: .asc -> .net only (review/diff/CI)
LTspice.exe -b -ascii deck.net     :: text .raw (slow; debugging only)
```

- Linux: run under wine with `Z:` paths (`wine LTspice.exe -b Z:/abs/path/deck.net`). WSL2:
  call the Windows exe directly with `"$(wslpath -w deck.net)"`; faster than wine.
- macOS native build accepts almost no switches (run netlists with `-b`); use wine for full CLI.

Python: **spicelib** (GPL-3.0, supports LTspice, ngspice, Qspice, Xyce); PyLTSpice is now a thin
LTspice wrapper on it. Check `pip show spicelib` (1.6.x in Nov 2026).

```python
from spicelib import SimRunner, SpiceEditor, RawRead
from spicelib.simulators.ltspice_simulator import LTspice
from spicelib.log.ltsteps import LTSpiceLogReader

net = SpiceEditor("tb.net")            # AscEditor("tb.asc") edits schematics
runner = SimRunner(simulator=LTspice, output_folder="out", parallel_sims=4)
for r in ("1k", "2k2", "4k7"):
    net.set_component_value("R1", r)
    net.set_parameters(Vin=5)
    runner.run(net, run_filename=f"tb_R1_{r}.net")
runner.wait_completion()
for raw_path, log_path in runner:
    raw = RawRead(raw_path)
    df = raw.to_dataframe()            # all traces, all steps
    meas = LTSpiceLogReader(log_path)  # .meas results per step
```

- Non-default install or wine: `LTspice.create_from("wine /path/LTspice.exe")`.
- `RawRead.get_trace("V(out)").get_wave(step)`; `get_axis()` for time/frequency; for `.ac`
  the values are complex.
- Toolkit classes `Montecarlo` and `WorstCaseAnalysis` (module `spicelib.sim.tookit`, spelled so)
  generate the runs from Python instead of `.step`.
- CI: run the netlist on a Windows runner or a wine container, assert `.meas` values against
  limits, archive the `.log`. Fail the job on "convergence failed" in the log, not only on exit
  code.

## Integration

- **ngspice / KiCad simulator**: export the `.net`, add `.spiceinit` with
  `set ngbehavior=ltpsa` so ngspice accepts LTspice syntax and models; check `.meas` and B-source
  functions that differ. KiCad's simulator runs ngspice; schematic, layout and its simulator workflow are in `kicad`.
- **Qspice** (also free, from Qorvo) and spicelib share the same Python flow.
- Results to reports: `RawRead.to_csv()`; pandas/matplotlib plots per `.step` with the step
  values from `raw.get_steps()`.

## Traps and fixes

| Symptom | Cause / fix |
|---|---|
| Ripple/THD looks better than bench | Compression or large maxstep; disable compression, set maxstep, check numdgt |
| Results change after upgrade | Trap default, 26.0 dropped the inductor Rser=0 hack (`.options thev_induc=1`), model library update |
| "Time step too small" at a switch edge | Ideal switch/diode, discontinuous B-source; add Ron/Roff, Cpar, smooth expression |
| Subckt runs but pins swapped | Generic symbol SpiceOrder differs from `.subckt` port order |
| Model silently ignored parameters | Warnings since 24.1.8; read the log for "unknown parameter" |
| `.meas` empty | Condition never met in range, or AC complex compare; add `mag()` |
| Monte Carlo parts move together | One `.param` holding `mc()` gives every part using it the same draw; put `mc()` in each component value |
| Laplace source makes .tran crawl | FFT impulse response; replace with RLC network |
| Huge `.raw` files | 26.0 no-compression default; `.save` only needed nodes |
| Batch run hangs in CI | A GUI dialog (missing model, file lock); run `-netlist` first, check log |

## High-value shortcuts

F2 component · F3 wire · F4 net label · F5 delete · F6 copy · F7 move · F8 drag ·
Ctrl+E mirror · Ctrl+R rotate · S spice directive · Alt-click component = power dissipation ·
Ctrl-click trace label = average/RMS · drag on node pair = differential probe.
Verify shortcut assignments in Tools > Control Panel; 26.0.2 added new defaults.

## Licensing and platforms

Freeware (closed source, no cost, ADI terms). Best FOSS alternative: ngspice (with KiCad or
Qucs-S as GUI). Native on Windows and macOS; Linux via wine. On Windows + WSL2 keep projects on
the Windows filesystem so the Windows exe can write the `.raw` beside the netlist.

Simulation is not verification of safety: mains, high-voltage, battery and thermal designs still need bench measurement and the applicable safety tests (`electrical-safety`, `emc-compliance`).

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

The installed version is known and noted with results; the operating point is sane; every
headline number comes from a `.meas` (not a cursor) and agrees with a hand calculation; the
deck runs from the command line without a GUI dialog; tolerance and temperature sweeps (Monte
Carlo or worst case) meet spec with margin; models and symbols are in the project folder with
relative paths and the generated files are git-ignored.
