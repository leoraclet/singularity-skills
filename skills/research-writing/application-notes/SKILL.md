---
name: application-notes
description: Writing application notes, design guides, and reference designs that let an engineer apply a part, technology, or method correctly the first time — problem framing, the theory needed (and no more), a step-by-step design procedure with a worked numeric example, layout and implementation guidance, measured results, pitfalls, and complete supporting files. Use when writing a customer-facing doc showing how to pick external components (inductor, caps, capacitors, resistors) for a chip, regulator or sensor, an app note, design guide, reference design, white paper with a technical method, best-practices guide, or "how to use X for Y" engineering document for hardware or software. Mots-clés FR — note d'application, guide de conception, design de référence, livre blanc, exemple de calcul, bonnes pratiques, document technique, mode d'emploi d'un composant, aide à la conception, rédaction technique, choix des composants, schéma d'application, utiliser notre capteur, puce, montage, clients.
license: MIT
---

# Application Notes and Design Guides

The reader is an engineer with a deadline and a specific design. They want a procedure they can
follow with their own numbers, and proof that it works.

## 1. Structure

```
Title: task + context — "Designing a 12 V to 3.3 V buck converter with the XYZ123"
Abstract (3-4 lines): problem, approach, result, who it is for
1. Introduction: application, requirements, when this approach fits (and when not)
2. Theory: only the equations and concepts the procedure uses, with variables defined
3. Design procedure: numbered steps; each states the decision, the equation, the example's
   value, and the resulting part choice
4. Worked example: complete, real numbers, carried through every step
5. Implementation: layout / code / configuration guidance with figures
6. Results: measured data (scope shots, plots, benchmarks) with test conditions
7. Pitfalls and troubleshooting
8. References; Appendix: schematic, BOM, layout files, source code, scripts
```

## 2. Rules

- **One worked example end to end** with realistic values; readers copy it and swap numbers.
  Show intermediate results so they can check their arithmetic.
- Every equation: variables and units defined right below it; state assumptions and validity
  range ("valid for CCM, D < 0.8").
- Design choices with the trade-off stated ("higher fsw: smaller inductor, more switching loss").
- Measured results beat simulations; state conditions (temperature, input, load, firmware version)
  and how measured. Mark simulated data as simulated.
- Give "when not to use this" explicitly; it builds trust and saves support time.
- Supporting files must match the document version (schematic, BOM, code tagged together). Build the PDF from source in CI (`latex` or `typst`) so the published note always matches the repo.
- Name the part numbers, tool versions, and revision of silicon/SDK the note was verified on.
- State hazards and limits up front (mains or high voltage, hot surfaces, stored energy, RF
  exposure) with a WARNING before the step, and say which safety/EMC standards the reference
  design was tested to; never imply certification it does not have (`user-manuals-procedures`).

## 3. Design guides (broader than one app note)

Organize by design decision in the order the engineer makes them (requirements → architecture →
component selection → layout/implementation → verification). Each section: rule, reason,
example, check. Checklists at the end of each phase. Link to app notes for deep dives.

## 4. Review before publishing

- Someone outside the author team designs the example from the document alone (reader test,
  see `technical-writing`); every question they ask is a gap.
- Recompute every equation result; re-run every code sample; verify part numbers are active.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

A worked example runs end to end with real numbers, every equation has defined variables and
validity limits, results are measured with stated conditions, and supporting files are versioned
with the document and verified by an independent reader.
