---
name: digital-marketing
description: Digital marketing for small teams and founders — positioning and messaging, content marketing, social media by platform (LinkedIn, Instagram, YouTube, TikTok), paid ads basics and budgets (Google, Meta, LinkedIn), email newsletters with consent rules, web analytics (GA4 vs Plausible, Matomo, Umami and the CNIL consent exemption), UTM discipline, copywriting frameworks (AIDA, PAS), landing pages, brand basics, and French advertising law (loi Evin, influencer law 2023, ARPP, greenwashing claims, loi Toubon). Use when planning a marketing campaign, writing ad or landing page copy, setting up analytics or UTMs, launching a newsletter, choosing social platforms, setting an ad budget, or checking an ad or influencer deal against French rules. Mots-clés FR — marketing digital, webmarketing, communication, réseaux sociaux, publicité en ligne, Google Ads, Meta Ads, newsletter, emailing, landing page, copywriting, influenceur, loi Evin, mesure d'audience, stratégie de contenu
license: MIT
---

# Digital Marketing

Order of work: positioning → one message → one or two channels → measurement → iterate. Most
small-team failures are too many channels, no tracking, and copy about the product instead of
the customer's problem.

This skill is the overview and router. Go deeper with the marketing skills:

| Need | Skill |
|---|---|
| Market sizing, surveys, interviews, competitors, willingness to pay | `market-research` |
| Positioning, naming, visual identity, voice, brand guidelines | `brand-strategy-identity` |
| Price levels, tiers, discounts, price increases | `pricing-strategy` |
| B2B accounts, buying committees, lead scoring, CRM | `b2b-marketing-abm` |
| Headlines, landing pages, product pages, ad and email copy | `copywriting` |
| Organic social, content calendar, community | `social-media-marketing` |
| Influencers and affiliates (French influencer law) | `influencer-affiliate-marketing` |
| Press, media relations, crisis communication | `public-relations` |
| Google, Meta, LinkedIn, TikTok ads, conversion tracking | `paid-advertising` |
| Newsletters, automation flows, consent | `email-marketing` |
| Measurement plan, GA4/Matomo, attribution, MMM | `marketing-analytics` |
| A/B tests, landing and checkout conversion | `conversion-optimization` |
| Shops, artisans, Google Business Profile, reviews, flyers | `local-marketing` |
| Trade shows, webinars, events | `events-trade-shows` |
| Churn, loyalty, referral, customer success | `customer-retention-loyalty` |
| What French/EU advertising law allows | `marketing-law-france` |

Related: ICP, channel tests and sales funnel `go-to-market-sales`; search ranking
`seo-optimization`; business model and pricing `business-strategy-planning`; landing page
UX and accessibility `ux-ui-design`, `web-accessibility`; outbound messages
`cold-outreach-networking`; sending infrastructure and deliverability `email-tools-automation`;
consent and processing records `gdpr-compliance`; foreign markets `cultural-adaptation`;
charts for reports `data-visualization`.

## 1. Positioning and messaging

1. Write the positioning (Dunford): competitive alternatives → unique attributes → value they
   enable → who cares most → market category.
2. Message house: one headline promise, 3 pillars, each with proof (number, customer quote,
   demo, certification). Use customers' words from interviews, reviews and support tickets.
3. Test headlines cheaply (ads with small budgets, email subject lines, LinkedIn posts) before
   rebuilding the site.
Brand basics: name, logo, 2-3 colors with accessible contrast, 1-2 fonts, tone of voice (3
adjectives with do/don't examples) in a one-page brand sheet. Check the name for trademarks
(INPI, EUIPO) and domain/handles before printing anything (`intellectual-property-france`).

## 2. Content marketing

- Pick 2-3 topics where your expertise meets the customer's searchable problem. One pillar
  piece per month (guide, study, tool, template) cut into 5-10 derivatives (posts, short
  videos, newsletter, slides).
- Search-led content: keyword and intent research, structure and technical SEO in
  `seo-optimization`. Social-led content: opinions, stories, behind the scenes, data.
- Every piece has one call to action and a UTM-tagged link.

## 3. Social platforms (pick one or two)

| Platform | Fits | Format that works | Cadence (start) |
|---|---|---|---|
| LinkedIn | B2B, recruiting, founder brand | Personal profile beats company page; text + image or document carousel; link in comment or not at all | 2-3 posts/week, comment daily |
| Instagram | B2C visual, local, lifestyle | Reels for reach, carousels for saves, stories for existing followers | 3-4/week |
| YouTube | Search-driven tutorials, reviews, long trust-building | Long videos answering searched questions; Shorts for discovery | 1/week or 2/month |
| TikTok | B2C under ~35, entertainment-led | Native vertical video, hook in the first 2 s, trends | 3-5/week |

Rules: reuse across platforms but re-cut natively; measure saves, shares, profile visits and
clicks, not likes; algorithms and formats change often, so check current platform guidance.

## 4. Paid ads basics

| Network | Intent | Start with |
|---|---|---|
| Google Search | Demand exists (people search the problem) | Exact/phrase match on high-intent keywords, negative keywords, one ad group per theme |
| Meta (Facebook/Instagram) | Create demand, B2C, retargeting | Broad audience + strong creative; test 3-5 creatives |
| LinkedIn | B2B targeting by job title/company | Small tight audience, document or lead-gen ads; expensive per click |

- Budget: test budget ≈ 30-50 conversions per ad set to judge (so budget = target CPA × 30-50);
  below that, results are noise. Stop channels where CAC exceeds the payback target from
  `business-strategy-planning`.
- Track conversions server-side or via consent-aware tags; set up conversion actions before
  spending. Use ad libraries (Meta Ad Library, Google Ads Transparency Center) to study
  competitors.
- Political and social-issue ads: Google and Meta stopped serving them in the EU in Oct 2025
  under the TTPA regulation (EU 2024/900); advocacy campaigns need another route.

## 5. Email newsletters

- Consent (CNIL): B2C needs prior opt-in (no pre-ticked box), except existing customers for
  similar products with easy opt-out at collection. B2B: allowed without consent if the
  message relates to the recipient's job, with opt-out. Every email: sender identity,
  one-click unsubscribe, honored promptly. Keep consent proof (date, source, wording).
- Open-rate tracking pixels need consent (CNIL recommendation 2026, see `go-to-market-sales`);
  rely on clicks and replies as main metrics.
- Double opt-in is not mandatory in France but protects list quality and proof.
- Big mailbox providers enforce SPF, DKIM, DMARC and one-click unsubscribe for bulk senders
  (`email-tools-automation`).
- Tools: Brevo (French), listmonk (self-host), Mailchimp; keep the list exportable.

## 6. Analytics and consent

| Option | Consent banner needed (France) | Notes |
|---|---|---|
| GA4 | Yes for analytics and ads cookies | Consent Mode v2 required for Google Ads in EEA; US transfers rely on the EU-US Data Privacy Framework (upheld by EU General Court Sept 2025, appeal C-703/25 P pending: check current) |
| Matomo (configured per CNIL) | Can be exempt | Exemption needs: strictly audience measurement, anonymous aggregate stats, no cross-site tracking or data sharing, cookie life ≤ 13 months, user informed with opt-out; heatmaps and session recording need consent |
| Plausible, Umami (cookieless) | Often exempt if configured within CNIL conditions | The site owner self-assesses the configuration (CNIL self-assessment tool, July 2025); vendor claims are not CNIL approval |

Rule: any read or write on the device for non-essential purposes needs consent (article 82
loi Informatique et Libertés); refusing must be as easy as accepting. Decide the analytics
stack **before** launch; mixing GA4 without consent and "exempt" claims is the common breach.

## 7. UTM discipline

- Always lowercase, hyphens, no spaces; fixed vocabulary in a shared sheet:
  `utm_source` (linkedin, newsletter, google), `utm_medium` (social, email, cpc, referral),
  `utm_campaign` (yyyy-mm-name), optional `utm_content` (creative or link variant).
- Never put UTMs on internal links (resets sessions). Auto-tagging (gclid) handles Google Ads.
- Build links from the sheet or the GA campaign URL builder; shorten only after tagging.

## 8. Copywriting and landing pages

- **PAS** (problem, agitate, solution) for ads and short emails; **AIDA** (attention,
  interest, desire, action) for longer pages; **BAB** (before, after, bridge) for case studies.
- Headline = outcome for a specific person; subhead = how; then proof, objections, single CTA.
- Landing page checklist: one goal, CTA above the fold and repeated, message match with the
  ad, social proof near the CTA, loads under ~2.5 s LCP, mobile-first, form with the minimum
  fields, legal mentions and privacy link, accessible contrast and labels.
- Test one variable at a time with enough traffic (`product-management` section 7).

## 9. French advertising law (information, not legal advice; check current texts)

- **Loi Evin** (alcohol, Code de la santé publique L3323-2 to L3323-6): only listed media;
  content limited to objective product information (origin, composition, production, mode of
  consumption); no association with sport, success, seduction or youth; mandatory health
  message ("L'abus d'alcool est dangereux pour la santé..."). Online allowed except on sites
  aimed at youth or sport, and not intrusive. Tobacco and vaping ads: essentially banned.
- **Influencer law** (loi 2023-451 of 9 June 2023, amended by ordonnance 2024-978): clear
  "Publicité" or "Collaboration commerciale" label for the whole content; label edited or
  AI-generated images as required (check current wording); bans or limits on promoting
  cosmetic surgery, therapeutic abstention, nicotine products, certain financial and crypto
  products, gambling (restricted to audiences excluding minors); written contract required
  above a threshold (check current amount); advertiser jointly liable. DGCCRF actively checks.
- **ARPP**: self-regulatory recommendations (environment, influencer communication, gender
  representation, children); TV ads need ARPP prior review; the "Certificat de l'Influence
  Responsable" for creators.
- **Green claims**: loi Climat et résilience bans "carbon neutral" type claims without strict
  conditions; EU directive 2024/825 (EmpCo) applies from 27 Sept 2026 and bans generic claims
  ("eco-friendly", "green") without recognized proof and labels not based on certification
  schemes; French transposition was still in progress in late 2026: check current.
- **Loi Toubon**: advertising in France must be in French; foreign-language slogans and
  mentions need an equally legible French translation (the trademark name itself is exempt).
- **Prices and promotions**: a price reduction must refer to the lowest price of the previous
  30 days (Code de la consommation L112-1-1); comparative ads must be objective and verifiable.
- Contests and games: free participation, published rules, no purchase obligation abuse.

## Traps

| Trap | Fix |
|---|---|
| Six channels, two hours a week each | One or two channels for 90 days, then decide |
| Ads launched before conversion tracking | Tracking and a test conversion first |
| "Exempt" analytics with heatmaps or ad IDs | Exemption covers pure audience measurement only |
| UTMs inconsistent (Facebook, facebook, fb) | Shared vocabulary sheet, lowercase |
| Influencer post without label | Label in the contract and checked before publication |
| Copy lists features | Lead with the outcome and proof |
| Bought or scraped email list | Never; consent proof or no send |

Deeper work: positioning, naming and brand guidelines `brand-strategy-identity`; studies and personas `market-research`; B2B lead scoring and ABM `b2b-marketing-abm`; pricing and promotions `pricing-strategy`.
Deeper copy work (voice of customer, headline formulas, ad limits, testimonial rules) in `copywriting`.
Organic social strategy, calendars, moderation and UGC rights: `social-media-marketing`.
Influencer contracts, labels, gifting and affiliate programmes in detail: `influencer-affiliate-marketing`.
Deeper playbooks: ad accounts, bidding and tracking `paid-advertising`; newsletters, consent and flows `email-marketing`; measurement, attribution and MMM `marketing-analytics`; landing page and checkout testing `conversion-optimization`.
Local listings, reviews, flyers and shop signs `local-marketing`; trade shows and webinars `events-trade-shows`; retention and loyalty `customer-retention-loyalty`; full advertising law check `marketing-law-france`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

- Positioning and a message house exist, with proof for each pillar.
- At most two primary channels are chosen, each with a budget, metric and review date.
- Analytics stack decided with its consent status; conversions tracked; UTM sheet in use.
- Email collection records consent proof; every email has a working unsubscribe.
- Any alcohol, influencer, environmental, promotion or price claim checked against section 9.
