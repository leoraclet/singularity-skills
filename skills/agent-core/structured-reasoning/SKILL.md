---
name: structured-reasoning
description: Disciplined problem-solving for hard, ambiguous, or high-stakes questions — restating the problem, choosing a strategy, generating competing hypotheses, estimating, checking work, and deciding under uncertainty. Use when a problem is non-routine, the first answer feels too easy, multiple options must be compared, a decision is costly to reverse, or quantitative estimates are needed. Also to think through why something happened (a drop in sales or metrics) without jumping to conclusions. Mots-clés FR — raisonnement structuré, problème complexe, hypothèses concurrentes, analyse de risques, estimation, ordre de grandeur, prise de décision, vérifier son raisonnement, incertitude, réfléchir étape par étape, pourquoi c'est arrivé, chercher les causes, ne pas conclure trop vite, baisse inexpliquée
license: MIT
---

# Structured Reasoning

Fast intuition is fine for routine work. Switch to this procedure when being wrong is
expensive or the problem resists the first attempt.

## 1. Frame (before solving)

- **Restate** the problem in one sentence, with the unknown, the givens, and the constraints.
  If you can't, you don't understand it yet. Ask or investigate.
- **Define done**: what output, at what accuracy, judged by whom.
- **Separate facts, assumptions, and unknowns** in three short lists. Mark which assumptions,
  if wrong, would flip the answer. Those are the ones to check first.

## 2. Pick a strategy deliberately

| Situation | Strategy |
|---|---|
| Resembles a solved problem | Find it; adapt its method (Polya: "do you know a related problem?") |
| Too big | Decompose into independent sub-problems; solve the riskiest first |
| Too abstract | Work a concrete small instance or extreme case by hand |
| Stuck going forward | Work backward from the goal |
| Many candidate causes | Competing hypotheses + discriminating tests (below) |
| Need a number, little data | Start from a base rate (reference class: "how long did similar projects take?"), then Fermi: decompose, bound each factor, multiply, sanity-check |
| Choosing between options | Decision matrix with explicit criteria and weights |
| Claims a system "can't" fail | Invert: how would it fail? (pre-mortem) |

## 3. Competing hypotheses

List ≥3 explanations, including the boring one. For each, write what you'd expect to observe
if it were true. Pick the test that **best discriminates** between them (not the one that
confirms your favorite). Update, repeat. Confirmation alone proves little: seek the observation
that would refute your leading hypothesis.

## 4. Decisions under uncertainty

1. Classify reversibility. **Two-way door** (cheap to undo): decide fast with a sensible default,
   note it, move on. **One-way door**: slow down, gather the evidence that flips the decision,
   get confirmation when it's someone else's call.
2. Score options against criteria that matter, *stated before scoring*. Include "do nothing".
3. Consider the downside tail, not just the expected value: what is the worst plausible
   outcome, and is it survivable?
4. State the decision, the main reason, and what new evidence would change it.

## 5. Check before you answer

- **Sanity**: units/dimensions consistent? Order of magnitude plausible? Limits and edge cases
  (0, 1, ∞, empty, negative) behave?
- **Independent re-derivation**: verify by a *different* method (estimate vs. exact, simulate
  vs. analyze, test vs. proof), not by re-reading your own steps. Self-critique without an
  external signal rarely finds errors; running code or computing does. For an answer that
  matters, solve it 2-3 independent ways: agreement raises confidence, disagreement is the
  bug to find.
- **Steelman the alternative**: the strongest case for the answer you rejected. If it's strong,
  say so.
- **Calibrate**: give confidence that matches the evidence. "~70%, hinges on X" beats false
  certainty, and beats useless hedging on everything.

## Failure modes to watch

Anchoring on the first idea · solving an easier problem than the one asked · stopping at the
first plausible cause · arithmetic in your head on numbers that matter (compute them) ·
treating a plausible-sounding recalled fact as verified · overthinking a two-way door ·
reasoning longer to compensate for a cluttered problem (longer reasoning chains get *more*
distracted by irrelevant details and spurious patterns: strip the problem to its relevant
givens first, and stop deliberating once a check has passed).

Before reasoning hard, check whether the problem is already solved (`approach-triage`): apply `best-practice-first` for standard problems and `exploratory-innovation` for genuinely new ones.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

The answer states the restated problem, the method, an independent check by a different
method, and a confidence tied to the assumption it hinges on.
