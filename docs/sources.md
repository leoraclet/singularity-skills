# Sources, Evaluation, and Attribution

All skills here are original writing. The sources below were researched (Nov 2026), evaluated,
and used for **ideas and methods**. No third-party text was copied. Share-alike (CC-BY-SA) and
restrictively licensed sources were used for ideas only, re-expressed in original wording, and
are credited here.

Quality scores are 1-5 for usefulness as agent-skill material.

## Format and authoring

| Source | License | Used for |
|---|---|---|
| [agentskills.io specification](https://agentskills.io/specification), Anthropic skill best-practices docs | docs | Frontmatter contract, 500-line limit, progressive disclosure, portable keys (validator rules) |
| [anthropics/skills](https://github.com/anthropics/skills) `skill-creator` (5) | Apache-2.0 | Eval-driven authoring, description triggering advice → `skill-authoring` |
| [obra/superpowers](https://github.com/obra/superpowers) `writing-skills` (5) | MIT | TDD-for-skills, "description = triggers, not workflow" → `skill-authoring` |
| [mattpocock/skills](https://github.com/mattpocock/skills) `writing-for-agents` (5) | MIT | Checkable completion criteria per step |

## General agent and software engineering

| Source | License | Used for |
|---|---|---|
| obra/superpowers: verification-before-completion, systematic-debugging, test-driven-development, receiving-code-review, subagent-driven-development (5) | MIT | Evidence gate and excuses table, 3-failed-fixes rule, watch-it-fail, review reception |
| mattpocock/skills: diagnosing-bugs, code-review, grilling, tdd (4-5) | MIT | Feedback-loop ranking for debugging; spec + standards review axes; batched questions with recommended answers |
| [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official) `code-review` (5) | Apache-2.0 | Per-finding verification, explicit false-positive exclusions |
| [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) (3-4) | MIT | Source-driven development (check versioned docs), context trust levels |
| [OthmanAdi/planning-with-files](https://github.com/OthmanAdi/planning-with-files) (4) | MIT | Plan/findings/progress files, error log, resume protocol → `task-planning` |
| [openai/skills](https://github.com/openai/skills) `define-goal` (4) | Apache-2.0 | Goal = outcome + evidence + threshold + bounds + stop condition |
| [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman) verify-and-stop, surgical-patch, terse style (3-4) | Apache-2.0 | pass/fail/unavailable/blocked reporting; narrowest-layer edits; cut filler, keep facts → `concise-communication` |
| [ayghri/i-have-adhd](https://github.com/ayghri/i-have-adhd) (4) | MIT | Next-action-first, one concrete closing step, tangent suppression, ≤5-item groups, pre-send check, override cases → `concise-communication` |
| mattpocock/skills codebase-design | MIT | Deletion test, deep modules → `refactoring` |
| [muratcankoylan/Agent-Skills-for-Context-Engineering](https://github.com/muratcankoylan/Agent-Skills-for-Context-Engineering) (3) | MIT | Context failure modes (lost-in-middle, poisoning, distraction, clash) |
| [trailofbits/skills](https://github.com/trailofbits/skills) property-based-testing (4) | CC-BY-SA-4.0 | Ideas only: vacuous property patterns |
| anthropics/skills `doc-coauthoring` (4) | unclear | Ideas only: reader test → `technical-writing` |
| Diátaxis documentation framework | CC-BY-SA-4.0 | Ideas only: document-type taxonomy |

## Commands, CS & learning (Nov 2026 update)

| Source | License | Used for |
|---|---|---|
| Anthropic "Writing effective tools for agents"; Claude Code best practices | docs (cite only) | Output bounding, server-side projection, verification evidence → `shell-for-agents` |
| [cli-guidelines/cli-guidelines](https://github.com/cli-guidelines/cli-guidelines) (clig.dev) (5) | CC-BY-SA-4.0 | Ideas only: TTY/prompt/pager/NO_COLOR conventions |
| [tldr-pages/tldr](https://github.com/tldr-pages/tldr) (5) | CC-BY-4.0 | Example-first command forms; recommended lookup tool |
| [jlevy/the-art-of-command-line](https://github.com/jlevy/the-art-of-command-line), [k88hudson/git-flight-rules](https://github.com/k88hudson/git-flight-rules) (4) | CC-BY-SA-4.0 | Ideas only |
| [dbohdan/structured-text-tools](https://github.com/dbohdan/structured-text-tools) (4) | CC-BY-4.0 | Catalog entries |
| [openai/codex](https://github.com/openai/codex) base instructions (3) | Apache-2.0 | `rg` first, no scripted file dumps |
| [rtk-ai/rtk](https://github.com/rtk-ai/rtk) (4), mksglu/context-mode (3) | Apache-2.0 (oss) + BUSL parts / Elastic-2.0 | Catalog (licenses flagged) |
| [supabase/agent-skills](https://github.com/supabase/agent-skills) postgres best practices (5) | MIT | Pooling, SKIP LOCKED, migration locks → `databases-sql` |
| use-the-index-luke.com (5) | all rights reserved | Ideas only: equality-before-range, index killers |
| [microsoft/api-guidelines](https://github.com/microsoft/api-guidelines) (5), [Google AIPs](https://google.aip.dev) (5), [zalando/restful-api-guidelines](https://github.com/zalando/restful-api-guidelines) (4) | CC-BY-4.0 | Pagination, errors, idempotency, compatibility → `api-design` |
| [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) api/ci/deprecation (4) | MIT | Idempotency-key outcomes, Hyrum's Law |
| Google SRE book/workbook (5) | CC BY-NC-ND (concepts) | Retry budgets, overload → `distributed-systems` |
| [donnemartin/system-design-primer](https://github.com/donnemartin/system-design-primer) (3) | CC-BY-4.0 | Caching/replication cross-check |
| [goldbergyoni/javascript-testing-best-practices](https://github.com/goldbergyoni/javascript-testing-best-practices) (4) | MIT | Five outcomes of an integration test → `testing-strategy` |
| [wshobson/agents](https://github.com/wshobson/agents) (3) | MIT | Postgres type rules (its "most selective first" index advice rejected as wrong) |
| QEMU, libvirt, cloud-init, Proxmox official docs | various | → `virtual-machines` (no existing agent skill found) |
| Dunlosky et al. 2013; Roediger & Karpicke 2006; Sweller/Kalyuga/Renkl; Bjork; Chi; Bloom 1984 | papers (cite) | Learning-science rules → `tutoring`, `explaining-concepts`, `rapid-domain-learning` |
| Bastani et al., PNAS 2025; Kestin et al., Sci. Rep. 2025 | papers (cite) | Evidence against early answers; scaffolded AI tutoring |
| Google LearnLM pedagogy paper (arXiv 2407.12687) (5) | CC-BY-4.0 | Five pedagogy principles, anti-patterns |
| [sanyuan0704/sanyuan-skills](https://github.com/sanyuan0704/sanyuan-skills) sigma (4) | MIT | Misconception resolution criterion, interleaving cadence |
| mattpocock/skills `teach` (4) | MIT | Fluency vs storage strength, quiz design, mission file |

## Web & applied security (Nov 2026)

| Source | License | Used for |
|---|---|---|
| [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo) (4) | MIT | Ideas only: modern SEO scope (Core Web Vitals/INP, E-E-A-T, schema, GEO for AI answers) → `seo-optimization`. Not vendored (ships its own Python runtime + 29 sub-skills). |
| [elementalsouls/Claude-BugHunter](https://github.com/elementalsouls/Claude-BugHunter) (4) | MIT (prose CC-BY-4.0) | Ideas only: engagement-type-first rule, "prove an attack scenario" mindset, developer-shortcut heuristics, per-class live-testing techniques → `web-app-security-testing`. Not vendored (85 offensive playbooks; kept to one authorized-testing skill). |

## Process skills (Nov 2026, second pass)

| Source | License | Used for |
|---|---|---|
| addyosmani/agent-skills source-driven-development, spec-driven-development, deprecation-and-migration (4) | MIT | Version-pinned doc lookup and trust levels → `source-driven-development`; spec → plan → tasks → `writing-specs`; migration patterns → `codebase-migration` |
| mattpocock/skills grilling, to-prd (4) | MIT | One-branch-at-a-time interview with recommended answers → `writing-specs` |
| obra/superpowers brainstorming (4) | MIT | Clarify intent before building → `writing-specs` |
| Martin Fowler: ParallelChange, BranchByAbstraction, StranglerFigApplication (5) | all rights reserved | Ideas only (pattern names) → `codebase-migration` |
| W3C WCAG 2.2, ARIA Authoring Practices Guide (5) | W3C document license | Criteria numbers and thresholds → `web-accessibility` |
| scikit-learn docs (common pitfalls, cross-validation) (5); Karpathy "A Recipe for Training Neural Networks" (5) | BSD-3 / blog (ideas) | Leakage via pipelines, group/time splits; overfit-one-batch → `ml-engineering` |

## Languages, concurrency, EMC, mobile & contracts (Nov 2026)

| Source | License | Used for |
|---|---|---|
| OWASP MASVS / MASTG (5) | CC-BY-SA-4.0 | Ideas only: control areas, test approach → `mobile-app-security` |
| OWASP Smart Contract Top 10, SWC registry (4); Foundry book (5); Slither/Echidna docs (Trail of Bits) (5) | CC-BY-SA / MIT / AGPL tools (docs cited) | Bug classes, invariant fuzzing → `smart-contract-auditing` |
| CISPR/IEC/FCC standard scopes; Henry Ott *EMC Engineering* (5) | proprietary (cite) | Ideas only → `emc-compliance` |
| uv, ruff, mypy, pytest docs; typescript-eslint, TS handbook, Node docs (5) | MIT/Apache docs | Tool defaults → `python-engineering`, `typescript-engineering` |
| Go race detector, ThreadSanitizer, loom docs (5) | BSD/Apache/MIT | Tooling → `concurrency-programming` |

## Languages, auth, frontend, LLM apps, DR (Nov 2026, third pass)

| Source | License | Used for |
|---|---|---|
| Rust API Guidelines, Tokio docs, rustc/clippy docs (5) | MIT/Apache-2.0 | → `rust-engineering` |
| Effective Go, Go blog, Go Code Review Comments (5) | BSD-3 / CC-BY-4.0 | → `go-engineering` |
| OWASP ASVS + Cheat Sheets (5), NIST SP 800-63B-4 (5), RFC 9700 OAuth Security BCP (5) | CC-BY-SA / public domain / IETF | Ideas only (ASVS/cheat sheets) → `authentication-authorization` |
| web.dev Core Web Vitals, Testing Library guiding principles (5) | CC-BY-4.0 / MIT | → `frontend-engineering` |
| Anthropic "Building effective agents" and prompt-engineering docs, OWASP Top 10 for LLM Apps (5) | docs (cite) / CC-BY-SA | Ideas only: workflows before agents, long context first, injection → `llm-application-development` |
| restic, Borg, pgBackRest, Velero docs; CISA ransomware guide (4-5) | BSD/Apache docs / public | 3-2-1(-1-0), immutable copies, restore tests → `backup-disaster-recovery` |

## Hardware, mechanical & robotics (Nov 2026, fourth pass)

| Source | License | Used for |
|---|---|---|
| TI/ST motor-control app notes (FOC, current sensing), SimpleFOC, moteus, VESC docs (5) | vendor docs / MIT / Apache-2.0 / GPL (ideas) | → `motor-control-drives` |
| Battery University; TI BMS and charger app notes; UN 38.3, IEC 62133 scopes (4) | various (cite) | → `battery-systems` |
| Eric Bogatin *Signal and Power Integrity — Simplified*; Intel/AMD PCB design guides (5) | proprietary (ideas) | → `signal-integrity` |
| IEEE 1801 (UPF) overview, vendor low-power methodology guides (4) | standard (cite) | → `low-power-ic-design` |
| AMD Vitis HLS user guide (UG1399), Bambu, XLS docs (5) | vendor docs / GPL / Apache-2.0 | → `high-level-synthesis` |
| Shigley's *Mechanical Engineering Design*; ISO 286, ISO 2768, ASME Y14.5 scopes (5) | proprietary (ideas) | → `mechanical-design` |
| build123d, CadQuery, FreeCAD docs (5) | Apache-2.0 / LGPL | → `cad-modeling` |
| Prusa knowledge base, OrcaSlicer calibration docs, Klipper docs (5) | various docs (ideas) / AGPL / GPL | → `3d-printing` |
| ISO 10218, ISO 13482, ISO 12100, IEC 60204-1 scopes; MuJoCo, Gazebo docs (4-5) | standards (cite) / Apache-2.0 | → `robotics-mechatronics` |

## Documentation & written formats (Nov 2026, fifth pass)

| Source | License | Used for |
|---|---|---|
| Google developer documentation style guide (5) | CC-BY-4.0 | Plain-language and formatting rules → `technical-editing` |
| Microsoft Writing Style Guide (4) | docs (ideas) | Voice, global-reader rules → `technical-editing` |
| ASD-STE100 Simplified Technical English; ISO 24495-1 plain language (4) | proprietary/standard (cite) | Controlled-language limits → `technical-editing` |
| IEC/IEEE 82079-1, ANSI Z535.6, ISO 3864 scopes (5) | standards (cite) | Safety-message signal words and placement → `user-manuals-procedures` |
| Write the Docs guides; Vale, lychee, markdownlint, MkDocs Material docs (5) | CC-BY-SA (ideas) / MIT / Apache-2.0 | → `docs-as-code` |
| Wiggins & McTighe backward design; Mayer multimedia principles; Sweller worked-example effect (5) | books/papers (cite) | → `educational-writing` |
| TI/ADI application-note structure (4); C4 model (Simon Brown) (4); WaveDrom, Mermaid docs (5) | vendor docs (ideas) / CC-BY-4.0 / MIT | → `application-notes`, `technical-diagrams`, `integration-guides` |
| SystemRDL (Accellera), IP-XACT (IEEE 1685) (4) | standards (cite) | Single-source register maps → `integration-guides` |

## Human-agent interaction (Nov 2026, sixth pass)

| Source | License | Used for |
|---|---|---|
| mattpocock/skills grilling (4), obra/superpowers brainstorming (4) | MIT | One-branch-at-a-time questions, recommended answers, multiple approaches before design |
| Anthropic Claude Code AskUserQuestion pattern (options with descriptions, previews, multi-select, free text) (4) | docs (cite) | Structured question formats → `asking-clarifying-questions` |
| Horvitz, "Principles of Mixed-Initiative User Interfaces" (CHI 1999) (5); Amershi et al., "Guidelines for Human-AI Interaction" (CHI 2019) (5) | papers (cite) | Cost/benefit of interrupting, calibrating autonomy, efficient correction → `collaborative-checkpoints` |
| Amazon six-pager practice; Bezos 2015 shareholder letter (one-way vs two-way doors); Nygard ADRs (4) | ideas | Decision framing, options, reversibility → `decision-briefs` |
| Design-thinking divergence/convergence; spike practice (XP) (4) | ideas | → `solution-exploration` |

## Business, law & administration — France (Nov 2026, seventh pass)

| Source | License | Used for |
|---|---|---|
| service-public.fr (particuliers + entreprendre) (5) | Licence Ouverte / Etalab 2.0 | Procedures, deadlines, rights → all France skills |
| legifrance.gouv.fr (Code civil, Code du travail, Code de la consommation, Code de commerce, CRPA, loi 89-462) (5) | Licence Ouverte (official texts) | Rules and articles cited |
| urssaf.fr, impots.gouv.fr, BOFiP, economie.gouv.fr (DGCCRF) (5) | Licence Ouverte | Social, tax, invoicing, payment terms, e-invoicing calendar |
| bpifrance-creation.fr, bpifrance.fr (4) | docs (cite) | Legal forms comparison, aids, financing |
| code.travail.gouv.fr (5) | Licence Ouverte | Employment rules in plain language |
| cnil.fr guides (developer GDPR guide, cookies guidelines, retention references) (5), EDPB guidelines | Licence Ouverte / EU | → `gdpr-compliance` |
| Défenseur des droits, Point-justice, ADIL, mes-droits-sociaux.gouv.fr (5) | official | Help and recourse paths |
| Lean Canvas (Ash Maurya), *The Mom Test* (Rob Fitzpatrick), High Output Management (Andy Grove) (4-5) | books (ideas) | Validation interviews, unit economics, 1:1s and operating rhythm |

All figures in these skills are flagged "verify current": French thresholds, rates, and calendars change yearly.

## Electrical engineering

| Source | License | Used for |
|---|---|---|
| [aklofas/kicad-happy](https://github.com/aklofas/kicad-happy) (5) | MIT | Derating rules, EMC scaling laws, λ/20 stitching, honesty about rule-based EMC limits |
| [BackplaneWorks/kistack](https://github.com/BackplaneWorks/kistack) (4-5) | MIT (per LICENSE text) | Loop-first placement ordering, "move the part that tolerates distance", don't invent parts |
| [azonenberg/pcb-checklist](https://github.com/azonenberg/pcb-checklist) (5) | BSD-3-Clause | Schematic/layout checklist items (rewritten) → `schematic-review/references/checklist.md` |
| [henrikh/pcb-checklist](https://github.com/henrikh/pcb-checklist) (3) | Unlicense | DRC hygiene items |
| [Memfault: Schematic Review Checklist for Firmware Engineers](https://interrupt.memfault.com/blog/schematic-review-checklist) (4) | CC BY-SA | Ideas only: GPIO map, reset-safe states, I2C recovery, debug access |
| Vendor app notes (TI, ADI, Microchip), Ott, Hartley | copyrighted | Not used as text; general engineering knowledge only |

## Embedded systems

| Source | License | Used for |
|---|---|---|
| [iharhl/embedded-agent-skills](https://github.com/iharhl/embedded-agent-skills) (4) | MIT | Firmware diff-review filing bar and P0-P2 severity |
| [easyzoom/aix-skills](https://github.com/easyzoom/aix-skills) (3-4) | MIT | Fault triage buckets, read-fault-registers-before-reset |
| [beriberikix/zephyr-agent-skills](https://github.com/beriberikix/zephyr-agent-skills) (3) | Apache-2.0 | Inspect merged devicetree/.config, not overlays |
| claudius-ars/embedded-agent-skills gpio-config (3) | MIT | ESP32 pin constraints |
| BARR-C:2018, MISRA C, JPL "Power of Ten" | proprietary/unlicensed | Rule ideas only; no text, no rule-number lists reproduced |

## Chip design

| Source | License | Used for |
|---|---|---|
| [babyworm/rtl-agent-team](https://github.com/babyworm/rtl-agent-team) (4-5) | MIT | SVA practice, CDC synchronizer table, tool-strictness notes |
| [lowRISC/style-guides](https://github.com/lowRISC/style-guides) (5) | CC-BY-4.0 | Naming suffixes, `always_comb` defaults, width/sign rules |
| [nguyenquanicd/VLSIT_ASIC_SOC_AI_SKILLS](https://github.com/nguyenquanicd/VLSIT_ASIC_SOC_AI_SKILLS) (4) | Apache-2.0 | SDC review: spec+RTL+SDC cross-check, exception anti-patterns |
| [vortexgpgpu/vortex](https://github.com/vortexgpgpu/vortex) rtl-review (4) | Apache-2.0 | valid/ready rules |
| Zhang et al., arXiv 2508.05266; VerilogEval v2, arXiv 2408.11053; arXiv 2603.11287 | papers | LLM RTL failure taxonomy; lint+synthesis gating |
| Cummings SNUG papers (nonblocking, CDC, async FIFO) | copyrighted | Ideas only |
| gm/ID methodology (Jespers & Murmann) | textbook | Ideas only → `analog-ic-design` |

## Security

| Source | License | Used for |
|---|---|---|
| [trailofbits/skills](https://github.com/trailofbits/skills) (5) | CC-BY-SA-4.0 | Ideas only: verification gates, rationalizations-to-reject, variant analysis, YARA practice, fuzzing obstacles |
| [vulnbrocards.com](https://vulnbrocards.com) (via Trail of Bits) | - | Ideas only: falsifiable triage tests → `vulnerability-disclosure` |
| [getsentry/skills](https://github.com/getsentry/skills) (5) | Apache-2.0 (security-review/: CC-BY-SA-4.0) | Research vs report scope, confidence table, server-controlled values, SECURITY_MODEL invariants |
| [anthropics/claude-code-security-review](https://github.com/anthropics/claude-code-security-review) (4) | MIT | Trust precedents, per-finding filtering |
| [jmanico/grim-prompter](https://github.com/jmanico/grim-prompter) (4.5) | MIT | Threat-model coverage artifact, challenge stage |
| [RedHatProductSecurity/agentic-threat-modeling](https://github.com/RedHatProductSecurity/agentic-threat-modeling) (4) | Apache-2.0 | file:line grounding, absence-of-control labeling, attacker selection |
| [pashov/skills](https://github.com/pashov/skills) (4) | MIT | Judging gates (reachability, unprivileged trigger, material impact) |
| [Masriyan/Claude-Code-CyberSecurity-Skill](https://github.com/Masriyan/Claude-Code-CyberSecurity-Skill) (3) | MIT | Evidence contract (observed/inferred/unverified, hashes) |
| [gl0bal01/malware-analysis-claude-skills](https://github.com/gl0bal01/malware-analysis-claude-skills) (3) | MIT | IOC durability ranking |
| OWASP Cheat Sheets, ASVS, WSTG | CC-BY-SA-4.0 | Ideas only |
| NIST SP 800-61, SP 800-115, PTES, MITRE ATT&CK | public/terms of use | Process structure, technique mapping |

## MCP servers

| Source | License | Use |
|---|---|---|
| [MCP specification](https://modelcontextprotocol.io/specification/latest) and security best practices | MIT (spec repo) | Transport, auth, and security guidance in `mcp-servers` |
| [Official MCP Registry](https://registry.modelcontextprotocol.io/) | metadata | Discovery of servers per skill |
| Per-skill MCP servers (GitHub repos, vendor docs) | each server's own | Links only; each row checked via GitHub API (not archived, recent push, license) in Nov 2026 |

## Programming languages & ecosystems

| Source | License | Use |
|---|---|---|
| ECMA-262, WHATWG HTML, W3C/CSSWG drafts, web-features (Baseline) | Ecma / CC-BY-4.0 / W3C / Apache-2.0 | JS, HTML, CSS facts and browser support |
| MDN Web Docs, cppreference | CC-BY-SA-2.5 / CC-BY-SA-3.0 | Ideas only, linked; no text copied |
| WG14, WG21, C++ Core Guidelines, SEI CERT C, OpenSSF compiler hardening guide | public / MIT-style / CC-BY-4.0 | C and C++ standards status, idioms, hardening flags |
| OpenJDK JEPs, Oracle support roadmap, JUnit, Kotlin docs | public docs | Java/Kotlin versions and features |
| Microsoft Learn .NET docs, swift.org blog and migration guide | CC-BY-4.0 / Apache-2.0 | C#/.NET and Swift versions and features |
| Zig release notes, language reference, std source (Codeberg) | MIT | Zig 0.15-0.17 breaking changes |
| GNU Bash manual, POSIX.1-2024, Greg's Wiki, Google Shell Style Guide | GFDL / Open Group / CC-BY-3.0 | Shell scripting rules |
| GitHub repo metadata for every ecosystem library | each project's own | Links only; checked not archived and recently pushed (Nov 2026) |

## Research review pass (Nov 2026)

Every existing skill was re-checked against primary professional sources and corrected or
extended (guidance paraphrased, never copied). Main source families, recorded per skill in each
`references/resources.md`:

| Area | Primary sources |
|---|---|
| Agent core | Anthropic engineering posts and Claude/Claude Code docs, agentskills.io spec, MCP spec 2026-07-28, arXiv papers on self-correction and package hallucination |
| Software | Google eng-practices and SWE book, OpenAPI 3.2, IETF drafts, DORA, AWS Builders' Library, PostgreSQL 18, Python/Go/Rust/TypeScript release notes, web.dev, WCAG 2.2/APG |
| Infrastructure & science | Google SRE book/workbook, Kubernetes and Terraform/OpenTofu docs, CA/B Forum, OpenTelemetry, NIST SP 800-34 and SP 811, REP 2000 |
| Electrical & embedded | TI/Keysight/Microchip app notes, IATA lithium guidance, eCFR 47 CFR 15, FreeRTOS, Yocto 6.0, kernel docs, labgrid |
| Mechanical | NASA-STD-5001/5020, MIT OCW 2.72 (CC BY-NC-SA, linked only), ISO 10218:2025, EU Machinery Regulation 2023/1230 |
| Chip design | AMD UG903/UG906/UG949/UG1399/UG1700, cocotb 2.0, Verification Academy, LibreLane, IEEE 1801-2024, RISC-V ACT4 |
| Security | OWASP (ASVS 5.0, Top 10:2025, MASVS/MASWE), NIST (800-63-4, IR 8547, FIPS 203-205), ATT&CK v18, CVSS 4.0, EU CRA/RED, EIPs |
| Writing | Google search docs, C4, ASD-STE100 Issue 9, ISO 24495-1, ANSI Z535.6, GRADE, PRISMA 2020, Cepeda 2008 |
| France business & law | service-public / entreprendre.service-public, impots.gouv, Bpifrance Création, CNIL, DGCCRF, EUR-Lex (Reg. 2026/1744) |

## Tool-mastery skills (Nov 2026)

Facts (versions, CLI flags, API names) were taken from official docs, release notes, and the
tools' own source code; text is original. Licenses below are of the source documents.

| Tool | Primary sources | License of source |
|---|---|---|
| KiCad, KiBot | docs.kicad.org, dev-docs.kicad.org, kicad-python, KiBot docs | CC-BY-3.0 / GPL / MIT / AGPL (read only) |
| Altium Designer | altium.com docs and release notes | vendor docs |
| LTspice, spicelib | ADI updates.txt and help, spicelib source | vendor / GPL-3.0 (API only) |
| sigrok/PulseView, Saleae | sigrok wiki, libsigrokdecode, docs.saleae.com, logic2-automation | GPL-3.0 (read only) / Apache-2.0 |
| STM32Cube, PlatformIO, Arduino | ST community release posts, platformio-core, arduino-cli, arduino-ide source | vendor / Apache-2.0 / GPL |
| Tera Term, tio, Wireshark, Lua | Tera Term 5 manual, tio/picocom docs, Wireshark release notes and Lua API, lua.org manual | BSD / GPL / MIT |
| FreeCAD, OpenSCAD | FreeCAD releases and blog, OpenSCAD 2026.11-RC1 source | LGPL-2.1 / GPL-2.0 (facts only) |
| Fusion, AutoCAD | Autodesk help, APS docs, AutoCAD 2027 release notes | vendor docs |
| OrcaSlicer, Cura, Blender | OrcaSlicer wiki and releases, Cura and CuraEngine source, Blender manual and release notes | AGPL-3.0 / LGPL / CC-BY-SA-4.0 (ideas only) |
| Manim, Inkscape, SVGO | docs.manim.community, Inkscape man page and action source, SVGO releases | MIT / GPL / MIT |
| OBS, Audacity, FFmpeg | OBS KB and obs-websocket protocol, Audacity manual, FFmpeg changelog | GPL-2.0 / CC-BY-3.0 / LGPL |
| LaTeX, Typst | LaTeX tagging project, arXiv TeX help, CTAN, typst.app docs | LPPL / Apache-2.0 |
| VS Code, Zed, Git | code.visualstudio.com docs, zed.dev docs and keymaps, git-scm.com | CC-BY-4.0 / GPL / GPL-2.0 |

## Full-stack, maker and France gap fill (Nov 2026)

46 skills from board-level electronics to apps, maker fabrication, and France admin/finance/law.
Facts checked against primary sources; text is original.

| Area | Primary sources |
|---|---|
| Electronics, manufacturing, compliance | TI app notes, BIPM GUM / NIST TN 1297, Consuel, IPC-A-610J/J-STD-001J listings, EUR-Lex (GPSR, Machinery, Batteries, CRA, Toy Safety), Commission single-market pages, ADEME REP |
| Embedded, IoT, kernel | docs.espressif.com, raspberrypi.com, home-assistant.io, MCUboot docs, docs.kernel.org and kernel.org releases, LWN, Rust Embedded book, embassy.dev, ExecuTorch and LiteRT docs |
| Systems, infra, security | cmake.org, Bazel blog, OPNsense docs, openssh.com, learn.microsoft.com (WSL, PowerShell, Sysmon), ANSSI BP-028 and EBIOS RM, ISO 27001/9001 listings, SecNumCloud, FOCUS spec |
| Apps, data, vision | developer.android.com, developer.apple.com, Unity/Unreal/Steamworks terms, W3C DTCG, Airflow/dbt/DuckDB docs, model licence pages (Ultralytics, Meta, Roboflow) |
| Radio, energy, drones, maker | NOAA OSPO, CEPT ERC 70-03, ANFR, photovoltaique.info, Enedis, DGAC drone pages, EASA, LightBurn/xTool docs, EU 10/2011, INRS |
| France personal, IP, associations, procurement, finance | service-public.gouv.fr, impots.gouv.fr and BOFiP, AMF, Banque de France, notaires.fr, ANIL, France Travail/Unédic, CAF, INPI, collectivites-locales.gouv.fr, conseil-etat.fr, Bpifrance |

## Communication & correspondence (Nov 2026)

| Source | License | Use |
|---|---|---|
| service-public.gouv.fr / entreprendre.service-public.gouv.fr (devis, mise en demeure, LRE, injonction de payer, démission, rupture conventionnelle, résiliation en trois clics) | Licence Ouverte | French legal facts, paraphrased |
| CNIL (B2B prospecting, KASPR sanction), cybermalveillance.gouv.fr, 17cyber.gouv.fr | Licence Ouverte | Prospecting rules, phishing and BEC guidance |
| OQLF Vitrine linguistique, digital.gov plain language, HKS "Writing for Busy Readers", NN/g | public / gov | Email conventions and readability evidence |
| ICC Incoterms 2020, IC3 and Europol BEC material | terms of use | Quote terms; fraud patterns |
| Google/Yahoo/Microsoft bulk-sender docs, Microsoft Graph, Apps Script quotas, Thunderbird release notes | vendor docs | Deliverability and tooling facts |

## Bilingual triggering and translation (Nov 2026)

Every description gained French trigger terms (`Mots-clés FR`), written originally; enforced by
`tools/skills.py validate`.

| Source | License | Use |
|---|---|---|
| ISO 17100 / 18587 listings, MQM (themqm.org), SFT, service-public (traducteurs agréés, apostille), notaires.fr | public / terms of use | Translation process, quality, sworn translation |
| FranceTerme, OQLF Vitrine linguistique / GDT, IATE, Termium | public | FR↔EN terminology and typography |
| OQLF / Charte de la langue française (Loi 96), conseil-etat.fr, bk.admin.ch, culture.gouv.fr (loi Toubon) | public | French variants, inclusive writing status, language law |
| GOV.UK, Canada.ca, Australian Style Manual, EC English Style Guide | OGL / public | English variants |
| Unicode UAX/UTS, CLDR 49, ICU 79, MDN Intl, W3C i18n articles, GNU gettext, Fluent, Weblate | Unicode / CC-BY-SA (ideas only) / GPL | Software internationalization |
| Meyer *The Culture Map*, Hall *Beyond Culture*, McSweeney 2002, GLOBE | copyrighted (ideas only) | Cultural adaptation, used with stated caveats |

## Second gap fill (Nov 2026)

33 skills; facts from primary sources, text original.

| Area | Primary sources |
|---|---|
| Safety, reliability, industrial, automotive | IEC/ISO catalogue pages, EUR-Lex 2023/1230, FIDES guide, AEC documents, AUTOSAR, MISRA, Siemens TIA release notes, SISTEMA (DGUV) |
| Simulation and manufacturing | CalculiX, PrePoMax, code_aster, OpenFOAM (.com/.org), ASME V&V 10/20, Protolabs/Xometry design guides |
| Science, data, languages | HiGHS, OR-Tools, CVXPY, GDAL, PostGIS, IGN Géoplateforme, data.gouv.fr, FPP3, MathWorks/Octave docs, php.net, CRAN, wordpress.org, Symfony/Laravel |
| Commerce and backend | PCI SSC, EUR-Lex 2023/2673 and 2024/3228, service-public, impots.gouv OSS, Kafka/RabbitMQ/nginx/HAProxy docs, Let's Encrypt |
| AI | Reg. 2026/1744 commentary, Commission AI Act pages, CNIL, ANSSI, OWASP GenAI (CC-BY-SA, ideas only), llama.cpp/vLLM/Ollama docs |
| Business, career, research | CNIL (marketing, HR), entreprendre.service-public, ANR, EIC, Horizon Europe annexes, Harvard PON, Product Talk |
| Personal France | service-public.gouv.fr, interieur.gouv.fr, ANTS, vie-publique.fr, cybermalveillance.gouv.fr |

## Marketing (Dec 2026)

16 skills; facts from primary sources, text original. Red-teamed: 9 law-heavy skills.

| Area | Primary sources |
|---|---|
| Law and regulators | Code de la consommation and Code de commerce (Légifrance, via service-public / entreprendre.service-public where blocked), DGCCRF, CNIL (pixel recommendation and FAQ 2026, audience-measurement exemption), ARPP, EUR-Lex (EmpCo 2024/825, DSA, Omnibus), décret 2025-1137 (influence) |
| Platforms | Google Ads / Analytics help, Meta Business Help, LinkedIn Marketing Solutions, Microsoft Advertising, TikTok for Business |
| Professional bodies and research | ICC/ESOMAR Code 2025, ISO 20252:2026, AMEC Barcelona Principles 4.0, Baymard Institute, Ehrenberg-Bass, IPA |

## Scientific research (Dec 2026)

8 skills; facts from primary sources, text original.

| Area | Primary sources |
|---|---|
| Evidence methods | Cochrane Handbook v6.5, Garritty et al. BMJ 2024 (rapid reviews), GRADE / Core GRADE (BMJ 2025), PRISMA 2020 and PRISMA-S, EQUATOR (CONSORT 2025, SPIRIT 2025, STROBE, ARRIVE, TRIPOD+AI), riskofbias.info (RoB 2, ROBINS-I V2), QUADAS-3, AMSTAR 2 |
| Literature tools | NCBI E-utilities and MeSH, OpenAlex, Crossref (incl. Retraction Watch data), Semantic Scholar, Unpaywall, arXiv, HAL, Zotero docs |
| Patents | EPO Espacenet and EP Register, WIPO PATENTSCOPE, INPI (base brevets, data.inpi.fr), USPTO Patent Public Search, Lens.org |
| Fact-checking and research ethics | IFCN, Science Feedback, Debunking Handbook 2020, CNIL methodologies MR-001/MR-003, loi Jardé (service-public), ACM artifact badges |

## Evaluated and rejected

| Source | Reason |
|---|---|
| ComposioHQ / travisvn awesome-claude-skills | Link lists, no license |
| alirezarezvani/claude-skills, Jeffallan/claude-skills | Shallow persona skills, volume over tested behavior |
| mukul975/Anthropic-Cybersecurity-Skills (817 skills) | Templated content, factual errors observed (binwalk v2/v3 flags); used only as a topic checklist |
| codejunkie99/Gateflow-Plugin | BUSL-1.1 |
| semgrep/skills | Semgrep Rules License (non-OSI) |
| NeoLabHQ/context-engineering-kit | GPL-3.0 |
| Seeed kicad-mcp-server, Arcadia-1/gmoverid-skill | No license |
| Mass registries (majiayu000, Mindrally) | Generic, low depth |

## Known gaps (next research targets)

Telecommunications (protocol stacks, 5G), power-systems/grid,
MLOps platforms,
frontend frameworks/UX design. Also: eval suites per skill (see `skill-authoring`).
