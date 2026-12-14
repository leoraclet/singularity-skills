---
name: functional-safety
description: Functional safety engineering for E/E/PE systems — choosing the standard (IEC 61508 SIL, ISO 26262 ASIL, ISO 13849-1 PL and IEC 62061 for machinery, IEC 62304 medical software classes, DO-178C/DO-254 pointers), hazard analysis and risk assessment (HARA), safety goals and requirements, the safety lifecycle, diagnostic coverage and hardware metrics, safe states, watchdogs, redundancy, tool qualification, MISRA, and what an independent assessor expects. Use when a product can hurt someone if its electronics or software fail, when asked for a SIL, ASIL or PL, when writing a safety concept, FMEDA or safety case, or when preparing for a TÜV/exida-style assessment. Mots-clés FR — sécurité fonctionnelle, niveau SIL, ASIL, niveau de performance PL, analyse de risques, HARA, objectif de sécurité, état sûr, chien de garde (watchdog), redondance, couverture de diagnostic, qualification d'outil, MISRA, dossier de sécurité, évaluateur indépendant
license: MIT
---

# Functional Safety

Functional safety = freedom from unacceptable risk caused by **malfunction** of E/E/PE systems.
It is a process and evidence discipline: a SIL/ASIL/PL claim without a lifecycle, traceability
and independent review is worthless. Electrical shock/fire safety is a different topic
(`electrical-safety`); component failure statistics are in `reliability-fmea`.

## 1. Pick the standard first

| Domain | Standard (verify current edition) | Integrity scale |
|---|---|---|
| Generic / no sector standard | IEC 61508:2010 (Ed 3 in final voting late 2026, check) | SIL 1-4 |
| Road vehicles (series production) | ISO 26262:2018 (3rd edition in DIS, expected ~2027) + ISO 21448 SOTIF | QM, ASIL A-D |
| Machinery control systems | ISO 13849-1:2023 or IEC 62061:2021 | PL a-e / SIL 1-3 |
| Process industry SIS | IEC 61511 | SIL 1-4 (SIL 4 avoided) |
| Rail | EN 50716:2023 (software; replaces EN 50128/50657), EN 50126/50129 | SIL 0-4 |
| Airborne | DO-178C/ED-12C (software), DO-254/ED-80 (hardware), ARP4754B, ARP4761A | DAL A-E |
| Medical device software | IEC 62304:2006+A1:2015 (Ed 2 pending ~2027 replaces A/B/C, check) with ISO 14971 | Class A/B/C |
| Household appliance controls | IEC 60730-1 Annex H / IEC 60335-1 clause 19/R | Class A/B/C software |
| Agricultural/forestry | ISO 25119 | AgPL a-e |

Sector standards win over IEC 61508 when one exists. In the EU, machinery falls under
Regulation (EU) 2023/1230 from **20 January 2027** (replaces Directive 2006/42/EC); safety
components and some machine categories in Annex I need notified-body involvement. Check which
harmonised standards are cited in the Official Journal at the time of conformity.

## 2. Hazard analysis and risk assessment (HARA)

1. Define the item/machine: functions, boundaries, operating modes, interfaces, foreseeable misuse.
2. List hazardous events = malfunction x operational situation (HAZOP guide words on each
   function: no, more, less, reverse, early, late, unintended).
3. Rate and derive the integrity level:
   - ISO 26262: Severity S0-S3, Exposure E0-E4, Controllability C0-C3. ASIL D = S3+E4+C3;
     each step down on S, E or C drops one ASIL. Do not lower E by splitting situations finely.
   - ISO 13849-1 risk graph: S1/S2, F1/F2, P1/P2 gives PLr a-e.
   - IEC 62061: severity x (frequency + probability + avoidance) class gives SIL.
   - IEC 61508/61511: risk graph, LOPA, or quantitative tolerable-risk target.
4. Write a **safety goal** per hazard (top-level, technology-free), with the **safe state** and
   the **fault tolerant time interval (FTTI)**: time from fault to hazard.
5. Review HARA with domain experts and operators; it is the most-audited single document.

## 3. Safety requirements and architecture

Safety goal, functional safety requirements (what), technical safety requirements (how,
HW/SW split), HW and SW safety requirements. Each requirement: ID, ASIL/SIL, verification
method, trace up and down. Bidirectional traceability is mandatory, not optional.

Timing budget: `diagnostic test interval + fault reaction time + time to reach safe state < FTTI`.

| Pattern | Use | Watch |
|---|---|---|
| 1oo1 + diagnostics | Low SIL/ASIL with good DC | DC claim must be justified per failure mode |
| 1oo2 (two channels, either trips) | Safety beats availability | Common cause; spurious trips |
| 2oo3 voting | Safety and availability | Voter itself becomes single point |
| Monitor/actuator (doer/checker) | Automotive E-Gas 3-level concept | Monitor needs independent clock/supply |
| Diverse redundancy | Defeat systematic and common-cause faults | Cost; diversity must be real (different team/part/algorithm) |

ASIL decomposition (e.g. D into C(D)+A(D) or B(D)+B(D)) only with demonstrated independence:
dependent failure analysis (DFA) covering shared supply, clock, silicon, software, temperature,
EMI, and freedom from interference (memory partitioning/MPU, timing supervision, E2E-protected
communication).

## 4. Hardware integrity numbers

| SIL | PFH (high demand/continuous, /h) | PFDavg (low demand) |
|---|---|---|
| 1 | 1e-6 to 1e-5 | 1e-2 to 1e-1 |
| 2 | 1e-7 to 1e-6 | 1e-3 to 1e-2 |
| 3 | 1e-8 to 1e-7 | 1e-4 to 1e-3 |
| 4 | 1e-9 to 1e-8 | 1e-5 to 1e-4 |

- IEC 61508 architectural constraints (Route 1H, type B complex parts): SFF 60-90% gives SIL 1
  at HFT 0, SIL 2 at HFT 1; SFF 90-99% gives SIL 2 / SIL 3; SFF of 99% or more gives SIL 3 / SIL 4.
- ISO 26262-5 targets: SPFM at least 90/97/99% and LFM at least 60/80/90% for ASIL B/C/D;
  PMHF below 1e-7/h (ASIL B, C) and 1e-8/h (ASIL D).
- ISO 13849-1: PL d needs about 1e-7 to 1e-6 /h; inputs are Category (B, 1-4), MTTFd per channel
  (low 3-10 y, medium 10-30 y, high 30-100 y), DCavg (none under 60%, low 60-90%, medium 90-99%,
  high 99% and up), and CCF score of at least 65 points for Cat 2-4. Compute with SISTEMA.
- Get these from an **FMEDA**: per component failure modes, distribution (IEC 61709, SN 29500,
  FIDES; see `reliability-fmea`), safe/dangerous, detected/undetected by which diagnostic.

Diagnostic coverage claims need a named mechanism per failure mode: RAM March test / ECC, flash
CRC or ECC, CPU self-test library (vendor STL with safety manual), ADC plausibility against a
second channel, output readback, clock monitoring, supply over/under-voltage monitors. Use the
MCU vendor's safety manual and FMEDA (SafeTI, ST SIL/ASIL packages, Infineon AURIX, NXP SafeAssure);
their assumptions of use become your requirements.

## 5. Safe states and watchdogs

- Define the safe state per goal (de-energize is safe for most machines; **not** for e.g.
  steering, brakes, ventilators, lifts holding loads: there you need fail-operational design).
- Prefer de-energize-to-trip outputs; a dead controller must fail safe.
- Watchdog: external or independently clocked, **windowed** (too early is a fault too), kicked
  only from the main loop after checking program-flow checkpoints or a sequence token, never
  from a timer ISR. Test the watchdog and the trip path at startup. Q&A watchdogs (SBC) for ASIL.
- Latch faults and require a deliberate reset; prevent automatic restart after a trip
  (machinery: restart needs a manual action).
- Emergency stop: stop category 0/1 per IEC 60204-1 and ISO 13850; hardwired or safety-rated,
  never only through standard PLC or MCU logic.

## 6. Software

- Language subset: MISRA C:2025 or MISRA C++:2023 (includes former AUTOSAR C++14 rules) or
  CERT C; record a compliance matrix with every deviation justified and approved.
- Static analysis plus coding-standard checker; for high integrity add abstract interpretation
  (Polyspace, Astrée) or deductive proof (Frama-C, SPARK).
- Structural coverage per level: statement (low), branch (mid), MC/DC (ASIL D, SIL 4 highly
  recommended, DO-178C DAL A required). Coverage measured on requirement-based tests, not ad hoc.
- No dynamic allocation after init, bounded loops and recursion forbidden, defensive range
  checks, stack monitoring, explicit handling of every error return. See `embedded-c-firmware`
  and `firmware-testing`.
- Separate safety and non-safety code physically (MPU/hypervisor/separate core) or treat all
  code at the highest level.

## 7. Tool qualification

| Standard | Classification | Action |
|---|---|---|
| ISO 26262-8 | Tool impact (TI1/TI2) x detection (TD1-TD3) gives TCL1-3 | TCL2/3 need increased confidence: validation, process evaluation, or proven in use |
| IEC 61508-3 | T1 (no output in code), T2 (verification), T3 (generates code) | T2/T3 need evidence (certificate, validation, history) |
| DO-178C / DO-330 | TQL-1 to TQL-5 | Qualification plan and data per TQL |

Compilers are T3/TCL-high: use a certified compiler or qualify via a validation suite, pin the
version, and keep the safety manual's restrictions. Record tool versions in configuration
management.

## 8. What an independent assessor expects

Safety plan (roles, competence, independence level, lifecycle tailoring) · HARA · safety
requirements with traceability · architecture and DFA · FMEDA/FTA with metric calculations ·
safety manual for any SEooC or reused element · verification plan and reports (reviews, tests,
coverage, static analysis) · tool classification/qualification · configuration and change
management (impact analysis per change) · confirmation measures (ISO 26262: confirmation
reviews, audit, functional safety assessment with I0-I3 independence) · safety case
(argument + evidence, GSN notation) · field monitoring and incident process.

Engage the assessor (TÜV SÜD/Rheinland, exida, DEKRA, SGS, Bureau Veritas...) at concept phase,
not at the end; agree the interpretation of tables early.

## Traps

| Trap | Reality |
|---|---|
| "We used a SIL 3 certified MCU, so the product is SIL 3" | Certification covers the element under its safety-manual assumptions; the system still needs its own lifecycle |
| Assigning ASIL/SIL by feel | Traceable HARA with recorded S/E/C or risk-graph rationale |
| Redundancy on one supply, clock or connector | Common-cause failure defeats it; DFA required |
| DC claimed from a generic table | Map each failure mode to a concrete diagnostic and its interval |
| Late safety | Retrofitting a lifecycle costs more than the design; start at concept |
| Cybersecurity ignored | Attacks can cause hazards: link to ISO/SAE 21434 or IEC 62443 (see `automotive-electronics`, `industrial-automation-plc`) |
| Hobby/DIY "safety" circuits on machines others use | Use certified safety relays/PLCs and a competent person; personal liability applies |

Related: `reliability-fmea` (FMEA, FTA, failure rates), `threat-modeling` (security side),
`writing-specs` (requirements quality), `hardware-product-development` (gates and certification).

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

The applicable standard and edition are named; a reviewed HARA gives each safety goal an
integrity level, safe state and FTTI; requirements trace both ways to design and tests;
FMEDA metrics or PL/SIL calculations meet the target with justified DC; the watchdog and trip
paths are tested; software meets the coding standard with deviations recorded and required
coverage achieved; tools are classified; and the safety case lists the evidence an assessor
would ask for, with any gap stated.
