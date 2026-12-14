---
name: technical-editing
description: Editing technical text for readability, clarity, and efficiency — the layered edit (structure, paragraph, sentence, word), plain-language rules, consistent terminology, controlled language for procedures (Simplified Technical English), numbers and units style, writing for translation and non-native readers, accessible documents, style guides (Google, Microsoft), and tools (Vale, readability checks). Use when editing or reviewing any document, README, report, or guide for clarity, shortening a long text, making writing easier to read or translate, or creating a team style guide. Mots-clés FR — relecture, correction, réécriture, clarté, simplifier un texte, raccourcir, guide de style, charte rédactionnelle, terminologie, langage clair, traduction, unités et nombres, édition technique, révision.
license: MIT
---

# Technical Editing

Edit in layers, top down: fixing sentences in a section that should be deleted is wasted work.

## 1. Structural edit

- Does the first paragraph say what this is, who it's for, and the main point?
- Is the order the reader's order (task sequence, decision order), not the writer's discovery order?
- Does each section have one job? Merge duplicates, delete what doesn't serve the reader, move
  detail to appendices or links.
- Headings: descriptive and parallel ("Configure the server", "Verify the connection"), so the
  outline alone tells the story.

## 2. Paragraph edit

Topic sentence first; one idea per paragraph; 2-5 sentences. Lists for 3+ parallel items,
tables for comparisons across attributes, numbered steps only for sequences.

## 3. Sentence and word edit (plain language)

| Rule | Before → after |
|---|---|
| Active voice, actor first | "The file is read by the parser" → "The parser reads the file" |
| Short sentences (~15-20 words average; one idea each) | Split at "and", "which", "; " |
| Verbs, not nominalizations | "perform an installation of" → "install" |
| Cut empty words | "in order to" → "to"; "it is important to note that" → delete |
| Concrete, specific | "large improvement" → "40% faster (120 → 72 ms)" |
| Positive form | "do not forget to" → "remember to" |
| Conditions before instructions | "If the LED is red, restart the device." |
| One term per concept | Don't alternate "node / server / host" for the same thing |

Procedures in safety-critical or translated documents: ASD-STE100 Simplified Technical English
(an international standard since Issue 9; free copy on request): only approved words in their
approved meaning plus your project's technical names and verbs; procedural sentences ≤ 20
words, descriptive sentences ≤ 25 words; one instruction per sentence (two only if done at
the same time); imperative for instructions; paragraphs ≤ 6 sentences.

Plain-language test (ISO 24495-1): can the intended reader **find** what they need,
**understand** it, and **use** it, and is everything in it **relevant** to them? A text that
passes the table above but fails one of these four still fails.

## 4. Numbers, units, and conventions

SI units with a space (`10 kΩ`, `5 V`, `20 °C`); SI puts a space before `%` but Google and
Microsoft styles write `40%`: follow the house style and apply it everywhere; consistent decimal separator; ranges with units
on both ends or clearly stated; dates in ISO 8601 for international audiences; define every
abbreviation at first use; code, commands, file names, and UI labels in a consistent format.

## 5. Writing for translation and global readers

Avoid idioms, phrasal verbs with many meanings, and humor; keep sentences complete (no dropped
articles); don't build sentences from string fragments in software UI; leave room for text
expansion in layouts: about 30% for long text, but short strings (labels, buttons ≤ 10
characters) can grow to 2-3× in European languages (W3C/IBM figures), so never size UI to
the English word. Keep a terminology list (term, definition, forbidden synonyms) and hand it
to translators.

## 6. Accessibility of documents

Real headings in order (not bold text), alt text for informative images, link text that says
where it goes, sufficient contrast, tables with header rows, no meaning by color alone.

## 7. Tools

Vale with a style package (Google, Microsoft, write-good) in CI; spell checker with a project
dictionary. Readability scores (Flesch-Kincaid etc.) are rough signals only: they count
syllables, not clarity. The final check is a reader from the audience (reader test in
`technical-writing`). Style guides: Google developer documentation style guide, Microsoft
Writing Style Guide; adopt one and record exceptions.

For editing emails specifically (subject, single ask, FR/EN formules), see `email-writing`.

For reviewing a French or English translation (false friends, typography conversion), see `fr-en-translation`.
Making a document consistent in one English variant (US, UK, Canadian, Australian spelling, dates, punctuation): see `english-language-variants`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

The structure follows the reader's task, every paragraph has one idea, sentences pass the
plain-language table, terminology and units are consistent, and a target reader confirmed it is clear.
