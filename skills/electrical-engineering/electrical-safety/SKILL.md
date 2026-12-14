---
name: electrical-safety
description: Electrical safety — shock and arc hazards, safe bench practice on mains and big batteries, isolation transformers, meter CAT ratings, ESD control, protective earth, RCD/GFCI, SELV/PELV, insulation classes, creepage and clearance, IEC 62368-1 basics, and in France NF C 15-100 home-installation rules, what an amateur may legally do, when Consuel is required. Use when working on or measuring mains, choosing a meter or probe, designing a mains-powered or battery product, setting up an ESD workbench, wiring a home installation in France, or whether DIY electrical work is allowed. Also for safely probing a power supply primary side with a scope. Mots-clés FR — sécurité électrique, électrocution, risque d'arc, ESD, terre de protection, disjoncteur différentiel, NF C 15-100, Consuel, installation électrique, tension dangereuse, habilitation, isolement, lignes de fuite, sonde d'oscilloscope, primaire d'alimentation, tableau électrique, travaux électriques soi-même, électricité de la maison
license: MIT
---

# Electrical Safety

Safety information, not legal advice. For work on a building installation, a qualified
electrician is the default; for product certification, a notified body or test lab. Rules and
standards change: "verify current" marks time-sensitive items.

## 1. Hazard thresholds (know before touching anything)

- Body current (IEC 60479-1, 50 Hz, hand to hand/feet): ~0.5 mA perceived, ~10 mA can't let
  go, ~30-50 mA for about a second risks ventricular fibrillation. 30 mA RCDs exist for this.
- Voltage: treat anything above ELV (**50 V AC rms or 120 V ripple-free DC**) as lethal; wet
  skin and large contact areas lower the safe level (25 V AC / 60 V DC in wet locations).
- Energy and current: a 12 V battery can't shock you but can deliver hundreds of amps into a
  ring, watch strap or spanner: burns, molten metal, arc flash. Stored energy in capacitors
  persists after unplugging (SMPS bulk caps, CRTs, microwave HV caps, inverters).
- Microwave ovens, CRTs, neon/plasma drivers, EV/e-bike packs above 60 V DC, solar strings
  (DC, can't be switched off in daylight), and three-phase are beyond hobby bench practice:
  either train for them specifically or leave them alone.

## 2. Bench rules for mains and high voltage

1. Power the bench through a **30 mA RCD** and a switched, reachable emergency-off; never work
   alone on live mains; no jewelry; one hand in pocket when probing live; dry floor and hands.
2. Prefer de-energized work: unplug, lock out (consignation: switch off, lock, tag, **test for
   absence of voltage**), discharge caps through a resistor and measure 0 V before touching.
3. **Test the tester**: check the meter or voltage tester on a known live source before and
   after the absence test (a dead meter reads 0 V too).
4. Live mains-powered DUT: feed it through an **isolation transformer** sized for the load.
   Know its trade-off: the secondary floats, so the upstream RCD no longer sees a single-hand
   fault on the secondary, and touching two secondary points still kills. Isolate the DUT,
   never the scope.
5. A variac (autotransformer) is **not** isolation: one output terminal is tied to mains.
   Use it after an isolation transformer for soft start, with a series lamp or current limit.
6. Scope on mains: never lift the scope's protective earth. Use a differential probe rated for
   the voltage and CAT, or an isolated-channel scope (`hardware-debugging`).
7. First power-on of a mains or high-voltage design: current-limited source or a series
   incandescent lamp ("dim bulb tester"), safety glasses, enclosure closed when possible.

## 3. Meters, probes and CAT ratings (IEC 61010-1, IEC 61010-2-030/031)

| Category | Where | Minimum for a home installation |
|---|---|---|
| CAT II | Equipment plugged into sockets | Appliances and their cords |
| CAT III | Fixed installation: distribution board, sockets wiring, fixed loads | **CAT III 600 V** (or 300 V where the standard allows) for panel work |
| CAT IV | Origin: service entrance, meter, overhead lines | CAT IV 300/600 V at the meter side (Enedis side: not yours) |

- The rating of the weakest part applies: meter, test leads, probe tips, clips. Unmarked
  cheap leads are a fault path. Use shrouded leads, short probe tips (4 mm) in panels.
- CAT rating is about transient energy, not only voltage: a CAT II 1000 V meter is unsafe on a
  CAT III 230 V panel.
- Use HRC-fused inputs; never measure voltage with leads in the current jack.
- In France, a dedicated **VAT** (vérificateur d'absence de tension, EN 61243-3) is the
  professional tool for absence of voltage; a non-contact "pen" is only a hint.

## 4. ESD control (protecting parts, not people)

- Program standard: IEC 61340-5-1 (2024 edition) or ANSI/ESD S20.20; device sensitivity from
  HBM/CDM ratings in datasheets (a program typically protects to 100 V HBM).
- Workstation: dissipative mat (10^6-10^9 Ω) and wrist strap with built-in ~1 MΩ resistor to
  a common point bonded to protective earth; check the strap daily with a tester; heel
  straps plus ESD floor when standing.
- Keep insulators (plastic, foam, tape) ~30 cm away from devices or neutralize with an ionizer;
  humidity 30-70%.
- Store and ship in **shielding** (metallized) bags; pink antistatic bags are dissipative only.
- Never wear a wrist strap while working on mains (it is a path to earth; the 1 MΩ limits
  current but don't rely on it).
- Product ESD immunity (IEC 61000-4-2) is a separate EMC topic: `emc-compliance`.

## 5. Protection concepts in products and installations

- **Protective earth (PE)**: Class I equipment bonds accessible metal to PE; a fault then trips
  the breaker/RCD. PE conductor green/yellow, never switched, never fused, terminated first
  and broken last; check continuity (under 0.1 Ω typical test with high current) and insulation
  resistance (≥ 1 MΩ at 500 V DC typical for 230 V circuits, verify the applicable limit).
- **RCD / GFCI**: detects leakage between line and neutral; 30 mA for personal protection.
  It does not protect against line-to-neutral contact through the body. Types: AC (sinusoidal
  only), A (pulsed DC), F (mixed frequency, inverters), B (smooth DC: EV chargers, some
  inverters). Choose per load type (verify current NF C 15-100 requirements per circuit).
- **SELV / PELV** (IEC 61140, IEC 60364-4-41): ELV from a safety-isolating source; SELV is not
  earthed, PELV may be. **IEC 62368-1** uses energy source classes instead: **ES1** (≤ 60 V DC,
  ≤ 30 V rms / 42.4 V peak AC in normal and single-fault conditions) may be accessible to
  ordinary persons; ES2 needs a basic safeguard; ES3 (mains) needs basic + supplementary or
  reinforced safeguards.
- **Insulation classes**: Class I (basic insulation + PE), Class II (double or reinforced, no
  PE, square-in-square symbol), Class III (supplied only from SELV). Avoid Class 0 (basic
  insulation only, no PE): current product standards for mains equipment don't accept it.
- **Creepage and clearance**: set from working voltage, overvoltage category, pollution degree,
  material group (CTI) and altitude using the standard's tables. Reinforced at 230 V mains often
  lands around 6 mm creepage and 4-5 mm clearance on PCBs: use that only as a placement estimate,
  then compute from the table. Slots in the PCB extend creepage; conformal coating needs
  qualification to count.

## 6. Designing a mains-powered or battery product

1. Avoid designing the mains side: use a **certified** external power supply or a certified
   enclosed module (IEC 62368-1 / IEC 61558, Class II) and keep your design at ES1/SELV.
   This is the best maker and small-company decision; it moves most of the safety burden to a
   proven part.
2. If you must design it: fuse at the inlet (line), MOV/X/Y caps of safety-rated types (Y caps
   only across the isolation barrier), certified transformer or optocoupler for reinforced
   insulation, bleeder resistor on X caps (discharge to a safe level within the standard's time, ~1-2 s), strain relief,
   flame-rated enclosure, PE bonding of accessible metal if Class I.
3. Abnormal tests: single-fault conditions (short each component, block fans, overload outputs),
   hipot (dielectric withstand, e.g. ~3 kV AC for reinforced at 230 V; verify in the standard),
   touch temperatures, battery abuse.
4. EU market: Low Voltage Directive 2014/35/EU applies to 50-1000 V AC / 75-1500 V DC ratings;
   below that, the General Product Safety Regulation (EU) 2023/988 applies; radios use the RED.
   Standard choice: IEC/EN 62368-1 for AV/ICT (edition 4, IEC 2023; check current EU
   harmonised status and EN edition in the OJEU), IEC 61010-1 lab/measurement, IEC 60335 household
   appliances, IEC 60601-1 medical. CE marking, declaration of conformity and technical file are
   the manufacturer's duty, including for a one-person business selling online.
5. Batteries: protection circuit, fusing, cell certification (IEC 62133, UN 38.3), charging
   only within temperature limits; details in `battery-systems`. Pack work: insulated tools,
   tape exposed terminals, build packs with the BMS disconnected until the last step.
   Lithium fire: evacuate, call 18 or 112; never charge damaged or swollen cells; charge on a
   non-combustible surface, attended.

## 7. France: home installations (NF C 15-100)

Information, not legal advice; consult a qualified electrician (or Consuel, Enedis) for your case.
Sources: consuel.com, service-public.gouv.fr, Légifrance (Code de l'énergie, art. D342-18 and
following on attestation de conformité); verify current.

- **The standard**: NF C 15-100 governs low-voltage installations in buildings. A new series
  (NF C 15-100-1 and following parts) was published in August 2024 and applies to projects
  whose reference date (building permit, declaration, or contract) is after 31 Aug 2025;
  older projects may still follow the 2002 edition plus amendments. Consuel applies the new
  series by default to attestations filed from 1 Apr 2026. Verify current with Consuel.
- **What an amateur may do**: no law requires a licensed electrician for work on your own home's
  installation downstream of the main breaker (disjoncteur de branchement). You must still
  comply with NF C 15-100, and your home insurer may refuse cover for damage caused by
  non-compliant work. Everything **upstream** of the main breaker (meter, Linky, branchement,
  supply fuses, seals) belongs to the network: **Enedis (or the local distributor) only**;
  breaking seals or tapping before the meter is illegal and dangerous.
- **Consuel attestation de conformité** is required before the distributor energizes: a new
  installation needing a new connection, an installation fully renovated with the supply cut
  by the distributor, and production installations (PV) connected to the grid. A private
  individual who did the work can file it themselves (Consuel form for particuliers, paid; may
  include an inspection visit). Partial work on an energized installation needs no Consuel,
  but must still comply. Verify current triggers and fees on consuel.com.
- **Sale or rental**: an electricity diagnostic is required when the installation is over 15
  years old (valid 3 years for a sale, 6 years for a rental; service-public.gouv.fr F18692).
- **Habilitation électrique** (NF C 18-510) is an employer obligation for workers, not for a
  private person at home; a company doing electrical work for clients needs it plus insurance
  (décennale).
- **Key installation rules to check (verify in the current edition)**: TT earthing with an
  earth electrode (resistance compatible with the RCDs, commonly ≤ 100 Ω with a 500 mA main
  RCD), main equipotential bonding, 30 mA RCDs protecting all circuits with the required types,
  circuit breaker rating matched to cable section (1.5 mm² lighting ≤ 16 A, 2.5 mm² sockets ≤
  20 A typical), dedicated circuits for large appliances, bathroom volumes 0-3 with IP and
  SELV limits (no ordinary socket in volumes 0-2; outside the volumes only, shaver socket with
  isolating transformer allowed in volume 2), socket axis ≥ 5 cm above the floor for 16 A
  sockets (≥ 12 cm for 32 A), and a schéma/identification of circuits in the panel.

When to hire an electrician regardless: anything in the main panel if you can't isolate and
prove dead yourself, EV charging points (above 3.7 kW they must be installed by an IRVE-qualified
installer, décret 2017-26; verify current), heat pumps, PV, three-phase,
and any work in a rental you let out.

## Traps

| Trap | Fix |
|---|---|
| "The breaker is off, so it's dead" | Lock out, then test for absence with a proven tester |
| Floating the scope to measure mains | Differential probe or isolate the DUT |
| CAT II meter in the distribution board | CAT III 600 V meter and leads |
| Variac used as isolation | Isolation transformer first |
| Designing an AC-DC stage for a hobby product | Certified external PSU, stay at SELV/ES1 |
| Pink bag for shipping boards | Metallized shielding bag |
| Ring on a finger near a car or Li-ion pack | Remove it; insulated tools |

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

Hazards are classified (voltage class, stored energy, fault current) before work starts; the
bench has RCD, emergency-off and isolation appropriate to the DUT; meters and leads carry the
right CAT rating; dead-working uses lockout and a proven absence test; products keep user-
accessible parts at SELV/ES1 or have documented safeguards, creepage/clearance from the standard
and planned hipot/single-fault tests; and for a French home installation the work is within
what the owner may do, complies with the applicable NF C 15-100 edition, and has a Consuel
attestation whenever the distributor must energize it.
