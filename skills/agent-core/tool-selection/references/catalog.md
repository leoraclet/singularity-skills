# Tool Catalog

Defaults per task. **FOSS first**; `(P)` = proprietary industry standard, listed only where it
dominates or no FOSS equivalent is comparable. Check current version, license, and maintenance
before recommending. This list ages. Last bulk check 2026-11-30: archive status, last push
and licence of ~240 linked GitHub repos via the GitHub API; flagged entries were changed.

## Contents

- Shell and code navigation
- Languages: tooling
- Testing and quality
- Data, math, and science
- Documents and diagrams
- Databases and messaging
- Infrastructure and DevOps
- Observability
- Security
- Electrical engineering and PCB
- Embedded
- Chip design and FPGA
- Mechanical, robotics, CAD

## Shell and code navigation

| Task | Default | Notes |
|---|---|---|
| Search code | ripgrep (`rg`) | fd for files (`fdfind` on Debian); fzf is interactive: humans only |
| Structural search/rewrite | ast-grep, Semgrep CE, comby | |
| JSON/YAML/CSV | jq (jqlang/jq), yq (mikefarah v4; a different Python `yq` exists), Miller (`mlr`), DuckDB for SQL over files | Tool list: dbohdan/structured-text-tools |
| Diff/merge | git, delta, difftastic | |
| Benchmark commands | hyperfine | |
| HTTP | curl; xh | HTTPie development has slowed |
| Version control | git (+ gh / glab CLIs) | |
| Shell scripts | shellcheck (GPL-3.0), shfmt, bash `-n` | |
| Task runners / watchers | just, make; watchexec, entr | |
| Bulk parallel | GNU parallel, `xargs -P` | |
| Find-replace | sd, ast-grep, `perl -pi -e` | |
| Command lookup | tldr (tealdeer client), `--help` | cheaper than man pages |
| Agent output compression | rtk-oss (Apache-2.0); context-mode (Elastic-2.0, **not FOSS**) | default rtk build includes BUSL-1.1 parts |

## Languages: tooling

| Language | Default stack |
|---|---|
| Python | uv (envs/deps), ruff (lint+format), mypy or pyright, pytest, Hypothesis |
| JS/TS | pnpm or npm, TypeScript, ESLint + Prettier (or Biome), Vitest/Jest, Playwright (e2e) |
| Rust | cargo, clippy, rustfmt, cargo-nextest, proptest, cargo-audit/cargo-deny |
| Go | go toolchain, golangci-lint, `go test -race`, govulncheck |
| C/C++ | CMake + Ninja, Clang/GCC, clang-tidy, clang-format, cppcheck, GoogleTest/Catch2, sanitizers, Conan or vcpkg |
| Java/Kotlin | Gradle or Maven, JUnit 5, SpotBugs, Error Prone |

## Testing and quality

Profilers: perf, py-spy, pprof, samply, heaptrack, memray, Valgrind. Fuzzing: libFuzzer, AFL++,
cargo-fuzz, Atheris, Jazzer. Mutation testing: mutmut, Stryker, cargo-mutants. Coverage:
coverage.py, llvm-cov/gcovr. Load testing: k6, Locust (wrk: no commits since 2023).

## Data, math, and science

| Task | Default |
|---|---|
| Dataframes | polars, pandas; DuckDB for analytical SQL |
| Numerics | NumPy, SciPy; Julia for heavy custom numerics |
| Symbolic math | SymPy; Maxima |
| Stats | statsmodels, scikit-learn, R (tidyverse) |
| ML | PyTorch, scikit-learn, Hugging Face |
| Plots | matplotlib, Plotly, Vega-Altair |
| Notebooks | Jupyter, marimo |
| Proofs | Lean 4 (mathlib), Rocq (formerly Coq), Isabelle |
| Control/DSP | python-control, SciPy.signal; GNU Octave; MATLAB/Simulink (P) |
| FEM/CFD | FEniCS, Elmer, OpenFOAM, CalculiX; ANSYS/COMSOL (P) |
| Units | pint |

## Documents and diagrams

Markdown + Pandoc; Typst or LaTeX for papers; MkDocs Material, Sphinx, or Docusaurus for doc sites;
Mermaid, PlantUML, Graphviz, D2 for diagrams-as-code; draw.io/diagrams.net for manual
diagrams; Vale for prose linting.

## Databases and messaging

PostgreSQL (default relational), SQLite (embedded/local), Valkey/Redis-compatible (cache),
ClickHouse or DuckDB (analytics), OpenSearch (search), NATS or Kafka (streaming; Redpanda is source-available, not FOSS, and its GitHub repo was archived in 2026),
RabbitMQ (queues). Migrations: Alembic, Flyway, sqlx/goose.

## Infrastructure and DevOps

| Task | Default |
|---|---|
| Containers | Docker/Podman, BuildKit, hadolint, dive |
| Orchestration | Kubernetes (k3s/kind for local), Helm or Kustomize |
| IaC | OpenTofu (FOSS fork) or Terraform (BUSL); Pulumi; Ansible for config |
| CI | GitHub Actions, GitLab CI, Woodpecker/Forgejo Actions (self-host) |
| GitOps | Argo CD, Flux |
| Secrets | OpenBao/Vault, SOPS + age, External Secrets |
| Policy/lint | Checkov, Trivy, kube-linter, Kyverno/OPA, actionlint, zizmor |

## Observability

OpenTelemetry (instrumentation), Prometheus + Alertmanager (metrics), Grafana (dashboards),
Loki or OpenSearch (logs), Tempo or Jaeger (traces).

## Security

| Task | Default |
|---|---|
| SAST | Semgrep CE, CodeQL (free for OSS), Bandit, gosec |
| Dependencies/SBOM | OSV-Scanner, Trivy, Syft + Grype, Dependency-Track |
| Secrets | gitleaks, TruffleHog |
| Web testing | OWASP ZAP; Burp Suite (P, de facto standard) |
| Network | nmap, Wireshark/tshark, Zeek, Suricata |
| Recon/vuln scan | Nuclei, OpenVAS/Greenbone; Nessus (P) |
| Reverse engineering | Ghidra, radare2/rizin + Cutter, x64dbg, GDB+GEF/pwndbg, Frida; IDA Pro/Binary Ninja (P) |
| Firmware | binwalk, unblob, EMBA, flashrom |
| Forensics/IR | Velociraptor, Volatility 3, Plaso, Timesketch, Autopsy/Sleuth Kit, KAPE (free, closed) |
| Detection | Sigma + pySigma, YARA, Wazuh, Security Onion |
| Crypto libs | libsodium, Tink, `cryptography` (Python), RustCrypto, Go `crypto` |
| Cloud posture | Prowler, Steampipe, Cloudsplaining (ScoutSuite and PMapper: no commits since 2024) |

## Electrical engineering and PCB

| Task | Default |
|---|---|
| Schematic/PCB | KiCad; Altium Designer (P, industry standard), OrCAD/Allegro (P) |
| Circuit simulation | ngspice, Xyce, Qucs-S; LTspice (free, closed, ubiquitous) |
| EM/field solvers | openEMS, FastHenry/FastCap, Elmer; HFSS/CST (P) |
| Gerber check | KiCad GerbView, gerbv |
| Filters/power design | TI WEBENCH / Analog Filter Wizard (free web, closed) |
| Bench automation | PyVISA, pyvisa-py, sigrok/PulseView (logic analyzers) |

## Embedded

| Task | Default |
|---|---|
| RTOS | Zephyr, FreeRTOS, NuttX; embassy/RTIC (Rust) |
| Build | CMake, west (Zephyr), PlatformIO, ESP-IDF, Pico SDK |
| Debug probes/tools | OpenOCD, pyOCD, probe-rs, GDB; SEGGER J-Link (P hardware/software, standard) |
| Trace/RTT | SEGGER RTT/SystemView (free, closed), Percepio (P), Orbuculum (SWO) |
| Static analysis | cppcheck, clang-tidy; PC-lint/Polyspace (P, MISRA) |
| Unit tests | Unity + CMock (Ceedling), CppUTest, GoogleTest, ztest |
| Emulation | QEMU, Renode, Wokwi |
| Embedded Linux | Yocto/OpenEmbedded, Buildroot, U-Boot, SWUpdate/RAUC |

## Chip design and FPGA

| Task | Default |
|---|---|
| RTL lint/parse | Verilator `--lint-only`, Verible, slang, sv2v |
| Simulation | Verilator, Icarus Verilog, GHDL, cocotb; Questa/VCS/Xcelium (P) |
| Formal | SymbiYosys + Yosys (Yosys-SMTBMC, ABC), riscv-formal; JasperGold (P) |
| Synthesis (ASIC) | Yosys; Genus/Design Compiler (P) |
| Physical design | OpenROAD / ORFS, LibreLane (ex-OpenLane 2, FOSSi); Innovus/ICC2 (P) |
| STA | OpenSTA; PrimeTime/Tempus (P) |
| Layout/DRC/LVS | KLayout, Magic, Netgen |
| Analog IC | Xschem + ngspice/Xyce; Virtuoso + Spectre (P) |
| Open PDKs | Sky130, GF180MCU (fossi-foundation/gf180mcu-pdk; the google repo is archived), IHP SG13G2; install with ciel |
| FPGA (open) | Yosys + nextpnr (iCE40, ECP5, Gowin), openFPGALoader |
| FPGA (vendor) | Vivado (Xilinx/AMD), Quartus (Altera), Radiant (Lattice): free tiers, closed |
| Build/IP mgmt | FuseSoC/Edalize, LiteX (SoC builder) |
| RISC-V | Spike, Sail, riscv-gnu-toolchain/LLVM, riscv-tests, riscv-arch-test (ACT 4.x; RISCOF deprecated and archived in 2026) |

## Mechanical, robotics, CAD

FreeCAD, OpenSCAD, build123d/CadQuery (code CAD); SolidWorks/Fusion (P); ROS 2, Gazebo,
MoveIt, Nav2; PrusaSlicer/OrcaSlicer for 3D printing.
