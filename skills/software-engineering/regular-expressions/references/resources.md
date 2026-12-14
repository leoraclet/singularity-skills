# Regular Expressions: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [Python `re`](https://docs.python.org/3/library/re.html) and [Regex HOWTO](https://docs.python.org/3/howto/regex.html) — syntax, flags, `fullmatch`, verbose mode.
- [MDN Regular expressions](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Regular_expressions) — JS syntax, flags `u`/`v`/`d`/`y`, modifiers.
- [PCRE2 pattern syntax](https://www.pcre.org/current/doc/html/pcre2pattern.html) — reference for PHP, `grep -P`, `rg -P`.
- [RE2 syntax](https://github.com/google/re2/wiki/Syntax) — what Go, RE2 bindings and linear-time engines support.
- [.NET regular expressions](https://learn.microsoft.com/en-us/dotnet/standard/base-types/regular-expressions) — options, timeouts, NonBacktracking, source generator.
- [POSIX regular expressions (Open Group)](https://pubs.opengroup.org/onlinepubs/9799919799/basedefs/V1_chap09.html) — BRE/ERE for portable scripts.
- [Unicode TR18](https://www.unicode.org/reports/tr18/) — Unicode regex support levels.
- [OWASP ReDoS](https://owasp.org/www-community/attacks/Regular_expression_Denial_of_Service_-_ReDoS) — attack and mitigations.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Build and debug with explanation, per flavor | [regex101](https://regex101.com/) | Free web app; PCRE2, Python, JS, Go, Java, .NET, Rust; step debugger. Don't paste secrets |
| Visualize a pattern as a diagram | [Regexper](https://regexper.com/) | MIT; railroad diagrams (JS flavor) |
| Fast code search | [ripgrep](https://github.com/BurntSushi/ripgrep) | MIT/Unlicense; linear-time default, `-P` for PCRE2 |
| Linear-time engine for untrusted patterns | [RE2](https://github.com/google/re2) / Rust [regex](https://docs.rs/regex/) | BSD-3-Clause / MIT-Apache-2.0 |
| Python extras (Unicode props, timeouts, fuzzy) | [regex](https://pypi.org/project/regex/) | Apache-2.0; drop-in superset of `re` |
| ReDoS checker | [recheck](https://makenowjust-labs.github.io/recheck/) | MIT; CLI, JS lib, ESLint plugin |
| JS regex lint | [eslint-plugin-regexp](https://github.com/ota-meshi/eslint-plugin-regexp) | MIT; catches ReDoS and redundant constructs |
| Search and replace across files with preview | [fastmod](https://github.com/facebookincubator/fastmod) / [sd](https://github.com/chmln/sd) | Apache-2.0 / MIT; saner than sed escaping |
| Structural (syntax-aware) rewrites | [ast-grep](https://ast-grep.github.io/) / [Comby](https://comby.dev/) | MIT / Apache-2.0; for code, beats regex |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

No mature MCP server as of Nov 2026 for regex testing; test in a REPL, `rg`, or a unit test via shell.

## Learning (books, courses, guides)
- *Mastering Regular Expressions*, 3rd ed. (Jeffrey Friedl) — engines, backtracking, optimization.
- [regular-expressions.info](https://www.regular-expressions.info/) — flavor-by-flavor tutorial and comparison.
- [RegexOne](https://regexone.com/) — interactive beginner lessons.
- [Russ Cox, Regular Expression Matching Can Be Simple And Fast](https://swtch.com/~rsc/regexp/regexp1.html) — why backtracking blows up and how RE2 avoids it.

## Quick references and cheat sheets
- [regular-expressions.info reference tables](https://www.regular-expressions.info/refflavors.html) — feature support per flavor.
- [MDN cheatsheet](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Regular_expressions/Cheatsheet) — JS syntax at a glance.

## Communities / where experts answer
- [Stack Overflow `regex` tag](https://stackoverflow.com/questions/tagged/regex) — state the flavor and samples.
- [r/regex](https://www.reddit.com/r/regex/) — pattern help and reviews.
