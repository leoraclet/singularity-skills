# EU AI Act Compliance: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [AI Act, Regulation (EU) 2024/1689 (EUR-Lex)](https://eur-lex.europa.eu/eli/reg/2024/1689/oj) — binding text; read the consolidated version.
- [Regulation (EU) 2026/1744 (Digital Omnibus on AI)](https://eur-lex.europa.eu/eli/reg/2026/1744/oj) — revised dates, new prohibitions, SME and small mid-cap relief, AI Office powers.
- [AI Act Service Desk](https://ai-act-service-desk.ec.europa.eu/) — Commission FAQ, timeline, single information platform.
- [Commission AI regulatory framework page](https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai) — guidelines index (AI system definition, prohibited practices, high-risk).
- [Guidelines on the AI system definition](https://digital-strategy.ec.europa.eu/en/library/commission-publishes-guidelines-ai-system-definition-facilitate-first-ai-acts-rules-application) — is it in scope.
- [GPAI provider guidelines](https://digital-strategy.ec.europa.eu/en/policies/guidelines-gpai-providers) and [GPAI Code of Practice](https://digital-strategy.ec.europa.eu/en/policies/contents-code-gpai) — who is a GPAI provider, downstream modification, compliance route.
- [Code of Practice on transparency of AI-generated content](https://digital-strategy.ec.europa.eu/en/policies/code-practice-ai-generated-content) — Art. 50 marking and labelling (final June 2026).
- [AI literacy Q&A](https://digital-strategy.ec.europa.eu/en/faqs/ai-literacy-questions-answers) — what Art. 4 expects in practice.
- [CNIL, intelligence artificielle](https://www.cnil.fr/fr/intelligence-artificielle) and [fiches pratiques IA](https://www.cnil.fr/fr/les-fiches-pratiques-ia) — GDPR-compliant AI development recommendations.
- [EDPB Opinion 28/2024 on AI models](https://www.edpb.europa.eu/our-work-tools/our-documents/opinion-board-art-64/opinion-282024-certain-data-protection-aspects_en) — anonymity of models, legitimate interest, unlawfully trained models.
- [DGE, autorités compétentes pour le règlement IA](https://www.entreprises.gouv.fr/priorites-et-actions/transition-numerique/soutenir-le-developpement-de-lia-au-service-de-0) — French designation scheme (status pending; verify on legifrance.gouv.fr).
- [ANSSI, sécurité des systèmes d'IA générative](https://cyber.gouv.fr/publications/recommandations-de-securite-pour-un-systeme-dia-generative) — security measures supporting Art. 15.
- [CEN-CENELEC JTC 21, artificial intelligence](https://www.cencenelec.eu/areas-of-work/cen-cenelec-topics/artificial-intelligence/) — harmonised standards status.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Quick scoping | [EU AI Act Compliance Checker](https://artificialintelligenceact.eu/assessment/eu-ai-act-compliance-checker/) | Free, Future of Life Institute; first pass only, not legal advice |
| Content provenance marking | [C2PA](https://c2pa.org/) | Open standard; content credentials metadata for Art. 50(2), combine with watermarking |
| DPIA alongside FRIA | [CNIL PIA software](https://github.com/LINCnil/pia) | GPL-3.0; official CNIL tool |
| AI management system | ISO/IEC 42001 (iso.org, bot-blocked for link checks) | (paid) standard; governance frame, no presumption of conformity |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

No mature MCP server as of Nov 2026 for the AI Act text or Commission guidance; read EUR-Lex and the AI Act Service Desk directly.

## Learning (books, courses, guides)
- [artificialintelligenceact.eu](https://artificialintelligenceact.eu/) — navigable text, summaries, national implementation tracker (independent, FLI).
- [CNIL, recommandations IA et RGPD](https://www.cnil.fr/fr/ia-et-rgpd-la-cnil-publie-ses-nouvelles-recommandations-pour-accompagner-une-innovation-responsable) — training data, legitimate interest, rights.

## Quick references and cheat sheets
- Order of classification: prohibited → high-risk (Annex I, Annex III, Art. 6(3) exit) → Art. 50 → minimal.
- Role flips to provider under Art. 25: own name, substantial modification, new high-risk purpose.

## Communities / where experts answer
- [AI Pact](https://digital-strategy.ec.europa.eu/en/policies/ai-pact) — Commission voluntary network and webinars for early compliance.
- [IAPP](https://iapp.org/) — AI governance professionals (AIGP certification), news.
