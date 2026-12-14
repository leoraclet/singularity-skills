---
name: signal-integrity
description: High-speed signal and power integrity on boards — when a trace is a transmission line, impedance control and termination, return paths and reference planes, differential pairs and skew, crosstalk, loss and via stubs at multi-gigabit rates, power-distribution network target impedance and decoupling, and verification with IBIS simulation, TDR, VNA, and eye diagrams. Use when routing DDR, PCIe, USB, Ethernet, MIPI, or fast clocks, choosing terminations, diagnosing ringing, crosstalk, or eye closure, or designing decoupling for FPGAs and processors. Mots-clés FR — intégrité du signal, intégrité de l'alimentation, ligne de transmission, adaptation d'impédance, terminaison, paire différentielle, diaphonie, diagramme de l'œil, DDR, PCIe, réseau de distribution d'alimentation, découplage, rebonds, routage haute vitesse
license: MIT
---

# Signal and Power Integrity

General placement/routing rules are in `pcb-layout`; RF matching in `rf-design`. This skill is
the numbers and analysis behind fast digital links. Follow the chip vendor's layout guide for
each interface first: it encodes their simulations.

## 1. When it matters

Edge rate, not clock frequency, decides. Propagation in FR-4 stripline is ~170 ps/inch
(~6.7 ps/mm); a trace needs transmission-line treatment when its one-way delay exceeds
roughly 1/6-1/4 of the rise time (rules of thumb vary; simulate when close). Knee frequency ≈ 0.5/tr (−3 dB bandwidth ≈ 0.35/tr) sets the bandwidth you must preserve.

## 2. Impedance and termination

- Reflection coefficient `Γ = (ZL − Z0)/(ZL + Z0)`; every impedance change (via, connector,
  stub, width change) reflects.
- Point-to-point: series termination at the driver (R ≈ Z0 − Rdriver). Multi-drop/bus: parallel
  or Thevenin at the far end, or on-die termination (ODT) per the standard.
- Impedance from the fab's field-solver stackup, with tolerance (±10% typical).
- Common targets (confirm in the interface spec or the chip vendor's guide): USB 2.0/3.x
  90 Ω diff; PCIe 85 Ω diff (85-100 Ω accepted by many guides); Ethernet, HDMI, LVDS,
  MIPI D-PHY 100 Ω diff; DDR single-ended 40-50 Ω per the memory vendor; SATA 100 Ω diff.

## 3. Return paths

The return current flows in the reference plane under the trace. Never route over plane splits
or voids; when changing layers between different reference planes, add a stitching via (same
net) or stitching capacitor (different nets) next to the signal via (TI's guide: GND stitching
vias symmetric and within ~200 mil, closer is better). Keep high-speed pairs ≥ ~90 mil from
the edge of their reference plane.

## 4. Differential pairs

Tight, symmetric coupling; match intra-pair length (skew budget from the standard, often a few
ps); match pair-to-pair only as the interface requires. Keep the pair's environment symmetric;
AC-coupling caps placed per spec, with matched footprints (void the plane under large pads to
cut capacitance). Equal via count on both members of a pair.

**Fiber-weave skew**: glass (εr ≈ 6) and resin (εr ≈ 3) under the two traces of a pair can
differ, creating skew that no length tuning fixes. Above ~5 Gb/s on long runs: route pairs at
~10-35° to the weave (or rotate the artwork), or specify spread/flat glass (1067/1078/3313
styles) with the fab.

## 5. Crosstalk

Center-to-center spacing ≥ 3× trace width (3W, i.e. an edge gap of 2W) from aggressors as a starting rule; shorten parallel runs;
stripline has much less far-end crosstalk than microstrip; guard traces only with dense via stitching.

## 6. Multi-gigabit loss

- Dielectric and copper loss grow with frequency: use low-loss laminate (e.g. Megtron-class)
  for long ≥ 10 Gb/s channels, smooth copper, shorter routes.
- Via stubs resonate near `f ≈ c / (4·L_stub·√εeff)`: backdrill or route to the far layer to
  shorten stubs (TI guide: keep stubs < 15 mil, else backdrill; keep the stub resonance well
  above the Nyquist frequency of the data rate). Optimize antipads and via transitions.
- Channel budget from the standard's insertion/return-loss masks; equalization (CTLE/DFE) in
  the SerDes is not unlimited.

## 7. Power integrity

- Target impedance `Z_target = V_rail × ripple% / ΔI_transient` from DC to the frequency where
  the package takes over.
- Bulk caps (low frequency) → MLCC array of several values and small packages (mid) → plane
  capacitance and on-package caps (high). Mounting inductance (via length, pad layout) often
  dominates the cap's own ESL. Watch anti-resonance between cap values; simulate the PDN.
- Account for MLCC DC-bias derating; remote-sense regulators for tight rails.

## 8. Verify

- Pre-layout: IBIS models in a simulator (open: Qucs-S/ngspice, scikit-rf, openEMS, SignalIntegrity
  Python package; commercial: HyperLynx, ADS, SIwave) for topology and termination.
- Post-layout: extracted channels against the standard's masks; PDN impedance vs target.
- Bench: TDR for impedance discontinuities, VNA for S-parameters, scope eye diagrams with
  correct probing (high-bandwidth, short ground) and the interface's compliance tests.

For board-level logic families, fan-out, and setup/hold budgets between chips, see `digital-logic-design`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

Each fast interface follows the vendor guide, impedance and terminations are specified, no
signal crosses a reference-plane gap, the PDN meets target impedance in simulation, and
post-layout simulation or bench compliance shows margin on the eye/loss masks.
