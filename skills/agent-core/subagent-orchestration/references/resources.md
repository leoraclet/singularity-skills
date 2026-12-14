# Subagent Orchestration: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [Claude Code: subagents](https://code.claude.com/docs/en/sub-agents) — defining agents, tool scoping, isolated context.
- [Claude Agent SDK: subagents](https://code.claude.com/docs/en/agent-sdk/subagents) — programmatic delegation from your own harness.
- [Anthropic: How we built our multi-agent research system](https://www.anthropic.com/research/multi-agent-research-system) — orchestrator-worker pattern, brief quality, token cost.
- [Anthropic: Building effective agents](https://www.anthropic.com/research/building-effective-agents) — parallelization, orchestrator-workers, evaluator-optimizer.
- [OpenAI Agents SDK: handoffs](https://openai.github.io/openai-agents-python/handoffs/) — same patterns in another stack.
- [Claude Code best practices: subagent costs](https://code.claude.com/docs/en/best-practices) — when subagents pay off, cheaper models for simple jobs, tool-restricted reviewers.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Agent graphs, fan-out/fan-in | [LangGraph](https://github.com/langchain-ai/langgraph) | MIT; explicit state and control flow |
| Multi-agent conversations | [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/) | MIT; successor to AutoGen (archived), see the [migration guide](https://learn.microsoft.com/en-us/agent-framework/migration-guide/from-autogen/) |
| Isolated parallel edits | [git worktree](https://git-scm.com/docs/git-worktree) | GPL-2.0; one working tree per agent, disjoint paths |
| Tracing agent runs | [Langfuse](https://github.com/langfuse/langfuse) | MIT core; see what each agent actually did |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Inspect traces of agent runs | [Langfuse MCP](https://langfuse.com/docs/api-and-data-platform/features/mcp-server) | Official (Langfuse), MIT core; built into Langfuse, remote; old standalone repo is archived |
| Shared notes across agents | [memory](https://github.com/modelcontextprotocol/servers/tree/main/src/memory) | Reference, MIT; JSON knowledge graph; a shared file on disk is usually simpler |

## Learning (books, courses, guides)
- [Cognition: Don't build multi-agents](https://cognition.com/blog/dont-build-multi-agents) — the counter-case: context loss and conflicting decisions between agents.
- [Anthropic: Effective context engineering for AI agents](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents) — sub-agents as context isolation.
- [Why Do Multi-Agent LLM Systems Fail? (Cemri et al., 2025)](https://arxiv.org/abs/2503.13657) — taxonomy of failures: spec issues, inter-agent misalignment, weak verification.
