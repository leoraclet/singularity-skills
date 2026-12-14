# Python Engineering: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [Python docs](https://docs.python.org/3/) — language, stdlib, and "What's New" per release.
- [Python release status](https://devguide.python.org/versions/) — supported versions and end-of-life dates.
- [What's New in Python 3.14](https://docs.python.org/3/whatsnew/3.14.html) / [3.15](https://docs.python.org/3.15/whatsnew/3.15.html) — lazy annotations, free-threading support, t-strings, remote pdb, forkserver default; UTF-8 default, lazy imports, `profiling` package.
- [PyPI trusted publishers](https://docs.pypi.org/trusted-publishers/) — OIDC publishing from CI without long-lived tokens.
- [Python free-threading guide](https://py-free-threading.github.io/) — library compatibility status and porting notes.
- [Python Packaging User Guide](https://packaging.python.org/) — pyproject.toml, building and publishing.
- [typing docs](https://typing.python.org/) — type system spec and guides (Protocol, TypedDict, generics).
- [PEP index](https://peps.python.org/) — PEP 8 style, PEP 621 project metadata, PEP 735 dependency groups.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Project, deps, venv, Python versions | [uv](https://docs.astral.sh/uv/) | MIT/Apache-2.0; fast, lockfile, replaces pip/pip-tools/pyenv |
| Lint + format | [Ruff](https://docs.astral.sh/ruff/) | MIT; replaces flake8, isort, black |
| Type checking | [mypy](https://mypy.readthedocs.io/) / [pyright](https://github.com/microsoft/pyright) | MIT; pyright faster, powers Pylance |
| Type checking (fast, Rust) | [ty](https://github.com/astral-sh/ty) / [pyrefly](https://github.com/facebook/pyrefly) | MIT; ty pre-1.0 (editor use); pyrefly stable since 1.0 (May 2026) |
| Testing | [pytest](https://docs.pytest.org/) | MIT; fixtures, parametrize, plugins |
| Property-based tests | [Hypothesis](https://hypothesis.readthedocs.io/) | MPL-2.0 |
| Coverage | [pytest-cov](https://pytest-cov.readthedocs.io/) / [coverage.py](https://coverage.readthedocs.io/) | MIT / Apache-2.0 |
| Boundary validation | [Pydantic](https://docs.pydantic.dev/) / [msgspec](https://msgspec.dev/) / [attrs](https://www.attrs.org/) + cattrs | MIT/BSD; pydantic v2 most common |
| Vulnerability audit | [pip-audit](https://github.com/pypa/pip-audit) | Apache-2.0; PyPA, uses OSV/PyPI advisories |
| Pre-commit hooks | [pre-commit](https://pre-commit.com/) | MIT |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Version-specific library docs | [Context7](https://github.com/upstash/context7) | Official (Upstash), MIT; check the version it returns |
| Symbol navigation, references, renames | [Serena](https://github.com/oraios/serena) | Community (Oraios), GPL-3.0-or-later (SolidLSP part MIT); LSP-backed, Pyright/Jedi for Python; stdio |

No mature MCP server as of Nov 2026 for uv, Ruff, mypy or pytest; run them via shell.

## Learning (books, courses, guides)
- [Official Python tutorial](https://docs.python.org/3/tutorial/) — fastest path for the language basics.
- *Fluent Python*, 2nd ed. (Luciano Ramalho) — idiomatic Python, data model, typing, async.
- *Robust Python* (Patrick Viafore) — types and design for maintainable code.
- [asyncio docs](https://docs.python.org/3/library/asyncio.html) — TaskGroup, timeouts, to_thread.
- [Real Python](https://realpython.com/) — practical tutorials (some paid content).

## Quick references and cheat sheets
- [mypy cheat sheet](https://mypy.readthedocs.io/en/stable/cheat_sheet_py3.html) — annotation syntax at a glance.
- [Ruff rules](https://docs.astral.sh/ruff/rules/) — what each rule code means.

## Communities / where experts answer
- [Python Discourse](https://discuss.python.org/) — core devs, packaging, typing discussions.
- [Stack Overflow `python` tag](https://stackoverflow.com/questions/tagged/python) — specific questions.
