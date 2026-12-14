# Cold Outreach and Networking: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [CNIL: prospection commerciale par courrier électronique, SMS, automate](https://www.cnil.fr/fr/la-prospection-commerciale-par-courrier-electronique-sms-mms-et-automate-dappel) — B2B legitimate interest vs B2C consent, opt-out, generic addresses.
- [CNIL: sanction KASPR (aspiration de données LinkedIn)](https://www.cnil.fr/fr/aspiration-de-donnees-sanction-de-240-000-euros-lencontre-de-la-societe-kaspr) — why scraped contact data is unlawful.
- [CNIL: pixels de suivi dans les courriels](https://www.cnil.fr/fr/recommandation-pixel-suivi-courriels) — consent for open tracking (April 2026 recommendation).
- [CNIL: prospection commerciale par téléphone](https://www.cnil.fr/fr/prospection-commerciale-par-telephone-hors-automate-dappel-quelles-sont-les-regles) — consumer opt-in since 11 Aug 2026 (loi 2025-594, art. L223-1 Code de la consommation).
- [GDPR (EUR-Lex)](https://eur-lex.europa.eu/eli/reg/2016/679/oj) — art. 6(1)(f) legitimate interest, art. 14 information when data not collected from the person, art. 21 objection.
- [Google email sender guidelines](https://support.google.com/a/answer/81126) — authentication, one-click unsubscribe, spam-rate threshold.
- [Yahoo sender best practices](https://senders.yahooinc.com/best-practices/) — same bulk-sender requirements.
- [RFC 8058](https://www.rfc-editor.org/rfc/rfc8058) — one-click List-Unsubscribe.
- [LinkedIn User Agreement](https://www.linkedin.com/legal/user-agreement) — bans scraping and automation tools.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Find company officers and legal identity (France) | [Annuaire des entreprises](https://annuaire-entreprises.data.gouv.fr/) | Free, official |
| Track contacts, follow-ups, opt-outs | [Twenty](https://twenty.com/) | AGPL-3.0 CRM; self-host or cloud |
| Track contacts (alternative) | [EspoCRM](https://www.espocrm.com/) | AGPL-3.0; self-host |
| Test spam score of a message | [mail-tester](https://www.mail-tester.com/) | Free tier; checks SPF/DKIM/DMARC and content |
| Monitor domain reputation at Gmail | [Google Postmaster Tools](https://postmaster.google.com/) | Free; spam rate and reputation |
| Marketing automation (opt-in lists only) | [Mautic](https://www.mautic.org/) | GPL-3.0; not for cold sequences to unconsented consumers |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

No outreach-specific MCP server worth recommending as of Nov 2026; for CRM servers see `go-to-market-sales`, for mailbox servers see `email-tools-automation`. Never let an agent send outreach without human review of each message.

## Learning (books, courses, guides)
- *The Mom Test* (Rob Fitzpatrick) — asking strangers useful questions without pitching.
- *Never Eat Alone* (Keith Ferrazzi) — relationship-first networking (dated in places; keep the give-first principle).
- [Y Combinator Library](https://www.ycombinator.com/library) — founder guides on fundraising emails and warm intros.
- [Lenny's Newsletter](https://www.lennysnewsletter.com/) — B2B outbound and growth case studies (partly paid).

## Quick references
- [LinkedIn Help: invitation limits](https://www.linkedin.com/help/billing/answer/a550555) — current invitation and note limits.
- [Signal Spam](https://www.signal-spam.fr/) — French spam-reporting platform; how recipients flag you.

## Communities / where experts answer
- [Hacker News](https://news.ycombinator.com/) — founder threads on outbound and intros.
- Alumni associations and professional networks (French: réseaux d'anciens, CCI clubs) — the best source of warm introductions.
