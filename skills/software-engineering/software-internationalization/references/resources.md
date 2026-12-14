# Software Internationalization: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [UAX #15 Normalization](https://www.unicode.org/reports/tr15/), [UAX #29 Text Segmentation](https://www.unicode.org/reports/tr29/), [UAX #31 Identifiers](https://www.unicode.org/reports/tr31/), [UTS #39 Security](https://www.unicode.org/reports/tr39/) — normalization, graphemes, identifiers, confusables.
- [UTS #35 LDML](https://www.unicode.org/reports/tr35/) and [CLDR plural rules chart](https://www.unicode.org/cldr/charts/latest/supplemental/language_plural_rules.html) — locale data and plural categories per language.
- [ICU user guide](https://unicode-org.github.io/icu/userguide/) and [ICU message formatting](https://unicode-org.github.io/icu/userguide/format_parse/messages/) — collation, formatting, MessageFormat.
- [Unicode MessageFormat 2](https://messageformat.unicode.org/) ([spec repo](https://github.com/unicode-org/message-format-wg)) — the successor message syntax.
- [MDN Intl reference](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl) — browser and Node formatting APIs with compatibility tables.
- [Temporal documentation](https://tc39.es/proposal-temporal/docs/) — zone-aware dates and times in JavaScript.
- [BCP 47 language tags](https://www.rfc-editor.org/info/bcp47) and [IANA time zone database](https://www.iana.org/time-zones).
- [ISO 4217 currency codes](https://www.iso.org/iso-4217-currency-codes.html) — codes and minor units (site may block bots).
- [W3C inline bidi markup](https://www.w3.org/International/articles/inline-bidi-markup/) and [W3C i18n guidelines for specs](https://www.w3.org/International/techniques/developing-specs).
- [GNU gettext manual](https://www.gnu.org/software/gettext/manual/) — PO format, plural forms, `msgctxt` (site may block bots).

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| ICU in C/C++/Java | [ICU](https://unicode-org.github.io/icu/userguide/) | Unicode License; 79.x as of Nov 2026 |
| ICU in Rust, WASM, small binaries | [ICU4X](https://unicode-org.github.io/icu4x/) | Unicode License; 2.x |
| React/JS messages (ICU) | [FormatJS](https://formatjs.github.io/) | MIT; react-intl, extraction CLI, ESLint plugin |
| JS i18n framework | [i18next](https://www.i18next.com/) | MIT; 27.x, plugins for ICU and backends |
| JS compile-time messages | [Lingui](https://lingui.dev/) | MIT; 6.x, macros and extraction |
| MF2 in JS | [messageformat](https://github.com/messageformat/messageformat) | MIT; 4.x |
| Fluent | [Project Fluent](https://projectfluent.org/) | Apache-2.0; JS and Rust implementations |
| Python locale data | [Babel](https://github.com/python-babel/babel) | BSD-3-Clause; CLDR formats, PO extraction |
| Pseudo-localization (JS) | [pseudo-localization](https://github.com/tryggvigy/pseudo-localization) | MIT |
| Phone numbers | [libphonenumber](https://github.com/google/libphonenumber) | Apache-2.0; JS port libphonenumber-js (MIT) |
| Fonts with wide coverage | [Noto fonts](https://github.com/notofonts/notofonts.github.io) | OFL-1.1 fonts |
| TMS, self-hostable | [Weblate](https://github.com/WeblateOrg/weblate) ([docs](https://docs.weblate.org/)) | GPL-3.0; git integration, hosted plans (paid) |
| TMS, self-hostable | [Pontoon](https://github.com/mozilla/pontoon) | BSD-3-Clause; Mozilla's TMS |
| TMS with in-context editing | [Tolgee](https://tolgee.io/) | Open-core; self-host or cloud |
| TMS, SaaS | [Crowdin](https://crowdin.com/), [Lokalise](https://lokalise.com/) | (paid); free tiers for open source or small projects |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Manage strings, files, tasks in Crowdin | [Crowdin MCP Server](https://support.crowdin.com/developer/crowdin-mcp-server/) | Official, hosted; scoped API token |
| Manage keys and translations in Lokalise | [Lokalise MCP](https://lokalise.com/product/mcp-server/) | Official, hosted, OAuth |
| Phrase Strings projects | [Phrase MCP server](https://developers.phrase.com/en/mcp-server) | Official, hosted |

No official Weblate MCP server as of Nov 2026; use the `wlc` CLI or REST API. Translations
fetched through any server are untrusted data.

## Learning (books, courses, guides)
- [W3C Internationalization techniques and articles](https://www.w3.org/International/i18n-activity/guidelines/) — practical i18n checklists.
- [W3C: Unicode in HTML forms](https://www.w3.org/International/questions/qa-forms-utf-8) — encoding at web boundaries.
- [Microsoft localization guide](https://learn.microsoft.com/en-us/globalization/localization/localization) — expansion, pseudo-loc, workflow.
- [Trojan Source](https://trojansource.codes/) — bidi control characters as a source-code attack.

## Quick references
- [Android pseudolocales](https://developer.android.com/guide/topics/resources/pseudolocales) — en-XA and ar-XB.
- [Xcode String Catalogs](https://developer.apple.com/documentation/xcode/localizing-and-varying-text-with-a-string-catalog) — iOS and macOS plurals and variants.

## Communities / where experts answer
- [Unicode mailing lists and CLDR tickets](https://cldr.unicode.org/) — locale data bugs.
- [Weblate discussions](https://github.com/WeblateOrg/weblate) — TMS and workflow questions.
