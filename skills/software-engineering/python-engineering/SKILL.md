---
name: python-engineering
description: Modern, production-grade Python practice — project layout and packaging with pyproject.toml and uv, ruff for lint and format, type hints checked by mypy or pyright, pytest patterns, dataclasses and pydantic at boundaries, error handling, logging, async pitfalls, and common correctness traps. Use when writing, reviewing, or setting up a Python project, adding typing or tooling to Python code, packaging a library or CLI, or debugging a Python-specific gotcha. Also for datetime and time zone (naive vs aware) handling. Mots-clés FR — développement Python, programmation en Python, projet Python, packaging, environnement virtuel, typage, tests unitaires pytest, linter, bibliothèque Python, script Python, débogage Python, asynchrone, datetime, fuseau horaire, bonnes pratiques Python
license: MIT
---

# Python Engineering

Follow the repo's existing tools first; for new projects use the defaults below.

## Project setup

```bash
uv init --package myproj && cd myproj        # pyproject.toml + src/ layout
uv add httpx ; uv add --dev pytest ruff mypy  # deps into pyproject + uv.lock
uv run pytest ; uv run ruff check --fix . ; uv run ruff format . ; uv run mypy src
```

- `src/` layout (tests import the installed package, not the working directory).
- Single `pyproject.toml` for metadata and tool config; commit `uv.lock` for apps.
- Pin the Python version (`requires-python`, `.python-version`). Supported versions: check
  devguide.python.org/versions (each minor: ~2 years of bugfixes, then security-only to 5 years;
  e.g. Nov 2026: 3.11-3.15, 3.10 is EOL). Test the oldest and newest supported in CI.
- `uv add --dev` writes PEP 735 `[dependency-groups]` (not published extras). Publish with
  `uv build` + `uv publish` from CI using PyPI trusted publishing (OIDC), not an API token.

## Types

- Annotate public functions; run mypy (`strict = true` for new code) or pyright in CI. Astral's
  `ty` is fast but still pre-1.0 (0.0.x, diagnostics change between releases): fine in the
  editor, not yet a CI gate. Meta's `pyrefly` is stable since 1.0 (May 2026) and can gate CI,
  but its diagnostics differ from mypy's: don't mix gates on one codebase.
- 3.14+ evaluates annotations lazily (PEP 649): forward references need no quotes and
  `from __future__ import annotations` is unnecessary in 3.14+-only code. Read annotations at
  runtime with `annotationlib.get_annotations()`, not `__annotations__`.
- Modern syntax: `list[int]`, `X | None`, `typing.Self`, `Protocol` for duck typing, `TypedDict`
  for dict-shaped data, `@override`.
- Validate untrusted data at the boundary (pydantic v2 / msgspec / attrs + cattrs); use
  `@dataclass(frozen=True, slots=True)` internally.

## Correctness traps

| Trap | Fix |
|---|---|
| Mutable default `def f(x=[])` | `x: list \| None = None` then `x = [] if x is None else x` |
| Naive datetimes, `utcnow()` (deprecated 3.12) | `datetime.now(UTC)`; store UTC, convert at edges |
| Late-binding closures in loops | Default arg `lambda i=i: …` or `functools.partial` |
| `except Exception: pass` | Catch specific exceptions; re-raise with `raise … from e` |
| Float money | `decimal.Decimal` with explicit context, or integer cents |
| `is` for value comparison | `==` (only `is None`) |
| Bare `open()` encoding | `open(p, encoding="utf-8")` (UTF-8 is the default only from 3.15, PEP 686) |
| `return`/`break`/`continue` in `finally` (swallows the exception; `SyntaxWarning` 3.14+) | Move it after the `try` statement |
| f-string building SQL/HTML/shell | Parameterized queries / escaping APIs; 3.14 t-strings (`t"..."`) only with a library that consumes `Template` |
| `subprocess` with `shell=True` + user input | List args, no shell |
| `pickle`/`yaml.load` on untrusted data | `json`, `yaml.safe_load` |

## Errors and logging

- Exceptions for exceptional paths; define a small hierarchy per package (`class MyLibError(Exception)`).
- `logging.getLogger(__name__)` in libraries, configure handlers only in the application;
  lazy formatting `log.info("x=%s", x)`; `log.exception` inside `except`.

## Testing (pytest)

Fixtures over setup methods; `tmp_path`, `monkeypatch`, `pytest.mark.parametrize`;
`pytest -x -q --lf` for the fast loop; Hypothesis for property tests; coverage via `pytest-cov`.

## Async

Use `asyncio` only for I/O concurrency; never call blocking I/O in a coroutine (`asyncio.to_thread`).
Keep references to tasks (or use `asyncio.TaskGroup`, 3.11+) so they aren't garbage-collected;
set timeouts (`asyncio.timeout`). Stuck event loop: `python -m asyncio pstree PID` (3.14+).
CPU-bound work: `ProcessPoolExecutor`. Since 3.14 the default start method on Linux is
`forkserver`, not `fork`: workers no longer inherit module globals, so pass state explicitly
(and keep the `if __name__ == "__main__":` guard). The free-threaded build (`python3.14t`) is
officially supported since 3.14 but costs ~5-10% single-thread speed; use it only when every
C-extension dependency ships free-threaded (`cp314t`) wheels, and benchmark.

Debug a live process: `python -m pdb -p PID` (3.14+), `py-spy dump --pid PID`. Profile:
`python -m profiling.sampling` (3.15+), py-spy, or `cProfile` (the `profile` module is deprecated).

Libraries and frameworks by domain (GUI, graphics, simulation, data, AI, networking, security, ...): [references/ecosystem.md](references/ecosystem.md).

For porting MATLAB code to NumPy or calling MATLAB from Python, see `matlab-octave`.
Regex flavors, ReDoS and testing patterns: `regular-expressions`; R interop via reticulate: `r-programming`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

`ruff check`, `ruff format --check`, the type checker, and `pytest` all pass in CI on the
supported Python versions, and the lockfile is committed.
