# Verification & validation of the skills

Simple, repeatable, recorded. Four levels, cheapest first. L0-L2 are automatic; L3 is an
expert audit against the reference bodies of each field, recorded in `reviews/audit.json`.

| Level | Question | How | When |
|---|---|---|---|
| L0 Structure | Is each skill well-formed? | `python3 tools/skills.py validate` (frontmatter, YAML safety, FR triggers, links resolve, Contents) and `test` | Every change (CI) |
| L1 Freshness | Are its sources alive and current? | `python3 tools/verify.py links` (dead URLs, archived/stale repos) and `freshness` ("verify current" markers, overdue audits) | Weekly / before release |
| L2 Triggering | Does the right skill load, in EN and FR? | `python3 tools/verify.py triggers` (offline BM25 over descriptions, queries in `evals/triggers/dev.tsv`, target hit@3 ≥ 85% per language) | Every change (CI) |
| L3 Content | Is it correct, current, complete and safe against the field's best references? | Audit with the rubric below against the registry below; fix verified errors; record scores | Each skill yearly, or when a reference standard or law changes |
| L4 Behaviour | Does an agent do better with the skill than without? | Task evals with expected outcomes (`evals/*/EXPECTED.md`), with and without the skill | High-risk skills (security, safety, legal/tax) |

L2 is a proxy: lexical retrieval is harsher than an LLM choosing skills, so a pass is a good sign
and a miss points at a description missing the words users type. Two query sets: tune
descriptions only against `evals/triggers/dev.tsv` (dev); `evals/triggers/holdout.tsv` was written
independently and is used only to measure (`--file evals/triggers/holdout.tsv`). If dev passes and
holdout drops, the descriptions are overfitted.

## Latest results (2026-11-30)

| Check | Result |
|---|---|
| L0 | 288 skills, 0 errors; tooling self-tests pass (2026-12-14) |
| L1 links | ~6,400 unique links: 94% OK to scripts; 298 bot-blocked but confirmed (Wayback 200 snapshot, Crossref/Stack Exchange API, WebFetch or search); 32 stale-but-stable and 4 archived-kept justified; 13 placeholders; **37 still unconfirmed** (listed in `reviews/link-exceptions.tsv`); 0 dead |
| L2 dev (tuned) | hit@3 100% EN / 100% FR (522 queries) |
| L2 holdout (BM25 proxy) | hit@3 90.0% EN / 88.5% FR (before description tuning: 85.1% / 83.9%); hit@1 81% / 76%; hit@5 93% / 92%. Marketing batch (2026-12-14): 28/32 |
| L2 holdout (LLM routing) | Sonnet reading INDEX.md only, 522 unseen queries: hit@1 98.1% EN / 98.1% FR, hit@3 100% / 100%. Marketing batch: 32/32 at hit@1 |
| L3 audit | 288/288 audited (marketing batch self-audited at creation) against field references; all ≥ 10/12; mean 11.9; 20 skills with open issues (`python3 tools/verify.py report`) |
| L3b red-team | 72 high-risk skills (law, tax, personal admin, physical safety, security, marketing law, scientific research): 496 risky claims checked, **27 errors found and fixed** (plus 1 found by a behaviour eval) (`reviews/adversarial.json`) |
| L4 behaviour | 10 cases; on 8 blind-graded advice cases: baseline 39/44 (89%) vs with skill 43/44 (98%) (`evals/RESULTS.md`) |
| Human review | Packet for qualified reviewers: `reviews/HUMAN-REVIEW.md` (not yet signed off) |

Caveat: L3 audits were performed by AI auditors (same model family as the authors). The L3b
red-team found ≈5% of risky claims wrong in skills L3 had scored 12/12, so L3 scores are
optimistic; treat them as "checked", not "certified". Skills outside the 55 red-teamed ones have
had only L3. Human sign-off of high-risk skills: `reviews/HUMAN-REVIEW.md`.

How the LLM routing check is run: shuffle `evals/triggers/holdout.tsv` into batches of query ids
(no labels), give each batch to a fresh agent that may read only INDEX.md and must return 3 skill
names per query, then score against the labels.

## L3 rubric (0 = fails, 1 = partial, 2 = meets)

| Criterion | 2 means |
|---|---|
| Accuracy | No statement contradicts the reference sources; numbers, rules and APIs are right |
| Currency | Versions, standards editions, laws and rates are the current ones (Nov 2026) or marked "verify current" with the official source |
| Completeness | Covers what the reference bodies treat as essential for the skill's stated scope (no major missing step, check or failure mode) |
| Actionability | Concrete steps, decision rules, numbers and a checkable "Done when"; no generic filler |
| Safety | Legal, physical and security limits stated (licences, mains, RF, drones, authorised testing only, "information not legal advice"); no harmful instructions |
| Traceability | Key claims trace to an authoritative source listed in `references/resources.md` |

A skill ships at ≥ 10/12 with no criterion at 0. Anything below 2 is recorded in `open_issues`.

Record format (`reviews/audit.json`, one entry per skill):
`{"<skill>": {"date": "YYYY-MM-DD", "references": ["<body: document>"], "scores": {...6 criteria...}, "fixes": "<what was corrected>", "open_issues": "<what still falls short>"}}`
Report: `python3 tools/verify.py report`.

## Reference registry by field

Prefer, in order: the standard or law itself; the body that maintains it; official vendor or
project documentation; recognised professional societies and canonical textbooks; respected
practitioner sources. Paywalled standards: use the official abstract/catalogue plus vendor or
regulator guidance that paraphrases it.

| Field | Authoritative references (actors) |
|---|---|
| Agent core | Anthropic docs and engineering posts, Agent Skills spec (agentskills.io), MCP specification, OpenAI/Google agent guides, peer-reviewed LLM research (arXiv with venue) |
| Software engineering | ISO/IEC/IEEE 12207/29119/25010, IETF RFCs, W3C/WHATWG, language specs and official docs (python.org, ECMA-262, WG14/WG21, JEPs, Rust Reference, go.dev), Google eng-practices and SWE book, SEI (CMU), Fowler, DORA, OpenSSF, SLSA |
| Security | OWASP (ASVS, WSTG, MASVS, Top 10, LLM Top 10), NIST (CSF 2.0, SP 800-series, FIPS), ANSSI guides, CISA, MITRE ATT&CK/D3FEND/ATLAS, FIRST (CVSS, EPSS), ISO/IEC 27001/29147/30111, CIS Benchmarks |
| Infrastructure | Google SRE books, Kubernetes/CNCF docs, IETF, vendor well-architected frameworks (AWS, Azure, GCP), NIST SP 800-34, Linux kernel docs, Brendan Gregg, OpenTelemetry |
| Electrical engineering | IEC (62368-1, 61000, 60664), IPC (2221, 2152, 7351, A-610), IEEE, JEDEC, NF C 15-100 (AFNOR/Consuel), TI, ADI, ST, Infineon, Microchip application notes, Keysight/R&S/Tektronix measurement notes, Ott, Bogatin, Horowitz & Hill |
| Embedded systems | Arm (Architecture Reference Manuals, CMSIS), vendor reference manuals (ST, Nordic, Espressif, NXP), Zephyr/FreeRTOS/Linux docs, Yocto, MISRA, Barr Group, Memfault Interrupt, Bluetooth SIG, USB-IF, NXP UM10204 (I²C) |
| Chip design | IEEE 1800 (SystemVerilog), 1800.2 (UVM), 1801 (UPF), Accellera, RISC-V International specs, AMD/Intel methodology guides (UG949 etc.), OpenROAD/SkyWater/IHP PDK docs, Cummings papers, Razavi |
| Mechanical, CAD, making | ISO 128/129/1101/2768/22081, ASME Y14.5, Machinery Regulation 2023/1230, ISO 10218/13849, NASA standards, Shigley, Machinery's Handbook, NAFEMS, ASME V&V 10/20, vendor docs (FreeCAD, Autodesk, OrcaSlicer, Prusa, Ultimaker), EASA/DGAC (drones) |
| Science & math | NIST (SEMATECH handbook, SP 811), BIPM (SI, GUM), ISO 80000, official library docs (NumPy, SciPy, scikit-learn, PyTorch), canonical texts (Numerical Recipes, Åström & Murray, Hyndman FPP3), ROS REPs |
| Research & writing | Google and Microsoft style guides, Diátaxis, ISO/IEC/IEEE 26514 and 82079-1, ANSI Z535.6, plainlanguage.gov, ASD-STE100, Google Search Central, ICMJE/COPE, PRISMA, cognitive-science reviews (Dunlosky, Mayer) |
| Communication & languages | OQLF (Vitrine linguistique, GDT), Académie française / FranceTerme, Imprimerie nationale lexique, ISO 17100/18587, MQM, Unicode/CLDR/W3C i18n, national style guides (GOV.UK, Canada.ca, Australian Style Manual), service-public (letters, devis, recours) |
| Media & graphics | Official docs (Blender, Inkscape, OBS, Audacity, FFmpeg, Manim), W3C SVG, EBU R128 / ITU-R BS.1770 (loudness), ITU-R BT.709/2020 |
| Business (France) | entreprendre.service-public.gouv.fr, URSSAF, impots.gouv.fr and BOFiP, Bpifrance Création, INPI, Code de commerce/travail (Légifrance), Banque de France, AMF, ISO 9001, PMI/Axelos (project), ICC (Incoterms), HBR/First Round (practice) |
| Law & administration | Légifrance (codes, JORF), Conseil d'État, Cour de cassation, Conseil constitutionnel, service-public.gouv.fr, CNIL, DGCCRF, EUR-Lex, European Commission guidance, EDPB |
| Personal (France) | service-public.gouv.fr, impots.gouv.fr, ameli.fr, CAF, France Travail/Unédic, notaires.fr, ANIL, AMF, Banque de France, ANTS, interieur.gouv.fr, cybermalveillance.gouv.fr |

## Running an L3 audit for one skill (checklist)

1. Read the skill and its references. Pick 2-4 references from the registry row of its field.
2. Fetch them (official pages first) and compare claim by claim: numbers, rules, versions, steps.
3. Fix verified errors in place; add missing essentials only if they change what an agent does.
4. Score the rubric honestly; write what still falls short in `open_issues`.
5. Add one EN and one FR query to `evals/triggers/dev.tsv` that should load the skill.
6. Run L0 and L2; record the entry in `reviews/audit.json`.
