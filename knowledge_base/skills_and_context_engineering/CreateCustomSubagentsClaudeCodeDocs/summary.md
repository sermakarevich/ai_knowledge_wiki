# Create custom subagents - Claude Code Docs

**Article:** [Create custom subagents - Claude Code Docs](https://code.claude.com/docs/en/sub-agents) — Anthropic, Claude Code documentation (undated; version notes up to roughly v2.1.281)

## Human Readable TL;DR

A subagent is like a specialist you hand a messy errand to: they go away, read the files, dig through the logs, and come back with a one-paragraph report, so your own desk stays clean. You write each specialist as a small text file saying who they are, what tools they may touch and what they are allowed to do. Think of the tool list as a keycard: a code reviewer gets a card that opens "read" doors but not "edit" doors. Hooks add a security guard at the door as a second line of defence, in case the specialist ignores their own instructions.

## TL;DR

Claude Code subagents are Markdown files with YAML frontmatter (only `name` and `description` are required). Each runs in its own context window with its own system prompt, tools, model and permissions, and returns only a summary to the main conversation. They load from project, user, CLI, managed and plugin scopes, with defined precedence, and the page documents built-in agents (Explore, Plan, general-purpose), tool allow/deny lists, MCP scoping, persistent memory, hooks, forks, nesting and concurrency limits, background runs, compaction and resume. Claude delegates by matching a task to each `description`. You can also force a subagent with an @-mention or `--agent`.

---

## Problem & Motivation

Long coding sessions fill the context window with search results, logs and file contents that the main conversation rarely needs again. That clutter costs money and degrades answer quality. Teams also want different tasks handled with different tool access, models and permissions: a reviewer should not be able to edit code, and a database helper should never write to the database. The page's answer is to push side tasks into isolated workers whose noisy work stays out of the main thread, and to make them configurable as plain files that can be versioned and shared.

## Main Original Ideas

1. **Subagent as a Markdown file.** A definition is a file with YAML frontmatter plus a prompt body. Its location sets scope and priority: project `.claude/agents/` (closest to the working directory wins), user `~/.claude/agents/`, CLI `--agents` JSON (session only), managed settings (highest priority) and plugins. Identity comes from the `name` field, not the folder. Files are hot-reloaded within seconds. Files with a missing name or description, bad YAML or a misplaced `---` are skipped silently, and `--debug` shows why.

2. **Isolation by default, with controlled leakage.** A non-fork subagent starts fresh. It gets its own prompt, the task message, CLAUDE.md files, git status, preloaded skills and a sibling roster, but not the conversation history. Its prompt replaces the default Claude Code prompt entirely. Explore and Plan skip CLAUDE.md and git status to stay cheap.

3. **Tool and permission narrowing.** `tools` is an allowlist and `disallowedTools` a denylist (the denylist is applied first). Both accept MCP patterns. A specifier like `Bash(git push *)` inside `disallowedTools` removes all of Bash, so command-level blocking needs `permissions.deny`. Inline `mcpServers` connect only while the subagent runs, which keeps their tool descriptions out of the main context. Background runs get a fixed subset of built-in tools.

4. **Hooks as a backstop.** A `PreToolUse` hook in a subagent's frontmatter can allow some uses of a tool and block others. The db-reader example is a short bash script that reads the command from stdin, matches SQL write keywords and exits with code 2, which blocks the call and feeds the error back to the model. The prompt tells the agent to refuse writes, and the hook catches the cases where it tries anyway.

5. **Model resolution and forced models.** Order: per-invocation parameter, frontmatter `model` (`inherit` means the main model), `CLAUDE_CODE_SUBAGENT_MODEL`, then the main model. `CLAUDE_CODE_SUBAGENT_MODEL_FORCE=1` overrides all of these. A blocked model falls back to the newest allowed one in its family or to the inherited model.

6. **Persistent memory.** The `memory` field gives a subagent a directory at user, project or local scope. Its first 200 lines or 25KB of `MEMORY.md` are injected, and Read, Write and Edit are enabled automatically. Project scope is recommended because it can be shared through version control.

7. **Forks.** A fork inherits the whole conversation, system prompt, tools and model, and its first request reuses the parent's prompt cache, so it is cheaper than a fresh subagent when shared context matters. It is started with `/subtask` (earlier versions used `/fork`), is on by default in interactive sessions and cannot spawn further forks.

8. **Escalating invocation.** Natural language lets Claude decide, based on descriptions with phrases like "use proactively". An @-mention guarantees the subagent runs for one task. `--agent <name>` or the `agent` setting makes the whole session adopt that subagent's prompt, tools and model.

## Key Findings

Descriptions are the routing mechanism, and they have a budget. If the non-built-in descriptions together exceed 15,000 tokens, Claude Code warns at startup, though every subagent still loads. The recommended fix is short descriptions, with detail moved into the system prompt, which loads only when that subagent runs.

Nesting is allowed by default up to three layers (`CLAUDE_CODE_MAX_SUBAGENT_SPAWN_DEPTH` changes it). At 20 concurrent subagents the next spawn fails with "Concurrent subagent limit reached" (`CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS` changes it), and there is no cap on the total per session. Each invocation is a new instance. Continuing work means resuming through SendMessage, which keeps full history, except for the one-shot Explore and Plan.

Several security behaviours are worth knowing. Plugin subagents ignore `hooks`, `mcpServers` and `permissionMode`. Project-level frontmatter hooks and inline MCP servers run only after folder trust. A subagent cannot declare `bypassPermissions`. Agent messages never count as approval of a permission prompt. Background subagents surface every permission prompt in the main session, and a session-long grant applies to the whole session.

Lifecycle details: subagents compact automatically under the same rules as the main conversation, and their transcripts survive main-conversation compaction and are deleted after 30 days by default. A hit `maxTurns` limit returns partial output that Claude can resume. API errors are handled differently in the foreground and the background. Foreground returns partial text, and background marks the run failed with the last output.

The page is also frank about when not to use subagents. Skills suit reusable workflows in the main context, and the main conversation suits iterative or latency-sensitive work. `/btw` answers questions about the existing conversation with no tools.

## Suggestions & Future Directions

The docs recommend keeping subagents focused on one task, writing descriptions that single out one agent, granting the minimum tools, and checking project subagents into version control. For layered safety, combine prompt instructions with hooks. They suggest disabling unwanted agents with `Agent(...)` deny rules. They point next to plugins for sharing agents, the Agent SDK for programmatic use and MCP servers for external tools. Many behaviours are gated by version numbers (v2.1.206 to v2.1.281), so readers should check their installed version, since the feature set is moving quickly.

## Authors & Institutions

Anthropic, published as part of the official Claude Code documentation. No individual authors are named.
