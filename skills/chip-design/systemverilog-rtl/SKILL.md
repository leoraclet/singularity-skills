---
name: systemverilog-rtl
description: Writing synthesizable, lint-clean RTL in SystemVerilog, Verilog, or VHDL — coding rules, FSMs, valid/ready handshakes, parameterization, and the specific mistakes LLMs make in RTL — gated by lint and synthesis. Use when writing or reviewing RTL, designing a module, FSM, FIFO, or bus interface, converting a spec/waveform/truth table to hardware, or fixing lint, latch, or synthesis-simulation mismatch problems. Mots-clés FR — conception RTL, SystemVerilog, Verilog, VHDL, code synthétisable, machine à états (FSM), FIFO, handshake valid/ready, lint, latch involontaire, description matérielle, synthèse logique, circuit numérique, paramétrage
license: MIT
---

# SystemVerilog RTL Design

**Every RTL output goes through lint and synthesis, not just simulation.** Simulation accepts
much that synthesis rejects or builds differently. Minimum gate:
`verilator --lint-only -Wall top.sv` and `yosys -p "read_verilog -sv top.sv; synth -top top"`
(or the project's linter/synth: Verible, Slang `-Weverything`, Spyglass, vendor tools).
Done = zero lint warnings (or each waived with a reason) + clean synthesis + passing tests.

## Core coding rules

- `always_ff @(posedge clk)` for flops, **only `<=`**; `always_comb` for logic, **only `=`**.
  Never mix the two in one block; never assign a variable from two blocks.
- `always_comb`: assign a **default to every output at the top** (avoids latches); `unique
  case`/`priority case` with a `default`. Use `case inside`, not `casex`/`casez` with X.
- `logic` for everything in SV (no `reg`/`wire` confusion); declare before use (Xcelium is
  strict; Verilator/iverilog are not).
- **Explicit widths** on every literal (`8'd0`, `'0` for all-zero fill), and port connections
  width-matched exactly. Turn on width warnings and fix each one.
- Signed arithmetic: mixing signed and unsigned operands makes the **whole expression unsigned**.
  Cast explicitly (`$signed()`), and size intermediate results for growth (sum of two N-bit →
  N+1 bits; product → 2N).
- Named port connections (`.clk(clk)`), never positional; `.*` only if the project allows it.
- Parameters with types and defaults; `localparam` for derived values; `$clog2` for widths
  (watch `$clog2(1) = 0` → zero-width signals).
- No `initial` blocks or delays (`#5`) in synthesizable RTL (FPGA init values are a
  vendor-specific exception); no hierarchical references; no `force`.
- Naming (lowRISC-style): `_i`/`_o` ports, `_n` active-low (combined: `rst_ni`), `_q` flop
  output / `_d` next state, `clk_*`, `rst_*n`.
- Reset: pick one strategy per project (sync or async-assert/sync-deassert); reset every
  control/state flop (valid bits, FSM state, counters); datapath flops may skip reset for area
  if the protocol guarantees they're not used before being written.

## FSMs

Two-process style: `always_ff` for state register, `always_comb` for next-state and outputs,
enum-typed states (`typedef enum logic [1:0] {IDLE, ...} state_e;`), default
`state_d = state_q;`, and a `default` branch to a safe state. Registered outputs when they
drive other modules or pins (glitch-free, better timing).

## Valid/ready handshakes (AXI-stream style)

- Transfer happens when `valid && ready` at a clock edge.
- **`valid` must not depend combinationally on `ready`** (deadlock/combinational loop). `ready`
  may depend on `valid`.
- Once `valid` is asserted, data and valid **hold stable until accepted** (no retracting).
- No data dropped or duplicated during stalls: test with random back-pressure.
- Skid buffer / register slice to break long `ready` paths. Response tags wide enough for
  the maximum outstanding requests.

## Known LLM failure modes in RTL (check each)

1. Assigning a `wire`/net inside `always`, or a `reg` with `assign` (Verilog-2001). Use `logic`.
2. Bit-select/slice errors: out-of-range indices (`g[0]` on a `[3:1]` vector), reversed slice
   direction vs. declaration, `in[1:0]` read as an arithmetic sum.
3. Blocking `=` in sequential logic or `<=` in combinational; incomplete sensitivity lists in
   Verilog `always @(...)` (use `always_comb`/`@*`).
4. Unintended latches from missing defaults/else branches.
5. Spec misreads: "any edge" vs. rising edge, level- vs. edge-sensitive enables, active-low
   polarity, off-by-one in counters ("count to N" = N or N+1 cycles?), left/right neighbor
   wraparound in shift/cellular logic, reset value of outputs.
6. Truncating a long case statement or "…" placeholders. Write every case.
7. `generate for` vs. procedural `for` confusion; genvar misuse.
8. Redeclared or undeclared signals (implicit nets: put `` `default_nettype none `` at file top).

9. Mixing `<=` with blocking `=` to model a "temporary" in `always_ff`, or using `=` to
   assign a value read by another `always_ff` (race between blocks: the result depends on
   simulator scheduling). Temporaries belong in `always_comb`.
10. `unique`/`priority` added to silence lint when the cases are not actually exclusive or
    complete: synthesis uses them as don't-care hints and the netlist then differs from RTL
    sim. Only add them when true, and keep the simulator's violation warnings on.

For K-maps, waveforms, and state diagrams in a spec: **first transcribe them into an explicit
truth table / state-transition table**, then write RTL from the table. When a simulation
fails, find the **earliest failing cycle** and the first wrong signal there before editing.

## Microarchitecture habits

Pipeline when the critical path exceeds the clock budget (count logic levels; FPGA ~5-8
LUT levels per cycle at moderate clocks); retime by moving logic across flops; use
`always_ff` enable signals rather than gated clocks; never generate clocks from logic (use
clock enables, or a proper clock generator/PLL and constraints). Clock domain crossings:
see `cdc-reset-design`.

## VHDL equivalents

`numeric_std` only (never `std_logic_arith`); `rising_edge(clk)`; complete sensitivity lists
or `process(all)` (VHDL-2008); defaults at the top of combinational processes; `unsigned`/
`signed` types for arithmetic.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

Lint is clean (each waiver has a reason), synthesis reports no latches, unexpected
multi-driven nets, or width truncations, every FSM has a reachable default/recovery path, and
tests pass in a 4-state simulator, including reset and random back-pressure.
