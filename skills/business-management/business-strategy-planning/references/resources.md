# Business Strategy and Planning: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [INSEE](https://www.insee.fr/fr/accueil) — population, household, business demography, sector statistics for bottom-up sizing.
- [Base SIRENE (data.gouv.fr)](https://www.data.gouv.fr/datasets/base-sirene-des-entreprises-et-de-leurs-etablissements-siren-siret) — count target businesses by NAF code, size, region.
- [Annuaire des entreprises](https://annuaire-entreprises.data.gouv.fr/) — competitors' identity, filed accounts when public.
- [data.gouv.fr](https://www.data.gouv.fr/) — open public datasets for market sizing.
- [Bpifrance Création](https://bpifrance-creation.fr/) — business plan guides, sector files, financial forecast templates.
- [entreprendre.service-public.gouv.fr](https://entreprendre.service-public.gouv.fr/) — regulated activities and setup steps.
- [DGCCRF: Livraison](https://www.economie.gouv.fr/dgccrf/Publications/Vie-pratique/Fiches-pratiques/livraison) and [justice.fr: achat à distance, livraison](https://www.justice.fr/fiche/achat-distance-livraison-bien-execution-prestation) (cites Code de la consommation L216-1 to L216-8, L241-4) — delivery deadline (30 days default) and refund rules that apply to pre-orders.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Business model canvas | [Strategyzer](https://www.strategyzer.com/) | Canvas free download; app (paid) |
| Lean Canvas | [LeanStack](https://leanstack.com/) | Free canvas; tooling (paid tiers) |
| Company accounts of competitors | [Infogreffe](https://www.infogreffe.fr/) | Paid per document; free identity data |
| Forecast and cash curve | Spreadsheet (LibreOffice Calc / Google Sheets) | Free; transparent assumptions beat templates |
| Social charges in the forecast | [mon-entreprise.urssaf.fr](https://mon-entreprise.urssaf.fr/) | Free official employer cost simulator |
| Market reports | Xerfi, Statista | (paid); often free via CCI or library access |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Market and sector statistics (INSEE, Sirene datasets) | [data.gouv.fr MCP](https://github.com/datagouv/datagouv-mcp) | Official (data.gouv.fr), MIT; public hosted endpoint `https://mcp.data.gouv.fr/mcp`, no auth, read-only; searches datasets and APIs, queries tabular files |

No mature MCP server as of Nov 2026 for Infogreffe or market-report vendors; for one company use the [Annuaire Entreprises API](https://recherche-entreprises.api.gouv.fr/docs/).

## Learning (books, courses, guides)
- *The Mom Test* (Rob Fitzpatrick) — how to run problem interviews that produce real data.
- *Running Lean* (Ash Maurya) — riskiest-assumption testing with the Lean Canvas.
- *Business Model Generation* (Osterwalder, Pigneur) — the Business Model Canvas.
- [YC Startup Library](https://www.ycombinator.com/library) — idea validation, pricing, unit economics essays.
- [Paul Graham essays](https://paulgraham.com/articles.html) — "Do Things that Don't Scale", startup ideas.
- [Paul Graham, Default Alive or Default Dead?](https://www.paulgraham.com/aord.html) — the survival test for the forecast.

## Communities / where experts answer
- [Indie Hackers](https://www.indiehackers.com/) — founders sharing revenue numbers and validation tactics.
- [r/startups](https://www.reddit.com/r/startups/) — peer feedback on ideas and plans.
- Réseaux d'accompagnement: [Initiative France](https://www.initiative-france.fr/), [Réseau Entreprendre](https://www.reseau-entreprendre.org/) — free business plan review with a loan.
