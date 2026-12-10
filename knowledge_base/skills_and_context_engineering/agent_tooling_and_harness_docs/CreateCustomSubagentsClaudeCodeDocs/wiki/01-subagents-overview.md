> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Subagents Overview, Built-in Agents and Quickstart

**In one sentence:** Subagents are specialized assistants that run in their own context window with their own system prompt, tools and permissions, so side tasks (searches, logs, file reads) stay out of the main conversation; Claude Code ships built-in ones (Explore, Plan, general-purpose, helpers) and lets you create your own as Markdown files with YAML frontmatter, whose location sets scope and priority.

## Key points
- A subagent does noisy work (search results, logs, file contents) in its own context window and returns only a summary; it also sends its own requests, which count toward the same usage limits as the main conversation.
- Claude decides when to delegate by matching the task to each subagent's `description`; if the combined descriptions of non-built-in subagents exceed 15,000 tokens, Claude Code warns at startup with the total token count, and the fix is to trim descriptions and move detail into the system prompt (which loads only when that subagent runs).
- Explore and Plan skip CLAUDE.md files and the git status snapshot to stay fast and cheap; every other built-in and custom subagent loads both, unless its definition sets `omitClaudeMd`.
- Explore is a read-only search agent (Write and Edit denied) with thoroughness levels `quick`, `medium` and `very thorough`; Plan is a read-only research agent used in plan mode; general-purpose has every tool available to subagents and handles multi-step work that mixes exploration and modification.
- Built-in subagents can be restricted: `permissions.deny` for a specific type or the Agent tool itself, `CLAUDE_CODE_DISABLE_EXPLORE_PLAN_AGENTS=1` (v2.1.198+) to drop only Explore and Plan, and `CLAUDE_AGENT_SDK_DISABLE_BUILTIN_AGENTS=1` in non-interactive mode and the Agent SDK to remove all built-ins.
- A custom subagent is a Markdown file with YAML frontmatter (name, description, tools, model) plus a system prompt; saving it in `~/.claude/agents/` makes it available in every project, while `.claude/agents/` scopes it to one project.
- When several subagents share a name, the higher-priority location wins: managed settings (1, highest), `--agents` CLI flag (2), `.claude/agents/` (3), `~/.claude/agents/` (4), plugin `agents/` directory (5, lowest).
- A running session does not detect a newly created `~/.claude/agents/` directory; restart Claude Code if Claude cannot find a new subagent.

---

## Documentation Index
The page begins with a pointer to the complete documentation index at `/docs/llms.txt`: "Use this file to discover all available pages before exploring further."

## What subagents are
Subagents are "specialized AI assistants that handle specific types of tasks." Use one when a side task would flood the main conversation with search results, logs or file contents you won't reference again. Define a custom subagent when you keep spawning the same kind of worker with the same instructions.

Each subagent has its own context window, custom system prompt, specific tool access and independent permissions. When a task matches a subagent's description, Claude delegates to it, and it works independently and returns results.

Related features for other needs:
- Many independent parallel sessions monitored from one place: background agents.
- Separate sessions that pass messages to each other: cross-session messaging.
- A coordinated team of sessions Claude spawns and supervises: agent teams.

Subagents help you:
- Preserve context by keeping exploration and implementation out of the main conversation
- Enforce constraints by limiting which tools a subagent can use
- Reuse configurations across projects with user-level subagents
- Specialize behavior with focused system prompts for specific domains
- Control costs by routing tasks to faster, cheaper models like Haiku

## Built-in subagents
Each built-in inherits the parent conversation's permission rules; most run with a restricted tool set.

| Agent | Model | Tools | Purpose |
|---|---|---|---|
| Explore | Main conversation's model (see below) | Read-only; Write and Edit denied | File discovery, code search, codebase exploration |
| Plan | Inherits from main conversation, unless `CLAUDE_CODE_SUBAGENT_MODEL` forces one onto every subagent | Read-only; Write and Edit denied | Codebase research for planning (used in plan mode) |
| General-purpose | `CLAUDE_CODE_SUBAGENT_MODEL` model if set and nothing assigns a model another way, otherwise main conversation's model | Every tool available to subagents | Complex research, multi-step operations, code modifications |

**Explore model detail.** When the main conversation runs Fable: with a Claude subscription, an Anthropic Console account, or an LLM gateway via `ANTHROPIC_BASE_URL`, Explore runs on the Opus model the `opus` alias resolves to; on Amazon Bedrock, Google Cloud's Agent Platform, Microsoft Foundry, Claude Platform on AWS, or a Claude apps gateway, it stays on the main conversation's model. A user or project subagent named Explore overrides the built-in and keeps its own model field, so `model: haiku` runs exploration on a cheaper model.

**When Claude delegates.** Explore: searching or understanding a codebase without changes (keeps results out of the main context). Plan: in plan mode, so exploration stays in a separate window while the main conversation remains read-only. General-purpose: tasks needing both exploration and modification, complex reasoning to interpret results, or multiple dependent steps.

### Other helper agents
Typically invoked automatically.

| Agent | Model | When Claude uses it |
|---|---|---|
| claude | None of its own; follows the model order when spawned as a subagent | Task doesn't fit a more specialized agent; catch-all with every tool available to subagents; also the default agent for a dispatched background session (its starting permission mode depends on how the session started) |
| statusline-setup | Sonnet | When you run `/statusline` |
| claude-code-guide | Haiku | When you ask questions about Claude Code features |

### Restricting built-ins
Built-ins are registered by default in interactive sessions.
- Block a specific built-in type: add it to `permissions.deny`.
- Prevent delegation to any subagent: deny the Agent tool itself in `permissions.deny`.
- Remove only Explore and Plan: `CLAUDE_CODE_DISABLE_EXPLORE_PLAN_AGENTS=1` (requires v2.1.198+); Claude then reads files directly.
- Non-interactive mode and Agent SDK: `CLAUDE_AGENT_SDK_DISABLE_BUILTIN_AGENTS=1` removes all built-in types so only your own remain.
- An Agent tool call that omits `subagent_type` fails with `subagent_type is required` when the session has no general-purpose subagent to fall back on.

## Quickstart: create your first subagent
Subagents are Markdown files with YAML frontmatter; ask Claude to write one or write the file yourself. The walkthrough builds a user-level code-review subagent.

1. **Ask Claude to create it.** Example prompt: "Create a personal code-improver subagent in ~/.claude/agents/ that scans files and suggests improvements for readability, performance, and best practices. It should explain each issue, show the current code, and provide an improved version. Make it read-only and have it use Sonnet."
2. **Review the file** `~/.claude/agents/code-improver.md`. Resulting frontmatter: `name: code-improver`, `description: Scans files and suggests improvements for readability, performance, and best practices. Use after writing or modifying code.`, `tools: Read, Grep, Glob`, `model: sonnet`, followed by the system prompt ("You are a code improvement specialist. For each issue you find, explain the problem, show the current code, and provide an improved version."). Because the file is in `~/.claude/agents/`, it is available in every project; move it to a project's `.claude/agents/` to scope it to one project.
3. **Try it out:** "Use the code-improver agent to suggest improvements in this project". The transcript shows a tool call row such as `code-improver(Suggest code improvements)`. If Claude can't find the subagent, restart Claude Code; this happens only when `~/.claude/agents/` didn't exist before the session started.

You can also write files by hand, define subagents via CLI flags, or distribute them through plugins.

`/agents` now prints a reminder to ask Claude or edit `.claude/agents/` and `~/.claude/agents/` directly. On Claude Code v2.1.197 and earlier, `/agents` opens an interactive wizard with a Running tab (live subagents) and a Library tab (create, edit, delete).

## Configure subagents: choose the scope
A subagent's file location determines who can use it; its frontmatter determines what it can do. With duplicate names, the higher-priority location wins.

| Location | Scope | Priority | How to create |
|---|---|---|---|
| Managed settings | Organization-wide | 1 (highest) | Deployed via managed settings |
| `--agents` CLI flag | Current session | 2 | Pass JSON when launching Claude Code |
| `.claude/agents/` | Current project | 3 | Ask Claude, or create the file manually |
| `~/.claude/agents/` | All your projects | 4 | Ask Claude, or create the file manually |
| Plugin's `agents/` directory | Where plugin is enabled | 5 (lowest) | Installed with plugins |

**Covers:** Documentation Index through the start of "Choose the subagent scope" (intro, built-in subagents, quickstart, scope table)
