---
name: project-management
description: Running projects to a date, budget and scope — choosing predictive, agile or hybrid delivery, scoping and work breakdown structure (WBS), estimation (three-point PERT, reference class forecasting), schedules and critical path, Scrum and Kanban in practice, risk register, RACI, status reporting, change control, hardware and electronics projects with long-lead components, and tools (OpenProject, Taiga, Plane, GitHub Projects, Jira). Use when planning or rescuing a project, estimating effort or a delivery date, building a Gantt chart or backlog, setting up Scrum or Kanban, writing a status report, managing scope changes or project risks, or picking a project management tool. Mots-clés FR — gestion de projet, chef de projet, planning, diagramme de Gantt, cahier des charges, estimation, périmètre, méthode agile, sprint, backlog, rétroplanning, risques, point d'avancement, cadrage
license: MIT
---

# Project Management

A plan is a model of the work that you update, not a promise. Most failures come from unclear
scope, optimistic estimates, and risks nobody owned. Breaking an agent's own task into steps:
`task-planning`. Writing requirements: `writing-specs`. People management and meetings:
`management-leadership`. Release and versioning mechanics: `branching-and-versioning`.

## 1. Choose the delivery approach

| Situation | Approach |
|---|---|
| Requirements stable, regulated, physical deliverable, fixed-price contract | Predictive (phases, baseline, change control) |
| Requirements uncertain, software, frequent feedback possible | Agile (Scrum for product increments, Kanban for flow/ops work) |
| Hardware + firmware + app, or fixed milestone with uncertain features | Hybrid: predictive milestones and long-lead purchasing, agile inside each phase |
| Support, maintenance, many small requests | Kanban with WIP limits and service classes |

Decide per workstream, not per company. Write the choice and why in the project charter.

## 2. Charter and scope (before any schedule)

Charter, one page: goal and measurable success criteria, sponsor (decides) and project lead
(runs), in-scope / **out-of-scope** list, constraints (date, budget, staff), key assumptions,
top risks, milestones. Get sponsor sign-off.

WBS: decompose deliverables (nouns), not activities, until each work package is 1-10 days of
effort for one owner with a clear "done" check. 100% rule: children sum to the whole parent,
nothing outside scope appears. Include the forgotten work: testing, documentation,
certification, deployment, training, procurement, project management itself (~10%).

## 3. Estimate

- **Three-point (PERT)** per work package: E = (O + 4M + P) / 6, σ ≈ (P − O) / 6. Sum E for the
  path; path σ = √(Σσ²). Commit to roughly E + 1-1.5σ for an ~85-90% date, not to E.
- **Reference class forecasting** for the whole project: find 5-10 similar past projects, take
  the overrun distribution (actual/estimated), apply its median or P80 to your bottom-up total.
  Use it to challenge, not replace, the bottom-up estimate.
- Estimate effort by the people who will do the work; convert to duration with real
  availability (one person rarely gives more than 60-70% of a week to one project).
- Agile: story points or counts of items + measured velocity/throughput; forecast with a range
  from the last 6-10 sprints or a Monte Carlo on throughput, never from one sprint.
- Never compress a quote under pressure without removing scope; record the estimate's basis.

## 4. Schedule and critical path

1. List work packages with durations and dependencies (mostly finish-to-start; use lags sparingly).
2. Forward pass (early start/finish), backward pass (late start/finish); float = LS − ES. Zero-float
   chain = critical path. Watch near-critical paths (float < 1 week) too.
3. Level resources: one person on two critical tasks at once is not a plan.
4. Buffers: put contingency at the end of the critical path or before a fixed milestone
   (project buffer), not padded silently into every task.
5. Baseline the schedule after approval; track against it, re-baseline only through change control.
6. Shortening: fast-track (overlap tasks, adds risk) or crash (add resources to critical tasks
   only, costs money; Brooks's law for late software projects).

## 5. Scrum and Kanban that work

- Scrum: product owner orders a backlog with acceptance criteria; sprints of 1-2 weeks; a sprint
  goal; definition of done includes tests and review; review with real stakeholders; retro with
  1-2 actions tracked to completion. Don't change sprint scope mid-sprint except by the PO
  explicitly trading items.
- Kanban: visualize every work state, WIP limit per column (start ~ team size, then lower),
  pull not push, measure cycle time and throughput; blocked items flagged and discussed daily.
- Both: a roadmap of outcomes per quarter keeps agile work aimed at a date or milestone.

## 6. Risks, RACI, changes

- **Risk register** columns: ID, cause → event → effect statement, probability (1-5), impact
  (1-5), score, owner, response (avoid / reduce / transfer / accept), trigger, due date, status.
  Review top 10 weekly; a risk without an owner and a next action is not managed.
- Keep an **issue log** separately (risks are uncertain; issues have happened) and a decision log.
- **RACI** per deliverable: exactly one A (accountable), at least one R; too many C slows
  everything. Publish it with the charter.
- **Change control**: any change to scope, date or budget → change request (what, why, impact on
  time, cost, risk, quality) → decided by the sponsor or a change board → baseline updated →
  communicated. Small agile backlog changes inside a fixed capacity are not change requests.

## 7. Status reporting

Weekly, one page, same format every time:
- Overall RAG (red/amber/green) with the rule written down (e.g. red = milestone or budget
  forecast off by > 10% with no recovery plan).
- Milestones: baseline date, forecast date, delta.
- Done last period / planned next period (3-5 bullets each).
- Top risks and issues with owner and action; decisions needed from the sponsor, with a deadline.
- Budget: spent, committed, forecast at completion vs approved.
Report bad news early with a recovery option; watermelon reporting (green outside, red inside)
destroys trust. Earned value (CPI = EV/AC, SPI = EV/PV) is worth it on large predictive projects.

## 8. Hardware projects and long lead times

- Identify long-lead items in week 1 (MCUs, FPGAs, power modules, custom mechanics, PCBs with
  special stack-ups, certifications labs); 12-52 week lead times still occur. Order them before
  design freeze when the part choice is stable (component selection: `datasheet-component-selection`;
  supply strategies: `operations-supply-chain`).
- Plan prototype spins explicitly (EVT → DVT → PVT or proto → pilot → production), each with exit
  criteria; budget at least one unplanned PCB respin.
- Book test labs (EMC, safety, radio) months ahead; certification is on the critical path
  (`emc-compliance`).
- Freeze BOM and drawings under revision control; changes after freeze go through engineering
  change orders (ECO) with cost and stock impact.

## 9. Tools

| Need | Tool | Notes |
|---|---|---|
| Gantt, WBS, budgets, self-hosted | [OpenProject](https://www.openproject.org/) | GPL-3.0; classic + agile boards; good for hybrid |
| Scrum/Kanban, self-hosted | [Taiga](https://taiga.io/) | MPL-2.0 |
| Issues, cycles, modules, self-hosted | [Plane](https://plane.so/) | AGPL-3.0 community edition |
| Code-centric teams | GitHub Projects | Tables, boards, roadmaps on issues and PRs |
| Enterprise standard | Jira (paid) | Heavy configuration; keep workflows simple |
| Desktop Gantt | [GanttProject](https://www.ganttproject.biz/), ProjectLibre | GPL; critical path, export |

Pick the tool the team will update daily; a perfect tool nobody updates is worse than a shared sheet.

## 10. Traps

| Trap | Fix |
|---|---|
| Schedule before scope | Charter + WBS first |
| Single-point estimates presented as commitments | Ranges with confidence level |
| Padding every task | Explicit project buffer on the critical path |
| "90% done" for weeks | Binary done per work package; measure completed packages |
| Scope creep via "small" requests | Change control, or trade items in the backlog |
| Long-lead parts ordered after design freeze | Lead-time list in week 1 |
| Status meeting with no decisions | Decisions-needed section with deadlines |

**Legal and safety limits.** Regulatory obligations are constraints, never scope to trade or
crash: worker health and safety (in France, Code du travail art. L4532-2 requires SPS safety
coordination on any building or civil-engineering site where several firms or self-employed
workers intervene), personal data (`gdpr-compliance`), product safety and
certification (`functional-safety`, `electrical-safety`), contracts and penalties
(`contracts-france`), staff overtime and working-time limits (`employment-hr-france`). Put each
in the risk register with an owner. This skill gives project method, not legal advice.

For extracting actions, decisions and deadlines from email threads, see `email-reading-triage`.

For resource-constrained scheduling solved by a CP or MILP model, see `optimization-operations-research`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

A signed charter states success criteria and out-of-scope items; the WBS covers 100% of scope
with owned work packages; estimates are ranges with a stated basis; the critical path and
buffers are known (or a throughput forecast for agile); a risk register with owners is reviewed
weekly; RACI and change control are published; a weekly status report shows forecast vs
baseline; and for hardware, long-lead items are ordered or scheduled.
