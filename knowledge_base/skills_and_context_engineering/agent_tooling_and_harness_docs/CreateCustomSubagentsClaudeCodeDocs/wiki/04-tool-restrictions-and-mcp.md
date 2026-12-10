> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Tool restrictions, MCP scoping, permission modes, skills and memory for subagents

**In one sentence:** A subagent's tools are narrowed by a second filter for background runs and by your `tools`/`disallowedTools` fields, while `mcpServers`, `permissionMode`, `skills` and `memory` control which servers, approval mode, preloaded knowledge and persistent state it gets.

## Key points

- Background subagents keep every MCP tool but only a fixed list of built-in tools (Read, Grep, Glob, LSP, Bash, PowerShell, Edit, Write, NotebookEdit, WebFetch, WebSearch, TodoWrite, Skill, ToolSearch, EnterWorktree, ExitWorktree, Monitor, TaskStop, SendMessage, Artifact, plus SubagentHandback); all other built-ins are removed silently, so one definition can resolve to different tools in the foreground and background.
- `tools` is an allowlist and `disallowedTools` a denylist; if both are set, `disallowedTools` is applied first, then `tools` is resolved against what remains, and a tool in both is removed.
- Both fields accept MCP patterns: `mcp__<server>` or `mcp__<server>__*` grants/removes a whole server; in `disallowedTools`, `mcp__*` removes every MCP tool.
- A `disallowedTools` entry with a specifier such as `Bash(git push *)` removes the whole Bash tool, not just matching commands; to block only specific commands, use a `permissions.deny` rule instead.
- `Agent(agent_type)` allowlists work only for an agent running as the main thread with `claude --agent`; in a subagent definition the type list in parentheses is ignored.
- Inline `mcpServers` connect when the subagent starts and disconnect when it finishes, keeping tool descriptions out of the main conversation; string references share the parent's connection. Inline servers from a project's `.claude/agents/` load only after folder trust (since v2.1.238).
- `permissionMode` is ignored when the main conversation is in `bypassPermissions`, `acceptEdits` or `auto` mode; in `default`, `dontAsk` or `plan` the subagent uses its own value, except it cannot declare `bypassPermissions` (v2.1.267+).
- The `skills` field injects full skill content at startup but does not limit which skills the subagent can invoke; the `memory` field gives a persistent directory that survives across conversations.

---

## The second filter: background subagents

Apart from Agent and ExitPlanMode, which follow the first filter's conditions wherever the subagent runs, a background subagent keeps every MCP tool but only these built-in tools: Read, Grep, Glob, LSP, Bash, PowerShell, Edit, Write, NotebookEdit, WebFetch, WebSearch, TodoWrite, Skill, ToolSearch, EnterWorktree, ExitWorktree, Monitor, TaskStop, SendMessage, and Artifact, plus SubagentHandback for a subagent that reports through it.

- Claude Code removes every other built-in tool, whether inherited or listed in `tools`. No error is reported unless the tools list resolves to nothing.
- Before v2.1.280, background subagents couldn't use LSP.
- ListAgents follows these filters: a foreground subagent inherits it where cross-session messaging is enabled; a background subagent doesn't keep it.
- Teammates in agent teams additionally keep TaskCreate, TaskGet, TaskList, TaskUpdate, CronCreate, CronDelete, CronList.
- Without the Task tools in a session, subagents don't get them either, even on a different model. An in-process teammate follows your session; a teammate in its own split pane is a separate process, so its own model decides.

## Restricting tools: `tools` and `disallowedTools`

Allowlist example (only Read, Grep, Glob, Bash; no edits, writes or MCP tools):

```
---
name: safe-researcher
description: Research agent with restricted capabilities
tools: Read, Grep, Glob, Bash
---
```

Denylist example (inherits the pool except Write and Edit; keeps Bash and MCP tools):

```
---
name: no-writes
description: Inherits the available tools except file writes
disallowedTools: Write, Edit
---
```

- If both are set, `disallowedTools` is applied first, then `tools` is resolved against the remaining pool. A tool listed in both is removed.
- When nothing in `tools` resolves (every entry misspelled or not available to subagents), Claude Code usually refuses to launch and the Agent tool returns an error naming the unresolved entries. Before v2.1.208, such a subagent launched with no tools and could return an empty or confusing result.
- MCP server-level patterns: `mcp__<server>` or `mcp__<server>__*`; in `disallowedTools`, `mcp__*` removes every MCP tool from any server.

```
---
name: local-only
description: Inherits every tool except those from the github MCP server
disallowedTools: mcp__github
---
```

- A specifier entry like `Bash(git push *)` still removes the whole tool. To keep Bash and block commands, add a Bash deny rule such as `Bash(git push *)` to `permissions.deny`; it applies to the main conversation and subagents.

## Restrict which subagents can be spawned

When an agent runs as the main thread with `claude --agent`, it can spawn subagents with the Agent tool. Use `Agent(agent_type)` in `tools` to restrict types.

- In version 2.1.63, the Task tool was renamed to Agent. Existing `Task(...)` references still work as aliases.

```
---
name: coordinator
description: Coordinates work across specialized agents
tools: Agent(worker, researcher), Read, Bash
---
```

- This is an allowlist: only worker and researcher can be spawned. Other types fail and the agent sees only the allowed types in its prompt. To block specific agents while allowing others, use `permissions.deny`.
- `tools: Agent, Read, Bash` allows spawning any subagent. Omitting Agent entirely means no subagents can be spawned with the Agent tool.
- The parentheses syntax applies only to a main-thread agent via `claude --agent`. In a subagent definition, listing Agent lets it spawn its own subagents while the depth limit allows, but any type list is ignored.

## Scope MCP servers to a subagent

The `mcpServers` field gives a subagent MCP servers not available in the main conversation. Inline servers connect when the subagent starts (subject to the folder trust rule) and disconnect when it finishes. String references share the parent session's connection.

It applies in both contexts: as a subagent (via Agent tool or @-mention) and as the main session (`--agent` or the agent setting). As main session, inline servers connect at startup alongside `.mcp.json` and settings servers; in `/mcp`, a previously used remote (HTTP/SSE) server can show cached status and connects at first tool call.

```
---
name: browser-tester
description: Tests features in a real browser using Playwright
mcpServers:
  # Inline definition: scoped to this subagent only
  - playwright:
      type: stdio
      command: npx
      args: ["-y", "@playwright/mcp@latest"]
  # Reference by name: reuses an already-configured server
  - github
---
Use the Playwright tools to navigate, screenshot, and interact with pages.
```

- Inline definitions use the `.mcp.json` schema, keyed by server name, and support stdio, http, sse and ws.
- To keep an MCP server out of the main conversation and save context, define it inline here rather than in `.mcp.json`: the subagent gets the tools, the parent doesn't.
- Restrictions that also cover servers in subagent frontmatter: `--strict-mcp-config` and `--bare`; enterprise managed MCP configuration; `allowedMcpServers` and `deniedMcpServers`. A blocked server is skipped with a warning naming it.
- Managed-settings restrictions apply to every subagent regardless of definition. `--strict-mcp-config` doesn't filter servers passed inline via `--agents` or the SDK `agents` option, since those are explicit caller input.

### Trust required for inline MCP servers

Claude Code loads an inline MCP server from `.claude/agents/` in your project, or in an `--add-dir` directory, only after you trust the folder the agent file came from. Before v2.1.238, these loaded without a trust check.

- Trust that doesn't count: a parent folder's trust, and the automatic trust a `-p` or SDK session gets for hooks in settings files.
- Until trusted: Claude Code skips every inline server in that agent file and writes the exact `projects["<path>"].hasTrustDialogAccepted` key for `~/.claude.json` to the debug log.
- `--add-dir` directories outside your trusted workspace's repository need their own trust entry.
- Loaded without a trust check: a name referencing an already-configured server; an inline server in an agent file from `~/.claude/agents/`, one passed with `--agents` or the SDK `agents` option, or one supplied by managed settings.

## Permission modes

Set `permissionMode` using config values (Manual mode is `default`). If unset, the subagent inherits the main conversation's mode.

- Main conversation in `bypassPermissions`, `acceptEdits` or `auto`: the subagent runs in that mode and the set value is ignored. Under auto mode, the classifier evaluates the subagent's tool calls with the main conversation's block and allow rules, and also reviews its work and final report before delivery.
- Main conversation in `default`, `dontAsk` or `plan`: the subagent runs in its set mode, except `bypassPermissions`; a subagent declaring it keeps the main conversation's mode. That exception requires v2.1.267 or later.

| Mode | Behavior |
|---|---|
| `default` | Manual mode: prompts for permission (`manual` is an alias) |
| `acceptEdits` | Auto-accept file edits and common filesystem commands for paths in the working directory or `additionalDirectories` |
| `auto` | Auto mode: a background classifier reviews commands and protected-directory writes |
| `dontAsk` | Auto-deny permission prompts. Explicitly allowed tools still work; AskUserQuestion, MCP tools marked `requiresUserInteraction`, and connector tools your organization set to ask are denied even if allowed |
| `bypassPermissions` | Skip permission prompts. A subagent runs in this mode only when the main conversation does |
| `plan` | Plan mode (read-only exploration) |

## Preload skills into subagents

The `skills` field injects skill content into the subagent's context at startup, giving domain knowledge without discovery during execution.

```
---
name: api-developer
description: Implement API endpoints following team conventions
skills:
  - api-conventions
  - error-handling-patterns
---
Implement API endpoints. Follow the conventions and patterns from the preloaded skills.
```

- The full content of each listed skill is injected. The field controls which skills are preloaded, not which are accessible: without it the subagent can still discover and invoke project, user and plugin skills via the Skill tool. To prevent skill use entirely, omit Skill from `tools` or add it to `disallowedTools`.
- Skills with `disable-model-invocation: true` can't be preloaded (same set Claude can invoke), including the bundled `/verify` skill.
- A missing or disabled skill (e.g. by organization policy) is skipped with a warning in the debug log.
- This is the inverse of running a skill in a subagent: with `skills` in a subagent, the subagent controls the system prompt and loads skill content; with `context: fork` in a skill, the skill content is injected into the agent you specify. In both cases the subagent starts without your conversation history.

## Enable persistent memory

The `memory` field gives the subagent a persistent directory that survives across conversations, used to build up knowledge over time such as codebase patterns, debugging insights and architectural decisions. (The chunk ends here.)

**Covers:** "The second filter applies to subagents" through the start of "Enable persistent memory"
