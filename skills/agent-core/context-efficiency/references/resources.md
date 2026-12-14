# Context Efficiency: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [Anthropic: Effective context engineering for AI agents](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents) — just-in-time retrieval, compaction, note-taking, sub-agents.
- [Claude prompt caching docs](https://platform.claude.com/docs/en/build-with-claude/prompt-caching) — why stable prefixes first keep caches valid.
- [Claude Code: manage costs and context](https://code.claude.com/docs/en/costs) — /compact, /clear, subagents, token-saving practice.
- [OWASP Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/) — prompt injection (LLM01): treat tool and web output as data.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Code/text search | [ripgrep](https://github.com/BurntSushi/ripgrep) | MIT/Unlicense; fast, respects .gitignore |
| Structural code search | [ast-grep](https://ast-grep.github.io/) | MIT; match syntax trees, not text |
| JSON projection | [jq](https://jqlang.org/) | MIT; print only the fields you need |
| Symbol navigation | Language servers via LSP ([spec](https://microsoft.github.io/language-server-protocol/)) | Free; find references without reading files |
| Code map / outline | [universal-ctags](https://github.com/universal-ctags/ctags) | GPL-2.0; signatures before content |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Symbol-level navigation (find symbol, references) via LSP | [Serena](https://github.com/oraios/serena) | Community (Oraios), GPL-3.0-or-later (SolidLSP part MIT); wraps language servers; stdio |
| Structural code search | [ast-grep-mcp](https://github.com/ast-grep/ast-grep-mcp) | Official (ast-grep), MIT; needs `ast-grep` CLI; stdio |

## Learning (books, courses, guides)
- [Lost in the Middle (Liu et al., 2023)](https://arxiv.org/abs/2307.03172) — evidence that mid-context facts get ignored.
- [How Long Contexts Fail (Drew Breunig)](https://www.dbreunig.com/2025/06/22/how-contexts-fail-and-how-to-fix-them.html) — poisoning, distraction, confusion, clash.
- [Anthropic: Effective harnesses for long-running agents](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents) — progress files and state that survive context resets.
- [Chroma: Context Rot](https://www.trychroma.com/research/context-rot) — measured degradation as input length grows.
- [Anthropic: Code execution with MCP](https://www.anthropic.com/engineering/code-execution-with-mcp) — filter large results in code; pass data via files, not context.
- [Claude Code best practices](https://code.claude.com/docs/en/best-practices) — `/clear` between tasks; restart after two failed corrections.

## Quick references and cheat sheets
- Command forms for bounded output: `shell-for-agents` [commands.md](../../shell-for-agents/references/commands.md).
