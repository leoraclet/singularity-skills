# Electrical Safety: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [IEC 62368-1:2023 (IEC webstore)](https://webstore.iec.ch/publication/69308): AV/ICT product safety, energy source classes ES1-ES3, safeguards (paid). Check the current EN edition and OJEU harmonised status.
- [IEC 61340-5-1:2024 (IEC webstore)](https://webstore.iec.ch/publication/74748): ESD control program requirements (paid).
- [ESD Association standards](https://www.esda.org/standards/): ANSI/ESD S20.20 and test methods.
- IEC 61010-1 and IEC 61010-2-030/031 (IEC webstore, paid): measurement equipment safety, CAT ratings, probes.
- IEC 60479-1 (IEC webstore, paid): effects of current on the human body.
- [Low Voltage Directive 2014/35/EU (EUR-Lex)](https://eur-lex.europa.eu/eli/dir/2014/35/oj) and [EU LVD page](https://single-market-economy.ec.europa.eu/sectors/electrical-and-electronic-engineering-industries-eei/low-voltage-directive-lvd_en): scope, harmonised standards list.
- [General Product Safety Regulation (EU) 2023/988](https://eur-lex.europa.eu/eli/reg/2023/988/oj): consumer products outside the LVD voltage range.
- [Consuel](https://www.consuel.com/): attestation de conformité, forms for particuliers, NF C 15-100 edition updates; [InfoConsuel April 2026](https://actualites.consuel.com/wp-content/uploads/2026/03/INFOCONSUEL-EVOLUTION-NFC15_100-AVRIL2026-WEB.pdf) on the new series applied by default.
- [Service-public: diagnostic électricité](https://www.service-public.gouv.fr/particuliers/vosdroits/F18692): when a diagnostic is required for sale or rental.
- [Enedis](https://www.enedis.fr/): connection (raccordement), meter, and network-side work.
- NF C 15-100 series and NF C 18-510 (AFNOR boutique, paid); Code de l'énergie art. D342-18 and following on legifrance.gouv.fr (site blocks scripted checks).

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Absence of voltage test (France) | VAT to EN 61243-3 | Paid hardware; the professional proof-of-dead tool |
| Live measurement on installations | CAT III 600 V / CAT IV DMM with fused, shrouded leads | Paid; check the whole chain's rating |
| Floating measurements | Rated differential probe or isolated-channel scope | Paid; never lift the scope earth |
| Bench supply for mains DUTs | Isolation transformer + RCD + series lamp or variac after it | Paid hardware |
| ESD workstation check | Wrist strap / footwear tester, surface resistance meter | Paid; daily strap test |
| Installation tests | Multifunction installation tester (insulation, earth loop, RCD trip) | Paid; electrician-grade |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

No mature MCP server as of Nov 2026 for electrical safety checks, standards lookup, or installation testers; read the standard and the instrument's own software exports.

## Learning (books, courses, guides)
- [INRS, risques électriques](https://www.inrs.fr/risques/electriques/ce-qu-il-faut-retenir.html): French official prevention body; hazards, habilitation, consignation.
- [Promotelec](https://www.promotelec.com/): French guides to NF C 15-100 home installations for owners.
- [Fluke, multimeter safety and CAT ratings](https://www.fluke.com/en-us/learn/blog/safety/multimeter-safety): plain explanation of measurement categories.
- [HSE, electricity at work](https://www.hse.gov.uk/electricity/): UK regulator guidance on safe isolation and live work.
- Horowitz and Hill, The Art of Electronics, 3rd ed.: mains wiring, fusing, and isolation sections.

## Quick references
- ELV: 50 V AC rms / 120 V ripple-free DC. ES1: 60 V DC, 30 V rms / 42.4 V peak.
- Body current: 0.5 mA perception, ~10 mA let-go, 30 mA RCD.
- CAT II sockets, CAT III distribution, CAT IV origin.
- Insulation resistance on 230 V circuits: ≥ 1 MΩ at 500 V DC (verify applicable limit).

## Communities / where experts answer
- [Electrical Engineering Stack Exchange](https://electronics.stackexchange.com/): product safety and isolation design questions.
- [Home Improvement Stack Exchange](https://diy.stackexchange.com/): home wiring (mostly US NEC; check French rules separately).
- [Forums Futura-Sciences, électronique](https://forums.futura-sciences.com/electronique/): French-language electronics and installation questions.
- [EEVblog forum](https://www.eevblog.com/forum/): test equipment safety and teardown discussions.
