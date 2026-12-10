# Agent Harnesses and Tooling

Part of [[../coding_agents|coding_agents]] — The tools themselves: terminal agents, IDE harnesses, model routers, and how the flagship coding products work.

## Papers

- [[ForgeCode/summary]] — Rust 24-crate terminal coding agent: 30+ LLM providers via 6 wire formats, SQLite-persisted conversations, MCP client, ZSH-prompt integration via `:` widget.
- [[PiCodingAgent/summary]] — Minimal terminal coding agent (TypeScript) with 4 built-in tools and a full-replacement extension API; deliberately omits MCP, plan mode, and sub-agents — those belong in user extensions.
- [[AiderUsage/summary]] — Terminal pair programmer: point aider at files, describe changes in plain English. It rewrites code, shows diffs, auto-commits via git.
- [[ClaudeCodeOverview/summary]] — Terminal-native AI teammate that reads codebases, makes multi-file edits, verifies work, and automates chores via CLAUDE.md, MCP, and scheduled agents.
- [[Composer2TechnicalReport/summary]] — Cursor's Composer 2 (Kimi K2.5 + RL in realistic harness) matches frontier on coding benchmarks at lower cost.
- [[ClaudeCodeForJavaDevelopers/summary]] — Claude Code suits Java because the compiler catches AI mistakes instantly; clear examples and iterative review yield better services and tests.

- [[ByoCodingAgent/summary]] — Teaches coding-agent internals through a small Go harness wiring chat LLMs to tools, terminal UI, session memory, and MCP with bilingual exercises.
- [[KimiCodeDocs/summary]] — Documents a terminal coding agent with membership-bundled quotas, multi-model provider switching, Markdown skills, MCP tools, and a rule-based permission engine.
- [[AgentAsARouter/summary]] — Routes coding tasks via a small orchestrator, sandbox verifier, and online memory loop, achieving lowest cumulative regret on a 10k-task routing benchmark across eight frontier models.
