---
name: optimization-operations-research
description: Formulating and solving optimization models (LP, MILP, QP, convex, nonlinear, constraint programming) and choosing a solver (HiGHS, OR-Tools CP-SAT, SCIP, Gurobi, CPLEX, IPOPT, CVXPY, Pyomo, PuLP, JuMP). Use when building a scheduling, rostering, routing, assignment, bin-packing, knapsack, facility-location, production-planning or blending model, when a MILP is slow or infeasible, when reading duals or sensitivity, or when choosing heuristics or metaheuristics because exact solving fails. Also for staff, employee or nurse shift schedules with rules. Mots-clés FR — recherche opérationnelle, optimisation linéaire, programmation linéaire en nombres entiers, PLNE, solveur, ordonnancement, planification de tournées, problème d'affectation, bin packing, programmation par contraintes, métaheuristique, prix duaux, analyse de sensibilité, big-M, planning du personnel, horaires, équipes, gardes, emploi du temps
license: MIT
---

# Optimization and Operations Research

Continuous local optimization of smooth functions (scipy `minimize`, root finding, gradient
checks) is in `numerical-computing`; this skill covers modeling decisions as math programs.

## Workflow

1. **Write the model on paper first**: sets/indices, parameters (data), decision variables with
   units and bounds, objective, constraints. Name each constraint family. Done when a colleague
   can check every constraint against the business rule it encodes.
2. **Classify** (decides the solver): all linear + continuous = LP; some integers = MILP;
   quadratic convex objective = QP/MIQP; provably convex (DCP rules) = conic via CVXPY;
   smooth nonconvex = NLP (local optimum only); combinatorial with logical/time constraints =
   CP. Never feed a nonconvex model to a convex solver and trust "optimal".
3. **Build on a toy instance** (3-5 items) whose optimum you know by hand. Solve, check the
   answer, then scale.
4. **Validate the solution independently**: recompute objective and every constraint from the
   returned values in plain code (not the modeling layer). Check the solver status, not just
   that values exist.
5. **Scale up and measure**: time, MIP gap, bound progress. Tune the formulation before
   tuning solver parameters.
6. **Report**: objective, gap (`(incumbent - bound)/incumbent`), status, solve time, which
   constraints bind, and what-if results.

## Solver choice

| Problem | Default (free) | Upgrade / alternative |
|---|---|---|
| LP, MILP (general) | HiGHS (via `highspy`, PuLP, Pyomo, JuMP, linopy) | Gurobi, CPLEX, Xpress, COPT (paid, free academic); SCIP |
| Scheduling, rostering, puzzles, pure integer with logic | OR-Tools CP-SAT | Gurobi; CP Optimizer (paid, part of CPLEX) |
| Vehicle routing (VRP, TSP, time windows) | OR-Tools Routing; CP-SAT for small exact | PyVRP (HGS), LKH-3 for TSP; commercial routing APIs |
| Convex (LS, LASSO, portfolio, SOCP, SDP) | CVXPY (Clarabel/SCS/OSQP backends) | MOSEK (paid, free academic) |
| MINLP, nonconvex global | SCIP (Apache-2.0) | Gurobi (nonconvex MIQCP), BARON (paid) |
| Smooth NLP, optimal control | IPOPT via Pyomo, JuMP or CasADi | KNITRO (paid) |
| Black-box, expensive simulator | Optuna, Nevergrad, Bayesian optimization | Surrogate + MILP |

Modeling layer: PuLP for quick MILPs, Pyomo for large/NLP/decomposition, JuMP (Julia) for
speed and solver breadth, CVXPY only for convex, CP-SAT's own Python API for CP. Keep the
model solver-agnostic so a free solver can be swapped for a paid one.

## Modeling patterns

- **Assignment** (workers to tasks): `x[i,j]` binary, each task once, capacity per worker. Pure
  assignment is totally unimodular; the LP relaxation is integral, so it solves instantly.
- **Bin packing / cutting stock**: assignment formulation is weak and symmetric; add
  `y[b] >= y[b+1]` (use bins in order), or use column generation (patterns) for many identical
  items. CP-SAT `add_cumulative`/`add_no_overlap_2d` for 2D.
- **Scheduling**: prefer CP-SAT interval variables (`new_interval_var`, `add_no_overlap`,
  `add_cumulative`, optional intervals for alternatives) over MILP big-M disjunctions. For MILP,
  time-indexed formulations (binary per job per slot) are tight but grow with horizon/slot
  size; pick the coarsest acceptable time step.
- **Facility location**: link `x[i,j] <= y[j]` per pair (strong) rather than
  `sum_i x[i,j] <= n*y[j]` (weak aggregate).
- **Fixed cost / on-off**: `q <= U*y` with the tightest U from data, or an indicator constraint.
- **Piecewise-linear costs**: solver PWL/SOS2 support instead of hand-built binaries.
- **Either-or, if-then**: indicator constraints (Gurobi, CPLEX, SCIP, CP-SAT `only_enforce_if`)
  before big-M.
- **Multi-objective**: lexicographic (solve priority 1, fix its value with a small tolerance,
  solve priority 2) or weighted sum with normalized terms; say which.
- **Soft constraints**: slack variables with explicit penalty costs; report which slacks are
  nonzero (they explain "infeasible" business rules).

## Traps

| Trap | Fix |
|---|---|
| Big-M too large (1e6 "to be safe") | Weak relaxation plus numerical trouble; compute M per constraint from bounds; use indicators |
| Coefficients span > 1e6 or tiny values near tolerances (1e-6) | Rescale units (k€, hours); solvers warn about coefficient range, read the log |
| Symmetry (identical machines, vehicles, bins) | Ordering constraints, aggregate identical resources, or solver symmetry settings |
| Reading LP duals from a MILP | Duals are undefined for MILP; fix the integers and re-solve the LP to get conditional duals |
| Shadow price used outside its range | Valid only within the RHS ranging interval (sensitivity report) |
| "Infeasible" with no clue | Compute an IIS (Gurobi `computeIIS`, HiGHS/SCIP equivalents) or add slacks to locate conflicting constraints |
| "Unbounded" | Missing bound or wrong sign on objective; add finite bounds on every variable |
| Status `feasible`/time limit reported as optimal | Report status and gap; a 5 % gap is not "optimal" |
| CP-SAT with float data | CP-SAT is integer-only; scale and round coefficients, document the scaling |
| Strict inequalities, `x != y` in MILP | Use `>= y + epsilon` with epsilon above feasibility tolerance, or CP |
| Nonconvex NLP "solved" | IPOPT returns a local optimum; multistart or a global solver, report as local |
| Default MIP gap (1e-4 relative in HiGHS `mip_rel_gap` and Gurobi `MIPGap`) | Set the gap to what the business needs (often 1 %) to cut runtime |

## When exact solving fails

1. Improve the formulation first: tighter bounds, stronger linking, symmetry breaking, valid
   inequalities, decomposition (time windows, regions), rolling horizon.
2. Give the solver a warm start (heuristic solution) and a time limit; keep the bound for the
   gap.
3. Heuristics: greedy construction, then local search (2-opt, swap, insert); large
   neighbourhood search (fix most variables, re-solve a sub-MILP) is usually the best value
   for effort.
4. Metaheuristics (simulated annealing, tabu, genetic algorithms) only with a fair benchmark
   against the solver under the same time budget; report the lower bound from the LP relaxation
   so the heuristic's quality is measurable.

## Sensitivity and reporting

- LP: report shadow prices of binding constraints, reduced costs, and ranging; explain each in
  business units ("one more hour of machine B is worth 42 € up to 10 h").
- MILP: run scenarios (re-solve with changed data) instead of quoting duals.
- Stochastic data: compare expected-value solution vs scenario-based (two-stage) model; robust
  optimization if worst case matters.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

The model is written down with named constraint families; it reproduces a hand-solved toy
instance; the returned solution passes an independent constraint and objective check; status,
gap and solve time are reported; and binding constraints or scenarios are explained in
business units.
