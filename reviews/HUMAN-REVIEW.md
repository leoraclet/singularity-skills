# Human expert review packet

AI audits (L3) and AI red-teaming found and fixed errors, but the red-team still found **19 errors in 353 risky claims (≈5%)** in skills the first audit had scored 12/12. For high-risk skills, a qualified human should sign off before relying on them for real decisions.

How to review one skill (≈30-60 min): read `SKILL.md`; check every number, deadline, threshold, legal rule and safety limit against the primary source; note anything wrong or missing; record the result below (name, qualification, date, verdict).

| Skill | Category | Suggested reviewer | AI red-team: claims checked / errors fixed | Not verifiable by AI | Human sign-off |
|---|---|---|---|---|---|
| `accounting-tax-france` | business-management | expert-comptable, avocat en droit social/des affaires | 8 / 1 | Whether the PA €1,000 fine is escalation or repeat-offence (sources differ). | ☐ |
| `association-france` | business-management | expert-comptable, avocat en droit social/des affaires | 7 / 0 | CEA FTE cap (skill already hedges). | ☐ |
| `company-creation-france` | business-management | expert-comptable, avocat en droit social/des affaires | 7 / 0 | BNC 25.6% vs initially planned 26.1%: no official URSSAF page fetched (secondary sources agree on 25.6%). | ☐ |
| `e-commerce-store` | business-management | expert-comptable, avocat en droit social/des affaires | 7 / 0 | 'per item' vs 'per tariff category' reading of the €3 duty (Commission says per item). | ☐ |
| `employment-hr-france` | business-management | expert-comptable, avocat en droit social/des affaires | 8 / 1 | SMIC 1 Dec 2026 decree not yet published at check time (announced +1.6%). | ☐ |
| `freelancing-france` | business-management | expert-comptable, avocat en droit social/des affaires | 7 / 1 | Platform fees (Malt changed terms 3 times in 2026). | ☐ |
| `hiring-interviewing` | business-management | expert-comptable, avocat en droit social/des affaires | 6 / 0 | 2-year vivier line inside the 2026 CNIL PDF not read directly; formal adoption of AI omnibus. | ☐ |
| `public-procurement-france` | business-management | expert-comptable, avocat en droit social/des affaires | 8 / 0 | none material | ☐ |
| `business-inquiries-quotes` | communication | juriste consommation / droit du travail | 7 / 0 | none material | ☐ |
| `career-correspondence` | communication | juriste consommation / droit du travail | 6 / 0 | none material | ☐ |
| `complaints-claims-correspondence` | communication | juriste consommation / droit du travail | 8 / 0 | art. 750-1 CPC recodification article number after décret 2025-660. | ☐ |
| `battery-systems` | electrical-engineering | électricien qualifié (NF C 15-100), ingénieur sûreté de fonctionnement, radioamateur licencié | 6 / 1 | - | ☐ |
| `electrical-safety` | electrical-engineering | électricien qualifié (NF C 15-100), ingénieur sûreté de fonctionnement, radioamateur licencié | 8 / 0 | X-cap discharge time and hipot 3 kV (paywalled IEC 62368-1; both marked approximate/verify) | ☐ |
| `functional-safety` | electrical-engineering | électricien qualifié (NF C 15-100), ingénieur sûreté de fonctionnement, radioamateur licencié | 8 / 0 | IEC 61508 Ed3 voting status late 2026 | ☐ |
| `industrial-automation-plc` | electrical-engineering | électricien qualifié (NF C 15-100), ingénieur sûreté de fonctionnement, radioamateur licencié | 6 / 0 | TIA Portal V21.1 and OpenPLC v3 archive dates | ☐ |
| `motor-control-drives` | electrical-engineering | électricien qualifié (NF C 15-100), ingénieur sûreté de fonctionnement, radioamateur licencié | 5 / 0 | - | ☐ |
| `power-supply-design` | electrical-engineering | électricien qualifié (NF C 15-100), ingénieur sûreté de fonctionnement, radioamateur licencié | 5 / 0 | - | ☐ |
| `software-defined-radio` | electrical-engineering | électricien qualifié (NF C 15-100), ingénieur sûreté de fonctionnement, radioamateur licencié | 7 / 1 | ERC 70-03 Annex 1 SRD power table not fetched (values match my knowledge: 25 mW 868, 500 mW/10% 869.4-869.65, 10/100 mW 2.4 GHz); HackRF Pro specs | ☐ |
| `administrative-procedures-france` | law-administration | avocat (droit public/des affaires/numérique) or juriste | 5 / 0 | silence-vaut-acceptation and Czabaj checked from memory only | ☐ |
| `ai-act-compliance` | law-administration | avocat (droit public/des affaires/numérique) or juriste | 7 / 0 | Art 50(2) 2 Dec 2026 transitional date and SMC thresholds (EUR-Lex text not fetchable) | ☐ |
| `citizen-rights-france` | law-administration | avocat (droit public/des affaires/numérique) or juriste | 6 / 0 | deposit/notice rules checked from memory | ☐ |
| `contracts-france` | law-administration | avocat (droit public/des affaires/numérique) or juriste | 5 / 0 | limitation periods (C. civ 2224, C. conso L218-2, C. com L133-6) from memory | ☐ |
| `gdpr-compliance` | law-administration | avocat (droit public/des affaires/numérique) or juriste | 5 / 0 | Digital Omnibus GDPR Council mandate status | ☐ |
| `intellectual-property-france` | law-administration | avocat (droit public/des affaires/numérique) or juriste | 6 / 0 | search report €520 and design fees not in fetched page | ☐ |
| `legal-research-france` | law-administration | avocat (droit public/des affaires/numérique) or juriste | 3 / 0 | Point-justice 3039 from memory | ☐ |
| `product-compliance-eu` | law-administration | avocat (droit public/des affaires/numérique) or juriste | 7 / 0 | Batteries Del. Reg 2026/1770 and Reg 2026/1738 not fetched | ☐ |
| `3d-printing` | mechanical-engineering | télépilote certifié / formateur DGAC, ingénieur sécurité machines | 5 / 0 | - | ☐ |
| `drones-uav` | mechanical-engineering | télépilote certifié / formateur DGAC, ingénieur sécurité machines | 8 / 1 | leisure insurance status | ☐ |
| `laser-cutting-cnc` | mechanical-engineering | télépilote certifié / formateur DGAC, ingénieur sécurité machines | 6 / 0 | EN ISO 19818-1 replacing EN 207 status (marked check) | ☐ |
| `family-succession-france` | personal-france | notaire, expert-comptable / conseiller en gestion de patrimoine, avocat en droit des étrangers | 8 / 1 | Allowances/rates long-standing, not re-fetched; 2027 extension of temporary donation exemption still pending | ☐ |
| `immigration-france` | personal-france | notaire, expert-comptable / conseiller en gestion de patrimoine, avocat en droit des étrangers | 7 / 2 | 7-day OQTF delay for persons in prison not covered by F18366 | ☐ |
| `personal-cybersecurity` | personal-france | notaire, expert-comptable / conseiller en gestion de patrimoine, avocat en droit des étrangers | 6 / 0 | 13-month card-contest delay not re-fetched | ☐ |
| `personal-finance-france` | personal-france | notaire, expert-comptable / conseiller en gestion de patrimoine, avocat en droit des étrangers | 7 / 0 | Livret jeune, PEA-PME caps not re-fetched (long-standing) | ☐ |
| `personal-tax-france` | personal-france | notaire, expert-comptable / conseiller en gestion de patrimoine, avocat en droit des étrangers | 8 / 4 | LF 2026 promulgation date (19 Feb 2026) not fetched; barème values consistent with +0.9% indexation of 2025 bands | ☐ |
| `real-estate-housing-france` | personal-france | notaire, expert-comptable / conseiller en gestion de patrimoine, avocat en droit des étrangers | 7 / 0 | MaPrimeRénov' reopening date 23 Feb 2026 not fetched | ☐ |
| `social-benefits-france` | personal-france | notaire, expert-comptable / conseiller en gestion de patrimoine, avocat en droit des étrangers | 8 / 1 | dégressivité threshold ~€92/day not fetched | ☐ |
| `vehicle-admin-france` | personal-france | notaire, expert-comptable / conseiller en gestion de patrimoine, avocat en droit des étrangers | 7 / 0 | Used-EV CEE sheet TRA-EQ-133 date not fetched; points/fines rules checked from memory only | ☐ |
| `authentication-authorization` | security | RSSI / auditeur PASSI, pentester certifié | 8 / 1 |  | ☐ |
| `cloud-security-review` | security | RSSI / auditeur PASSI, pentester certifié | 7 / 0 | none material | ☐ |
| `crypto-review` | security | RSSI / auditeur PASSI, pentester certifié | 7 / 0 | NIST IR 8547 final (Oct 2026) 'all strengths deprecated after 2030' confirmed only via secondary summaries; NIST PDF not readable | ☐ |
| `detection-engineering` | security | RSSI / auditeur PASSI, pentester certifié | 7 / 1 | none | ☐ |
| `firmware-security` | security | RSSI / auditeur PASSI, pentester certifié | 4 / 0 |  | ☐ |
| `fuzzing` | security | RSSI / auditeur PASSI, pentester certifié | 8 / 1 | 24 h plateau heuristic is practice, not spec | ☐ |
| `incident-response` | security | RSSI / auditeur PASSI, pentester certifié | 6 / 0 |  | ☐ |
| `llm-security` | security | RSSI / auditeur PASSI, pentester certifié | 3 / 0 |  | ☐ |
| `mobile-app-security` | security | RSSI / auditeur PASSI, pentester certifié | 1 / 0 |  | ☐ |
| `pentest-methodology` | security | RSSI / auditeur PASSI, pentester certifié | 6 / 1 | PASSI requirement per sector (marked verify current) | ☐ |
| `reverse-engineering` | security | RSSI / auditeur PASSI, pentester certifié | 6 / 0 | checksec syntax differs between checksec.sh (--file=) and Go checksec v3 | ☐ |
| `secure-code-review` | security | RSSI / auditeur PASSI, pentester certifié | 8 / 0 | none | ☐ |
| `security-compliance` | security | RSSI / auditeur PASSI, pentester certifié | 9 / 0 | ISO/IEC 27000:2026, EBIOS RM v1.5 date not re-checked | ☐ |
| `smart-contract-auditing` | security | RSSI / auditeur PASSI, pentester certifié | 3 / 0 |  | ☐ |
| `system-hardening` | security | RSSI / auditeur PASSI, pentester certifié | 8 / 1 | KB 5062710 number not re-fetched | ☐ |
| `threat-modeling` | security | RSSI / auditeur PASSI, pentester certifié | 5 / 0 | none | ☐ |
| `vulnerability-disclosure` | security | RSSI / auditeur PASSI, pentester certifié | 6 / 0 | Project Zero Full 90/60/30 dates (13 Nov 2026 / 2 Feb 2027 / 3 Jan 2028) confirmed via press, live policy page appeared stale | ☐ |
| `web-app-security-testing` | security | RSSI / auditeur PASSI, pentester certifié | 6 / 0 | none | ☐ |

| `customer-retention-loyalty` | marketing | avocat (droit de la consommation / publicité), marketing compliance | 8 / 0 | Ordonnance 2026-2 (5 Jan 2026) withdrawal button and 19 June 2026 date confirmed by secondary sources (HLC, Que Choisir), not by Légifrance. DFA proposal of 11  | ☐ |
| `email-marketing` | marketing | avocat (droit de la consommation / publicité), marketing compliance | 10 / 2 | The recommendation PDF text was only partly extractable. | ☐ |
| `go-to-market-sales` | business-management | avocat (droit de la consommation / publicité), marketing compliance | 8 / 1 | The DGCCRF page returned 403, so the 1-year consent validity comes from DGCCRF search snippets and service-public. | ☐ |
| `influencer-affiliate-marketing` | marketing | avocat (droit de la consommation / publicité), marketing compliance | 8 / 0 | CNIL Q&A update date 29 Apr 2026 and Q13 numbering (CE commentary cites Q12 of 2021); DAS2 1,200 EUR threshold taken from memory (CGI 240). | ☐ |
| `local-marketing` | marketing | avocat (droit de la consommation / publicité), marketing compliance | 7 / 0 | Google review-policy enforcement 'tightened in 2026'; L111-7-2 fine 75k/375k from memory; cerfa 14798 number. | ☐ |
| `marketing-law-france` | law-administration | avocat (droit de la consommation / publicité), marketing compliance | 10 / 0 | Whether L112-1-1 covers services (skill says goods; MEDEF FAQ says services too, no official confirmation); current wording of CSP L3323-4 health message ('à co | ☐ |
| `paid-advertising` | marketing | avocat (droit de la consommation / publicité), marketing compliance | 9 / 0 | Checked from memory, not fetched: loi Evin L3323-2, L222-16-1, TTPA date, Google/Meta EU political-ad stop, Sapin 93-122, the Google 2x/30.4 pacing rule, and th | ☐ |
| `pricing-strategy` | marketing | avocat (droit de la consommation / publicité), marketing compliance | 8 / 0 | Légifrance and DGCCRF pages returned 403; code articles checked against secondary sources and memory. | ☐ |
| `public-relations` | marketing | avocat (droit de la consommation / publicité), marketing compliance | 8 / 1 | Barcelona Principles 4.0 June 2025 date not fetched. | ☐ |
| `scientific-fact-checking` | scientific-research | methodologist / epidemiologist, professional fact-checker | 7 / 0 | Sumner BMJ 2014 percentages checked from memory only (40/33/36%). | ☐ |
| `evidence-synthesis-consensus` | scientific-research | methodologist (Cochrane/GRADE trained) | 9 / 2 | Exact 2024 wording of screening recommendation (BMJ full text 403); based on 2020 guidance + training material. | ☐ |
| `experimental-design` | scientific-research | statistician; research ethics officer (CPP/CNIL) | 9 / 1 | none material. Confirmed: CNIL MR-001/MR-003 updated May 2026 (cnil.fr), ESR-Projets/APAFiS (enseignementsup-recherche.gouv.fr), sample sizes 26/64/39 | ☐ |
| `patent-search` | scientific-research | conseil en propriété industrielle (CPI) | 9 / 0 | Effect of decree 2026-576 (INPI procedures) on opposition; 9-month INPI opposition window confirmed on inpi.fr. Kind codes (EP/US/FR), art. 54/63/99 E | ☐ |
Re-review triggers: a new finance law (loi de finances / LFSS), a new edition of a cited standard, a regulator guidance update, or any user-reported error.
