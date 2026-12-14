---
name: operations-supply-chain
description: Operations and supply chain for small manufacturers, hardware startups and importers — procurement and supplier qualification, inventory policy (EOQ, safety stock, reorder point, ABC), MOQ and lead-time management, electronic component shortage strategies, logistics and Incoterms 2020, customs and EORI for EU and non-EU imports (France, douane.gouv.fr), quality management ISO 9001:2015 and the 2026 revision, non-conformity, CAPA and 8D, and supplier audits. Use when choosing or qualifying a supplier, setting stock levels or reorder points, facing a component shortage or long lead time, shipping or importing goods, quoting an Incoterm, clearing customs, setting up a quality system, or handling a defect or supplier complaint. Mots-clés FR — chaîne d'approvisionnement, achats, fournisseur, stock, délai d'approvisionnement, pénurie de composants, douane, importation, transport, qualité, non-conformité, audit fournisseur, quantité minimale de commande
license: MIT
---

# Operations and Supply Chain

Supply problems are found late and cost cash: stock ties up BFR, shortages stop revenue.
Component choice and second sources: `datasheet-component-selection`. PCB fab and assembly
ordering: `pcb-manufacturing-assembly`. Purchase contracts and general terms:
`contracts-france`; selling to the public sector: `public-procurement-france`. Cash impact of stock: `financial-planning-analysis`.
Customs rules and duty rates change: verify current on douane.gouv.fr and the EU TARIC.
Information, not legal or customs advice; use a licensed customs representative for complex imports.

## 1. Procurement and supplier qualification

1. Specify before sourcing: drawing/part number and revision, tolerances, material, finish,
   quantities per year, packaging, certifications (RoHS, REACH, CE inputs), inspection criteria.
2. RFQ to 3+ suppliers with the same spec; compare **total landed cost** (unit price, tooling,
   NRE, MOQ excess, freight, duty, payment terms, quality cost), not unit price.
3. Qualify: legal identity (SIREN / VAT number / company registry), financial health (filed
   accounts, credit report), capacity, quality system (ISO 9001 certificate verified on the
   certification body's register, not just a PDF), references, sample or first article
   inspection (FAI) against the drawing, sanctions and export-control screening.
4. Approved supplier list (ASL) with status (approved / conditional / blocked), scope, last
   review, scorecard: on-time delivery %, PPM defects, responsiveness. Review yearly.
5. Electronic components: buy from franchised distributors or the manufacturer; brokers only
   with traceability and counterfeit testing (counterfeits concentrate in shortages).

## 2. Inventory policy

| Quantity | Formula / rule |
|---|---|
| EOQ | √(2 × D × S / H): D annual demand, S cost per order, H holding cost per unit per year (often 20-30% of unit cost) |
| Safety stock (demand varies) | z × σ_d × √L (σ_d per period, L lead time in same periods) |
| Safety stock (demand and lead time vary) | z × √(L × σ_d² + d̄² × σ_L²) |
| Reorder point | d̄ × L + safety stock |
| Service level → z | 90% → 1.28, 95% → 1.65, 98% → 2.05, 99% → 2.33 |

- ABC classification by annual value: A (~80% of value, ~20% of items) reviewed weekly, tight
  safety stock math; C items: buy in bulk, two-bin system.
- EOQ is distorted by MOQ, price breaks and reels: compute total cost at each break.
- Count cycle stock regularly; inventory accuracy below ~95% makes every formula useless.
- Kits for production: one missing 2-cent part stops the build. Track shortages per BOM line
  and use a clear-to-build report before scheduling.

## 3. MOQ and lead time

- Negotiate: MOQ split over scheduled releases (blanket order), price on annual volume, consignment
  or VMI stock at supplier, sample/engineering quantities. Distributors sell cut tape below reel MOQ.
- Lead time = supplier quoted + transit + customs + incoming inspection; track actual vs quoted
  per supplier and plan on the observed P90.
- Long-lead items (> 12 weeks): forecast-based orders or non-cancellable non-returnable (NCNR)
  commitments; know which orders are NCNR before signing.

## 4. Component shortages

1. Design for supply: second source or pin-compatible alternate for every active part; avoid
   single-source parts unless unavoidable; prefer parts with long lifecycle status (check
   lifecycle and PCN/EOL notices).
2. Monitor: BOM risk tool (lifecycle, stock across distributors, lead time); subscribe to PCN and
   EOL notifications.
3. Act on EOL: last-time buy sized to remaining product life + yield loss + spares, or a redesign.
4. In a shortage: allocate scarce stock to highest-margin or contract-critical products; ask the
   manufacturer for allocation via your distributor; qualify alternates (datasheet diff, test,
   ECO); brokers last, with test reports and traceability.

## 5. Logistics and Incoterms 2020

Incoterms 2020 is the current edition (a 2030 revision is in preparation; no text yet, verify).
Always write the rule + named place + edition, e.g. "FCA Shenzhen warehouse, Incoterms 2020".

| Rule | Seller delivers / risk passes | Use when |
|---|---|---|
| EXW | At seller premises, buyer loads | Avoid for exports: buyer cannot export-clear easily; use FCA |
| FCA | Handed to buyer's carrier at named place | Default for containers and air; any mode |
| CPT / CIP | To first carrier, seller pays carriage to destination (CIP: insurance, Institute Cargo Clauses A) | Seller arranges freight |
| DAP / DPU | At destination, unloaded (DPU) or ready for unloading (DAP) | Seller controls delivery; buyer clears import |
| DDP | At destination, import duties and VAT paid by seller | Seller must be able to clear import in buyer's country |
| FOB / CFR / CIF / FAS | Sea and inland waterway only, on board / alongside ship | Bulk, non-container sea freight |

Incoterms cover delivery, risk and cost split, not title transfer or payment. Insure goods in
transit separately when the rule does not.

## 6. Customs (EU, France)

- **EORI** number is required for any customs declaration in the EU; in France it is issued by
  the douane (application via douane.gouv.fr, free). Get it before the first non-EU shipment.
- Intra-EU goods: no customs, but VAT intra-community rules and statistical/VAT summary declarations
  above thresholds (verify current).
- Imports from outside the EU: classify each product with its HS / TARIC code (duty rate,
  anti-dumping, licenses), customs value (usually CIF value at EU border), origin (preferential
  origin under a trade agreement needs proof, e.g. statement on origin). Import VAT in France is
  reverse-charged on the VAT return (autoliquidation, mandatory since 2022).
- Low-value consignments (≤ €150): the duty exemption ended on 1 July 2026; a temporary flat €3
  duty per item applies until the EU Customs Data Hub regime (planned 2028); import VAT always due
  (IOSS for B2C distance sales). Verify current amounts and any French handling fee.
- Use a customs representative (représentant en douane enregistré, or the courier's brokerage)
  and check what they declare in your name: you remain liable for errors. Keep records.
- Exports: dual-use items (EU Regulation 2021/821) can need a license; check before shipping
  electronics with encryption, high-performance parts, or to sanctioned destinations.

## 7. Quality management (ISO 9001)

- ISO 9001:2026 was published on 16 September 2026; certification bodies announce a ~3-year
  transition (to about 30 Sept 2029; confirm the IAF date with your certification body):
  structure, process approach and PDCA are kept; changes are quality culture and ethical
  behavior, risks and opportunities as separate requirements, stronger change management, and
  climate change consideration (already added to 9001:2015 by Amendment 1:2024). 9001:2015
  certificates stay valid during the transition.
- Minimum system for a small company: scope; quality policy and 3-5 measurable objectives;
  process map with owners; document and record control; supplier evaluation; nonconformity and
  corrective action; internal audit yearly; management review yearly; customer feedback.
- Certification: choose an accredited certification body (COFRAC in France, check the IAF
  CertSearch register); stage 1 (documents) + stage 2 (implementation) audit, then yearly
  surveillance, recertification every 3 years. Small companies: plan 6-12 months to first certificate.

## 8. Non-conformity, CAPA and 8D

- Nonconformity record: what, quantity, where found, containment (quarantine, sort, stop
  shipment), disposition (rework, use-as-is with customer concession, scrap, return to supplier).
- Corrective action only when the cause is systemic: root cause (5 whys, Ishikawa, fault tree),
  action on the cause, **verification of effectiveness** after a defined period.
- 8D for customer or supplier escalations: D1 team, D2 problem description (is / is not), D3
  containment within 24-48 h, D4 root cause (occurrence and non-detection), D5 chosen permanent
  actions, D6 implement and validate, D7 prevent recurrence (FMEA, control plan, similar products),
  D8 close and recognize. Reject 8Ds whose root cause is "operator error" without a system fix.

## 9. Supplier audits

Plan by risk (critical parts, new supplier, quality drift). Agenda: process walk from incoming
to shipping, traceability test (pick a lot, trace to raw material and back), calibration records,
nonconformity handling, change notification process (no process or material change without your
approval), subcontractor control, ESD and storage for electronics. Findings graded major/minor
with a corrective action plan and due dates; re-audit or remote evidence check to close.

## 10. Traps

| Trap | Fix |
|---|---|
| Choosing on unit price | Total landed cost incl. MOQ excess, freight, duty, quality |
| EXW for exports | FCA at the seller's premises |
| "Incoterm FOB" for air or container | FCA; FOB is for sea, loaded on board |
| No EORI at first import | Apply before shipping |
| Certificate PDF accepted at face value | Check the certification body's register |
| Safety stock from quoted lead time | Use observed P90 lead time |
| 8D closed without effectiveness check | Verify after a defined period with data |

Writing RFQ emails, comparing quotes like for like, negotiating and issuing purchase orders (FR/EN templates): see `business-inquiries-quotes`.

For running DFMEA/PFMEA per AIAG-VDA (action priority) and analysing field returns with Weibull, see `reliability-fmea`.
For scheduling, routing or production-planning models and demand forecasts, see `optimization-operations-research` and `time-series-forecasting`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

Each critical part has a qualified supplier (and an alternate or a documented single-source
risk) on the approved list; reorder points and safety stock are computed from observed demand
and lead time; long-lead and NCNR orders are known; contracts name an Incoterm 2020 rule with a
place; EORI, HS codes and the customs representative are set before importing; and
nonconformities have containment, root cause, and verified corrective action.
