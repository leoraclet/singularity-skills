---
name: cdc-reset-design
description: Clock-domain crossing and reset-domain design and review — synchronizer selection, async FIFOs, handshakes, reconvergence, reset synchronization, and CDC/RDC tool sign-off. Use when signals cross between clocks, designing multi-clock RTL, reviewing CDC lint/Spyglass/Questa CDC reports, designing reset schemes, or debugging metastability or intermittent multi-clock failures. Also for pulses or data lost between two clocks on an FPGA or ASIC. Mots-clés FR — changement de domaine d'horloge, CDC, synchroniseur, FIFO asynchrone, réinitialisation (reset), métastabilité, domaines d'horloge multiples, bascule double, handshake, domaine de reset, conception de circuits numériques, aléa intermittent, impulsions perdues, deux horloges, synchroniser un signal, FPGA
license: MIT
---

# Clock-Domain Crossing and Reset Design

CDC bugs pass simulation (RTL sim has no metastability) and fail in silicon/FPGA
intermittently. They must be prevented **structurally** and verified by CDC tools/review.

## Rules

1. List every clock domain and every crossing signal. Treat clocks as asynchronous unless
   they are provably derived from the same source with a known phase relationship (and
   constrained that way).
2. **Register the signal in the source domain before crossing** (no combinational logic
   driving a synchronizer input; glitches get captured).
3. Choose the synchronizer by signal type:

| Crossing | Structure |
|---|---|
| 1-bit level control | 2-flop synchronizer (3 flops at high frequency or when MTBF demands); mark flops (`ASYNC_REG`/dont_touch), place close |
| Pulse, fast → slow | Toggle synchronizer (toggle flop in source, 2-FF sync, edge detect in dest), or stretch the pulse ≥ 1.5 dest periods. Source pulses must be spaced ≥ ~2-3 dest periods apart, or use a handshake / FIFO; otherwise toggles merge and pulses are lost |
| Multi-bit counter/pointer | Gray code (only one bit changes per increment), then 2-FF sync of each bit |
| Multi-bit data bus | Handshake (req/ack, data stable while req) or MUX-recirculation synchronizer (sync a qualifying valid, sample data held stable) |
| Streaming data | **Async FIFO**: Gray-coded pointers synchronized into the opposite domain; pointers one bit wider than address to distinguish full from empty |
| Reset | Asynchronous assert, synchronous deassert (reset synchronizer per domain) |

4. **Never synchronize bits of a binary bus independently.** Bits arrive in different cycles
   and you capture invalid values.
5. **Reconvergence**: two independently synchronized signals that later combine can be seen
   out of order. Synchronize one qualifier and derive the rest, or use a handshake.
6. Synchronizer outputs are the only signals from the other domain used in the destination
   logic; no tapping the first flop.
7. Don't auto-insert synchronizers when fixing CDC reports: understand the protocol and choose
   the structure; report the violation if unsure.
8. Prefer the vendor/library synchronizer cells or macros (XPM_CDC on AMD, PULP
   `common_cells`, the foundry's sync-flop cell on ASIC) over hand-written flops: they carry
   the attributes, constraints, and CDC-tool recognition with them.
9. MTBF = e^(t_r/τ) / (T_0 · f_clk · f_data): it rises exponentially with resolution time, so
   add a stage (not slack elsewhere) when the computed MTBF is short of the product lifetime ×
   synchronizer count; Quartus and some ASIC flows report it.

## Async FIFO checklist

Depth ≥ burst requirement + synchronization latency (~2-3 cycles each way) · Gray-pointer
conversion registered · full computed in write domain from synchronized read pointer: with
(N+1)-bit Gray pointers, full when the **top two** bits differ and all lower bits match
(`wgray_next == {~rq2_rgray[N:N-1], rq2_rgray[N-2:0]}`); empty in read domain when the next
read Gray pointer equals the synchronized write Gray pointer · conservative
(pessimistic) full/empty is fine; optimistic is a bug · depth a power of 2 (or use special
Gray schemes) · no reading `rdata` when empty.

## Constraints

Multi-bit Gray/handshake crossings need `set_max_delay -datapath_only <≤ one source period>`
to bound skew; in Vivado also (or instead) `set_bus_skew` on the Gray bus (what the XPM_CDC
macros apply); `-datapath_only` drops the hold check on those paths. Do **not** also declare `set_clock_groups -asynchronous` or `set_false_path`
between those clocks: both remove all timing, and in Vivado clock groups override
`set_max_delay`. Use clock groups only for clock pairs whose crossings are all single-bit
synchronizers. See `static-timing-sdc`.

## Reset design

- Each domain gets its own reset synchronizer; deassertion is synchronous to that domain's clock.
- Reset sequencing across domains if logic depends on another domain being out of reset.
- **RDC** (reset-domain crossing): a flop reset asynchronously while its fan-out domain is not in
  reset can cause metastability in the destination. Isolate or sequence resets; run RDC checks.
- Glitch-free reset sources; don't drive reset from combinational logic.
- FPGAs: prefer sync resets or none for datapaths (resets consume routing); check the vendor's
  guidance (Xilinx recommends active-high sync reset).

## Verification

Run structural CDC (Questa CDC, Spyglass CDC, Vivado `report_cdc`, Verilator has limited
checks) and resolve every violation by fixing it or by a **written waiver** naming the protocol
that makes it safe. In Vivado, `report_methodology` flags `set_max_delay` constraints silently
overridden by clock groups or false paths (TIMING-24); treat it as a CDC failure. Simulate with random clock ratios and phases; inject metastability
models (randomized 1-cycle delay on synchronizer outputs) to catch reconvergence bugs. Formal
CDC protocol checks (stable-while-req assertions).

For asynchronous signals, debouncing, and reset supervisors at board level, see `digital-logic-design`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

Every crossing is listed with its structure, the CDC (and RDC) tool reports zero unwaived
violations with each waiver naming its protocol, CDC constraints are not overridden
(`report_methodology` clean on AMD), and each domain has its own reset synchronizer.
