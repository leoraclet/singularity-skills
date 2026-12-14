# GDPR / RGPD Compliance: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [GDPR text (EUR-Lex, Regulation 2016/679)](https://eur-lex.europa.eu/eli/reg/2016/679/oj) — the binding text, all languages.
- [CNIL](https://www.cnil.fr/fr) — French regulator: guides, recommendations, sanctions.
- [CNIL: RGPD, par où commencer](https://www.cnil.fr/fr/me-mettre-en-conformite/rgpd-par-ou-commencer) — step-by-step compliance for SMEs.
- [CNIL: registre des activités de traitement](https://www.cnil.fr/fr/RGPD-le-registre-des-activites-de-traitement) — templates (simplified and full).
- [CNIL: bases légales](https://www.cnil.fr/fr/les-bases-legales) — choosing and documenting the legal basis.
- [CNIL: durées de conservation](https://www.cnil.fr/fr/passer-laction/les-durees-de-conservation-des-donnees) — reference retention periods.
- [CNIL: sous-traitance, exemple de clauses](https://www.cnil.fr/fr/sous-traitance-exemple-de-clauses) — art. 28 DPA model.
- [CNIL: transferts hors UE](https://www.cnil.fr/fr/les-outils-de-la-conformite/transferer-des-donnees-hors-de-lue) — adequacy, SCCs, TIA.
- [EU Standard Contractual Clauses](https://commission.europa.eu/law/law-topic/data-protection/international-dimension-data-protection/standard-contractual-clauses-scc_en) — official SCC texts.
- [Data Privacy Framework list](https://www.dataprivacyframework.gov/) — check a US company is certified.
- [CNIL: notifier une violation](https://www.cnil.fr/fr/services-en-ligne/notifier-une-violation-de-donnees-personnelles) — 72-hour breach notification teleservice.
- [CNIL: AIPD (DPIA)](https://www.cnil.fr/fr/RGPD-analyse-impact-protection-des-donnees-aipd) — when and how; lists of processing requiring a DPIA.
- [CNIL: désignation DPO](https://www.cnil.fr/fr/designation-dpo) — designate a DPO online.
- [CNIL: cookies et traceurs](https://www.cnil.fr/fr/cookies-et-autres-traceurs) — consent rules; [audience measurement exemption](https://www.cnil.fr/fr/cookies-solutions-pour-les-outils-de-mesure-daudience).
- [CNIL: guide de la sécurité des données](https://www.cnil.fr/fr/guide-de-la-securite-des-donnees-personnelles) — security measures checklist.
- [EDPB](https://www.edpb.europa.eu/home_en) — EU guidelines (consent, legitimate interest, transfers, breaches).
- [Regulation (EU) 2026/1744 (Digital Omnibus on AI)](https://eur-lex.europa.eu/eli/reg/2026/1744/oj) — revised AI Act application dates.
- [EP Legislative Observatory, 2025/0360(COD)](https://oeil.europarl.europa.eu/oeil/en/procedure-file?reference=2025/0360(COD)) — status of the GDPR Digital Omnibus proposal.
- [Commission: NIS2 referral of France to the CJEU (8 July 2026)](https://digital-strategy.ec.europa.eu/en/news/commission-refers-ireland-spain-france-and-netherlands-court-justice-failing-transpose-rules) — transposition status.
- [CNIL, pixels de suivi dans les courriels](https://www.cnil.fr/fr/recommandation-pixel-suivi-courriels) — 2026 recommendation on email tracking.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| DPIA | [CNIL PIA software](https://github.com/LINCnil/pia) | GPL-3.0; official CNIL tool, desktop or web |
| Privacy by design for developers | [CNIL Guide RGPD du développeur](https://lincnil.github.io/Guide-RGPD-du-developpeur/) | Free, open (CC BY-SA); per-topic dev checklists |
| Cookie consent banner | [tarteaucitron.js](https://github.com/AmauriC/tarteaucitron.js) | MIT; French, CNIL-oriented |
| Cookie consent banner | [CookieConsent (orestbida)](https://github.com/orestbida/cookieconsent) | MIT; lightweight |
| Consent management (CMP) | [Axeptio](https://www.axept.io/), [OneTrust](https://www.onetrust.com/) | (paid); OneTrust is the enterprise standard |
| Consent-exempt analytics | [Matomo](https://matomo.org/) | GPL-3.0; exemption only if configured per CNIL |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

No mature MCP server as of Nov 2026 for CNIL resources or the PIA tool; read CNIL guidance directly and use the PIA app.

## Quick references and cheat sheets
- [CNIL: model letters for exercising rights](https://www.cnil.fr/fr/modeles/courrier) — access, erasure, objection templates.
- [CNIL sanctions](https://www.cnil.fr/fr/les-sanctions-prononcees-par-la-cnil) — what gets fined in practice.

## Communities / where experts answer
- [IAPP](https://iapp.org/) — privacy professionals' association; CIPP/E certification, news.
- [noyb](https://noyb.eu/en) — complaints and analysis on GDPR enforcement (activist NGO).
- [CNIL Direct](https://www.cnil.fr/fr/cnil-direct) — CNIL's own Q&A and contact.
