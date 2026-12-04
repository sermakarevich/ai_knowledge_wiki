> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]

# Subagent Memory, Hooks, Disabling and Invocation

**In one sentence:** Subagents can keep persistent memory in three scopes, be governed by hooks (in their own frontmatter or in settings.json), be switched off with deny rules, and be triggered by automatic delegation, natural language, @-mention, or a session-wide `--agent` flag.

## Key points

- The `memory` frontmatter field has three scopes: `user` (`~/.claude/agent-memory/<name-of-agent>/`), `project` (`.claude/agent-memory/<name-of-agent>/`) and `local` (`.claude/agent-memory-local/<name-of-agent>/`); `project` is the recommended default because it is shareable via version control.
- When memory is on, the subagent's system prompt carries memory read/write instructions plus the first 200 lines or 25KB of `MEMORY.md` (whichever comes first), and Read, Write and Edit tools are enabled automatically. Turning off auto memory (`autoMemoryEnabled` setting or `CLAUDE_CODE_DISABLE_AUTO_MEMORY`) makes the `memory` field have no effect.
- A `PreToolUse` hook can allow some operations of a tool and block others: a script reads the hook JSON from stdin, and exiting with code 2 blocks the command; the `db-reader` example blocks SQL INSERT/UPDATE/DELETE/DROP/CREATE/ALTER/TRUNCATE. On macOS and Linux the script must be `chmod +x`, or the hook fails instead of blocking anything.
- Subagents can be disabled with `"deny": ["Agent(Explore)", "Agent(my-custom-agent)"]` in permissions or `claude --disallowedTools "Agent(Explore)"`; this works for built-in and custom subagents.
- Hooks come from two places: the subagent's frontmatter (run only while that subagent is active, then cleaned up) and settings.json, managed policy and plugins (apply inside subagents too). `SubagentStart` and `SubagentStop` fire on subagent start and finish, and matchers use the agent's `name` (plugin agents use a scoped name such as `my-plugin:db-agent`, evaluated as an unanchored regex because it contains a colon).
- Project-level subagent frontmatter hooks only run after the workspace trust dialog is accepted for the folder holding the agent file; user-level agents in `~/.claude/agents/` and `--agents` definitions run without it. Before v2.1.218, frontmatter hooks could run from untrusted folders.
- Automatic delegation uses the request, the `description` field and current context; include phrases like "use proactively" to encourage it. A startup warning appears when combined descriptions pass 15,000 tokens, though every subagent still loads.
- Invocation escalates in three steps: natural language (Claude decides), @-mention (guarantees the subagent runs for one task), and `--agent <name>` / the `agent` setting (the whole session takes on that subagent's tool restrictions and model).

---

## Persistent memory

Example frontmatter:

```
---
name: code-reviewer
description: Reviews code for quality and best practices
memory: user
---
You are a code reviewer. As you review code, update your agent memory with
patterns, conventions, and recurring issues you discover.
```

Choose a scope based on how broadly the memory should apply:

| Scope | Location | Use when |
|---|---|---|
| user | `~/.claude/agent-memory/<name-of-agent>/` | the subagent should remember learnings across all projects |
| project | `.claude/agent-memory/<name-of-agent>/` | the subagent's knowledge is project-specific and shareable via version control |
| local | `.claude/agent-memory-local/<name-of-agent>/` | the subagent's knowledge is project-specific but shouldn't be checked into version control |

"Subagent memory is part of auto memory: if you turn auto memory off, with the autoMemoryEnabled setting or CLAUDE_CODE_DISABLE_AUTO_MEMORY, the memory field has no effect and the subagent launches without the memory instructions or the memory tool access described below."

When memory is enabled:

- The subagent's system prompt includes instructions for reading and writing to the memory directory.
- It also includes the first 200 lines or 25KB of `MEMORY.md`, whichever comes first, with instructions to curate `MEMORY.md` if it exceeds that limit.
- Read, Write, and Edit tools are automatically enabled so the subagent can manage its memory files.

### Persistent memory tips

- `project` is the recommended default scope.
- Ask the subagent to consult its memory before work: "Review this PR, and check your memory for patterns you've seen before."
- Ask it to update memory afterwards: "Now that you're done, save what you learned to your memory." Over time this builds a knowledge base.
- Put memory instructions in the subagent's markdown file so it maintains memory proactively: "Update your agent memory as you discover codepaths, patterns, library locations, and key architectural decisions. This builds up institutional knowledge across conversations. Write concise notes about what you found and where."

## Conditional rules with hooks

For more dynamic control, use `PreToolUse` hooks to validate operations before they run. The `db-reader` subagent allows only read-only database queries:

```
---
name: db-reader
description: Execute read-only database queries
tools: Bash
hooks:
  PreToolUse:
    - matcher: "Bash"
      hooks:
        - type: command
          command: "./scripts/validate-readonly-query.sh"
---
```

Claude Code passes hook input as JSON via stdin. The script extracts the Bash command and exits with code 2 to block writes:

```bash
#!/bin/bash
# ./scripts/validate-readonly-query.sh
INPUT=$(cat)
COMMAND=$(echo "$INPUT" | jq -r '.tool_input.command // empty')

# Block SQL write operations (case-insensitive)
if echo "$COMMAND" | grep -iE '\b(INSERT|UPDATE|DELETE|DROP|CREATE|ALTER|TRUNCATE)\b' > /dev/null; then
  echo "Blocked: Only SELECT queries are allowed" >&2
  exit 2
fi
exit 0
```

- macOS/Linux: `chmod +x ./scripts/validate-readonly-query.sh`, or the hook fails instead of blocking anything.
- To test, ask the subagent to run an UPDATE: the script exits with 2, Claude Code blocks the command, and the subagent sees "Blocked: Only SELECT queries are allowed".
- On Windows, write hook scripts in PowerShell and add `shell: powershell` to the hook entry. See the Hook input docs for the full schema and exit codes.

## Disable specific subagents

Add them to the `deny` array using the format `Agent(subagent-name)`, where the name matches the subagent's `name` field:

```json
{
  "permissions": {
    "deny": ["Agent(Explore)", "Agent(my-custom-agent)"]
  }
}
```

The CLI equivalent is `claude --disallowedTools "Agent(Explore)"`.

## Define hooks for subagents

Two ways to configure hooks:

1. In the subagent's frontmatter: hooks that run only while that subagent is active.
2. In settings.json: session-wide hooks that also fire inside subagents. `PreToolUse` and `PostToolUse` fire for the subagent's tool calls as in the main conversation; `SubagentStart` and `SubagentStop` fire when a subagent starts or finishes.

Hooks from settings files, managed policy settings, and plugins all apply inside subagents.

### Hooks in subagent frontmatter

- They run only while that subagent is active and are cleaned up when it finishes.
- They fire when the agent is spawned through the Agent tool or an @-mention, and when it runs as the main session via `--agent` or the `agent` setting (then alongside hooks from settings.json).
- Trust: the workspace trust dialog must be accepted for the folder containing a project-level agent file. User-level agents (`~/.claude/agents/`) and `--agents` definitions need no such step. A folder added with `--add-dir` from outside the trusted repository must be trusted separately. Until trusted, the subagent still runs, but its frontmatter hooks are skipped and an error is logged to the debug log. Trusting a parent folder isn't enough, and a `-p` session doesn't count as trusted.

All hook events are supported. The most common for subagents:

| Event | Matcher input | When it fires |
|---|---|---|
| PreToolUse | Tool name | Before the subagent uses a tool |
| PostToolUse | Tool name | After the subagent uses a tool |
| Stop | (none) | When the subagent finishes (converted to SubagentStop at runtime) |

Example: a `code-reviewer` that validates Bash commands with `PreToolUse` (`./scripts/validate-command.sh`) and runs a linter after `Edit|Write` with `PostToolUse` (`./scripts/run-linter.sh`).

### Project-level hooks for subagent events

| Event | Matcher input | When it fires |
|---|---|---|
| SubagentStart | Agent type name | When a subagent begins execution |
| SubagentStop | Agent type name | When a subagent completes |

The matcher is the agent's frontmatter `name` for project- and user-level subagents, or a plugin-scoped identifier such as `my-plugin:db-agent`. A scoped name contains a colon, so it is an unanchored regex; anchor it as `^my-plugin:db-agent$` to match only that agent.

Example: run `./scripts/setup-db-connection.sh` when `db-agent` starts, and `./scripts/cleanup-db-connection.sh` when any subagent stops.

## Work with subagents

### Understand automatic delegation

Claude delegates based on the request, the `description` field and current context. "To encourage proactive delegation, include phrases like 'use proactively' in your subagent's description field." Keep descriptions brief: a startup warning appears when combined descriptions pass the 15,000-token limit, and every subagent still loads. For plugin subagents, `claude plugin eval` runs each prompt with and without the plugin and scores the results.

### Invoke subagents explicitly

Three patterns escalate from one-off suggestion to session default:

- Natural language: name the subagent; Claude decides whether to delegate (e.g. "Use the test-runner subagent to fix failing tests", "Have the code-reviewer subagent look at my recent changes").
- @-mention: guarantees the subagent runs for one task, e.g. `@"code-reviewer (agent)" look at the auth changes`. The full message still goes to Claude, which writes the task prompt; the mention controls which subagent is invoked, not the prompt.
- Session-wide: `--agent <name>` or the `agent` setting.

Plugin subagents appear in the typeahead under scoped names (`my-plugin:code-reviewer`, or `my-plugin:review:security` for subfolders); named background subagents running in the session also appear, with status. Manual forms: `@agent-<name>` for local subagents, `@agent-my-plugin:code-reviewer` for plugin ones (typeahead shows files while typing, but the mention still resolves on submit).

Run the whole session as a subagent: `claude --agent code-reviewer` makes the main thread take on that subagent's tool restrictions and model.

**Covers:** the chunk from the `memory: user` code-reviewer example through persistent memory, conditional hooks, disabling subagents, subagent hooks, automatic delegation, and explicit invocation (ending at `claude --agent code-reviewer`).
