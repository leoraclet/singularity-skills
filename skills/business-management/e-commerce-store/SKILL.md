---
name: e-commerce-store
description: Running an online store selling to consumers in France and the EU — choosing Shopify, WooCommerce, PrestaShop or headless, catalog data, shipping (Colissimo, Mondial Relay, Boxtal), TVA and EU OSS above €10,000, the €3 import duty, French legal obligations (mentions légales, CGV, 14-day withdrawal and withdrawal button, legal guarantee, consumer mediator, cookies, Omnibus price reductions, accessibility), marketplaces (Amazon, Cdiscount, Etsy) and DSA seller traceability, conversion, and fraud. Use when opening or auditing an e-shop, choosing a platform, writing CGV, setting up shipping or returns, selling across EU borders, or listing on a marketplace. Mots-clés FR — boutique en ligne, site e-commerce, vente en ligne, CGV, conditions générales de vente, mentions légales, droit de rétractation, garantie légale de conformité, médiateur de la consommation, livraison, guichet unique OSS, TVA vente à distance, marketplace
license: MIT
---

# E-commerce Store (France / EU)

**Thresholds, dates and penalties change: verify current on service-public.gouv.fr
(entreprendre), economie.gouv.fr/dgccrf, impots.gouv.fr and Légifrance.** Information, not legal
or tax advice: have CGV reviewed by a lawyer for regulated or high-value goods.

Payment integration (PSP, 3DS, webhooks, PCI) lives in `payments-integration`; company setup in
`company-creation-france`; accounting and e-invoicing in `accounting-tax-france`; cookies and
privacy in `gdpr-compliance`; product safety, CE, GPSR and EPR in `product-compliance-eu`.

## 1. Choose the platform

| Option | Pick when | Watch |
|---|---|---|
| **Shopify** (SaaS) | Non-technical team, fast launch, apps for everything | Monthly plan + app subscriptions; extra fee when not using Shopify Payments; lock-in of themes/apps |
| **WooCommerce** (WordPress plugin, GPL) | Content-heavy site already on WordPress, cheap hosting | You run updates, security and backups; plugin sprawl slows the site |
| **PrestaShop** 9.x (OSL-3.0, French) | French market, many FR modules (Colissimo, Mondial Relay, Payplug, accounting exports), self-hosted | Paid modules add up; upgrade between majors takes work |
| **Sylius** (MIT, Symfony, French) | Custom B2B/B2C logic, PHP team | It is a framework: budget development |
| **Headless** (Medusa MIT, Saleor BSD, Shopify Hydrogen) | Custom frontend, multi-channel, dev team | Two systems to run; SEO and checkout work is yours |
| **French SaaS** (WiziShop, Wix, PrestaShop hosted) | Small catalog, French support | Check export of products, customers and orders before signing |

Decision rule: under ~500 SKUs with no developer → SaaS. Developer available and specific
needs → open source. Always confirm: data export (CSV/API), native FR shipping and payment
modules, multi-currency/language if selling abroad, B2B prices, and hosting in the EU.

## 2. Catalog and product data

- One source of truth for products (the platform or a PIM such as Akeneo/Pimcore when
  marketplaces are added). Fields: SKU, GTIN/EAN (required by most marketplaces and Google
  Shopping), title, variants, weight and dimensions (shipping rates), HS code and origin
  (exports), TVA rate category, stock, images (min 1000 px, white background for
  marketplaces), compliance data (manufacturer and EU responsible person, safety warnings,
  energy label, Triman/sorting info where applicable).
- Unit price (per kg/litre) is mandatory for goods sold by quantity.
- Google Merchant Center feed and structured data (`Product`, `Offer`) for free listings: see
  `seo-optimization`.

## 3. Shipping and returns

| Need | Carriers (France) |
|---|---|
| Cheap small parcels, pickup points | Mondial Relay, Relais Colis, Colissimo point retrait, Chronopost Shop2Shop |
| Home delivery with tracking | Colissimo (with/without signature), DPD Predict, Chronopost (express) |
| Heavy/bulky | Messagerie (DB Schenker, Geodis), specialised (e.g. 2-person delivery) |
| Multi-carrier labels, rate comparison | Boxtal, Sendcloud, Packlink (aggregators) |

- Show delivery cost and deadline before the order; deliver within the stated delay, or 30 days
  max if none stated. Risk of loss stays with the seller until the consumer takes possession.
- Books: free delivery is banned; minimum shipping fee for orders under a threshold (loi
  Darcos, €3 under €35 since Oct 2023, verify current).
- Packaging: French EPR for packaging (REP emballages, unique identifier IDU, Triman/sorting
  info), see `product-compliance-eu`. Avoid oversized boxes (cost and dimensional weight).
- Returns: printable or QR return labels from the aggregator; inspect, refund, restock flow.

## 4. Taxes and customs

- **TVA** charged at French rates by default (20/10/5.5/2.1 %). Franchise en base: see
  `accounting-tax-france`.
- **EU distance sales B2C**: above **€10,000** per calendar year (EU-wide total of cross-border
  B2C goods sales and TBE services), charge the customer's country VAT. Register for the
  **OSS** (guichet unique) on impots.gouv.fr and file quarterly instead of registering in each
  country. Below the threshold, French VAT may apply (option possible).
- **Imports**: IOSS for consignments ≤ €150 lets you collect VAT at checkout. Since **1 July
  2026** a temporary **€3 customs duty per item** applies to those low-value consignments (until
  1 July 2028; verify current). Sourcing from outside the EU: price it in.
- **Marketplaces** are the "deemed supplier" for VAT on some sales (imports ≤ €150, sellers
  established outside the EU) and report seller income to tax authorities (DAC7).

## 5. Legal obligations (France, B2C)

| Item | Rule (verify current) |
|---|---|
| **Mentions légales** | Identity, SIREN/RCS, address, email/phone, VAT number, publication director, host's name and address (LCEN) |
| **CGV** | Mandatory pre-contract info (Code de la consommation L111-1, L221-5): price TTC and delivery costs, delivery dates, payment, withdrawal conditions and form, legal guarantees text, mediator, complaint handling |
| **Order process** | "Commande avec obligation de paiement" (or equally clear) button, recap before payment, confirmation on durable medium (email with CGV) |
| **Withdrawal (rétractation)** | 14 days from delivery (goods) or contract (services); refund within 14 days of the withdrawal, may wait until goods are returned; state who pays return. If not informed, period extends by 12 months |
| **Withdrawal function** | Since **19 June 2026**: a clearly labelled online "withdraw from the contract here" function, plus a confirmation step, available during the whole withdrawal period (Directive 2023/2673) |
| **Exceptions** | Custom-made goods, perishables, unsealed hygiene goods, digital content started with express consent and waiver, etc. |
| **Garantie légale de conformité** | 2 years from delivery; defects presumed to exist at delivery for 24 months (12 months for used goods); repair or replace, else price cut/refund; mandatory wording in CGV |
| **Garantie des vices cachés** | Also applies (2 years from discovery); mention it |
| **Médiateur de la consommation** | Mandatory: join an approved mediator (CECMC list) and display its name and website. The EU ODR platform link is no longer required (platform closed 20 July 2025: remove old links) |
| **Price reductions (Omnibus)** | Any announced reduction must show the previous price = lowest price applied in the **30 days** before the reduction (L112-1-1); successive reductions keep the first reference |
| **Reviews** | Say whether and how reviews are checked; fake or bought reviews are banned |
| **Dark patterns, fake urgency, drip pricing** | Unfair commercial practices: banned |
| **Cookies and trackers** | Consent before non-essential trackers, "Tout refuser" as easy as accept: `gdpr-compliance` |
| **Accessibility** | European Accessibility Act applies to e-commerce since 28 June 2025 (micro-enterprises exempt for services; verify): `web-accessibility` |
| **Subscriptions** | Online termination in three clicks; renewal reminders (loi Chatel) |
| **BNPL / 3x 4x** | Consumer credit rules (CCD2) apply from 20 Nov 2026 to many BNPL offers: let a licensed provider (Alma, Oney, Klarna) carry it |
| **Language** | French mandatory for consumer-facing info in France (loi Toubon) |

DGCCRF fines for missing information or misleading practices are administrative (up to
€15,000 per breach for a company for pre-contract info; higher for deceptive practices);
check the current amounts. Consumer-side view and dispute letters: `citizen-rights-france`,
`complaints-claims-correspondence`. Contract drafting: `contracts-france`.

## 6. Marketplaces

- Amazon, Cdiscount, Fnac Darty, ManoMano, Etsy, Rakuten, Vinted Pro, Leboncoin: each charges a
  commission (often 8-20 %) plus subscription; compare net margin after returns and ads.
- **DSA art. 30 traceability**: the marketplace must collect and verify your identity,
  registration number, bank details, and self-certification that you sell only compliant
  products; the listing shows you as a professional. Keep data current or listings are pulled.
- **GPSR**: listing must show manufacturer, EU responsible person, product ID and warnings.
- EPR: marketplaces must check your IDU per filière or pay eco-contributions for you.
- Sync stock and orders through the platform's connector or a multichannel tool (Lengow,
  Shopping Feed, Channable) to avoid overselling.

## 7. Conversion basics

- Page speed (LCP under 2.5 s on mobile), clear shipping costs early, guest checkout, few form
  fields, address autocomplete, trust signals (mediator, returns policy, reviews), and the
  methods French buyers expect: CB/Visa/Mastercard, Apple Pay/Google Pay, PayPal, 3x/4x.
- Measure the funnel (product view → cart → checkout → paid) with consent-compliant analytics;
  fix the biggest drop first. Abandoned-cart email only with valid consent or the soft opt-in
  rules for existing customers.
- Acquisition, positioning and pricing: `go-to-market-sales`; ads, email and SEA campaigns:
  `digital-marketing`. Running WooCommerce on WordPress (hosting, updates, plugins): `wordpress-cms`.

## 8. Fraud and chargebacks

- Signals: billing/shipping mismatch, freight-forwarder or pickup-point address on high-value
  first orders, many cards on one account, rush shipping, unusual basket (all high-resale items).
- Controls: 3DS on risky orders (liability shift), PSP risk scores, signature on delivery above
  a threshold, hold-and-review queue, block reshippers for high-value goods.
- "Not received" claims: keep tracking and proof of delivery; pickup points help.
- Refund and dispute handling: `payments-integration`.

## Launch checklist

1. Company, bank account, VAT number, PSP account verified.
2. Mentions légales, CGV (with guarantees, withdrawal form, mediator), privacy policy, cookie
   banner tested (refusal works).
3. Withdrawal function live and tested end to end; returns process documented.
4. Prices TTC, delivery costs and times shown before checkout; promo engine keeps 30-day
   price history.
5. Shipping rates by weight and zone; labels print; tracking emails send.
6. OSS/IOSS decided; TVA rates per product correct; invoices compliant.
7. Test orders: pay, cancel, refund, partial return, failed payment, withdrawal request.
8. Backups, admin 2FA, platform and plugin updates scheduled.

## Traps

| Trap | Fix |
|---|---|
| Old CGV copied from another shop | Rewrite for your goods, returns and mediator |
| Fake "was" prices or permanent promotions | 30-day lowest price, real reference |
| ODR link and no mediator | Remove ODR link, join a mediator |
| Return costs charged without saying so | State it in CGV, else you pay |
| Crossing €10k EU sales unnoticed | Monitor monthly; register OSS |
| Marketplace listing without GPSR data | Fill manufacturer and responsible person fields |
| Plugin sprawl on WooCommerce/PrestaShop | Audit modules yearly; remove unused |

Setting prices, tiers, promotions and price increases (beyond display rules): `pricing-strategy`.
Checkout, cart abandonment and A/B testing: `conversion-optimization`; shopping and Performance Max campaigns: `paid-advertising`.
Price reduction, soldes and contest rules: `marketing-law-france`; cancellation and withdrawal button, loyalty and referral: `customer-retention-loyalty`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

Platform chosen with a data-export path; legal pages, CGV and the withdrawal function are live
and tested; a consumer mediator is displayed; price-reduction logic stores 30-day history;
shipping, returns and tracking work end to end; TVA/OSS position is decided and monitored;
marketplace seller data is complete; and test orders through refund and withdrawal pass.
