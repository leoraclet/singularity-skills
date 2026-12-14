---
name: ux-ui-design
description: Practical UX and UI design for software products — lightweight user research and interviews, personas and jobs-to-be-done, information architecture and navigation, user flows, wireframes to high-fidelity in Figma or Penpot (open source), design systems and design tokens (W3C DTCG format), Nielsen's usability heuristics, form and error-message design, accessibility-first design (WCAG 2.2 contrast, targets, focus), usability testing with five users, developer handoff, and microcopy. Use when designing or redesigning screens or flows, reviewing a UI for usability, setting up a design system or tokens, writing UI text or error messages, planning a usability test, or preparing designs for developers. Mots-clés FR — conception UX, design d'interface, ergonomie, expérience utilisateur, maquette, wireframe, prototype Figma, design system, parcours utilisateur, test utilisateur, architecture de l'information, textes d'interface, charte graphique, passation aux développeurs
license: MIT
---

# UX/UI Design

Implementation: `frontend-engineering`, `css-engineering`, `mobile-app-development`,
`desktop-gui-development`. Accessibility criteria in depth: `web-accessibility`. Writing style
for longer text: `technical-writing`. Diagrams of flows: `technical-diagrams`.

## 1. Research lite (before any pixels)

1. Write the problem as: who, in what situation, wants to get what done, and what blocks them now.
2. Talk to 5-8 real or prospective users (30 min each). Ask about the last time they did the
   task ("walk me through last Tuesday"), not what they would want. No leading questions, no
   pitching. Record (with consent) and take verbatim notes.
3. Collect existing evidence: support tickets, analytics funnels, search logs, sales notes,
   competitor apps (screenshots of 3-5).
4. Synthesize: affinity-cluster observations into needs and pain points; rank by frequency x
   severity. Output one page.
5. Jobs-to-be-done statements ("When [situation], I want to [motivation], so I can [outcome]")
   beat demographic personas. Write a persona only if the team needs a shared name for a
   distinct segment; base every attribute on observed data.

## 2. Structure before screens

- Information architecture: list content objects and actions; card sort (open with 15+
  participants, or closed to validate) to name and group navigation; tree test the result.
- Navigation: 5 or fewer top-level destinations on mobile (tab bar), consistent placement,
  labels in users' words (from interviews), not org chart names.
- User flows for the top 3 jobs: entry point, steps, decisions, error/empty paths, exit.
  Count steps; remove any that don't need a user decision.
- Define states for every screen before styling: empty, loading, partial, error, success,
  offline, no permission, first-run.

## 3. Wireframe to high fidelity

1. Low-fi (paper, Excalidraw, grey boxes in Figma/Penpot): explore 3 alternatives for the key
   screen; test with users or stakeholders before polishing.
2. Mid-fi: real content (actual lengths, worst-case names, translations ~30% longer, large
   numbers), grid and spacing scale, components from the design system.
3. Hi-fi: apply tokens (color, type, spacing, radius, elevation); responsive variants at the
   breakpoints the product supports; dark mode if supported.
4. Prototype only the flows under test; clickable prototypes for usability tests.

Tool: Figma (paid seats for editing and Dev Mode; industry standard) or Penpot (open source,
self-hostable, SVG/CSS-native, design tokens built in). Pick what the developers can inspect.

## 4. Design system and tokens

- Start from an existing system (Material 3, Apple HIG, Fluent 2, GOV.UK, Carbon, shadcn/ui,
  Radix) unless brand demands otherwise; customize tokens, not component behaviour.
- Token tiers: primitive (`blue-600`), then semantic (`color.action.primary`, `color.text.danger`),
  then component (`button.primary.bg`). Components reference semantic tokens only, so themes and
  dark mode swap one layer.
- Store tokens in the W3C Design Tokens Community Group format (stable 2025.10, `.tokens.json`
  with `$value`/`$type`); transform to CSS variables, Swift, Kotlin, etc. with Style Dictionary or
  Terrazzo. One source of truth in the repo; design tool syncs from it (Tokens Studio, Penpot tokens).
- Spacing on a 4 or 8 px scale; type scale with 4-6 sizes; line height ~1.4-1.6 for body;
  body text 16 px minimum on web.
- Each component documented with: anatomy, variants, states (default, hover, focus, active,
  disabled, error, loading), accessibility notes, do/don't.

## 5. Usability heuristics review (Nielsen's 10)

Walk the flow screen by screen; log each issue with heuristic, location, severity (0-4), fix:
1. Visibility of system status (feedback within ~100 ms; progress for anything over 1 s)
2. Match with the real world (users' words, natural order)
3. User control and freedom (undo, cancel, back; prefer undo over confirm dialogs)
4. Consistency and standards (platform conventions, same word for same thing)
5. Error prevention (constraints, good defaults, confirm only destructive irreversible actions)
6. Recognition rather than recall (visible options, recent items, examples in fields)
7. Flexibility and efficiency (shortcuts, bulk actions, defaults for experts)
8. Aesthetic and minimalist design (every element earns its place)
9. Help users recognize, diagnose, recover from errors (see section 6)
10. Help and documentation (contextual, searchable, task-oriented)

## 6. Forms and errors

- One column; labels above fields, always visible (placeholders are not labels); mark the
  minority case (optional or required), consistently.
- Ask only what is needed now; group related fields; correct input types and `autocomplete`
  values; don't split names or phone numbers into many boxes; accept any reasonable format.
- Validate on blur or submit, not on every keystroke; keep user input after an error.
- Error message = what went wrong + how to fix it, next to the field, in plain words, plus an
  error summary at the top on submit linking to each field. Never blame ("invalid input").
  "Enter a date in the past, like 27 3 2007", not "Date error".
- Buttons named by outcome ("Create account", "Pay 24 EUR"), not "Submit"/"OK".
- Destructive actions: name the object and consequence ("Delete 3 invoices? This can't be undone.").

## 7. Accessibility-first design (design-time checks)

- Contrast: text 4.5:1 (large text 18.66 px bold / 24 px regular: 3:1); UI component and focus
  indicator boundaries 3:1. Check every token pair, including disabled-looking but active states.
- Never convey information by color alone (add icon, text, pattern).
- Targets: WCAG 2.2 minimum 24x24 CSS px (2.5.8 AA); design for 44x44 pt (iOS) / 48x48 dp
  (Android) on touch.
- Visible focus style designed for every interactive component; logical focus order annotated.
- Text resizes to 200% and reflows at 320 CSS px width without horizontal scroll.
- Motion: no flashing above 3 per second; offer reduced-motion variants.
- Annotate for developers: headings levels, landmarks, accessible names for icon buttons,
  alt text intent, live-region announcements for async results.

## 8. Usability testing with 5 users

1. Write 3-5 realistic tasks with a success criterion each ("Find last month's invoice and
   download it as PDF"). No UI words in the task text.
2. Recruit 5 participants per distinct user group (5 find most issues in a homogeneous group;
   rounds of 5, fix, retest beat one round of 15).
3. Think-aloud, moderated (remote is fine). Don't help; ask "what would you do if I weren't here?"
4. Record task success, time, errors, and quotes; optionally SUS after the session (68 is average).
5. Report: top issues by severity with evidence (clip or quote) and a proposed fix; retest fixes.

## 9. Handoff to developers

- Designs use real components and tokens; anything new is flagged as a new component.
- Specify all states, responsive behaviour, and edge cases (long text, empty, error, loading).
- Annotate interactions (what happens on tap, hover, keyboard), motion durations/easing, and
  accessibility notes. Link the flow, not just screens.
- Review the built UI against the design together before release (design QA); log diffs as issues.

## 10. Microcopy

- Write from the user's goal; front-load key words; sentence case; one term per concept
  (glossary shared with docs and support).
- Empty states say what goes here and offer the first action.
- Confirmations say what happened ("Invoice sent to ana@example.com"), not "Success!".
- Avoid jargon, double negatives, and humour in errors. Read every string aloud.
- Leave room for localization; no text baked into images; don't concatenate translated strings.

## Traps

| Trap | Fix |
|---|---|
| Asking users what features they want | Observe current behaviour and past actions |
| Personas invented in a workshop | Base on research data or use JTBD statements |
| Designing only the happy path | Define empty, error, loading, offline states first |
| Lorem ipsum and perfect-length names | Real and worst-case content |
| Custom components where platform ones exist | Use the design system/platform control |
| Placeholder text used as label | Persistent visible labels |
| Contrast checked only on the primary brand color | Check every token pair in light and dark |
| Testing with colleagues | Recruit actual target users |

Engineering for multiple languages (plurals, RTL, text expansion, pseudo-localization): see `software-internationalization`.

Discovery cadence, prioritization, roadmaps and product metrics: see `product-management`.

Button labels, form errors and other microcopy: `copywriting` §5.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

- The problem statement and top jobs come from research notes, not assumptions.
- Every designed screen has all states defined and uses system components and tokens.
- A heuristic review is logged with severities, and severity 3-4 issues are fixed.
- All token color pairs pass WCAG 2.2 AA contrast; targets and focus styles are specified.
- Five target users completed the key tasks in a test round, with issues fixed and retested.
- Developers have annotated designs (states, interactions, accessibility) and design QA is scheduled.
