---
name: design-verification
description: Functional verification of digital designs — verification planning, self-checking testbenches, UVM, constrained-random stimulus, scoreboards and reference models, functional and code coverage, cocotb, and debugging failing simulations. Use when writing a testbench, building a UVM environment, planning coverage closure, using cocotb/Verilator/Questa/VCS/Xcelium, or debugging RTL simulation failures. Mots-clés FR — vérification fonctionnelle, banc de test (testbench), UVM, stimuli aléatoires contraints, tableau de bord de vérification (scoreboard), couverture fonctionnelle, plan de vérification, cocotb, simulation RTL, débogage de simulation, validation de conception
license: MIT
---

# Design Verification

The goal is **evidence the design meets its spec**, measured by a verification plan and
coverage, not "the test passed".

## 1. Verification plan (before testbench code)

From the spec, list features → for each: what to check (assertion/scoreboard), stimulus
needed (directed, random, corner cases), coverage points that prove it was exercised. Include
error/illegal cases, reset in the middle of activity, back-pressure, and boundary values
(FIFO full/empty, counter wrap, max burst).

## 2. Testbench architecture

- **Self-checking**: every test decides pass/fail automatically. No waveform-eyeballing as
  the check.
- Structure (UVM or equivalent in cocotb/plain SV): driver (pin-level stimulus from
  transactions) → monitor (passive, rebuilds transactions from pins) → **scoreboard**
  (compares DUT output against a **reference model**) + coverage collector.
- The reference model is written independently from the RTL (from the spec), at transaction
  level: C/C++ via DPI, Python in cocotb, or SV classes. Never derive it from the RTL.
- Protocol checks as SVA bound to interfaces (see `formal-verification`).

## 3. Stimulus

- Constrained-random with seeds; every run logs its seed and is reproducible with it.
- Constraints match the legal space; separately, error-injection tests for illegal space.
- Directed tests for specific corners that random rarely hits; random back-pressure on every
  ready/valid interface.
- Regression: many seeds × tests; track pass rate.

## 4. Coverage closure

- **Functional coverage** (covergroups/cover properties from the plan) + **code coverage**
  (line, branch, toggle, FSM state/transition). Code coverage alone says what ran, not that it
  was checked.
- Analyze holes: unreachable (add exclusion with justification), missing stimulus (adjust
  constraints or add directed test), or a design bug.
- Sign-off criteria defined up front (e.g. 100% functional, ≥95% code with waivers reviewed).

## 5. UVM essentials (where people go wrong)

Use the factory (`type_id::create`) for overridability; config_db for virtual interfaces and
config (typo'd keys fail silently: check `get()` return); objections to control end-of-test
(raise in sequences/test, drain time); TLM analysis ports from monitor to scoreboard;
sequences for stimulus, not drivers; keep the scoreboard tolerant of legal reordering. Avoid
over-engineering small blocks; cocotb or a simple SV testbench may be better. Target IEEE
1800.2-2020 (Accellera 2020.x library); code written against UVM 1.2 may use removed or
deprecated APIs, so compile once without `UVM_ENABLE_DEPRECATED_API` to find them.

## 6. cocotb / Verilator quick path

cocotb (Python) with Icarus/Verilator/commercial simulators; `cocotb.start_soon` for
clock/monitors; `await RisingEdge(dut.clk)`; `cocotb-bus`/`cocotbext-axi` for protocols;
pytest runner for regressions. Write for **cocotb 2.x**: `cocotb.fork`, `@cocotb.coroutine`/
`yield`, `BinaryValue`, `TestFactory`, `TestFailure`/`TestSuccess` are gone (use `async def`,
`LogicArray` with `.to_unsigned()`/`.to_signed()`, `@cocotb.parametrize`, plain `assert`,
`await task` instead of `Join`); `LogicArray` indexes by the HDL-declared range, not MSB-first,
and size mismatches on assignment now raise. Upgrade old benches via 1.9 with deprecation
warnings fixed first. Verilator: fast, 2-state by default (X becomes 0/1: X-propagation bugs
hide; its four-state mode is experimental). Run a 4-state simulator too for reset/X checks.

## 7. Debugging a failing test

1. Rerun with the same seed; confirm deterministic.
2. Find the **first** mismatch (scoreboard message time) and go to that time in waves.
3. Trace the wrong signal backward through the design to the first incorrect value. Is the
   RTL wrong, the reference model wrong, or the spec ambiguous? (Check all three; model bugs
   are common.)
4. Minimize: reproduce with a short directed test, add it to the regression.
5. X-propagation: find the origin of the first X (uninitialized flop, multiple drivers,
   out-of-range index).

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

Verification plan items all have passing checks, coverage meets sign-off criteria with
reviewed waivers, regressions pass across seeds, and each fixed bug has a regression test.
