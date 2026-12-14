---
name: wordpress-cms
description: Building, running and securing WordPress sites — whether WordPress is the right choice vs a static site, Ghost or a SaaS builder, hosting choices, block editor and full-site editing with block themes, child themes, plugin selection and minimalism, security hardening (updates, 2FA, WAF, backups), performance (caching, images, CDN), WP-CLI, staging and deployment, custom blocks and plugin development basics, WooCommerce pointers, and GDPR cookie consent per CNIL rules. Use when creating, auditing, migrating, speeding up, cleaning a hacked, or maintaining a WordPress site, writing a WordPress plugin, theme or block, or choosing a CMS. Mots-clés FR — site WordPress, créer un site WordPress, thème WordPress, extension WordPress, plugin WordPress, site piraté, sécuriser WordPress, site lent, hébergement WordPress, WooCommerce, bandeau cookies, CMS, Gutenberg
license: MIT
---

# WordPress CMS

## Is WordPress the right choice?

| Situation | Pick |
|---|---|
| Non-technical editors, blog + pages, plugins for forms/SEO/members, budget hosting | WordPress (self-hosted, wordpress.org) |
| Brochure site, rarely edited, developer maintains it | Static site (Astro, Hugo, Eleventy) on a static host: no server to patch |
| Newsletter/membership publication | Ghost (managed or self-hosted) |
| Small shop with no developer | Shopify or a hosted WooCommerce plan; self-hosted WooCommerce needs maintenance |
| Owner wants zero maintenance and accepts lock-in | SaaS builder (Squarespace, Wix, Webflow) or WordPress.com |
| Custom app with content as a side feature | The app framework + a headless CMS, not WordPress plugins |

WordPress costs maintenance every month (updates, backups, monitoring). Budget it or pick a
static/managed option.

## Versions and hosting

- Nov 2026: WordPress 7.1.x (only the latest branch is fully maintained; check
  wordpress.org/download/releases). Minimum PHP 7.4; run a security-supported PHP (7.1 is tested
  with 8.2-8.5 per the hosting handbook; prefer 8.4+), MySQL 8.4 LTS+ (8.0 is end of life) or
  MariaDB 10.11+, HTTPS. Turn on auto-updates for minor core
  releases (default) and for well-maintained plugins.
- Hosting: managed WordPress host (updates, backups, caching, staging included; best for most
  clients), shared hosting (cheap, slower, check PHP version and backups), or a VPS (control,
  you own security; see `system-hardening`). EU data: pick EU data centers (`gdpr-compliance`).

## Building the site

- Block themes + full-site editing (Site Editor): templates, template parts, patterns and
  global styles via `theme.json`. Start from a recent default theme (Twenty Twenty-Five or later) or a lean block theme; avoid
  page builders (Elementor, Divi) for new sites unless the client already depends on them
  (heavier pages, lock-in, shortcode residue).
- Customize via a child theme (or a block theme's style variations), never edit a third-party
  theme or core: updates overwrite it. Site-specific PHP goes in a small custom plugin or
  `mu-plugins/`, not `functions.php` of a theme you may change.
- Synced patterns for reusable blocks; Notes (6.9+) for block-level editor review comments.

## Plugin minimalism

Every plugin is attack surface and page weight. Before installing, check: last updated under
~6 months, tested with current WordPress, active installs, support-forum responsiveness,
security history (WPScan/Patchstack/Wordfence vulnerability databases), and whether core or
the theme already does it. Prefer one well-known plugin per job:

| Job | Typical pick |
|---|---|
| Forms | Gravity Forms (paid), Fluent Forms, Contact Form 7 |
| SEO | Yoast SEO or Rank Math, or The SEO Framework (lighter); see `seo-optimization` |
| Cache | Host cache first; else WP Super Cache, LiteSpeed Cache (LiteSpeed servers), WP Rocket (paid) |
| Backups | Host backups + UpdraftPlus or BlogVault, stored off-site |
| Security | Host WAF/Cloudflare + Wordfence or Patchstack (virtual patching); 2FA plugin |
| Images | Converter for WebP/AVIF (core generates AVIF if the server supports it) |

Remove (not just deactivate) unused plugins and themes. Nulled (pirated) premium plugins
are the top malware source: never.

## Security hardening checklist

- [ ] Core, plugins, themes updated; PHP on a supported branch
- [ ] Unique admin usernames, strong passwords, 2FA or passkeys for all admins/editors;
      least privilege (Editors don't need Administrator)
- [ ] Login rate limiting / WAF (host, Cloudflare, Wordfence); XML-RPC disabled if unused
- [ ] `DISALLOW_FILE_EDIT` true in `wp-config.php`; correct file permissions (files 644,
      dirs 755, `wp-config.php` 600/640); PHP execution blocked in `wp-content/uploads`
- [ ] Salts set, `WP_DEBUG` false in production, debug.log not public
- [ ] Daily off-site backups (files + database), restore tested on staging (see
      `backup-disaster-recovery`)
- [ ] Uptime and file-change monitoring; HTTPS with HSTS
- [ ] Hacked site: take offline/maintenance, restore clean backup or reinstall core/plugins
      from official sources, reset all passwords and salts, scan uploads for PHP files,
      check admin users and cron, then find the entry point (usually an outdated plugin).
      See `incident-response`.

## Performance

Targets: Core Web Vitals good (LCP under 2.5 s, INP under 200 ms, CLS under 0.1) on mobile.
1. Page cache (host or plugin) and an object cache (Redis) for logged-in/dynamic sites.
2. Images: correct size, WebP/AVIF, lazy loading (core default), explicit width/height.
3. CDN for static assets (Cloudflare, Bunny); HTTP/2 or HTTP/3.
4. Fewer plugins and lighter theme; audit with Query Monitor (slow queries, hooks) and
   PageSpeed Insights. Clean autoloaded options (`wp option list --autoload=on`) and
   transients.
5. Replace WP-Cron page-load triggering with a real cron (`DISABLE_WP_CRON` + system cron
   calling `wp cron event run --due-now`).

## WP-CLI and deployment

```bash
wp core update && wp plugin update --all && wp theme update --all
wp db export backup.sql ; wp search-replace 'https://old.example' 'https://new.example' --dry-run
wp user list --role=administrator ; wp plugin list --status=inactive
wp core verify-checksums ; wp plugin verify-checksums --all   # detect tampered files
```

- Staging: host one-click staging, or a local copy (wp-env, DDEV, LocalWP). Push code
  (theme/plugins) via Git and CI; push database only one way with care (production content
  changes after the copy). Use `search-replace` (serialization-safe), never raw SQL replace.
- Composer-managed installs (Bedrock, WPackagist) for agencies and teams.

## Custom development basics

- Plugin: header comment, prefix everything (or namespace), hooks (`add_action`/`add_filter`),
  no direct access (`defined('ABSPATH') || exit;`). Follow the WordPress Coding Standards
  (PHPCS `WordPress` ruleset) and `php-engineering`.
- Security in code: capability checks (`current_user_can()`), nonces on forms and AJAX
  (`wp_verify_nonce`, `check_ajax_referer`), sanitize input (`sanitize_text_field`,
  `absint`), escape late on output (`esc_html`, `esc_attr`, `esc_url`, `wp_kses_post`),
  `$wpdb->prepare()` for SQL. REST routes always need a `permission_callback`.
- Blocks: `npx @wordpress/create-block my-block`, `block.json` metadata, dynamic blocks
  render in PHP via `render.php`; Interactivity API for front-end behavior.
- Local env: `@wordpress/env` (Docker) or Playground (WordPress in the browser for demos/tests).

## WooCommerce pointer

Shop strategy and platform choice: `e-commerce-store`. WooCommerce = WordPress plus payments, stock, taxes, emails: needs stronger hosting, object
cache, HPOS (custom order tables) enabled, PCI scope kept minimal by using hosted payment
fields (Stripe, Mollie, PayPal). France: invoices and VAT rules (`accounting-tax-france`),
legal pages (CGV, mentions légales, retractation) (`contracts-france`).

## GDPR and cookies (France, CNIL)

Information, not legal advice; consult a professional for your case.
- Non-essential cookies/trackers (analytics with personal data, ads, embeds like YouTube)
  need prior consent; refusing must be as easy as accepting (a "Tout refuser" button at the
  same level); no cookie wall by default; consent re-asked periodically (CNIL recommends
  6 months) and cookie lifetime bounded (13 months max; verify current on cnil.fr).
- Audience measurement can be exempt from consent if configured per CNIL conditions (e.g.
  Matomo in exempt mode); Google Analytics needs consent.
- Use a consent plugin that blocks scripts before consent (Complianz, CookieYes, Axeptio,
  tarteaucitron.js); test by loading the site in a fresh browser and checking network calls.
- Mentions légales and privacy policy pages, form data minimization and retention, and a
  record of processing: see `gdpr-compliance`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

The site runs a maintained WordPress and supported PHP, only needed and maintained plugins
are installed, admins use 2FA, off-site backups exist and a restore was tested, mobile Core
Web Vitals pass, consent blocks trackers before the user accepts, and updates have an owner.
