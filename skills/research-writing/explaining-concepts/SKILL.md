---
name: explaining-concepts
description: Explaining technical or abstract ideas so they are understood at the reader's level — pitching, concrete-before-abstract, analogies with stated limits, mechanism over description, diagrams, misconception pre-emption, and checking understanding. Use when asked to break down a topic in simple terms for someone non-technical or a beginner, "what is", "how does", "why", "explain", "ELI5", "walk me through", or when introducing a concept, design, or algorithm to someone new to it. Mots-clés FR — expliquer, c'est quoi, comment ça marche, pourquoi, vulgariser, explique-moi simplement, analogie, pour les nuls, introduction à, pas à pas, exemple concret, comprendre un concept.
license: MIT
---

# Explaining Concepts

## Procedure

1. **Pitch.** Infer the reader's level from their wording (or ask one question). Start from
   something they already know; add one new idea at a time.
2. **Core answer in 1-2 sentences first.** Depth after, on request or as layers. Don't
   front-load caveats.
3. **Concrete → general → formal.** A specific example with real values, then the rule it
   illustrates, then the precise definition. Use ≥2 examples that differ on the surface so the
   shared structure shows.
4. **Mechanism, not just description.** Say *why* it works or what problem it solves ("before
   X, you had to…"). Understanding comes from causal links.
5. **Analogies: structural, bounded, temporary.** Pick one whose *relationships* match (not
   surface looks), say where it breaks ("unlike a queue at a shop, …"), then give the precise
   version. Drop any analogy that would plant a misconception.
6. **Terms.** Define each before first use; one name per concept; ≤ ~3 new terms per
   explanation (more → glossary).
7. **Picture for structure/process.** A small diagram (ASCII/Mermaid) with labels on the
   parts, no decoration, next to the text that refers to it. For a process that unfolds over
   time (algorithm steps, a derivation), an animation can beat a static figure: `manim`.
8. **Pre-empt the classic misconception.** "It's tempting to think X; actually Y, because…"
9. **Check understanding with an application question**, not "does that make sense?": "What
   happens if…?", "Which of these is an example?". Offer the next layer down.

## Feynman check before sending

Could a smart newcomer rebuild the idea from this text alone? Jargon, a skipped step, or a
circular definition = a gap. If you can't make it simple, your own understanding may be the
gap. Verify the facts (`rapid-domain-learning`, `deep-research`).

## Calibrating depth

| Signal | Do |
|---|---|
| "ELI5", non-technical reader | Everyday example + bounded analogy; no formulas; one key takeaway |
| Practitioner, "how does X work" | Mechanism + diagram + a worked example with real values |
| Expert, "why X over Y" | Trade-offs, edge cases, references; skip basics |
| Learning for a test/skill | Hand off to `tutoring` (they should produce, not just read) |

For written docs, see `technical-writing`.

- Correcting a science myth without backfire (truth sandwich, prebunking): `scientific-fact-checking`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

The core answer is in the first two sentences, every term is defined before use, any analogy
states where it breaks, and the reader can answer an application question you asked.
