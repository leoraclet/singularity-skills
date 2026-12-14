# Optimization and Operations Research: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [HiGHS documentation](https://ergo-code.github.io/HiGHS/dev/) — LP/MILP/QP solver options, `highspy` API, MPS/LP file formats.
- [OR-Tools](https://developers.google.com/optimization) — CP-SAT, routing, linear solver wrapper; [CP-SAT primer](https://d-krupke.github.io/cpsat-primer/) for modeling tips.
- [SCIP Optimization Suite](https://www.scipopt.org/) — MINLP, branch-and-price framework; Apache-2.0.
- [CVXPY](https://www.cvxpy.org/) — DCP rules, solver backends, parameters for re-solves.
- [Pyomo](https://www.pyomo.org/) and [JuMP](https://jump.dev/) — algebraic modeling in Python and Julia.
- [Gurobi documentation](https://docs.gurobi.com/) (paid, free academic) — parameter reference, IIS, numerical guidelines.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| LP/MILP | [HiGHS](https://github.com/ERGO-Code/HiGHS) | MIT; best free LP/MILP, default in SciPy `milp` |
| Scheduling, CP, integer logic | [OR-Tools CP-SAT](https://github.com/google/or-tools) | Apache-2.0; parallel portfolio, interval vars |
| MINLP / global | [SCIP](https://github.com/scipopt/scip) + [PySCIPOpt](https://github.com/scipopt/PySCIPOpt) | Apache-2.0 / MIT |
| Convex modeling | [CVXPY](https://github.com/cvxpy/cvxpy) | Apache-2.0 |
| Algebraic modeling | [Pyomo](https://github.com/Pyomo/pyomo), [PuLP](https://github.com/coin-or/pulp), [JuMP](https://github.com/jump-dev/JuMP.jl) | BSD-style / MIT-style; solver-agnostic |
| Nonlinear local | [Ipopt](https://github.com/coin-or/Ipopt) | EPL-2.0; interior point, needs good starts |
| Optimal control, NLP with AD | [CasADi](https://github.com/casadi/casadi) | LGPL-3.0 |
| Black-box tuning | [Optuna](https://github.com/optuna/optuna) | MIT; TPE, CMA-ES, pruning |
| Commercial MILP | Gurobi, CPLEX, Xpress, COPT (paid) | Free academic licences; check current terms |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

No mature MCP server as of Nov 2026: candidates found were stale or archived. Call solvers
from Python (`highspy`, `ortools`, `cvxpy`) via shell, or run code in a notebook through
[jupyter-mcp-server](https://github.com/datalayer/jupyter-mcp-server) (Datalayer, BSD-3-Clause).

## Learning (books, courses, guides)
- Williams, *Model Building in Mathematical Programming* (Wiley) — formulation craft, logical constraints.
- Bertsimas and Tsitsiklis, *Introduction to Linear Optimization* — duality, sensitivity.
- Boyd and Vandenberghe, [*Convex Optimization*](https://web.stanford.edu/~boyd/cvxbook/) — free PDF; recognizing convexity.
- Conforti, Cornuéjols, Zambelli, *Integer Programming* (Springer) — formulations, valid inequalities.
- [Gurobi modeling examples](https://github.com/Gurobi/modeling-examples) — Jupyter notebooks of classic OR models.

## Quick references
- [MIPLIB](https://miplib.zib.de/) — benchmark instances and known optima.
- [Mittelmann benchmarks](https://plato.asu.edu/bench.html) — independent solver comparisons.
- [Gurobi numerical guidelines](https://docs.gurobi.com/projects/optimizer/en/current/concepts/numericguide.html) — coefficient ranges, scaling.

## Communities / where experts answer
- [Operations Research Stack Exchange](https://or.stackexchange.com/) — modeling and solver questions.
- [JuMP Discourse](https://discourse.julialang.org/c/domain/opt/13) — optimization in Julia.
- [OR-Tools discussions](https://github.com/google/or-tools/discussions) — CP-SAT and routing.
