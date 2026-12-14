---
name: technical-writing
description: Clear, reader-first technical documentation and communication — READMEs, API docs, tutorials, design docs, runbooks, reports, commit/PR text, and status updates — with structure chosen by document type and audience. Use when documenting a project for new developers, writing or editing documentation, explanations, reports, or any prose meant for engineers, users, or stakeholders. Mots-clés FR — rédaction technique, documentation, fichier README, tutoriel, document de conception, procédure d'exploitation, message de commit, description de pull request, point d'avancement, compte rendu, rédiger, documenter un projet, documentation développeur, nouveaux développeurs, guide du contributeur.
license: MIT
---

# Technical Writing

## Before writing: reader and job

Answer three questions: **Who reads this** (role, what they already know)? **What will they do
after** (decide, run a command, debug, approve)? **What's the one thing they must take away**?
Write for that reader and that action; cut everything that doesn't serve them.

## Pick the document type and don't mix them

The first four rows are the Diátaxis types; the last two are common non-Diátaxis forms. If a
page mixes types (a tutorial that turns into reference), split it and link the parts.

| Type | Reader's need | Shape |
|---|---|---|
| Tutorial | Learn by doing | Guaranteed-to-work steps toward one result; minimal explanation |
| How-to guide | Accomplish a specific task | Goal → prerequisites → numbered steps → verify |
| Reference | Look something up | Complete, consistent, terse; tables; every param/default/error |
| Explanation | Understand why | Concepts, trade-offs, history, diagrams |
| Report / design doc / status | Decide | Bottom line first, then evidence, then detail |
| Runbook | Act under stress | Symptom → diagnosis commands → fix → escalate; no prose |

## Specialized formats (load the matching skill)

| Writing | Skill |
|---|---|
| Test/lab/analysis/investigation report | `technical-reports` |
| App note, design guide, reference design | `application-notes` |
| SDK/API/hardware integration guide, ICD, register map, bring-up guide | `integration-guides` |
| Textbook, course, training material, exercises | `educational-writing` |
| User manual, quick start, SOP, maintenance procedure | `user-manuals-procedures` |
| Spec / PRD | `writing-specs` · Design doc / ADR: `software-architecture` |
| Diagrams, figures, charts | `technical-diagrams` |
| Editing for clarity, style guide, translation-ready text | `technical-editing` |
| Doc site, docs in CI, API reference generation | `docs-as-code` |
| Typesetting a paper, thesis or report in LaTeX (build, bibliography, arXiv) | `latex` |
| Typesetting in Typst (templates, packages, PDF/UA export) | `typst` |

## Rules that matter most

1. **Lead with the conclusion** (BLUF). Summary/answer in the first two sentences.
2. **Concrete over abstract**: real commands, real values, real error messages, a working
   example. Every code block must run as written (or be marked as pseudocode).
3. **Structure for scanning**: descriptive headings, short paragraphs, lists for parallel items,
   tables for comparisons, numbered lists only for ordered steps.
4. **Plain words, short sentences, active voice**: "Run `make`", not "The build can be executed
   by running...". Define each term once and use it consistently; don't vary terms for style.
5. **State prerequisites and versions** up front; state what success looks like after steps.
6. **Cut**: filler ("simply", "basically", "it should be noted that"), hedges without content,
   repetition, marketing adjectives, apologies, and self-reference.

## Specific forms

- **README**: what it is (1-2 lines) → quickstart that works in <5 min → usage → config →
  contributing/license. Put the install-and-run command near the top.
- **API reference**: per item: signature, purpose (1 line), params (type, default, constraints),
  return, errors, minimal example.
- **Status update**: state (on track/at risk/blocked) → what changed → next → asks.
- **Explaining to a non-expert**: start from what they know, one new idea at a time, an analogy
  only if it's accurate, then the precise version.

## Edit pass

Read it as the target reader: Does the first paragraph tell them whether to keep reading? Can
they act on each step without guessing? Any term used before it's defined? Any sentence you
could delete without loss? Delete it. Verify every command, link, and number.

**Reader test** for important docs: list the 3-5 questions the target reader will arrive with;
give the document *alone* to a fresh-context subagent and have it answer them. Every wrong or
"not stated" answer marks a gap. Fix and repeat until it answers all correctly.

For translating or localizing documentation (glossary, translation memory, MT post-editing, review), see `translation-localization`.
Writing for global or non-native English readers, or choosing US vs UK English: see `english-language-variants`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

The reader, their next action, and the takeaway are stated; the page is one document type;
every command, link, and number was checked; and, for important docs, the reader test passes.
