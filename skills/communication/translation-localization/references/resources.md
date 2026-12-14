# Translation and Localization: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [ISO 17100:2015 Translation services](https://www.iso.org/standard/59149.html) — process, competences, mandatory revision; second edition in development (check current).
- [ISO 18587:2017 Post-editing of MT output](https://www.iso.org/standard/62970.html) — full post-editing requirements; revision in development (check current).
- [MQM typology and scoring models](https://themqm.org/) — error dimensions, severities, scoring.
- [OASIS XLIFF 2.1](https://docs.oasis-open.org/xliff/xliff-core/v2.1/xliff-core-v2.1.html) — bilingual exchange format.
- [Service-public: trouver un traducteur agréé](https://www.service-public.gouv.fr/particuliers/vosdroits/F12956) — sworn translators in France.
- [Service-public: légalisation ou apostille](https://www.service-public.gouv.fr/particuliers/vosdroits/F1400) — current authority and procedure.
- [Notaires de France: apostille et légalisation](https://www.notaires.fr/fr/article/apostille-legalisation-explications) — notariat's role since 2025.
- [e-Justice: legal translators and interpreters](https://e-justice.europa.eu/topics/find-legal-professional/legal-translators-interpreters/fr_fr) — court lists across the EU.
- [CNIL](https://www.cnil.fr/) — GDPR guidance relevant to sending personal data to MT services.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Desktop CAT tool | [OmegaT](https://omegat.org/) | GPL-3.0; TM, glossary, MT plugins, team projects ([docs](https://omegat.readthedocs.io/)) |
| Agency CAT standard | [Trados Studio](https://www.trados.com/), [memoQ](https://www.memoq.com/) | (paid); most agencies exchange these packages |
| Cloud TMS | [Phrase](https://phrase.com/) | (paid); TMS plus software strings |
| Software localization | [Weblate](https://weblate.org/) | GPL-3.0, self-hostable; [Crowdin](https://crowdin.com/) (paid) |
| Format conversion, QA | [Okapi Framework](https://okapiframework.org/), [Translate Toolkit](https://github.com/translate/translate) | Apache-2.0 / GPL-3.0 |
| MT | [DeepL](https://www.deepl.com/) | Free tier; Pro has no-retention terms (check current) |
| MT quality estimation | [COMET](https://github.com/Unbabel/COMET) | Apache-2.0; compares systems, not a certificate |
| Grammar check FR/EN | [LanguageTool](https://languagetool.org/) | LGPL-2.1 core, self-hostable |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

None mature for professional translation workflows as of this review; MT provider APIs called from a script are simpler and auditable. Never send confidential text through an unvetted server.

## Learning (books, courses, guides)
- [SFT: enquête sur les pratiques professionnelles 2022](https://www.sft.fr/docs/2024164729_sft-2022-enquete-traduction.pdf) — French market practices and rates.
- [SFT (Société française des traducteurs)](https://www.sft.fr/) — guides, model contracts, rate references, AI position paper.
- [GALA](https://www.gala-global.org/) — localization industry resources.
- [OmegaT user manual](https://omegat.readthedocs.io/) — practical CAT workflow.

## Quick references
- [IATE](https://iate.europa.eu/) — EU multilingual termbase.
- [Termium Plus](https://www.btb.termiumplus.gc.ca/) — Canadian government termbase (EN/FR/ES).
- [FranceTerme](https://www.culture.fr/franceterme) — official French terms.
- [CLDR](https://cldr.unicode.org/) — locale formats (dates, numbers, plurals).

## Communities / where experts answer
- [ProZ.com KudoZ and forums](https://www.proz.com/) — terminology questions, CAT tool support.
- [ATLF](https://www.atlf.org/) — French literary translators' association.
