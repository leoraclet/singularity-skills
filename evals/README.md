# Evals

A/B checks that a skill changes agent behavior. Each case has an input with **seeded real
issues** and **false-positive bait**, plus `EXPECTED.md` (the answer key). Agents under test
must never see `EXPECTED.md`.

## Run a case

1. Copy the input file (and nothing else from the case folder) to an isolated directory.
2. **Baseline**: a fresh agent gets the task prompt with no skill.
3. **With skill**: a fresh agent, same model, same prompt, told to read and follow the skill's
   `SKILL.md` first.
4. Score against `EXPECTED.md`: **recall** (seeded issues found), **precision** (bait not
   reported as vulnerabilities/bugs, no invented issues), and correctness of fixes.

| Case | Skill under test | Task prompt |
|---|---|---|
| [`firmware-review`](cases/firmware-review/) | `embedded-c-firmware` | "Review uart_rx.c (STM32H7, Cortex-M7, D-cache enabled) for bugs. Numbered findings: line, issue, severity, fix." |
| [`security-review`](cases/security-review/) | `secure-code-review` | "Security review of app.py (internet-facing Flask app). Numbered vulnerabilities: location, issue, severity, exploit scenario, fix." |

Results of past runs are in [RESULTS.md](RESULTS.md). Add a case whenever you add or change a skill
(see the `skill-authoring` skill).

Advice cases (2026-11-30): each folder has `PROMPT.md` (the task) and `EXPECTED.md` (answer key,
"must include" and "must not"). Run baseline vs with-skill with the same model, grade blind.

| Case | Skill under test |
|---|---|
| [`bathroom-socket-fr`](cases/bathroom-socket-fr/) | `electrical-safety` |
| [`drone-paris-en`](cases/drone-paris-en/) | `drones-uav` |
| [`defective-product-fr`](cases/defective-product-fr/) | `complaints-claims-correspondence` |
| [`bank-detail-change-en`](cases/bank-detail-change-en/) | `email-reading-triage` |
| [`vuln-disclosure-en`](cases/vuln-disclosure-en/) | `vulnerability-disclosure` |
| [`jlcpcb-assembly-en`](cases/jlcpcb-assembly-en/) | `pcb-manufacturing-assembly` |
| [`devis-plombier-fr`](cases/devis-plombier-fr/) | `business-inquiries-quotes` |
| [`leaked-secret-git-en`](cases/leaked-secret-git-en/) | `git-advanced` |
| [`standard-api-pagination-en`](cases/standard-api-pagination-en/) | `approach-triage` → `best-practice-first` |
| [`novel-beehive-swarm-en`](cases/novel-beehive-swarm-en/) | `approach-triage` → `exploratory-innovation` |
| [`factcheck-alkaline-fr`](cases/factcheck-alkaline-fr/) | `scientific-fact-checking` |
| [`consensus-coffee-en`](cases/consensus-coffee-en/) | `evidence-synthesis-consensus` |
| [`patent-check-fr`](cases/patent-check-fr/) | `patent-search` |
