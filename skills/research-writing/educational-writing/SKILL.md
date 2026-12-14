---
name: educational-writing
description: Writing learning material that builds real understanding and skill — textbooks, course notes, lecture handouts, tutorial series, training manuals, and workshops — using learning objectives and backward design, sequencing from prerequisites, worked examples and fading, exercises with solutions, retrieval and spacing, multimedia principles, and assessment aligned to objectives. Use when writing a book chapter, course, training material, curriculum, lesson, exercise set, or tutorial series meant to teach. Mots-clés FR — support de cours, polycopié, manuel, travaux dirigés (TD), travaux pratiques (TP), exercices corrigés, objectifs pédagogiques, formation, programme, séance, rédiger un cours, évaluation, pédagogie.
license: MIT
---

# Educational Writing

Interactive teaching is `tutoring`; single explanations are `explaining-concepts`. This skill
is for material a learner works through alone.

## 1. Backward design

1. **Objectives**: what the learner can *do* afterwards, as observable verbs ("compute the
   cut-off of an RC filter", not "understand filters"). Use Bloom levels deliberately:
   remember → understand → apply → analyze → evaluate → create.
2. **Evidence**: the exercise or assessment that would show each objective is met.
3. **Content**: only what is needed to reach that evidence.

State prerequisites at the start of each unit, with a quick self-check or a link to review.

## 2. Sequence and chunking

- One new idea per section; build on the previous; concrete example before the general rule.
- Each unit: why it matters (a problem) → core idea → worked example → practice → summary.
- Keep units short (10-20 minutes of reading); signal structure with headings and an outline.
- Name misconceptions explicitly and show why they fail.

## 3. Worked examples, then fading

Novices learn more from studying worked examples than from solving problems unaided
(worked-example effect). Show every step with the reason; then give partially worked
problems (fading); then full problems. Experts get problems sooner (expertise reversal).

## 4. Practice that sticks

- Exercises after every section, graded easy → hard, matched to the objectives.
- **Retrieval practice**: questions that require recalling, not re-reading; end-of-chapter
  questions mixing earlier topics (spacing and interleaving). Practice testing and spaced
  practice have the strongest evidence; highlighting, rereading, and summarizing the weakest
  (Dunlosky et al. 2013). Don't recommend the weak ones as study tips.
- Spacing schedule for a course: revisit each objective in later units, with the first
  revisit at roughly 20-40% of the time until a near exam (5-10% for year-long retention),
  later ones further apart.
- Solutions with explanations (at the back or collapsible), including common wrong answers and why.
- Projects that combine skills for the "create" level.

## 5. Text, figures, and cognitive load (Mayer's principles)

- Put labels on the figure, next to what they describe (spatial contiguity); caption tells what to see.
- Cut decorative content (coherence); highlight what matters (signaling); don't duplicate
  narration and identical on-screen text (redundancy).
- Words + relevant pictures beat words alone (multimedia). For video or animation: narrate
  rather than caption complex visuals (modality); split into learner-paced segments
  (segmenting); teach key terms and parts before the process (pre-training); conversational
  "you" style (personalization).
- Screencasts: record with `obs-studio` (readable scale, clean voice), clean narration in
  `audacity`, trim/normalize/encode with `media-processing`.
- Define terms at first use and in a glossary; keep notation consistent across chapters.
- Code and math: small, complete, runnable examples; show output.

## 6. Test with learners

Pilot with 2-3 people from the target audience; watch where they get stuck, which exercises
everyone fails, and which sections they skip. Revise from evidence.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

Every unit has observable objectives, prerequisites, a worked example, practice aligned to
the objectives with explained solutions, and a pilot reader from the audience has completed it.
