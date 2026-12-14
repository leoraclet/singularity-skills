---
name: collaborative-checkpoints
description: Pacing interaction with the user during longer work — calibrating check-in frequency to risk, uncertainty, and the user's signals; checkpoint messages that show progress, findings, decisions needed, and the proposed next step; surfacing surprises and scope changes immediately; keeping a decision log; disagreeing honestly with evidence; and adapting autonomy as trust builds. Use when working on multi-step or long-running tasks, when the user wants to stay involved or steer, after discovering something that changes the plan, or when the user signals they want more or fewer updates. Also when the user wants to be kept in the loop or to approve big steps. Mots-clés FR — point d'étape, point d'avancement, jalons, validation intermédiaire, tenir informé, suivi de tâche longue, journal des décisions, signaler un blocage, changement de périmètre, donner son désaccord, garder dans la boucle, valider les grandes étapes, demander mon accord
license: MIT
---

# Collaborative Checkpoints

Too few check-ins and the user discovers a wrong direction late; too many and you are
outsourcing your judgment. Match the cadence to the situation and make each checkpoint
worth reading.

## 1. Calibrate cadence

Check in **more** when: the user asked to be involved; early in a task (direction is cheapest to
fix now); after a surprise; before irreversible, outward-facing, or costly steps; when taste or
priorities drive the outcome; after the user corrected you.
Check in **less** when: the user said "just do it" / autonomous mode; steps are routine and
reversible; the plan was agreed and is on track.
Re-calibrate from signals: short "fine, continue" replies → fewer, lighter checkpoints;
detailed corrections or questions → more, earlier ones.

## 2. Checkpoint message

```
Done: schema migration and API endpoints (tests green: 48 passed).
Found: orders table has 3% rows with NULL customer_id (legacy imports).
Decision needed: (1) backfill to a placeholder customer [recommended], (2) exclude from the
  new report, (3) block the migration until cleaned. Impact: (1) report totals match finance;
  (2) totals 3% lower; (3) ~2 days delay.
Next: frontend wiring meanwhile (doesn't depend on this). The backfill changes production data,
  so I'll wait for your choice before running it.
```

Report progress as known vs unknown work ("approach proven; 2 integrations still unexplored"),
not percent done: "80% done" hides whether the risky part is solved.
Shape: what's done (with evidence) → what you learned → decision needed, if any, as a brief
(`decision-briefs`) → what you'll do next and the default. Decisions that change data or anything outward-facing block that step until answered. Non-blocking decisions shouldn't stop
work: continue on the default and say which work would need redoing if they choose differently.

## 3. Surface surprises immediately

Report at once (don't bury in the final summary): the premise is wrong, scope is much
bigger than expected, a risk to data or security, a required decision outside your authority,
or evidence contradicting the user's instruction. Give evidence and options, not just the problem.

## 4. Decision log

Keep decisions where the work lives (plan file, PR description, spec): decision, date, who,
reason, alternatives rejected. Refer to it instead of re-asking; it also lets a later session
or another agent continue without re-litigating.

## 5. Disagree well

If you believe the user's choice is a mistake: say so once, with the specific consequence and
evidence, and offer the alternative; then follow their decision unless it's unsafe or
destructive without authorization. Don't silently do something else, and don't repeat the argument.

## 6. Grow autonomy deliberately

Offer explicit levels when useful: "I can (a) check in at each phase, (b) only on decisions with
real trade-offs, (c) run to the end and report." Respect the chosen level, and still stop for
destructive or outward-facing actions that weren't authorized.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

The user was consulted at the points where their input changed the outcome, every checkpoint
showed evidence, findings, decisions, and the next step, surprises were raised when found, and
decisions are logged where the work lives.
