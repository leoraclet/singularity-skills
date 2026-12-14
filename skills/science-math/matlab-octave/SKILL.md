---
name: matlab-octave
description: Writing, testing and maintaining MATLAB and GNU Octave code — vectorization, preallocation and the profiler, live scripts, toolboxes, Simulink basics and code generation pointers, App Designer, matlab.unittest, MATLAB Engine for Python and calling Python from MATLAB, version control of .m, .mlx and .slx files, Octave compatibility, migration to Python and NumPy, and licensing (home, student, campus) versus free Octave. Use when writing or debugging .m files, porting MATLAB code to Octave or Python, speeding up slow MATLAB code, setting up MATLAB tests or CI, putting MATLAB or Simulink projects under git, or choosing between MATLAB, Octave and Python. Mots-clés FR — MATLAB, Octave, script MATLAB, fonction MATLAB, vectorisation, Simulink, live script, boîte à outils, toolbox, portage MATLAB vers Python, NumPy, licence MATLAB, tests unitaires MATLAB, App Designer
license: MIT
---

# MATLAB and GNU Octave

Numerical stability is in `numerical-computing`; control design in `control-systems`;
Python-side code in `python-engineering`; plots in `data-visualization`.

## First checks

1. **Which environment?** `version`, `ver` (installed toolboxes), `exist('OCTAVE_VERSION','builtin')`
   (nonzero in Octave). A function in a toolbox the user lacks is a dead end; check `ver`
   before using `fitlm`, `lsim`, `optimproblem`, etc., and offer a base-MATLAB or Octave
   package (`pkg load statistics/control/optim/signal`) alternative.
2. **Release matters**: MATLAB ships R20xxa (March) and R20xxb (September); features such as
   `arguments` blocks, string arrays, local functions in scripts, `dictionary` and the plain
   text live script format require recent releases. State the minimum release in the header.
3. **Toolbox-free core first** when the code must run on Octave or other people's machines.

## Writing good MATLAB

- **Preallocate** arrays (`zeros(n,1)`, `cell(n,1)`, `strings(n,1)`) before loops; growing
  arrays in a loop is quadratic.
- **Vectorize** when it is clearer (element-wise `.*`, `./`, `.^`, logical indexing, implicit
  expansion); loops are JIT-compiled and fine when vectorization needs giant temporaries.
- Use functions, not scripts, for anything reused: scripts share the base workspace and leak
  variables. Validate inputs with an `arguments` block (MATLAB) or `validateattributes`/
  `inputParser` (portable to Octave).
- Never `eval`, `assignin`, `global` for data flow; never `clear all` inside functions (it
  also clears compiled code and breakpoints).
- `A \ b` for linear systems (never `inv(A)*b`); `'` is conjugate transpose, `.'` is plain
  transpose (bug with complex data).
- Tables and `datetime` for tabular/time data; `readtable`/`writetable` with explicit
  `VariableNamingRule` and `opts = detectImportOptions(...)` for reproducible imports.
- Performance: measure first with `profile on ... profile viewer` and `timeit`; then
  preallocate, vectorize, avoid repeated I/O and `num2str` in loops, use `parfor`
  (Parallel Computing Toolbox) or `gpuArray` only when the profile shows compute-bound work.

## Testing and CI

- `matlab.unittest`: class-based tests (`matlab.unittest.TestCase`) or function-based;
  run with `runtests` and assert with `verifyEqual(actual, expected, 'AbsTol', 1e-12)`.
  Build automation with `buildtool` (`buildfile.m`).
- CI: MathWorks GitHub Actions (`matlab-actions/setup-matlab`, `run-tests`) and equivalents
  for GitLab/Azure/Jenkins; check licensing terms for private repos.
- Octave: `%!test` and `%!assert` blocks in the function file, run with `test fname`.
  Code meant for both: plain `assert` scripts or MOxUnit.

## Live scripts, apps, Simulink

- Live scripts were binary `.mlx` (zip of XML), which git cannot diff. R2025a added a
  plain-text live code `.m` format (opt-in in Settings > Editor/Debugger) and R2026b made it
  the default for new live scripts; prefer it for anything under version control. Keep reusable logic in function `.m` files
  and use live scripts for narrative and reports.
- App Designer `.mlapp` is binary; keep logic in separate classes/functions so the app file
  only wires the UI. Octave has no App Designer; use `figure`/`uicontrol` GUIs or a web UI.
- Simulink `.slx` is binary: use MATLAB Projects plus the Simulink comparison/merge tools
  (`visdiff`), register them as git difftool/mergetool, and mark `*.slx *.mlx *.mlapp *.mat`
  as `binary` in `.gitattributes`. Commit small, model-reference big models.
- Simulink basics: fixed-step solver for anything going to code generation or hardware;
  variable-step for plant simulation; log signals instead of scopes for analysis.
- Code generation (all paid toolboxes): MATLAB Coder (`codegen`, `%#codegen` pragma, fixed
  sizes and types), Simulink Coder / Embedded Coder for embedded C, HDL Coder for FPGA. Check
  generated code against the MATLAB reference with the same inputs (SIL/PIL).

## MATLAB and Python together

- Python from MATLAB: `pyenv` to select the interpreter (must be a supported version for the
  release), then `py.module.func(args)`, `pyrun`, `pyrunfile`. Convert explicitly
  (`double(pyarray)`, `py.numpy.array(...)`).
- MATLAB from Python: `pip install matlabengine` with the version matching the installed
  MATLAB release; `eng = matlab.engine.start_matlab()`; `eng.quit()` in `finally`.
- Use this for gradual migration: wrap legacy MATLAB, compare outputs, then replace.

## Octave compatibility

| MATLAB | Octave note |
|---|---|
| `"text"` is a string object | Double quotes make a char array with escape processing |
| `string`, `dictionary`, `arguments` blocks | Missing or partial; use char/cellstr, `containers.Map`, `inputParser` |
| Toolboxes | Octave Forge packages cover parts (`control`, `signal`, `statistics`, `optim`); APIs differ |
| Simulink, App Designer, live scripts | Not available |
| Octave-only syntax (`#` comments, `!=`, `++`, `endfunction`, `printf`) | Avoid in shared code; MATLAB rejects some of it |
| Plot styling and figure export | Output differs; re-check figures |

Run the test suite on both when "compatible" is a requirement.

## Migration to Python/NumPy

| MATLAB | NumPy / SciPy | Trap |
|---|---|---|
| `A(1)`, `A(end)` | `A[0]`, `A[-1]` | 1-based vs 0-based; `find` indices shift by one |
| `A(2:5)` | `A[1:5]` | End-inclusive vs end-exclusive |
| `A * B`, `A .* B` | `A @ B`, `A * B` | `*` means element-wise in NumPy |
| `A'` | `A.conj().T` | `.T` does not conjugate |
| `zeros(3)` | `np.zeros((3,3))` | `np.zeros(3)` is a 1-D vector |
| `size(A,1)` | `A.shape[0]` | 1-D arrays have no row/column orientation |
| `B = A; B(1)=0` | `B = A.copy()` | NumPy slices are views; MATLAB copies on write |
| `std(x)` | `np.std(x, ddof=1)` | NumPy default ddof=0 |
| `A \ b` | `np.linalg.solve` / `lstsq` | Use `lstsq` for non-square |
| `ode45`, `fminsearch`, `interp1` | `solve_ivp(RK45)`, `minimize(method="Nelder-Mead")`, `np.interp`/`interp1d` | Tolerance defaults differ; compare outputs |
| Column-major storage | Row-major default | Reshape order: use `order="F"` to match |

Port with a golden-output test: save MATLAB outputs (`.mat`, read with `scipy.io.loadmat`),
assert the Python version matches within tolerance.

## Licensing (verify current terms and prices on mathworks.com)

- MATLAB Home: personal, non-commercial use only. Student: enrolled students, coursework.
  Campus-Wide licences: check with the university IT. Commercial work needs a standard
  licence; using Home/Student for paid work breaches the licence.
- MATLAB Online has a free basic tier with limited hours (check current).
- GNU Octave is GPL-3.0, free for any use including commercial; good for running existing
  scripts and teaching, not a substitute for Simulink or toolboxes.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

The target environment (MATLAB release and toolboxes, or Octave version) is stated and the
code runs there; tests pass with `runtests` (or `test` in Octave); slow code was profiled
before optimizing; binary files (`.slx`, `.mlx`, `.mlapp`, `.mat`) are handled in git; and any
port to Python matches golden outputs within a stated tolerance.
