# Scientific Fact-Checking: resources

Selection rule: fact-checkers bound by the IFCN or EFCSN codes and primary scientific sources first; free tools preferred; paid only when standard, marked (paid).

## Official docs and standards
- [IFCN Code of Principles](https://ifcncodeofprinciples.poynter.org/) — standards and list of verified signatories
- [EFCSN](https://efcsn.com/) — European Fact-Checking Standards Network, members and code
- [The Debunking Handbook 2020](https://doi.org/10.17910/b7.1182) — truth sandwich, backfire evidence, prebunking (Lewandowsky et al.)
- [EU register of nutrition and health claims](https://food.ec.europa.eu/food-safety/labelling-and-nutrition/nutrition-and-health-claims/eu-register-health-claims_en) — authorised food health claims (Reg. 1924/2006); disease-prevention claims on food prohibited by Reg. 1169/2011 art. 7(3) ([EUR-Lex](https://eur-lex.europa.eu/eli/reg/2011/1169/oj))
- [SignalConso (DGCCRF)](https://signal.conso.gouv.fr/) — report misleading commercial claims in France
- [Think. Check. Submit.](https://thinkchecksubmit.org/) — criteria to spot predatory journals

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Existing fact-checks | [Google Fact Check Explorer](https://toolbox.google.com/factcheck/explorer) | Free; ClaimReview search across outlets |
| Science claims reviewed by scientists | [Science Feedback](https://science.feedback.org/) | Free; health and climate claims, IFCN signatory |
| French fact-checks | [AFP Factuel](https://factuel.afp.com/), [Les Décodeurs](https://www.lemonde.fr/les-decodeurs/) | Free; French-language checks |
| Resolve a citation | [Crossref Search](https://search.crossref.org/), [OpenAlex](https://openalex.org/) | Free; does the reference exist, does the DOI match |
| Retractions and post-publication critique | [Retraction Watch Database](https://retractiondatabase.org/), [PubPeer](https://pubpeer.com/) | Free |
| Journal legitimacy | [DOAJ](https://doaj.org/) | Free; vetted open-access journals |
| Image and video provenance | [InVID-WeVerify plugin](https://weverify.eu/verification-plugin/), [TinEye](https://tineye.com/) | Free; keyframes, metadata, reverse search |
| Archive before it changes | [Wayback Machine](https://web.archive.org/), [archive.today](https://archive.ph/) | Free |
| Data to check numbers | [Our World in Data](https://ourworldindata.org/), [INSEE](https://www.insee.fr/), [Eurostat](https://ec.europa.eu/eurostat) | Free; follow to the original source |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Find the cited biomedical paper | [pubmed-mcp-server](https://github.com/cyanheads/pubmed-mcp-server) | Community, Apache-2.0; NCBI E-utilities; read-only |

No mature MCP server for fact-check databases; the [Google Fact Check Tools API](https://developers.google.com/fact-check/tools/api) works with curl and a free API key.

## Learning
- [Sumner et al., BMJ 2014](https://doi.org/10.1136/bmj.g7015) — exaggeration in health press releases
- [Wood and Porter, Political Behavior 2019](https://doi.org/10.1007/s11109-018-9443-y) — backfire effect rarely occurs
- [Calling Bullshit (Bergstrom and West)](https://www.callingbullshit.org/) — free course on data and graph tricks
- [First Draft / Information Futures Lab guides](https://firstdraftnews.org/) — verification techniques archive

## Quick references
- [Bad News game](https://www.getbadnews.com/) — prebunking through playing the techniques
- [Skeptical Science myths list](https://skepticalscience.com/argument.php) — climate claims with sources

## Communities
- [Skeptics Stack Exchange](https://skeptics.stackexchange.com/) — evidence-based checks of notable claims
- [GlobalFact (Poynter)](https://www.poynter.org/ifcn/) — international fact-checking community
