---
name: gdpr-compliance
description: Practical GDPR (RGPD) compliance with French CNIL practice — legal bases, information notices, data minimization and retention, data subject rights and response deadlines, processors and DPAs, transfers, security, breach notification within 72 hours, DPIA, DPO designation, cookie consent, privacy by design. Use when building a product or process that handles personal data, writing a privacy policy or cookie banner, answering an access or deletion request and its deadline, signing with a processor, handling a data breach or database leak and who to notify how fast, or preparing for a CNIL audit. Mots-clés FR — RGPD, CNIL, données personnelles, protection des données, mentions d'information, politique de confidentialité, bandeau cookies, consentement, registre des traitements, fuite de données, analyse d'impact, DPO, sous-traitant, droit d'accès, droit à l'effacement, supprimer ses données, délai de réponse, combien de temps, notifier une violation
license: MIT
---

# GDPR / RGPD Compliance

Sources: GDPR text (EUR-Lex), **cnil.fr** (guides, templates, the developer's GDPR guide),
EDPB guidelines. Information, not legal advice; complex cases need a DPO or privacy lawyer.

## 1. Map processing (registre des traitements)

For each processing: purpose, legal basis, categories of people and data, recipients, transfers
outside the EU, retention period, security measures. CNIL provides a template. Most organizations
need it in practice, whatever their size.

## 2. Legal basis (one per purpose)

Consent, contract, legal obligation, vital interest, public task, or legitimate interest (with a
balancing test written down). Consent must be free, specific, informed, unambiguous, and as easy
to withdraw as to give; don't use consent where another basis fits better (e.g. employment).
Special categories (health, biometrics, opinions…) need an additional condition.

## 3. Principles in practice

Collect only what the purpose needs; set retention per data type (CNIL publishes reference
retention periods for common processings); delete or anonymize at the end (pseudonymized data is
still personal data); accuracy; security appropriate to risk (encryption, access control,
logging, backups: `secure-code-review`, `authentication-authorization`).

## 4. Information and rights

- Privacy notice at collection: who, why, basis, recipients, retention, rights, transfers, DPO
  contact, right to complain to the CNIL. Plain language, layered.
- Rights: access, rectification, erasure, restriction, portability, objection (absolute for
  direct marketing), not to be subject to solely automated decisions with significant effects.
- Respond **within one month** (extendable by two months for complex cases, with notice); verify
  identity proportionately; free in principle.

## 5. Processors and transfers

Contract (art. 28 DPA) with every processor: instructions, confidentiality, security,
sub-processors, assistance, deletion/return, audits. Transfers outside the EEA need an adequacy
decision (e.g. EU-US Data Privacy Framework for certified US companies), standard contractual
clauses with a transfer impact assessment, or another art. 46 tool.

## 6. Breaches

Document every breach internally; notify the CNIL **within 72 hours** of becoming aware if it is
likely to create a risk to people; inform affected people without undue delay if high risk.
Prepare the procedure before it happens (`incident-response`).

## 7. DPIA and DPO

DPIA (AIPD) before high-risk processing (large-scale sensitive data, systematic monitoring,
new technologies, the CNIL's lists). DPO mandatory for public bodies and for core activities
involving large-scale monitoring or sensitive data; recommended otherwise.

## 8. Cookies and trackers (CNIL rules)

Non-essential trackers (ads, most analytics) need prior consent; refusing must be as easy as
accepting (a "Tout refuser" button at the same level); no tracking before choice; consent
remembered and re-asked periodically (CNIL recommends keeping the choice ~6 months); some audience
measurement tools can be exempt if configured per CNIL conditions. Strictly necessary cookies
(session, cart, security) need no consent.
Email tracking pixels follow the same logic (CNIL recommendation of 14 April 2026): open-rate
measurement and profiling need consent collected with the address; security/authentication and
some deliverability uses can be exempt; inactivity is refusal; offer withdrawal in each email.

## 9. Privacy by design in software

Data inventory in the codebase (what fields are personal), minimization in schemas, retention
jobs, deletion that reaches backups and processors on schedule, pseudonymized logs, access logs,
export for portability, test data without real personal data.

## 10. Adjacent EU regimes and pending changes (verify current, Nov 2026)

| Text | Status and dates |
|---|---|
| GDPR changes in the Digital Omnibus (COM(2025) 837, e.g. 96 h breach deadline, single EU reporting point) | **Proposal only** (Council mandate adopted autumn 2026, EP position pending): current GDPR rules (72 h) apply |
| AI Act (Reg. 2024/1689, amended by Reg. 2026/1744) | Prohibitions and AI literacy since 2 Feb 2025; GPAI since 2 Aug 2025; art. 50 transparency since 2 Aug 2026 (watermarking for systems already on the market: 2 Dec 2026); high-risk Annex III **2 Dec 2027**, Annex I **2 Aug 2028** |
| NIS2 (dir. 2022/2555) | French transposition bill (résilience) adopted by the Sénat in March 2025 and by the Assemblée (1st reading) on 17 Nov 2026, joint committee (CMP) pending; Commission referred France to the CJEU (8 July 2026). Prepare with ANSSI guidance; incident reporting will add 24 h / 72 h deadlines alongside GDPR |
| DORA (Reg. 2022/2554) | Applies to financial entities since 17 Jan 2025; their ICT providers via contracts |

A personal-data incident can trigger several notifications (CNIL, ANSSI, financial supervisor):
map them in the breach procedure.

For images and video of people or licence plates (blurring, biometrics, AI Act bans), see `computer-vision`.
ISO 27001, SOC 2, NIS2 and DORA programs that implement art. 32 security: `security-compliance`.

B2B prospecting emails, scraped-data risks and outreach retention in practice: see `cold-outreach-networking`.
Writing an access or erasure request as an individual (templates, CNIL complaint): `personal-letters-emails`.

Sending personal data to machine translation or LLM services: see the confidentiality section of `translation-localization`.

Geocoded addresses and location traces are personal data; for geodata handling see `gis-geospatial`.
For cookie consent implementation on WordPress sites, see `wordpress-cms`.
AI Act roles, risk classification, Art. 50 transparency and startup checklist: see `ai-act-compliance`.

Marketing applications: email consent and tracking pixels `email-marketing`; analytics exemption and consent mode `marketing-analytics`.
Advertising, promotion and green-claim law beyond data protection: `marketing-law-france`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

A record of processing exists with bases and retention for each purpose, notices and rights
procedures work within deadlines, processors have DPAs and transfers have a legal tool, the breach
procedure is ready and covers every applicable notification regime, and trackers (cookies,
email pixels) follow CNIL consent rules.
