---
name: business-inquiries-quotes
description: Business inquiries and quotations in French and English, contacting suppliers, contractors or tradesmen for a price, RFI, demande de devis and request for quotation (RFQ) by category (building work, PCB and machining, freelance, Incoterms), like-for-like quote comparison, negotiation phrasing, acceptance, declining bidders, bon de commande and purchase orders, French rules on devis (mentions obligatoires, gratuit or payant, acompte vs arrhes, garantie décennale). Use when asking suppliers for a price, writing or answering a demande de devis or RFQ, comparing quotes side by side or pushing back on the priciest, accepting or refusing a devis, issuing a purchase order or replying to a customer inquiry with a quotation. Mots-clés FR — demande de devis, demande de prix, appel d'offres, cahier des charges, comparer des devis, négocier un prix, bon pour accord, bon de commande, fournisseur, artisan, prestataire, relance devis, écrire aux fournisseurs, obtenir un prix, tarif, pièces usinées.
license: MIT
---

# Business Inquiries and Quotes

Craft of the email itself (tone, subject, formules de politesse): `email-writing`.
Ready FR and EN templates for every step: [references/templates-fr-en.md](references/templates-fr-en.md).
France law here is information, not legal advice; for large or disputed contracts, consult an
avocat (or a juriste of your organisation). Figures marked "verify current" change.

## 1. Hard rules

1. **Same spec to every bidder.** One written spec, sent identically to 3 bidders (2 minimum,
   4-5 for large or unfamiliar purchases). Different specs make quotes incomparable.
2. **Ask for the answer format you will compare**: itemised lines, unit price, quantity, HT and
   TTC, VAT rate, lead time, validity, payment terms, what is excluded.
3. **Nothing binding by email by accident.** "Bon pour accord", "OK go", or a signed devis is
   acceptance (offer + acceptance = contract, art. 1113 and following Code civil). Before
   accepting, the final scope, price, dates and payment schedule must be in one document.
4. **Name every advance payment** "acompte" or "arrhes" in writing (section 6).
5. **Verify the supplier** before the first payment: SIREN on annuaire-entreprises.data.gouv.fr,
   VAT number on VIES, insurance attestation for building work, bank details confirmed by phone
   on a known number (changed IBAN by email = fraud pattern, see `email-reading-triage`).
6. **Close the loop**: answer every bidder (accept or decline), keep the thread and signed
   documents with the invoice.

## 2. Pick the document

| Situation | Send |
|---|---|
| You don't know if they do it, or the market | RFI / prise de contact: capability, typical price range, lead time, references |
| Need known, spec clear, price is the main variable | Demande de devis / RFQ |
| Complex need, solution open, > a few k€ or many weeks | RFP / cahier des charges: context, goals, constraints, evaluation criteria and weights, timeline, Q&A deadline |
| Price agreed, order the goods | Bon de commande / purchase order referencing the quote number |
| Public buyer | Not this skill: `public-procurement-france` |

## 3. What to put in a demande de devis (by category)

Always: who you are (company or private person, SIREN if business), context in two lines, the
deliverable, quantity, location, wanted date and hard deadline, attachments list, the date you
need the quote by, and the questions you want answered. Budget: give a range when the scope is
open (stops gold-plating and wasted visits); withhold it for commodity items priced by catalogue.

| Category | Specify | Ask them to confirm |
|---|---|---|
| **Artisan / building work** (renovation, plumbing, electrical, roofing) | Address, access, floor and parking; surfaces and quantities with photos and plan; materials or brand level; who supplies what; site constraints (occupied, copropriété rules, hours); wanted window | Itemised fournitures and main d'oeuvre; hourly rate TTC; travel costs; site cleaning and waste removal (évacuation des gravats); **décennale attestation** (insurer, geographic coverage) and RC pro; RGE label if you want aid (MaPrimeRénov', CEE; see `real-estate-housing-france`); VAT rate (reduced 10% / 5.5% rates for housing over 2 years old have conditions, verify current); payment schedule by milestone; start date and duration; whether the visit and quote are free |
| **Manufacturing: PCB / PCBA** | Gerbers or ODB++, stackup, board size, layers, copper, finish, quantity breaks (e.g. 5/50/500), BOM with MPNs and alternates, CPL, IPC class, test, packaging | Price per break, NRE and tooling, stencil, DFM report, component sourcing and attrition, lead time from order and from file approval, shipping and Incoterm (details in `pcb-manufacturing-assembly`) |
| **Manufacturing: machining, sheet metal, 3D print, molding** | STEP plus 2D drawing with revision, tolerances and GD&T, material and grade, finish and treatment, quantities and annual volume, inspection needs (FAI, CoC, material cert) | Price per quantity, setup / tooling (who owns the mold), lead time, tolerance they can hold, deviations from the drawing, packaging (see `technical-drawing`, `laser-cutting-cnc`, `operations-supply-chain`) |
| **Software / freelance / consulting** | Problem and goals, users, must-have vs nice-to-have, existing stack and integrations, deliverables, acceptance criteria, deadline, maintenance needs, data and hosting constraints (GDPR) | Fixed price vs time-and-materials (TJM, estimated days); what a change request costs; milestones; IP assignment and source code delivery; warranty period for bugs; who does hosting; references (spec writing: `writing-specs`; contract clauses: `contracts-france`) |
| **Events** (venue, catering, AV, photographer) | Date with fallback, guest count (min-max), format and schedule, location, dietary needs, accessibility, equipment | Price per person and fixed costs, minimum spend, what is included (service staff, furniture, cleanup, corkage), **option date** (date until which the provisional booking holds), cancellation schedule by date, guest-number change deadline, deposit nature (arrhes or acompte), insurance |
| **B2B goods / import** | Part number or full spec, quantity and forecast, packaging and labelling, certifications (CE, RoHS, REACH), delivery address, **Incoterm 2020 rule + named place** (e.g. "FCA Shenzhen, Incoterms 2020", "DAP Lyon, Incoterms 2020") | MOQ, price breaks, lead time, payment terms, currency and validity (FX), warranty and return policy, HS code and origin, who clears customs (`operations-supply-chain`) |

## 4. Compare quotes like for like

Copy this table, one column per bidder; normalise before ranking.

| Line | Bidder A | Bidder B | Bidder C |
|---|---|---|---|
| Quote ref and date / validity until | | | |
| Scope matches spec? (list gaps) | | | |
| Exclusions and options priced separately | | | |
| Total HT / VAT rate / total TTC | | | |
| Normalised total (add missing items at a market estimate) | | | |
| Recurring costs (maintenance, licence, consumables) per year | | | |
| Lead time / start date / duration | | | |
| Payment schedule and advance (acompte or arrhes, %) | | | |
| Warranty and after-sales | | | |
| Insurance (décennale, RC pro) verified | | | |
| References, reviews, certifications (RGE, ISO 9001) | | | |
| Risk notes (vague lines, "à prévoir", unit prices that look low) | | | |
| Score (weights agreed before opening quotes) | | | |

Decision rules:
- Weigh criteria **before** reading prices (e.g. price 40, quality/method 30, lead time 20,
  warranty 10); otherwise you rationalise the cheapest.
- A quote 30%+ below the others usually misread the scope or plans extras: ask what is excluded.
- Lines "forfait" or "divers" with no detail: ask for the breakdown before comparing.
- Goods: compare **landed cost** (price + freight + duty + VAT + MOQ excess), not unit price.
- Software: compare total cost over 3 years, not build price.

## 5. Clarify, then negotiate

Clarify first (one email, numbered questions, deadline). Then negotiate in this order: scope →
terms → price. Never ask for a discount without offering or naming a trade.

| Lever | Phrasing (EN / FR) |
|---|---|
| Anchor on market | "Your quote is about 15% above the others for the same scope. Is there room to adjust?" / « Votre devis se situe environ 15 % au-dessus des autres pour un périmètre identique. Avez-vous une marge d'ajustement ? » |
| Trade volume or timing | "If we commit to 500 units / let you schedule in January, what price can you offer?" / « Si nous nous engageons sur 500 unités / vous laissons planifier en janvier, quel prix pouvez-vous proposer ? » |
| Remove scope | "Which items could we drop or do ourselves to bring it under X €?" / « Quels postes pourrions-nous retirer ou réaliser nous-mêmes pour passer sous X € ? » |
| Terms instead of price | "If the price is fixed, could you extend the warranty / lower the acompte to 20%?" / « Si le prix est ferme, pourriez-vous étendre la garantie / ramener l'acompte à 20 % ? » |
| Best and final | "We are deciding on [date]; please send your best final offer by then." / « Nous décidons le [date] ; merci de nous adresser votre meilleure offre d'ici là. » |

Never reveal a competitor's quote document (confidential); quoting a gap in % is fine. Don't
bluff on a competing offer you don't have.

## 6. France: rules that change what you write (verify current)

- **Devis obligatoire** (consumer clients): building dépannage, repair and maintenance for
  ~25 trades at any amount (arrêté du 24 janvier 2017), déménagement, car rental (< 3.5 t, no
  driver), funeral services, optical
  and hearing aids, services à la personne from 100 € TTC per month, autonomy products from
  500 € TTC, aesthetic surgery from 300 € or under general anaesthesia. Otherwise optional but
  advised. Missing devis: administrative fine up to 3 000 € (person) / 15 000 € (company).
- **Mentions obligatoires** (building repair at a consumer's home, the most-checked case): date,
  company name and address, client name, work address, precise nature of work, itemised
  quantities and unit prices, hourly labour rate TTC, how time is estimated, travel costs,
  totals HT and TTC with VAT rate, validity, whether the devis is free or paid (and its price),
  the client's right to keep replaced parts. Plus legal identity of the company (SIREN, form,
  RCS/RM). Trades under mandatory insurance (décennale) must show the insurance, the insurer's
  details and geographic coverage on devis and invoices (art. 22-2 loi 96-603), and attach the
  insurance attestation (L243-2 Code des assurances).
- **Gratuit or payant**: a paid devis is legal only if the client is told the price **before** it
  is made; in most regulated sectors other than building repair it must be free. Usually the
  paid devis is deducted from the works if signed: ask.
- **Signed devis = contract**: price and scope are fixed; any change or extra goes through a
  written avenant or a new signed devis before execution. Write "Bon pour accord", date, sign,
  and keep a copy. Price revision only if a revision clause (index, e.g. BT for building) is in it.
- **Acompte vs arrhes**: acompte = first instalment; the contract is firm, neither side can walk
  away without liability. Arrhes = either side can withdraw: the client loses the arrhes, the
  professional repays double. In consumer contracts, an advance not labelled is presumed arrhes
  (L214-1 Code de la consommation). B2B: the contract decides; label it.
- **Off-premises (hors établissement) consumer contract**, e.g. devis signed at home after a
  visit: 14-day rétractation (L221-18), no payment of any kind before 7 days from signature;
  exception for urgent repair or maintenance the consumer expressly requested at home, limited
  to what is strictly needed. Missing rétractation information extends the period by 12 months.
  Small businesses (5 employees or fewer) signing off-premises outside their core activity get
  the same 14 days (L221-3). Distance (online) sales: also 14 days (`citizen-rights-france`).
- **Garantie décennale** (art. 1792 Code civil): 10 years from réception for defects affecting
  solidity or making the building unfit; plus parfait achèvement 1 year and biennale 2 years for
  dissociable equipment. Sign a **procès-verbal de réception** (with reservations listed) at the
  end: it starts these clocks. Owners must also take dommages-ouvrage insurance for structural
  works (often skipped by private owners; ask a broker).
- **B2B payment terms**: legal max 60 days from invoice or 45 days end of month (L441-10 Code de
  commerce); late penalties and the 40 € recovery indemnity: `complaints-claims-correspondence`.
- **E-invoicing**: since 1 September 2026 every VAT-registered French business must be able to
  receive e-invoices via an accredited platform; large companies and ETI issue them from the same
  date, SMEs and micro-entreprises from 1 September 2027 (verify
  current). Put the PO number on the order so the supplier carries it onto the invoice.

## 7. Accept, decline, order

- **Accept**: reply referencing quote number and date, list any agreed changes, attach the
  signed devis, confirm start date, site access or delivery address, and the acompte amount and
  method. For goods, send a bon de commande (template in references) that restates price,
  quantity, Incoterm, delivery date, payment terms, and "our general purchasing terms apply"
  if you have them (battle of forms: `contracts-france`).
- **Decline the others** within a week of deciding: thank, state the decision, one-line reason
  if useful (price, lead time), keep the door open. No detailed competitor figures.
- **Relances** (no answer to your request): J+3 working days for urgent, J+7 normal, then
  phone; after 2 relances, move on. Seller side: relance a sent quote at J+3, J+10, then before
  validity ends.

## 8. Selling side: answer an inquiry, send a quote that wins

1. Reply within one working day, even if only to say when the quote comes and what you need.
2. Qualify with 3-5 questions (need, quantity, deadline, budget, decision-maker) before pricing
   anything large (`go-to-market-sales` for the sales process).
3. Quote email: restate their need in their words, the price and what it includes, one option
   up or down (good/better/best), lead time, validity date, next step with a date, how to accept.
4. The attached devis carries the mentions in section 6, your CGV for B2B (communicated on
   request, required content: `contracts-france`), payment terms and the advance nature.
5. Write exclusions explicitly; vague scope becomes free work.

## Traps

| Trap | Instead |
|---|---|
| Accepting by phone, then disputing details | Accept in writing against a numbered devis |
| "Acompte de 50 % à la commande" on a large job with an unknown artisan | 10-30% at signature, then milestones; never full payment before completion |
| Paying a renovation advance on a contract signed at home before day 8 | Illegal unless urgent repair; wait |
| Comparing TTC with HT, or quotes with different VAT rates | Normalise in the table |
| Extras agreed orally on site | Written avenant before the work |
| EXW for an export, FOB for air or container | FCA (see `operations-supply-chain`) |
| Décennale attestation not covering the trade or the dates | Check the listed activities and validity period against the work |
| New bank details in an email from the supplier | Phone verification on a known number before paying |

Preparing the STEP and drawing package for machining, molding or sheet metal quotes: `design-for-manufacturing`.
Preparing price and terms negotiations with suppliers or clients (BATNA, concessions, tactics): see `negotiation`.
Pricing a freelance mission and day rate: see `freelancing-france`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

The same written spec went to every bidder; quotes sit in the comparison table with gaps
normalised and weights set before prices; every advance is labelled acompte or arrhes; the
accepted devis or PO states scope, price HT/TTC, dates, payment schedule and (goods) an Incoterm
2020 rule with named place; for building work the décennale attestation was checked and the
rétractation rule respected; every bidder received an answer.
