# Numerical Computing: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [IEEE 754-2019](https://standards.ieee.org/ieee/754/6210/) (paid standard) — the floating-point specification; rounding, NaN, subnormals.
- [Goldberg, What Every Computer Scientist Should Know About Floating-Point Arithmetic](https://docs.oracle.com/cd/E19957-01/806-3568/ncg_goldberg.html) — the classic explanation of cancellation and error.
- [Python `math` module](https://docs.python.org/3/library/math.html) — `fsum`, `isclose`, `log1p`, `expm1`, `nextafter`, `ulp`.
- [NumPy `sum`](https://numpy.org/doc/stable/reference/generated/numpy.sum.html) and [Python `sum`](https://docs.python.org/3/library/functions.html#sum) — pairwise summation only along the fast axis; Python 3.12+ float `sum` is compensated.
- [NumPy `finfo`](https://numpy.org/doc/stable/reference/generated/numpy.finfo.html) — machine limits (eps, max, smallest normal) per dtype, including float16.
- [NumPy](https://numpy.org/doc/stable/) and [SciPy](https://docs.scipy.org/doc/scipy/) — `linalg.solve`, `cond`, `solve_ivp`, `optimize.brentq`, `logsumexp`.
- [LAPACK](https://www.netlib.org/lapack/) — the factorizations behind every `solve`; read the routine docs for conditioning estimates.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Rewrite inaccurate float expressions | [Herbie](https://herbie.uwplse.org/) | MIT; suggests numerically stable rewrites |
| See a float's bits | [Float Toy](https://evanw.github.io/float-toy/) | Free web tool; f16/f32/f64 layout |
| High precision reference | [mpmath](https://mpmath.org/) | BSD-3; check results to many digits |
| Stiff ODEs and DAEs | [SUNDIALS](https://computing.llnl.gov/projects/sundials) | BSD-3; CVODE/IDA, used under many wrappers |
| ODEs in Julia | [DifferentialEquations.jl (SciML)](https://docs.sciml.ai/) | MIT; widest solver selection |
| Convex optimization | [CVXPY](https://www.cvxpy.org/) | Apache-2.0; certifiable optimum for convex problems |
| Fixed-point DSP on Arm | [CMSIS-DSP](https://arm-software.github.io/CMSIS-DSP/) | Apache-2.0; Q7/Q15/Q31 kernels with saturation |
| Fixed-point design | [MATLAB Fixed-Point Designer](https://www.mathworks.com/products/fixed-point-designer.html) | (paid); range analysis and word-length selection |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Fixed-point design, MATLAB numerics | [MATLAB MCP Core Server](https://github.com/matlab/matlab-mcp-server) | Official (MathWorks), MathWorks license; needs a local MATLAB install (paid); runs code in your MATLAB session, stdio |
| mpmath / SciPy experiments in a notebook | [jupyter-mcp-server](https://github.com/datalayer/jupyter-mcp-server) | Community (Datalayer), BSD-3-Clause; edits and runs cells in a live Jupyter kernel; stdio or HTTP |
| High-precision reference values | [Wolfram Cloud MCP](https://www.wolfram.com/artificial-intelligence/mcp-service/) | Official (Wolfram), proprietary; free for limited personal use; remote; Wolfram Language and Wolfram\|Alpha computation |

No mature MCP server as of Nov 2026 for Herbie, SUNDIALS or CVXPY; use their CLI or Python APIs.

## Learning (books, courses, guides)
- [The Floating-Point Guide](https://floating-point-gui.de/) — short, practical answers to "why is 0.1+0.2 wrong".
- Higham, *Accuracy and Stability of Numerical Algorithms* (SIAM) — the reference on error analysis.
- Trefethen and Bau, *Numerical Linear Algebra* (SIAM) — conditioning, QR, SVD, stability.
- Hairer, Nørsett, Wanner, *Solving Ordinary Differential Equations I/II* — stiffness and solver choice.
- Nocedal and Wright, *Numerical Optimization* (Springer) — line search, trust region, KKT conditions.
- Hairer, Lubich, Wanner, *Geometric Numerical Integration* — symplectic integrators for long horizons.

## Communities / where experts answer
- [Computational Science Stack Exchange](https://scicomp.stackexchange.com/) — solver choice, stability, discretization.
- [Julia Discourse](https://discourse.julialang.org/) — active numerical-methods community (SciML).
