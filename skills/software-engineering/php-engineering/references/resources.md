# PHP Engineering: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [PHP manual](https://www.php.net/manual/en/) — language, extensions, and per-version migration guides.
- [Supported versions](https://www.php.net/supported-versions.php) — active and security support dates per branch.
- [PHP 8.6 release page](https://www.php.net/releases/8.6/en.php) / [8.5](https://www.php.net/releases/8.5/en.php) — headline features and deprecations.
- [PHP-FIG PSRs](https://www.php-fig.org/psr/) — PSR-4 autoloading, PER Coding Style, PSR-3/7/11/14/17/18/20 interfaces.
- [Composer docs](https://getcomposer.org/doc/) — schema, version constraints, `audit`, platform config.
- [OWASP PHP Configuration Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/PHP_Configuration_Cheat_Sheet.html) — production php.ini hardening.
- [PHP RFCs](https://wiki.php.net/rfc) — what is coming and why.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Dependencies, autoload | [Composer](https://getcomposer.org/) | MIT; `composer audit` checks advisories |
| Static analysis | [PHPStan](https://phpstan.org/) | MIT; levels 0-10, baselines; Larastan / phpstan-symfony extensions |
| Static analysis + taint | [Psalm](https://psalm.dev/) | MIT; taint analysis finds injection paths |
| Format / style | [PHP-CS-Fixer](https://github.com/PHP-CS-Fixer/PHP-CS-Fixer) | MIT; `@PER-CS` rule set; Laravel Pint wraps it |
| Automated upgrades/refactors | [Rector](https://getrector.com/) | MIT; version upgrade sets, dead-code removal |
| Unit tests | [PHPUnit](https://phpunit.de/) | BSD-3-Clause |
| Tests, expressive syntax | [Pest](https://pestphp.com/) | MIT; built on PHPUnit, arch and browser testing plugins |
| Mutation testing | [Infection](https://infection.github.io/) | BSD-3-Clause |
| Debug / profile | [Xdebug](https://xdebug.org/) / [SPX](https://github.com/NoiseByNorthwest/php-spx) | Xdebug license / GPL-3.0; Blackfire (paid) for production profiling |
| App server, worker mode | [FrankenPHP](https://frankenphp.dev/) / [RoadRunner](https://roadrunner.dev/) | MIT; long-running workers, HTTP/3 (FrankenPHP) |
| PHP version manager / installer | [php.new](https://php.new/) / [Docker official php images](https://hub.docker.com/_/php) | One-line installs; containers for reproducible CI |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Version-specific library docs | [Context7](https://github.com/upstash/context7) | Official (Upstash), MIT; check the version it returns |
| Laravel app introspection (routes, schema, logs, docs) | [Laravel Boost](https://github.com/laravel/boost) | Official (Laravel), MIT; dev only, never on production |
| Symbol navigation, references, renames | [Serena](https://github.com/oraios/serena) | Community (Oraios), GPL-3.0-or-later; LSP-backed (Intelephense/phpactor) |

No mature MCP server as of Nov 2026 for PHPStan, Composer or PHPUnit; run them via shell.

## Learning (books, courses, guides)
- [PHP The Right Way](https://phptherightway.com/) — community best-practice overview.
- [Laracasts](https://laracasts.com/) — Laravel, PHP and testing screencasts (some paid).
- [SymfonyCasts](https://symfonycasts.com/) — Symfony courses (some paid).
- [stitcher.io blog](https://stitcher.io/) — clear write-ups of each new PHP version.

## Quick references and cheat sheets
- [PHP type comparison tables](https://www.php.net/manual/en/types.comparisons.php) — loose vs strict comparison results.
- [PHPStan rule levels](https://phpstan.org/user-guide/rule-levels) — what each level adds.

## Communities / where experts answer
- [PHP Foundation](https://thephp.foundation/) — funding and news for PHP core.
- [r/PHP](https://www.reddit.com/r/PHP/) — ecosystem news and discussion.
- [Stack Overflow `php` tag](https://stackoverflow.com/questions/tagged/php) — specific questions.
