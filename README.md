# Agent Skills

A curated library of 280 [Agent Skills](https://agentskills.io/specification) that make AI agents
think, verify, and engineer better. It covers general agent discipline, software engineering,
electrical engineering, embedded systems, chip design, mechanical design and robotics, cybersecurity, and business, law, and administration (France focus).

Each skill is a folder with a `SKILL.md`: YAML frontmatter (`name`, `description`) plus dense,
procedural instructions. Agents see only the one-line descriptions until a task matches. Then
they load that one skill, and optional `references/` files only when the skill points to them.
Cost stays proportional to the task.

**Browse:** [INDEX.md](INDEX.md) (by category, with triggers and token cost) ·
machine-readable [index.json](index.json).

## Install

```bash
# Claude Code: all skills, user-wide (symlinks; `git pull` updates them)
python3 tools/skills.py install ~/.claude/skills

# Only one domain, or a project-local install
python3 tools/skills.py install .claude/skills --category embedded-systems
python3 tools/skills.py install .claude/skills --only systematic-debugging,code-review

# Copy instead of symlink (e.g. to zip and upload to claude.ai or the Skills API)
python3 tools/skills.py install ./dist --copy
```

Other agents (Codex, Cursor, Gemini CLI, custom agents using the same SKILL.md format) install
the same way into their skills directory. For agents without native skill support, point them
to [AGENTS.md](AGENTS.md), which tells them how to use `INDEX.md` to find and read skills on demand.

The installer never overwrites a non-symlink directory of the same name.

## What's inside

| Category | Skills |
|---|---|
| Agent core | approach-triage, best-practice-first, exploratory-innovation, verification-before-completion, concise-communication, asking-clarifying-questions, decision-briefs, solution-exploration, collaborative-checkpoints, tool-selection, mcp-servers, multilingual-interaction, shell-for-agents, source-driven-development, context-efficiency, structured-reasoning, task-planning, subagent-orchestration, skill-authoring |
| Software engineering | systematic-debugging, test-driven-development, code-review, refactoring, codebase-migration, software-architecture, writing-specs, codebase-onboarding, performance-optimization, git-workflow, git-advanced, branching-and-versioning, testing-strategy, databases-sql, api-design, distributed-systems, release-and-dependencies, web-accessibility, concurrency-programming, python-engineering, javascript-engineering, typescript-engineering, html-authoring, css-engineering, c-programming, cpp-engineering, rust-engineering, zig-engineering, go-engineering, java-engineering, kotlin-engineering, csharp-dotnet, swift-engineering, shell-scripting, frontend-engineering, llm-application-development, lua-engineering, vscode-and-zed, build-systems, data-engineering, mobile-app-development, desktop-gui-development, game-development, ux-ui-design, software-internationalization, php-engineering, r-programming, regular-expressions, wordpress-cms, payments-integration, message-queues-streaming |
| Research, learning & writing | deep-research, technical-writing, explaining-concepts, tutoring, rapid-domain-learning, technical-reports, application-notes, integration-guides, educational-writing, user-manuals-procedures, technical-diagrams, technical-editing, docs-as-code, seo-optimization, latex, typst, grant-proposals, academic-writing |
| Electrical engineering | schematic-review, pcb-layout, power-supply-design, analog-circuit-design, datasheet-component-selection, hardware-debugging, signal-processing, rf-design, emc-compliance, signal-integrity, motor-control-drives, battery-systems, kicad, altium-designer, ltspice, logic-analyzers, digital-logic-design, sensors-instrumentation, thermal-management, electrical-safety, pcb-manufacturing-assembly, hardware-product-development, software-defined-radio, solar-energy-systems, functional-safety, reliability-fmea, industrial-automation-plc, automotive-electronics |
| Embedded systems | embedded-c-firmware, mcu-bringup-debug, rtos-concurrency, embedded-protocols, low-power-embedded, embedded-linux, firmware-testing, stm32cube-tools, platformio, arduino-development, serial-terminals, esp32-development, raspberry-pi-sbc, iot-connectivity, home-automation, bootloaders-ota, embedded-rust, edge-ai-tinyml, linux-kernel-development |
| Chip design | systemverilog-rtl, cdc-reset-design, design-verification, formal-verification, static-timing-sdc, fpga-development, asic-implementation, processor-architecture-riscv, analog-ic-design, low-power-ic-design, high-level-synthesis |
| Mechanical, CAD, 3D printing & robotics hardware | mechanical-design, technical-drawing, cad-modeling, freecad, openscad, fusion-360, autocad, 3d-printing, slicers-orcaslicer-cura, laser-cutting-cnc, materials-selection, 3d-scanning-photogrammetry, drones-uav, fea-simulation, cfd-simulation, design-for-manufacturing, robotics-mechatronics |
| Security | secure-code-review, threat-modeling, crypto-review, reverse-engineering, firmware-security, fuzzing, incident-response, detection-engineering, pentest-methodology, vulnerability-disclosure, cloud-security-review, web-app-security-testing, mobile-app-security, smart-contract-auditing, authentication-authorization, system-hardening, security-compliance, llm-security |
| Math, physics & controls | mathematical-reasoning, numerical-computing, physical-modeling, data-analysis-statistics, control-systems, robotics-ros2, ml-engineering, data-visualization, computer-vision, optimization-operations-research, gis-geospatial, time-series-forecasting, matlab-octave, local-llm-inference |
| Business & management (France) | business-strategy-planning, company-creation-france, accounting-tax-france, employment-hr-france, fundraising-france, go-to-market-sales, management-leadership, financial-planning-analysis, project-management, operations-supply-chain, spreadsheets-modeling, association-france, public-procurement-france, e-commerce-store, product-management, digital-marketing, negotiation, presentations-slides, hiring-interviewing, freelancing-france |
| Law, administration & citizen rights (France) | legal-research-france, contracts-france, gdpr-compliance, administrative-procedures-france, citizen-rights-france, intellectual-property-france, product-compliance-eu, ai-act-compliance, marketing-law-france |
| Communication, correspondence & languages (FR/EN) | email-writing, email-reading-triage, business-inquiries-quotes, cold-outreach-networking, complaints-claims-correspondence, career-correspondence, personal-letters-emails, email-tools-automation, translation-localization, fr-en-translation, french-language-variants, english-language-variants, cultural-adaptation |
| Marketing, brand & growth | market-research, brand-strategy-identity, pricing-strategy, b2b-marketing-abm, copywriting, social-media-marketing, influencer-affiliate-marketing, public-relations, paid-advertising, email-marketing, marketing-analytics, conversion-optimization, local-marketing, events-trade-shows, customer-retention-loyalty (hub: digital-marketing) |
| Personal finance, tax, housing & family (France) | personal-tax-france, personal-finance-france, real-estate-housing-france, family-succession-france, social-benefits-france, personal-cybersecurity, immigration-france, vehicle-admin-france |
| Infrastructure | linux-troubleshooting, containers-kubernetes, infrastructure-as-code, ci-cd-pipelines, observability-incident-response, virtual-machines, network-debugging, wireshark, network-engineering, windows-powershell, cloud-architecture-finops, web-servers-reverse-proxy, backup-disaster-recovery |
| Graphics, media & visualization | blender, manim, inkscape, svg-vector-graphics, obs-studio, audacity, media-processing |

## Design principles

- **Only the non-obvious.** Skills contain what capable models get wrong without being told:
  pitfalls, thresholds, ordering, failure modes, real numbers. Generic advice is cut.
- **Procedures with stop conditions.** Steps either change an action or are checks that can fail.
  Each skill ends in a verifiable "done when".
- **Evidence over confidence.** Recurring gates: fresh verification before claims, verified
  findings before reports, datasheet/doc lookup instead of memory for facts.
- **Portable.** Only spec-standard frontmatter keys, so skills work in Claude Code, claude.ai,
  the Skills API, and other SKILL.md-compatible agents.
- **Curated resources per skill.** Every skill has `references/resources.md`: official docs and
  standards, the best tools (free/open source first, paid industry standards marked), learning
  material, MCP servers that drive those tools (vetted: maintainer, license, activity), and
  communities. Loaded only when needed. Links were checked live (Nov 2026). See `mcp-servers`.
- **Language ecosystems.** Each language skill has `references/ecosystem.md`: default and
  alternative libraries/frameworks per domain (web, GUI, graphics/games, simulation, data, AI,
  networking, security, databases, testing, embedded), with licenses and "poor fit" notes.
- **Tool mastery.** Skills for the tools used daily (KiCad, Altium, LTspice, logic analyzers,
  STM32Cube, PlatformIO, Arduino, serial terminals, FreeCAD, OpenSCAD, Fusion, AutoCAD,
  slicers, Blender, Manim, Inkscape, OBS, Audacity, LaTeX, Typst, VS Code/Zed, Git, Wireshark):
  versions, pro setup, automation/CLI/scripting APIs, cross-tool workflows, traps. Domain
  skills (what good engineering is) route to tool skills (how to do it in the tool).
- **Bilingual triggering (EN/FR).** Skills are written in English; every description ends with
  French trigger terms (`Mots-clés FR — ...`), so French requests find the right skill. Agents
  answer in the user's language and apply its conventions (`multilingual-interaction`).
- **Verified and validated.** [REVIEW.md](REVIEW.md): structure checks, link/freshness checks,
  EN/FR trigger tests with a holdout set, and a recorded expert audit of every skill against the
  reference bodies of its field (`reviews/audit.json`, `python3 tools/verify.py report`).
- **Composable.** Skills reference each other by name instead of duplicating content.

## Repository layout

```
skills/<category>/<skill-name>/SKILL.md   # the skills
skills/<category>/<skill-name>/references # deep detail + resources.md, loaded on demand
skills/categories.json                    # category display names
tools/skills.py                           # validate | index | install | test (stdlib only)
INDEX.md, index.json                      # generated catalog
AGENTS.md                                 # how an agent should use this repo
CONTRIBUTING.md                           # authoring standard (the quality bar)
SOURCES.md                                # research sources, licenses, attribution
```

## Contributing

Read [CONTRIBUTING.md](CONTRIBUTING.md) and use the `skill-authoring` skill. Every change must
pass `python3 tools/skills.py validate`, then run `python3 tools/skills.py index`.

## License

Original content is MIT ([LICENSE](LICENSE)). Third-party influences and their licenses are
recorded in [SOURCES.md](SOURCES.md); no third-party text was copied verbatim.
