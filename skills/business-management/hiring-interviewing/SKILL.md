---
name: hiring-interviewing
description: Running a hiring process that predicts job performance — role scorecards, job descriptions and ads compliant with French non-discrimination and pay-transparency rules, sourcing channels (France Travail, APEC, LinkedIn, referrals), structured interviews with anchored scoring, work samples and technical interviews, debriefs that limit bias, reference checks, candidate data under GDPR and CNIL guidance, offers vs promesses d'embauche, and 30/60/90 onboarding. Use when recruiting a developer or any profile, opening a role, writing a job ad or job description, designing interview loops or take-home exercises, scoring candidates, checking references, making an offer, or onboarding a new hire. Mots-clés FR — recrutement, recruter, fiche de poste, offre d'emploi, annonce, entretien d'embauche, grille d'évaluation, sourcing, cooptation, prise de références, promesse d'embauche, onboarding, intégration, test technique, je recrute, organiser les entretiens, candidat, développeur
license: MIT
---

# Hiring and Interviewing

Employment law side (contract types, DPAE, trial period, convention collective): `employment-hr-france`.
Candidate side (applications, negotiating an offer): `career-correspondence`. Information, not
legal advice; consult an employment lawyer for disputes or unusual contracts.

## 1. Scorecard before job description

Write this first; every later step scores against it.

1. **Mission**: one sentence on why the role exists.
2. **Outcomes**: 3-5 measurable results expected at 12 months (e.g. "cut checkout p95 latency
   below 300 ms", "sign 15 new B2B accounts"). Not tasks, not adjectives.
3. **Competencies**: 4-6 skills/behaviours needed to reach those outcomes, each with what
   "strong" and "weak" look like. Split must-have from trainable.
4. **Assessment map**: which interview stage measures which competency. Each competency is
   measured at least twice; no stage measures more than 3.
5. **Budget**: salary band (from the convention collective minimum plus market data), level,
   location/remote policy, start date.

Get the hiring manager and one future peer to sign off. Vague outcomes = vague hire.

## 2. Job ad (France rules, verify current)

- **Prohibited criteria** (Code du travail L1132-1, Code pénal 225-1): no reference to age, sex,
  origin, family situation, pregnancy, appearance, surname, residence, health, disability,
  union activity, religion, etc. "Jeune", "junior dynamique" as an age proxy, "native speaker",
  gendered titles: rewrite ("H/F" or epicene title; "niveau C1" instead of "natif").
- **French language** for ads published in France; a foreign term needs a French
  description, unless the job is abroad or the term has no equivalent.
- Ad must be dated, carry no age limit, and contain nothing false or misleading (Code du
  travail L5331-1 to L5331-4 cover these ad rules).
- **Pay transparency**: EU directive 2023/970 requires the initial pay or range to be given
  to candidates before interview, and bans asking for pay history. Transposition deadline was
  7 June 2026; France missed it, the bill was presented in Council of Ministers on 10 Sept 2026
  and is before Parliament (check current status on travail-emploi.gouv.fr). Publish the range
  now anyway: it filters mismatches and you will need it once the law passes.
- Structure: title as candidates search it, 3-line pitch, outcomes (from the scorecard),
  must-haves (5 max; each extra one cuts applicants, especially women, more than it improves
  quality), nice-to-haves, salary range, remote policy, process steps and timeline.

## 3. Sourcing

| Channel | Best for | Notes |
|---|---|---|
| Referrals (cooptation) | Every role; highest yield | Bonus paid after trial period; watch homogeneity |
| LinkedIn (posts, Recruiter) | Experienced, tech, sales | Recruiter licence is paid; direct messages: short, specific, salary range |
| Welcome to the Jungle | Startups, tech, marketing, under-35s | Paid employer page |
| France Travail | All levels, free; aids for hiring jobseekers | Free posting and pre-selection; ask about POEI and hiring aids |
| APEC | Cadres and young graduates | Free posting |
| Indeed, HelloWork | Volume, non-cadre roles | Pay-per-click options |
| JobTeaser, schools | Interns, apprentices | Fixed school calendars; post 4-6 months ahead |
| Malt, Free-Work, Crème de la Crème | Freelancers | Not employment: see `freelancing-france`; requalification risk if treated as staff |
| Agencies / headhunters | Rare or senior | Fee often 15-25% of first-year gross; negotiate guarantee period |

Track per channel: applicants, interviews, offers, hires, time-to-hire.

## 4. Interview loop that predicts performance

Meta-analytic evidence (Sackett et al. 2022 revision of Schmidt and Hunter): **structured
interviews** are the strongest common predictor; job-knowledge tests and work samples are next;
unstructured interviews, years of experience, education level and "culture fit" chats predict
poorly. Design accordingly.

Typical loop (4-5 steps, total candidate time under 6 h, decision within 3 weeks):

1. **Screen call (20-30 min)**: motivation, must-haves, salary range, availability, work rights.
   Use a fixed checklist; reject only on must-haves.
2. **Structured interview(s) (45-60 min)**: same questions for every candidate, in order.
   - Past-behaviour: "Tell me about a time you had to ...", probe for Situation, Task, Action,
     Result, and what they personally did.
   - Situational: a realistic dilemma from the job.
   - **Anchored rating scale** 1-4 per competency, with written behavioural anchors; no "3 = OK".
   - Take notes on evidence (what was said), score each answer immediately, independently.
3. **Work sample**: the real job in miniature.
   - Engineering: pair on a small change in a realistic codebase, debug a failing test, or review
     a PR; prefer this to algorithm puzzles unless the job is algorithmic.
   - Others: write a short brief, analyse a dataset, run a mock sales call, prioritise a backlog.
   - Take-home: cap at 2-4 h, state the cap, accept AI-tool use or forbid it explicitly and
     consistently, pay it if longer. Debrief live (ask them to extend it) to confirm authorship.
4. **Team/values interview**: probe specific behaviours from your values, scored like the rest.
   Never "would I have a beer with them".
5. **References** (section 6), then offer.

Interviewer rules: trained on the scorecard; one owner per competency; no illegal questions
(family plans, pregnancy, religion, health, origin, union membership, age); if a candidate
volunteers such information, do not record it.

## 5. Debrief and decision

- Each interviewer submits scores and evidence **before** seeing others' (ATS hides them).
- Debrief led by the hiring manager: go competency by competency, evidence first.
- Decision rule set in advance: e.g. no score of 1 on a must-have, mean at least 3.
- Bias checks: are we comparing to the scorecard or to the previous incumbent? Did one
  strong impression (halo) or a shared school/background (affinity) drive scores?
- Document the reason for rejection in neutral, job-related terms (useful if challenged before
  the Défenseur des droits or prud'hommes; burden of proof partly shifts to the employer).

## 6. Candidate data and references (GDPR/CNIL)

- Inform candidates beforehand of the methods and techniques used (L1221-8), and collect only
  information directly linked to the job (L1221-6). Personality tests or AI screening: tell
  them, and the methods must be relevant to the purpose.
- **Retention** (CNIL guidance, verify current against the CNIL HR retention référentiel
  published April 2026): unsuccessful candidates' files kept in a **talent pool (vivier)** at
  most **2 years after last contact**, with the candidate informed and able to object; delete
  or anonymise otherwise. Any longer archive kept as evidence against discrimination claims
  must be separate, access-restricted, and justified by the référentiel. Restrict access to
  people in the process.
- **References**: tell the candidate, ask them for the referees; only contact a former employer
  without their knowledge if you have informed them it may happen. Ask the same structured
  questions (scope, results, how they compare to peers, would you rehire). Treat glowing generic
  praise as no signal. Never ask about health, union activity, or leave history.
- **AI tools in recruitment**: classified high-risk under the EU AI Act (Annex III); a
  provisional deal defers those obligations to Dec 2027 (verify adoption). Already now: GDPR
  art. 22 (no fully automated rejection), transparency, human review. See `gdpr-compliance` and
  `ai-act-compliance`.
- Criminal record (bulletin n°3): ask only when justified by the role.

## 7. Offer

- Make the offer verbally first, then in writing within 24 h with: role, start date, salary,
  variable, contract type (CDI/CDD), trial period, place, working time, convention collective.
- **Offre vs promesse** (Cass. soc. 21 Sept 2017): an *offre de contrat de travail* may be
  withdrawn before it reaches the candidate; withdrawn during its acceptance period it costs
  damages. A *promesse unilatérale* (all key terms, candidate only has to accept) forms the
  contract on acceptance; withdrawing it = dismissal without cause. Write deliberately.
- Close fast: candidates in demand hold several offers. Reply to every rejected candidate who
  interviewed, by email, within a week.

## 8. Onboarding 30/60/90

- **Before day 1**: contract signed, DPAE filed (`employment-hr-france`), equipment and accounts
  ready, buddy named, first-week calendar sent.
- **30 days**: knows product, customers, team, tools; ships a small real deliverable.
- **60 days**: owns a scoped piece of work; feedback conversation against the scorecard.
- **90 days**: delivers on a first scorecard outcome; formal check-in well before the trial
  period ends (the trial period renewal must be agreed in writing, if the convention allows).
- Weekly 1:1s (`management-leadership`); collect new-hire feedback on the process at day 30.

## Traps

| Trap | Fix |
|---|---|
| Writing the ad before the scorecard | Outcomes first, then the ad |
| Different questions per candidate | Fixed question bank and anchored scale |
| Brainteasers, "where do you see yourself in 5 years" | Job-related behavioural or situational questions |
| Unpaid 15-hour take-homes | 2-4 h cap, or paid |
| Group think in debrief | Independent scores submitted first |
| "Culture fit" as veto | Specific, scored values behaviours |
| CVs kept indefinitely in mailboxes | ATS with 2-year purge; delete local copies |
| Salary asked about previous pay | Give your range; history questions will be banned on transposition |

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

A signed scorecard exists with outcomes and an assessment map; the ad passes the
non-discrimination and French-language checks and shows a salary range; every interviewer uses
the same questions and anchored scale and scores before the debrief; references were taken with
the candidate informed; candidate data has a documented retention period (2-year vivier max) and
purge; the written offer is deliberately an offre or a promesse; a 30/60/90 plan is shared on day 1.
