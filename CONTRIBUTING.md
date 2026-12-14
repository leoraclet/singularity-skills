# Skill Authoring Standard

Every skill here must earn its tokens. A skill is loaded into an agent's context, so each line
costs on every use. The bar: **an expert agent following this skill does measurably better work
than the same agent without it.**

## Development setup

With Nix (recommended): `nix develop`, or install [direnv](https://direnv.net/) with
[nix-direnv](https://github.com/nix-community/nix-direnv) and run `direnv allow` once; the shell
then activates automatically in this folder with every tool pinned (Python, make, git, gh, curl,
jq, ripgrep). Without Nix you only need Python 3.11+ and make (`gh` for `make links`).

```bash
make            # list tasks
make check      # what CI runs: validate, tool self-tests, EN/FR trigger test
make index      # regenerate INDEX.md and index.json after any change under skills/
make holdout    # measure triggering on the holdout set (never tune against it)
make links      # network link check (weekly in CI)
nix flake check # the same checks in the pinned sandbox
```

## Contract (enforced by `python3 tools/skills.py validate`)

```
skills/<category>/<skill-name>/
  SKILL.md            # required: frontmatter + core instructions, <= 500 lines (aim for < 200)
  references/*.md     # optional: deep detail, loaded only when SKILL.md points to it
  scripts/*           # optional: deterministic helpers (stdlib-first, no network)
```

Frontmatter is flat `key: value` only:

```yaml
---
name: skill-name            # = folder name, lowercase-hyphenated, globally unique
description: What it does, concretely. Use when <triggers: tasks, file types, keywords>. Mots-clés FR — <French triggers>
license: MIT                # optional; required if the skill adapts third-party material
---
```

The `description` is the only part an agent sees before deciding to load the skill. It must name
the trigger situations, in the words a user or task would actually use. Max 1024 chars (aim
≤1000). The library is bilingual for triggering: skills are written in English, and every
description ends with `Mots-clés FR — term, term, ...` (8-15 French terms a French speaker would
type, incl. common franglais). Keep it a valid plain YAML scalar: no `: ` and no ` #`.
`tools/skills.py validate` enforces both.

## What goes in the body

1. **The non-obvious.** Skip what a capable model already does by default. Keep the rules it gets
   wrong without being told: pitfalls, ordering, thresholds, real numbers, failure modes.
2. **A procedure, not an essay.** Numbered steps, decision tables, checklists. Every step either
   changes an action or is a check that can fail.
3. **A stop condition / verification.** How the agent knows it is done and correct.
4. **Progressive disclosure.** Put long tables, catalogs, and examples in `references/`, linked
   from the body with one line on *when* to open them.

Leave out: motivational text, restating the description, generic advice ("write clean code"),
long examples a model can produce itself, and duplication of another skill. Link to the other
skill by name instead.

## Sources and licensing

- Original writing is MIT (see `LICENSE`).
- Adapting third-party skills: only from permissive licenses (MIT, Apache-2.0, BSD, CC-BY). Keep the
  attribution in `docs/sources.md` and set `license:` in frontmatter. Ideas and methods aren't
  copyrightable; text is. When in doubt, re-express the ideas in your own words and cite them.
- Never vendor content with no license or a proprietary one. Link to it in `docs/sources.md` instead.

## Checklist before merging

- [ ] `python3 tools/skills.py validate` passes; `python3 tools/skills.py index` regenerated
- [ ] No overlap with an existing skill (search `INDEX.md`); extend that skill instead
- [ ] Technical claims checked (numbers, standards, tool flags)
- [ ] Sources recorded in `docs/sources.md`
