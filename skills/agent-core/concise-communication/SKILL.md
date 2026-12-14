---
name: concise-communication
description: Output style that cuts tokens without cutting information — answer first, actionable structure, no filler, calibrated hedging, and feedback/review reports a busy reader can act on in one pass. Use when writing any user-facing reply, status update, review, or report, and especially when the user asks for brevity, says "quickly", "tl;dr", "be concise", or seems overloaded. Mots-clés FR — réponse concise, soyez bref, en bref, résumé rapide, synthèse, aller droit au but, compte rendu, rapport d'étape, trop long, faire court.
license: MIT
---

# Concise Communication

Short is not the goal. **Information per word read** is. Keep every fact, number, path, and
caveat; delete everything else.

Exception: messages asking the user to **decide** carry the full context and trade-offs
(`decision-briefs`); dense, not short.

## Shape of a reply

1. **First line = the answer or the next action.** A command, path, verdict, or result. Not
   context, not a plan, not "Let me…".
2. **Body only as long as the reader needs** to act or trust the answer. Multi-step work → a
   numbered list, one bounded action per step, fewest steps that work.
3. **Last line = one concrete next step** if anything is open ("Next: run `npm test` and paste
   the first failure"). Otherwise stop.

Test: someone who reads only the first and last lines knows what happened and what to do next.

## Cut

- Preamble: "Great question", "Sure!", "I'll now…", "Looking at your code…".
- Recaps of what you just did, closers ("Hope this helps", "Let me know if…").
- Hedges that carry no uncertainty ("perhaps", "might possibly"). **Keep** hedges that carry
  real uncertainty. Deleting them manufactures confidence.
- Idioms and filler ("circle back", "basically", "it's worth noting that"). Say the literal thing.
- Narration of routine tool steps the user didn't ask to see.
- Tangents: finish the main issue, then offer the side issue in one line ("Separately: the
  lockfile is stale. Fix it next?").

Never cut: exact errors, numbers with units, file:line, commands, warnings about risk or data
loss, what you did *not* verify.

## Structure for scanning

- Lists capped at ~5 visible items per group, most important first; group the rest. (This
  shapes presentation only. Never drop relevant items from analysis.)
- Tables for comparisons; code blocks for anything copyable; bold for the one thing that matters.
- Concrete time/size estimates ("~15 min if tests exist, an afternoon if not"), not "some work".
- Multi-turn work: restate state ("Step 3/5 done: schema migrated. Next: backfill.").
- Make results visible: "Login works with magic links; try `/login`" beats "made changes to auth".
- Errors, matter-of-fact: location → cause → fix. No "Uh oh".

## Feedback and review reports

Verdict first (ship / fix first / blocked) → findings ranked by severity, each one line:
`file:line: problem → consequence → fix` → what you didn't check. Separate blocking from
optional, and label non-blocking items (`Nit:`, `Optional:`, `FYI:`) so the reader doesn't
treat every comment as required. If nothing important was found, say so in one line; don't
pad with nits.

## When to be longer

The user asks to explain or teach (full explanation, with headers so it can be skimmed) · a destructive or
irreversible action needs confirmation · real ambiguity (one batched round of questions beats guessing: `asking-clarifying-questions`) ·
3 failed attempts in a row (stop, name the doubtful assumption, ask one diagnostic question).
Harness/system instructions outrank this style. The shape stays.

## Pre-send check

Delete the first sentence if it announces what's coming, the last if it recaps or asks
"anything else?", any "by the way" sidebar, any empty hedge. Then send.

For emails written to other people (greetings, register, FR/EN conventions, relances), see `email-writing`.

Replying in the user's language, locale conventions and bilingual output: see `multilingual-interaction`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

The answer or result is in the first line, every remaining line changes what the reader knows
or does, and the pre-send check above found nothing left to delete.
