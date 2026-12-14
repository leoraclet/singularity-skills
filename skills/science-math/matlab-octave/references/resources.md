# MATLAB and GNU Octave: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [MATLAB documentation](https://www.mathworks.com/help/matlab/) (paid product) — language, functions, release notes per release.
- [Plain text live script format](https://www.mathworks.com/help/matlab/matlab_prog/plain-text-file-format-for-live-scripts.html) — diffable live scripts.
- [matlab.unittest framework](https://www.mathworks.com/help/matlab/matlab-unit-test-framework.html) — tests, fixtures, `buildtool`.
- [Call Python from MATLAB](https://www.mathworks.com/help/matlab/call-python-libraries.html) and [MATLAB Engine API for Python](https://www.mathworks.com/help/matlab/matlab-engine-for-python.html).
- [GNU Octave documentation](https://docs.octave.org/latest/) — language, packages, differences.
- [Octave NEWS](https://octave.org/news.html) — current release and changes.
- [NumPy for MATLAB users](https://numpy.org/doc/stable/user/numpy-for-matlab-users.html) — official translation table.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| MATLAB and toolboxes | [MATLAB](https://www.mathworks.com/products/matlab.html) | (paid); Home and Student editions for non-commercial use |
| Free MATLAB-compatible | [GNU Octave](https://octave.org/) | GPL-3.0 |
| Octave packages | [Octave Packages](https://gnu-octave.github.io/packages/) | Various free licences; `pkg install` |
| Editor | [MATLAB extension for VS Code](https://github.com/mathworks/MATLAB-extension-for-vscode) | MathWorks; needs MATLAB for full features |
| Python bridge | [matlabengine on PyPI](https://pypi.org/project/matlabengine/) | MathWorks; version must match MATLAB release |
| CI | [MATLAB GitHub Actions](https://github.com/matlab-actions) | MathWorks; setup, run tests, run build |
| Portable unit tests | [MOxUnit](https://github.com/MOxUnit/MOxUnit) | MIT; runs on MATLAB and Octave |
| Linting | `checkcode` / Code Analyzer (built in) | MATLAB; flags preallocation and deprecated calls |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Run and test code in a local MATLAB | [MATLAB MCP Core Server](https://github.com/matlab/matlab-mcp-server) | Official (MathWorks), MathWorks license; needs a licensed local MATLAB; executes code in your session |

No mature Octave MCP server; run `octave --no-gui --eval` or `octave script.m` via shell.

## Learning (books, courses, guides)
- [MATLAB Onramp](https://matlabacademy.mathworks.com/) — free self-paced courses (MathWorks account).
- Altman, *Accelerating MATLAB Performance* (CRC) — profiling and speed-ups.
- [Loren on the Art of MATLAB / MathWorks blogs](https://blogs.mathworks.com/) — idioms and new features.

## Quick references
- [MATLAB release notes](https://www.mathworks.com/help/matlab/release-notes.html) — when a function was added or changed.
- [Octave differences from MATLAB (wiki)](https://wiki.octave.org/Differences_between_Octave_and_Matlab) — compatibility list.

## Communities / where experts answer
- [MATLAB Answers](https://www.mathworks.com/matlabcentral/answers/) — official Q&A, staff participate.
- [Octave Discourse](https://octave.discourse.group/) — Octave help and development.
- [Stack Overflow matlab tag](https://stackoverflow.com/questions/tagged/matlab) — general questions.
