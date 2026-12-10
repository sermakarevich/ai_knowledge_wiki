# Agent Tooling and Harness Docs

Part of [[../skills_and_context_engineering|skills_and_context_engineering]] — The tooling layer: tool use, MCP servers, subagents, infra docs, and why products need evals.

## Papers

- [[AdvancedToolUse/summary]] — Anthropic beta tools let Claude load tools on demand, call them via code, and learn from examples: 85% fewer tool tokens, 37% fewer overall.
- [[ToolUseWithClaude/summary]] — Claude returns structured tool calls; client tools run in your app, server tools on Anthropic, steered by tool_choice.
- [[MessagesApiGuide/summary]] — Anthropic's stateless Messages API: full history sent each call, system messages, prefilling, image input; contrasted with Claude Managed Agents.
- [[CreateCustomSubagentsClaudeCodeDocs/summary]] — Subagents are Markdown-defined specialists with their own context, tools and permissions; they handle messy errands and return only a short summary.
- [[RunClaudeCodeProgrammatically/summary]] — `claude -p` runs Claude Code non-interactively in scripts and CI, with JSON output, `--bare` reproducibility, and explicit permission flags.
- [[Beads/summary]] — Beads (`bd`) is a Dolt-backed CLI issue tracker for AI agents: hash ids, typed dependency graph, atomic claims, and computed "ready" work.
- [[YourAiProductNeedsEvals/summary]] — AI products succeed by iterating fast on cheap tests, human-reviewed traces and a human-aligned LLM judge, which also yields fine-tuning data.

- [[McpServerArchitecturePatterns/summary]] — Catalogs MCP server patterns from production servers, finding tool-selection accuracy drops past 10-30 tools depending on model size.
