# Complaints and Claims Correspondence: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [Injonction de payer, service-public F1746](https://www.service-public.gouv.fr/particuliers/vosdroits/F1746) — competent judge by debt type, fees, 1-month opposition, 3-month service rule since 1 Sept 2026, simplified small-claims recovery.
- [LRE valeur légale, service-public F31463](https://www.service-public.gouv.fr/particuliers/vosdroits/F31463) — conditions for electronic registered mail to equal paper AR (qualified provider, consent of individuals, 15 days).
- [Mise en demeure de payer, model letter R11666](https://www.service-public.gouv.fr/particuliers/vosdroits/R11666) — official INC model.
- [Délais de paiement et pénalités, entreprendre F23211](https://entreprendre.service-public.gouv.fr/vosdroits/F23211) — B2B terms, penalty rates per semester, 40 euro indemnity, fines.
- [Taux de l'intérêt légal, actualité A15398](https://www.service-public.gouv.fr/particuliers/actualites/A15398) — current semester rates.
- [Médiation de la consommation, entreprendre F33338](https://entreprendre.service-public.gouv.fr/vosdroits/F33338) — seller duties: join a mediator, display it.
- [Médiation des litiges de consommation, justice.fr](https://www.justice.fr/fiche/mediation-litiges-consommation) — consumer side: prior written complaint, 1-year window.
- [Conciliateur de justice, service-public F1736](https://www.service-public.gouv.fr/particuliers/vosdroits/F1736) and [justice.fr](https://www.justice.fr/fiche/conciliateur-justice) — free conciliation, how to apply.
- [Médiation de la consommation (economie.gouv.fr)](https://www.economie.gouv.fr/mediation-conso) — list of approved mediators by sector (bot-blocks scripts; opens in a browser).
- [Légifrance](https://www.legifrance.gouv.fr/) — Code civil 1344-1, 1366, 2044; Code de la consommation L217-3, L218-2; Code de commerce L441-10; CPC 750-1.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Report a business to the DGCCRF | [SignalConso](https://signal.conso.gouv.fr/) | Free, official; company notified, may answer |
| Find a conciliateur near you, apply online | [conciliateurs.fr](https://www.conciliateurs.fr/) | Free, official association site |
| Check company name, SIREN, registered address | [Annuaire des entreprises](https://annuaire-entreprises.data.gouv.fr/) | Free, official |
| Paper registered letter sent online | [La Poste, lettre recommandée en ligne](https://www.laposte.fr/lettre-recommandee-en-ligne) | (paid per letter); printed and delivered on paper = classic AR |
| Electronic registered letter (LRE qualifiée) | [AR24](https://www.ar24.fr/) | (paid per letter); check any provider on the EU trusted list first |
| Verify a provider is qualified | [EU Trusted List browser](https://eidas.ec.europa.eu/efda/trust-services/browse/eidas/tls) | Free; look for "qualified electronic registered delivery service" |
| Draft and PDF letters | [LibreOffice Writer](https://www.libreoffice.org/) | MPL-2.0; export PDF/A for archiving |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

No mature MCP server as of Nov 2026 for SignalConso, mediators, LRE providers or court filings; use the web services above. Any MCP that sends email on your behalf must never send a mise en demeure without explicit human confirmation (see `email-tools-automation`).

## Learning (books, courses, guides)
- [INC, Institut national de la consommation](https://www.inc-conso.fr/) — model letters and dispute fiches by sector, incl. [LRE explainer](https://www.inc-conso.fr/content/la-lettre-recommandee-electronique).
- [UFC-Que Choisir](https://www.quechoisir.org/) — consumer guides and model letters (some paid); local associations help with disputes.

## Quick references and cheat sheets
- [Banque de France, taux de l'intérêt légal](https://www.banque-france.fr/fr) — legal interest rate history (bot-blocks scripts).
- [Europe Consommateurs (CEC France)](https://www.europe-consommateurs.eu/) — cross-border EU disputes, free.

## Communities / where experts answer
- [Point-justice](https://www.justice.gouv.fr/point-justice) — free legal consultations; phone 3039.
- [CLCV](https://www.clcv.org/) — consumer association: help with letters and mediation.
- [Médiateur national de l'énergie](https://www.energie-mediateur.fr/) — electricity and gas disputes.
- [Médiateur des entreprises](https://www.economie.gouv.fr/mediateur-des-entreprises) — free B2B mediation, payment delays (bot-blocks scripts).
