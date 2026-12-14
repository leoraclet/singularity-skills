---
name: product-compliance-eu
description: Placing electronic and mechanical products on the EU and French market - CE marking route per act (LVD, EMC, RED, RoHS, Machinery, Toys, GPSR), technical file, EU DoC, harmonised standards, notified bodies, REACH/SVHC, WEEE and French EPR (filières REP, SYDEREP, Triman), Batteries Regulation, Cyber Resilience Act, economic operator roles and the EU responsible person for importers and marketplace sellers. Use when launching, importing (e.g. made in China) or selling a hardware product in Europe, asking what paperwork is needed to sell, preparing CE marking or a DoC, deciding if a notified body is needed, selling on Amazon or other marketplaces, registering for WEEE/eco-contribution. Mots-clés FR — marquage CE, conformité produit, déclaration de conformité, dossier technique, directive CEM, RoHS, REACH, DEEE, REP, éco-contribution, organisme notifié, normes harmonisées, mise sur le marché, importateur, vendre sur Amazon, directive basse tension
license: MIT
---

# Product Compliance (EU / France)

Information, not legal advice. For product classification disputes, notified-body routes,
machinery and toys, or recalls, consult a compliance consultant, a notified body or a lawyer.
Dates and lists below move: **verify against EUR-Lex, the Commission's harmonised-standards
pages and the French authorities before relying on them** (state of Nov 2026). Test methods
and EMC fixes are in `emc-compliance`; battery engineering in `battery-systems`; personal data
in `gdpr-compliance`; product stages and budgets in `hardware-product-development`.

## 1. Workflow (in this order)

1. **Define the product**: function, voltage, radio, internet connection, battery, user
   (consumer / professional / children), moving parts, software updates.
2. **List every applicable act** (table in section 2). Several usually apply at once; one CE
   mark and **one DoC** cover all of them.
3. **Fix your economic operator role** (section 3) and the EU responsible person.
4. **Pick the conformity route per act**: self-assessment (module A) or notified body.
5. **Apply harmonised standards** cited in the OJ (presumption of conformity); check the
   citation date, restrictions and the transition from the superseded edition.
6. **Risk assessment + tests** (accredited lab report or in-house with evidence).
7. **Technical file** (section 4), **DoC**, markings, French-language instructions.
8. **EPR registrations** in France before the first sale (section 6), REACH/SCIP duties.
9. **After sale**: market surveillance contact, complaint and incident log, recalls,
   vulnerability reporting (CRA), keep the file 10 years.

## 2. Which act, which route

| Act | Applies to | Conformity route | Key notes |
|---|---|---|---|
| **LVD** 2014/35/EU | Electrical equipment 50-1000 V AC / 75-1500 V DC | Module A only (no notified body) | Below those voltages, safety falls under GPSR (or RED for radios) |
| **EMC** 2014/30/EU | Almost all electrical/electronic apparatus | Module A, or optional NB type exam | EN 55032/55035, EN 61000-6-x, etc. |
| **RED** 2014/53/EU | Anything that intentionally emits or receives radio (incl. GNSS, NFC, BLE-only receivers) | Module A **only if** harmonised standards are applied in full; otherwise NB (module B+C or H) | Covers safety and EMC of the radio product (no LVD voltage floor). Common charger (USB-C) for listed categories, laptops included from 28 Apr 2026 |
| **RED cybersecurity**, Delegated Reg. 2022/30 | Internet-connected radio, toys, childcare, wearables (art. 3(3)(d)(e)(f)) | EN 18031-1/-2/-3; OJ citation has **restrictions**: if you rely on a restricted option (e.g. letting the user skip setting a password), you need a NB | Applies since 1 Aug 2025; repealed by Del. Reg. 2026/339 when the CRA applies (11 Dec 2027) |
| **RoHS** 2011/65/EU (+2015/863) | EEE | Module A (internal control); EN IEC 63000 for the file | 10 substances, 0.1 % per homogeneous material (Cd 0.01 %); check exemptions and their expiry |
| **GPSR** 2023/988 | All consumer products (safety net + gaps not covered by sector law) | Internal risk analysis + technical documentation | Since 13 Dec 2024; responsible person, distance-sale info, accident reporting |
| **Machinery Regulation** 2023/1230 | Machinery, partly completed machinery, safety components, safety-relevant software | Self-assessment, or NB mandatory for Annex I part A categories | Applies 20 Jan 2027 (Directive 2006/42/EC until then); digital instructions allowed; EN ISO 12100 risk assessment |
| **Toys** Directive 2009/48/EC → Regulation (EU) 2025/2509 | Products for play by children under 14 | EN 71 series; NB type exam where standards not applied | Regulation applies 1 Aug 2030 (digital product passport replaces the DoC); check transition |
| **Batteries** Reg. 2023/1542 | Every battery, incl. batteries in products | CE + DoC for batteries; NB for some requirements | Section 7 |
| **CRA** Reg. 2024/2847 | Products with digital elements (hardware and software with a data connection) | Default self-assessment; important class II and critical products need third party; class I needs third party unless harmonised standards are applied in full | Section 8 |
| Ecodesign (ESPR 2024/1781) / Energy labelling 2017/1369 | Product groups with delegated acts (e.g. phones/tablets since 20 Jun 2025, power supplies, displays) | Per delegated act | Register labelled models in EPREL before placing on market |

Other acts to screen: Product Liability Directive 2024/2853 (incl. software; applies to
products placed after 9 Dec 2026), AI Act for AI safety components (dates revised by
Reg. 2026/1744), ATEX, PED, medical devices (MDR), outdoor noise, EMF exposure
(EN 62311/62479 under LVD/RED).

## 3. Economic operator roles

| You are | When | Must |
|---|---|---|
| **Manufacturer** | You design/make it, or sell it under your name or brand (own-brand from a Chinese OEM = you are the manufacturer) | Everything: design, assessment, technical file, DoC, CE, markings, instructions |
| **Importer** | EU entity placing a non-EU manufacturer's product on the EU market | Check the manufacturer did it (file available, DoC, CE, markings, instructions); add your name and address; keep DoC 10 years |
| **Distributor** | Resell in the EU | Check CE, documents, importer/manufacturer identification; stop and report if non-compliant |
| **Authorised representative** | Mandated in writing by a non-EU manufacturer | Tasks in the mandate; cannot draw up the technical file in the manufacturer's place |
| **Fulfilment service provider** | Stores, packs and ships for a non-EU seller | Can be the responsible person when there is no other EU operator |
| **Online marketplace** | Platform for third-party sellers | GPSR art. 22 duties (Safety Gate registration, single contact point, display seller info); French EPR liability for sellers without IDU |

- **Responsible person in the EU** (Market Surveillance Reg. 2019/1020 art. 4 for CE acts;
  GPSR art. 16 for all consumer products): an EU manufacturer, importer, authorised rep or
  fulfilment service provider. Name, postal address and electronic contact on the product, or
  else packaging, parcel or accompanying document. **A non-EU seller on Amazon or other
  marketplaces without one cannot legally sell to EU consumers.**
- GPSR distance-sale listing (art. 19) must show manufacturer identity and contacts, the
  responsible person, product identifier, image, warnings and safety info in the local language.

## 4. Technical file and DoC

**Technical file** (keep 10 years after the last unit is placed on the market; give it to
authorities on request, translated if asked): product description and variants, design and
manufacturing drawings, schematics and BOM, list of standards applied (with editions) and how
other essential requirements were met, risk assessment, test reports, RoHS evidence
(EN IEC 63000: supplier declarations, material data, risk-based testing), user instructions,
labels, copies of DoC, and for software/CRA the SBOM, vulnerability handling process and
support period.

**EU DoC** (single for all acts): product identification (model, type, batch/serial range,
image for RED), manufacturer (and rep) name and address, statement "issued under the sole
responsibility of the manufacturer", the object of the declaration, every act and standard
(with dates), NB name/number and certificate if used, place, date, name and function of the
signatory. Translate into the language required by each Member State (France: French). RED
products ship with the DoC or a simplified DoC with a URL.

**Markings**: CE ≥ 5 mm, visible and indelible (on packaging/docs only if the product is too
small); manufacturer and importer name, trade name, postal address and contact; type, batch or
serial number; crossed-out wheelie bin for EEE (WEEE, EN 50419); battery symbols; RED
restriction pictogram if the radio is restricted in some Member State; French Triman + Info-tri.
Instructions and safety information in French (loi Toubon 94-665).

## 5. Chemicals: REACH, SCIP, POPs

- REACH art. 33: an article containing a Candidate List SVHC above 0.1 % w/w must come with
  information to professional recipients, and to consumers within 45 days on request. The
  list grows twice a year: check the current ECHA Candidate List at each update.
- SCIP: notify articles with SVHC above 0.1 % to the ECHA SCIP database (Waste Framework Directive).
- REACH Annex XVII restrictions (e.g. lead in consumer articles, phthalates in cables, PFAS
  proposals pending) and POPs Regulation 2019/1021 also apply; get supplier declarations
  (full material declarations, IPC-1752A) rather than testing everything.

## 6. France: EPR (filières REP), eco-contribution, Triman

- EEE placed on the French market (including imported and marketplace sales) falls under the
  WEEE EPR: join an eco-organisme (household EEE: **Ecologic** or **ecosystem**; pro EEE also
  possible via them), declare quantities, pay the eco-contribution, which must be shown
  separately to the buyer for household EEE.
- Other filières you likely hit: packaging (Citeo, Léko, Adelphe), batteries (Screlec /
  Batribox, Corepile), furniture, and since 2022 toys, sport/leisure (ASL) and DIY/garden
  (ABJ) articles.
- Membership registers you in **SYDEREP** (ADEME) and gives a **unique identifier (IDU)** per
  filière; display it in your terms of sale (CGV) and give it on request. Marketplaces must
  collect sellers' IDUs and otherwise assume EPR obligations for them; check sellers in the
  ADEME public register.
- Non-French sellers: appoint a French authorised representative for EPR (mandataire); EPR
  registration is per Member State, there is no single EU registration.
- Triman + Info-tri on product, packaging or documents per the eco-organisme's guide;
  AGEC product sheet on environmental qualities (décret 2022-748) for producers above the
  turnover/volume thresholds (check current); indice de réparabilité / durabilité for listed
  categories (TVs, washing machines, phones etc., check current list).
- Market surveillance in France: DGCCRF (consumer product safety, LVD, GPSR), ANFR (radio and
  EMC), customs (DGDDI) at import, environment ministry for RoHS/REACH/WEEE. Verify the
  competent authority for the act concerned.

## 7. Batteries Regulation 2023/1542 (dates: check current)

- Since 18 Aug 2024: conformity procedure, DoC and CE for batteries; since 18 Aug 2025:
  separate-collection symbol and EPR for batteries.
- Labelling: harmonised labels from 18 Aug 2026 (or 18 months after the implementing acts,
  if later); QR code from 18 Feb 2027; battery passport (EV, LMT, industrial above 2 kWh) from
  18 Feb 2027.
- Portable batteries removable and replaceable by the end user from 18 Feb 2027 (art. 11;
  derogations revised by Del. Reg. 2026/1770): decide enclosure, fixing and access now.
- Due-diligence obligations postponed to 18 Aug 2027 (Reg. 2025/1561). Further amendments
  (Reg. 2026/1738) exist: read the consolidated text.

## 8. Cyber Resilience Act (Reg. 2024/2847)

- In force 10 Dec 2024; notified-body provisions 11 Jun 2026; **reporting obligations since
  11 Sep 2026** (actively exploited vulnerabilities and severe incidents: early warning in 24 h,
  notification in 72 h, final report within 14 days after a fix for vulnerabilities or 1 month
  for incidents, via ENISA's single reporting platform), applying to products already on the
  market; **full obligations 11 Dec 2027**.
- Prepare now: classify (default / important class I / II / critical), secure-by-default
  design (Annex I), SBOM, vulnerability disclosure policy and contact, support period
  (≥ 5 years unless shorter expected use) shown at purchase, security updates separate from
  feature updates where possible. Firmware side: `firmware-security`.
- Until 11 Dec 2027, connected radio products also need RED 2022/30 / EN 18031.

## Traps

| Trap | Reality |
|---|---|
| "Pre-certified module, so the product is certified" | The module helps; the final product still needs its own assessment, DoC and CE |
| "Battery powered, below 50 V, so no safety rules" | GPSR (or RED art. 3(1)(a) for radios) covers safety at any voltage |
| CE logo printed by the factory = compliant | You (manufacturer or importer) are liable; get the file and check it |
| Applying EN 18031 with a restricted option and self-declaring | Needs a notified body |
| Selling from outside the EU with no EU responsible person | Listings removed, goods blocked at customs |
| Registering WEEE in one country for the whole EU | EPR is national; register in each country you sell to |
| Old standard edition after its withdrawal date | Lose presumption of conformity; re-assess |
| Forgetting packaging and battery EPR | Fines and marketplace delisting in France |

French-language obligations on labels, instructions and ads (loi Toubon in France, Québec Charter for Canada): see `french-language-variants`.

Running the online shop itself (platform, shipping, CGV, OSS VAT, marketplace seller data): see `e-commerce-store`.
AI Act obligations for AI features and software (roles, high-risk, transparency): see `ai-act-compliance`.

Environmental claims and advertising rules (EmpCo, loi Climat): `marketing-law-france`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

- Every applicable act is listed with its conformity route and, where needed, the notified
  body; standards are listed with editions verified as currently cited in the OJ.
- Role and EU responsible person are fixed and shown on product/packaging and listings.
- Technical file is complete and dated, the single DoC is signed and translated into French,
  markings and French instructions are on the product.
- REACH/SCIP status is documented from supplier declarations; French EPR memberships are
  active for every filière concerned and IDUs are in the CGV.
- Batteries and CRA dates affecting the product were re-checked on EUR-Lex this month, and a
  vulnerability-reporting process exists for connected products.
