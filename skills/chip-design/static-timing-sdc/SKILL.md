---
name: static-timing-sdc
description: Static timing analysis and SDC/XDC constraints — clocks, generated clocks, I/O delays, exceptions (false/multicycle/max-delay paths), reading timing reports, and fixing setup/hold violations for ASIC and FPGA. Use when writing or reviewing SDC/XDC constraints, timing fails or WNS/TNS is negative, interpreting a timing report (OpenSTA, PrimeTime, Tempus, Vivado, Quartus), or constraining clock-domain crossings and interfaces. Mots-clés FR — analyse temporelle statique, contraintes de timing, fichier SDC, XDC, horloge, chemins faux (false path), multicycle, violation de setup, violation de hold, marge de timing (slack), rapport de timing, fermeture de timing, PrimeTime, OpenSTA
license: MIT
---

# Static Timing Analysis and Constraints

**Wrong constraints are worse than failing timing**: they produce a "passing" design that fails
in silicon. Constraints are reviewed against the RTL and spec like code.

## Constraint inventory (must exist)

1. Every clock: `create_clock` on ports/PLL outputs with the real period; `create_generated_clock`
   for dividers/muxes (with correct source and division); uncertainty (jitter + margin),
   latency (pre-CTS ASIC), transition.
2. Clock relationships: synchronous by default; `set_clock_groups -asynchronous` (or
   `-physically_exclusive`/`-logically_exclusive` for muxed clocks) for unrelated ones.
3. **Every I/O** constrained: `set_input_delay`/`set_output_delay` relative to the interface
   clock (from the external device's datasheet timing + board delay), or explicitly excepted
   with reason. Unconstrained I/O is unchecked I/O.
4. Drive/load on ports (ASIC): `set_driving_cell`, `set_load`.
5. Operating conditions/corners (ASIC): libs for each PVT corner; OCV/AOCV/POCV derates.

Cross-check (spec + RTL + SDC together): every clock in RTL is constrained; every clock named
in SDC exists; every clock pair has a declared relationship; tool reports of unconstrained
endpoints/no-clock registers are zero (`check_timing`, `report_checks -unconstrained`,
Vivado `check_timing`, `report_methodology`).

## Exceptions: each needs an RTL justification

- `set_false_path`: only for paths that are truly never timed (static config set before use,
  async resets with sync deassert handled elsewhere). **Never** `set_false_path -from
  [all_registers] -to [all_registers]` or wildcard clocks.
- `set_multicycle_path N -setup` for paths with a guaranteed N-cycle enable; **add the hold
  companion** `set_multicycle_path N-1 -hold` (same from/to), otherwise hold is checked at the
  wrong edge and over-fixed or violated.
- CDC: Gray/handshake buses need `set_max_delay -datapath_only <≤ one source period>` (bounds
  skew) rather than a false path. A multicycle on a binary (non-Gray) pointer is a bug.
- Document each exception with a comment pointing to the RTL structure that makes it safe.

## Reading a timing report

Slack = required − arrival. For the worst path: start/end points and clocks (is it the path
you expected? cross-domain?) → data path: cell delays vs. net delays (net-dominated = placement/
fanout/distance; cell-dominated = logic depth) → clock path: skew, uncertainty → exceptions applied.

## Fixing setup violations (in order of preference)

1. Check the constraint is right (wrong period, missing multicycle, false CDC path).
2. Architecture/RTL: pipeline, retime, reduce logic levels, one-hot FSM, precompute, replicate
   high-fanout registers, move late-arriving signals closer to the endpoint.
3. Synthesis/implementation: higher effort, retiming, physical optimization, floorplan (keep
   communicating logic close), upsizing/Vt swap (ASIC), useful skew.

## Fixing hold violations

For same-clock, same-edge paths, hold is independent of clock period: it's about skew and min
delay (opposite-edge, cross-clock, and multicycle paths do depend on the clock waveform). Usually fixed by the tool
(delay insertion) after CTS. Large hold violations indicate a constraint error (missing
`-hold` multicycle, wrong generated clock) or huge skew (clock tree/unbalanced paths), not
something to buffer away.

## FPGA notes (Vivado/Quartus)

Constrain PLL/MMCM input clocks; outputs are auto-derived in Vivado and Quartus Pro
(Quartus Standard/Lite: add `derive_pll_clocks`; add `derive_clock_uncertainty` on Quartus).
Vivado precedence when constraints overlap: clock groups > false path > max/min delay >
multicycle; a clock-group or clock-to-clock false path silently voids a `set_max_delay
-datapath_only` on the same pair (`report_methodology` TIMING-24), so use point-to-point false
paths for the remaining crossings. `set_bus_skew` (independent of that order) bounds Gray and
multi-bit CDC buses. Look at `report_timing_summary`,
`report_clock_interaction` (unsafe/untimed crossings), `report_cdc`. Source-synchronous I/O
needs `-clock_fall`/`-max/-min` delays. Use IOB flops for I/O timing. Don't trust results
with "inter-clock unsafe" or unconstrained warnings.

## Sign-off (ASIC)

All corners (setup at slow, hold at fast + all OCV modes), SI/crosstalk-aware, with
post-route parasitics (SPEF), zero violations or documented waivers, and constraint
review sign-off.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

`check_timing`/`report_methodology` show no unconstrained endpoints, missing clocks, or
overridden exceptions; every exception has an RTL justification comment; setup and hold slack
are ≥ 0 at all corners/modes (post-route parasitics, SI on ASIC); and the constraints were
reviewed against the RTL clock and reset structure.
