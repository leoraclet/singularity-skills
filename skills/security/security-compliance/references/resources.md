# Security Compliance: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [ISO/IEC 27001:2022](https://www.iso.org/standard/27001) — ISMS requirements and Annex A (paid standard; overview free).
- [AICPA SOC 2](https://www.aicpa-cima.com/topic/audit-assurance/audit-and-assurance-greater-than-soc-2) — SOC 2 overview and Trust Services Criteria.
- [NIS2 Directive (EU) 2022/2555, EUR-Lex](https://eur-lex.europa.eu/eli/dir/2022/2555/oj) — scope annexes, art. 21 measures, art. 23 reporting.
- [DORA Regulation (EU) 2022/2554, EUR-Lex](https://eur-lex.europa.eu/eli/reg/2022/2554/oj) — ICT risk, incidents, testing, third-party clauses.
- [ANSSI, cyber.gouv.fr](https://cyber.gouv.fr/) — guides, EBIOS RM, NIS2 information, qualifications (SecNumCloud, PASSI).
- [MonEspaceNIS2 (ANSSI)](https://monespacenis2.cyber.gouv.fr/) — NIS2 scope test and registration portal for France.
- [Projet de loi résilience, vie-publique.fr](https://www.vie-publique.fr/loi/295752-projet-de-loi-resilience-infrastructures-critiques-cybersecurite) — French NIS2/CER/DORA transposition status.
- [EBIOS Risk Manager (ANSSI)](https://cyber.gouv.fr/la-methode-ebios-risk-manager) — the risk method, five workshops.
- [ENISA NIS2 resources](https://www.enisa.europa.eu/topics/nis-directive-2) — EU guidance and technical implementation guidance.
- [CNIL, sécurité des données](https://www.cnil.fr/fr/securite-des-donnees) — GDPR art. 32 security guide for personal data.
- [IAF CertSearch](https://www.iafcertsearch.org/) — verify an ISO 27001 certificate and its accreditation.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| GRC: ISO 27001, NIS2, DORA, SOC 2 frameworks, risk register, evidence | [CISO Assistant](https://github.com/intuitem/ciso-assistant-community) | French open-core (community edition open source, check license), active; 100+ frameworks incl. ANSSI guides, EBIOS RM module |
| Compliance and trust pack for startups | [Probo](https://github.com/getprobo/probo) | MIT, active; SOC 2 / ISO 27001 controls, evidence, policies |
| Cloud posture evidence (AWS, Azure, GCP, Kubernetes) | [Prowler](https://github.com/prowler-cloud/prowler) | Apache-2.0, active; ISO 27001, SOC 2, NIS2 mappings |
| Host compliance scans | [OpenSCAP](https://github.com/OpenSCAP/openscap) | LGPL-2.1, active; CIS/ANSSI-BP-028 Linux profiles |
| SIEM / log and integrity monitoring | [Wazuh](https://github.com/wazuh/wazuh) | GPL-2.0, active; compliance dashboards |
| Vulnerability scanning | [OpenVAS / Greenbone](https://github.com/greenbone/openvas-scanner) | GPL-2.0, active |
| Compliance automation SaaS | Vanta, Drata, Secureframe | (paid); integrations collect evidence automatically |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

No mature official MCP server for GRC platforms (CISO Assistant, Vanta, Drata) as of Nov 2026; use their REST APIs and the Prowler CLI for evidence.

## Learning (books, courses, guides)
- [ANSSI, guide d'hygiène informatique](https://cyber.gouv.fr/publications/guide-dhygiene-informatique) — 42 measures, the French baseline checklist.
- [Cybermalveillance.gouv.fr, ressources](https://www.cybermalveillance.gouv.fr/bonnes-pratiques) — short guides for TPE/PME and staff awareness.
- [MOOC SecNumacadémie (ANSSI)](https://secnumacademie.gouv.fr/) — free French cybersecurity awareness course.
- [ISO 27001 Toolkit, ISMS.online free guides](https://www.isms.online/iso-27001/) — clause-by-clause explanations (vendor content).

## Quick references and cheat sheets
- [ENISA NIS2 technical implementation guidance](https://www.enisa.europa.eu/publications/nis2-technical-implementation-guidance) — measure-by-measure evidence examples.
- [CIS Controls v8.1](https://www.cisecurity.org/controls) — prioritized safeguards that map to ISO 27001 Annex A.

## Communities / where experts answer
- [r/ISO27001](https://www.reddit.com/r/ISO27001/) — implementers and auditors.
- [Club EBIOS](https://club-ebios.org/) — French community of EBIOS RM practitioners.
- [CLUSIF](https://clusif.fr/) — French association of information security professionals.
