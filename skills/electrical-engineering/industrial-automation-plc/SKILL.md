---
name: industrial-automation-plc
description: Industrial automation with PLCs — IEC 61131-3 languages (ST, LD, FBD, SFC), platforms (Siemens TIA Portal S7-1200/1500, Schneider, Rockwell, Beckhoff TwinCAT, CODESYS, OpenPLC), I/O and panel wiring, fieldbuses (Modbus RTU/TCP, Profinet, EtherCAT, EtherNet/IP, CANopen, IO-Link), OPC UA, SCADA/HMI, PackML and ISA-88, version control and testing of PLC code, safety PLCs, and IEC 62443 OT security. Use when writing or reviewing PLC programs, choosing a PLC or fieldbus, wiring sensors and actuators to a controller, connecting PLCs to SCADA, MES or Python, commissioning a machine, or securing an industrial network. Mots-clés FR — automate programmable, automatisme industriel, programmation automate, langage ladder, texte structuré, Grafcet, TIA Portal, supervision SCADA, IHM, bus de terrain, Modbus, Profinet, OPC UA, armoire électrique, cybersécurité industrielle
license: MIT
---

# Industrial Automation and PLCs

A PLC program controls physical energy: a wrong download can crush, burn or flood. Never
download or force outputs on a live machine without knowing what moves, having people clear,
and following the site's lockout/tagout (consignation) and change procedure. Electrical work in
cabinets in France needs the right habilitation électrique (NF C 18-510) and, for machines, the
safety chain is designed per `functional-safety`, not in standard PLC logic.

## 1. Choose the platform

| Situation | Choice |
|---|---|
| European factory, plant standard is Siemens | S7-1200 (small) / S7-1500 in TIA Portal (V21 since Nov 2025, V21.1 announced Nov 2026, check) |
| North American plant | Rockwell ControlLogix/CompactLogix, Studio 5000 |
| PC-based, motion-heavy, fast cycles | Beckhoff TwinCAT 3 + EtherCAT |
| Multi-vendor hardware, one IDE | CODESYS V3.5 (WAGO, Festo, ifm, Schneider Machine Expert, many others) |
| Schneider plant | M580 in EcoStruxure Control Expert; M241/M262 in Machine Expert (CODESYS-based) |
| Learning, labs, hobby, non-critical | OpenPLC (v3 archived in 2026; use the new openplc-runtime and openplc-editor), CODESYS Control for Raspberry Pi (time-limited demo without license) |
| Distributed event-driven control (IEC 61499) | Eclipse 4diac |

The customer's plant standard (vendor, library, naming, HMI style) overrides personal taste.
Check I/O count with 20-30% spare, cycle time, motion axes, safety (F-CPU), communication ports,
and lifecycle/spares availability (avoid parts announced end-of-life).

## 2. Language per task (IEC 61131-3:2025, edition 4)

| Language | Use for |
|---|---|
| ST (Structured Text) | Calculations, data handling, state machines, communication, loops; diffs cleanly in git |
| LD (Ladder) | Discrete interlocks and permissives that maintenance electricians troubleshoot online |
| FBD | Continuous/process control, signal flow (PID, scaling, alarms) |
| SFC | Sequences with steps and transitions (maps to French Grafcet, IEC 60848) |
| IL | Deprecated in the 2013 edition and dropped in edition 4 (see its Annex B); do not start new code in it |

Edition 4 (2025) adds UTF-8 strings (`USTRING`, `UCHAR`); the 2013 edition added OOP (methods, interfaces). Vendor
support varies, so check what your IDE implements.

## 3. Program structure rules

- Understand the scan: read inputs, execute, write outputs. Write each output in **one** place;
  multiple writes mean the last one wins silently.
- Model each machine unit as an explicit state machine (enum state + `CASE`), with timeouts on
  every waiting state and a fault state. Avoid scattered set/reset latches.
- Separate layers: I/O mapping (raw to engineering units, one place), device function blocks
  (motor, valve, axis with feedback-timeout alarms), unit/sequence logic, HMI/SCADA interface.
- Use edge detection (`R_TRIG`) for commands, debounce inputs, handle the first scan and power
  return explicitly (what restarts automatically, what needs operator reset).
- Retain only what must survive power loss; know where retentive data lives on each platform.
- Name tags consistently (plant standard or ISA-5.1 style), comment units and signal sense
  (e.g. `Valve01_Closed_FB : BOOL; // TRUE = closed, NC limit switch`).
- Fail-safe signal sense: stop buttons, limit switches for safety-relevant positions and
  wire-break-sensitive signals use NC contacts (TRUE = healthy).
- Task configuration: fast cyclic task for motion/critical I/O, slower for process/comms;
  watch cycle-time and overrun diagnostics.

## 4. I/O and wiring

- 24 V DC control; in Europe PNP (sourcing) sensors are the norm, check input card type.
  3-wire sensors need supply + signal; 2-wire sensors leak current (check card off-state threshold).
- Analog 4-20 mA: live zero gives wire-break detection; use NAMUR NE43 limits (below 3.6 mA or
  above 21 mA = fault). Shield grounded at one end (cabinet), separate from power cables.
- Outputs: transistor for frequent switching, relay for mixed voltages; flyback diode/RC on DC
  coils; check lamp/capacitive inrush; fuse per output group; separate supply for outputs so
  e-stop can cut actuator power.
- IEC 60204-1 wire colours: black power circuits, red AC control, blue DC control, orange for
  interlock circuits fed from an external source, green-yellow PE, light blue neutral.
- Cabinet: segregate power and signal ducts, EMC-correct VFD cabling (shielded motor cable,
  360° clamps), 20% spare terminals, documented terminal plan (EPLAN or QElectroTech).
  Mains and arc hazards: `electrical-safety`; drives: `motor-control-drives`.

## 5. Fieldbuses

| Bus | Where | Key traps |
|---|---|---|
| Modbus RTU (RS-485) | Meters, VFDs, simple devices | 0- vs 1-based addresses (40001 = holding register 0), 32-bit word order, termination and bias (`embedded-protocols`) |
| Modbus TCP (port 502) | Same, over Ethernet | No authentication; one transaction at a time on many devices; timeouts |
| Profinet RT/IRT | Siemens world | Device names set by DCP must match project; GSDML version; IRT needs topology |
| EtherCAT | Beckhoff, motion, fast I/O | ESI files; distributed clocks; line topology order matters; open masters SOEM/IgH |
| EtherNet/IP (CIP) | Rockwell world | RPI settings, EDS files, multicast flooding without IGMP snooping |
| CANopen (CiA 301) | Drives, mobile machines | Node IDs, PDO mapping, heartbeat/NMT states, EDS files |
| IO-Link | Smart sensors (point-to-point) | IODD files; master port class A/B |

Use a managed industrial switch, keep fieldbus traffic off office VLANs, and capture with
Wireshark (Profinet, EtherCAT, Modbus, CIP dissectors) when diagnosing (`wireshark`).

## 6. OPC UA, SCADA, MES and IT links

- OPC UA is the default vertical interface: browse the address space with UaExpert; prefer
  companion specifications (PackML, machinery, robotics) over ad hoc tags; security mode
  SignAndEncrypt with managed certificates, never "None" outside a lab.
- Python/IT access: `asyncua` (opcua-asyncio), `pymodbus`, `python-snap7` for S7 (needs PUT/GET
  enabled, a security weakening). Read-only by default; writes go through an interlocked
  command interface in the PLC, never to raw outputs.
- SCADA/HMI: Ignition (paid, free maker edition), WinCC Unified, FUXA (MIT), Node-RED dashboards
  for small jobs. Design per ISA-101 (grey background, colour only for abnormal) and alarms per
  ISA-18.2 / IEC 62682 (every alarm needs an operator action; target under 1 alarm per 10 min
  per operator in steady state).
- Batch and packaging: ISA-88 (procedural and physical model), PackML (ISA-TR88.00.02) state
  machine and PackTags for packaging lines; ISA-95 for MES/ERP boundaries.

## 7. Version control, testing, commissioning

- Text export to git: TIA Portal V21 has a git-friendly export (or Openness API / SIMATIC AX
  for an IDE-centric flow), TwinCAT 3 projects are XML files under git natively, CODESYS via its
  Git add-on, Rockwell via L5X export. Commit before every download; tag what is running.
- Always compare online versus offline before download; an upload from the running PLC is the
  truth when in doubt. Keep a dated backup of every controller, HMI and drive parameter set.
- Unit tests: TcUnit (TwinCAT), CODESYS Test Manager or a framework of your own on ST FBs.
- Simulate before site: PLCSIM / PLCSIM Advanced, TwinCAT user-mode runtime, CODESYS soft PLC,
  Factory I/O or a plant model for virtual commissioning.
- Commissioning order: I/O check sheet (every point, both states, with signal and tag
  confirmed), safety functions validated and recorded, then dry runs, then product. FAT at the
  integrator, SAT on site, signed punch list.

## 8. Safety PLCs

Safety functions run in safety-rated hardware and certified logic: Siemens F-CPU with Safety
Advanced (PROFIsafe), Rockwell GuardLogix (CIP Safety), Beckhoff TwinSAFE (FSoE), Pilz PNOZmulti,
or safety relays for small machines. Safety program changes require revalidation of the
affected functions and a recorded checksum/signature. Required PL/SIL comes from the risk
assessment (`functional-safety`).

## 9. OT security (IEC 62443)

- Model zones and conduits; assign target security levels (SL 1-4) per zone (62443-3-2), apply
  system requirements (62443-3-3); suppliers follow 62443-4-1 secure development, components
  62443-4-2.
- Baseline: no PLC, HMI or VNC reachable from the internet (Shodan finds them); IT/OT DMZ;
  remote access via a jump host or vendor gateway with MFA and session approval; disable unused
  services (web server, PUT/GET, FTP); set CPU access protection passwords; know-how protection
  is not security; patch firmware per vendor advisories; offline backups.
- Monitor advisories (CISA ICS, vendor PSIRTs); France: ANSSI ICS guides and classification
  method; EU NIS2 for essential/important entities, Cyber Resilience Act for products with
  digital elements (check current application dates). See `threat-modeling`, `network-engineering`.

## Traps

| Trap | Fix |
|---|---|
| Forcing I/O to "test quickly" on a live line | Plan, clear people, remove forces, record |
| Same output written in two routines | One owner per output |
| Waiting step without timeout | Every wait has a timeout to a fault state with an alarm |
| E-stop only as a PLC input | Hardwired or safety-rated stop circuit |
| Modbus values look like garbage | Check offset by one, word swap, signed vs unsigned, scaling |
| Project on one laptop | Git plus controller backups, tagged releases |
| Opening PUT/GET or Modbus writes to IT for a dashboard | Read-only gateway (OPC UA server with roles) in a DMZ |

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

The program follows the plant standard, every output has one owner, every sequence step has a
timeout and fault path, analog signals detect wire break, the code is in version control and
matches the running controller, simulation or unit tests pass, the I/O check and safety-function
validation are signed, fieldbus diagnostics show no errors under load, and no controller is
reachable from outside its zone without an authenticated, logged conduit.
