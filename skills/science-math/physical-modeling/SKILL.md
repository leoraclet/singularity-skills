---
name: physical-modeling
description: Building and checking physics and engineering models — units and dimensional analysis, order-of-magnitude estimates, choosing approximations, and validating models against reality. Use when solving physics or engineering problems, estimating quantities, modeling thermal, mechanical, fluid, or electrical behavior, or sanity-checking calculated results. Also for back-of-the-envelope estimates, temperature rise and how hot a component gets. Mots-clés FR — modélisation physique, physique, analyse dimensionnelle, unités, ordre de grandeur, estimation, modèle thermique, mécanique des fluides, approximation, validation de modèle, exercice de physique, vérification de résultat, calcul rapide, estimation approximative, échauffement, température d'un composant
license: MIT
---

# Physical Modeling

## Workflow

1. **System and question**: draw the boundary; list inputs, outputs, and what must be predicted
   at what accuracy.
2. **Governing principles**: conservation (energy, mass, momentum, charge), constitutive laws
   (Ohm, Hooke, Fourier, ideal gas), constraints. Write them before plugging numbers in.
3. **Approximations, explicitly**: steady state vs. transient, lumped vs. distributed, linear vs.
   nonlinear, neglected terms. Justify each with a dimensionless ratio (e.g. Biot number < 0.1 →
   lumped thermal mass OK; Reynolds number → laminar/turbulent; wavelength vs. size → lumped
   circuit OK when length < λ/10).
4. **Solve symbolically first**, then substitute numbers. The symbolic form shows scaling and
   lets you check dimensions.
5. **Check**: units, order of magnitude, limiting cases, sign, symmetry.
6. **Validate** against data, a known result, or a more detailed model; state the error bars.

## Units discipline

- Carry units through every step, or use a library (`pint` in Python). Convert to SI at the
  start. Most catastrophic engineering errors are unit errors. Write values and units per
  NIST SP 811 (space between number and unit; write `2 µmol/mol` or `2 × 10⁻⁶` rather than
  the ambiguous "ppm"/"ppb").
- Every equation must be dimensionally homogeneous; arguments of `exp`, `log`, `sin` must be
  dimensionless.
- Watch: rad vs. deg; Hz vs. rad/s (ω = 2πf); dB (power 10·log, amplitude 20·log); gauge vs.
  absolute pressure; °C vs. K in ratios and radiation (T⁴ needs K); mil vs. mm; oz copper
  (1 oz ≈ 35 µm).

## Estimation (Fermi)

Decompose into factors you can bound; estimate each to within ×3; multiply; keep 1-2
significant figures. Cross-check with a second, independent decomposition. If they disagree
by >10×, one model is missing physics.

## Useful dimensionless checks

Reynolds (inertia/viscous) · Biot (internal/surface heat resistance) · Q factor · damping
ratio ζ · Mach · Nusselt · electrical length (l/λ) · Fourier number (diffusion time).

Buckingham π: n variables in k base dimensions → n − k independent dimensionless groups. Use it
to cut the parameter space before simulating or fitting, and to scale lab/model results to the
real system (match the governing groups, not the raw sizes).

## Thermal quick model (electronics)

T_junction = T_ambient + P × (θ_JC + θ_CS + θ_SA) or T_A + P × θ_JA for no heatsink, but θ_JA in
datasheets is measured on a specific JEDEC board, so real boards differ, often by 2×. Keep
margin to T_j,max (derate 10-20 °C), and remember that power often rises with temperature.
θ_JC assumes all heat leaves through the case, so it is only valid with a heatsink on that
face. To infer T_j from a measured package-top temperature, use ψ_JT (T_j ≈ T_top + ψ_JT·P),
not θ_JC or θ_JA. Prefer the vendor's thermal model or a board-level simulation when margin
is under ~20 °C.

For full electronics thermal design (heatsinks, TIMs, fans, derating, measurement), see `thermal-management`.

## Uncertainty and validation

- **Propagate uncertainty** (GUM, JCGM 100): for y = f(x₁…xₙ) with uncorrelated inputs,
  u(y)² = Σ (∂f/∂xᵢ)² u(xᵢ)². For products/quotients relative uncertainties add in quadrature;
  for y = x^n, u(y)/y = |n|·u(x)/x. Add covariance terms when inputs share a source. When f is
  strongly nonlinear or u is large, use Monte Carlo (JCGM 101: sample inputs, report the
  spread and a 95 % interval). Report expanded U = k·u (k = 2 ≈ 95 %) with its k.
- **Verification ≠ validation**: verification checks the equations are solved right (mesh/step
  convergence, code against an analytic case); validation checks they are the right equations
  (compare to measurement).
- **Validation metric** (ASME V&V 20 approach): comparison error E = S − D (simulation minus
  data); validation uncertainty u_val combines numerical, input and experimental uncertainty.
  If |E| ≲ u_val the model error is hidden in the noise (no better claim possible); if
  |E| ≫ u_val, E estimates the model error. Report E and u_val per validation point, plus the
  worst case over the range.
- Calibrate and validate on **separate data**, and use the model only inside the validated
  parameter range; extrapolation needs its own justification.

State the uncertainty of every result (GUM-style propagation, see `sensors-instrumentation`), validate against measurement before relying on it, and apply a stated safety margin or the governing code when a model sizes anything that can fail dangerously.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

Dimensions check, the limiting cases behave, the magnitude is plausible against a known
reference, and the stated approximations hold for the actual parameter values.
