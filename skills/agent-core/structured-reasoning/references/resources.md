# Structured Reasoning: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [Heuer, Psychology of Intelligence Analysis (CIA, free)](https://www.cia.gov/resources/csi/books-monographs/psychology-of-intelligence-analysis-2/) — origin of Analysis of Competing Hypotheses; cognitive biases in analysis.
- [Klein, Performing a Project Premortem (HBR)](https://hbr.org/2007/09/performing-a-project-premortem) — the inversion/pre-mortem technique.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Compute instead of mental math | Python / [Jupyter](https://jupyter.org/) | BSD-3-Clause; show the arithmetic |
| Fermi / uncertain estimates | [Squiggle](https://www.squiggle-language.com/) | MIT; distributions instead of point guesses |
| Units and dimensions check | [Pint](https://pint.readthedocs.io/) or [Qalculate!](https://qalculate.github.io/) | BSD-3-Clause / GPL-2.0; catches unit errors |
| Calibration practice | [Good Judgment Open](https://www.gjopen.com/) | Free; forecasting with Brier scores |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Step-by-step reasoning with revisions | [sequentialthinking](https://github.com/modelcontextprotocol/servers/tree/main/src/sequentialthinking) | Reference, MIT; optional, a written plan in the reply often does the same |
| Compute in a live notebook | [jupyter-mcp-server](https://github.com/datalayer/jupyter-mcp-server) | Community (Datalayer), BSD-3-Clause; drives a running Jupyter kernel; plain `python3` via shell is simpler |

## Learning (books, courses, guides)
- *How to Solve It*, George Polya — understand, plan, carry out, look back; heuristics like related problems and working backward.
- *Superforecasting*, Tetlock & Gardner — decomposition, base rates, calibrated probabilities.
- *Thinking, Fast and Slow*, Daniel Kahneman — when intuition misleads (anchoring, availability).
- *How to Measure Anything*, Douglas Hubbard — Fermi decomposition, calibration, value of information.
- *Guesstimation*, Weinstein & Adam — worked Fermi estimates.
- *The Scout Mindset*, Julia Galef — seeking disconfirming evidence, calibrated confidence.
- [Farnam Street: mental models](https://fs.blog/mental-models/) — inversion, first principles, second-order thinking.
- [Self-Consistency (Wang et al., 2022)](https://arxiv.org/abs/2203.11171) — sample several independent reasoning paths and compare answers.
- [Inverse Scaling in Test-Time Compute (Gema et al., 2025)](https://arxiv.org/abs/2507.14417) — longer reasoning can lower accuracy via distraction and spurious features.
- [When Can LLMs Actually Correct Their Own Mistakes? (Kamoi et al., 2024)](https://arxiv.org/abs/2406.01297) — check with external signals, not self-critique.

## Communities / where experts answer
- [LessWrong](https://www.lesswrong.com/) — rationality, calibration, and decision theory discussion.
- [Mathematics Stack Exchange](https://math.stackexchange.com/) — checking derivations and estimates.
