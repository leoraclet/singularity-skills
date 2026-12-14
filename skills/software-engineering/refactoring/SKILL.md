---
name: refactoring
description: Safe behavior-preserving restructuring — when to refactor, small verified steps, standard moves, and how to simplify code without breaking callers. Use when code is hard to change, duplicated, overly complex, or before adding a feature to messy code, and when asked to clean up, simplify, or restructure. Mots-clés FR — refactorisation, remaniement de code, nettoyer le code, simplifier le code, code dupliqué, code spaghetti, dette technique, restructurer, lisibilité, code illisible, réorganiser le code, extraire une fonction
license: MIT
---

# Refactoring

Refactoring changes structure, **never behavior**. If behavior changes too, that's two
changes. Do them in separate commits.

Changes spanning dozens of files, upgrades, or deprecations: `codebase-migration`.

## Preconditions

1. Tests cover the code you'll touch. If not, add characterization tests first
   (`test-driven-development`).
2. You know every caller: grep the symbol, check dynamic uses (reflection, string dispatch,
   config, templates, public API consumers you can't see).
3. A clean working tree so each step is a reviewable diff.

## Process

- **Preparatory refactoring**: before a feature, first make the change easy (refactor, green,
  commit), then make the easy change in a separate commit.
- Take **small steps**, each leaving the code compiling and green. Run tests after every step.
  A step went red and the cause isn't obvious in a minute → revert it and take a smaller step;
  don't debug inside a refactoring.
- Prefer tool-assisted moves (IDE/LSP rename, extract) over manual text edits. Name each step
  by its catalog move ("Extract Function", "Move Field") in the commit message.
- For public APIs: **parallel change** (expand: add the new form → migrate callers →
  contract: deprecate, then remove). Never break external callers in one step.
- Too big for one sitting: **branch by abstraction** (introduce an interface over the old
  code, build the new implementation behind it, switch, delete the old) or, for a whole
  subsystem, a **strangler fig** (route traffic piece by piece to the new code). Keep trunk
  releasable throughout; avoid long-lived refactoring branches.

## Moves by smell

| Smell | Move |
|---|---|
| Long function | Extract function around each commented "section"; name it for *what*, not *how* |
| Duplicated logic | Extract once the *third* copy appears, or when copies must change together |
| Long parameter list / data clumps | Introduce a parameter object / struct |
| Nested conditionals | Guard clauses, early return; replace flag args with two functions |
| Switch on type repeated in many places | Polymorphism or a dispatch table |
| Feature envy (uses another module's data) | Move function to where the data is |
| Primitive obsession (strings for IDs, units) | Small value types |
| Shotgun surgery (one change, many files) | Gather the scattered responsibility into one module |
| Dead code / unused params / speculative generality | Delete (version control remembers) |

## Simplification bias

Deleting beats abstracting. Inline a one-use wrapper, remove an interface with one
implementation, collapse layers that only forward calls. Add an abstraction only when two
real, current uses need it, not for hypothetical ones. **Deletion test**: if you deleted this
module/layer, would complexity disappear, or just move to its callers? Keep only layers that
concentrate complexity behind a small interface (deep modules), not ones that pass it through.

## Verify

Same tests green before and after, no test edits except mechanical renames, public interface
unchanged (or migration documented), and a diff a reviewer can follow step by step.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

Every step was committed green, structural commits contain no behavior change, the test suite
is unchanged apart from mechanical renames, no caller (including dynamic and external ones)
is broken, and any temporary parallel code paths have a removal ticket or are gone.
