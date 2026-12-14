# WordPress CMS: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [WordPress releases](https://wordpress.org/download/releases/) — current version and maintained branches.
- [Developer Resources](https://developer.wordpress.org/) — Block Editor, Themes, Plugins, REST API, WP-CLI handbooks.
- [Hosting handbook: server compatibility](https://make.wordpress.org/hosting/handbook/compatibility/) — PHP and database versions per release.
- [Hardening WordPress](https://developer.wordpress.org/advanced-administration/security/hardening/) — official security guide.
- [Plugin security handbook](https://developer.wordpress.org/apis/security/) — sanitizing, escaping, nonces, capabilities.
- [WordPress Coding Standards](https://developer.wordpress.org/coding-standards/) — PHP, JS, CSS, accessibility rules.
- [CNIL cookies et traceurs](https://www.cnil.fr/fr/cookies-et-autres-traceurs) — French consent rules and exempt audience measurement.
- [Make WordPress Core](https://make.wordpress.org/core/) — field guides and dev notes per release.
- [Notes feature in WordPress 6.9](https://make.wordpress.org/core/2025/11/15/notes-feature-in-wordpress-6-9/) — block-level editor review comments.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Command-line admin | [WP-CLI](https://wp-cli.org/) | MIT; updates, search-replace, checksums |
| Local dev env | [wp-env](https://developer.wordpress.org/block-editor/reference-guides/packages/packages-env/) / [DDEV](https://ddev.com/) | GPL-2.0 / Apache-2.0; Docker-based |
| In-browser WordPress for demos/tests | [WordPress Playground](https://wordpress.org/playground/) | GPL-2.0; blueprints for reproducible setups |
| Block scaffolding | [@wordpress/create-block](https://developer.wordpress.org/block-editor/reference-guides/packages/packages-create-block/) | GPL-2.0 |
| Debug performance | [Query Monitor](https://wordpress.org/plugins/query-monitor/) | GPL-2.0; queries, hooks, HTTP calls |
| Coding standards | [WordPress Coding Standards for PHPCS](https://github.com/WordPress/WordPress-Coding-Standards) | MIT |
| Vulnerability scan | [WPScan](https://wpscan.com/) | Free API tier; plugin/theme vuln database |
| Plugin vulnerability intel / virtual patching | [Patchstack](https://patchstack.com/database/) / [Wordfence Intelligence](https://www.wordfence.com/threat-intel/) | Free database; paid protection tiers |
| Composer-based installs | [Bedrock](https://roots.io/bedrock/) | MIT; 12-factor layout, WPackagist plugins |
| Speed audit | [PageSpeed Insights](https://pagespeed.web.dev/) | Free; field Core Web Vitals |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Expose a site's Abilities to AI agents | [WordPress MCP Adapter](https://github.com/WordPress/mcp-adapter) | Official (WordPress), GPL-2.0-or-later; grants site actions, use an application password with least privilege |

Prefer WP-CLI over SSH for admin tasks; never connect an agent to production with Administrator rights.

## Learning (books, courses, guides)
- [Learn WordPress](https://learn.wordpress.org/) — official free courses for users and developers.
- [WordPress Developer Blog](https://developer.wordpress.org/news/) — block themes, Interactivity API, monthly what's new.
- [Full Site Editing guide](https://fullsiteediting.com/) — block themes and theme.json in depth.

## Quick references and cheat sheets
- [WP-CLI commands](https://developer.wordpress.org/cli/commands/) — every command and flag.
- [theme.json reference](https://developer.wordpress.org/block-editor/reference-guides/theme-json-reference/) — settings and styles schema.

## Communities / where experts answer
- [WordPress support forums](https://wordpress.org/support/forums/) — per-plugin and core support.
- [WordPress Stack Exchange](https://wordpress.stackexchange.com/) — development questions.
- [WordPress Francophone (WPFR)](https://wpfr.net/) — French community and forums.
