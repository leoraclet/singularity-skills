---
name: mechanical-design
description: Engineering mechanical parts and assemblies that work — load paths and free-body diagrams, stress, stiffness, and deflection hand calculations, safety factors and fatigue, material selection, fasteners, preload and thread engagement, tolerances, fits, GD&T and stack-ups, bearings and shafts, thermal expansion, design for manufacturing per process, and sanity-checking FEA. Use when designing or reviewing a bracket, enclosure, mechanism, frame, or machine part, choosing materials or fasteners, setting tolerances and fits, or checking whether a part will break, bend, or wear. Also for bolt tightening torque, bolt grade and thread size. Mots-clés FR — conception mécanique, résistance des matériaux, RDM, calcul de contraintes, flèche, coefficient de sécurité, fatigue, boulonnage, visserie, ajustements, tolérancement, cotation fonctionnelle, roulements, arbres, dilatation thermique, calcul éléments finis, couple de serrage, vis, boulon, classe de qualité, précharge, filetage
license: MIT
---

# Mechanical Design

Numbers come from material datasheets and standards (ISO 286, ASME Y14.5 / ISO GPS,
fastener standards). Do the hand calculation before (and alongside) any simulation.

## 1. Loads first

List load cases: static, dynamic/impact (factor 2× for suddenly applied), cyclic, thermal,
transport/drop, assembly/misuse (someone will stand on it). Draw the free-body diagram and
follow the load path from load to ground; every joint in it must be checked.

## 2. Hand calculations

- Axial `σ = F/A`; bending `σ = M·c/I`; torsion `τ = T·r/J`; combine with von Mises for ductile materials.
- **Stiffness usually governs before strength**: cantilever tip deflection `δ = F·L³/(3·E·I)`.
  Doubling depth increases `I` by 8× for a rectangle; changing steel → aluminum cuts E by ~3×.
- Safety factor on yield: ~1.5-2 for well-known static loads, 2-4 for uncertain loads or
  materials, higher where failure hurts people (or as a standard requires: pressure vessels,
  lifting equipment, aerospace per NASA-STD-5001). State the factor on which property (yield,
  ultimate, buckling) and which load (limit vs. ultimate) explicitly.
- **Fatigue** for anything cyclic: stress concentrations (holes, sharp corners, threads, welds)
  multiply local stress (Kt 2-3 is common); use generous fillets; steel has an endurance limit,
  aluminum does not (design to a cycle count).
  Quick steel estimate: `S_e' ≈ 0.5·S_ut` (cap ~700 MPa for S_ut > 1400 MPa), then multiply by
  Marin factors (surface, size, load, temperature, reliability); a machined or as-forged
  surface and real size often halve it. Check alternating vs mean stress with modified Goodman
  (or Gerber/ASME-elliptic for less conservatism). Apply the fatigue notch factor `K_f`
  (from `K_t` and notch sensitivity) to alternating stress.
- Buckling for slender compression members (Euler `P_cr = π²·E·I/(K·L)²`, with end factor K),
  not just yield; below the transition slenderness use Johnson's parabola, since Euler
  overpredicts for short columns. Thin walls and plates buckle locally too.

## 3. Materials (check the datasheet grade and temper)

Aluminum 6061-T6 (yield ~275 MPa, easy to machine, anodize), 7075-T6 (stronger, less
corrosion resistant); steels (1018 mild, 4140 heat-treatable, 304/316 stainless); plastics
(POM/acetal for low friction, PA/nylon (absorbs moisture), PC, ABS, PEEK); creep under
sustained load matters for plastics. Galvanic corrosion between dissimilar metals in moisture.

## 4. Fasteners and joints

- Joints work by **preload** (clamp force), not bolt shear: tighten to a specified torque
  (~75% of proof load for reusable joints, ~90% for permanent, per fastener tables);
  `T ≈ K·F·d` with nut factor K ~0.2 dry steel, ~0.15-0.18 lubricated/plated: lubricant changes
  torque–tension a lot, and torque control alone scatters preload ±25% or more.
  Critical joints: full VDI 2230 or NASA-STD-5020 analysis (joint stiffness ratio, separation,
  embedding losses, fatigue of the bolt).
- Thread engagement: ≥ 1× diameter in steel, ~1.5-2× in aluminum, threaded inserts in plastics
  and soft metals. Locking: preload first, then threadlocker or locking features under vibration.
- Standardize sizes across the design (fewer tools, fewer part numbers).

## 5. Tolerances and fits

- Tolerance only what functions; default general tolerances for the rest: ISO 2768-1 (class
  m) for linear/angular sizes. ISO 2768-2 (geometric general tolerances) was withdrawn in 2021
  and replaced by ISO 22081; new drawings use ISO 22081 or explicit GD&T. US drawings: ASME
  Y14.5-2018 (still current, reaffirmed); state which system applies in the title block, since
  ISO GPS and ASME interpret the same symbols differently (independency vs. Rule #1 envelope).
- Fits (ISO 286, hole basis): H7/g6 sliding, H7/h6 locating, H7/k6 transition, H7/p6 press.
- **Stack-ups**: worst-case for safety/assembly-critical; RSS (statistical) for many
  independent dimensions with process control. GD&T (datums, position, flatness) states
  function better than ± chains.
- Thermal expansion: `ΔL = α·L·ΔT` (aluminum ~23, steel ~12 µm/m·K): mixed-material assemblies
  over temperature change fits.

## 6. Design for manufacturing

| Process | Rules |
|---|---|
| CNC machining | Internal corner radii ≥ tool radius; standard drill/tap sizes; avoid deep narrow pockets (depth ≤ ~4× tool diameter); minimize setups |
| Sheet metal | Inside bend radius ≥ thickness; holes ≥ ~2-2.5× thickness from bends; bend reliefs; constant thickness |
| Injection molding | Uniform wall thickness, draft 1-2°, ribs ~50-60% of wall, no undercuts without slides |
| 3D printing | `3d-printing` |

## 7. FEA sanity

Boundary conditions and contacts cause most wrong results; refine the mesh until results stop
changing (convergence); ignore singular stress peaks at sharp corners and point loads; compare
with the hand calculation (within ~20-30% or explain why). Open source: FreeCAD FEM (CalculiX; workflow in `freecad`), Elmer, Code_Aster.

Drawing content (views, dimensioning from datums, title block, revisions): `technical-drawing`.

For detailed material choice (plastics, alloys, food contact, finishes, galvanic pairs), see `materials-selection`.
For enclosure tooling choices and prototype-to-production stages of electronic products, see `hardware-product-development`.

Full FEA workflow (elements, convergence, BCs, V&V): `fea-simulation`; process selection and detailed DFM/DFA rules: `design-for-manufacturing`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

Every load case has a hand calculation (strength, stiffness, fatigue where cyclic) with stated
safety factors, critical fits and stack-ups are calculated, and the design follows the DFM
rules of its manufacturing process.
