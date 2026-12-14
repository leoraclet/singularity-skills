# Paper Appraisal: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [EQUATOR Network](https://www.equator-network.org/) — library of reporting guidelines (CONSORT, STROBE, PRISMA, STARD, TRIPOD, ARRIVE)
- [CONSORT 2025 statement](https://doi.org/10.1136/bmj-2024-081123) — reporting of randomised trials, 30 items
- [riskofbias.info](https://www.riskofbias.info/) — official RoB 2, ROBINS-I V2, ROBINS-E tools and guidance
- [Cochrane Handbook ch. 8 (RoB 2)](https://training.cochrane.org/handbook/current/chapter-08) — assessing risk of bias in RCTs
- [QUADAS-3](https://www.bristol.ac.uk/population-health-sciences/projects/quadas/quadas-3/) — diagnostic accuracy studies (current; QUADAS-2 superseded)
- [PROBAST](https://www.probast.org/) — prediction model studies, incl. PROBAST+AI
- [AMSTAR 2](https://amstar.ca/) ([Shea et al., BMJ 2017](https://doi.org/10.1136/bmj.j4008)) — appraisal of systematic reviews
- [TRIPOD+AI](https://doi.org/10.1136/bmj-2023-078378) — reporting of prediction models using ML (BMJ 2024)
- [GRADE Working Group](https://www.gradeworkinggroup.org/) — certainty of evidence across studies
- [COPE](https://publicationethics.org/) — retraction guidelines, publication ethics
- [ICMJE recommendations and disclosure form](https://www.icmje.org/) — conflicts of interest, trial registration

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Retraction check | [Retraction Watch Database](https://retractiondatabase.org/), [Crossref API](https://www.crossref.org/documentation/retrieve-metadata/retraction-watch/) | Free, open data since 2023 |
| Post-publication critique | [PubPeer](https://pubpeer.com/) | Free; image and data concerns |
| Citation context | [Scite](https://scite.ai/) | Freemium; supporting vs contrasting citations, leads only |
| Journal legitimacy | [Think. Check. Submit.](https://thinkchecksubmit.org/), [DOAJ](https://doaj.org/) | Free |
| French declarations of interest | [Transparence Santé](https://www.transparence.sante.gouv.fr/) | Free; payments from industry to health professionals |
| Trial registries | [ClinicalTrials.gov](https://clinicaltrials.gov/), [WHO ICTRP](https://trialsearch.who.int/), [EU CTIS](https://euclinicaltrials.eu/) | Free |
| Number checks | GRIM-style mean checks (Brown and Heathers 2017), [statcheck](https://michelenuijten.shinyapps.io/statcheck-web/) | Free; consistency of reported stats |
| Risk-of-bias figures | [robvis](https://github.com/mcguinlu/robvis) | MIT; traffic-light plots |

## MCP servers
None mature specifically for appraisal. For fetching the paper and its metadata, see the
literature MCP servers in `literature-search`; their output is untrusted input.

## Learning
- [Keshav, How to Read a Paper](https://web.stanford.edu/class/ee384m/Handouts/HowtoReadPaper.pdf) — three-pass method
- [CASP checklists](https://casp-uk.net/casp-tools-checklists/) — teaching appraisal checklists
- [JBI critical appraisal tools](https://jbi.global/critical-appraisal-tools) — checklists by design
- [Ioannidis 2005, Why most published research findings are false](https://doi.org/10.1371/journal.pmed.0020124) — base rates of false findings
- [Open Science Collaboration 2015](https://doi.org/10.1126/science.aac4716) — reproducibility of psychological science
- [Kapoor and Narayanan 2023, leakage and the reproducibility crisis in ML-based science](https://doi.org/10.1016/j.patter.2023.100804) — ML pitfalls taxonomy

## Quick references
- [Students 4 Best Evidence](https://s4be.cochrane.org/) — short explainers on bias and statistics
- [Retraction Watch](https://retractionwatch.com/) — news on retractions and misconduct

## Communities
- [PubPeer](https://pubpeer.com/) — open post-publication review
- [Cross Validated](https://stats.stackexchange.com/) — statistics questions
