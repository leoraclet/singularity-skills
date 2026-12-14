---
name: software-internationalization
description: Engineering i18n and l10n of software — UTF-8 end to end, NFC normalization, grapheme clusters, collation and case traps (Turkish i), CLDR and BCP 47 locales, ICU MessageFormat and MF2 plurals and select, gettext PO, Fluent, i18next, FormatJS, Lingui, JavaScript Intl and Temporal, time zones (IANA, UTC storage), ISO 4217 currencies, string externalization and translator context, pseudo-localization, text expansion, RTL and bidi with logical CSS, fonts, locale negotiation, continuous localization (Weblate, Crowdin, Lokalise, Tolgee), locale test matrices. Use when making an app multilingual, adding a language, fixing broken accents, plurals, dates, sorting or RTL layout, choosing an i18n library or TMS, or reviewing code for i18n bugs. Mots-clés FR — internationalisation, localisation logicielle, traduction d'application, fichiers de traduction, pluriels, fuseaux horaires, encodage UTF-8, caractères accentués, format de date, format monétaire, arabe RTL, pseudo-localisation, multilingue
license: MIT
---

# Software Internationalization

i18n = make the code locale-neutral once; l10n = supply each locale's text and data. Do i18n
before the first translation: retrofitting costs ~10x. Translation process: `translation-localization`.
Content and cultural choices: `cultural-adaptation`. `hreflang` and localized URLs: `seo-optimization`.
`lang` and `dir` attributes, accessible language switching: `html-authoring`, `web-accessibility`.

## Current baselines (verify current)

Unicode 18.0 (Sept 2026) · CLDR 49 / ICU 79 (Oct 2026) · ICU4X 2.x · IANA tzdb 2026f ·
GNU gettext 1.0 (Jan 2026) · Unicode MessageFormat 2 is a stable CLDR spec; the JS
`Intl.MessageFormat` proposal is still early-stage, use the `messageformat` 4.x package ·
Temporal is ES2027 (Stage 4 in March 2026), shipped in Firefox 139+, Chrome 144+, Node 26; check
Safari before relying on it without a polyfill.

## 1. Text and Unicode

- **UTF-8 everywhere**: source files, HTTP `Content-Type; charset=utf-8`, DB, CSV exports (add a
  BOM only for Excel imports), filenames, logs. MySQL: `utf8mb4` (never `utf8`, which is 3-byte
  and drops emoji); PostgreSQL: UTF8 database encoding.
- **Normalize to NFC** at input boundaries (é can be 1 or 2 code points). Use NFKC + case fold
  for identifiers, usernames and search keys (UAX #31, UAX #15); check confusables for
  usernames and domains (UTS #39).
- **Length is not `len()`**: JS `.length` counts UTF-16 units, Python `len` code points; users
  see grapheme clusters (👩‍👩‍👧 is one). Use `Intl.Segmenter` (JS), `regex` module `\X` (Python),
  ICU BreakIterator. Truncate on grapheme boundaries; size DB columns in characters, not bytes.
- **Case**: `toUpperCase()` depends on locale (Turkish `i` → `İ`, German `ß` → `SS`). For
  protocol strings and identifiers, use locale-independent mapping (`Locale.ROOT` in Java,
  `toLowerCase()` in JS without locale); for user text, pass the user's locale explicitly. Compare
  case-insensitively with case folding (`str.casefold()`), not `lower()`.
- **Sorting and search**: byte order is wrong for every language. Use `Intl.Collator`, ICU
  collation, PostgreSQL ICU collations (`CREATE COLLATION ... (provider = icu, locale = 'fr-FR')`),
  MySQL `utf8mb4_0900_ai_ci` or a locale-specific one. Accent- and case-insensitive search needs
  collation strength settings, not regex hacks.
- **Bidi controls in source** (Trojan Source, CVE-2021-42574): lint for U+202A-U+202E and
  U+2066-U+2069 in code reviews.

## 2. Locales

- Tags are **BCP 47** (`fr-CA`, `zh-Hant-TW`, `sr-Latn`, `es-419`); canonicalize with
  `Intl.getCanonicalLocales`. Never use underscores in web APIs (`fr_FR` is POSIX/gettext only).
- **Negotiation order**: explicit user choice (stored on account) > URL or subdomain >
  `Accept-Language` > default. Never infer language from IP or country (CH, BE, CA, IN, many
  others are multilingual). Fallback chain: `fr-CA` → `fr` → default.
- Language selector lists endonyms ("Deutsch", "日本語"), no flags, reachable on every page.
- Separate **language** (UI text) from **region formats** (dates, numbers) and from **time
  zone** and **currency**: a French speaker in Canada paying in USD is valid.

## 3. Messages

Rules that prevent most l10n bugs:
- **Never concatenate** sentence pieces or build plurals with `+ "s"`; word order changes per
  language. One full message per sentence with **named placeholders**.
- Plurals use CLDR categories (`zero one two few many other`): English 2 forms, French 3 (0 and 1
  are `one`; `many` for large round numbers like "1 million de"), Polish and Russian 3-4,
  Arabic 6, Japanese 1. Always include `other`.
- Gender and other variants via `select`; avoid messages that require the user's gender when a
  neutral phrasing exists.
- **One key per context**: "Open" (verb) and "Open" (status) are separate strings. gettext:
  `msgctxt`; key-based systems: semantic keys (`order.status.open`).
- **Translator context**: comment on every non-obvious string (where shown, max length,
  placeholder meanings); screenshots in the TMS beat comments.
- Keep markup out of strings or use the library's rich-text tags; never let translators edit raw HTML attributes.
- Format numbers, dates and lists **inside** the message formatter with the message's locale.

ICU MessageFormat example:
```
{count, plural, =0 {No files} one {# file} other {# files}} in {folder}
```

| Stack | Default choice | Notes |
|---|---|---|
| React / JS | FormatJS (react-intl) or Lingui | ICU MF1 syntax; compile messages at build for size |
| JS framework-agnostic | i18next | Own JSON format (`_one`, `_other` suffixes via `Intl.PluralRules`); `i18next-icu` for ICU syntax |
| MF2 adopters | `messageformat` 4.x | Reference JS implementation of Unicode MF2 |
| Python, C, PHP, Linux desktop | gettext PO + Babel (Python), Django and Flask built-ins | `msgfmt --check` validates format strings and plurals |
| Firefox-style, rich grammar | Fluent (`@fluent/bundle`, `fluent-rs`) | Asymmetric localization: translators add variants without code changes |
| Java / Kotlin JVM | ICU4J + ResourceBundle | `.properties` read as UTF-8 since Java 9 |
| Android | `strings.xml` + `<plurals>`, `android.icu` | Pseudo-locales `en-XA` and `ar-XB` built in |
| iOS / macOS | String Catalogs (`.xcstrings`) + `FormatStyle` | Plural and device variants in one file |
| Flutter | `intl` + ARB | ICU syntax in ARB |
| Rust | ICU4X 2.x, Fluent | Go: `golang.org/x/text` |

## 4. Formatting data

- Always format via the platform with an explicit locale: `Intl.NumberFormat`,
  `Intl.DateTimeFormat`, `Intl.RelativeTimeFormat`, `Intl.ListFormat`, `Intl.PluralRules`,
  `Intl.DisplayNames`, `Intl.DurationFormat`; ICU elsewhere. No hand-written patterns like `MM/dd/yyyy`.
- fr-FR groups digits with U+202F (narrow no-break space); de-CH with an apostrophe (code point varies by CLDR version); en-IN with lakh
  grouping. **Tests must not hard-code formatted output** across ICU versions: assert with
  `formatToParts`, or normalize spaces, or pin the ICU version.
- Parsing localized input is harder than formatting: accept the user's locale format in forms,
  store canonical values (numbers as numbers, ISO 8601 dates).

## 5. Time

- Store instants as **UTC** (`timestamptz`, `Instant`). For **future local events** (meetings,
  opening hours, alarms) store local date-time + **IANA zone** (`Europe/Paris`), because offset
  rules change; convert at use time.
- Never store fixed offsets as zones; never compute "+1 day" as +24 h across DST. Use Temporal,
  `java.time`, Python `zoneinfo`; keep tzdata updated (OS, JVM, ICU, `tzdata` packages).
- Calendars and week data are locale data: `th-TH` formats Buddhist-era years by default; week
  start and weekend come from CLDR (`Intl.Locale` week info; check browser support).
- Test DST gaps and overlaps, half-hour and 45-minute offsets (`Asia/Kolkata`, `Asia/Kathmandu`),
  and dates near the year boundary for ISO week numbers.

## 6. Money

- Amounts as integer minor units or decimal, never float. Minor units come from **ISO 4217**
  (JPY 0, EUR 2, KWD and BHD 3); do not assume 2.
- Currency is data on the amount, not derived from locale. Format with
  `Intl.NumberFormat(locale, {style: 'currency', currency})`; `currencyDisplay: 'narrowSymbol'`
  only when the currency is unambiguous in context.

## 7. Layout, RTL and fonts

- Budget **text expansion**: +30-40% for long text from English, +100-200% for short labels
  (2-10 characters); German and Finnish compounds break narrow columns. No fixed-width buttons,
  no text in images, allow wrapping before truncation.
- **RTL** (ar, he, fa, ur): set `dir` on `<html>` from the locale; use CSS logical properties
  (`margin-inline-start`, `inset-inline-end`, `text-align: start`); mirror directional icons
  only; wrap user-supplied or interpolated text in `<bdi>` or `dir="auto"`, or FSI/PDI
  (U+2068/U+2069) in plain strings, so phone numbers and Latin names do not scramble.
- **Fonts**: verify glyph coverage per locale (Noto families as fallback); set `lang` so CJK
  Han characters get Japanese vs Chinese glyph shapes; Thai, Lao, Khmer, Burmese and CJK need
  dictionary line breaking (`Intl.Segmenter` granularity `word`, CSS `line-break`, `word-break`);
  `hyphens: auto` needs `lang`.

## 8. Workflow and tooling

1. Externalize strings (lint rules: `eslint-plugin-formatjs`, i18next and Lingui extractors,
   `xgettext`); fail CI on new hard-coded UI strings.
2. **Pseudo-localize** in dev and CI (accents, brackets, +40% padding, an RTL pseudo-locale) to
   catch concatenation, truncation and missing externalization before any translator sees it.
3. Continuous localization: CI extracts source strings → pushes to the TMS → translators work
   with screenshots and glossary → TMS opens a PR with translations. Weblate (GPL-3.0,
   self-hostable, git-native), Pontoon (BSD), Tolgee (open-core, in-context editing), Crowdin,
   Lokalise, Phrase (paid).
4. Validate translations in CI: placeholder parity, ICU and PO syntax (`msgfmt --check`),
   length limits, missing keys; decide whether a missing translation ships with fallback or blocks.
5. Machine or LLM pre-translation is fine for drafts; protect placeholders and tags, and route
   to human review per `translation-localization`.

## Test matrix

Run UI and unit tests in at least: `en` (source), pseudo-locale, `de` (length), `fr` (NNBSP,
`one` covers 0), `ar` or `he` (RTL, plurals), `ja` or `zh` (CJK, no spaces), `tr` (casing),
`pl` or `ru` (plurals), `th` (calendar, segmentation), plus time zones `UTC`, `America/New_York`,
`Asia/Kolkata`, `Pacific/Auckland`.

## Traps

| Trap | Symptom | Fix |
|---|---|---|
| Mojibake (Ã©) | UTF-8 bytes read as Latin-1 | Declare and enforce UTF-8 at every boundary |
| `toLowerCase()` on identifiers under `tr` locale | Login or key lookup fails | Locale-independent casing |
| Plurals with `count === 1` | Wrong in fr (0), ru, ar, pl | Plural rules from CLDR |
| Date math in local time | Off by an hour at DST | Instants in UTC, zone-aware library |
| Snapshot tests of formatted numbers | Break on Node or ICU upgrade | `formatToParts` or normalized compare |
| Reused string across screens | Ungrammatical in gendered languages | One key per context |
| Truncating at N code units | Broken emoji, split accents | Grapheme-aware truncation |
| `Accept-Language` overrides user choice | Language flips per device | Persist explicit preference |

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

- UTF-8 and NFC are enforced at every input and storage boundary; DB charset and collation are
  checked.
- No user-visible string is hard-coded or concatenated; plurals and selects use CLDR rules;
  every ambiguous string has translator context.
- Dates, numbers, currencies, lists and sorting go through Intl/ICU with an explicit locale;
  times stored as UTC or local + IANA zone as appropriate.
- The pseudo-locale and an RTL locale render without truncation, overlap or scrambled bidi text.
- CI extracts strings, validates placeholders and syntax, and the locale and time-zone test
  matrix passes.
