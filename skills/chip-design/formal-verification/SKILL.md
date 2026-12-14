---
name: formal-verification
description: SystemVerilog Assertions and formal property verification — writing correct SVA, assume/assert/cover discipline, bounded model checking vs full proofs, SymbiYosys/Jasper/VC Formal flows, and debugging counterexamples. Use when writing assertions or properties, setting up formal verification (SBY, JasperGold, Questa Formal), proving protocol or FSM properties, or debugging a counterexample or vacuous proof. Mots-clés FR — vérification formelle, assertions SVA, preuve de propriétés, model checking, contre-exemple, SymbiYosys, JasperGold, propriété de sûreté, preuve vacueuse, vérification de protocole, machine à états, hypothèses (assume)
license: MIT
---

# Formal Verification and SVA

## SVA writing rules

```systemverilog
default clocking cb @(posedge clk); endclocking
default disable iff (!rst_ni);

// handshake: once valid, hold until ready
a_valid_stable: assert property (valid && !ready |=> valid && $stable(data))
  else $error("valid dropped or data changed before ready");
```

- Every assertion **labeled** with an `$error` message. Concurrent assertions at module scope
  (or in a bound checker module), not inside procedural code.
- `|->` overlapping (same cycle), `|=>` next cycle. Most handshake/latency bugs in SVA are
  using the wrong one.
- `$past` needs a guard on the first cycle after reset (`past_valid` flop) in formal tools
  that start from reset; `$stable`, `$rose`, `$fell` likewise.
- Liveness: prefer **bounded** response (`req |-> ##[1:MAX] ack`). Unbounded `s_eventually`
  needs a liveness engine (SBY `mode live` with `aiger suprove`); BMC and `abc pdr` can't
  prove it.
- Put assertions in a separate module and `bind` it to the RTL; don't clutter RTL.
- Use `assume` only for **environment** behavior (input protocols), and make each assumption
  match a real guarantee of the neighbor block. Over-constraining hides bugs.

## Assume/assert/cover discipline

- **Every assumption gets a cover** showing the legal behavior it allows is still reachable.
- **Cover the interesting scenarios** (FIFO full, back-to-back transfers, each FSM state) to
  prove the environment isn't vacuous. A passing assert with an unreachable antecedent proves
  nothing (vacuity). Check the tool's vacuity reports.
- Assume-guarantee: block A's assertions on an interface become block B's assumptions.

## Proof strategy

- **BMC** (bounded): finds bugs up to depth k; a pass means "no counterexample within k
  cycles" only. Choose k ≥ the design's sequential depth for the property (pipeline length,
  FIFO depth, counter range).
- **Full proof** (k-induction, PDR/IC3): may fail induction with unreachable states. Add helper
  invariants (assertions relating internal state, e.g. FIFO count = wptr − rptr) to strengthen
  it.
- State-space explosion: reduce parameters (FIFO depth 4, data width 2-4 bits: wide data
  rarely matters for control proofs), black-box irrelevant submodules, abstract counters,
  prove per-block then compose.

## Tools

SymbiYosys (`.sby` files: `[options] mode bmc/prove/cover/live`, `depth`; engines `smtbmc`
(k-induction in `prove`, the depth is the induction length), `abc pdr` (prove only, usually
converges where induction needs helper invariants), `aiger suprove` (live); run several
engines in parallel with `[tasks]`); SV support via Yosys/Verific/Slang. Run `sv2v` first if the frontend lacks SV
features. Commercial: JasperGold, VC Formal, Questa Formal (apps for CDC, connectivity, X-prop,
sequential equivalence, register checks).

## Debugging a counterexample

1. Read the trace from cycle 0: is the initial/reset state legal?
2. Find where inputs do something the real environment never would → missing assumption (add
   it **only** if it's a real guarantee, and cover it).
3. Otherwise it's a design bug (or an assertion bug: re-read the property against the spec).
4. Turn the counterexample into a simulation regression test.

## High-value targets

Handshake protocols (stability, no drop/duplicate), FIFO (no overflow/underflow, ordering:
data in = data out), arbiters (mutual exclusion, fairness/no starvation under held requests),
FSMs (no illegal states, no deadlock), counters (no overflow), one-hot invariants, register
interface read-after-write, X-propagation, equivalence between RTL versions after refactor
(sequential equivalence / LEC).

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

Every assertion is proven (or reaches a stated BMC depth ≥ the design's sequential depth),
every assumption and key scenario has a reachable cover, no vacuous passes, and each
counterexample found is fixed and kept as a simulation regression test.
