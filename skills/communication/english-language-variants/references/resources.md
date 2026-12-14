# English Language Variants: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [GOV.UK A to Z style guide](https://guidance.publishing.service.gov.uk/writing-to-gov-uk-standards/style-guides/a-to-z-style-guide/) — UK public-sector spelling, dates, abbreviations, sentence case.
- [Australian Government Style Manual](https://www.stylemanual.gov.au/) — AU spelling, single quotes, dates, plain language (site may block some networks).
- [Canada.ca Content Style Guide](https://design.canada.ca/style-guide/index.html) — mandatory for federal web content; Writing Tips Plus (Language Portal of Canada) for Canadian spelling.
- [European Commission DGT English Style Guide](https://commission.europa.eu/system/files/2023-11/styleguide_english_dgt_en.pdf) — en-GB for EU texts, with country compendium.
- [ASD-STE100 Simplified Technical English](https://www.asd-ste100.org/) — controlled English for technical documentation (free on request).
- [Plain Language guidelines (digital.gov)](https://digital.gov/guides/plain-language) — US federal plain-language rules.
- [BCP 47 / RFC 5646](https://www.rfc-editor.org/rfc/rfc5646) and [IANA subtag registry](https://www.iana.org/assignments/language-subtag-registry/language-subtag-registry) — locale tags such as en-GB-oxendict.
- [Unicode CLDR](https://cldr.unicode.org/) — date, number and currency formats per English locale.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Grammar and variant spelling | [LanguageTool](https://languagetool.org/) | LGPL-2.1 core, self-hostable; en-US, en-GB, en-CA, en-AU, en-NZ, en-ZA |
| Style linting in CI | [Vale](https://vale.sh/) | MIT; write a substitution rule per variant |
| Base style package | [errata-ai/Microsoft](https://github.com/errata-ai/Microsoft) | MIT; US-based, override for en-GB |
| Code spellcheck dictionaries | [cspell-dicts](https://github.com/streetsidesoftware/cspell-dicts) | GPL-3.0 dictionaries; en-US, en-GB, en-CA, en-AU |
| Locale formats in code | [Babel (Python)](https://babel.pocoo.org/) | BSD-3; CLDR-backed |
| US dictionary | [Merriam-Webster](https://www.merriam-webster.com/) | Free online; US authority |
| UK/US dictionary | [Cambridge Dictionary](https://dictionary.cambridge.org/) | Free; shows UK and US forms |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

None needed; run LanguageTool or Vale from the shell.

## Learning (books, courses, guides)
- *The Chicago Manual of Style*, 18th ed. (paid) — [chicagomanualofstyle.org](https://www.chicagomanualofstyle.org/), US book publishing.
- *AP Stylebook* (paid) — [apstylebook.com](https://www.apstylebook.com/), US news and PR.
- *New Hart's Rules* (Oxford, paid) — UK and Oxford-spelling house style.
- [Oxford English Dictionary](https://www.oed.com/) (paid) — historical and variant usage.
- [Plain English Campaign guides](https://www.plainenglish.co.uk/) — UK plain English.

## Quick references
- [vocabulary.md](vocabulary.md) — spelling pairs, vocabulary, business and legal terms, same word different meaning.

## Communities / where experts answer
- [English Language and Usage Stack Exchange](https://english.stackexchange.com/) — variant and usage questions.
