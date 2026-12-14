# Experimental Design: resources

Selection rule: standards bodies, regulators and reporting-guideline groups first; free and open source preferred; paid tools only when they are the field standard, marked (paid).

## Official docs and standards
- [NIST/SEMATECH e-Handbook of Statistical Methods, ch. 5 (Process improvement / DOE)](https://www.itl.nist.gov/div898/handbook/pri/pri.htm) — factorial, fractional factorial, response surface
- [JCGM 100 (GUM)](https://www.bipm.org/en/committees/jc/jcgm/publications) — expressing measurement uncertainty
- [EQUATOR Network](https://www.equator-network.org/) — reporting guidelines by study type
- [CONSORT and SPIRIT 2025](https://www.consort-spirit.org/) — randomised trials and trial protocols
- [ARRIVE 2.0](https://arriveguidelines.org/) — reporting animal research
- [Loi Jardé, recherches impliquant la personne humaine (ministère de la Santé)](https://sante.gouv.fr/systeme-de-sante/innovation-et-recherche/l-encadrement-des-recherches-impliquant-la-personne-humaine/) — RIPH categories and CPP (verify current)
- [CNIL, méthodologie de référence MR-001](https://www.cnil.fr/fr/methodologie-de-reference-mr-001-recherches-sante-avec-recueil-du-consentement) — health research data; MR-001 and MR-003 updated May 2026, MR-004 linked from the same section
- [EU Clinical Trials Regulation and CTIS (EMA)](https://www.ema.europa.eu/en/human-regulatory-overview/research-development/clinical-trials-human-medicines/clinical-trials-information-system) — drug trial submissions
- [Expérimentation animale (ministère de l'Enseignement supérieur et de la Recherche)](https://www.enseignementsup-recherche.gouv.fr/fr/demande-d-autorisation-de-projets-87217) — project authorisation after CEEA opinion, ESR-Projets and APAFiS
- [NC3Rs](https://nc3rs.org.uk/) — 3Rs guidance and the Experimental Design Assistant
- [ICMJE clinical trial registration](https://www.icmje.org/recommendations/browse/publishing-and-editorial-issues/clinical-trial-registration.html) — register before enrolment
- [ICMJE: clinical trial registration](https://www.icmje.org/recommendations/browse/publishing-and-editorial-issues/clinical-trial-registration.html) — accepted registries (WHO ICTRP primary registries or ClinicalTrials.gov), timing

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Power analysis (GUI) | [G*Power](https://www.psychologie.hhu.de/arbeitsgruppen/allgemeine-psychologie-und-arbeitspsychologie/gpower) | Free (closed source); t, F, chi-square, regression |
| Power analysis (Python) | [statsmodels](https://github.com/statsmodels/statsmodels) | BSD-3-Clause; `statsmodels.stats.power` |
| Power analysis (R) | [pwr](https://cran.r-project.org/package=pwr) | GPL; Cohen's methods; simulate for complex designs |
| Design of experiments (Python) | [pyDOE](https://github.com/pydoe/pydoe) | BSD-3-Clause; factorial, fractional, CCD, Box-Behnken, LHS |
| Design of experiments (R) | [FrF2](https://cran.r-project.org/package=FrF2), [rsm](https://cran.r-project.org/package=rsm) | GPL; fractional factorials, response surfaces |
| DOE suites | JMP, Minitab, Design-Expert | (paid); industry standard GUIs |
| Pre-registration | [OSF Registries](https://osf.io/registries), [AsPredicted](https://aspredicted.org/) | Free |
| Electronic lab notebook | [eLabFTW](https://www.elabftw.net/) | AGPL-3.0; self-hosted ELN |
| Data management plan | [DMP OPIDoR](https://dmp.opidor.fr/) | Free; French DMP templates (ANR, Horizon Europe) |
| Data repository | [Recherche Data Gouv](https://recherche.data.gouv.fr/), [Zenodo](https://zenodo.org/) | Free; DOIs for datasets |

## MCP servers
None mature for experimental design or power analysis as of Dec 2026; run statsmodels or R via the shell (see `mcp-servers` before installing any).

## Learning
- *Statistics for Experimenters* (Box, Hunter and Hunter) — classic DOE text
- *Design and Analysis of Experiments* (Montgomery) — engineering DOE reference
- [Lakens, Improving Your Statistical Inferences](https://lakens.github.io/statistical_inferences/) — free book; power, SESOI, equivalence, pre-registration
- [Lakens, Sample Size Justification (Collabra 2022)](https://doi.org/10.1525/collabra.33267) — six ways to justify n

## Quick references
- [NC3Rs Experimental Design Assistant](https://eda.nc3rs.org.uk/) — free tool to check animal study designs
- [Registered Reports (COS)](https://www.cos.io/initiatives/registered-reports) — journals offering peer review before data

## Communities
- [Cross Validated (Stack Exchange)](https://stats.stackexchange.com/) — statistics and design questions
- [ReproducibiliTea](https://reproducibilitea.org/) — open-science journal clubs, including French chapters
