---
name: php-engineering
description: Modern, production-grade PHP practice — supported versions (8.4, 8.5, 8.6), Composer and autoloading, PSR standards, declare(strict_types=1), static analysis with PHPStan or Psalm, PHP-CS-Fixer, PHPUnit and Pest, Laravel vs Symfony choice, security traps (SQL injection, XSS, unserialize, file upload, type juggling), OPcache and JIT, and FrankenPHP or RoadRunner worker mode. Use when writing, reviewing, upgrading, or setting up a PHP project or library, choosing a PHP framework or runtime, hardening PHP code, or debugging a PHP-specific gotcha. Mots-clés FR — développement PHP, programmation PHP, projet PHP, Composer, Laravel, Symfony, tests PHPUnit, analyse statique PHPStan, montée de version PHP, faille PHP, injection SQL, site en PHP, hébergement PHP
license: MIT
---

# PHP Engineering

Follow the repo's existing framework and tools first; for new code use the defaults below.

## Versions (check php.net/supported-versions.php)

Each minor gets 2 years of active support + 2 of security fixes. Nov 2026: 8.4 (active to
end 2026), 8.5, 8.6 (released 19 Nov 2026); 8.3 security-only; 8.2 EOL 31 Dec 2026. Target the
newest version your framework and host support; never deploy a new project on a security-only
branch. Set `"require": {"php": "^8.4"}` and `config.platform.php` in `composer.json` so the
lock file resolves for production's version, not the laptop's.

Recent features worth using:
- 8.4: property hooks, asymmetric visibility (`public private(set)`), `new Foo()->bar()` without
  parentheses, `array_find()`/`array_any()`, `#[\Deprecated]`, lazy objects.
- 8.5: pipe `|>`, `clone($obj, ['prop' => v])` for readonly withers, `#[\NoDiscard]`,
  `array_first()`/`array_last()`, built-in `Uri\Rfc3986\Uri` / `Uri\WhatWg\Url` (use these, not
  `parse_url()`, which is not standards-compliant), backtick operator deprecated.
- 8.6: partial function application (`f(?, 2)`), `clamp()`, `Time\Duration`, readonly property
  defaults, `Io\Poll`; `return` in `finally` deprecated; sessions default to strict mode,
  HttpOnly, SameSite=Lax. Upgrade: read the `migration8x` guide, run Rector, then the test suite.

## Project setup

```bash
composer init ; composer require --dev phpunit/phpunit phpstan/phpstan friendsofphp/php-cs-fixer
composer install --no-dev --classmap-authoritative --no-interaction   # production
composer audit                                                        # known CVEs (also in CI)
```

- PSR-4 autoload (`"App\\": "src/"`); commit `composer.lock` for apps, not for libraries.
- Every file starts with `declare(strict_types=1);` (it is per-file and affects calls made *from*
  that file). Type every parameter, return and property; `final` classes by default;
  `readonly` value objects; enums instead of class constants for closed sets.
- Standards: PSR-12/PER Coding Style (formatting), PSR-3 logger, PSR-7/17/18 HTTP messages and
  clients, PSR-11 container, PSR-14 events, PSR-20 clock. Depend on PSR interfaces in libraries.
- Static analysis is the type checker PHP lacks: PHPStan at the highest level you can reach
  (new code: `level: max` or 10; legacy: generate a baseline and ratchet), or Psalm (taint
  analysis for security). Larastan for Laravel; phpstan-symfony for Symfony.
- Format with PHP-CS-Fixer (`@PER-CS` + `@PHP84Migration` rule sets) or Laravel Pint; automate
  upgrades and refactors with Rector.

## Framework choice

| Situation | Pick |
|---|---|
| Product/startup, small team, fast CRUD, queues, auth, admin all bundled | Laravel (yearly major, ~18 months bug + 2 years security, no LTS) |
| Long-lived enterprise app, explicit DI, reusable components, LTS needed | Symfony (LTS every 2 years: 7.4 LTS now, 8.4 LTS Nov 2027) |
| API only | Symfony + API Platform, or Laravel; Slim/Mezzio for micro-services |
| Content site, editors, marketing | A CMS: `wordpress-cms`, Drupal, or a static site |

Don't mix: use the framework's ORM (Eloquent vs Doctrine), validation, and DI conventions.

## Security traps

| Trap | Fix |
|---|---|
| SQL built by string concatenation | PDO prepared statements (`$pdo->prepare('... WHERE id = ?')`), set `PDO::ATTR_EMULATE_PREPARES => false`; whitelist identifiers (column/order names) |
| Echoing user data | `htmlspecialchars($s, ENT_QUOTES \| ENT_SUBSTITUTE, 'UTF-8')` or an auto-escaping template engine (Twig, Blade `{{ }}`; `{!! !!}` is raw) |
| `unserialize()` on user input (object injection, gadget chains) | `json_decode(..., flags: JSON_THROW_ON_ERROR)`; if unavoidable, `['allowed_classes' => false]` |
| Loose comparison `==`, `in_array` without strict, `"0e123" == "0e456"` true | `===`, `in_array($x, $list, true)`, `hash_equals()` for secrets |
| Passwords with `md5`/`sha1` | `password_hash()` (bcrypt/Argon2id) + `password_verify()` + `password_needs_rehash()` |
| File upload trusting client name/MIME | Check size, detect type with `finfo`, generate a random name, store outside the web root, never in an executable directory |
| `include $_GET['page']`, `extract($_POST)` | Whitelist map of allowed values; never include user-chosen paths |
| `exec`/`shell_exec` with input | Avoid; else `escapeshellarg()` per argument, or Symfony Process with an argv array |
| SSRF via `file_get_contents($url)` | Validate scheme/host with the URI extension, allowlist hosts, block internal IPs |
| CSRF on forms | Framework CSRF tokens; `SameSite=Lax` cookies are defense in depth only |
| `rand()`/`uniqid()` for tokens | `random_bytes()` / `random_int()` |
| Errors shown in production | `display_errors=0`, `log_errors=1`, `expose_php=0` |

Deep review method: `secure-code-review`; testing a live app: `web-app-security-testing`.

## Performance and runtime

- OPcache on in production (`opcache.enable=1`, `opcache.validate_timestamps=0` with a cache
  reset on deploy, enough `memory_consumption` and `max_accelerated_files`). Preloading
  (`opcache.preload`) helps frameworks a little.
- JIT (`opcache.jit=tracing`, `opcache.jit_buffer_size=64M`) speeds CPU-bound code (math, image,
  parsers), barely helps typical I/O-bound web requests. Benchmark before enabling.
- Classic model: nginx/Caddy + PHP-FPM (`pm=dynamic`, size `pm.max_children` from RAM / per-worker
  RSS). Worker mode (FrankenPHP, RoadRunner, Swoole; Laravel Octane wraps them) boots the app
  once and keeps it in memory: 2-5x throughput, but static/global state and singletons leak
  between requests. Reset services per request, watch memory, restart workers after N requests.
- FrankenPHP (Caddy-based, now hosted under the PHP GitHub org) also gives HTTPS, HTTP/3, early
  hints, and single-binary apps. Profile with Xdebug profiler, SPX, Blackfire (paid), or Tideways.

## Testing

PHPUnit 12/13 (attributes `#[Test]`, `#[DataProvider]`, no annotations) or Pest (expressive,
built on PHPUnit, popular with Laravel). Mutation testing with Infection. Run tests and
PHPStan in CI against each supported PHP version in a matrix; `composer validate --strict`.

## Common gotchas

- Arrays are ordered hash maps; numeric-string keys become ints (`["1" => x]` key is `int 1`).
- `empty("0")` is true; `strpos()` returns `0` for a match at start (use `str_contains()`,
  `str_starts_with()`).
- Floats for money: use integer cents or `brick/money`; bcmath for arbitrary precision.
- `DateTime` is mutable: use `DateTimeImmutable` and store UTC.
- Multibyte strings: `mb_*` functions; `strlen()` counts bytes. Regex on UTF-8 needs `/u`
  (see `regular-expressions`).
- References in `foreach ($a as &$v)` leave `$v` bound after the loop: `unset($v)`.

Libraries and frameworks by domain (web, CLI, data, queues, payments, PDF, images, ...): [references/ecosystem.md](references/ecosystem.md).

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

`composer validate`, `composer audit`, PHP-CS-Fixer (dry-run), PHPStan at the agreed level, and
the test suite all pass in CI on the supported PHP versions; production runs a supported PHP
branch with OPcache enabled and errors logged, not displayed.
