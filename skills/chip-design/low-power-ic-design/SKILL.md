---
name: low-power-ic-design
description: Low-power digital IC design and power intent — dynamic and leakage power analysis, clock gating, multi-Vt cells, multiple voltage domains with level shifters, power gating with isolation and retention, DVFS, writing and verifying UPF (IEEE 1801) power intent, and power estimation from activity. Use when an ASIC or SoC has a power or battery budget, adding power domains or power gating, writing or debugging UPF, analyzing power reports, or reviewing RTL for power efficiency. Mots-clés FR — faible consommation, conception basse consommation, puissance dynamique, courant de fuite, gating d'horloge, domaines d'alimentation, coupure d'alimentation (power gating), UPF, DVFS, estimation de la consommation, circuit intégré, SoC
license: MIT
---

# Low-Power IC Design

Implementation flow and sign-off are in `asic-implementation`; crossings between power
domains also need `cdc-reset-design` thinking (isolation and resets on power-up).

## 1. Where power goes

- Dynamic: `P = α·C·V²·f` (+ short-circuit). Voltage is the strongest lever (squared).
- Leakage: rises steeply with temperature and at advanced nodes; dominates in standby.
- Estimate with **real activity** (SAIF/VCD/FSDB from representative workloads, including idle);
  vectorless estimates are only for early budgeting.

## 2. Techniques, cheapest first

| Technique | Saves | Cost / risk |
|---|---|---|
| Clock gating (synthesis-inferred ICGs from enables; architectural gating of whole blocks) | Dynamic (clock tree is often 30-50% of dynamic power) | Testability: gating must be controllable in scan mode |
| Operand isolation, avoid needless toggling (hold datapath inputs when invalid) | Dynamic | Small area |
| Memory: banking, light/deep sleep modes, fewer accesses | Dynamic + leakage | Wake latency |
| Multi-Vt (HVT on non-critical paths, LVT only where timing needs it) | Leakage | Timing closure effort |
| Multi-voltage domains (MSV) | Dynamic | Level shifters, more supplies, STA corners |
| Power gating (switch cells, shut off domains) | Leakage in standby | Isolation, retention, rush current, wake latency, verification |
| DVFS | Dynamic, workload-dependent | PMIC/regulator control, characterization at each point |

## 3. Power gating essentials

- **Isolation cells** clamp outputs of an off domain to a known value at the inputs of on
  domains; enable before power-down, release after power-up is stable.
- **Retention** flops (or save/restore to always-on memory) for state that must survive; the
  rest resets on wake.
- **Level shifters** on every crossing between different voltages.
- Switch network sized for IR drop when on and **rush current** on wake (daisy-chained/staggered turn-on).
- Power controller FSM sequence: stop clocks → isolate → save → (assert reset) → power off;
  power on → wait for power-good/ack from the switch chain → release reset → restore →
  de-isolate → restart clocks. Check the retention cells' library spec for whether restore
  must happen with reset held; follow it, and verify the exact order in power-aware sim.

## 4. UPF (IEEE 1801) power intent

Core commands: `create_power_domain`, `create_supply_port`/`create_supply_net`/`connect_supply_net`
(or `create_supply_set`), `create_power_switch`, `set_isolation` + `set_isolation_control`
(or `-isolation_signal`), `set_retention` + `set_retention_control`, `set_level_shifter`,
`add_power_state` (power state table). Keep one UPF that flows through RTL sim, synthesis, PnR,
and sign-off; tool support differs by IEEE 1801 revision (UPF 2.0/2.1 = 1801-2009/2013, 3.0/3.1 =
1801-2015/2018, 4.0 = 1801-2024, free via IEEE GET), so check each tool and pin `upf_version`.
Prefer supply sets and successive refinement (constraint UPF from the IP provider,
configuration UPF from the integrator, implementation UPF last) over flat supply-net UPF.

## 5. Verify power intent

- Static low-power checks (missing isolation/level shifters, wrong supply connections,
  illegal crossings): VC LP, Conformal Low Power, or equivalent.
- Power-aware simulation: corrupt outputs of off domains (X), test every power state transition
  and the sequence order, including resets and retention restore.
- Open flows (OpenROAD/OpenLane) have limited multi-domain/UPF support: confirm before planning power gating there.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

Power is estimated from representative activity and meets budget, every domain crossing has the
right isolation/level-shifting (static check clean), power-aware simulation covers all state
transitions, and rush current and IR drop are signed off.
