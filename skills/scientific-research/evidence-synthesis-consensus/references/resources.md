# Evidence Synthesis and Consensus: resources

Selection rule: methodology bodies and official assessment agencies first; free and open source preferred; paid tools only when they are the field standard, marked (paid).

## Official docs and standards
- [Cochrane Handbook for Systematic Reviews of Interventions](https://training.cochrane.org/handbook) — v6.5 (2024, 6.5.1 corrections 2025); heterogeneity ch. 10, reporting bias ch. 13, GRADE ch. 14
- [Cochrane Rapid Reviews Methods Group](https://methods.cochrane.org/rapidreviews/cochrane-rr-methods) — guidance for rapid reviews (Garritty et al., BMJ 2024;384:e076335)
- [GRADE Working Group](https://www.gradeworkinggroup.org/) — certainty of evidence; Core GRADE series in The BMJ (2025)
- [GRADE Handbook](https://gdt.gradepro.org/app/handbook/handbook.html) — rating domains, summary of findings tables
- [PRISMA 2020](https://www.prisma-statement.org/) — reporting of systematic reviews and flow diagrams
- [AMSTAR 2 (Shea et al., BMJ 2017)](https://doi.org/10.1136/bmj.j4008) — appraising the quality of a systematic review
- [Risk of bias tools (RoB 2, ROBINS-I v2)](https://www.riskofbias.info/) — official tools and guidance
- [JBI Manual for Evidence Synthesis](https://jbi-global-wiki.refined.site/space/MANUAL) — umbrella, scoping and prevalence reviews
- [Campbell Collaboration](https://www.campbellcollaboration.org/) — systematic reviews in social policy, education, crime
- [IPCC reports](https://www.ipcc.ch/reports/) — climate assessment (AR6 cycle complete; AR7 in progress, verify current)
- [WHO guidelines](https://www.who.int/publications/who-guidelines) — global health guidance with GRADE
- [HAS recommandations](https://www.has-sante.fr/) — French health guidelines and evaluations
- [ANSES avis et rapports](https://www.anses.fr/fr/content/avis-et-rapports-de-lanses) — French food, environment and occupational risk opinions
- [EFSA Journal](https://efsa.onlinelibrary.wiley.com/journal/18314732) — EU scientific opinions on food and feed safety
- [Académie des sciences](https://www.academie-sciences.fr/) — French academy reports and opinions
- [NASEM consensus studies](https://nap.nationalacademies.org/) — US National Academies reports, free PDFs
- [Cochrane Rapid Reviews Methods Group guidance](https://methods.cochrane.org/rapidreviews/cochrane-rr-methods) (Garritty et al., BMJ 2024;384:e076335) — screening: 20% dual, second reviewer on all excluded abstracts and full texts

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Find systematic reviews fast | [Epistemonikos](https://www.epistemonikos.org/) | Free; database of systematic reviews and the studies they include |
| Cochrane reviews | [Cochrane Library](https://www.cochranelibrary.com/) | Abstracts and plain-language summaries free; full text free in many countries |
| Biomedical search | [PubMed](https://pubmed.ncbi.nlm.nih.gov/) | Free; "Systematic review" filter, MeSH |
| Open scholarly graph | [OpenAlex](https://openalex.org/) | Free, CC0 data; all disciplines, API |
| Review registrations | [PROSPERO](https://www.crd.york.ac.uk/prospero/) | Free; check a review was pre-registered |
| Screening (ML-assisted) | [ASReview](https://github.com/asreview/asreview) | Apache-2.0; active-learning title/abstract screening |
| Meta-analysis in R | [metafor](https://github.com/wviechtb/metafor), [meta](https://github.com/guido-s/meta) | GPL; random effects, funnel plots, Egger test, prediction intervals |
| Meta-analysis GUI | [JASP](https://jasp-stats.org/) | AGPL-3.0; point-and-click meta-analysis module |
| GRADE tables | [GRADEpro GDT](https://www.gradepro.org/) | Free for non-commercial use; summary of findings tables |
| Retraction check | [Retraction Watch Database](https://retractiondatabase.org/) | Free; via Crossref |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| PubMed search and abstracts | [pubmed-mcp-server](https://github.com/cyanheads/pubmed-mcp-server) | Community, Apache-2.0; NCBI E-utilities; read-only |

No mature MCP server for Cochrane, Epistemonikos or GRADE; use their websites or the OpenAlex API. Treat results as leads.

## Learning
- [Cochrane Interactive Learning](https://training.cochrane.org/interactivelearning) — modules on reviews and meta-analysis (some free)
- [Doing Meta-Analysis in R (Harrer et al.)](https://bookdown.org/MathiasHarrer/Doing_Meta_Analysis_in_R/) — free online book
- [Ioannidis, The mass production of redundant, misleading meta-analyses (Milbank Q 2016)](https://doi.org/10.1111/1468-0009.12210) — why quality checks matter
- [Open Science Collaboration, Science 2015](https://doi.org/10.1126/science.aac4716) — replication rates in psychology

## Quick references
- [Lynas et al. 2021, climate consensus > 99%](https://doi.org/10.1088/1748-9326/ac2966) — quantitative consensus method example
- [SWiM guideline](https://doi.org/10.1136/bmj.l6890) — narrative synthesis without meta-analysis

## Communities
- [Cochrane France](https://france.cochrane.org/) — French Cochrane centre, training and resources
- [Evidence Synthesis Hackathon](https://www.eshackathon.org/) — open-source tools for reviewers
