# Python Engineering: ecosystem

Libraries and frameworks by domain. Core tooling (uv, Ruff, mypy/pyright, pytest, Hypothesis,
coverage, Pydantic/msgspec/attrs, pip-audit) is in [resources.md](resources.md), not repeated
here. Follow the repo's existing stack first; add a dependency only when the stdlib falls short.

## Contents
- [Web backend](#web-backend)
- [CLI and TUI](#cli-and-tui)
- [GUI desktop and mobile](#gui-desktop-and-mobile)
- [Graphics, visualization 3D, and games](#graphics-visualization-3d-and-games)
- [Simulation and scientific computing](#simulation-and-scientific-computing)
- [Data science and dataframes](#data-science-and-dataframes)
- [AI/ML and LLM clients](#aiml-and-llm-clients)
- [Networking and communication](#networking-and-communication)
- [Hardware and instruments](#hardware-and-instruments)
- [Cybersecurity and cryptography](#cybersecurity-and-cryptography)
- [Databases and ORM](#databases-and-orm)
- [Concurrency and async](#concurrency-and-async)
- [Testing (beyond pytest)](#testing-beyond-pytest)

## Web backend

| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| JSON/HTTP API | [FastAPI](https://github.com/fastapi/fastapi) | [Litestar](https://github.com/litestar-org/litestar), Django REST Framework, Django Ninja | MIT; Pydantic models, OpenAPI generated, async. Litestar MIT, faster msgspec path |
| Full-stack site, admin, auth, ORM | [Django](https://github.com/django/django) | | BSD-3-Clause; batteries included, LTS releases, strongest security track record |
| Small sync app or legacy | [Flask](https://github.com/pallets/flask) | Quart (async Flask) | BSD-3-Clause; minimal, huge extension ecosystem |
| ASGI server | [Uvicorn](https://github.com/encode/uvicorn) | Granian, Hypercorn; Gunicorn for WSGI | BSD-3-Clause |
| Background jobs | [Celery](https://github.com/celery/celery) | Dramatiq, RQ, arq, Temporal | BSD-3-Clause; pick RQ/Dramatiq for simpler needs |

API design rules: `api-design`; security testing: `web-app-security-testing`.

## CLI and TUI

| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| CLI from type hints | [Typer](https://github.com/fastapi/typer) | [Click](https://github.com/pallets/click), `argparse` (stdlib) | MIT; Typer builds on Click. Use argparse for zero-dependency scripts |
| Colored output, tables, progress | [Rich](https://github.com/Textualize/rich) | tqdm (progress only) | MIT; respect `NO_COLOR` and non-TTY output |
| Full TUI apps | [Textual](https://github.com/Textualize/textual) | prompt_toolkit, urwid | MIT; CSS-like layout, testable with its pilot API |
| Distribute a CLI | `uv tool install` / pipx | PyInstaller, Nuitka (single binary) | Declare `[project.scripts]` entry points |

## GUI desktop and mobile

| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Professional cross-platform desktop | [PySide6](https://doc.qt.io/qtforpython-6/) (Qt for Python) | PyQt6 (GPL or paid) | LGPL-3.0 (official Qt binding); widgets, QML, charts. PyQt6 needs a commercial license for closed apps |
| Simple tool UI, zero deps | Tkinter (stdlib) | | Ships with Python (check the OS package on Linux); use `ttk` themed widgets |
| Real-time tools, plots, debug UIs | [Dear PyGui](https://github.com/hoffstadt/DearPyGui) | | MIT; GPU-accelerated immediate-mode UI |
| Touch / mobile | [Kivy](https://github.com/kivy/kivy) | [Flet](https://github.com/flet-dev/flet) (Flutter-based), [Toga](https://github.com/beeware/toga) (BeeWare, native widgets) | Kivy MIT; Flet Apache-2.0; Toga BSD-3-Clause, packaged with Briefcase |
| Web-style UI for internal tools | Streamlit / NiceGUI / Gradio | | Faster than a desktop toolkit when a browser is fine |

## Graphics, visualization 3D, and games

| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| 2D games | [pygame-ce](https://github.com/pygame-community/pygame-ce) | [Arcade](https://github.com/pythonarcade/arcade) | pygame-ce LGPL-2.1, the actively maintained pygame fork; Arcade MIT, modern OpenGL API |
| 3D engine | [Panda3D](https://github.com/panda3d/panda3d) | Ursina (on Panda3D), Godot with GDScript instead | BSD-3-Clause; for serious 3D games prefer a C#/C++ engine |
| Raw OpenGL | [ModernGL](https://github.com/moderngl/moderngl) | PyOpenGL, wgpu-py (WebGPU) | MIT; shader-first, much less boilerplate than PyOpenGL |
| Large-data interactive plots (GPU) | [VisPy](https://github.com/vispy/vispy) | fastplotlib, pyqtgraph | BSD-3-Clause |
| Meshes, CFD/FEA results, VTK | [PyVista](https://github.com/pyvista/pyvista) | Mayavi, trimesh (mesh processing) | MIT; pythonic VTK wrapper |
| Image processing | [Pillow](https://github.com/python-pillow/Pillow) | OpenCV (`opencv-python`), scikit-image | MIT-CMU; keep Pillow patched (image parsing CVEs) |

## Simulation and scientific computing

| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Arrays and linear algebra | [NumPy](https://github.com/numpy/numpy) | | BSD-3-Clause; vectorize instead of Python loops |
| ODEs, optimization, signal, stats, sparse | [SciPy](https://github.com/scipy/scipy) | | BSD-3-Clause; `solve_ivp`, `optimize`, `signal` |
| Symbolic math | [SymPy](https://github.com/sympy/sympy) | | BSD-3-Clause; `lambdify` to turn results into fast NumPy functions |
| Discrete-event simulation | [SimPy](https://gitlab.com/team-simpy/simpy) | salabim | MIT; process-based queues and resources |
| Finite elements (PDEs) | [FEniCSx (DOLFINx)](https://github.com/FEniCS/dolfinx) | Firedrake, scikit-fem | LGPL-3.0; MPI-parallel; install via conda or Docker |
| Speed up numeric loops | [Numba](https://github.com/numba/numba) | Cython, write the kernel in Rust (PyO3) | BSD-2-Clause; `@njit` on NumPy-style code |
| Autodiff, GPU/TPU arrays | [JAX](https://github.com/jax-ml/jax) | PyTorch | Apache-2.0; pure functions, `jit`, `vmap`, `grad` |
| Units | [Pint](https://github.com/hgrecco/pint) | astropy.units | BSD-3-Clause |

Method choice and numerical stability: `numerical-computing`, `physical-modeling`.

## Data science and dataframes

| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Dataframes, ecosystem compatibility | [pandas](https://github.com/pandas-dev/pandas) | | BSD-3-Clause; most libraries accept it. Use Copy-on-Write semantics and Arrow-backed dtypes |
| Fast dataframes, lazy queries | [Polars](https://github.com/pola-rs/polars) | | MIT; multi-threaded, lazy API, much faster than pandas on large data |
| SQL on files and dataframes | [DuckDB](https://github.com/duckdb/duckdb) | | MIT; queries Parquet/CSV/pandas/Polars in-process |
| Columnar interchange, Parquet | [PyArrow](https://github.com/apache/arrow) | | Apache-2.0; the common memory format between the three above |
| Static plots, publication figures | [matplotlib](https://github.com/matplotlib/matplotlib) | [seaborn](https://github.com/mwaskom/seaborn) (statistical) | matplotlib PSF-style; seaborn BSD-3-Clause |
| Interactive plots | [Plotly](https://github.com/plotly/plotly.py) | [Altair](https://github.com/vega/altair) (declarative Vega-Lite), Bokeh | MIT / BSD-3-Clause |
| Notebooks | [JupyterLab](https://github.com/jupyterlab/jupyterlab) | [marimo](https://github.com/marimo-team/marimo) | BSD-3-Clause / Apache-2.0; marimo notebooks are plain .py files, reactive, git-friendly |
| Dashboards | Streamlit | Panel, Dash | Apache-2.0 |

Statistics method choice: `data-analysis-statistics`.

## AI/ML and LLM clients

| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Deep learning | [PyTorch](https://github.com/pytorch/pytorch) | JAX (+ Flax), Keras 3 | BSD-3-Clause; dominant in research and production |
| Classical ML | [scikit-learn](https://github.com/scikit-learn/scikit-learn) | XGBoost, LightGBM (tabular boosting) | BSD-3-Clause; pipelines prevent train/test leakage |
| Pretrained models | [Hugging Face transformers](https://github.com/huggingface/transformers) | sentence-transformers, diffusers | Apache-2.0; check each model's own license |
| LLM serving (self-hosted) | [vLLM](https://github.com/vllm-project/vllm) | SGLang, llama.cpp (llama-cpp-python), Ollama | Apache-2.0; paged attention, OpenAI-compatible server |
| Hosted LLM APIs | Official SDKs: `anthropic`, `openai`, `google-genai` | LiteLLM (multi-provider) | MIT/Apache-2.0; prefer the provider SDK for new features |
| Agent and RAG frameworks | [Pydantic AI](https://github.com/pydantic/pydantic-ai) | [LangGraph](https://github.com/langchain-ai/langgraph), [LlamaIndex](https://github.com/run-llama/llama_index) | MIT; start with plain SDK calls, add a framework only for real orchestration needs |
| Experiment tracking | MLflow | Weights & Biases (paid tiers) | Apache-2.0 |

Training workflow and evaluation: `ml-engineering`; LLM apps: `llm-application-development`.

## Networking and communication

| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| HTTP client (sync + async) | [HTTPX](https://github.com/encode/httpx) | requests (sync only), [aiohttp](https://github.com/aio-libs/aiohttp) | BSD-3-Clause; always set timeouts. aiohttp Apache-2.0, also a server |
| gRPC | [grpcio](https://github.com/grpc/grpc) | betterproto | Apache-2.0; generate stubs with grpcio-tools |
| WebSocket | [websockets](https://github.com/python-websockets/websockets) | aiohttp, Starlette/FastAPI endpoints | BSD-3-Clause |
| MQTT | [paho-mqtt](https://github.com/eclipse-paho/paho.mqtt.python) | aiomqtt (asyncio wrapper) | EPL-2.0/EDL-1.0; v2 API changed callback signatures |
| Serialization | `json` (stdlib), msgspec, [orjson](https://github.com/ijl/orjson) | protobuf, MessagePack, CBOR (cbor2) | Never pickle across a trust boundary |
| Packet crafting / analysis | [Scapy](https://github.com/secdev/scapy) | dpkt, pyshark | GPL-2.0; only on networks you are authorized to test |
| SSH automation | [Paramiko](https://github.com/paramiko/paramiko) | Fabric, asyncssh | LGPL-2.1 |

Debugging the network itself: `network-debugging`; field buses: `embedded-protocols`.

## Hardware and instruments

| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Lab instruments (SCPI over USB/GPIB/LAN) | [PyVISA](https://github.com/pyvisa/pyvisa) | pyvisa-py backend (pure Python), PyMeasure | MIT; set timeouts and termination characters explicitly |
| Serial ports, UART | [pySerial](https://github.com/pyserial/pyserial) | pyserial-asyncio | BSD-3-Clause; stable and slow-moving. Always set `timeout` |
| Modbus | pymodbus | minimalmodbus | BSD-3-Clause |
| CAN bus | python-can | cantools (DBC decoding) | LGPL-3.0 |
| Microcontrollers | MicroPython / CircuitPython | | Subset of Python on the device; see `embedded-c-firmware` for C |

## Cybersecurity and cryptography

| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Cryptography primitives, X.509 | [cryptography](https://github.com/pyca/cryptography) | | Apache-2.0/BSD; use its high-level recipes (Fernet, AESGCM) |
| libsodium (NaCl boxes, signing) | [PyNaCl](https://github.com/pyca/pynacl) | | Apache-2.0; hard-to-misuse API |
| Password hashing | argon2-cffi | bcrypt | MIT; never plain SHA for passwords |
| Secrets and tokens | `secrets` (stdlib) | | Never `random` for security values |
| Static security lint | [Bandit](https://github.com/PyCQA/bandit) | Ruff `S` rules, Semgrep | Apache-2.0 |
| CTF / exploit development | [pwntools](https://github.com/Gallopsled/pwntools) | | MIT (mostly); for CTFs and authorized testing only |

Review crypto use: `crypto-review`; app security: `secure-code-review`.

## Databases and ORM

| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| ORM / SQL toolkit | [SQLAlchemy](https://github.com/sqlalchemy/sqlalchemy) 2.x | SQLModel (SQLAlchemy + Pydantic), Django ORM, Peewee | MIT; use the 2.0-style `select()` API and typed `Mapped[]` columns |
| PostgreSQL driver | [psycopg 3](https://github.com/psycopg/psycopg) | asyncpg (async, fastest) | LGPL-3.0; sync and async, server-side binding |
| Migrations | [Alembic](https://github.com/sqlalchemy/alembic) | Django migrations | MIT; review autogenerated migrations by hand |
| SQLite | `sqlite3` (stdlib) | | Parameterized queries only (`?` placeholders) |
| Redis | redis-py | | MIT; includes asyncio client |

Schema and query design: `databases-sql`.

## Concurrency and async

| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Async I/O | `asyncio` (stdlib) | [AnyIO](https://github.com/agronholm/anyio), Trio | AnyIO MIT, structured concurrency on asyncio or Trio |
| CPU parallelism | `concurrent.futures.ProcessPoolExecutor` | multiprocessing, free-threaded build, Dask, Ray | Check library support before relying on free-threading |
| Distributed dataframes/tasks | Dask | Ray, Polars streaming | BSD-3-Clause |

Patterns and races: `concurrency-programming`.

## Testing (beyond pytest)

| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Async tests | [pytest-asyncio](https://github.com/pytest-dev/pytest-asyncio) | AnyIO pytest plugin | Apache-2.0 |
| Parallel test runs | [pytest-xdist](https://github.com/pytest-dev/pytest-xdist) | | MIT; `-n auto` |
| HTTP mocking | [respx](https://github.com/lundberg/respx) (HTTPX) | responses (requests), pytest-httpserver | BSD-3-Clause |
| Snapshot tests | [syrupy](https://github.com/syrupy-project/syrupy) | inline-snapshot | MIT |
| Real dependencies in tests | [Testcontainers](https://github.com/testcontainers/testcontainers-python) | | Apache-2.0; real Postgres/Redis in Docker |
| Multi-version matrix | [nox](https://github.com/wntrblm/nox) | tox | Apache-2.0; sessions are Python code |
| Browser end-to-end | Playwright for Python | Selenium | Apache-2.0 |
| Load testing | [Locust](https://github.com/locustio/locust) | | MIT |
| Mutation testing | mutmut | cosmic-ray | BSD-3-Clause |

Strategy and test levels: `testing-strategy`.
