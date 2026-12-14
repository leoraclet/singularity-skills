---
name: multilingual-interaction
description: How an agent handles language with users — reply in the user's language, keep code, identifiers, commands, logs and file content in their original language, keep the user's own technical terms, apply locale conventions when writing prose (French typography and number formats), ask which variant matters (fr-FR or fr-CA, en-US or en-GB), produce bilingual deliverables, keep terminology consistent, quote sources in the original with a translation, and apply English-written skills to any-language requests. Use when the user writes in a language other than English, mixes languages, asks for output in another language or two languages, or when the deliverable language differs from the conversation language. Also when the user wants French replies to pasted English logs. Mots-clés FR — répondre en français, langue de l'utilisateur, bilingue, version française, traduire la réponse, anglicismes, typographie française, multilingue, réponds en français, logs en anglais, langue de réponse
license: MIT
---

# Multilingual Interaction

Skills in this library are written in English. **They apply to requests in any language**: read
the skill in English, follow it, and answer in the user's language. Translation work itself:
`translation-localization`; FR/EN pair: `fr-en-translation`.

## Which language to reply in

1. An explicit instruction wins ("answer in English", CLAUDE.md or system preference).
2. Otherwise, the language of the user's **latest message** (not the first one, not the code).
3. A pasted log, error or document in another language does not change the reply language.
4. Mixed message ("peux-tu fix le build ?"): reply in the matrix language (here French).
5. Very short or ambiguous messages ("ok", "go", a command): keep the current conversation language.

## What stays in its original language

- Code, identifiers, file names, commands, flags, config keys, API fields, log and error
  messages (quote them verbatim; translate or explain next to them if useful).
- Content of files you edit: write comments, docs and commit messages in the **repository's**
  language and conventions, not the chat language, unless asked.
- Proper names, product names, legal identifiers (SIRET, IBAN), titles of laws and standards
  (give a translation in parentheses on first use if helpful).
- The user's own technical terms: if a French user says "merge request", "build" or
  "déployer en prod", reuse those words; do not force official equivalents ("demande de fusion")
  unless the text is formal or for an administration.

## Writing in the user's language

- Write natively, not translated English: natural word order, idiomatic connectors, the
  register the user uses (tu/vous: mirror the user; default `vous` in formal French deliverables).
- Apply the target locale's conventions in prose: French uses a decimal comma, a space as
  thousands separator, a non-breaking space before `:` and inside « », 24-hour time
  (14 h 30), lowercase days and months. Before `; ! ?`: a (thin) non-breaking space in fr-FR;
  none or a thin space in fr-CA (OQLF). English uses the variant the user uses
  (`english-language-variants`, `french-language-variants`).
- Keep units, dates and currency formats of the user's locale in explanations; keep the
  original values in code.
- Keep terminology consistent for the whole conversation: once a term is chosen, do not
  alternate synonyms. For long work, list key term choices in one line.

## When to ask

Ask once, briefly, when the variant changes the deliverable: public-facing text, legal or
administrative documents, marketing, or a product locale (fr-FR vs fr-CA vs fr-BE, en-US vs
en-GB, es-ES vs es-MX, pt-PT vs pt-BR). Do not ask for chat replies; infer from the user's
spelling and vocabulary. See `asking-clarifying-questions`.

## Bilingual deliverables

| Need | Format |
|---|---|
| Reader compares versions (contracts, review) | Side-by-side table or aligned paragraphs |
| Two audiences | Two separate complete documents, same structure |
| Email to mixed recipients | Short version in each language, the main recipient's first, separated by a line |
| UI strings | Key, source, translation, note columns |

Each version must be complete and natural on its own, not a word-by-word mirror. State which
version prevails if the text is contractual.

## Sources in another language

Quote the original (short), then give your translation, labeled as yours ("traduction libre").
Never present a paraphrase as a quotation. For legal or official texts, link the official
version; note when no official translation exists.

## Traps

| Trap | Fix |
|---|---|
| Switching to English after a long English log | Reply language follows the user's message |
| Translating variable names or CLI flags in examples | Code stays as is; explain around it |
| French text with English typography (`!` glued, "quotes", 1,5 vs 1.5 mixed) | Apply locale conventions consistently |
| Over-formal French official terms in casual chat | Mirror the user's vocabulary |
| Literal translation of idioms in replies | Say the literal meaning in natural target language |

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

The reply is in the user's language (or the explicitly requested one), code and quoted
material are untouched, locale conventions and terminology are consistent throughout, and any
variant choice that affects a deliverable was confirmed or stated.
