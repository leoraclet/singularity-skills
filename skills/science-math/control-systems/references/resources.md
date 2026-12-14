# Control Systems: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [python-control](https://python-control.readthedocs.io/) — transfer functions, state space, Bode/Nyquist, margins, LQR, discretization in Python.
- [python-control `stability_margins`](https://python-control.readthedocs.io/en/latest/generated/control.stability_margins.html) — returns GM, PM and stability margin sm = 1/Ms in one call.
- [SciPy signal](https://docs.scipy.org/doc/scipy/reference/signal.html) — filters, `cont2discrete`, step/impulse responses without extra dependencies.
- [GNU Octave control package](https://gnu-octave.github.io/packages/control/) — free MATLAB-compatible control toolbox for existing `.m` scripts.
- [MATLAB Control System Toolbox](https://www.mathworks.com/products/control.html) (paid) — industry standard; PID Tuner and System Identification Toolbox for plant fitting.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Analysis and design | python-control + SciPy | BSD; margins, root locus, LQR, Kalman gains |
| System identification from logs | [SysIdentPy](https://sysidentpy.org/) | BSD-3; ARX/NARX fits from recorded step/PRBS data |
| MPC and optimal control | [CasADi](https://web.casadi.org/) | LGPL-3; nonlinear optimization with automatic differentiation for MPC |
| Plant + controller simulation | [OpenModelica](https://openmodelica.org/) | OSMC-PL/GPL; acausal multi-domain plant models |
| Convex controller synthesis | [CVXPY](https://www.cvxpy.org/) | Apache-2.0; LMIs and constrained least squares |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Control design in MATLAB (Control System Toolbox, Simulink) | [MATLAB MCP Core Server](https://github.com/matlab/matlab-mcp-server) | Official (MathWorks), MathWorks license; needs a local MATLAB install (paid); runs code in your MATLAB session, stdio |
| python-control / CasADi work in a notebook | [jupyter-mcp-server](https://github.com/datalayer/jupyter-mcp-server) | Community (Datalayer), BSD-3-Clause; edits and runs cells in a live Jupyter kernel; stdio or HTTP |

No mature MCP server as of Nov 2026 for python-control, CasADi or OpenModelica; drive them via Python scripts and OMPython / `omc` scripts.

## Learning (books, courses, guides)
- [Skogestad, SIMC PID tuning rules (paper, corrections, extensions)](https://skoge.folk.ntnu.no/publications/2003/tuningPID/) — model-based PI/PID settings from FOPDT, the half rule, and how to choose τc.
- [Feedback Systems, Åström and Murray](https://fbswiki.org/) — free textbook; the best single reference for loop shaping, margins, and PID.
- [Control Tutorials for MATLAB and Simulink](https://ctms.engin.umich.edu/) — worked examples (motor speed/position, cruise control) from modeling to digital control.
- [Underactuated Robotics (MIT)](https://underactuated.mit.edu/) — free course notes on LQR, trajectory optimization, MPC.
- [PID Without a PhD, Tim Wescott](https://www.wescottdesign.com/articles/pid/pidWithoutAPhd.pdf) — practical embedded PID: integrator clamping, sample rates, tuning by hand.
- Skogestad, "Simple analytic rules for model reduction and PID controller tuning" (J. Process Control, 2003) — the SIMC tuning rules from a first-order-plus-dead-time fit.
- Åström and Hägglund, *Advanced PID Control* (ISA, 2006) — anti-windup, setpoint weighting, derivative filtering, autotuning in depth.
- [Steve Brunton, Control Bootcamp (YouTube)](https://www.youtube.com/@Eigensteve) — short lectures on state space, controllability, LQR, Kalman filters.
- [Brian Douglas / MATLAB Tech Talks (YouTube)](https://www.youtube.com/@BrianBDouglas) — intuitive videos on PID, discretization, Kalman filters.

## Communities / where experts answer
- [Electrical Engineering Stack Exchange](https://electronics.stackexchange.com/) — embedded and motor-control loop questions (tag `control-system`, `pid-controller`).
- [Robotics Stack Exchange](https://robotics.stackexchange.com/) — controllers on robots and drives.
