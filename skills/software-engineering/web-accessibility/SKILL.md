---
name: web-accessibility
description: Building and reviewing accessible web UIs to WCAG 2.2 AA — semantic HTML first, keyboard and focus management, names and labels, ARIA only when needed, color contrast, forms and errors, motion, and testing with axe, Lighthouse, and real screen readers. Use when building or reviewing frontend components, forms, dialogs, menus, or custom widgets, fixing accessibility audit findings, or when a product must meet WCAG, ADA, Section 508, or the European Accessibility Act. Also when blind or disabled users cannot use a modal, checkout, or page with a screen reader. Mots-clés FR — accessibilité web, RGAA, WCAG, lecteur d'écran, navigation au clavier, contraste des couleurs, ARIA, audit d'accessibilité, formulaires accessibles, handicap, conformité, déclaration d'accessibilité, composants accessibles, malvoyants, aveugles, mise en conformité RGAA, rendre un site accessible
license: MIT
---

# Web Accessibility (WCAG 2.2 AA)

Target **WCAG 2.2 AA**; it meets or exceeds what laws cite (verify current; information, not
legal advice):

| Regime | Technical baseline | Status |
|---|---|---|
| European Accessibility Act | EN 301 549 | Applies since 28 June 2025 to products and services placed on the EU market (services may keep using products already in use before then until 28 June 2030); microenterprises providing services are exempt |
| EN 301 549 | V4.1.1 (published Sep 2026) = WCAG 2.2 AA | V3.2.1 (WCAG 2.1 AA) stays the presumption-of-conformity version until V4.1.1 is cited in the EU Official Journal |
| France | RGAA 4.1.2 (WCAG 2.1-based); RGAA 5 being drafted, planned end 2026 | Public bodies and large companies publish an accessibility statement; check accessibilite.numerique.gouv.fr for the current version |
| ADA Title II (US state/local gov) | WCAG 2.1 AA | Compliance dates moved to 26 Apr 2027 (population ≥ 50k) and 26 Apr 2028 (smaller) by the April 2026 interim rule |
| Section 508 (US federal) | WCAG 2.0 AA | In force |

WCAG 2.2 removed 4.1.1 Parsing; don't report it as a failure.

## 1. Semantic HTML first (fixes most problems for free)

- Use the native element: `<button>` for actions, `<a href>` for navigation, `<label for>`,
  `<fieldset>/<legend>`, `<table>` with `<th scope>`, `<dialog>`, `<details>`.
  A `<div onclick>` needs role, tabindex, and key handlers, and still usually breaks.
- One `<h1>`, headings in order; landmarks: `<header> <nav> <main> <footer>`; `lang` on `<html>`.
- **First rule of ARIA**: don't use ARIA when a native element does the job. Bad ARIA is worse
  than none (`role="button"` without keyboard support lies to screen readers).
- Never put `aria-hidden="true"` on a focusable element or its ancestor; hide off-screen or
  inactive regions with `inert` instead. A role promises its APG keyboard behavior and
  required states (`aria-expanded`, `aria-selected`, `aria-checked`); keep them in sync.

## 2. Keyboard and focus

- Everything operable by keyboard alone, in a logical tab order; no `tabindex` > 0.
- Visible focus: never `outline: none` without a replacement; use `:focus-visible`. Focused
  element must not be entirely hidden behind sticky headers (2.4.11).
- Dialogs: `dialog.showModal()` (background becomes inert, Esc closes); return focus to the
  trigger on close. Custom widgets follow the ARIA Authoring Practices Guide (APG) keyboard model.
- Moving content (SPA route change, inline errors): move focus or announce via a live region
  (`aria-live="polite"`), sparingly.

## 3. Names, text, and media

- Every control has an accessible name: visible `<label>`, or `aria-label`/`aria-labelledby` for
  icon buttons. Visible label text is contained in the name (2.5.3).
- Images: meaningful `alt`; decorative `alt=""`. Video: captions; audio: transcript.
- Link text makes sense out of context (no bare "click here").
- Help links/contact info repeated across pages appear in the same relative place (3.2.6).
- Verify names and roles in the browser's accessibility tree (DevTools Accessibility pane,
  Playwright `ariaSnapshot`), not by reading the markup.

## 4. Visual

- Contrast ≥ **4.5:1** for body text, ≥ **3:1** for large text (≥ 24 px, or ≥ 18.66 px bold) and for
  UI components, focus indicators, and meaningful graphics (1.4.11).
- Don't convey meaning by color alone (add text/icon). Works at 200% zoom and at 320 CSS px
  width without horizontal scrolling (reflow).
- Targets ≥ 24×24 CSS px or adequately spaced (2.5.8). Drag actions need a single-pointer
  alternative (2.5.7).
- Respect `prefers-reduced-motion`; nothing flashes > 3 times/second.

## 5. Forms and errors

Persistent visible labels (placeholders aren't labels); `autocomplete` tokens on personal data
fields; errors in text, tied to the field (`aria-describedby`, `aria-invalid="true"`), with how
to fix; don't make users re-enter data already given (3.3.7); allow paste and password managers
in login, no cognitive puzzles without an alternative (3.3.8).

## 6. Test (automation finds only part of the issues)

1. **Automated** in CI: axe-core (`@axe-core/playwright`, jest-axe), Lighthouse, pa11y;
   eslint-plugin-jsx-a11y in the editor. Treat as a floor, not a pass.
2. **Keyboard pass**: unplug the mouse; tab through every flow, open/close every widget.
3. **Screen reader**: NVDA + Firefox/Chrome (Windows, free), VoiceOver + Safari (macOS/iOS),
   TalkBack (Android), Orca (Linux). Check names, roles, states, and announcements.
4. **Zoom 200% / 400%** and Windows high-contrast (forced colors) mode.

Report findings as: WCAG criterion number and level, element/selector, user impact (who is
blocked), severity (blocker / serious / minor), fix. Automated rules map to W3C ACT rules;
cite the Understanding page for manual findings.

For accessible charts and dashboards (palettes, text alternatives), see `data-visualization`.
For design-time accessibility (contrast tokens, targets, focus specs, annotations), see `ux-ui-design`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

Automated checks report zero violations, every flow works by keyboard with visible focus, a
screen-reader pass confirms names/roles/states, and contrast and target sizes meet the numbers above.
