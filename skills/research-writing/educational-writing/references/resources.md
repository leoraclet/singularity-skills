# Educational Writing: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [Revised Bloom's taxonomy (Iowa State CELT)](https://celt.iastate.edu/prepare-and-teach/design-your-course/blooms-taxonomy/) — verbs per level for observable objectives
- [CAST Universal Design for Learning Guidelines](https://udlguidelines.cast.org/) — designing material that works for varied learners
- [WCAG 2.2](https://www.w3.org/TR/WCAG22/) — accessibility for online course material

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Online book/course notes with exercises | [Jupyter Book](https://jupyterbook.org/) | BSD-3; executable code, collapsible solutions |
| Textbooks with PDF/EPUB/web output | [Quarto](https://quarto.org/) | MIT (core); books, callouts, cross-refs |
| Open textbook authoring | [PreTeXt](https://pretextbook.org/) | GPL; math-heavy textbooks, multiple outputs |
| Spaced-retrieval decks for learners | [Anki](https://apps.ankiweb.net/) | AGPL-3.0 (desktop); companion flashcards |
| Interactive exercises in the web | [H5P](https://h5p.org/) | MIT; quizzes and drag-and-drop in LMSs |
| Course delivery | [Moodle](https://moodle.org/) | GPL-3.0; quizzes aligned to objectives |
| Readability spot check | [Hemingway Editor](https://hemingwayapp.com/) | Free web version; rough signal only |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Companion flashcard decks | [Anki MCP Server](https://github.com/ankimcp/anki-mcp-server) | Community, MIT; via AnkiConnect or the in-Anki addon; creates and edits cards, so confirm writes |
| Executable Jupyter Book notebooks | [Jupyter MCP Server](https://github.com/datalayer/jupyter-mcp-server) | Community (Datalayer), BSD-3-Clause; runs cells in a live kernel; local stdio or hosted |

No mature MCP server as of Nov 2026 for Quarto, PreTeXt, H5P or Moodle; use their CLIs or web APIs.

## Learning (books, courses, guides)
- [The Learning Scientists](https://www.learningscientists.org/) — free summaries of six evidence-based strategies (retrieval, spacing, interleaving, worked examples)
- [Dunlosky et al. 2013, Improving Students' Learning](https://journals.sagepub.com/doi/10.1177/1529100612453266) — which study techniques have strong evidence
- [Cepeda et al. 2008, Spacing effects in learning (Psychological Science)](https://pubmed.ncbi.nlm.nih.gov/19076480/) — optimal first review gap as a fraction of the retention interval
- *Multimedia Learning* (Richard Mayer, 3rd ed.) — the multimedia principles (contiguity, coherence, signaling, redundancy)
- *Understanding by Design* (Wiggins and McTighe, ASCD) — the backward-design method: objectives, evidence, then content
- *How Learning Works* (Ambrose et al.) — seven research-based principles for course design
- *Make It Stick* (Brown, Roediger, McDaniel) — retrieval and spacing for authors and learners
- *Efficiency in Learning* (Clark, Nguyen, Sweller) — cognitive load and worked examples for training material
- *Design for How People Learn* (Julie Dirksen) — practical instructional design for training

## Quick references and cheat sheets
- [Deans for Impact: The Science of Learning](https://deansforimpact.org/resources/the-science-of-learning/) — 6-page summary of cognitive principles with citations

## Communities / where experts answer
- [Write the Docs](https://www.writethedocs.org/) — tutorial and training writers
- [r/instructionaldesign](https://www.reddit.com/r/instructionaldesign/) — practitioners in course and training design
