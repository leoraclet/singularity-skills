# MCP Servers: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [Model Context Protocol](https://modelcontextprotocol.io/) — spec, concepts, SDKs.
- [MCP specification](https://modelcontextprotocol.io/specification/latest) — transports, authorization (OAuth), security best practices.
- [Official MCP Registry](https://registry.modelcontextprotocol.io/) — publisher-verified server metadata ([repo](https://github.com/modelcontextprotocol/registry)).
- [Claude Code MCP docs](https://code.claude.com/docs/en/mcp) — `claude mcp add`, scopes, `.mcp.json`, OAuth.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Debug/inspect a server | [MCP Inspector](https://github.com/modelcontextprotocol/inspector) | Official; lists tools, calls them by hand |
| Reference servers | [modelcontextprotocol/servers](https://github.com/modelcontextprotocol/servers) | filesystem, git, fetch, memory, time, sequentialthinking, everything (test server) |
| Build a server | [Python SDK](https://github.com/modelcontextprotocol/python-sdk) / [TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk) | MIT; official; FastMCP-style decorators in Python SDK |

## MCP servers
Cross-domain servers useful in most tasks (vet per [SKILL.md](../SKILL.md) before installing):

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Version-specific library docs | [Context7](https://github.com/upstash/context7) | Upstash, MIT; still check the version it returns |
| GitHub issues, PRs, Actions, code search | [github-mcp-server](https://github.com/github/github-mcp-server) | GitHub, MIT; `--read-only`, `--toolsets`; remote or local |
| Browser automation, web app checks | [Playwright MCP](https://github.com/microsoft/playwright-mcp) | Microsoft, Apache-2.0; accessibility-tree based |
| Local files outside the workspace | [filesystem](https://github.com/modelcontextprotocol/servers/tree/main/src/filesystem) | Reference; restrict to explicit allowed dirs |
| Fetch a web page as markdown | [fetch](https://github.com/modelcontextprotocol/servers/tree/main/src/fetch) | Reference; output is untrusted |

## Learning
- [MCP security best practices](https://modelcontextprotocol.io/specification/latest/basic/security_best_practices) — confused deputy, token passthrough, session hijacking.
- [Simon Willison: the lethal trifecta](https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/) — why private data + untrusted input + egress is dangerous.
- [OWASP Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/) — prompt injection, excessive agency.
- [MCP 2026-07-28 changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog) — current revision: stateless protocol, HTTP+SSE and Dynamic Client Registration deprecated.
- [Invariant Labs: tool poisoning attacks](https://invariantlabs.ai/blog/mcp-security-notification-tool-poisoning-attacks) — hidden instructions in tool descriptions; rug-pull updates.
- [Anthropic: Code execution with MCP](https://www.anthropic.com/engineering/code-execution-with-mcp) — tool-definition and intermediate-result token costs; filtering in code.

## Communities
- [MCP GitHub discussions](https://github.com/modelcontextprotocol/modelcontextprotocol/discussions) — spec and SDK questions.
