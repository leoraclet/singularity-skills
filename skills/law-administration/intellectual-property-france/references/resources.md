# Intellectual Property (France / EU): resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [INPI](https://www.inpi.fr/) — French patents, trademarks, designs, e-Soleau; online filing and fee schedule.
- [INPI tarifs](https://www.inpi.fr/tarifs) — current official fees (reduced rates for individuals, SMEs, non-profits).
- [INPI e-Soleau](https://www.inpi.fr/realiser-demarches/propriete-intellectuelle/deposer-une-e-soleau-ou-un-entiercement) — dated proof deposit for creations and code.
- [Code de la propriété intellectuelle (Légifrance)](https://www.legifrance.gouv.fr/codes/texte_lc/LEGITEXT000006069414/) — L113-9 software, L131-3 assignments, L611-7 employee inventions.
- [EPO](https://www.epo.org/) — European patents, Unitary Patent, Guidelines for Examination, fees.
- [Unified Patent Court](https://www.unifiedpatentcourt.org/) — participating states, opt-out, case law.
- [EUIPO](https://www.euipo.europa.eu/) — EU trademarks and designs, fees calculator, Academy.
- [WIPO](https://www.wipo.int/) — PCT, Madrid (trademarks), Hague (designs), Nice classification.
- [AFNIC](https://www.afnic.fr/) — .fr registry rules, accredited registrars, Syreli disputes.
- [Secret des affaires, entreprendre.service-public.gouv.fr](https://entreprendre.service-public.gouv.fr/vosdroits/F37434) — loi 2018 trade-secret protection in plain language.
- [SPDX License List](https://spdx.org/licenses/) — canonical license identifiers.
- [REUSE specification](https://reuse.software/) — machine-readable copyright and license info per file.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Patent prior art and FTO | [Espacenet](https://worldwide.espacenet.com/) | Free (EPO); 150M+ documents, CPC search, legal status |
| Patent search (alternative) | [Google Patents](https://patents.google.com/) | Free; full text, citations, quick novelty pass |
| EP application status and file | [European Patent Register](https://register.epo.org/) | Free; claims, oppositions, unitary effect status |
| French IP data | [data.inpi.fr](https://data.inpi.fr/) | Free; French marks, patents, designs, companies |
| EU-wide trademark search | [TMview](https://www.tmdn.org/tmview/) | Free; all EU and many foreign offices |
| Goods/services wording | [TMclass](https://euipo.europa.eu/ec2/) | Free; accepted Nice terms |
| SPDX headers lint | [reuse-tool](https://github.com/fsfe/reuse-tool) | GPL-3.0 and others (REUSE compliant); `reuse lint`, `reuse annotate` |
| License scanning | [ScanCode Toolkit](https://github.com/aboutcode-org/scancode-toolkit) | Apache-2.0 code; detects licenses and copyrights in sources |
| License compliance server | [FOSSology](https://github.com/fossology/fossology) | GPL-2.0; team review of scan results |
| Compliance pipeline | [ORT](https://github.com/oss-review-toolkit/ort) | Apache-2.0; dependency analysis, policy rules, notices |
| SBOM generation | [syft](https://github.com/anchore/syft) | Apache-2.0; SPDX and CycloneDX output |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

No mature official MCP server for INPI, EPO (Espacenet/OPS), EUIPO or AFNIC as of Nov 2026; use their web search or the EPO OPS REST API. For license scans, run `reuse`, `scancode` or `syft` via shell.

## Learning (books, courses, guides)
- [EUIPO Academy](https://www.euipo.europa.eu/en/academy) — free courses on trademarks and designs.
- [EPO e-learning](https://www.epo.org/en/learning) — patent basics, searching, drafting, UPC.
- [choosealicense.com](https://choosealicense.com/) — plain comparison of open-source licenses.
- [OSI approved licenses](https://opensource.org/licenses) — the canonical list of open-source licenses and their texts.

## Quick references and cheat sheets
- [Nice classification (WIPO)](https://www.wipo.int/classifications/nice/en/) — class headings and explanatory notes.
- [code.gouv.fr](https://code.gouv.fr/) — French public-sector open-source policy and the licenses accepted for administrations' code.
- [Unified Patent Court, opt-out](https://www.unifiedpatentcourt.org/en/registry/opt-out) — check whether a patent is opted out.

## Communities / where experts answer
- [CNCPI](https://www.cncpi.fr/) — directory of French conseils en propriété industrielle.
- [OpenChain Project](https://www.openchainproject.org/) — ISO/IEC 5230 open-source compliance programs community.
- [Open Source Stack Exchange](https://opensource.stackexchange.com/) — licensing compatibility questions.
