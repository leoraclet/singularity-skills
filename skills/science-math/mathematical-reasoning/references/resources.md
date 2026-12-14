# Mathematical Reasoning: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [SymPy](https://docs.sympy.org/) — symbolic algebra, calculus, solving, simplification checks in Python.
- [SymPy assumptions guide](https://docs.sympy.org/latest/guides/assumptions.html) and [SymPy gotchas](https://docs.sympy.org/latest/explanation/gotchas.html) — why expressions fail to simplify and how `=`/`==`/floats bite.
- [mpmath](https://mpmath.org/) — arbitrary-precision numerics to check a closed form to 50+ digits.
- [NIST DLMF](https://dlmf.nist.gov/) — authoritative identities and properties of special functions.
- [OEIS](https://oeis.org/) — identify an integer sequence from small cases; find known formulas.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Symbolic computation | SymPy | BSD-3; standard in Python |
| Larger CAS | [SageMath](https://www.sagemath.org/) | GPL; number theory, algebra, combinatorics |
| Exact arithmetic | Python `fractions` / `decimal` | Stdlib; avoids float error in checks |
| Quick lookup and check | [Wolfram Alpha](https://www.wolframalpha.com/) | Free tier; cross-check integrals and series (paid Pro for steps) |
| SAT/SMT checking of finite claims | [Z3](https://github.com/Z3Prover/z3) | MIT; prove or find counterexamples to bounded statements |
| Machine-checked proofs | [Lean 4](https://lean-lang.org/) + [Mathlib](https://leanprover-community.github.io/) | Apache-2.0; largest formal math library |
| Alternative proof assistants | [Rocq (formerly Coq)](https://rocq-prover.org/), [Isabelle](https://isabelle.in.tum.de/) | LGPL / BSD |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Cross-check integrals, series, identities | [Wolfram Cloud MCP](https://www.wolfram.com/artificial-intelligence/mcp-service/) | Official (Wolfram), proprietary; free for limited personal use; remote; Wolfram Language and Wolfram\|Alpha computation |
| Symbolic manipulation with SymPy | [sympy-mcp](https://github.com/sdiehl/sympy-mcp) | Community (small community project), Apache-2.0; SymPy algebra, calculus, ODE and unit tools; stdio |
| Lean 4 / Mathlib proofs | [lean-lsp-mcp](https://github.com/oOo0oOo/lean-lsp-mcp) | Community, MIT; goals, diagnostics and Mathlib search through the Lean LSP; needs a local Lean project |

No mature MCP server as of Nov 2026 for Z3 or SageMath; call `z3-solver` or `sage` scripts via shell.

## Learning (books, courses, guides)
- Pólya, *How to Solve It* — the classic problem-solving heuristics (restate, special cases, look back).
- Velleman, *How to Prove It* — proof techniques and logic from the ground up.
- [Book of Proof, Hammack](https://richardhammack.github.io/BookOfProof/) — free; induction, contradiction, sets, functions.
- [Mathematics in Lean](https://leanprover-community.github.io/learn.html) — starting point for formalizing proofs.

## Communities / where experts answer
- [Mathematics Stack Exchange](https://math.stackexchange.com/) — any level; checking a proof or derivation.
- [MathOverflow](https://mathoverflow.net/) — research-level questions only.
- [Lean Zulip](https://leanprover.zulipchat.com/) — formalization help.
