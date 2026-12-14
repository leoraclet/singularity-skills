---
name: automotive-electronics
description: Automotive electronics and vehicle networks — CAN, CAN FD, LIN and automotive Ethernet, DBC files and signal decoding, UDS diagnostics (ISO 14229) and OBD-II, AUTOSAR Classic and Adaptive overview, AEC-Q component qualification, 12/24 V supply transients (ISO 16750-2 load dump, ISO 7637-2, cold crank, reverse battery), the link to ISO 26262, cybersecurity per ISO/SAE 21434 and UN R155/R156, and tools (python-can, cantools, SavvyCAN, CANalyzer). Use when designing an ECU or anything powered from a vehicle battery, decoding or logging CAN traffic, writing a DBC, implementing or testing UDS, reading OBD-II data as a hobbyist, choosing automotive-grade parts, or answering automotive cybersecurity or type-approval questions. Mots-clés FR — électronique automobile, calculateur (ECU), bus CAN, CAN FD, bus LIN, Ethernet automobile, fichier DBC, diagnostic UDS, prise OBD, valise diagnostic, AUTOSAR, qualification AEC-Q100, load dump, cybersécurité automobile, reprogrammation moteur
license: MIT
---

# Automotive Electronics

Physical layer, bit timing and termination of CAN are in `embedded-protocols`; ISO 26262 process
in `functional-safety`; component lifetime models in `reliability-fmea`; EMC (CISPR 25,
ISO 11452) in `emc-compliance`. This skill covers the vehicle-specific layer.

## 1. Vehicle networks

| Network | Rate | Use | Notes |
|---|---|---|---|
| CAN 2.0 (ISO 11898) | 125-500 kbit/s (powertrain usually 500k) | Most ECUs | 11-bit (standard) or 29-bit (J1939 trucks) IDs, 8-byte payload |
| CAN FD | 500k arbitration, 2 Mbit/s data typical (up to 5-8) | New ECUs | 64-byte payload; all nodes must be FD-tolerant; CAN XL emerging |
| LIN (ISO 17987) | up to 20 kbit/s | Seats, mirrors, switches, sensors | Single wire, one commander with schedule table, LDF file |
| 100/1000BASE-T1 | 100 Mbit/s, 1 Gbit/s | Cameras, ADAS, backbone | Single twisted pair; SOME/IP, DoIP, AVB/TSN on top |
| 10BASE-T1S | 10 Mbit/s multidrop | Zonal architectures replacing CAN/LIN | Emerging; check controller support |
| FlexRay | 10 Mbit/s | Legacy chassis/x-by-wire | Being replaced by Ethernet |

Architectures are moving from domain ECUs to zonal controllers + central compute (software-
defined vehicle). The central gateway filters between buses and often blocks diagnostic writes
unless an authenticated tool is used.

## 2. Decoding CAN with DBC files

- A DBC defines messages (ID, DLC, sender) and signals (start bit, length, byte order, signed,
  factor, offset, unit, min/max, multiplexer). AUTOSAR projects use ARXML; LIN uses LDF.
- Byte order trap: `@1` = Intel (little-endian), `@0` = Motorola (big-endian), and Motorola start
  bits are counted differently by tools. Validate a decoder on a known signal (speed, RPM) before
  trusting the rest.
- Physical value = raw x factor + offset; check sign before scaling.
- Workflow: `candump -L can0 > log` (SocketCAN) or a logger, then `cantools decode` / `cantools
  plot`, or python-can + cantools in scripts; SavvyCAN for interactive reverse engineering
  (bit-flip views, graphing). `cantools generate_c_source` produces pack/unpack code for firmware.
- OEM DBCs are confidential; community reverse-engineered ones exist in commaai/opendbc. Treat
  them as unverified.
- Bus load: keep under about 50-60% for headroom; log error frames and bus-off events.

## 3. Diagnostics (UDS, ISO 14229-1:2020)

Transport: ISO-TP (ISO 15765-2) on CAN (single frame, first frame, flow control, consecutive
frames; tune STmin/block size), DoIP (ISO 13400, TCP 13400) on Ethernet.

| Service | Hex | Note |
|---|---|---|
| DiagnosticSessionControl | 0x10 | default 01, programming 02, extended 03 |
| ECUReset | 0x11 | |
| ReadDataByIdentifier / Write | 0x22 / 0x2E | DIDs, e.g. F190 = VIN |
| SecurityAccess | 0x27 | seed/key; legacy, weak if the algorithm leaks |
| Authentication | 0x29 | certificate-based (2020 edition) |
| RoutineControl | 0x31 | erase memory, self-tests |
| ReadDTCInformation / ClearDiagnosticInformation | 0x19 / 0x14 | |
| Request/Transfer/Exit download | 0x34 / 0x36 / 0x37 | reflashing |
| TesterPresent | 0x3E | keep a non-default session alive |
| CommunicationControl / ControlDTCSetting | 0x28 / 0x85 | during flashing |

Negative response = `7F <SID> <NRC>`; NRC 0x78 means "response pending, wait" (not an error),
0x33 security denied, 0x22 conditions not correct, 0x31 request out of range. Libraries:
python-udsoncan + python-can-isotp; ODX/PDX (ISO 22901) describe ECU diagnostics in OEM tools.

## 4. OBD-II / EOBD

- Mandatory emissions diagnostics: EU petrol cars from 2001, diesel from 2004; US from 1996.
  Connector SAE J1962 under the dashboard: pins 6/14 CAN (ISO 15765-4, 500k or 250k,
  11- or 29-bit), pin 7 K-line (ISO 9141-2/KWP2000), pins 2/10 J1850, pin 16 battery +12 V
  (always live), pins 4/5 ground.
- Services (SAE J1979): 01 live data (PID 0C RPM = (256A+B)/4, 0D speed = A km/h,
  05 coolant = A − 40 °C), 03 stored DTCs, 04 clear DTCs and readiness (also resets monitors,
  which fails a contrôle technique until they re-run), 09 vehicle info (VIN).
  Newer vehicles move to SAE J1979-2 (OBD on UDS); check what the car supports.
- Physical address 0x7E0-0x7E7 (responses 0x7E8-0x7EF), functional broadcast 0x7DF.
- Hobby hardware: ELM327 clones are often fake "v1.5" with bugs; STN-based (OBDLink) adapters
  are reliable; a CANable/candleLight USB adapter with SocketCAN gives raw access. Unplug
  adapters when parked (pin 16 drains the battery).

## 5. Hobby use: legal and safety limits (France/EU)

Information, not legal advice; check current texts on Légifrance.
- **Read-only is safe and legal** on your own vehicle. Do not transmit on a moving vehicle's bus,
  never touch airbag, ABS/ESP, steering or brake ECUs, and test writes on a bench ECU with a
  current-limited supply.
- Removing or disabling emission controls (FAP/DPF, EGR, AdBlue/SCR delete, "défapage") or
  selling tools for it is an offence under Code de la route art. L318-3 (fines up to 7 500 €
  reported, verify current) and fails the contrôle technique. Engine "reprogrammation" that
  changes power or emissions also voids type approval and insurance cover unless re-approved.
- Odometer tampering is a criminal fraud offence across the EU. Immobilizer/key programming
  outside an authorised channel can be treated as aiding theft.
- Independent repairers get security-related repair information via the EU SERMI scheme (Reg.
  (EU) 2018/858 framework); check current access rules.
- Logged GPS/VIN data is personal data under GDPR when it relates to a person (`gdpr-compliance`).

## 6. Designing an ECU: the 12 V environment

| Event | Typical 12 V-system value (check ISO 16750-2:2023 and OEM spec) | Design response |
|---|---|---|
| Normal range | about 9-16 V | Wide-input converter rated 40 V+ |
| Cold crank / start-stop | dips to roughly 3-6 V depending on profile | Boost/buck-boost or hold-up; brown-out behaviour defined |
| Load dump, unsuppressed (test A) | up to about 100 V for hundreds of ms | Rarely seen now; protect if OEM requires |
| Load dump, suppressed (test B) | clamped near 35 V | TVS (SM8S-class) + 40 V-rated parts |
| Reverse battery | about −14 V for 60 s | Ideal-diode controller or P-FET, not a lossy series diode |
| Jump start | 24 V for about 1 min | Parts rated above 24 V continuous |
| ISO 7637-2 pulses 1, 2a, 3a/3b | Inductive and switching transients, ±tens to −150 V, fast | TVS, filtering, layout |

24 V trucks roughly double these values (load dump up to about 200 V unsuppressed). German OEM
specs (LV 124, VW 80000) are stricter than ISO; the customer spec wins. Quiescent current budget
when parked is typically well under 1 mA per ECU (check OEM). EMC: CISPR 25 emissions, ISO 11452
immunity, UN R10 for type approval.

## 7. Components and qualification

- AEC-Q100 (ICs; temperature grade 0 = −40 to 150 °C, 1 = −40 to 125, 2 = −40 to 105,
  3 = −40 to 85), Q101 (discretes), Q102 (optoelectronics), Q103 (MEMS sensors), Q104 (multi-chip
  modules, Rev A 2025), Q200 (passives). Check current revisions on aecouncil.com.
- AEC-Q is a stress-test qualification of the part family, not a guarantee in your application.
  Production also needs PPAP and IATF 16949 suppliers, PCN monitoring, and long availability.
- Prototyping with consumer parts is fine; mark them for replacement before any vehicle use.

## 8. AUTOSAR (overview)

- Classic Platform: static configuration, OSEK-derived OS, RTE, basic software stacks (COM,
  diagnostics, NvM), C on microcontrollers, signal-based. Toolchains are paid (Vector MICROSAR,
  EB tresos, ETAS RTA).
- Adaptive Platform: POSIX OS, C++, service-oriented (SOME/IP, ara::com), dynamic deployment on
  high-performance computers.
- Releases follow `Ryy-11` (R25-11 published Nov 2025; check for newer). Hobby projects do not
  need AUTOSAR; production ECUs for OEMs usually do.

## 9. Safety and cybersecurity

- ISO 26262 for safety-relevant functions; ISO 21448 SOTIF for ADAS performance limits (see
  `functional-safety`).
- ISO/SAE 21434:2021: cybersecurity lifecycle, TARA (threat analysis and risk assessment) per
  item, cybersecurity goals and claims. UN R155 requires a certified Cybersecurity Management
  System for type approval; UN R156 a Software Update Management System (RXSWIN tracking).
  In the EU both apply to all new vehicles of covered categories registered since July 2024
  (some categories later; check).
- Controls: secure boot, HSM-backed keys, SecOC message authentication on critical CAN frames,
  UDS 0x29 instead of weak 0x27 seed/key, gateway segmentation, signed OTA updates
  (`bootloaders-ota`), vulnerability monitoring. Security testing only on vehicles you own or
  are authorised to test (`pentest-methodology`).

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

Networks, bitrates and DBC/LDF/ARXML sources are identified and a decoder is validated on known
signals; UDS sequences handle NRCs (including 0x78) and session timeouts; hobby work stays
read-only and within the legal limits above; an ECU design shows component ratings and test
results against the OEM or ISO 16750-2/ISO 7637-2 profiles, reverse battery and quiescent
current; parts are AEC-Q qualified at the right grade; and safety (ISO 26262) and cybersecurity
(ISO/SAE 21434, R155/R156) obligations are stated with what evidence exists.
