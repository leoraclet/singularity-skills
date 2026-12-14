<div align="center">

# Singularity Skills

**288 expert skills that make AI agents think, verify and work like seasoned professionals:
from silicon to software, from the lab bench to the tax return. In English and French.**

[![verify](https://github.com/leoraclet/singularity-skills/actions/workflows/verify.yml/badge.svg)](https://github.com/leoraclet/singularity-skills/actions/workflows/verify.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
![skills](https://img.shields.io/badge/skills-288-brightgreen)
![languages](https://img.shields.io/badge/triggers-EN%20%7C%20FR-informational)
[![Agent Skills spec](https://img.shields.io/badge/format-Agent%20Skills-8A2BE2)](https://agentskills.io/specification)
[![Nix flake](https://img.shields.io/badge/dev-nix%20flake-5277C3?logo=nixos&logoColor=white)](flake.nix)

[Catalog](INDEX.md) · [Install](#install) · [How it works](#how-it-works) · [Quality](#quality-you-can-check) · [Contribute](CONTRIBUTING.md)

</div>

---

## Why

Capable models still make the same expensive mistakes: they invent APIs, skip the check that
would have caught the bug, apply a US rule to a French contract, route a 2.4 GHz trace like a
GPIO, or reinvent a standard that already exists. Each skill here is a compact, field-tested
procedure that fixes one class of those mistakes: what an expert does, in which order, with the
real numbers, traps and stop conditions, and where to look things up.

Skills follow the open [Agent Skills](https://agentskills.io/specification) format, so they work
in Claude Code, claude.ai, the Claude API, and any agent that reads `SKILL.md` folders.

## What's inside

| Domain | Skills | Examples |
|---|---:|---|
| Agent core: thinking, planning, verification | 19 | `approach-triage`, `best-practice-first`, `exploratory-innovation`, `verification-before-completion`, `mcp-servers` |
| Software engineering | 51 | 18 languages with ecosystem maps, `systematic-debugging`, `api-design`, `payments-integration` |
| Infrastructure and DevOps | 13 | `containers-kubernetes`, `network-engineering`, `web-servers-reverse-proxy`, `wireshark` |
| Cybersecurity (defensive) | 18 | `secure-code-review`, `threat-modeling`, `llm-security`, `security-compliance` |
| Electrical engineering | 28 | `pcb-layout`, `kicad`, `ltspice`, `emc-compliance`, `functional-safety`, `solar-energy-systems` |
| Embedded systems | 19 | `stm32cube-tools`, `esp32-development`, `embedded-rust`, `bootloaders-ota` |
| Chip design | 11 | `systemverilog-rtl`, `formal-verification`, `static-timing-sdc`, `asic-implementation` |
| Mechanical, CAD and making | 17 | `freecad`, `fusion-360`, `slicers-orcaslicer-cura`, `fea-simulation`, `drones-uav` |
| Science and data | 14 | `data-analysis-statistics`, `computer-vision`, `local-llm-inference`, `gis-geospatial` |
| Scientific research and evidence | 8 | `literature-search`, `paper-appraisal`, `evidence-synthesis-consensus`, `scientific-fact-checking`, `patent-search`, `technology-watch` |
| Research and writing | 18 | `deep-research`, `technical-reports`, `latex`, `typst`, `grant-proposals` |
| Communication and languages | 13 | `business-inquiries-quotes` (demande de devis), `email-writing`, `fr-en-translation` |
| Media and graphics | 7 | `blender`, `manim`, `inkscape`, `obs-studio`, `media-processing` |
| Marketing | 15 | `paid-advertising`, `email-marketing`, `marketing-analytics`, `brand-strategy-identity` |
| Business (France focus) | 20 | `company-creation-france`, `accounting-tax-france`, `freelancing-france` |
| Law and administration (France, EU) | 9 | `contracts-france`, `gdpr-compliance`, `ai-act-compliance`, `marketing-law-france` |
| Personal admin (France) | 8 | `personal-tax-france`, `real-estate-housing-france`, `immigration-france` |

Browse everything with triggers and token cost in **[INDEX.md](INDEX.md)**
(machine-readable: [index.json](index.json)).

## Install

```bash
git clone https://github.com/leoraclet/singularity-skills && cd singularity-skills

# Claude Code, all skills, user-wide (symlinks: `git pull` updates them)
python3 tools/skills.py install ~/.claude/skills        # or: make install

# One domain, or a few skills, into a project
python3 tools/skills.py install .claude/skills --category embedded-systems
python3 tools/skills.py install .claude/skills --only systematic-debugging,code-review

# Copies instead of symlinks (to zip and upload to claude.ai or the Skills API)
python3 tools/skills.py install ./dist --copy
```

Other agents (Codex, Cursor, Gemini CLI, custom agents) install the same way into their skills
folder. Agents without native skill support can be pointed at [AGENTS.md](AGENTS.md), which
tells them how to find and load skills from the index on demand. The installer never overwrites
a real directory of the same name.

## How it works

```
skills/<category>/<skill>/
├── SKILL.md              # frontmatter (name, "Use when ...", Mots-clés FR) + the procedure
└── references/
    ├── resources.md      # vetted docs, standards, tools, MCP servers, communities
    └── <topic>.md        # deep detail, opened only when the skill says so
```

1. **Discover.** The agent sees only names and one-line descriptions (about 100 tokens each).
2. **Load.** When a request matches, in English or French, it reads that one `SKILL.md`.
3. **Deepen.** Reference files load only at the step that needs them, so cost stays
   proportional to the task.

Design rules every skill follows:

- **Only the non-obvious**: pitfalls, thresholds, ordering, failure modes and real numbers that
  capable models get wrong. Generic advice is cut.
- **Procedures with stop conditions**: every skill ends in a checkable "Done when".
- **Evidence over confidence**: verify before claiming, look facts up instead of recalling them,
  mark time-sensitive figures "verify current" with the official source.
- **Standards first, invention when needed**: `approach-triage` sends known problems to the
  established practice and genuinely new ones to structured exploration.
- **Composable**: skills route to each other by name instead of repeating content; domain skills
  (what good looks like) route to tool skills (how to do it in KiCad, FreeCAD, Blender...).
- **Bilingual triggering**: written in English, every description ends with French trigger
  terms, and agents answer in the user's language and conventions.
- **Safe by default**: security content is defensive and authorized-only; legal, tax, electrical,
  RF and drone content states its limits and when a professional is required.

## Quality you can check

Every number below is reproducible from this repository ([method](docs/verification.md)).

| Level | What is checked | Result |
|---|---|---|
| Structure | Format, YAML safety, French triggers, internal links | 288 skills, 0 errors (`make check`, CI) |
| Links | ~6,400 references, archived/stale repos, bot-blocked sites | 0 dead; blocked sites confirmed via Wayback/APIs; open cases listed |
| Triggering | Does the right skill load? Unseen EN and FR queries | Agent routing: right skill first 98%, top-3 100%. Keyword proxy top-3: 89.6% EN / 88.2% FR |
| Content audit | Each skill scored against its field's reference bodies (standards, regulators, official docs) | 288/288 audited; all ≥ 10/12 ([reviews/audit.json](reviews/audit.json)) |
| Red team | Adversarial review of 72 high-risk skills (law, tax, safety, security, science) | 496 risky claims checked, 27 errors found and fixed |
| Behaviour | Same model with and without the skill, graded blind | Advice tasks 43/44 vs 39/44; standard-problem design 6/6 vs 3.5/6 ([results](evals/RESULTS.md)) |

Honest limits: audits were run by AI reviewers, so high-risk skills carry a
[human review packet](reviews/HUMAN-REVIEW.md) awaiting sign-off by qualified professionals;
French and EU figures change every year and are marked for re-checking.

## Development

```bash
direnv allow      # once: the pinned Nix dev shell then activates automatically in this folder
make              # list tasks
make check        # validate + tool self-tests + EN/FR trigger test (what CI runs)
make index        # regenerate INDEX.md / index.json after editing skills
nix flake check   # the same checks in a sandbox
```

No Nix? Python 3.11+ and make are enough (`gh` for `make links`). Details in
[CONTRIBUTING.md](CONTRIBUTING.md).

## Repository layout

```
.
├── skills/                 # the library: <category>/<skill>/SKILL.md (+ references/)
│   └── categories.json     # category display names
├── INDEX.md, index.json    # generated catalog (make index)
├── AGENTS.md, CLAUDE.md    # how an agent should use this repository
├── tools/                  # skills.py (validate, index, install), verify.py (links, triggers, audit)
├── evals/                  # behaviour cases (cases/), trigger test sets (triggers/dev, holdout), results
├── reviews/                # audit scores, red-team log, link exceptions, human review packet
├── docs/                   # verification method, research sources and licenses
├── flake.nix, .envrc       # reproducible dev environment (Nix + direnv)
└── Makefile                # task runner
```

## Contributing

Contributions are welcome: new skills, corrections with a source, more eval cases, human expert
review of high-risk skills. Start with [CONTRIBUTING.md](CONTRIBUTING.md) and the
`skill-authoring` skill. Report wrong facts with the issue template, and unsafe content
privately ([SECURITY.md](SECURITY.md)). Please follow the [code of conduct](CODE_OF_CONDUCT.md).

## License

Original content is [MIT](LICENSE). Research sources and their licenses are listed in
[docs/sources.md](docs/sources.md); third-party text was paraphrased, not copied. Skills give
information, not legal, tax, medical or safety certification: check the cited official source
before acting on anything with consequences.
