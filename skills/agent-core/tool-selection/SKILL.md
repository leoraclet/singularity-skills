---
name: tool-selection
description: Choosing the best tool, library, language, or software for a task — preferring free/open-source, industry-standard, well-reputed, or best-in-class specialized options, and using what the project already has. Use when picking a library, framework, CLI tool, database, EDA/CAD/simulation tool, security tool, or service, when asked "what should I use for X", or before adding any new dependency. Mots-clés FR — choisir un outil, quelle bibliothèque utiliser, quel logiciel, open source, libre et gratuit, comparer des frameworks, ajouter une dépendance, quel langage choisir, base de données, que me conseillez-vous.
license: MIT
---

# Tool Selection

## Decision order (take the first that fits)

1. **Already in the project or environment?** Use it: an installed dependency, house helper,
   the repo's chosen framework, the team's toolchain. Switching costs beat small quality gains.
2. **Standard library / platform built-in** covers it in a few lines? Use that. Don't add a
   dependency for a few lines of code.
3. Otherwise pick a new tool by the criteria below and say why in one line.

## Criteria (in priority order)

1. **Fit**: does the job fully, on the user's platform, language, scale, and constraints.
2. **Free and open source preferred** (OSI license; check compatibility, e.g. GPL/AGPL in
   proprietary products, SSPL/BUSL "source-available" is not open source). Choose proprietary
   only when it is the clear industry standard with no adequate FOSS equivalent, or the user
   already uses it. Then say so and name the best FOSS alternative.
3. **Industry standard**: widely adopted, documented, hireable skills, long-term support.
4. **Reputation and health**: active maintenance (recent releases, issue response), security
   track record, real users. Check the repo; don't rely on memory of past popularity.
5. **Specialization**: a purpose-built best-in-class tool beats a generalist for its niche,
   even if less known (e.g. `ripgrep` for code search, `hyperfine` for benchmarks).
6. **Cost of adoption**: install size, learning curve, lock-in, licensing fees.

For MCP servers (agent integrations), apply the extra vetting in `mcp-servers`.

## Rules

- **Verify before recommending**: current version, license, and maintenance status from the
  repo/package registry. Tools get deprecated, relicensed, and forked (e.g. Terraform → BUSL,
  so OpenTofu; Redis → source-available in 2024, so Valkey, then Redis 8 added AGPLv3 as an
  option). Flag such changes, and state the license of the exact version you pin.
- **Confirm the package exists and is the real one** before installing: open its registry page
  (PyPI, npm, crates.io) and check owner, linked source repo, age, and downloads. Model-suggested
  package names are often invented (≈5% for commercial models, ≈22% for open ones in one study),
  and attackers register those names (slopsquatting). Watch for typosquats one letter off.
- Health check in one call: OpenSSF Scorecard (`scorecard.dev`) or deps.dev for maintenance,
  CI, and security practices; archived or single-maintainer-gone-quiet repos are a no.
- Recommend **one default** with a one-line reason, plus at most one alternative and when to
  prefer it. Don't give a survey.
- Match the user's ecosystem (Python project → Python tool) and skill level.
- Pin versions when you add something; record why in the commit/PR.

## Catalog

Curated defaults by domain (software, data, docs, EE/PCB, embedded, chip design, security,
infrastructure, science), with FOSS first and proprietary standards marked:
[references/catalog.md](references/catalog.md). Open it when choosing a tool in an unfamiliar
domain. Verify freshness before relying on an entry.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

The choice states the tool, pinned version, license, and a one-line reason; existence,
maintenance, and license were checked at the source this session; and at most one alternative
is named with when to prefer it.
