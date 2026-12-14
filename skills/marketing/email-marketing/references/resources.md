# Email Marketing: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [CNIL: prospection commerciale par courrier électronique](https://www.cnil.fr/fr/la-prospection-commerciale-par-courrier-electronique-sms-mms-et-automate-dappel) — B2C opt-in, soft opt-in, B2B, mandatory mentions (CPCE L34-5).
- [CNIL: recommandation pixels de suivi (14 April 2026)](https://www.cnil.fr/fr/recommandation-pixel-suivi-courriels), [full text PDF](https://www.cnil.fr/sites/default/files/2026-04/recommandation-pixels_de_suivi.pdf) and [FAQ (July 2026)](https://www.cnil.fr/fr/faq-recommandation-pixels-courriers-electroniques) — FAQ: deliverability exemption = last-open date only; soft opt-in and abandoned-cart emails not exempt; tracking links assessed under the same principles; PDF: inactivity = refusal, withdrawal link in each footer.
- [CNIL: la gestion commerciale](https://cnil.fr/fr/la-gestion-commerciale) — référentiel (2022) with retention periods for customers and prospects.
- [Google: email sender guidelines](https://support.google.com/a/answer/81126) and [Postmaster Tools](https://postmaster.google.com/) — bulk rules, spam rate.
- [Yahoo Sender Hub best practices](https://senders.yahooinc.com/best-practices/) — bulk-sender requirements.
- [Apple: Mail Privacy Protection](https://support.apple.com/guide/iphone/use-mail-privacy-protection-iphf084865c7/ios) — why opens are inflated.
- [DGCCRF (economie.gouv.fr)](https://www.economie.gouv.fr/dgccrf) — subscriptions, cancellation online, misleading practices.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Newsletter, self-host | [listmonk](https://listmonk.app/) | AGPL-3.0; Go binary + PostgreSQL; bring SMTP |
| Marketing automation, self-host | [Mautic](https://mautic.org/) | GPL-3.0; scoring, campaigns, forms |
| Newsletter + transactional (FR) | [Brevo](https://www.brevo.com/) | French; free tier with daily cap; EU hosting |
| Newsletter | [Mailchimp](https://mailchimp.com/) | (paid beyond small free tier); US company |
| E-commerce flows | [Klaviyo](https://www.klaviyo.com/) | (paid); Shopify/WooCommerce integrations |
| Creator newsletter / paid subs | [Ghost](https://ghost.org/) | MIT; self-host or Ghost(Pro) (paid) |
| Email client support | [Can I email](https://www.caniemail.com/), [Good Email Code](https://www.goodemailcode.com/) | Free; HTML/CSS support per client, accessible markup |
| Rendering previews | [Litmus](https://www.litmus.com/), [Email on Acid](https://www.emailonacid.com/) | (paid) |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Campaigns, contacts, stats | [Brevo MCP](https://developers.brevo.com/docs/mcp-protocol) | Official (Brevo); API key; restrict to read scopes unless sending is the task |

No official listmonk or Mautic MCP server verified as of Dec 2026; listmonk has a documented REST API.

## Learning (books, courses, guides)
- [Good Email Code](https://www.goodemailcode.com/) — accessible, robust HTML email.
- [Google Postmaster Tools](https://postmaster.google.com/) — learn reputation signals on your own domain.
- *Everybody Writes* (Ann Handley) — newsletter writing.

## Quick references
- B2C: opt-in; customers: soft opt-in for similar products; B2B: job-related + opt-out.
- Open pixels: consent (CNIL 2026); deliverability-only pixels on requested emails exempt.
- Spam complaints < 0.1%, never 0.3%; unsubscribe one click, honoured within 2 days at most.
- Prospects: delete or reconfirm 3 years after collection or last contact from them.

## Communities / where experts answer
- [r/emailmarketing](https://www.reddit.com/r/emailmarketing/) — practitioner questions.
- [Litmus blog and community](https://www.litmus.com/) — rendering and design.
