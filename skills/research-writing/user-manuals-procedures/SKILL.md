---
name: user-manuals-procedures
description: Writing user manuals, operating instructions, installation and maintenance guides, standard operating procedures (SOPs), and work instructions that people follow correctly under real conditions — task-based structure, step writing, safety messages (DANGER, WARNING, CAUTION, NOTICE), warnings placement, illustrations, quick-start guides, troubleshooting tables, and standards for instructions (IEC/IEEE 82079-1, ANSI Z535.6). Use when writing or reviewing a product manual, quick-start guide, installation guide, maintenance procedure, SOP, lab protocol, or checklist. Mots-clés FR — manuel d'utilisation, notice, mode d'emploi, guide de démarrage rapide, procédure, instructions de montage, guide d'installation, maintenance, consignes de sécurité, avertissements, dépannage, fiche de procédure.
license: MIT
---

# User Manuals and Procedures

People read instructions only when stuck, mid-task, often under pressure. Write for scanning,
in task order, with nothing to interpret.

## 1. Structure by task

- Organize around what the user does (install, set up, operate, clean, maintain, troubleshoot,
  dispose), in the order they do it, not around product features.
- Quick-start guide (1-2 pages, mostly pictures) for the first success; full manual for the rest.
- Each task: title as an action ("Replace the filter") → purpose / when → prerequisites (tools,
  parts, time, skill, safety gear) → steps → result check.

## 2. Writing steps

1. One action per step, imperative verb first: "Press **Start**."
2. Condition before action: "If the light flashes red, unplug the unit."
3. Expected result after the step when it confirms progress: "The display shows READY."
4. Exact UI labels and part names in the same form as on the product (bold for UI elements).
5. Numbered steps for sequences; bullets for non-ordered options; ≤ ~10 steps per task, else split.
6. No hidden steps: if a beginner would ask "how?", the step is too big.

## 3. Safety messages

- Signal words by severity (ANSI Z535.6; ISO 3864-2 for labels): **DANGER** (will cause death or
  serious injury), **WARNING** (could cause death or serious injury), **CAUTION** (minor or moderate
  injury), **NOTICE** (property damage, no injury).
- Each message: hazard → consequence → how to avoid. "WARNING: Hot surface. Can cause burns.
  Let the unit cool for 30 minutes before cleaning."
- The safety alert symbol (triangle with exclamation mark) goes with DANGER, WARNING, and
  CAUTION only; **NOTICE** never gets it. Tips and non-hazard notes get no signal word at all.
- Pick the signal word from the hazard's severity *and* likelihood after risk assessment,
  not from how important the writer feels the message is.
- Placement (Z535.6 message types): a **safety section** near the front for general hazards;
  **section** messages at the start of a chapter whose tasks share a hazard; **embedded**
  messages inside the step text ("**WARNING** Disconnect power before removing the cover.")
  or a grouped message box right **before** the hazardous step. Never only after the step or
  only in the front section. Don't dilute: too many warnings get ignored.
- Product-specific standards (machinery, medical, electrical) may dictate content: check them;
  IEC/IEEE 82079-1 is the general standard for information for use; ISO/IEC/IEEE 26514 covers
  software user documentation.
- EU (verify current text on EUR-Lex): the Machinery Regulation (EU) 2023/1230, applying from
  20 January 2027, allows digital instructions if downloadable, savable, and printable for the
  product's lifetime, with paper free on request; for consumer machinery the essential safety
  information must still be on paper. Consumer products under the General Product Safety
  Regulation (EU) 2023/988 need instructions and safety information in a language consumers
  of the target country easily understand. Information, not legal advice.

## 4. Illustrations

Show the user's view of the product; one action per illustration; callout numbers that match the
step; arrows for motion; consistent orientation. Pictures reduce translation cost but need
the text for safety and conditions.

## 5. Troubleshooting

Table: symptom (what the user sees) → possible cause → action, most common first; include error
codes verbatim; end with how to get support (what information to have ready).

## 6. SOPs and work instructions

Header: purpose, scope, responsibilities, version, approval, effective date. Steps with
acceptance criteria and records to fill in; checklists for high-risk or frequent tasks (keep them
short; critical items only). Change control: revision history and training on changes.

## 7. Validate

Usability test: a target user performs the tasks with only the manual while you watch silently;
every hesitation or error is a document defect. Verify every step on the actual product version.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

Tasks are in user order with prerequisites and result checks, each step is one action, safety
messages use correct signal words and appear before the hazardous step, and a target user
completed the main tasks from the manual alone.
