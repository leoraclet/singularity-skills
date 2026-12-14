---
name: security-compliance
description: Information security compliance for small and mid-size companies — ISO/IEC 27001:2022 ISMS and Annex A controls, SOC 2 reports for US customers, NIS2 obligations and the French transposition (loi résilience, ANSSI), DORA for the financial sector and its ICT suppliers, ANSSI guides (hygiène informatique), risk analysis with EBIOS Risk Manager, the policies that matter, evidence collection, audit and certification timeline and cost, and mapping to GDPR. Use when a customer sends a security questionnaire or asks for ISO 27001 or SOC 2, assessing whether NIS2 or DORA applies, building an ISMS or a statement of applicability, running a risk analysis, writing security policies, preparing for a certification audit, or aligning security work with GDPR. Mots-clés FR — conformité, mise en conformité, homologation, analyse de risques, EBIOS RM, PSSI, politique de sécurité, ISO 27001, SMSI, NIS2, DORA, RGPD, hygiène informatique, questionnaire de sécurité client, audit de certification, PCA
license: MIT
---

# Security Compliance

Compliance is the proof that security is managed; build the management system first, then the
evidence. Threat-level design analysis: `threat-modeling`. Personal data obligations:
`gdpr-compliance`. Incident handling: `incident-response`. Cloud configuration review:
`cloud-security-review`. Backups and continuity: `backup-disaster-recovery`. Regulations and
transposition change: verify current on cyber.gouv.fr, legifrance.gouv.fr, eur-lex.europa.eu.
Information, not legal advice; scope decisions under NIS2 or DORA need a lawyer or the regulator.

## 1. Decide what you actually need

| Trigger | Target | Typical first step |
|---|---|---|
| EU enterprise customers, tenders, public sector | ISO/IEC 27001 certificate | Scope + risk analysis + SoA |
| US SaaS customers | SOC 2 Type II report | Readiness assessment, then a 3-12 month observation period |
| Sector in NIS2 annexes and ≥ 50 staff or > €10M turnover and balance sheet | NIS2 compliance (essential or important entity) | Self-assess scope, register with ANSSI when the portal opens to you |
| Bank, insurer, investment firm, or ICT supplier to them | DORA (entity) or DORA contract clauses (supplier) | Map ICT services supporting critical functions |
| Small company, no external demand yet | ANSSI hygiene measures + a short policy set | 42-measure gap check |
| Security questionnaires keep arriving | A trust pack: policies summary, architecture, pentest letter, certificate/report | Answer once, reuse |

Do not chase a certificate the customers don't ask for; do apply the hygiene baseline regardless.

## 2. ISO/IEC 27001:2022 ISMS

- Current edition: ISO/IEC 27001:2022 + Amendment 1:2024 (climate change consideration in
  clauses 4.1/4.2). Certificates to the 2013 edition expired after 31 Oct 2025. ISO/IEC
  27000:2026 (overview, terms in an annex; July 2026) is out; no 27001 revision is published as of Nov 2026 (verify).
- Clauses 4-10 are the mandatory management system: context and interested parties, **scope**,
  leadership and policy, risk assessment and treatment method, objectives, resources and
  competence, documented information, operation, monitoring and internal audit, management
  review, nonconformity and continual improvement.
- Annex A: 93 controls in 4 themes (organizational 37, people 8, physical 14, technological 34).
  Statement of Applicability (SoA): every control included or excluded with justification and
  implementation status. Exclusions follow from risks and scope, not from convenience.
- Scope: start narrow (the product/service customers buy, its people, cloud and offices) but
  never so narrow that the customer's data path is outside it.
- ISO/IEC 27002:2022 gives implementation guidance per control; ISO/IEC 27701:2025 (privacy
  information management, PIMS) is now a standalone standard, certifiable with or without 27001.

## 3. SOC 2

- AICPA attestation, not a certification; issued by a licensed CPA firm. Trust Services
  Criteria: Security (always), plus optional Availability, Confidentiality, Processing Integrity,
  Privacy; pick only what customers need.
- Type I = design at a point in time; Type II = operating effectiveness over a period (3-12
  months). Customers mostly want Type II; a first Type II often follows a 3-month window.
- An ISO 27001 ISMS covers most SOC 2 controls; map once and reuse evidence. The report is
  confidential: share under NDA; bridge letters cover gaps between periods.

## 4. NIS2 and France (verify current)

- Directive (EU) 2022/2555; transposition deadline 17 Oct 2024. France's projet de loi
  « résilience » (NIS2 + CER + DORA adaptations) passed the Sénat in March 2025 and the
  Assemblée nationale in November 2026; joint committee (CMP), promulgation, décrets and the
  ANSSI référentiel were pending at end Nov 2026. The Commission referred France to the CJEU in
  July 2026 for late transposition. ANSSI aims for entities to comply by end 2028.
- Scope: sectors in Annexes I and II (energy, transport, health, digital infrastructure, ICT
  service management (MSPs), public administration, manufacturing of electronics/machinery,
  digital providers, etc.) and size ≥ medium (≥ 50 staff or > €10M turnover and balance sheet);
  some (DNS, TLD, trust services, public electronic communications) regardless of size.
  Essential vs important depends on sector and size (≥ 250 staff or > €50M turnover and > €43M
  balance sheet for essential in Annex I sectors). French text also covers local authorities.
- Obligations: governing body approves and oversees risk measures and gets trained (personal
  accountability); risk-management measures of art. 21 (policies, incident handling, continuity,
  supply chain security, secure development, vulnerability handling, crypto, access control, MFA,
  HR security); incident reporting to ANSSI: early warning 24 h, notification 72 h, final report
  1 month; registration with ANSSI (MonEspaceNIS2).
- Fines (directive maxima): essential €10M or 2% of worldwide turnover; important €7M or 1.4%.
- Not in scope but supplying in-scope entities: expect NIS2 supply-chain clauses and audits.

## 5. DORA

Regulation (EU) 2022/2554, applies since 17 Jan 2025 to financial entities (banks, payment and
e-money institutions, investment firms, insurers, crypto-asset service providers, etc.):
ICT risk framework, major incident reporting, digital resilience testing (TLPT for the largest),
ICT third-party risk with a register of information, and contract clauses (art. 30). ICT
suppliers to these entities: expect audit rights, exit plans, incident notification, location
of data, and subcontracting clauses; critical ICT third-party providers are designated and
overseen by the ESAs. Supervisor in France: ACPR / AMF.

## 6. ANSSI baseline and EBIOS RM

- **Guide d'hygiène informatique** (42 measures): inventory, accounts and admin rights, MFA,
  updates, segmentation, backups offline, logging, secure admin workstations, incident plan.
  Use it as the gap checklist for any French SME; ANSSI and cybermalveillance.gouv.fr publish
  shorter TPE/PME guides.
- **EBIOS Risk Manager** (ANSSI method, guide v1.5 of Sept 2024): five workshops: 1 scope and
  security baseline, 2 risk origins and objectives, 3 strategic scenarios (ecosystem, stakeholders),
  4 operational scenarios (attack paths), 5 risk treatment. Fits ISO 27001 clause 6.1 and NIS2
  risk analysis. Lighter option for small scopes: an asset/threat/vulnerability register with
  likelihood × impact (ISO/IEC 27005).
- Hosting sensitive public-sector data: SecNumCloud-qualified providers may be required.

## 7. Policies that matter (small company)

Keep each to 1-3 pages, owned, dated, reviewed yearly, acknowledged by staff:
1. Information security policy (scope, roles, commitment) 2. Acceptable use 3. Access control
(joiner/mover/leaver, MFA, least privilege, quarterly access review) 4. Asset and data
classification 5. Backup and continuity (RPO/RTO, restore tests) 6. Incident response (who,
how, notification deadlines: GDPR 72 h, NIS2 24/72 h) 7. Supplier security 8. Secure development
and change management 9. Vulnerability and patch management (SLA by severity) 10. Logging and
monitoring 11. Cryptography and key management 12. HR security (screening, onboarding training,
offboarding). Don't copy a 100-page template set nobody follows: auditors test practice.

## 8. Evidence collection

- Map each control to evidence: config screenshots or exports (MFA enforced, disk encryption via
  MDM), tickets (access reviews, changes with approval), logs (backup and restore tests), records
  (training completion, background checks), reports (vulnerability scans, pentest).
- Automate where possible: cloud posture scans (Prowler), MDM reports, ticket queries; store in
  one evidence folder per control with dates. An evidence calendar (monthly, quarterly, yearly
  tasks) prevents the pre-audit scramble.
- Compliance automation platforms (Vanta, Drata, Secureframe, paid; CISO Assistant, Probo open
  source) help, but do not replace owning the controls.

## 9. Audit, timeline, cost (estimates, verify quotes)

- ISO 27001: gap analysis → ISMS build (3-9 months for 10-100 staff) → at least one internal
  audit and one management review → stage 1 (documents) → stage 2 (implementation) by an
  accredited certification body (COFRAC in France; check IAF CertSearch) → certificate valid 3
  years with annual surveillance audits. External audit cost for a small company is often in the
  low tens of thousands of euros over the 3-year cycle, plus internal time and tools.
- SOC 2 Type II: readiness 1-3 months, observation 3-12 months, report ~1-2 months after; CPA
  fees for a small SaaS typically tens of thousands of USD.
- Budget the hidden part: internal staff time, pentest, MDM/SSO tooling, training.

## 10. Mapping to GDPR

| GDPR | Security compliance counterpart |
|---|---|
| Art. 32 security of processing | ISO 27001 risk treatment and Annex A controls |
| Art. 33-34 breach notification (72 h to CNIL) | Incident response policy; NIS2 single notification portal planned in France |
| Art. 28 processors | Supplier security policy, DPA clauses, supplier reviews |
| Art. 30 records of processing | Asset and data inventory (link datasets to systems) |
| Art. 35 DPIA | EBIOS RM / risk analysis on the same system; reuse scenarios |
| Art. 25 privacy by design | Secure development policy, ISO/IEC 27701 |
ISO 27001 certification does not prove GDPR compliance; legal bases, rights and retention are
separate (`gdpr-compliance`).

## 11. Traps

| Trap | Fix |
|---|---|
| Buying a policy pack and calling it an ISMS | Risk analysis first; policies reflect real practice |
| Scope excludes the production cloud | Scope follows the customer's data |
| SoA excludes controls without risk rationale | Justify every exclusion |
| Assuming "too small for NIS2" | Check sector annexes, size, and supply-chain clauses |
| Evidence gathered the week before audit | Evidence calendar from day one |
| Treating SOC 2 as a certificate | It is an auditor's report over a period |
| Ignoring DORA as an ICT supplier | Expect art. 30 clauses; prepare exit and incident terms |

EU AI Act governance alongside ISO 27001/42001: see `ai-act-compliance`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

The applicable frameworks are decided from customer and regulatory triggers (NIS2/DORA scope
assessed with the current French status checked); a risk analysis (EBIOS RM or ISO 27005 style)
drives a Statement of Applicability or control set; the core policy set is owned and followed;
each control maps to dated evidence on a calendar; the audit path, timeline and budget are
written; and GDPR obligations are mapped to the same controls without assuming certification
covers them.
