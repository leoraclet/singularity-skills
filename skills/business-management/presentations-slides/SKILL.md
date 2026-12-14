---
name: presentations-slides
description: Building and delivering presentations and slide decks — audience analysis, storyline (SCQA, Minto pyramid, one message per slide with action titles), data slides, slide design (contrast, fonts, whitespace), tool choice (PowerPoint, Google Slides, Keynote, LibreOffice Impress, reveal.js, Marp, Slidev, Typst with Touying, LaTeX Beamer), investor pitch decks, technical talks and live demos, rehearsal and delivery, handouts and accessible slides. Use when making a deck, structuring a talk or pitch, rewriting slide titles, turning a report into slides, choosing a slides tool or slides-as-code, preparing a conference talk or demo, or rehearsing a presentation. Mots-clés FR — présentation, diaporama, slides, support de présentation, PowerPoint, pitch deck, soutenance, keynote, prise de parole en public, exposé, conférence, démo, storytelling, plan de présentation
license: MIT
---

# Presentations and Slides

A deck is an argument, not a document dump. Write the storyline as text first; slides come
last. If the deck must also be read without a speaker, build two artifacts: slides for the
room and a written memo or handout.

Related: charts `data-visualization`; explaining technical ideas `explaining-concepts`;
investor funding context and what investors ask `fundraising-france`; business plan numbers
`business-strategy-planning`; diagrams `technical-diagrams`; slide typesetting tools
`typst`, `latex`; screen recording `obs-studio`; persuading in meetings `negotiation`.

## 1. Audience and goal (5 minutes, saves hours)

Write three lines: **who** (role, what they know, what they fear), **what they should do or
decide** after the talk, **constraints** (time, format, live/remote, read later or not). A
decision-maker deck leads with the answer; a teaching talk leads with the problem.

## 2. Storyline

1. **SCQA** for the opening: Situation (shared context) → Complication (what changed) →
   Question (implied) → Answer (your main message). Executives: Answer first.
2. **Minto pyramid**: main message on top; 3 (max 5) supporting arguments; each backed by
   data. Arguments are either a logical chain or a grouped list, MECE.
3. Write every slide title as an **action title**: a full sentence stating the takeaway
   ("Churn halved after onboarding change"), not a topic ("Churn"). Read only the titles in
   order: they must tell the whole story (the "ghost deck" test).
4. One message per slide. If a slide needs two titles, split it.
5. Time budget: about 1-2 minutes per content slide; a 20-minute talk ≈ 10-15 slides.
   Keep a backup appendix for detail and Q&A.

## 3. Data slides

- Title states the conclusion; the chart proves it; highlight the relevant series in color,
  the rest in grey; label directly, drop legends where possible (`data-visualization`).
- One chart per slide; round numbers (3 significant figures max); show the comparison
  (vs target, vs last year), units and source in a footer.
- Tables only for lookup; otherwise convert to a chart or 3 key numbers.

## 4. Design rules

- Contrast at least 4.5:1 for text (WCAG); avoid pure red/green coding.
- Body text ≥ 24 pt in a room (≥ 18 pt absolute floor); titles 32-44 pt; 1-2 fonts.
- Whitespace and alignment grid; max ~6 lines of text; no paragraph slides for live talks.
- Consistent template: title position, colors, footer with page number.
- Images full-bleed or not at all; licensed (own, CC, stock); no clip art.
- Builds/animations only to reveal steps of reasoning; no transitions for decoration.
- 16:9 by default; check the venue projector and remote share (fonts embedded or exported PDF).

## 5. Tool choice

| Need | Tool | Notes |
|---|---|---|
| Corporate, templates, collaboration with non-technical people | PowerPoint, Google Slides | Use slide masters; PowerPoint Designer and Copilot exist; export PDF for sharing |
| Mac, polished visuals | Keynote | Export PPTX/PDF for others |
| Free desktop office | LibreOffice Impress | Opens PPTX; check fonts and layout after import |
| Slides as Markdown, fast | Marp (`marp-cli`) | MIT; Markdown → HTML/PDF/PPTX; VS Code extension |
| Developer talks, live code, Vue components | Slidev | MIT; Markdown + Vue, presenter mode, code highlighting with steps, export PDF |
| Web-native, interactive | reveal.js | MIT; HTML, speaker notes, Markdown plugin; Quarto can render to it |
| Math-heavy, Typst users | Typst + Touying | MIT; fast compile, themes, step reveals (`typst`) |
| Academic, LaTeX users | Beamer | LPPL; mature, slow compile; `latex` |

Default: the audience's or organization's tool when others must edit; slides-as-code (Marp
or Slidev) for technical talks under version control. Keep sources in git, export PDF for
distribution. For generating .pptx programmatically, python-pptx works with a template file.

## 6. Investor pitch deck

10-15 slides, readable in 3 minutes without you (investors skim): problem, solution, why
now, market (bottom-up), product (screenshots/demo), traction (numbers with dates), business
model and unit economics, competition (honest positioning, not a fake quadrant where you win
everything), go-to-market, team (why you), financials summary, the ask and use of funds with
milestones. Send a short PDF version; present a lighter version. Funding instruments and
French specifics: `fundraising-france`. Traction slide = the chart that makes the deck.

## 7. Technical talks and live demos

- One idea the audience should leave with; show the problem before the solution; code on
  slides ≤ ~15 lines, large font, highlight the lines being discussed.
- Live demo: script it, pre-load data, increase font and zoom, disable notifications, use a
  clean profile, work offline where possible, and record a fallback video. If it fails, switch
  to the recording in under 30 seconds.
- Conference submission: title promises a concrete outcome; abstract states problem,
  approach, what attendees will learn.

## 8. Rehearsal and delivery

- Rehearse out loud at least 3 times, timed, once with a colleague asking hard questions.
  Cut content, never speed up.
- Memorize the first 30 seconds and the closing call to action. Speaker notes: bullet cues,
  not full sentences.
- Remote: camera at eye level, external mic, share a single window, check bandwidth, have the
  PDF ready to send. In person: check the room, adapter (HDMI/USB-C), clicker, backup on USB.
- Q&A: repeat the question, answer briefly, bridge back to the message; "I'll check and come
  back to you" beats guessing. Prepare the 5 most likely hard questions with backup slides.

## 9. Handouts and accessibility

- Share PDF with notes or a separate memo; slide titles should still tell the story alone.
- Accessibility: real slide titles (screen readers navigate by them), alt text on images
  and charts, logical reading order (check the Selection Pane / accessibility checker),
  captions for videos, no information by color alone, readable contrast, avoid flashing.
- Export tagged PDF where the tool supports it; for public bodies in France, documents fall
  under RGAA expectations (`web-accessibility`).

## Traps

| Trap | Fix |
|---|---|
| Topic titles ("Results", "Market") | Action titles; ghost-deck test |
| Report pasted into slides | Separate memo; slides carry one message each |
| Ending on "Questions?" | End on the message and the ask; Q&A before the final slide |
| Reading the slides aloud | Fewer words on the slide, story in the speech |
| Demo depends on venue Wi-Fi | Offline setup and recorded fallback |
| Fonts missing on the venue laptop | Embed fonts or present from PDF |
| 40 slides for 20 minutes | Time budget; appendix for the rest |

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

- Audience, desired decision or action, and constraints are written.
- Reading only the slide titles tells the full argument (ghost deck passes).
- Every data slide states its conclusion in the title and cites the source.
- The deck fits the time budget in a timed rehearsal, with a backup appendix.
- Contrast, font size, alt text, and the accessibility checker pass; a PDF version exists.
