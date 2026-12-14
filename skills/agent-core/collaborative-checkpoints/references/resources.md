# Collaborative Checkpoints: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [Microsoft Guidelines for Human-AI Interaction](https://www.microsoft.com/en-us/research/project/guidelines-for-human-ai-interaction/) — 18 validated guidelines (make clear what the system can do, support correction, scope services when in doubt).
- [Google PAIR People + AI Guidebook](https://pair.withgoogle.com/guidebook/) — feedback, control, and calibrating user trust.
- [Anthropic: Building effective agents](https://www.anthropic.com/research/building-effective-agents) — when agents should pause for human feedback at checkpoints.
- [Claude Code: permission modes](https://code.claude.com/docs/en/permissions) — harness-level autonomy levels and approval gates.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Decision log in the repo | [MADR](https://adr.github.io/madr/) templates | MIT/CC0; Markdown ADRs next to the code |
| Decision log tooling | [adr-tools](https://github.com/npryce/adr-tools) | GPL-3.0; simple CLI, low maintenance but stable |
| Progress visible to others | GitHub/GitLab PR descriptions and issues | Free; keep the log where the work lives |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Post progress and decisions on PRs and issues | [github-mcp-server](https://github.com/github/github-mcp-server) | Official (GitHub), MIT; `--toolsets issues,pull_requests`; remote or stdio; `gh` CLI often enough |

## Learning (books, courses, guides)
- [ADR overview (adr.github.io)](https://adr.github.io/) — decision record formats: decision, context, consequences, alternatives.
- [HBR: How to write email with military precision (BLUF)](https://hbr.org/2016/11/how-to-write-email-with-military-precision) — bottom line up front for checkpoint messages.
- [Shape Up, ch. "Show Progress"](https://basecamp.com/shapeup) — hill charts: report known vs unknown work, not percent done.
- *Radical Candor*, Kim Scott — disagreeing directly while caring; the "say it once, with evidence" stance.
- *Crucial Conversations*, Patterson et al. — raising surprises and disagreement under stakes.
