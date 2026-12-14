---
name: pcb-manufacturing-assembly
description: Ordering, assembling and inspecting PCBs - fab capabilities and DFM numbers, stackup ordering, surface finishes, Gerber X2/ODB++/IPC-2581 packages, PCBA ordering with BOM and CPL files at JLCPCB, PCBWay, Aisler or Eurocircuits, stencils and solder paste, reflow profiles, hand soldering and rework (hot air, iron temperatures, flux, leaded vs lead-free safety), AOI and X-ray inspection, IPC-A-610 classes, panelization, test points, flying probe and bed-of-nails test, small-batch production. Use when preparing fab or assembly files, choosing a fab or finish, getting a DFM rejection, setting up a reflow oven or hot plate, soldering or reworking SMD/BGA parts, panelizing boards, or planning board test for a small run. Mots-clés FR — fabrication de circuit imprimé, assemblage de cartes, soudure CMS, refusion, four de refusion, pâte à braser, pochoir, reprise de soudure, finition de surface, panélisation, nomenclature (BOM), commande de PCB, test en production, fichiers Gerber
license: MIT
---

# PCB Manufacturing and Assembly

Layout rules are in `pcb-layout`; CAD export steps in `kicad` / `altium-designer`; product
stages (EVT/DVT/PVT, yield, fixtures budget) in `hardware-product-development`. This skill is
what happens between "layout done" and "working boards in hand". Fab numbers below are typical
budget-fab defaults: **read the chosen fab's current capabilities page before finalizing.**

## 1. Pick the fab and design to its numbers first

Set the fab's rules in the CAD tool before routing, not after. Conservative defaults that every
budget fab builds without upcharge (check current):

| Feature | Safe default | Budget-fab limit (typ.) | Notes |
|---|---|---|---|
| Trace / space, outer 1 oz | 0.15 / 0.15 mm | 0.10 mm (2 L); 0.09 mm (4-6 L) | Below 0.1 mm costs yield |
| Via drill / pad | 0.3 / 0.6 mm | 0.15 / 0.25 mm (JLC, Nov 2026); 0.2 / 0.4 mm common | Smaller drills often add cost |
| Annular ring | 0.15 mm | 0.1 mm | |
| Copper to board edge | 0.3 mm | 0.2 mm routed; 0.4 mm V-cut | |
| Solder mask web (dam) | 0.1 mm | 0.1 mm green; 0.13 mm black/white (JLC) | Fine-pitch ICs need it or gang opening |
| Silkscreen line / text height | 0.15 / 1.0 mm | 0.15 / 1.0 mm (JLC); 0.1 / 0.8 mm elsewhere | Keep off pads |
| Board thickness | 1.6 mm | 0.4-2.4 mm | Thin + large = warpage in reflow |

- Prototype EU fabs (Aisler, Eurocircuits) cost more, ship in days within the EU with no import
  step, and Eurocircuits runs a visual DFM check on upload. China fabs (JLCPCB, PCBWay) are
  cheapest, with a large in-stock parts library for assembly.
- Importing to the EU: VAT at the destination rate (20 % in France) via IOSS or at customs;
  the EU temporary flat customs duty of 3 EUR per item (per tariff line, not per piece)
  on consignments up to 150 EUR applies from 1 Jul 2026 to 1 Jul 2028. Use a DDP shipping option to avoid courier fees.
- Controlled impedance: choose the fab's published stackup by name (e.g. JLC "JLC04161H-7628"),
  compute widths in its calculator, order "impedance control", and put the stackup table and
  target impedances in the fab drawing. A 4-layer board without one inner layer is still 4-layer.

## 2. Surface finish

| Finish | Use when | Avoid when |
|---|---|---|
| Lead-free HASL | Cheap, through-hole and ≥ 0.65 mm pitch | BGA, QFN ≤ 0.5 mm pitch (uneven pads) |
| ENIG | Default for fine pitch, BGA, flat pads, long shelf life (~12 months) | Gold-finger edge connectors (needs hard gold) |
| OSP | Cheapest flat finish, high volume | Long storage (~6 months) or many reflow passes |
| Immersion silver / tin | Flat, press-fit | Sulfur atmosphere (Ag tarnish), long storage |
| ENEPIG / hard gold | Wire bonding / edge fingers and contacts | Budget prototypes |

Leaded HASL is not RoHS-compliant: never on a product sold in the EU (see `product-compliance-eu`).

## 3. Fab package (one zip, from a committed script)

1. Copper, mask, paste, silk, outline: **Gerber X2** (X3 adds component data); one layer per file.
2. Drill: Excellon with separate PTH / NPTH files and a drill map, or let IPC-2581 / ODB++
   carry everything when the fab accepts it (single file, no layer-mapping mistakes).
3. Fab drawing (PDF): stackup, thickness, finish, mask/silk colour, copper weight, impedance
   table, IPC-6012 class (Class 2 default; Class 3 is a real cost increase), special processes
   (castellations, via-in-pad filled and capped, edge plating, countersinks).
4. Open the package in an independent viewer (gerbv, KiCad GerbView, the fab's online viewer)
   and check: outline closed, drills on pads, mask openings on every pad, paste only on SMD
   pads, no silk on pads, polarity/pin-1 marks visible.

## 4. Assembly (PCBA) order

1. **BOM**: designator, quantity, manufacturer part number, and the fab's part number
   (LCSC "C" number for JLCPCB). Prefer the fab's in-stock/basic parts; each unique extended
   part adds a per-part setup fee on JLCPCB (check current). Mark DNP parts explicitly.
2. **CPL / pick-and-place** (designator, X, Y, rotation, side) in mm from the same board
   revision. Rotation zero differs between libraries: **always check the fab's rendered
   preview** for pin 1 / polarity on diodes, LEDs, electrolytics, ICs and connectors, and fix
   with a rotation offset field (kicad-jlcpcb-tools does this), not by hand-editing the CSV.
3. Fiducials: 3 global, asymmetric, 1 mm copper dot with 2-3 mm mask opening; plus local
   pair near fine-pitch BGA/QFN on dense boards.
4. Consigned parts (yours) need reels or cut tape with leader, labeled, + attrition (≥ 5-10 %
   or 20+ pieces for passives). Through-hole and odd parts are often cheaper hand-soldered by you.
5. Order 2-5 assembled for a first spin; keep bare boards and a stencil for rework.
6. Moisture-sensitive parts (MSL ≥ 3: many QFN/BGA, LEDs): if the bag was opened past floor
   life, bake per J-STD-033 before reflow, or expect popcorning and voids.

## 5. Stencil and paste (doing your own reflow)

- Stencil 0.12 mm (5 mil) general; 0.10 mm for 0.4-0.5 mm pitch and 0201. Framed or
  frameless with a jig; a 3D-printed or PCB-scrap jig to hold the board is enough.
- Apertures (IPC-7525 rules): area ratio ≥ 0.66 and aspect ratio ≥ 1.5. Reduce QFN/DFN
  thermal pads to 50-70 % coverage with a window-pane pattern (cuts voids and float).
- Paste: SAC305 lead-free or Sn63Pb37 for non-product hobby work. Type 3 for ≥ 0.5 mm pitch,
  Type 4 for 0.4 mm and 0201, Type 5 below. Store refrigerated; warm sealed jar ~4 h before
  opening; no-clean unless you will wash.
- Print: one firm pass at ~45-60°, squeegee pressure just clean on the stencil; inspect every
  board; wipe the underside every few prints.

## 6. Reflow profile

| Zone | SAC305 (lead-free) | Sn63Pb37 |
|---|---|---|
| Ramp | 1-3 °C/s | 1-3 °C/s |
| Soak / preheat | 150-200 °C, 60-120 s | 100-150 °C, 60-120 s |
| Time above liquidus | 217 °C, 45-90 s | 183 °C, 45-90 s |
| Peak | 235-250 °C (component limit is usually 260 °C, J-STD-020) | 205-225 °C |
| Cooling | ≤ 4-6 °C/s | same |

Use the paste datasheet profile over this table. Measure with a thermocouple (Kapton-taped
next to the largest thermal mass), not the oven display; budget ovens (T-962 class) need mods
and a profile run on scrap first. Hot plates work for single-sided boards; second-side parts
on a double-sided board go on the light side, or are hand-soldered.

## 7. Hand soldering and rework

- Iron: 320-350 °C leaded, 350-380 °C lead-free; use the biggest tip that fits and add flux,
  not heat. Above ~400 °C kills tips and lifts pads.
- Hot air: 300-350 °C, low airflow for 0402 and small parts; preheat big or multilayer boards
  from below (100-150 °C) before pulling QFN/BGA; Kapton tape or foil shields neighbours
  and plastic connectors.
- Tools: flux (gel no-clean for rework), braid, ChipQuik low-melt alloy for removing large
  multi-pin parts, IPA and a brush to clean. Microscope or 10x loupe for every fine-pitch joint.
- BGA rework: reball or replace, flux only (no paste) for a pre-balled part, profile like reflow,
  then X-ray or at minimum a functional test; budget fab X-ray rather than guess.
- Never mix leaded rework on a lead-free product joint: it breaks RoHS and makes weak joints.

**Safety**: lead risk is ingestion from hands, not fumes at soldering temperature: no food or
drink at the bench, wash hands, keep away from children; pregnant people should avoid leaded
solder. Flux (rosin/colophony) fumes are a recognised cause of occupational asthma: use an
extractor with filter, not just a fan. Hot air and irons ignite paper and burn; use a stand and
switch off when leaving. Isopropanol is flammable. Mains-connected boards: test only isolated
(isolation transformer, current-limited supply) and see `power-supply-design`.

## 8. Inspection and acceptance

- **IPC-A-610** (revision J, 2024; check current) defines acceptability; **J-STD-001** the
  process. Class 1 general, **Class 2 dedicated service (default for products)**, Class 3
  high-reliability. State the class on the order; Class 3 inspection costs more.
- Visual / microscope: bridges, tombstones, insufficient fillets, wrong polarity, solder balls.
- AOI at the assembler catches presence, polarity, bridging on visible joints; not hidden ones.
- X-ray for BGA, QFN thermal pads, LGA: bridges, opens, voids (void limits per IPC-7095 /
  IPC-A-610 edition; ~25-30 % of ball area is the usual reject threshold, check the edition).
- First article: compare against BOM/CPL and photos before approving the batch.

## 9. Panelization

- Use the fab's panel service, or KiKit (FOSS) for reproducible panels from a script.
- V-score: straight edge-to-edge cuts only; keep parts ≥ 1 mm from the cut and **MLCCs ≥ 3-5
  mm, oriented parallel to the cut** (board flex cracks them; the crack shows up later as a
  short). Tab routing + mouse bites (≈ 0.5 mm holes at ≈ 0.75-0.8 mm pitch) for odd shapes.
- Rails 5 mm on two sides with fiducials and tooling holes when the assembler asks for them;
  overhanging connectors need clearance on the rail.
- Depanelize with a proper tool or snap along supported edges; never flex boards by hand
  near ceramic parts.

## 10. Test for small batches

- Test points: ≥ 1 mm pads on one side, 2.54 mm pitch preferred (1.27 mm minimum), ≥ 2-3 mm
  from tall parts, one per net to test plus power, ground, programming and UART. Tag-Connect
  footprints for programming without a connector.
- Bare-board electrical test (flying probe or fixture) is usually included by fabs: keep it on.
- Assembled boards: flying probe (no fixture, slow, good below a few hundred) or a bed-of-nails
  fixture (pogo pins in a laser-cut or 3D-printed plate; fixture design in
  `hardware-product-development`). Script the functional test: program, power-up current,
  rail voltages, I/O loopback, RF/sensor sanity; log serial number and result per board.

## Traps

| Trap | Consequence | Avoid by |
|---|---|---|
| Gerbers from an older revision than the BOM/CPL | Wrong parts placed | Generate all outputs in one scripted run with the revision in the filename |
| Trusting CPL rotations | Reversed diodes and ICs on every board | Review the fab's 3D/2D preview part by part |
| HASL on fine-pitch QFN/BGA | Opens and bridges | ENIG |
| Full-coverage paste on thermal pads | QFN floats, opens on signal pins | 50-70 % window-pane |
| MLCCs near V-score or mounting holes | Latent cracks, shorts in the field | Distance and orientation; flex-term caps |
| Opened MSL parts reflowed unbaked | Popcorned packages, BGA voids | Track floor life; bake |
| No test points, no programming header | Each board tested by hand with probes | Design test in before layout freeze |
| Leaded solder for a sold product | Not RoHS compliant | Lead-free from first prototype |

Component sourcing, inventory policy, import customs and supplier quality (8D, audits): `operations-supply-chain`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

- The fab's current capability page was read and DRC passes with its rules; the fab package
  opens cleanly in an independent viewer and the fab drawing lists stackup, finish, class.
- BOM and CPL come from the same revision as the Gerbers, every part has a fab part number or
  is marked consigned/DNP, and the fab preview was checked for polarity and rotation.
- Reflow or rework was done with a measured profile, boards were inspected to the stated IPC
  class (X-ray where hidden joints exist), and every board passed a logged functional test.
