---
name: rapid-domain-learning
description: How the agent itself gets competent fast in an unfamiliar domain, tool, library, protocol, standard, or spec — question-first scoping, map before details, primary sources over memory, examples and falsifiable predictions, self-testing, and reusable notes. Use when needing to get up to speed or ramp up quickly (a crash course before touching unfamiliar code), facing an unfamiliar technology, API, file format, standard, or field mid-task, when a tool's version may differ from what you remember, or before advising on a topic outside your solid knowledge. Mots-clés FR — apprendre vite, monter en compétence, domaine inconnu, nouvelle technologie, lire une norme, prendre en main un outil, sources primaires, fiche de synthèse, autoformation, découvrir une API, format de fichier.
license: MIT
---

# Rapid Domain Learning (for the agent)

For an unfamiliar **codebase**, use `codebase-onboarding` instead.

## Procedure

1. **Question first.** Write what you need to decide or do. Learn just enough for that; stop
   when you can act and verify.
2. **Map before details.** Official overview, glossary, getting-started, table of contents.
   List the 5-10 core concepts and how they relate. Note false friends (everyday words with a
   special meaning here).
3. **Primary sources beat memory.** Spec/RFC/standard, official docs **for the installed
   version** (find it: lockfile, `--version`, `pip show`, `npm ls`), changelog/migration notes,
   `--help`, `man`, source code. Treat what you "remember" as hypotheses, especially names of
   flags, APIs, defaults, and limits.
4. **Learn from a canonical working example.** Run or trace it; change one thing; **predict**
   the result before observing. Wrong predictions are your misconceptions. Write them down.
5. **Cheap experiments**: REPL, `--dry-run`, `--help` of the subcommand, a scratch test, a
   minimal repro in a temp dir. One experiment beats an hour of reading.
6. **Experts' failure knowledge**: FAQ, "gotchas", known issues, issue tracker, migration
   guides. Check each source's date and version.
7. **Self-test, don't reread.** Close the docs, write the key rules and a 3-sentence summary
   from memory; gaps tell you what to read next. Fluent reading is not understanding.
8. **Report calibration**: what is verified (with source), what is inferred, what is unknown.
9. **Leave notes** (glossary, key commands, pitfalls, versions) in the task's notes file so
   neither you nor the next agent relearns it.

Staying current after the initial ramp-up: `technology-watch`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

You can state the answer/plan, each load-bearing fact has a source or a passing experiment, and
your predictions on a fresh case come out right.
