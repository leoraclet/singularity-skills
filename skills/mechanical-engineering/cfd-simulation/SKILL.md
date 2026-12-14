---
name: cfd-simulation
description: Computational fluid dynamics (CFD) done so results can be trusted — deciding if CFD is needed vs correlations, setting up the domain, meshing with boundary layers and y+, choosing turbulence models (k-omega SST, realizable k-epsilon, laminar, LES), boundary conditions, steady vs transient, residuals and convergence monitors, mesh independence (GCI), validation, conjugate heat transfer and electronics cooling, with OpenFOAM, FreeCAD CfdOF, SimScale, SU2, Ansys Fluent and Icepak. Use when setting up or reviewing an airflow, pipe flow, drag, fan, duct, heat sink or enclosure cooling simulation, when a CFD run diverges or results look wrong, or when deciding whether to run CFD at all. Mots-clés FR — simulation CFD, mécanique des fluides numérique, écoulement, maillage couche limite, modèle de turbulence, OpenFOAM, convergence des résidus, refroidissement électronique, transfert thermique conjugué, perte de charge, traînée aérodynamique, simulation d'écoulement d'air
license: MIT
---

# CFD Simulation

CFD produces colorful wrong answers easily. Estimate first with correlations
(`physical-modeling`): pressure drop (Darcy-Weisbach, loss coefficients), drag (Cd tables),
heat transfer (Nusselt correlations, thermal networks in `thermal-management`). Run CFD only
when the answer depends on geometry no correlation covers.

## 1. CFD or not

| Need | Approach |
|---|---|
| Pipe/duct pressure drop, fan operating point | Correlations + fan curve; CFD only for odd fittings |
| Heatsink or enclosure temperature, first pass | Thermal resistance network (`thermal-management`) |
| Airflow distribution in a crowded enclosure, recirculation, hot spots | CFD (conjugate heat transfer) |
| Drag/lift of a non-standard shape | CFD, or a wind-tunnel/water test for a maker |
| Mixing, separation, vortex shedding, flow-induced noise | CFD (often transient) |
| Safety-critical (ventilation of hazardous gas, structural wind loads) | Codes and standards first; CFD with an experienced engineer |

## 2. Workflow (each step has a check)

1. **Question and target quantities**: pressure drop, force, max component temperature,
   flow split. Check: each has an acceptance limit and a hand estimate.
2. **Dimensionless numbers**: Re (pipe laminar under ~2300, turbulent above ~4000; external
   flows transition depends on geometry), Mach (compressible above ~0.3), Rayleigh for natural
   convection (turbulent above ~1e9). Check: flow regime decided before choosing models.
3. **Geometry cleanup**: extract the fluid volume, remove fasteners and tiny gaps that don't
   matter, close leaks (watertight). Electronics: boards as blocks with conductivity, packages
   as compact models (2R/Delphi). Check: fluid volume is a single closed solid.
4. **Domain**: external flow about 5 body lengths upstream, 10-20 downstream, 5 to the sides,
   blockage under ~3-5%; internal flow: extend outlets ~5-10 hydraulic diameters past the last
   feature so the outlet BC does not distort the flow. Check: no recirculation crossing the
   outlet.
5. **Mesh** (section 3). **Physics and BCs** (sections 4-5). **Run** (section 6).
6. **Mesh independence and validation** (section 7). Report like a test report
   (`technical-reports`): setup, mesh study, convergence evidence, comparison.

## 3. Mesh and y+

- Cell types: hex-dominant or polyhedral with prism layers at walls. Tools: snappyHexMesh and
  cfMesh (OpenFOAM, both inside CfdOF), Gmsh, Salome SMESH, Fluent Meshing.
- Refine where gradients are: walls, wakes, shear layers, jets, heatsink fins (at least
  ~3-5 cells across a fin gap; more for natural convection).
- **y+** (nondimensional first-cell height) decides the wall treatment:

| Wall treatment | y+ target | When |
|---|---|---|
| Wall-resolved (low-Re), k-omega SST | ~1 (under 5), 10-20 prism layers, growth ~1.1-1.2 | Separation, heat transfer at walls, drag |
| Wall functions | ~30-300 | Attached flows, large industrial domains, quick studies |
| Avoid | 5-30 (buffer layer) | Neither approach is valid there unless the solver blends (y+-insensitive treatments) |

Estimate first-cell height with a y+ calculator from Re and length, then **check y+ in the
results** and adjust. Quality: non-orthogonality under ~65-70°, skewness low (OpenFOAM
`checkMesh`), smooth size transitions.

## 4. Models

| Flow | Model |
|---|---|
| Low Re, laminar confirmed | Laminar (no turbulence model) |
| General internal/external, separation, heat transfer | k-omega SST (default) |
| Free shear, jets, mixing, wall functions | Realizable k-epsilon |
| Transition matters (low-Re airfoils, small drones) | SST with transition (gamma-ReTheta / gamma) |
| Unsteady vortices, acoustics, mixing detail | LES or DES: transient, fine mesh, 10-100x cost |
| Natural convection | Buoyancy (Boussinesq or variable density), gravity on; often laminar; add radiation |
| Electronics cooling | Conjugate heat transfer (fluid + solid regions), radiation surface-to-surface, fan curves |

Radiation is often a large share of heat loss in sealed or naturally cooled enclosures;
leaving it out overpredicts temperatures. Include it with real surface emissivity.

## 5. Boundary conditions

- Inlet: velocity or mass flow (incompressible), total pressure for fan-driven or open
  intakes; turbulence intensity (~1-5% for typical ducts) and length scale (~7% of hydraulic
  diameter) or viscosity ratio.
- Outlet: static pressure (gauge 0) far from features; avoid reversed flow at the outlet.
- Walls: no-slip, roughness if relevant, thermal BC (fixed T, heat flux, or coupled solid).
- Fans: fan curve (pressure vs flow) as an internal or boundary fan condition, not a fixed
  velocity; the operating point is the intersection with system resistance.
- Openings to ambient: pressure inlet/outlet both allowing inflow (OpenFOAM
  `totalPressure` + `pressureInletOutletVelocity`).
- Symmetry only when the flow is symmetric; wakes and natural convection plumes often are not.

## 6. Steady vs transient and convergence

- Start steady (SIMPLE/SIMPLEC). If residuals oscillate periodically and monitors never
  settle, the flow is unsteady: switch to transient (PIMPLE), Courant number under ~1 for
  accuracy (higher with implicit solvers, check time-step sensitivity), average over enough
  cycles after the initial transient.
- Converged means all of: residuals dropped ~3-4 orders (1e-4 or lower for most solvers);
  **monitored quantities flat** (pressure drop, force, max temperature) for several hundred
  iterations; mass and energy imbalance under ~0.1-1%. Residuals alone are not proof.
- Divergence fixes: check mesh quality first, then start first-order and switch to second,
  lower relaxation factors, initialize with potential flow (`potentialFoam`) or a coarse
  solution, check BC units and directions.
- Second-order discretization for final results; first-order upwind smears gradients.

## 7. Mesh independence and validation

- Run three meshes with refinement ratio at least ~1.3 per direction; compute the Grid
  Convergence Index (Roache; Celik et al. ASME JFE procedure) for each target quantity.
  Report the fine mesh value with its GCI uncertainty.
- Validate against a test or a published benchmark of similar physics before trusting
  absolute values: a heatsink against its datasheet curve, a duct against loss coefficient
  tables, a thermocouple or IR measurement on the prototype (`thermal-management`). Trends
  between design variants are more reliable than absolute numbers.
- Standard: ASME V&V 20 (CFD and heat transfer V&V); NASA Turbulence Modeling Resource for
  verification cases.

## 8. Tools

| Tool | License / cost | Use |
|---|---|---|
| OpenFOAM | GPL-3; two lines: openfoam.com (ESI/Keysight, vYYMM twice yearly) and openfoam.org (Foundation, numbered yearly) | Industrial-grade, CLI; solver names differ (Foundation uses `foamRun`/`foamMultiRun` modules, ESI keeps `simpleFoam`, `chtMultiRegionFoam`): match tutorials to your fork |
| FreeCAD CfdOF | LGPL-3 addon | GUI for OpenFOAM inside FreeCAD: meshing, BCs, runs; best FOSS entry point (`freecad`) |
| SU2 | LGPL-2.1 | Compressible aero, adjoint shape optimization |
| SimScale | Cloud, free Community plan with public projects and limited core hours (check current) | Browser CFD and CHT without a workstation |
| ParaView | BSD-3 | Post-processing for all of the above |
| Ansys Fluent, Icepak; Simcenter STAR-CCM+, Flotherm; SolidWorks Flow / FloEFD | Paid, industry standard | Icepak/Flotherm/FloEFD for electronics cooling; Ansys Student free with cell limits (check current) |

Hardware: steady RANS of ~1-5 M cells runs on a 16-32 GB desktop; scale RAM ~1-2 GB per
million cells (rough; check your solver). Run in parallel (`decomposePar`, `mpirun`).

## Traps

| Trap | Fix |
|---|---|
| y+ in buffer layer or wrong for the wall treatment | Compute, mesh, then check y+ in results |
| "Converged" from residuals while drag/temperature still drift | Monitor target quantities |
| Outlet too close, backflow at outlet | Extend domain |
| Natural convection without radiation | Add surface-to-surface radiation with emissivities |
| Fan as fixed velocity | Fan curve |
| Steady run of an unsteady flow | Transient, time-averaged |
| Single mesh result reported | Three-mesh GCI study |
| OpenFOAM tutorial from the other fork fails | Match the fork and version |
| Pretty streamlines without hand estimate | Correlation estimate first |

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

A correlation estimate exists; flow regime and model are justified; y+ matches the wall
treatment; BCs are physical (fan curves, far outlets, radiation where relevant); residuals
and target monitors converged with mass/energy balance; a three-mesh study gives the
uncertainty; the result was compared with a test, datasheet or benchmark, and the report
states assumptions and limits.
