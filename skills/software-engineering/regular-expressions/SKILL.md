---
name: regular-expressions
description: Writing, reading, testing and securing regular expressions across flavors — PCRE2, Python re, JavaScript, Go RE2, POSIX BRE/ERE (grep, sed, awk), .NET, Java — anchors, character classes, greedy, lazy and possessive quantifiers, groups and named groups, lookarounds, Unicode properties, flags, verbose commented patterns, ReDoS and catastrophic backtracking, ripgrep and sed usage, and when not to use a regex (HTML, JSON, CSV, email, dates). Use when writing or debugging a regex, porting one between languages or tools, reviewing a pattern for ReDoS, searching or rewriting text from the shell, or deciding whether a parser fits better. Also when a pattern hangs or is slow on long input, or to match order numbers, IDs, or dates in logs. Mots-clés FR — expression régulière, regex, expression rationnelle, motif, rechercher remplacer, grep, sed, ripgrep, valider un format, capture de groupe, lookahead, regex lente, écrire un motif, extraire des numéros, chercher dans des logs, regex qui bloque
license: MIT
---

# Regular Expressions

Know the flavor before writing a single character: the same pattern means different things in
`grep`, `sed`, JavaScript and Python. Build incrementally against real samples, including
inputs that must NOT match.

## First decide: regex or something else?

| Input | Use instead |
|---|---|
| HTML/XML | A parser: BeautifulSoup/lxml, DOMParser, `xmllint --xpath`, `htmlq`/`pup` |
| JSON / YAML / TOML | `jq`, `yq`, the language's parser |
| CSV (quotes, embedded commas, newlines) | `csv` module, `mlr`, `xsv`/`qsv`, DuckDB |
| Email address | Check for one `@` and a dot in the domain, then send a confirmation email; HTML `type="email"` |
| URLs | URL parser (`urllib.parse`, `new URL()`, PHP `Uri\` classes) |
| Dates, IPs, numbers with ranges | Parse and range-check (`datetime`, `ipaddress`, `int()`); a regex only pre-filters shape |
| Fixed substring | `str.contains`/`in`/`startswith`, `grep -F`, `rg -F` (faster, no escaping) |
| Nested/balanced structures, a language | A real parser (PEG, tree-sitter, ANTLR) |

Regex is right for: tokenizing flat text, log lines, format pre-checks, search and replace,
extracting fields from semi-structured lines.

## Flavor differences that bite

| Feature | PCRE2 (PHP, grep -P, rg -P) | Python `re` | JavaScript | Go / RE2 / ripgrep default | POSIX ERE (grep -E, sed -E, awk) | .NET / Java |
|---|---|---|---|---|---|---|
| Lookahead / lookbehind | yes / yes (bounded) | yes / fixed-width | yes / yes (any length) | no / no | no | yes / yes (.NET any length) |
| Backreferences `\1` | yes | yes | yes | no | POSIX: BRE only; GNU `grep -E`/`sed -E` accept them as an extension | yes |
| Named group | `(?<n>...)` | `(?P<n>...)` only | `(?<n>...)` | `(?P<n>...)`, `(?<n>...)` | no | `(?<n>...)` |
| Possessive `*+`, atomic `(?>...)` | yes | yes (3.11+) | no | not needed (linear time) | no | atomic yes; possessive Java only |
| `\d` matches | ASCII (Unicode with `(*UCP)`) | Unicode digits for str | ASCII | ASCII | use `[0-9]` / `[[:digit:]]` | .NET Unicode, Java ASCII |
| Unicode property `\p{L}` | yes (with `u`) | no (use `regex` module) | yes with `u`/`v` flag | yes | no | yes |
| Inline flags `(?i)` | yes | yes (start or scoped `(?i:...)`) | scoped `(?i:...)` (ES2025) | yes | no | yes |

Before relying on a row, confirm on the exact runtime version (regex101 flavor selector, or a
one-line test). Escaping layers: the shell, the string literal, then the regex. Use raw
strings (`r"\d+"` in Python), single quotes in shell, regex literals `/.../` in JS. Escape
user input before embedding: `re.escape()`, `preg_quote($s, '/')`, `RegExp.escape()` (ES2025;
check runtime support), `regexp.QuoteMeta()`.

## Core syntax reminders

- Anchors: `^`/`$` are line or string depending on multiline flag; use `\A` and `\z` for
  whole-string validation (Python `$` and PHP `$` also match before a final newline: use `\z` in Python 3.14+
  (`\Z` before) or `\z` in PCRE, or `re.fullmatch()`).
- Classes: `[^...]` matches newlines; `.` does not unless dotall (`s`). Inside `[]`, put `-`
  first or last, `]` first.
- Quantifiers: greedy `*`, lazy `*?`, possessive `*+` (no backtrack). Prefer a negated class
  over lazy dot: `"[^"]*"` beats `".*?"` (faster, can't run past the closing quote).
- Groups: `(?:...)` when you don't need the capture; named groups for anything read later.
- Lookarounds: assertions, consume nothing; `(?=.*\d)` password-style checks are fine on short
  input, slow on long input.
- Unicode: use the `u` flag (JS, PCRE) for code points; `\p{L}` for letters in any script
  instead of `[a-zA-Z]` (fails on "é"); normalize input (NFC) before matching accented text;
  `\b` is ASCII-based in several flavors.
- Flags: `i` case, `m` multiline anchors, `s` dotall, `x` verbose, `g` global (JS; stateful
  `lastIndex` with `.test()` on a reused regex is a classic bug), `u`/`v` Unicode (JS).

## Workflow: building a regex

1. Collect 5-10 real positive samples and 5 negatives (near misses, empty, very long).
2. Write the smallest pattern matching one sample; add pieces one at a time in regex101
   (pick the flavor) or `rg`/a REPL, watching the match/step count.
3. Anchor it if validating; make each part as specific as possible (`[0-9]{4}` not `.+`).
4. Switch to verbose mode once it exceeds ~40 characters and comment each piece.
5. Freeze samples as unit tests (parametrized), including the negatives and one long
   adversarial string with a time limit.

```python
DATE_LINE = re.compile(r"""
    \A (?P<date> \d{4}-\d{2}-\d{2} )   # ISO date, range-checked later
    \s+ (?P<level> INFO|WARN|ERROR )  # severity
    \s+ (?P<msg> .* ) \Z
""", re.VERBOSE)
```

PCRE/PHP `x` flag and .NET `RegexOptions.IgnorePatternWhitespace` work the same; in JS build
long patterns from commented pieces with `new RegExp(parts.join(""))`.

## ReDoS and catastrophic backtracking

Backtracking engines (PCRE, Python, JS, Java, .NET, Ruby, Perl) can take exponential time on
patterns with nested or overlapping quantifiers: `(a+)+$`, `(\w+\s?)*$`, `(.*,)*`, `(a|a)*`,
`(\d+|\d+\.)*`. One crafted string blocks a thread (a denial of service).

- Never let users supply patterns to a backtracking engine; if you must, use RE2 (`re2`
  bindings, Go, Rust `regex`, ripgrep) which runs in linear time, or .NET
  `RegexOptions.NonBacktracking`.
- Remove ambiguity: each character should be matchable by only one path. Use possessive
  quantifiers or atomic groups, negated classes, and explicit separators.
- Set timeouts: .NET `matchTimeout`, Java via an interruptible `CharSequence`, PHP
  `pcre.backtrack_limit` (check `preg_last_error()`: `preg_match` returns `false` on limit,
  which reads as "no match"), Python run in a worker with a timeout or use the `regex` module's
  `timeout`.
- Cap input length before matching. Lint: `recheck`, `regexploit`, `eslint-plugin-regexp`,
  CodeQL/Semgrep ReDoS rules (see `secure-code-review`).

## Shell usage (see `shell-scripting`)

```bash
rg -n 'TODO\(\w+\)' src/            # ripgrep: Rust regex (RE2-like), .gitignore aware
rg -P '(?<=id=)\d+' -o file          # -P switches to PCRE2 for lookarounds/backrefs
grep -E '^[0-9]{3}-' f ; grep -P ... # ERE vs PCRE (GNU grep only; macOS grep has no -P)
sed -E 's/([a-z]+)@old\.com/\1@new.com/g' f   # ERE; GNU: sed -i, BSD/macOS: sed -i ''
rg -l 'oldName' | xargs sed -i -E 's/\boldName\b/newName/g'   # preview with rg first
perl -pe 's/(?<=\$)\d+/X/g' f        # when you need full PCRE in a pipeline
```

POSIX tools: `\b`, `\d`, `\w` are GNU extensions; portable scripts use `[[:digit:]]`,
`[[:alpha:]]`, `[[:space:]]`. In BRE (`grep`, `sed` without `-E`) `+ ? | ( ) { }` need a
backslash.

## Traps

| Trap | Fix |
|---|---|
| Validation without anchors matches substrings (`\d{5}` accepts "abc123456") | `\A...\z` or `fullmatch` |
| `.` and `\d` counting bytes in a UTF-8 byte string | Decode to text first; `u` flag in PCRE/JS |
| Greedy `.*` eating past the intended delimiter | Negated class `[^,]*` or lazy `.*?` |
| Unescaped `.` in domains/IPs (`example.com` matches `exampleXcom`) | `example\.com`, or escape helper |
| `[A-z]` (includes `[\]^_` and backtick) | `[A-Za-z]` or `\p{L}` |
| Reused JS `/g` regex with `.test()` alternating true/false | Drop `g` for tests, or reset `lastIndex` |
| Replacement string specials (`$1`, `\1`, `$&`, `\g<1>`) differ per language | Check the replace syntax; escape literal `$` |
| Catastrophic pattern passes tests on short input | Add a long adversarial test with a time limit |

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

The pattern is anchored where it validates, documented (verbose mode or a comment) when
non-trivial, covered by positive, negative and long-adversarial tests on the exact flavor in
use, contains no ambiguous nested quantifiers on untrusted input, and was not used where a
parser fits.
