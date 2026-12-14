# Language variants beyond French and English

Open when choosing a target variant for a market, or reviewing content written in one variant
for another. French: `french-language-variants`. English: `english-language-variants`.
Tags follow BCP 47 (language-script-region). These are the differences that most often break
content; always confirm with an in-market reviewer.

## Contents
- Choosing a variant
- Spanish
- Portuguese
- German
- Chinese
- Arabic
- Dutch
- Other pairs that matter

## Choosing a variant

1. Largest or priority market wins when you can afford only one (Spanish: Mexico or a neutral
   LatAm variant usually reaches more users than Spain; Portuguese: Brazil far outnumbers Portugal).
2. Legal, government, medical and retail content needs the exact market variant.
3. A "neutral" variant (español neutro, international Arabic MSA) is acceptable for software UI
   and documentation; it is weak for marketing.
4. Never mix variants in one product (pronouns, vocabulary and spelling must stay consistent).

## Spanish

| Point | es-ES (Spain) | es-MX and Latin America (`es-419` for the region) |
|---|---|---|
| Plural "you" | `vosotros` (informal), `ustedes` (formal) | `ustedes` for both |
| Singular "you" | `tú` common, even in business | `usted` more common in business; `vos` in AR, UY, parts of Central America |
| Vocabulary | ordenador, móvil, coche, zumo, coger (neutral) | computadora, celular, carro or auto, jugo; avoid `coger` (vulgar in MX, AR) |
| Past tense | Present perfect for today's events (he comido) | Simple past (comí) |
| Numbers | Decimal comma, period or space grouping | MX uses decimal point; many South American countries use comma (check per country via CLDR) |
| Spelling | Same RAE/ASALE norms | Same; local words, not spelling, differ |

## Portuguese

| Point | pt-PT (Portugal, also Angola, Mozambique by tradition) | pt-BR (Brazil) |
|---|---|---|
| "You" | `tu` informal; formal via third person (o senhor, a senhora, or verb only) | `você` everywhere; `tu` regional |
| Clitic placement | After the verb: diga-me | Before the verb: me diga |
| Progressive | estou a fazer | estou fazendo |
| Vocabulary | ecrã, telemóvel, autocarro, utilizador, ficheiro | tela, celular, ônibus, usuário, arquivo |
| Spelling | 1990 Orthographic Agreement in force, but residual differences (facto vs fato, receção vs recepção) | 1990 Agreement in force |

A pt-BR text read in Portugal feels foreign and informal; the reverse feels stiff. Translate separately for consumer content.

## German

| Point | de-DE | de-AT (Austria) | de-CH (Switzerland) |
|---|---|---|---|
| ß | Used | Used | **Not used**: write ss (Strasse, Grösse) |
| Vocabulary | Januar, Tomate, Kartoffel, Abitur | Jänner, Paradeiser, Erdäpfel, Matura | Velo (bike), Natel (mobile, dated), parkieren |
| Numbers | 1.234,56 | 1.234,56 (space also seen) | 1'234.56 with apostrophe grouping, decimal point for money |
| Quotation marks | „…" | „…" or »…« | «…» |
| Address | `Sie` in business; `du` spreading in tech and startups | Same, titles (Mag., Dipl.-Ing.) used more | Same; four official languages, so offer FR and IT too |

## Chinese

| Point | Mainland China (zh-Hans-CN), Singapore (zh-Hans-SG) | Taiwan (zh-Hant-TW) | Hong Kong, Macau (zh-Hant-HK) |
|---|---|---|---|
| Script | Simplified | Traditional | Traditional |
| Tech vocabulary | 软件, 网络, 信息, 视频 | 軟體, 網路, 資訊, 影片 | 軟件, 網絡, 資訊, 視頻 (mixed) |
| Spoken base | Mandarin (Putonghua) | Mandarin | Cantonese spoken; written Standard Chinese plus colloquial Cantonese in ads |
| Use `zh-Hans`/`zh-Hant` tags | Script decides glyphs and fonts; region decides vocabulary | | |

Simplified-to-Traditional conversion by tool (OpenCC) changes characters but not vocabulary;
review every converted text. Taiwan-vs-mainland political terms (country names, maps) are
sensitive in both directions.

## Arabic

- **Modern Standard Arabic (MSA, `ar`)** is the written standard for documents, UI, news and
  formal content across the Arab world.
- **Dialects** (Egyptian, Levantine, Gulf, Maghrebi, Iraqi...) dominate speech, social media
  and casual marketing; Maghrebi is hard for Gulf readers and vice versa. Use dialect only for
  a single-market campaign with a local writer.
- Digits: Eastern Arabic-Indic digits (٠١٢٣) common in Egypt and the Gulf; Western digits
  (0123) standard in the Maghreb. Persian and Urdu use another digit set (۰۱۲۳). Let CLDR
  locale data choose (`ar-EG` vs `ar-MA`).
- Grammatical gender and dual number: UI strings addressing the user need gender-neutral
  phrasing or gendered variants; plurals have six CLDR categories.

## Dutch

| Point | nl-NL (Netherlands) | nl-BE (Flanders) |
|---|---|---|
| "You" | `je`/`jij` widely in business and brands | `u` more common in formal contexts; `ge`/`gij` in speech |
| Vocabulary | pinnen (pay by card), mobiel, rijbewijs | bancontact or betalen met de kaart, gsm, rijbewijs; some French loans |
| Tone | Very direct | Somewhat more formal and indirect |
| Spelling | Same official Woordenlijst (Groene Boekje) | Same |

Belgium is trilingual (Dutch, French, German): federal and Brussels content needs at least nl and fr.

## Other pairs that matter

| Language | Variants | Key point |
|---|---|---|
| Norwegian | Bokmål (`nb`), Nynorsk (`nn`) | Two written standards; public bodies must use both; `no` is a macrolanguage tag |
| Serbian | Cyrillic (`sr-Cyrl`), Latin (`sr-Latn`) | Same language, two scripts; ask which |
| Malay and Indonesian | `ms` (MY, BN, SG), `id` (ID) | Close but not interchangeable in vocabulary and spelling |
| Hindi and Urdu | `hi` (Devanagari), `ur` (Perso-Arabic, RTL) | Spoken overlap; scripts and formal vocabulary differ |
| Italian | `it-IT`, `it-CH` | Swiss Italian uses Swiss number formats and some local terms |
| Korean | `ko-KR` | North Korean usage differs; target South Korean norms |
| Swahili | `sw-KE`, `sw-TZ` | Tanzanian Swahili more standardized; vocabulary differs |
| Russian and Ukrainian | `ru`, `uk` | Separate languages; never serve Russian to Ukrainian users as a default; place names follow Ukrainian spelling (Kyiv) |
| Persian | `fa-IR`, Dari `fa-AF` (`prs`), Tajik `tg` (Cyrillic) | Same base language, different scripts and vocabulary |
