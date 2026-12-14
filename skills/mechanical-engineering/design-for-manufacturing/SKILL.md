---
name: design-for-manufacturing
description: Design for manufacturing and assembly (DFM/DFA) — choosing the process by quantity and cost (printing, CNC, injection molding, urethane casting, sheet metal, extrusion), per-process design rules (walls, draft, ribs, bosses, undercuts for molding; bend radius and K-factor for sheet metal; internal radii for CNC), tolerance cost, snap fits and inserts, part count, and quotes from Xometry, Protolabs or local shops. Use when choosing how to make a part, preparing it for quoting, reviewing a design for cost or manufacturability, moving a printed prototype to molding or machining, or comparing quotes. Also for mold vs print vs machine by volume, plastic housings and low-volume production. Mots-clés FR — conception pour la fabrication, DFM, usinage CNC, injection plastique, moule, tôlerie, pliage, facteur K, dépouille, devis usinage, pièce usinée, fonderie, extrusion aluminium, coût de fabrication, assemblage, mouler ou imprimer, petite série, boîtier plastique, volume de production
license: MIT
---

# Design for Manufacturing

Choose the process before detailing the part: geometry rules differ completely between
processes. Strength and fits come from `mechanical-design`, material from
`materials-selection`, drawings from `technical-drawing`, modeling from `cad-modeling`.

## 1. Process by quantity (rough guide; get quotes)

| Quantity | Plastic | Metal |
|---|---|---|
| 1-10 | FDM/SLA/SLS print (`3d-printing`) | CNC, laser-cut sheet (`laser-cutting-cnc`), metal print (SLM) for complex shapes |
| 10-200 | SLS/MJF, urethane (vacuum) casting in silicone molds, CNC | CNC, sheet metal (laser + press brake, no tooling) |
| 200-1,000s | Aluminium "rapid" injection mold, still SLS/MJF for complex parts | CNC with fixtures, sheet metal, investment casting |
| 1,000s-1M+ | Steel injection mold, multi-cavity | Die casting, stamping (progressive die), extrusion + machining, forging |

- Unit cost = tooling / quantity + piece price. Plot both curves for 2-3 candidate processes;
  the crossover sets the choice. Tooling and price levels move: get current quotes.
- Constant cross-section (rails, heatsinks, enclosures)? Aluminium **extrusion**: custom die
  is cheap relative to molds; minimum order by weight (check with the extruder).
- Flat or folded parts: sheet metal beats machining from block at almost any quantity.
- Design the prototype in the production process's rules early; a part that only works
  printed must be redesigned for molding (cost and schedule hit, see
  `hardware-product-development`).

## 2. CNC machining

- **Internal vertical corners are rounded** by the tool radius. Corner radius ≥ ~1/3 of pocket
  depth and slightly larger than the tool radius (e.g. R3.2 for a 6 mm cutter) so the tool
  doesn't wrap the corner. Square mating corners need dogbone or T-bone reliefs.
- Pocket depth ≤ ~4x the cutter diameter (to ~6-10x at extra cost); deep narrow slots are
  expensive. Floors can be flat or ball-end radiused, state which.
- Walls: metals ≥ ~0.8-1 mm, plastics ≥ ~1.5 mm; thin tall walls chatter.
- Holes: standard drill diameters; depth ≤ ~4-10x diameter; flat-bottom holes cost more
  than drill-point ends. Threads: engagement 1.5x D is enough (more adds nothing); leave tap
  drill depth beyond thread; prefer through-threads; use thread inserts in aluminium for
  repeated assembly.
- Access: every feature reachable from as few setups as possible (3-axis from 1-2 sides is
  cheapest); no features hidden behind overhangs; text engraved, not embossed, ~0.5 mm deep.
- Keep stock sizes in mind: dimensions slightly under standard bar/plate save material.
- Tolerances: default ISO 2768-m (about ±0.1-0.2 mm for typical sizes) is cheap; ±0.05 mm is
  routine with care; ±0.01-0.02 mm needs grinding/reaming and inspection and multiplies
  cost. Tolerance only functional features. Surface finish: as-machined Ra ~3.2 µm standard;
  Ra 1.6 and 0.8 cost more; bead blasting and anodizing change dimensions slightly (anodize
  type II grows ~5-15 µm, half inward: mask or allow for it on fits).

## 3. Injection molding

- **Uniform nominal wall**, typically ~1-3.5 mm depending on resin and size (thin ones need
  easy-flow resins); transitions gradual (3:1 taper). Thick sections sink and void: core them
  out.
- **Draft** on all faces parallel to the pull: ≥ ~0.5-1°, more on textured faces (rule of
  thumb +1° per 0.025 mm texture depth; confirm with the texture supplier).
- **Ribs**: thickness ~40-60% of the wall it joins, height ≤ ~3x wall, spacing ≥ ~2x wall,
  draft and root radius. **Bosses**: wall ≤ ~60% of nominal, connected to walls by ribs,
  hole sized for the screw or insert per the fastener maker's plastic table.
- Radii: inside ≥ ~0.5x wall, outside = inside + wall (constant thickness around corners);
  sharp corners concentrate stress and hinder flow.
- **Undercuts** need side actions or lifters (tooling cost). Remove them with pass-through
  cores (shutoffs), snap hooks over a window, or moving the parting line.
- **Gate** at the thickest section, away from cosmetic faces and high-stress areas; predict
  weld lines and keep them away from loaded features. Ejector pins on flat, non-cosmetic faces.
- Ask the molder for a **moldflow / DFM report** before cutting steel; it shows sink, short
  shots, weld lines and draft problems.
- Living hinges: PP only, ~0.2-0.5 mm thin; flexed once right after molding.

## 4. Sheet metal

- Constant thickness from a gauge the shop stocks. Inside bend radius ≥ ~1x thickness
  (larger for hard tempers; 6061-T6 cracks on tight bends, choose 5052-H32 or 5754 for bent
  aluminium).
- **K-factor** (neutral axis position, ~0.3-0.5) sets flat-pattern length: use the shop's
  bend table or K-factor for their tooling, or send the 3D model and let them unfold.
- Flange length ≥ ~4x thickness (press brake die width). Bend reliefs where a bend meets an
  edge. All bends on one part ideally the same radius.
- Holes: diameter ≥ thickness; edge distance ≥ ~1.5-2x thickness; from a bend ≥ ~2.5x
  thickness + bend radius or the hole distorts. Hems for safe edges and stiffness.
- Hardware: PEM-style self-clinching nuts, studs and standoffs instead of welded nuts; check
  minimum sheet thickness and edge distance in the hardware maker's table.
- Laser cut parts: kerf and tab/slot rules in `laser-cutting-cnc`.

## 5. Castings and others

- Die casting (zinc, aluminium): uniform walls, draft ~1-2°, generous radii, machining stock
  on precision faces. Sand casting: walls ≥ ~3-5 mm, larger draft and tolerances, machine
  critical faces. Investment casting: complex steel parts in medium volumes.
- Metal 3D printing (SLM/DMLS) and binder jetting: complex low-volume parts; supports and
  post-machining drive cost.

## 6. Assembly (DFA)

1. For each part ask: does it move relative to its neighbor, need a different material, or
   need to come apart for service? If none, merge it (Boothroyd-Dewhurst criterion).
2. Assemble top-down along one axis; self-locating features (pins, chamfers, bosses) so parts
   cannot go in wrong (poka-yoke); symmetric or clearly asymmetric parts.
3. Fasteners: one size and drive type across the product; fewer, larger screws; thread-forming
   screws into plastic bosses for low cycle counts; inserts for repeated service.
4. **Snap fits**: cantilever strain at the root ε ≈ 1.5·t·y/L² (t thickness, y deflection,
   L length, constant section). Keep ε under the resin supplier's allowable (unfilled ductile
   plastics often ~2-4%, glass-filled ~1-2%; use ~60% of it for repeated use). Root radius
   ≥ ~0.5x t. For FDM, orient the hook in-plane with the layers.
5. **Heat-set inserts** (printed and molded plastic): hole size and depth from the insert
   maker's table; ≥ ~1.5-2x insert diameter of material around; press with a soldering tip
   at the plastic's processing temperature, flush and square. Ultrasonic or press-in in
   production.
6. Cables, connectors and PCBs: assembly access for hands and tools; strain relief; no
   blind fastening.

## 7. Getting quotes

Package per part:
- **STEP** (AP214 or AP242) of the final geometry, in mm, one body per file or a clear
  assembly; native file optional.
- **2D drawing PDF** for anything beyond default tolerance: critical dimensions with
  tolerances, thread callouts (M5x0.8 - 6H, depth), datums, surface finish, general tolerance
  note (ISO 2768-m), material grade and temper, finish/color (RAL, anodize type, bead blast),
  edge break note, inspection needs (`technical-drawing`).
- Quantity breaks (1, 10, 50, 250) to see the tooling/piece curve; lead time; certificate needs
  (material cert 3.1, CoC, inspection report/FAI) only where required, since they add cost.

| Supplier type | Use |
|---|---|
| Instant-quote platforms (Xometry, Protolabs, Hubs) | Fast quotes, many processes; DFM feedback automated; EU entities exist |
| JLCCNC, PCBWay (CNC, sheet, molding, printing) | Low price from China; add shipping, import duty and VAT, longer lead time, check tolerance capability |
| Local machine shop / tôlier / mouliste | Best for iteration, tight tolerances, advice; call before sending, ask about their stock, tooling and K-factor |

- Read the DFM feedback: "unmachinable radius", "thin wall", "undercut" flags mean redesign,
  not just a price. Ask what one change would cut cost most.
- Compare quotes on the same spec (material, finish, tolerances, certs, incoterm, shipping,
  duty). Imports into the EU/France: VAT and duty apply; low-value consignment rules are
  changing, check current. Inquiry and comparison letters: `business-inquiries-quotes`.
- First article: measure critical dimensions and fit before releasing the batch.

## Traps

| Trap | Fix |
|---|---|
| Sharp internal corners on a CNC part | Radius ≥ tool radius, dogbones for square mates |
| Tight tolerance on every dimension | ISO 2768-m default, tolerance only functions |
| Printed-prototype geometry sent to a molder | Redesign for uniform wall, draft, no undercuts |
| Molded part without draft | ≥ 0.5-1°, more with texture |
| Hole too close to a bend | ≥ 2.5x t + R from bend |
| Using 6061-T6 for tight bends | 5052-H32 / 5754 |
| Quotes compared on price only | Same spec, duty, shipping, lead time, quality docs |
| Anodized fit too tight | Allow coating growth or mask |
| Snap fit cracks at root | Lower strain (longer, thinner, tapered hook), add root radius |

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

The process was chosen from a quantity-cost comparison; the part follows that process's
rules (radii, walls, draft, bends, access); tolerances and finish are only as tight as the
function needs; part count was challenged for DFA; the quote package (STEP, drawing,
material, finish, quantities) is complete; DFM feedback from the supplier is resolved and a
first article was checked.
