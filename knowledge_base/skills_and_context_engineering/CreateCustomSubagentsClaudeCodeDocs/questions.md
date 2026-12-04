---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---
> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: Create custom subagents - Claude Code Docs

### Q1. Why use a subagent instead of doing a noisy task (searching, reading logs) in the main conversation?
> [!tip]- Answer
> A subagent works in its own context window and returns only a summary, so search results, logs and file contents stay out of the main conversation. It has its own system prompt, tools and permissions. Its requests still count toward the same usage limits. See [[wiki/01-subagents-overview|Subagents Overview]].

### Q2. Two subagents share the same name in different locations. Which one wins?
> [!tip]- Answer
> The higher-priority location wins: managed settings, then the `--agents` CLI flag, then `.claude/agents/`, then `~/.claude/agents/`, and plugin `agents/` last. Claude Code ships built-in subagents (Explore, Plan, general-purpose) as well. See [[wiki/01-subagents-overview|Subagents Overview]].

### Q3. Two files in one agents tree have the same `name`, one in a subfolder. What happens, and what gives a subagent its identity?
> [!tip]- Answer
> Only one loads, chosen by filesystem read order, not by documented precedence. Subfolders don't affect identity; only the `name` frontmatter field does. (Plugins differ: a subfolder becomes part of the identifier, e.g. `my-plugin:review:security`.) See [[wiki/02-scopes-and-configuration|Scopes and Configuration]].

### Q4. Which three cases need a restart even though Claude Code hot-reloads agent files?
> [!tip]- Answer
> A brand-new agents directory, directories added with `--add-dir`, and sessions started with `--disable-slash-commands`. Otherwise changes in `~/.claude/agents/` and `.claude/agents/` are picked up within seconds. See [[wiki/02-scopes-and-configuration|Scopes and Configuration]].

### Q5. List the order in which a subagent's model is resolved.
> [!tip]- Answer
> First the per-invocation `model` parameter, then the definition's `model` frontmatter (`inherit` means the main model), then `CLAUDE_CODE_SUBAGENT_MODEL`, then the main conversation's model. Before v2.1.251 the environment variable came first. `CLAUDE_CODE_SUBAGENT_MODEL_FORCE=1` makes the variable override everything. See [[wiki/03-models-tools-and-permissions|Models, Tools and Permissions]].

### Q6. Name situations that make Claude Code silently skip a file in an agents directory.
> [!tip]- Answer
> No name (treated as documentation), opening `---` not on line 1, a name starting with `-` or containing `::`, a name without a description, or YAML that doesn't parse. Run with `--debug` to see why. See [[wiki/03-models-tools-and-permissions|Models, Tools and Permissions]].

### Q7. A subagent definition has `disallowedTools: Bash(git push *)`. What does it actually do?
> [!tip]- Answer
> It removes the whole Bash tool, not just matching commands. To block only specific commands, use a `permissions.deny` rule instead. Also, if both `tools` and `disallowedTools` are set, the denylist is applied first, then the allowlist is resolved against what remains. See [[wiki/04-tool-restrictions-and-mcp|Tool Restrictions and MCP]].

### Q8. When is a subagent's `permissionMode` ignored?
> [!tip]- Answer
> When the main conversation is in `bypassPermissions`, `acceptEdits` or `auto` mode. In `default`, `dontAsk` or `plan` the subagent uses its own value, but it cannot declare `bypassPermissions`. See [[wiki/04-tool-restrictions-and-mcp|Tool Restrictions and MCP]].

### Q9. What are the three `memory` scopes and which is the recommended default?
> [!tip]- Answer
> `user` (`~/.claude/agent-memory/<name>/`), `project` (`.claude/agent-memory/<name>/`) and `local` (`.claude/agent-memory-local/<name>/`). `project` is recommended because it can be shared via version control. The first 200 lines or 25KB of `MEMORY.md` go into the prompt. See [[wiki/05-example-subagents|Memory, Hooks, Disabling, Invocation]].

### Q10. What are the three escalating ways to invoke a subagent?
> [!tip]- Answer
> Natural language (Claude decides), @-mention (guarantees it runs for one task), and `--agent <name>` or the `agent` setting (the whole session takes on that subagent's restrictions and model). See [[wiki/05-example-subagents|Memory, Hooks, Disabling, Invocation]].

### Q11. How does a custom subagent's system prompt relate to the default Claude Code prompt, and do CLAUDE.md files still load?
> [!tip]- Answer
> The custom prompt replaces the default Claude Code system prompt entirely (like `--system-prompt`). CLAUDE.md files and project memory still load through the normal message flow, even with `omitClaudeMd` set. See [[wiki/06-prompts-and-invocation|Prompts and Invocation]].

### Q12. What does a non-fork subagent start with, and what does it not get?
> [!tip]- Answer
> It gets its system prompt, the task message, CLAUDE.md files, git status, preloaded skills and a sibling roster. It doesn't get your conversation history, invoked skills, files already read, output style or the main auto memory. To continue work, Claude resumes it via SendMessage. See [[wiki/07-skills-vs-subagents-and-patterns|Skills vs Subagents and Limits]].

### Q13. How is a fork different from a regular subagent, and why is it cheaper?
> [!tip]- Answer
> A fork inherits the full conversation, system prompt, tools and model, and only its final result returns. Its first request reuses the parent's prompt cache, making it cheaper for tasks needing the same context. Forks can't spawn forks; start one with `/subtask`. See [[wiki/08-compaction-resume-and-lifecycle|Compaction and Forks]].

### Q14. Why add a hook script if the subagent's prompt already says not to write SQL?
> [!tip]- Answer
> The hook is a backstop: the script reads the command from stdin JSON and exits with code 2 on write keywords (INSERT, UPDATE, DELETE, DROP...), which blocks the operation and feeds the error back. A prompt can be ignored; the hook enforces. On macOS/Linux it must be `chmod +x`. See [[wiki/09-hook-validation-script|Hook Validation Script]].

### Q15. Evaluation: A teammate wants a subagent for a quick back-and-forth refactoring where each step depends on the last. Would you recommend it?
> [!tip]- Answer
> No. Iterative, shared-context or latency-sensitive work fits the main conversation better; subagents suit verbose output, enforced tool restrictions and self-contained tasks returning a summary. If side context is needed, a fork or `/btw` is lighter than a fresh subagent. Also see the limits on nesting and concurrency. See [[wiki/07-skills-vs-subagents-and-patterns|Skills vs Subagents and Limits]].

