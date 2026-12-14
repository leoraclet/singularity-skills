---
name: materials-selection
description: Choosing the material for a part — plastics for 3D printing, injection molding and machining (PLA, PETG, ASA, nylon, PC, POM, PEEK), metals (aluminium 6061/7075, steels, 304/316 stainless, brass), wood and composites; properties (strength, stiffness, creep, heat, UV, chemicals), Ashby selection indices, cost, food contact rules (EU 1935/2004 and 10/2011), finishes and galvanic corrosion. Use when picking a material or grade for a bracket, enclosure, outdoor or hot part, food contact item, gear or structural member, comparing plastic vs aluminium vs steel, specifying a finish, or diagnosing a part that crept, cracked, corroded or softened. Also for marine and seawater parts. Mots-clés FR — choix des matériaux, sélection de matériau, plastique, aluminium, acier inoxydable, laiton, bois, contact alimentaire, traitement de surface, anodisation, corrosion galvanique, fluage, résistance mécanique, matière pour pièce, déclaration de conformité, inox, milieu marin, bord de mer
license: MIT
---

# Materials Selection

Numbers here are typical starting values: confirm on the supplier datasheet for the exact
grade, temper and process. Loads and safety factors come from `mechanical-design`; printing
specifics from `3d-printing`; machining from `laser-cutting-cnc`.

## 1. Workflow

1. **Write requirements** before naming a material: loads (static, cyclic, impact), allowed
   deflection, service temperature range (max sustained and peak), environment (UV, water,
   salt, oils, cleaning chemicals), contact (food, skin, electrical insulation), quantity,
   process available, budget, finish and appearance.
2. **Screen out** on hard limits: max temperature, chemical/UV exposure, food contact,
   flammability rating (UL 94 V-0 for mains enclosures), conductivity.
3. **Rank** survivors with a selection index (section 3) or on the governing property;
   stiffness governs more often than strength.
4. **Check process and cost**: can you print, machine, mold, cut or buy it as stock? Price per
   part, not per kg.
5. **Pick a finish** and check galvanic pairs (sections 6-7).
6. Prove with a prototype under real conditions (heat, sun, load over days for creep).

## 2. Property traps the agent must check

- **Stiffness vs strength**: E (modulus) sets deflection; alloy and heat treatment change
  strength, not E. All steels ~200 GPa, aluminium alloys ~69-72 GPa, titanium ~110 GPa;
  plastics 1-4 GPa (PEEK ~3.6, glass/carbon filled 5-20 GPa). Swapping 6061 for 7075 does
  not make a part stiffer.
- **Creep**: plastics deform under sustained load, faster when warm. Design sustained stress
  well below short-term yield (often 20-30% for unfilled thermoplastics; check creep curves)
  and never rely on a plastic clamp holding preload: use metal inserts and compression limiters.
- **HDT vs Tg vs "max service temperature"**: use HDT at 0.45 or 1.8 MPa for loaded parts.
  Printed parts lose more (no annealing, layer interfaces). PLA softens ~55-60 °C (a car in
  summer kills it).
- **Moisture**: nylon (PA6, PA66) absorbs 2-3% water at equilibrium, swelling and losing
  stiffness while gaining toughness; PA12 absorbs far less. POM is dimensionally stable.
- **UV**: ABS, PC, nylon and POM yellow and embrittle outdoors unless stabilized; ASA, PMMA,
  PVDF and black-pigmented (carbon black) grades resist.
- **Chemicals**: PC and acrylic craze with alcohols, solvents and some cleaners under stress;
  ABS dissolves in acetone; PP and PE resist almost everything but are hard to bond.
- **Notch sensitivity**: PC and POM are tough, but sharp internal corners crack acrylic,
  polystyrene and cast metals. Add radii.
- **Thermal expansion**: plastics ~50-150 µm/m·K vs aluminium ~23, steel ~12. Plastic-in-metal
  fits change with temperature.

## 3. Ashby-style selection

Maximize the index for the loading, then plot candidates (Granta EduPack, or a spreadsheet):

| Light and... | Maximize |
|---|---|
| Stiff tie (tension) | E/ρ |
| Stiff beam (bending, size free) | E^(1/2)/ρ |
| Stiff panel / plate | E^(1/3)/ρ |
| Strong tie | σy/ρ |
| Strong beam | σy^(2/3)/ρ |
| Cheap instead of light | replace ρ with ρ·cost per kg |

Panels and beams in bending favour low-density materials (wood, aluminium, foam cores,
sandwich composites) over steel. When geometry is fixed (fits a given envelope), compare E or
σy directly.

## 4. Plastics

| Material | Use for | Avoid when | Process |
|---|---|---|---|
| PLA | Prototypes, indoor fixtures | Heat over ~50 °C, sustained load, outdoor | FDM |
| PETG | Tougher functional parts, mild heat (~70 °C) | Hot cars, solvents | FDM |
| ABS / ASA | Enclosures, ~85-95 °C; ASA outdoors | Fume-sensitive spaces without enclosure | FDM, molding |
| PA (nylon 6/66/12), PA-CF | Gears, clips, wear, toughness | Tight tolerances in humid air (PA6/66) | FDM (dry it), SLS/MJF (PA12), molding, machining |
| PC | Impact, clear covers, ~120 °C | Solvent contact under stress | FDM (hot), molding, sheet |
| TPU (Shore 85A-95A) | Gaskets, bumpers, grips | Precision, high heat | FDM, molding (TPE) |
| POM (acetal, Delrin) | Low-friction bushings, gears, precision machined parts | Gluing, UV, printing (warps) | Machining, molding |
| UHMW-PE | Wear strips, chutes, low friction | Stiffness, bonding | Machining |
| PMMA (acrylic) | Clear panels, laser-cut parts | Impact, solvents, snap fits | Laser, machining |
| PEEK, PEI (Ultem) | 150-250 °C, chemicals, sterilization | Budget (very expensive), hobby printers (need ~400 °C hotend, hot chamber) | Machining, molding, industrial FDM |

Injection molding: pick resin by datasheet family (PP, ABS, PC/ABS, PA66-GF30, POM) and design
for it (uniform walls, draft); quote with the molder. Glass fill raises stiffness and HDT but
adds anisotropy and warp.

## 5. Metals and other materials

| Material | Use for | Notes |
|---|---|---|
| Aluminium 6061-T6 / 6082-T6 (EU common) | Default machined and structural alu | Yield ~240-275 MPa, good machinability, anodizes well, weldable (loses strength in HAZ) |
| Aluminium 7075-T6 | High strength, lightweight (~500 MPa yield) | Poor weldability, less corrosion resistant; costly |
| Aluminium 5083 / 5754 | Marine, sheet that bends | Not heat treatable; good in salt water |
| Mild steel (S235, S355, 1018) | Frames, welded parts, cheap | Rusts: needs paint, powder coat or galvanizing |
| Alloy steel (42CrMo4 / 4140) | Shafts, high-stress parts | Heat treat after rough machining |
| Stainless 304 (1.4301) | Food, indoor/outdoor general | Pits in chlorides/salt; galls on itself (use anti-seize) |
| Stainless 316 (1.4401) | Marine, chlorides, pools | Higher cost; still not immune to crevice corrosion |
| Brass (CuZn39Pb3, C360) | Small turned parts, inserts, decorative | Very machinable; leaded grades not for drinking water (check limits) |
| Plywood (birch, marine) | Laser/CNC panels, jigs | Cross grain stable; marine glue for wet use |
| Hardwood / softwood | Furniture, warm-touch parts | Moves with humidity across grain (~0.1-0.3% per 1% moisture) |
| CFRP / GFRP sheet, tube | Light stiff panels and tubes | Drill with carbide, cut dust is hazardous, CFRP is galvanically noble |

## 6. Food contact (EU and France)

- Framework Regulation (EC) 1935/2004: materials must not transfer constituents that endanger
  health or change the food; labelling or the glass-and-fork symbol; traceability.
- Plastics: Regulation (EU) 10/2011 (union list of authorized monomers and additives, overall
  migration limit 10 mg/dm² or 60 mg/kg food, specific limits per substance). The supplier
  must provide a **declaration of compliance (DoC)** for the material and the intended use
  (food type, temperature, time). Amendment (EU) 2025/351 is in force since 16 Mar 2025; its
  transition ended 16 Sep 2026 (articles placed on the market from then must comply); check
  the consolidated text on EUR-Lex. Recycled plastics: Regulation (EU) 2022/1616.
- Good manufacturing practice: Regulation (EC) 2023/2006.
- Metals have no harmonized EU regulation; France has national rules (aluminium alloys, arrêté
  of 27 Aug 1987; stainless steels, arrêté of 13 Jan 1976; check current on legifrance) and
  the Council of Europe metals guide is the reference. DGCCRF enforces.
- **FDM prints are not food safe by default** even in "food-safe" PLA/PETG: layer gaps harbour
  bacteria, brass nozzles may contain lead, colourants may be unlisted. For repeated use: seal
  with a food-contact epoxy that has its own DoC, or use molded/machined parts. Single short
  contact with dry food (cookie cutters) is the practical limit.
- Selling a food-contact item makes you responsible for compliance and the DoC: this is
  information, not legal advice; consult a testing lab or DGCCRF guidance before selling.

## 7. Finishes and corrosion

- **Anodizing (aluminium)**: Type II ~5-25 µm (dyeable), Type III hard ~25-75 µm (wear). The
  layer grows about half into the part, half outward: allow for it on fits and threads; mask
  bores. 6061/6082 anodize cleanly; 7075 fine but darker; high-silicon cast alloys look
  blotchy. Anodize is an insulator (mask grounding points).
- **Powder coating**: ~60-120 µm, cures ~160-200 °C: metal only (no plastics, no tempered
  springs); mask threads and mating faces. Durable, cheap per part in batches.
- **Zinc plating / hot-dip galvanizing** for steel; passivation for stainless after machining;
  e-coat and paint systems for production.
- **Galvanic corrosion** needs dissimilar metals + electrolyte (water, salt, condensation).
  Keep anodic index difference ≤ ~0.15 V for harsh or wet environments, ≤ ~0.25 V for normal
  indoor, ≤ ~0.5 V only for controlled dry environments. Worst common pairs: aluminium with
  stainless, copper/brass, or carbon fibre; zinc-plated with copper. Fixes: same metal
  fasteners, insulating washers and sleeves, sealant or paint on both (especially the noble
  one), make the anodic part large and the cathodic part small (stainless screws in a big
  aluminium plate are acceptable; aluminium rivets in steel are not).

## Traps

| Symptom | Likely cause |
|---|---|
| Plastic part sagged over weeks | Creep: sustained stress too high, or near HDT |
| Bracket stiff enough in CAD but flexes | Plastic E is 1-4 GPa: geometry (ribs, depth) or metal needed |
| Outdoor part cracked and chalky | No UV stabilization: use ASA, black grades, paint |
| White powder around stainless screws in alu | Galvanic corrosion: isolate, seal |
| Anodized part no longer fits | Coating growth not allowed for; mask or machine undersize |
| Clear PC/acrylic crazed | Solvent, alcohol cleaner, or threadlocker on stressed part |
| Nylon part changed size | Moisture uptake; condition or use PA12/POM |

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

Requirements are written (load, deflection, temperature, environment, contact, quantity),
each candidate is screened on hard limits and ranked on the governing property or index,
the grade and temper are named with datasheet values, creep/UV/moisture/chemical risks are
addressed, food contact has a DoC path if relevant, the finish and galvanic pairs are
specified, and a prototype tested the real conditions.
