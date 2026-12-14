# Skill Authoring: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [Agent Skills specification](https://agentskills.io/specification) — the open format: folder layout, frontmatter keys, limits.
- [Claude Agent Skills overview](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview) — progressive disclosure, how skills load.
- [Claude skill authoring best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices) — concise bodies, descriptions, degrees of freedom, evaluation.
- [Claude Code: skills](https://code.claude.com/docs/en/skills) — where skills live and how Claude Code discovers them.
- [Anthropic: Equipping agents for the real world with Agent Skills](https://www.anthropic.com/research/equipping-agents-for-the-real-world-with-agent-skills) — design rationale.
- [skills-ref reference validator](https://github.com/agentskills/agentskills) — `skills-ref validate ./skill` checks spec frontmatter and naming.
- [Claude Code best practices](https://code.claude.com/docs/en/best-practices) — rules that cannot have exceptions belong in hooks, not stronger wording.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Validate skills in this repo | `python3 tools/skills.py validate` | Local; run after every change |
| Reference skills and skill-creator | [anthropics/skills](https://github.com/anthropics/skills) | Apache-2.0 (most); examples incl. a skill-creator skill |
| Eval-driven skill testing patterns | [obra/superpowers](https://github.com/obra/superpowers) | MIT; "writing-skills" TDD-for-skills approach |
| Running evals on prompts | [promptfoo](https://github.com/promptfoo/promptfoo) | MIT; regression tests for prompts/agents |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Run prompt/agent evals from the agent | [promptfoo MCP](https://www.promptfoo.dev/docs/integrations/mcp-server/) | Official (promptfoo), MIT; `promptfoo mcp`; stdio or HTTP |

Validation here needs no server: run `python3 tools/skills.py validate` via shell.

## Learning (books, courses, guides)
- [Anthropic: Effective context engineering for AI agents](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents) — why minimal, high-signal instructions work.
- [Claude prompt engineering overview](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview) — clarity, examples, structure for instruction text.
- [Anthropic: Writing effective tools for agents](https://www.anthropic.com/research/writing-tools-for-agents) — evaluation loop applies to skills too.

## Communities / where experts answer
- [anthropics/skills discussions and issues](https://github.com/anthropics/skills/issues) — format questions and examples.
