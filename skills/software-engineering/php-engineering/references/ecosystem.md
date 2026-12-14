# PHP Engineering: ecosystem

Libraries and frameworks by domain. Core tooling (Composer, PHPStan/Psalm, PHP-CS-Fixer,
Rector, PHPUnit/Pest, Xdebug, FrankenPHP/RoadRunner) is in [resources.md](resources.md), not
repeated here. Follow the framework's first-party package first; check Packagist for downloads,
recent releases and open security advisories before adding a dependency.

## Contents
- [Web frameworks and APIs](#web-frameworks-and-apis)
- [CMS and e-commerce](#cms-and-e-commerce)
- [Databases and ORM](#databases-and-orm)
- [HTTP clients and integrations](#http-clients-and-integrations)
- [Queues, async, and real-time](#queues-async-and-real-time)
- [CLI](#cli)
- [Templates and frontend](#templates-and-frontend)
- [Documents, images, and spreadsheets](#documents-images-and-spreadsheets)
- [Security and auth](#security-and-auth)
- [Money, dates, and data types](#money-dates-and-data-types)
- [Observability](#observability)
- [Testing (beyond PHPUnit)](#testing-beyond-phpunit)

## Web frameworks and APIs

| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Full-stack product app | [Laravel](https://github.com/laravel/framework) | | MIT; Eloquent, queues, auth starter kits, huge ecosystem; yearly majors |
| Enterprise / long-lived app | [Symfony](https://github.com/symfony/symfony) | | MIT; LTS releases, decoupled components used by Laravel and Drupal |
| REST/GraphQL API with OpenAPI | [API Platform](https://github.com/api-platform/core) | Laravel + Scramble (OpenAPI) | MIT; Symfony or Laravel based |
| Micro-framework | [Slim](https://github.com/slimphp/Slim) | Mezzio (Laminas) | MIT / BSD-3-Clause; PSR-7/15 middleware |
| Admin back office | [Filament](https://github.com/filamentphp/filament) (Laravel) | EasyAdmin (Symfony), Laravel Nova (paid) | MIT |

API design rules: `api-design`.

## CMS and e-commerce

| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Marketing/blog site | [WordPress](https://wordpress.org/) | Statamic (Laravel, flat-file) | GPL-2.0+; see `wordpress-cms` |
| Structured content, complex permissions | [Drupal](https://www.drupal.org/) | Craft CMS (paid tiers) | GPL-2.0+; Symfony-based |
| Shop | [WooCommerce](https://woocommerce.com/) (small) | Sylius (Symfony), Shopware, PrestaShop (strong in France) | GPL / MIT / MIT / OSL-3.0 |

## Databases and ORM

| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Plain SQL | PDO (built-in) | [Doctrine DBAL](https://github.com/doctrine/dbal) | Prepared statements always |
| Data-mapper ORM | [Doctrine ORM](https://github.com/doctrine/orm) | Cycle ORM | MIT; Symfony default, unit of work |
| Active-record ORM | Eloquent (Laravel) | | MIT; watch N+1 (`with()`, `Model::preventLazyLoading()`) |
| Migrations | Framework migrations | [Phinx](https://github.com/cakephp/phinx), Doctrine Migrations | MIT |
| Redis | [phpredis](https://github.com/phpredis/phpredis) (extension) | Predis (pure PHP) | PHP license / MIT |

Schema and query design: `databases-sql`.

## HTTP clients and integrations

| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| HTTP client | [Guzzle](https://github.com/guzzle/guzzle) | Symfony HttpClient, Laravel `Http` facade | MIT; PSR-18 compatible; set timeouts |
| SDK-style API wrappers | [Saloon](https://github.com/saloonphp/saloon) | | MIT; testable connectors and mocks |
| Payments | [stripe-php](https://github.com/stripe/stripe-php) | Mollie, Laravel Cashier | MIT; verify webhook signatures |
| Email | [Symfony Mailer](https://github.com/symfony/mailer) | PHPMailer | MIT / LGPL-2.1; Laravel Mail uses Symfony Mailer |

## Queues, async, and real-time

| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Background jobs | Laravel Queues + [Horizon](https://github.com/laravel/horizon) | [Symfony Messenger](https://github.com/symfony/messenger) | MIT; Redis/SQS/DB transports |
| Event-loop async I/O | [AMPHP](https://github.com/amphp/amp) | ReactPHP, Swoole/OpenSwoole (extension) | MIT; fibers-based (8.1+); 8.6 `Io\Poll` underneath |
| WebSockets | [Laravel Reverb](https://github.com/laravel/reverb) | Mercure (SSE, in FrankenPHP), Ratchet | MIT |
| Scheduling | Framework scheduler + one cron entry | Symfony Scheduler | Avoid many raw cron lines |

Concurrency concepts: `concurrency-programming`.

## CLI

| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| CLI apps | [Symfony Console](https://github.com/symfony/console) | Laravel Zero, Artisan commands | MIT |
| Interactive prompts | [Laravel Prompts](https://github.com/laravel/prompts) | Symfony QuestionHelper | MIT; works outside Laravel |
| Ship as a single file | [Box](https://github.com/box-project/box) (PHAR) | FrankenPHP static binary | MIT |

## Templates and frontend

| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Server templates | [Twig](https://github.com/twigphp/Twig) / Blade | Latte | BSD-3-Clause / MIT; auto-escaping on by default |
| Reactive UI without a SPA | [Livewire](https://github.com/livewire/livewire) | Symfony UX Live Components, htmx | MIT |
| SPA with server routing | [Inertia.js](https://github.com/inertiajs/inertia-laravel) | | MIT; React/Vue/Svelte pages, no separate API |

Frontend practice: `frontend-engineering`.

## Documents, images, and spreadsheets

| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Excel/CSV | [PhpSpreadsheet](https://github.com/PHPOffice/PhpSpreadsheet) | OpenSpout (streaming, low memory), league/csv | MIT |
| PDF from HTML | Headless Chrome via [Browsershot](https://github.com/spatie/browsershot) | Dompdf, mPDF | MIT; Dompdf/mPDF have limited CSS |
| Images | [Intervention Image](https://github.com/Intervention/image) | Imagick / GD directly | MIT; keep ImageMagick patched, restrict its policy.xml |
| Word documents | [PHPWord](https://github.com/PHPOffice/PHPWord) | | LGPL-3.0 |

## Security and auth

| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Auth scaffolding | Laravel starter kits / Fortify | Symfony Security | MIT |
| OAuth2 server | [league/oauth2-server](https://github.com/thephpleague/oauth2-server) | Laravel Passport | MIT |
| JWT | [lcobucci/jwt](https://github.com/lcobucci/jwt) | firebase/php-jwt | BSD-3-Clause; pin algorithms |
| Crypto | Sodium (built-in `sodium_*`) | defuse/php-encryption | Never roll your own; see `crypto-review` |
| HTML sanitizing (rich text) | [symfony/html-sanitizer](https://github.com/symfony/html-sanitizer) | HTML Purifier | MIT / LGPL-2.1 |

Design: `authentication-authorization`.

## Money, dates, and data types

| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Money | [brick/money](https://github.com/brick/money) | moneyphp/money | MIT; integer minor units |
| Dates | `DateTimeImmutable` + [Carbon](https://github.com/briannesbitt/Carbon) | PSR-20 clock for tests | MIT |
| Validation / DTOs | Framework validator | [Valinor](https://github.com/CuyZ/Valinor), spatie/laravel-data | MIT; map untrusted arrays to typed objects |
| UUID/ULID | [ramsey/uuid](https://github.com/ramsey/uuid) | symfony/uid | MIT; UUIDv7 for sortable keys |

## Observability

| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Logging | [Monolog](https://github.com/Seldaek/monolog) | | MIT; PSR-3, JSON formatter for log pipelines |
| Tracing/metrics | [OpenTelemetry PHP](https://github.com/open-telemetry/opentelemetry-php) | Sentry SDK, Tideways (paid) | Apache-2.0; auto-instrumentation extension |
| Dev debug bar | Laravel Telescope / Symfony Profiler | Laravel Debugbar | Dev only |

Setup: `observability-incident-response`.

## Testing (beyond PHPUnit)

| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Browser/E2E | Pest browser plugin / [Symfony Panther](https://github.com/symfony/panther) | Laravel Dusk, Playwright (JS) | MIT |
| Mocks | PHPUnit mocks | [Mockery](https://github.com/mockery/mockery) | BSD-3-Clause |
| Fake data | [FakerPHP](https://github.com/FakerPHP/Faker) | Factories (Laravel, Foundry for Symfony) | MIT |
| Architecture rules | Pest arch / [deptrac](https://github.com/deptrac/deptrac) | PHPat | MIT |
