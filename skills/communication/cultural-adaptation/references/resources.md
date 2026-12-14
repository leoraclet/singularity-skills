# Cultural Adaptation: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [W3C Internationalization: personal names around the world](https://www.w3.org/International/questions/qa-personal-names) — name order, parts, form design.
- [W3C Internationalization articles](https://www.w3.org/International/) — language tags, site language negotiation, scripts.
- [W3C: choosing a language tag](https://www.w3.org/International/questions/qa-choosing-language-tags) — BCP 47 tags such as es-419, zh-Hant-TW.
- [Unicode CLDR](https://cldr.unicode.org/) — per-locale formats, calendars, week data, territory info.
- [W3C Japanese Text Layout (JLReq)](https://www.w3.org/TR/jlreq/) and [Arabic Layout (ALReq)](https://www.w3.org/TR/alreq/) — script-level layout rules.
- [UPU addressing solutions](https://www.upu.int/en/postal-solutions/programmes-services/addressing-solutions) — postal address standards (S42).
- [European Commission: adequacy decisions](https://commission.europa.eu/law/law-topic/data-protection/international-dimension-data-protection/adequacy-decisions_en) — current list of countries EU personal data may flow to freely (UK renewed Dec 2025; EU-Brazil Jan 2026; fetched 2026-11-30).
- [DigiChina: PIPL translation](https://digichina.stanford.edu/work/translation-personal-information-protection-law-of-the-peoples-republic-of-china-effective-nov-1-2021/) — China's Personal Information Protection Law, ch. III cross-border transfer routes (unofficial translation; Chinese text is authoritative).
- [State Council Gazette: Map Management Regulations (地图管理条例), 2016](https://www.gov.cn/gongbao/content/2016/content_2979707.htm) — map review and sovereignty rules for maps in China.
- [India: Criminal Law Amendment Act 1961](https://www.mahapolice.gov.in/uploads/acts_rules/TheCriminalLawAmendmentAct,1961.pdf) — s. 2(2) (added 1990): maps of India not conforming to Survey of India; check the current text on indiacode.nic.in.
- [EU Price Indication Directive 98/6/EC](https://eur-lex.europa.eu/eli/dir/1998/6/oj) and [Comparative Advertising Directive 2006/114/EC](https://eur-lex.europa.eu/eli/dir/2006/114/oj) — consolidated texts (EUR-Lex may block bots).

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Address formats per country | [libaddressinput](https://github.com/google/libaddressinput) | Apache-2.0; field order and required fields |
| Phone formats | [libphonenumber](https://github.com/google/libphonenumber) | Apache-2.0; parse, validate, format E.164 |
| Simplified and Traditional Chinese conversion | [OpenCC](https://github.com/BYVoid/OpenCC) | Apache-2.0; regional phrase sets; human review still required |
| Public holidays by country | [timeanddate holidays](https://www.timeanddate.com/holidays/) | Free; cross-check with official sources |
| Writing systems overview | [r12a script notes](https://r12a.github.io/scripts/) | Free; per-script typography and text issues |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

None mature for cultural review as of Nov 2026; cultural judgment needs an in-market human reviewer.

## Learning (books, courses, guides)
- [Erin Meyer, The Culture Map (2014)](https://erinmeyer.com/books/the-culture-map/) — eight relative scales for workplace communication.
- Edward T. Hall, *Beyond Culture* (1976) — origin of high- and low-context communication.
- B. McSweeney, "Hofstede's model of national cultural differences and their consequences" (Human Relations, 2002, [doi](https://doi.org/10.1177/0018726702551004)) — main critique of national-dimension models.
- [GLOBE project](https://globeproject.com/) — leadership and culture study across 60+ societies.
- [Microsoft Globalization documentation](https://learn.microsoft.com/en-us/globalization/) — culture and locale guidance for products.

## Quick references
- [language-variants-world.md](language-variants-world.md) — Spanish, Portuguese, German, Chinese, Arabic, Dutch and other variant pairs.
- [Hofstede Insights country comparison](https://www.hofstede-insights.com/) — use only as a starting hypothesis, never for individuals.

## Communities / where experts answer
- [GALA (Globalization and Localization Association)](https://www.gala-global.org/) — localization industry resources.
- [W3C www-international list](https://www.w3.org/International/) — i18n questions to W3C experts.
