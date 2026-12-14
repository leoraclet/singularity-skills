# Market Research: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [ICC/ESOMAR International Code](https://iccwbo.org/news-publications/policies-reports/iccesomar-international-code-market-opinion-social-research-data-analytics/) — research ethics code, 2025 revision.
- [ISO 20252:2026](https://www.iso.org/standard/88881.html) — market, opinion and social research service requirements.
- [INSEE](https://www.insee.fr/) — census, Sirene, Esane, household spending, local statistics.
- [data.gouv.fr](https://www.data.gouv.fr/) and [Annuaire des entreprises](https://annuaire-entreprises.data.gouv.fr/) — open data, company records and filed accounts.
- [Eurostat](https://ec.europa.eu/eurostat) — EU-wide statistics.
- [CNIL](https://www.cnil.fr/) — GDPR guidance for surveys, consent and data subject information.
- [Commission des sondages](https://www.commission-des-sondages.fr/) — French political poll rules (loi 77-808).

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Surveys (self-host) | [LimeSurvey](https://www.limesurvey.org/) | GPL; self-host or EU cloud (paid tiers) |
| Surveys and in-app feedback | [Formbricks](https://formbricks.com/) | Open source (AGPL core); self-host |
| Forms and quick surveys | [Tally](https://tally.so/) | EU-based, generous free tier |
| Sector studies | [Xerfi](https://www.xerfi.com/) | (paid); often free in libraries |
| Market statistics | [Statista](https://www.statista.com/) | (paid) |
| Conjoint analysis | [Sawtooth Software](https://sawtoothsoftware.com/), [Conjointly](https://conjointly.com/) | (paid) |
| Analysis | `data-analysis-statistics` skill | R, Python, spreadsheets |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

No mature official MCP server verified here (Dec 2026) for INSEE, LimeSurvey or Tally; use their APIs (INSEE API portal, LimeSurvey RemoteControl 2 API, Tally webhooks) or exported CSV.

## Learning (books, courses, guides)
- *The Mom Test* (Rob Fitzpatrick) — customer interviews that avoid false positives.
- *Competing Against Luck* (Clayton Christensen) — jobs-to-be-done.
- *Survey Methodology* (Groves et al.) — sampling, nonresponse, question wording.
- Guest, Bunce & Johnson (2006), "How many interviews are enough?", Field Methods 18(1) — saturation.
- [Nielsen Norman Group: user research methods](https://www.nngroup.com/articles/which-ux-research-methods/) — method selection.

## Quick references
- Sample size (95%, p = 0.5): ±5% → 385; ±10% → 97; per subgroup ≈ 100 minimum.
- JTBD: when [situation], I want to [motivation], so I can [outcome].
- Van Westendorp: too cheap / bargain / getting expensive / too expensive.

## Communities / where experts answer
- [ESOMAR](https://esomar.org/) — global research association, guidelines and events.
- [Market Research Society (MRS)](https://www.mrs.org.uk/) — code of conduct and guidance notes.
