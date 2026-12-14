---
name: numerical-computing
description: Correct and stable numerical code — floating point pitfalls, conditioning, solvers, ODE integration, optimization, fixed-point arithmetic, and validating simulations. Use when writing scientific/engineering computation, simulations, DSP or control math, fixed-point firmware math, or when numeric results are unstable, inaccurate, NaN, or differ across platforms. Mots-clés FR — calcul numérique, calcul scientifique, virgule flottante, erreur d'arrondi, conditionnement, résolution d'équations différentielles, optimisation, arithmétique à virgule fixe, simulation, résultat NaN, instabilité numérique
license: MIT
---

# Numerical Computing

## Floating point facts that cause bugs

- `0.1 + 0.2 != 0.3`. Compare with tolerance: `abs(a-b) <= max(rel*max(|a|,|b|), abs_tol)`
  (`math.isclose`, `np.isclose`). Choose `abs_tol` for values near zero.
- float64 ≈ 15-16 significant digits (ε ≈ 2.2e-16); float32 ≈ 7 (ε ≈ 1.2e-7). Above 2^53 (f64) /
  2^24 (f32) not every integer is representable (consecutive integers can't be distinguished).
- Low precision (ML, GPUs): float16 max 65504, ε ≈ 9.8e-4 (overflows easily: needs loss
  scaling); bfloat16 has f32's range but ε ≈ 7.8e-3 (~3 digits). Accumulate sums/reductions in
  float32 or wider; check `np.finfo(dtype)` instead of recalling limits.
- **Catastrophic cancellation**: subtracting nearly equal numbers loses digits. Rewrite:
  `log1p(x)`, `expm1(x)`, `hypot(a,b)`, stable quadratic formula
  (`q = -(b + sign(b)√disc)/2; x1 = q/a; x2 = c/q`), one-pass variance via Welford.
- Summing many terms: accumulate in higher precision or use compensated/pairwise sums.
  `math.fsum` is correctly rounded; Python ≥ 3.12 `sum()` of floats is compensated (Neumaier);
  `np.sum` is pairwise (error grows ~log n, but not along strided axes); a naive C/loop sum
  grows ~n·ε.
- `NaN != NaN`; NaN propagates silently. Check with `isnan`, assert finiteness at module
  boundaries. Inf from overflow: work in log space (`logsumexp`) for products of probabilities.
- Results differ across compilers/flags (`-ffast-math` breaks IEEE semantics and NaN checks),
  thread counts (reduction order), and BLAS libraries. Don't expect bitwise reproducibility.

## Linear algebra

- **Never invert a matrix to solve** `Ax=b`; use `solve`/factorizations (LU, Cholesky for SPD, QR
  for least squares, `lstsq`/SVD for rank-deficient).
- Check the condition number (`np.linalg.cond`): with κ ≈ 10^k you lose ~k digits. Rescale/
  nondimensionalize variables to similar magnitudes.

## ODEs and simulation

- Stiff system (fast + slow dynamics, explicit solver needs tiny steps)? Use an implicit
  method (`solve_ivp(method="BDF"/"Radau"/"LSODA")`). Non-stiff: RK45/DOP853.
- Set `rtol`/`atol` deliberately; verify by **halving the tolerance/step**: the answer must not
  change materially (convergence study).
- Energy-conserving systems over long horizons: symplectic integrators (Verlet/leapfrog).
- Validate against an analytic solution or a conserved quantity before trusting results.

## Derivatives

Forward differences: step h ≈ √ε·max(\|x\|, 1) (~1e-8 in f64); central differences:
h ≈ ε^(1/3)·max(\|x\|, 1) (~6e-6). Smaller h makes results worse (cancellation). For exact
derivatives use automatic differentiation (JAX, PyTorch, CasADi) or the complex-step method
for real-analytic code. Always check a hand-written gradient against finite differences.

## Optimization and root finding

Bracketing methods (`brentq`) are robust when you have a sign change; Newton is fast but needs
a good start. Scale parameters; provide gradients if possible; try multiple starting points for
non-convex problems; check the solver's success flag and the KKT/gradient at the result.

## Fixed point (firmware, FPGA, DSP)

- Define Q format per signal (e.g. Q1.15: range [-1, 1), LSB 2^-15). Track ranges through every
  operation: products double the fractional bits (Q15×Q15 → Q30 in 32 bits); shift with
  rounding (add 1<<(n-1) before >> n), not truncation, where bias matters.
- Saturate instead of wrapping on overflow (use saturating intrinsics). Edge case: in Q15,
  (−1)×(−1) = +1 is not representable, so the doubling shift after a Q15 multiply must saturate
  (what saturating multiply-doubling instructions do). Watch accumulator
  growth: summing N terms needs log2(N) guard bits.
- Validate against a float reference model with the same inputs; report max error in LSBs.

For LP/MILP/CP modeling and solver choice (HiGHS, CP-SAT, Gurobi), see `optimization-operations-research`.
For MATLAB and Octave code, testing and migration, see `matlab-octave`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

Results match an independent reference (analytic case, reference implementation, or refined
resolution) within a stated tolerance, and no NaN/Inf or solver-failure flags are present.
