---
name: skill-authoring
description: Create, improve, and evaluate agent skills (SKILL.md folders) so they trigger reliably and measurably change agent behavior at minimal token cost. Use when writing a new skill, editing or compressing an existing one, a skill fails to trigger or is ignored, or when distilling a methodology, checklist, or document into a reusable skill. Mots-clés FR — créer un skill, écrire une compétence, améliorer un skill, le skill ne se déclenche pas, rédiger un SKILL.md, description du skill, évaluer un skill, compresser des instructions, mots-clés de déclenchement.
license: MIT
---

# Skill Authoring

Treat a skill like code: **no skill without a failing test first.** If you never watched an
agent fail without it, you don't know what it needs to say.

## 1. Red: observe the baseline

1. Write 3-5 realistic task prompts the skill should improve, including one under pressure
   (time pressure, "just quickly…", a tempting shortcut).
2. Run each on a fresh subagent **without** the skill. Record exactly what it did wrong or
   skipped, and the rationalizations it gave, verbatim.
3. Write the pass criteria per prompt (observable: "ran the tests before claiming done",
   "flagged missing decoupling cap"). These are your evals.

No observed failure → the model already does this; don't write the skill.

## 2. Green: write the minimum that fixes the observed failures

Folder `<name>/SKILL.md` with frontmatter `name` and `description`. Hard rules (Agent Skills
spec + Claude API; `tools/skills.py validate` enforces them here):

| Key | Rule |
|---|---|
| `name` | = folder name; `a-z0-9` and single hyphens, no leading/trailing `-`, no `--`; ≤64 chars; must not contain `anthropic` or `claude` |
| `description` | 1-1024 chars (aim ≤1000); no `<` or `>`; must contain "Use when" and end with `Mots-clés FR — ...` (8-15 French trigger terms); no `: ` or ` #` (strict YAML) (repo rules) |
| `license`, `compatibility`, `allowed-tools` | Optional. `compatibility` (≤500 chars) only for real environment needs ("Requires git and network"); `allowed-tools` is experimental and client-specific |
| `metadata` | Spec allows a nested string map, but this repo's parser accepts flat `key: value` only, so don't use it here |

Any other key (`when_to_use`, `disable-model-invocation`, `context`, `paths`, …) is a Claude
Code extension: the spec validator (`skills-ref`) rejects it, other clients may too, and so does this repo.

**Description = discovery.** Third person. What it covers (a topic, not a step list) + "Use when"
with the concrete words tasks contain: file types, tools, symptoms, part names. Lead with the
most common trigger in the first sentence (Claude Code truncates long listings). Do **not**
summarize the workflow there. Agents that read a summary follow it and skip the body. Models
under-trigger, so be specific and slightly broad.

**Body** (aim < 200 lines; hard cap 500):
- Only what the baseline got wrong or omitted. Assume a smart reader; cut explanations it
  doesn't need. Keep critical rules at the top: after compaction Claude Code re-attaches only
  the first ~5,000 tokens of each invoked skill, within a 25,000-token total where the oldest
  skills drop first (spec also recommends a body < 5,000 tokens).
- Write standing instructions, not one-time steps: the loaded body stays in context for the
  rest of the session and is not re-read.
- Match strictness to fragility: prose for judgment calls, checklists for ordered work, exact
  commands/scripts for brittle operations.
- Every step ends in a checkable completion criterion.
- One default with an escape hatch, not a menu of options.
- One term per concept, used consistently. No dates or "new in version X" that will rot;
  put superseded methods in a short "Old patterns" section if agents still meet them.
- A rule that must never be broken belongs in a script, validator, or harness hook, not in
  stronger wording. If "MUST"/"IMPORTANT" keeps getting ignored, enforce it deterministically.
- Scripts: say whether to **run** or **read** each one; handle errors inside the script instead
  of punting to the agent; justify every constant; make validators name the bad value and list
  valid ones. Forward-slash paths only; name required packages instead of assuming them.
- MCP tools: use fully qualified names (`ServerName:tool_name`); bare names fail when several
  servers are connected.
- Long tables/catalogs go in `references/<topic>.md` (one level deep, a `## Contents` section
  if >100 lines), linked with a line saying **when** to open it. Deterministic logic goes in
  `scripts/` (the agent pays only for the output).

| Observed failure | Fix in the skill |
|---|---|
| Skips a step under pressure | Hard rule + "excuses to reject" table built from the recorded rationalizations |
| Output in the wrong shape | A positive template of the required output |
| Omits an element | A required slot in the template / checklist item |
| Applies rule in wrong situations | Tie the rule to an observable condition |
| Doesn't load the skill | Rewrite the description with the trigger words from the failing prompts |

## 3. Refactor: close loopholes, then compress

1. Rerun the evals with the skill. Each new failure → targeted fix. Repeat until all pass.
2. Delete each sentence and ask: would an eval fail without it? If not, cut it.
3. Check triggering: 10 prompts that should load it and 10 near-misses that shouldn't.
4. Test on every model tier you ship to: a small model shows missing guidance, a large one
   shows over-explanation you can cut.
5. Watch how the agent navigates: a reference file it never opens is unnecessary or badly
   signposted; one it opens on every run belongs in `SKILL.md`.

## Improving an existing skill

Same loop: find the eval it fails (or the tokens it wastes), change only that, rerun. Merge
skills that overlap; link to related skills by name instead of duplicating content.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

All eval prompts pass with the skill and the failures recur without it; the description
triggers on the positive set and not the near-misses; the validator passes
(`python3 tools/skills.py validate` in this repo; `skills-ref validate ./skill` from the spec
project elsewhere); every relative link resolves.
