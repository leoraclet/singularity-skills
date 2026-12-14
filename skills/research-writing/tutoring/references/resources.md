# Tutoring: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Primary research (cite these, not summaries)
- [Bastani et al. 2025, Generative AI without guardrails can harm learning (PNAS)](https://www.pnas.org/doi/10.1073/pnas.2422633122) — unrestricted AI hurt exam scores; hint-only tutor did not
- [Dunlosky et al. 2013, Improving Students' Learning](https://journals.sagepub.com/doi/10.1177/1529100612453266) — evidence ratings for retrieval, spacing, interleaving, rereading
- [Cepeda et al. 2008, Spacing effects in learning (Psychological Science)](https://pubmed.ncbi.nlm.nih.gov/19076480/) — optimal first review gap as a fraction of the retention interval
- [Roediger and Karpicke 2006, Test-enhanced learning](https://journals.sagepub.com/doi/10.1111/j.1467-9280.2006.01693.x) — retrieval practice beats restudy
- [Bloom 1984, The 2 Sigma Problem](https://journals.sagepub.com/doi/10.3102/0013189X013006004) — effect of mastery-based one-to-one tutoring
- [Kalyuga 2007, Expertise reversal effect](https://link.springer.com/article/10.1007/s10648-007-9054-3) — why worked examples help novices and slow experts
- [IES Practice Guide: Organizing Instruction and Study](https://ies.ed.gov/ncee/wwc/PracticeGuide/1) — US Dept. of Education summary of spacing, worked examples, quizzing

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Spaced review schedule | [Anki](https://apps.ankiweb.net/) (FSRS scheduler) | AGPL-3.0 desktop, free; iOS app paid |
| Practice problems with hints | [Khan Academy](https://www.khanacademy.org/) | Free; mastery-based exercises |
| Progress state between sessions | Plain Markdown or YAML in the learner's notes file | Goal, mastery per concept, misconception log, next review date |
| Quick quizzes | [H5P](https://h5p.org/) | MIT; interactive question types |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Spaced review decks | [Anki MCP Server](https://github.com/ankimcp/anki-mcp-server) | Community, MIT; via AnkiConnect or the in-Anki addon; creates and edits cards, so confirm writes |
| Background reading lookups | [wikipedia-mcp](https://github.com/Rudra-ravi/wikipedia-mcp) | Community, MIT; search and read articles; verify against the cited sources |

Keep learner progress in the notes file, not only in an MCP-backed store.

## Learning (books, courses, guides)
- [The Learning Scientists](https://www.learningscientists.org/) — free posters and guides on six learning strategies
- [Retrieval Practice (Pooja Agarwal)](https://www.retrievalpractice.org/) — free guides for using retrieval in teaching
- *Make It Stick* (Brown, Roediger, McDaniel) — retrieval, spacing, interleaving, desirable difficulties
- *How Learning Works* (Ambrose et al.) — prior knowledge, misconceptions, feedback, mastery
- *Why Don't Students Like School?* (Daniel Willingham, 2nd ed.) — cognitive science for teachers
- [Deans for Impact: The Science of Learning](https://deansforimpact.org/resources/the-science-of-learning/) — 6-page summary with citations

## Communities / where experts answer
- [Matheducators Stack Exchange](https://matheducators.stackexchange.com/) — teaching and misconception questions
- [r/learnprogramming](https://www.reddit.com/r/learnprogramming/) — common novice misconceptions in programming
