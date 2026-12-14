---
name: hardware-product-development
description: Taking an electronic product from prototype to production - EVT/DVT/PVT stages and gate criteria, BOM costing and should-cost, landed cost and pricing multipliers, component lifecycle and second sources, DFM/DFA/DFT, enclosure and mechanical integration, certification planning and budget, crowdfunding and small-run realities, choosing contract manufacturers, test fixtures, yield tracking, field returns and RMA. Use when planning a hardware product or startup, estimating unit cost or a launch budget, preparing a build with a contract manufacturer, freezing a design for certification, quoting an enclosure or tooling, running a pilot build, or handling field failures. Mots-clés FR — développement de produit électronique, prototype, industrialisation, passage en production, coût de revient, nomenclature (BOM), sous-traitant, fabricant sous contrat, certification, financement participatif, retours SAV, banc de test, DFM
license: MIT
---

# Hardware Product Development

Hardware fails on schedule and cost, rarely on the first working prototype. Board fab and
assembly mechanics are in `pcb-manufacturing-assembly`; EU legal route in
`product-compliance-eu`; EMC testing in `emc-compliance`; enclosure design in
`mechanical-design` and `cad-modeling`; business plan and pricing strategy in
`business-strategy-planning` and `go-to-market-sales`.

## 1. Stages and gates (do not skip a gate; shrink it)

| Stage | Goal | Typical units | Build method | Exit gate |
|---|---|---|---|---|
| Proto / works-like | Prove the core function | 1-10 | Dev boards, hand-built PCBs, 3D prints | Core risk retired (the hard thing works) |
| **EVT** (engineering validation) | Full design meets spec | 10-50 | Production-intent PCB, prototype enclosure | All functions on spec; pre-compliance scan; BOM ≥ 90 % final parts |
| **DVT** (design validation) | Design survives testing and certification | 50-300 | Production tooling (T1 parts), final firmware candidate | Certification passed; reliability (drop, thermal, ESD, life) passed; cosmetic spec signed |
| **PVT** (production validation) | Line produces it at rate and yield | 100s-1000s, sellable | Real line, fixtures, packaging | Yield and cycle time on target; test coverage verified; first-article inspection signed |
| MP (mass production) | Ship | ongoing | | Change control in place (ECO), yield monitored |

- Each stage ends in a written review: open issues, decisions, what changes for the next build.
  A design change after DVT re-opens certification if it touches RF, power, layout or enclosure.
- Small runs (under 1000) merge stages (EVT+DVT in one, PVT = first sellable batch), but keep the
  checks: a pre-compliance pass before tooling and a pilot batch before the full order.
- Plan 2-3 board spins minimum and 6-12 months from working prototype to shippable product
  for a first-time team; certification and tooling are the long poles.

## 2. Cost: BOM, should-cost, landed cost, price

1. **BOM cost** at the target volume's price break (Octopart/FindChips/distributor API), not
   the 1-piece price; include PCB, every connector, cable, screw, label, battery, box, manual.
2. **Should-cost** (what it ought to cost, to negotiate): parts + assembly (placements ×
   rate + setup/NRE) + test time × station rate + packaging + scrap allowance + CM margin
   (typically 5-15 %). Ask CMs for an itemized quote and compare line by line.
3. **Landed cost** = ex-works unit + freight + duties/import VAT handling + fulfilment +
   warranty/RMA reserve + payment fees. Compute the reserve as expected field-failure rate ×
   cost per claim (shipping + repair/replace); 2-5 % of revenue is only a practitioner starting
   assumption until you have return data.
4. **Price** from margin stacking, not a fixed multiplier: price = landed cost / ((1 − your
   gross margin) × (1 − distributor margin) × (1 − retailer margin)). Example: 50 % own,
   30 % distributor, 40 % retail → ≈ 4.8× landed cost; direct-to-consumer at 60 % own margin
   → 2.5×. The common "≥ 2.5-3× DTC, 4-5× retail" and "BOM ≤ 25-30 % of retail" figures are
   practitioner rules of thumb (no authoritative source); if the computed price misses the
   market, redesign or reprice before EVT, not after.
5. Separate **NRE** (tooling, certification, fixtures, CM setup) from unit cost and amortize it
   explicitly over the realistic first-run volume.

## 3. Components: lifecycle and second sources

- Check every part's lifecycle (Active / NRND / EOL) and stock at two or more distributors
  before layout freeze; avoid parts with one distributor, 0 stock or over 26-week lead time.
- Second source: commodity passives always; for each single-source IC (PMIC, MCU, RF module,
  sensor) record the risk and a fallback (pin-compatible part, or a footprint that takes both).
- Subscribe to PCN/PDN notices (distributor BOM tools do this); plan a last-time buy when an
  EOL notice arrives; never change a part after certification without assessing re-test
  (`emc-compliance`).
- Use pre-certified radio modules for small runs: they cut RF certification to integration
  tests and save months; check the module's DoC/RED report and integration conditions (antenna,
  trace, power) are respected.
- Buy only from authorized distributors or the CM's audited supply chain; broker parts in a
  shortage need counterfeit screening (X-ray, decap, electrical) or are a field-failure bet.

## 4. DFM / DFA / DFT (design for manufacture, assembly, test)

- DFM: CM's capability rules, panel and finish (`pcb-manufacturing-assembly`); plastics with
  uniform walls, draft (≥ 1° typ.), no undercuts without slides; tolerance stack for every
  mating feature.
- DFA: one side SMT if possible, few through-hole parts, no hand wiring or glued cables,
  connectors keyed, screws all the same type, parts that can only go in one way (poka-yoke),
  assembly order with no rework to reach a later part.
- DFT: test point per critical net, programming access without opening the enclosure where
  field updates need it, a test mode in firmware, unique serial/MAC written and logged at test.
- Run a DFM review with the CM before ordering the EVT build; they find things you won't.

## 5. Enclosure and mechanical integration

- Small runs: off-the-shelf enclosures (Hammond, Takachi, Bopla) machined/printed, 3D printing
  (MJF/SLS nylon looks production-like), urethane casting from silicone moulds (~10-100 units),
  sheet metal. Injection moulding pays from roughly 1-5 k units; steel tools cost thousands to
  tens of thousands EUR per part and take 4-8+ weeks, plus T1 sample corrections (quote it).
- Freeze the PCB outline, mounting holes, connector positions and tallest parts together with
  the enclosure (STEP export from ECAD; check fit in CAD before ordering both).
- Design in: ESD/creepage clearances, thermal path, antenna keep-out from metal and hands,
  IP rating sealing (gaskets, vents), button/light-pipe tolerance, battery access if the
  EU Batteries Regulation requires user replacement (`battery-systems`).

## 6. Certification plan and budget

- List markets and applicable acts in EVT (EU: `product-compliance-eu`; US FCC and others:
  `emc-compliance`), with standards and editions, then get quotes from 2-3 accredited labs.
- Order of magnitude to sanity-check quotes (practitioner rule of thumb, not verifiable from
  public sources; lab quotes are the only real number): EMC for a simple unintentional
  radiator a few thousand EUR; radio products with a pre-certified module typically 10-25 k
  EUR for EU EMC + radio + safety + RED cybersecurity; full custom radio and multi-market
  more. Budget at least one re-test.
- Pre-compliance at EVT, formal tests on DVT units with release-candidate firmware; freeze
  hardware and the RF/power firmware before the lab booking.

## 7. Contract manufacturers (CM / EMS)

- Match CM size to volume: a 100-unit job is noise to a large EMS. Small EU EMS or the PCB
  fab's assembly service under 1 k units; Asia CMs for volume with an on-site or agent presence.
- Ask: quality certifications (ISO 9001, IATF/ISO 13485 if relevant), IPC-A-610 class,
  AOI/X-ray, test capability, box build, component sourcing and attrition policy, MOQ, NRE,
  payment terms, who owns tooling and fixtures (you should, in writing), IP protection (NDA,
  split programming of firmware if counterfeiting is a risk).
- Give a complete package: BOM with approved alternates, fab and assembly files, assembly
  drawing, test spec and fixture, firmware image and programming procedure, packaging spec,
  acceptance criteria (AQL sampling, cosmetic spec).
- First article inspection before every new build; golden sample kept on both sides.

## 8. Test fixtures and yield

- Fixture: bed-of-nails with pogo pins (spring probes) in a laser-cut/3D-printed or machined
  plate, alignment pins in tooling holes, a host PC or Raspberry Pi running the test script;
  test sequence: program, power current, rails, I/O, radio/sensor check, calibrate, write
  serial, log to a database or CSV per serial number.
- Track first-pass yield (FPY) per test step; Pareto failures weekly; fix the top cause
  (process or design) rather than reworking forever. Rule-of-thumb new-product targets
  (practitioner, no standard sets them): FPY ≥ 95 % at PVT; budget 2-5 % scrap/rework for a
  first small run. Better: set the FPY target where rework cost (fails × rework cost per unit)
  stays inside the unit-cost budget, and rolled throughput yield = product of step FPYs.
- Burn-in only where failures are infant-mortality type; it costs time per unit.

## 9. Crowdfunding and small runs (realities)

- Campaign after a working DVT-level prototype with credible cost and certification quotes,
  never on a works-like prototype. Most hardware campaigns ship late; quote dates with 3+
  months of buffer.
- Budget: platform fee + payment processing (≈ 8-10 % combined on common platforms, check
  current), fulfilment and shipping per region, VAT (EU OSS/IOSS rules), customs, certification,
  tooling, spares, RMA. Crowd Supply (owned by Mouser) handles fulfilment itself and can
  continue sales after the campaign.
- Collect shipping cost and address late (rates move); ship from inside the EU to EU backers.
- Selling in the EU requires CE compliance, an EU-based responsible person and EPR
  registrations (WEEE, batteries, packaging) before the first sale (`product-compliance-eu`).

## 10. Field returns and RMA

- Every unit traceable: serial, firmware version, build lot, test record.
- RMA flow: customer triage script, return label, receive and log, reproduce, root cause
  (failure analysis: visual, X-ray, cross-section if needed), corrective action (8D), and close.
- Separate "no fault found" from real failures; NFF above ~30 % means the support script or
  documentation is the problem.
- EU consumers have a 2-year legal guarantee of conformity (France: garantie légale de
  conformité; see `citizen-rights-france`), and product liability covers defective products,
  including software (Product Liability Directive 2024/2853, check national transposition).
- Feed field data back to the design: ECOs, firmware fixes, supplier corrective actions.

## Traps

| Trap | Consequence |
|---|---|
| Pricing from 1-piece BOM or forgetting NRE | Loss per unit or cash crunch at tooling |
| Cert lab booked before hardware freeze | Paid re-tests, schedule slip |
| Single-source part with 52-week lead time | Production stop |
| Tooling ordered before EVT fit check | Tool rework fees and weeks lost |
| No test fixture for the first 500 units | Escapes to customers, no yield data |
| Campaign promises a date before DVT | Late delivery, refunds, reputation |
| Tooling ownership not in the contract | CM holds your product hostage |

For SIL/ASIL/PL safety lifecycles and assessor evidence, see `functional-safety`; for FMEA, derating and life testing, see `reliability-fmea`.
Enclosure process choice by quantity and DFM/DFA rules: `design-for-manufacturing`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

- A stage plan with gate criteria exists and the current build's gate review is written.
- Unit cost is a costed BOM at the target volume + assembly + test + landed costs, NRE
  is listed separately, and the price meets the multiplier for the sales channel.
- Every BOM line has lifecycle, stock and second-source status recorded.
- Applicable certifications are listed with lab quotes and a test date after hardware freeze.
- CM package is complete (BOM with alternates, files, test spec, fixture, acceptance
  criteria), FPY is measured per test step, and every shipped unit is traceable by serial.
