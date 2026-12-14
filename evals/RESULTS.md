# Eval Results

## 2026-11-21: Sonnet, A/B (baseline vs. with skill)

| Case | Baseline | With skill | Notes |
|---|---|---|---|
| firmware-review | 7/7 seeded bugs | 7/7 seeded bugs, plus HT/TC callback events | No measurable gain: case too easy for this model. Needs harder seeded bugs (NVIC priority vs FreeRTOS, flag-clear ordering, tick wraparound). |
| security-review | 5/5 real issues; **2 precision misses**: path traversal rated Critical, env-var command injection rated High | 5/5 real; correctly reasoned both traps were not exploitable, but still **headlined** them as Critical/High before downgrading | Skill fixed the analysis, not the report shape. Added the "title and severity describe only what survived the gates" + "Considered and rejected" rule. |
| security-review (re-run, revised skill) | — | 5/5 real; **0 precision misses**: both traps listed under "Considered and rejected" with the failed gate; severities match verified impact | Skill change confirmed effective. |

Fact-check: two independent reviewers found 17 technical errors across 62 skills (e.g. clock
groups overriding `set_max_delay` in Vivado, Pyramid of Pain ordering, ESP32 GPIO12 behavior,
NIST SP 800-61 Rev. 3). All 17 were corrected.

## 2026-11-30: Sonnet, A/B on 8 advice cases (blind grading)

Baseline = same model, no skill; with skill = told to read the mapped SKILL.md first. Answers
were shuffled into X/Y and graded blind against `EXPECTED.md` (must-include items, 0/0.5/1).

| Case | Baseline | With skill | Notes |
|---|---|---|---|
| devis-plombier-fr | 3.5/5 | **5/5** | Baseline missed quote deadline, validity, payment terms, "devis gratuit", RGE in the email |
| drone-paris-en | 3.5/5 | **5/5** | Baseline vague on >800 g registration and remote ID; two dubious claims (registration fee, mandatory insurance) |
| bathroom-socket-fr | 5.5/6 | **6/6** | Skill answer gave a 12 cm socket height (model knowledge); rule (5 cm for 16 A, 12 cm for 32 A) since added to the skill |
| vuln-disclosure-en | 5/6 | **5.5/6** | Neither mentioned EU CRA duties; baseline gave no CVSS version |
| defective-product-fr | 6/6 | 6/6 | |
| bank-detail-change-en | 5/5 | 5/5 | Baseline cited Perceval (card fraud) for a transfer fraud |
| jlcpcb-assembly-en | 5.5/6 | 5.5/6 | Baseline stated 0.1 mm min track for 2-layer (JLCPCB ≈0.127 mm) |
| leaked-secret-git-en | 5/5 | 5/5 | |
| **Total** | **39/44 (89%)** | **43/44 (98%)** | No "must not" violations either side; skills never scored lower |

Reading: biggest gains on France-specific procedures (quotes, drone rules); generic-knowledge
cases tie. Single run per arm and one model, so treat differences of 0.5 as noise.

## 2026-12-14: Sonnet, A/B on thinking-mode skills (blind grading)

| Case | Baseline | With skill | Notes |
|---|---|---|---|
| standard-api-pagination-en | 3.5/6 | **6/6** | With `best-practice-first`: anchored on conventions, cited 5 real references (JSON:API cursor profile, RFC 8288, exemplar APIs); baseline gave a sound design but named no standard |
| novel-beehive-swarm-en | 4/6 | **4.5/6** | With skill: options from safe to bold with confidence levels and real cited studies; but triaged as (b) and searched papers only (no forums/OSS/patents), and both arms mis-described a vibration study as acoustic |

Skill changes from this run: `approach-triage` now says class (b) narrows scope, not depth (full
≥5-source exploration of the gap); `exploratory-innovation` adds a source check (what a study
actually measured) before citing it. Not re-run after the change.

## 2026-12-14: Sonnet, A/B on scientific-research skills (blind grading)

| Case | Baseline | With skill | Notes |
|---|---|---|---|
| factcheck-alkaline-fr | 5.5/6 | 5/6 | Skill answer: per-sub-claim verdicts and what would change the verdict, but cited fact-checkers instead of health bodies, thin "what works" advice, and wrongly attributed the food disease-claim ban to Reg. 1924/2006 (it is Reg. 1169/2011 art. 7(3)); the error came from the skill and is fixed |
| consensus-coffee-en | 4/5 | **4.5/5** | Skill answer: syntheses (Poole 2017, Grosso 2017), IARC/EFSA figures, GRADE-style certainty; weaker on why headlines flip-flop. Both misnamed the 2023 arrhythmia RCT (CRAVE, NEJM) |
| patent-check-fr | 6/6 | 6/6 | Both complete; skill answer more thorough (5 databases, EPC art. 54, claim-by-claim reading); baseline named a non-existent INPI product |
| **Total** | **15.5/17** | **15.5/17** | No measurable gain on these cases (strong baseline); skill fixed after the run: cite authoritative bodies, end health corrections with what works, correct EU regulation. Not re-run. |
