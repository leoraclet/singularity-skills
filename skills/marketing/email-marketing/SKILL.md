---
name: email-marketing
description: Email marketing and newsletters that stay legal in France — newsletter strategy, list building with valid consent (CNIL rules for B2C opt-in, B2B legitimate interest with opt-out, double opt-in), welcome, abandoned-cart and win-back automation flows, segmentation, deliverability basics, tracking pixels under the CNIL 2026 recommendation, metrics after Apple Mail Privacy Protection, A/B tests, platforms (Brevo, Mailchimp, Klaviyo, listmonk, Mautic), unsubscribe, retention and sponsorship. Use when starting or growing a newsletter, choosing an emailing tool, writing a signup form or consent checkbox, building automated email sequences, open rates look wrong or fall, emails go to spam, cleaning an inactive list, or selling sponsorship in a newsletter. Mots-clés FR — emailing, newsletter, lettre d'information, campagne email, liste de diffusion, opt-in, double opt-in, désinscription, séquence automatisée, scénario email, taux d'ouverture, délivrabilité, pixel de suivi, Brevo, segmentation
license: MIT
---

# Email Marketing

Order of work: lawful list → welcome flow → regular send with one job per email → automations
on behaviour → prune inactives. A small engaged list beats a large cold one: engagement drives
inbox placement, and cold addresses drive spam complaints.

Related: SPF/DKIM/DMARC, bulk-sender rules (Gmail, Yahoo, Outlook) and spam fixes
`email-tools-automation`; writing individual emails `email-writing`; outbound prospecting
`cold-outreach-networking`; consent proof, records and rights `gdpr-compliance`; channel mix
`digital-marketing`; statistics for tests `data-analysis-statistics`; lifecycle metrics
`marketing-analytics`.

## 1. Consent and list building (France; information, not legal advice)

| Recipient | Rule (CPCE L34-5, CNIL) |
|---|---|
| Consumer (B2C), new | Prior opt-in: unticked box or explicit "Je m'abonne" action, specific to marketing; not bundled in the terms |
| Existing customer (soft opt-in) | Allowed without consent for **similar products of the same company** if they could object at collection and in each email; an account without a purchase does not qualify |
| Professional (B2B) | Legitimate interest if the message relates to their job; informed at collection; opt-out in each email. Generic addresses (contact@) are outside these rules |
| Partner or bought list | Only if recipients consented to that named sender or category; get proof per contact; default answer is no |

- **Double opt-in**: not legally required, but recommended: it proves consent, blocks typos,
  spam traps and bots. Keep the proof (timestamp, IP, form URL, wording shown, confirmation).
- Every email: sender identity, a working unsubscribe link (one click, no login), and a postal
  or contact identity. Honour unsubscribes immediately; bulk-sender rules expect ≤ 2 days.
- Forms: say what they will receive and how often; link the privacy notice; separate boxes for
  newsletter and partner offers; no pre-ticked boxes; a lead magnet in exchange for an email
  must still state the marketing use.
- **Retention**: prospects' data kept up to 3 years after collection or last contact from the
  prospect (CNIL référentiel gestion commerciale); then delete or reconfirm. An email open is
  not a contact (CNIL FAQ on pixels, 2026). Customers: duration of the relationship + 3 years
  for marketing. Unsubscribed addresses go to a minimal suppression list so the opt-out is
  honoured (CNIL référentiel: 3 years after the objection).

## 2. Tracking pixels (CNIL recommendation, 14 April 2026)

- Pixels measuring **open rates, profiling or individual engagement** need **consent**
  (article 82 loi Informatique et Libertés), in B2C and B2B alike.
- Exempt: pixels limited to **deliverability** measurement of emails the recipient asked for
  (transactional, order and security emails, or emails they consented to), keeping only the
  last-open date. Not exempt: soft opt-in emails and abandoned-cart reminders (CNIL FAQ).
- Addresses collected before 14 April 2026: senders had until ~14 July 2026 to inform
  recipients and offer an easy objection; those who did not object after proper information
  can be kept under unchanged conditions. Missed it → collect consent or disable such pixels.
- No answer to the consent request = refusal; record it and do not re-ask for ~6 months.
- Withdrawal as easy as giving consent (CNIL recommends a link in each email footer, or a
  preference centre); stop using that pixel ID.
- Practical setup: add a "mesure d'ouverture" consent at signup (can be combined with a
  personalised newsletter subscription when the purposes are closely linked); turn off open
  tracking for non-consenting segments in the ESP; rely on **clicks, replies, conversions**.
  Per-person tracking links are not pixels, but the CNIL FAQ says they also read the terminal
  (article 82 logic applies): only strictly necessary ones (e.g. unsubscribe) are exempt, so
  assess per-recipient click tracking case by case; aggregate click counts are safest.

## 3. Metrics (what still works)

- **Opens are unreliable** since Apple Mail Privacy Protection (iOS 15, Sept 2021): Apple Mail
  pre-fetches images, inflating opens; plus consent gaps in France. Never use opens for A/B
  winners, re-engagement triggers or sponsor reports without saying so.
- Primary: click rate (unique clicks / delivered), click-to-conversion, revenue or leads per
  email, reply rate, unsubscribe rate (alarm > ~0.5% per send), spam complaint rate (keep
  < 0.1%, never 0.3%: Google Postmaster Tools), bounce rate (hard bounces removed at once).
- List health: growth net of unsubscribes, share of subscribers who clicked in the last 90-180
  days, time to first click for new subscribers.

## 4. Newsletter strategy

1. One reader, one promise ("every Tuesday, 3 tools for French freelancers"), one cadence
   you can sustain for a year. Weekly or bi-weekly suits most; consistency beats frequency.
2. Each issue has one main call to action; the subject line states the value; preheader
   completes it. Plain-ish design, mobile-first, alt text, readable without images, dark-mode
   checked, text version included.
3. Growth: signup on every page and post, lead magnet matched to the promise, referral
   programme, cross-promotion with similar newsletters, social snippets. Never buy lists.
4. Archive public issues on your site for SEO when relevant (`seo-optimization`).

## 5. Automation flows (build in this order)

| Flow | Trigger | Content | Exit |
|---|---|---|---|
| Welcome | Signup confirmed | 2-4 emails over 1-2 weeks: deliver promise, best content, set expectations, one ask | Purchase or end |
| Onboarding (SaaS) | Account created | One activation step per email, tied to the product's aha moment (`conversion-optimization`) | Activated |
| Abandoned cart / browse | Cart with email, no order in ~1-4 h | Reminder, objection handling, no discount by default | Order placed |
| Post-purchase | Order shipped / delivered | Usage tips, review request, cross-sell after delay | — |
| Win-back / sunset | No click in 90-180 days | 1-2 re-engagement emails, then suppress | Click or removed |

Abandoned-cart emails are commercial prospecting, not service or transactional emails (CNIL
pixel FAQ): send only with prior opt-in or valid soft opt-in, and their pixels need consent.

## 6. Segmentation

Start with 3 segments: new (< 30 days), engaged (clicked in 90 days), customers vs
non-customers. Add by interest (clicks on topics, preference centre), lifecycle stage, and
value (RFM: recency, frequency, monetary) when the list exceeds a few thousand. Send less to
unengaged segments; send to them last and stop after the sunset flow.

## 7. A/B tests

- Test what moves clicks and revenue: offer, call to action, content angle, send time. Subject
  line tests decided on opens are invalid; decide on clicks or conversions.
- Each arm needs enough clicks: with a 2-3% click rate, detecting a 20% relative lift needs
  tens of thousands of recipients per arm. Smaller lists: test across several sends, or don't
  test and follow best practice. Power and significance: `data-analysis-statistics`.

## 8. Platforms

| Tool | Fit | Notes |
|---|---|---|
| [Brevo](https://www.brevo.com/) | French company, EU hosting, newsletter + transactional + SMS | Free tier with daily send cap; paid by volume (verify current) |
| [listmonk](https://listmonk.app/) | Self-hosted newsletter, technical teams | AGPL-3.0; bring your own SMTP (Amazon SES, Brevo SMTP); you own deliverability |
| [Mautic](https://mautic.org/) | Self-hosted marketing automation, B2B scoring | GPL-3.0; heavier to run |
| Mailchimp (paid) | Simple newsletters, wide integrations | US company (DPF transfers); pricing by contacts |
| Klaviyo (paid) | E-commerce flows on Shopify/WooCommerce data | Strong segmentation; pricing by profiles |
| Substack, beehiiv, Ghost | Creator newsletters with paid subscriptions | Ghost is MIT and self-hostable |

Choose on: data location and DPA (`gdpr-compliance`), per-recipient pixel toggles, export of
the full list with consent fields, dedicated domain authentication, and price at 3× today's list.

## 9. Monetisation

- Sponsorship: price per send by CPM on delivered or a flat fee; report clicks, not opens.
  Sponsored content must be identifiable as advertising (LCEN article 20): label "Sponsorisé"
  or "Publicité". Influencer law rules apply to creators promoting products (`digital-marketing`).
- Paid subscriptions: consumer subscription rules apply (clear price, withdrawal right, online
  cancellation in "3 clicks" under Code de la consommation L215-1-1).
- Affiliate links: disclose the commercial relationship.
- Never sell or rent the list; sharing with partners needs separate consent naming them.

## Traps

| Trap | Fix |
|---|---|
| Imported old contacts "because they were customers once" | Soft opt-in only for similar products and recent relationship; otherwise reconfirm |
| Winner chosen on open rate | Decide on clicks or conversions |
| Re-engagement triggered by "no open" | Use no click; opens are inflated by MPP and missing without consent |
| Open tracking on for everyone | Consent-gated per recipient since the 2026 CNIL recommendation |
| Sending from the main domain without DMARC | Subdomain + SPF/DKIM/DMARC per `email-tools-automation` |
| Unsubscribe needs login or takes days | One click, immediate |
| Mailing everyone every week forever | Sunset flow and suppression |

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

- Every subscriber has a recorded basis (opt-in proof, soft opt-in or B2B) and source.
- Signup form: unticked boxes, clear purpose and cadence, privacy link, double opt-in on.
- Open tracking is consent-gated or off; reports lead with clicks and conversions.
- Welcome flow live; sunset flow and suppression list in place; retention rule scheduled.
- SPF, DKIM, DMARC pass and one-click unsubscribe works (checked per `email-tools-automation`).
- Sponsored content labelled; list exportable with consent fields.
