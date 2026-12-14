---
name: mathematical-reasoning
description: Reliable mathematics — derivations, proofs, symbolic and numeric computation, and checking results, with tools instead of mental arithmetic. Use when solving math problems, deriving formulas, proving statements, doing engineering calculations, or checking someone's math. Also for proofs by induction, sums, series and sequences. Mots-clés FR — mathématiques, calcul, démonstration, preuve, dérivation de formule, calcul symbolique, calcul numérique, vérifier un calcul, résolution d'équation, algèbre, analyse, probabilités, exercice de maths, démontrer, récurrence, raisonnement par récurrence, somme, suite, série, formule
license: MIT
---

# Mathematical Reasoning

LLMs fail at math mostly through **arithmetic slips, unchecked algebra, and unjustified steps**,
not through lack of ideas. Compute with tools; verify by independent means.

## Procedure

1. **Restate** precisely: domain of variables (ℝ? ℤ? positive?), what's given, what's asked,
   units. Many errors come from an unstated assumption (division by a quantity that can be 0,
   `√(x²) = x` for negative x, interchanging limits).
2. **Try small cases** or a numeric example first to see the pattern and to get a value to check
   the final answer against.
3. **Solve**, writing each step so it's checkable. Name the rule each non-trivial step uses.
4. **Compute with tools**: any arithmetic beyond trivial, algebra, integrals, series, matrices:
   Python (`sympy` for symbolic, `numpy`/`scipy`, `fractions`/`decimal` for exactness,
   `mpmath` for high precision). Don't trust mental multiplication of multi-digit numbers.
   SymPy traps: declare assumptions on symbols (`symbols('x', positive=True)`, `integer=True`);
   plain symbols are only "commutative", so `sqrt(x**2)` won't simplify and `sin(n*pi)` won't
   vanish. A query returning `None` means unknown, not false. `simplify(a - b)` not giving 0 does
   not prove `a != b`: test numerically or use `a.equals(b)`. Write `Rational(1, 3)`, not `1/3`
   (a float), inside symbolic expressions.
5. **Verify independently** (at least one):
   - Substitute the answer back into the original equation/conditions.
   - Compare the symbolic result with a numeric evaluation at random points.
   - Check limiting/special cases (n=0,1; x→0, ∞; symmetric cases) and dimensions.
   - Differentiate an antiderivative; multiply out a factorization; brute-force small n.
6. **State** the result with its conditions ("for x > 0", "assuming independence").

## Proofs

- Pick the method from the statement's shape: ∀n∈ℕ → induction (check base case and that the
  step uses only the hypothesis); "unique" → existence + uniqueness separately; "≤" →
  known inequality (AM-GM, Cauchy-Schwarz, Jensen) or monotonicity; impossibility →
  contradiction/invariant/counting/pigeonhole.
- Every "clearly"/"obviously" hides a gap. Justify it or remove it.
- Test the claim on edge cases before proving; a counterexample saves the effort.
- For machine-checked rigor, use Lean/Coq/Isabelle; for quick certainty on finite claims,
  exhaustive search.

## Common traps

Dividing by zero or by a sign-unknown quantity in inequalities (flip!) · losing solutions when
dividing by a variable, gaining spurious ones when squaring · confusing necessary and sufficient ·
probability: non-independent events multiplied, conditional vs. joint (base-rate fallacy),
"at least one" (use the complement) · floating point equality (see `numerical-computing`) ·
off-by-one in sums and indices · degrees vs. radians.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

The result is stated with its conditions, every non-trivial computation was done with a tool,
and at least one independent check (substitution, numeric spot-check, limiting case, or
brute force on small cases) agrees with it.
