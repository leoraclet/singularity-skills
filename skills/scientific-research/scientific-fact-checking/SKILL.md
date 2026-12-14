---
name: scientific-fact-checking
description: Checking whether a specific science or health claim is true, from a viral post, video, product label, ad or news article. Splitting the claim, tracing the original study or press release, spotting misquotes, comparing with the consensus, a verdict scale with reasons (true, mostly true, misleading, unsupported, false, outdated), common misinformation tricks (single study, mice not humans, correlation as causation, relative risk, cherry-picking, preprint hype, fake experts, AI-invented citations, bad charts), checking quotes, images and numbers, existing fact-checks, writing a correction that avoids backfire. Use when someone asks is this true, is this study real, debunk this post, a product claims to be scientifically proven, or a statistic looks off. Mots-clés FR — fact-checking, vérifier une info, est-ce vrai, intox, fake news, désinformation, infox, rumeur, débunker, étude scientifique bidon, prouvé scientifiquement, allégation santé, citation fausse, chiffre douteux
license: MIT
---

# Scientific fact-checking

Goal: a **verdict on one specific claim**, with reasons a reader can check. What the whole body of
evidence says: `evidence-synthesis-consensus`. Appraising the cited paper in depth:
`paper-appraisal`. General source evaluation and search: `deep-research`. Statistics:
`data-analysis-statistics`.

## 1. Capture and decompose the claim

1. Save the exact wording, author, platform, date and URL; archive it (Wayback Machine,
   archive.today) before it is edited or deleted.
2. Split into **atomic checkable claims**: "Product X, proven by Harvard, cuts cancer risk by 50%"
   = (a) a study exists, (b) Harvard did or endorsed it, (c) the effect is on cancer risk,
   (d) the size is 50%, (e) it is causal ("cuts"), (f) it applies to people using the product.
3. Separate facts from opinions and predictions; only facts get verdicts.
4. **Operationalise**: what evidence would make each part true? Which population, outcome, dose,
   time frame, comparison? Vague words ("toxic", "boosts immunity", "linked to") need pinning down:
   toxic at what dose; linked = association, not cause.

## 2. Check existing fact-checks (5 minutes, saves hours)

- Google Fact Check Explorer (searches ClaimReview markup across outlets).
- French: AFP Factuel, Les Décodeurs (Le Monde), Libération CheckNews, franceinfo Vrai ou Fake.
- Science-specific: Science Feedback (Health Feedback, Climate Feedback), with scientist reviewers.
- Prefer signatories of the IFCN Code of Principles or EFCSN members; check the date and that the
  claim checked is the same one, not a lookalike.
An existing check is a lead: still verify its sources.

## 3. Trace to the original source

Follow the chain: post → article → press release → paper (or no paper).
- Find the paper: DOI, title search on PubMed, Google Scholar, OpenAlex, Crossref.
- Compare **each link in the chain** with the paper's abstract and results. Exaggeration often
  starts in the press release (Sumner et al., BMJ 2014: 40% of releases exaggerated advice, 33%
  causal claims from correlational data, 36% inferred human relevance from animal studies).
- **Citations that do not resolve**: a DOI that 404s, an author list that does not match, a journal
  that does not publish that volume. AI-generated text often invents plausible references; check
  every cited reference exists and says what is claimed.
- Retracted or under an expression of concern? Retraction Watch database, publisher page, PubPeer.
- Predatory journal? Check DOAJ listing, publisher practices, Think Check Submit criteria.
- **Quotes**: search the exact phrase in quotes; find the first occurrence; check full context
  (interview, video timestamp). Attributions to Einstein, Pasteur, etc. are often apocryphal.
- **Images and video**: reverse image search (TinEye, Google Lens, Yandex), InVID-WeVerify plugin
  for keyframes and metadata; check the first appearance date and place.
- **Numbers**: go to the original dataset (INSEE, Santé publique France, Eurostat, WHO, OWID with
  its sources). Check units, denominator, period, geography, and whether it is a rate or a count.

## 4. Check the study (quick screen; deep version in `paper-appraisal`)

| Question | Red flag |
|---|---|
| Study type | Cell or animal study sold as human effect; case report sold as proof |
| Humans? How many? | n = 20, no control group |
| Outcome | Surrogate (biomarker) instead of the claimed outcome (disease, death) |
| Causation | Observational association reported as "causes" or "cuts" |
| Effect size | Relative risk without baseline; tiny absolute difference |
| Dose / exposure | Dose far above real life ("causes cancer" at 1,000x human exposure) |
| Statistics | Many outcomes tested, one significant; p just below 0.05; subgroup only |
| Status | Preprint, conference abstract, not peer reviewed |
| Funding and interests | Manufacturer funded, author sells the product |
| Replication | Single study, never replicated |

## 5. Compare with the consensus

Run the `evidence-synthesis-consensus` workflow for the underlying question: find the best synthesis,
its GRADE certainty, and the state label (consensus, controversy, frontier, fringe). A claim that
contradicts a strong consensus on the basis of one study is at best "unsupported".

## 6. Verdict scale (pick one per atomic claim, then an overall)

| Verdict | Use when |
|---|---|
| True | Accurate and supported by strong evidence, with no important missing context |
| Mostly true | Accurate in substance; minor imprecision or missing nuance |
| Misleading | Contains accurate elements but framed to give a false impression (cherry-picked, out of context, relative risk inflation) |
| Unsupported | No adequate evidence either way, or evidence too weak (single small study, mice, preprint) |
| False | Contradicted by strong evidence, or the source does not say it, or the source does not exist |
| Outdated | Was supported at one time; newer evidence or a retraction changed it |

Give for each: the verdict, the 1-3 decisive reasons, the best sources with dates, and what
evidence would change it. If you cannot verify, say "could not verify" rather than guessing.

## 7. Common misinformation patterns

| Pattern | What to check |
|---|---|
| Single study | Place it in the body of evidence |
| Mice not humans / in vitro | Species, dose, route; human data exist? |
| Correlation as causation | Confounders, reverse causation, design |
| Relative risk inflation | Baseline risk, absolute difference, NNT |
| Cherry-picking | Full time series, all studies, all outcomes |
| Preprint or press-release hype | Methods available? Peer review status? |
| False balance | Proportion of evidence on each side |
| Misleading charts | Truncated y-axis, dual axes, cumulative vs per period, cropped time window, per-capita vs total |
| Appeal to authority / fake experts | Expertise in this field? Consensus of the field vs one credentialed outlier; check credentials and affiliations |
| Conspiracy framing ("they hide it") | Unfalsifiable; ask what evidence would count against it |
| Natural = safe, chemical = toxic | Dose makes the poison; specific substance and exposure |
| Anecdote and testimonials | Base rates, placebo, regression to the mean |
| AI-generated citations or images | Each reference resolves; image provenance |
| Old content recirculated | Original date; was it later corrected or retracted |

## 8. Write the correction (avoid backfire)

- **Truth sandwich**: fact first, then the myth stated once and labelled, then the fallacy or
  trick explained, then the fact again (Debunking Handbook 2020, Lewandowsky et al.).
- Lead with what is true, not the myth in the headline; do not repeat the myth more than needed.
- Explain **how** it misleads (the technique), which inoculates against the next variant;
  **prebunking** (warning about a technique before exposure) works at scale.
- The "backfire effect" is rare in studies; corrections generally reduce false belief. Still avoid
  mockery and identity attacks, which reduce acceptance.
- Give a replacement explanation (why did the study seem to show this?), not just "false".
- Stay neutral: check claims from all sides with the same standard; separate the factual verdict
  from policy or values; state uncertainty plainly.
- Link sources a non-expert can open (plain-language summaries, official pages), plus the primary.
- Cite the **field's authoritative body** (health agency, cancer institute, academy, guideline
  body) and the best synthesis, not only fact-checking sites: fact-checks are leads, not evidence.
- For health claims, end with what **does** work (the evidence-based alternative), so the
  correction leaves a useful action, not just a debunk.

Output template:
```
Claim: "<exact wording>" (source, date, archived link)
Verdict: <one of the 6> - <one-sentence summary>
What is accurate: ...
What is wrong or missing: ...
What the evidence says: <best synthesis, certainty>
Sources: <primary paper>, <synthesis or body>, <data>
Checked on: <date>
```

## Legal and ethical limits (France / EU)

- Information, not legal advice. Attributing to a food the property of preventing, treating or
  curing a human disease is prohibited (Regulation (EU) 1169/2011 art. 7(3)); nutrition and health
  claims are allowed only if authorised (Regulation (EC) 1924/2006 and its register, which also
  covers authorised disease risk-reduction claims).
  Misleading commercial claims fall under unfair commercial practices (Code de la consommation
  L121-1 and following); reports go to DGCCRF (SignalConso). Health product ads: ANSM.
- Defamation risk: verify facts about named people and companies; criticise claims, not persons.
- Do not dox private individuals who shared a post; focus on the claim and the original source.
- For health decisions, refer to a health professional; do not give personal medical advice.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

- [ ] Claim captured verbatim with source, date and archive link, split into atomic claims.
- [ ] Existing fact-checks searched.
- [ ] Original source found (or its absence established), each link in the chain compared.
- [ ] Cited references, quotes, images and numbers each verified against the original.
- [ ] Study screened and compared with the consensus and its certainty.
- [ ] Verdict from the 6-level scale per claim, with decisive reasons, sources and date checked.
- [ ] Correction written as a truth sandwich, neutral, with uncertainty stated.
