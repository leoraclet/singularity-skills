---
name: fea-simulation
description: Finite element analysis (FEA) of mechanical parts done so the numbers can be trusted — FEA vs hand calcs, geometry simplification, element types (tet10, hex, shell, beam), mesh convergence, boundary conditions and stress singularities, linear static vs modal vs buckling vs nonlinear and contact, thermal-structural coupling, reading von Mises vs principal stress and stress concentrations, units, and verification and validation (ASME V&V 10, NAFEMS). Tools CalculiX (FreeCAD FEM, PrePoMax), Code_Aster, Elmer, Fusion, SolidWorks, Ansys. Use when setting up or reviewing a stress, deflection, vibration, buckling or thermal-stress simulation, when FEA results look wrong or too high, or when deciding whether to simulate at all. Mots-clés FR — calcul éléments finis, simulation FEA, maillage, convergence du maillage, conditions aux limites, contrainte de von Mises, analyse modale, flambement, simulation mécanique, Code_Aster, singularité de contrainte, calcul de structure, RDM numérique
license: MIT
---

# FEA Simulation

FEA is a hand calculation with more ways to be wrong. Do the hand calc first
(`mechanical-design`); the simulation must agree with it or explain why not. CAD prep and the
FreeCAD FEM click path live in `freecad`; material values in `materials-selection`.

## 1. Simulate or not

| Situation | Decision |
|---|---|
| Beam, plate, pressure vessel, bolt, shaft with textbook load case | Hand calc (Roark's, Shigley); FEA only to check |
| Complex geometry, load path unclear, stress concentration not in tables | FEA, linear static |
| Natural frequencies vs a motor/fan/road excitation | Modal FEA |
| Thin walls or slender struts in compression | Buckling FEA, then nonlinear if near the limit |
| Large deflection, yielding, gaps closing, bolted joints opening | Nonlinear (geometry, material, contact); budget 5-10x the time |
| Part is cheap to test and failure is harmless | Print or machine it and test; skip FEA |
| Safety-critical (lifting, pressure, people) | FEA plus code calc plus physical test; get a qualified engineer to sign |

## 2. Workflow (each step has a check)

1. **Question**: write the one output you need (max stress at fillet A, first mode, buckling
   load factor) and the acceptance limit. Check: a number and a pass/fail limit exist.
2. **Hand estimate**: order of magnitude for stress, deflection, frequency. Check: written down.
3. **Simplify geometry**: remove cosmetic fillets, logos, threads, small holes far from the
   region of interest; keep fillets where you read stress. Use symmetry (half/quarter) with
   symmetry BCs only if geometry, loads and supports are all symmetric (never for modal or
   buckling unless you also run the full model, since antisymmetric modes vanish).
   Midsurface thin parts for shells. Check: no slivers or tiny faces left (they wreck the mesh).
4. **Units**: pick one consistent set. Most solvers (CalculiX, Code_Aster) have no units.
   mm-N-t-s gives MPa, density in t/mm³ (steel 7.85e-9), mm/s². Check: model mass matches CAD.
5. **Material**: E, ν, density, yield/UTS, α for thermal; for plastics use the value at
   service temperature and creep modulus for sustained loads. Check: grade and source named.
6. **Supports and loads** (section 4). Check: reaction forces sum to applied loads.
7. **Mesh and converge** (section 3). Check: target result changes under ~5% between the last
   two refinements.
8. **Solve, inspect** deformed shape at exaggerated scale first; it must move the way you
   expect. Then read results (section 6).
9. **Verify and validate** (section 7), then report: assumptions, BCs, mesh study, comparison
   to hand calc, margin (`technical-reports`).

## 3. Elements and meshing

| Geometry | Element | Rules |
|---|---|---|
| General 3D solid | Quadratic tetrahedra (tet10, C3D10) | Default. Linear tet4 is far too stiff in bending: never for stress |
| Prismatic / sweepable | Hex20 or hex8 with incompatible modes (C3D8I) | Better accuracy per DOF; avoid reduced-integration hex8 without enough layers (hourglassing) |
| Thin walls, t/L under ~1/10 | Shell (S8R, DKT) | Needs midsurface; solids need 2-3 quadratic elements through thickness instead |
| Frames, trusses, long slender members | Beam (B32) / truss | Get section orientation right; stress at joints is not captured |
| Bolts | Beam or simplified solid with preload | Do not mesh threads |

- Size: global coarse, local refinement where stress matters: at least 3-4 quadratic elements
  across a fillet radius and through a bending thickness.
- Quality: aspect ratio under ~5-10 in the region of interest; Jacobian checks pass.
- **Convergence study**: run 3 meshes with refinement factor ~1.5-2 at the region of
  interest; plot the target result vs element count or size. Converging = curve flattens.
  Result that keeps rising with each refinement = a **singularity**, not a real stress.
- Mesh tools: Gmsh and Netgen (FreeCAD, PrePoMax), SMESH (Salome), commercial mesher in
  Ansys/SolidWorks/Fusion.

## 4. Boundary conditions: where most wrong answers come from

- **Fixed support on a face is infinitely stiff**: it creates fake stress peaks at its edges
  and makes the part too stiff. Model the real support: bolt holes with cylindrical/radial
  constraints or a bolt-and-washer footprint, a compliant mount with springs, or include the
  mating part with contact.
- Constrain exactly the rigid body motion (6 DOF in 3D) and no more for free-floating
  parts (inertia relief or minimal 3-2-1 constraints); over-constraining blocks thermal growth
  and Poisson contraction, creating fake stress.
- **Point loads and point supports are singular** (infinite stress in theory): spread over a
  realistic patch; bearing loads as a cosine/projected pressure on the half bore.
- Sharp re-entrant corners give stress that grows forever with refinement. Either model the
  real fillet radius, or read stress away from it (Saint-Venant: about one wall thickness away)
  and use a K_t from Peterson's for the local peak.
- Gravity, preload, thermal, pressure: include every load in the hand calc's free-body
  diagram. Load cases separate, combinations in the solver or by superposition (linear only).

## 5. Analysis type

| Type | Use | Traps |
|---|---|---|
| Linear static | Small deflection, stress below yield, fixed contact | Linear results scale with load; a result above yield means "yields", not the real stress |
| Modal (frequency) | Resonance vs excitation, stiffness check | Unconstrained model gives 6 zero modes (fine); check effective mass participation (aim over ~80-90% in the excitation direction); mass of attached parts as point masses |
| Linear buckling (eigenvalue) | Load factor for slender/thin compression | Non-conservative for imperfection-sensitive shells and cylinders: apply knockdown factors or run nonlinear with an imperfection scaled from the first mode; safety factor on buckling higher than on stress |
| Nonlinear geometric | Large deflection, membranes, snap fits | Turn on NLGEOM; load in increments |
| Nonlinear material | Yielding, plastics, rubber (hyperelastic) | Needs true stress-strain curve; bilinear is the minimum for metals |
| Contact | Bolted joints, press fits, gaps | Start bonded, then frictionless, then friction; check penetration and contact pressure; convergence trouble = add stabilization or refine contact faces |
| Thermal-structural | Expansion stress, mismatched materials | Run thermal (steady or transient), map temperatures to the structural mesh; check α and the stress-free reference temperature |
| Harmonic / random / transient dynamic | Vibration response, shock | Damping value drives the answer: use measured or standard (2-5% for bolted metal structures is a common assumption, verify) |

Fatigue: FEA gives stress amplitude and mean at the hot spot; apply S-N or Goodman per
`mechanical-design`, with the surface and size factors.

## 6. Reading results

- **Von Mises** for ductile metal yield checks. **Max principal** (tensile) for brittle
  materials: cast iron, glass, ceramics, many filled plastics and FDM parts across layers.
  Fatigue crack direction follows principal stress; von Mises has no sign.
- Average vs unaveraged nodal stress: a large difference in the region of interest means the
  mesh is too coarse there.
- Stress concentrations: real ones converge with refinement around a modeled fillet; singular
  ones don't (section 4). Do not report the singular peak as max stress.
- Check deflection against stiffness requirement: often the governing criterion, not stress.
- Report reaction forces, max displacement, stress at the named locations, safety factor =
  allowable / converged stress.
- Color plot range: legend autoscales to the peak; set it to the allowable so red means fail.

## 7. Verification and validation

- **Verification** (equations solved right): mesh convergence, reaction balance, unit/mass
  check, hand calc agreement (within ~10-20% in a simple region; explain larger gaps).
  Run a NAFEMS benchmark or a textbook case once when adopting a new solver or element.
- **Validation** (right equations for reality): compare to a test: dial gauge deflection,
  strain gauge at a known location (not at the peak), measured natural frequency (tap test
  with a phone accelerometer app or microphone FFT for maker work). Calibrate stiffness of
  supports, then predict.
- Standards: ASME V&V 10 (solid mechanics V&V), NAFEMS guidance and benchmarks. Engineering
  codes (Eurocode, pressure equipment, lifting) set the allowable and method: FEA does not
  replace them.

## 8. Tools

| Tool | License / cost | Use |
|---|---|---|
| CalculiX (`ccx`) | GPL-2.0 | Solver behind FreeCAD FEM and PrePoMax; Abaqus-like input deck |
| FreeCAD FEM | LGPL-2.1 | Free, integrated with CAD; good for linear static, modal, thermal (`freecad`) |
| PrePoMax | GPL-3, Windows | Best free CalculiX GUI: contact, nonlinear, imports STEP |
| Code_Aster / Salome-Meca | GPL, EDF (France) | Industrial-grade nonlinear, fatigue, dynamics; steep curve; French documentation is primary |
| Elmer | GPL/LGPL, CSC Finland | Multiphysics (thermal, electromagnetic, fluid-structure) |
| Fusion Simulation, SolidWorks Simulation | Paid (Fusion cloud solves use credits, check current) | Designer FEA inside CAD; same BC traps apply |
| Ansys Mechanical, Abaqus | Paid, industry standard | Ansys Student is free with node limits (check current) |

Mesh study, BC choices and the comparison with the hand calc are deliverables, not extras.

## Traps

| Trap | Fix |
|---|---|
| Max stress at a fixed edge or sharp corner | Singularity: model real support/fillet, read away from it |
| Stress far above yield in linear static | It means yielding; run nonlinear material or redesign |
| tet4 mesh "converged" too stiff | Use tet10 |
| Results off by 1e3 or 1e6 | Inconsistent units (density, E in Pa vs MPa) |
| Symmetry used for modal/buckling | Full model, or check antisymmetric modes |
| Bonded contact everywhere | Joints that can open or slide need contact |
| Pretty contour accepted without hand check | Hand calc and reaction check first |
| FDM part modeled isotropic | Use weaker inter-layer properties; principal stress across layers |

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

A hand estimate exists; units, mass and reaction forces check; supports model real
stiffness; the target result converged (under ~5% change) and singularities were excluded;
the right stress measure was compared with a stated allowable; the result agrees with the
hand calc or test, or the difference is explained; assumptions are written in the report.
