# Hiring and Interviewing: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [CNIL, guide du recrutement](https://www.cnil.fr/fr/le-guide-du-recrutement) — what you may collect, inform, keep; vivier rules.
- [CNIL, référentiel durées de conservation RH (April 2026, PDF)](https://www.cnil.fr/sites/default/files/2026-04/referentiel_durees_de_conservation_gestion_des_ressources_humaines.pdf) — retention periods per HR processing, including recruitment.
- [CNIL, limiter la conservation des données](https://www.cnil.fr/fr/limiter-la-conservation-des-donnees) — active base vs intermediate archive vs deletion.
- [Directive (EU) 2023/970 on pay transparency](https://eur-lex.europa.eu/eli/dir/2023/970/oj) — art. 5 pay information before interview, ban on pay-history questions.
- [Transparence des salaires, info.gouv.fr](https://www.info.gouv.fr/actualite/transparence-des-salaires-regles-et-evolutions-prevues) — French transposition bill status (403 to bots; open in a browser).
- [Ministère du Travail](https://travail-emploi.gouv.fr/) — recruitment, non-discrimination, equality index pages.
- [Défenseur des droits](https://www.defenseurdesdroits.fr/) — discrimination in hiring: guides for recruiters, complaints.
- [Légifrance, Code du travail](https://www.legifrance.gouv.fr/) — L1132-1 (discrimination), L1221-6 to L1221-9 (recruitment methods), L5331-1 to L5331-4 (job ads).

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Self-hosted ATS | [OpenCATS](https://github.com/opencats/OpenCATS) | Open source (custom licence), active; basic pipeline and resume search |
| Hosted ATS with GDPR purge | [Recruitee](https://www.recruitee.com/), [Welcome Kit](https://www.welcomekit.co/) | (paid); retention rules, scorecards, hidden feedback before debrief |
| Free job posting | [France Travail](https://www.francetravail.fr/), [APEC](https://www.apec.fr/) | Free; APEC for cadres and young graduates (APEC 403 to bots) |
| Employer branding / posting | [Welcome to the Jungle](https://www.welcometothejungle.com/) | (paid); startup and tech audience |
| Freelance sourcing | [Free-Work](https://www.free-work.com/) | Free job board for IT freelancers and contractors |
| Technical interview practice benchmark | [interviewing.io](https://interviewing.io/) | Data and write-ups on what technical interviews measure |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

None mature as of Nov 2026 for French job boards or the ATS above; use their exports or REST APIs. Never feed candidate data to an unvetted server (GDPR).

## Learning (books, courses, guides)
- [re:Work (Google), structured interviewing](https://rework.withgoogle.com/) — question banks, anchored rating scales, interviewer training.
- [US OPM, structured interviews guide](https://www.opm.gov/policy-data-oversight/assessment-and-selection/structured-interviews/) — public-domain method for building questions and benchmarks.
- Sackett, Zhang, Berry, Lievens (2022), "Revisiting meta-analytic estimates of validity in personnel selection", Journal of Applied Psychology — current validity ranking of selection methods.
- Geoff Smart and Randy Street, *Who* (book) — scorecard-driven hiring method.

## Quick references and cheat sheets
- Interview question audit: every question maps to one scorecard competency and none touch a prohibited criterion (L1132-1 list).
- Retention: vivier at most 2 years after last contact, candidate informed (CNIL).

## Communities / where experts answer
- [Parlons RH](https://www.parlonsrh.com/) — French HR practitioners' articles and resources.
- [r/humanresources](https://www.reddit.com/r/humanresources/) — practitioner Q&A (mostly US law; adapt).
