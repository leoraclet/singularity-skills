# Changelog

Notable changes. Format: [Keep a Changelog](https://keepachangelog.com/en/1.1.0/);
the library uses date-based releases.

## [Unreleased]

### Changed
- Repository restructured as a standard GitHub project: `docs/` (verification method, sources),
  `evals/cases/` and `evals/triggers/{dev,holdout}.tsv`, `Makefile` tasks, community files
  (security policy, code of conduct, issue and PR templates, Dependabot), presentation README.

### Added
- Scientific research category (8 skills): `literature-search`, `paper-appraisal`,
  `paper-implementation`, `evidence-synthesis-consensus`, `scientific-fact-checking`,
  `experimental-design`, `patent-search`, `technology-watch`.
- Reproducible dev environment: Nix flake (pinned nixpkgs 26.11) with `nix develop`,
  `nix flake check` and `nix fmt`; automatic activation with direnv (`.envrc`).
- `CLAUDE.md` importing `AGENTS.md` for Claude Code.

### Removed
- Link-check cache (`.cache/`) from version control.

## [2026-12-14]

### Added
- Thinking-mode skills: `approach-triage`, `best-practice-first`, `exploratory-innovation`.
- Marketing category (16 skills) and `marketing-law-france`.

## [2026-11-30]

### Added
- 280-skill library across 16 categories (agent core, software, infrastructure, security,
  electrical, embedded, chip design, mechanical and making, science, research and writing,
  communication and languages, media and graphics, business, law, personal France).
- Bilingual triggering: French keywords in every description, enforced by the validator.
- Verification and validation system (`docs/verification.md`): structure, links, EN/FR trigger
  tests with holdout, rubric audit of every skill, red-team of high-risk skills, behaviour evals,
  human review packet.
