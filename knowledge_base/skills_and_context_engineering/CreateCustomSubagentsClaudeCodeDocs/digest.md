> [[index|Wiki]] | [[summary|Summary]]

# Create custom subagents - Claude Code Docs — Digest

## 1. [[wiki/01-subagents-overview|Subagents Overview, Built-in Agents and Quickstart]]

**In one sentence:** Subagents are specialized assistants that run in their own context window with their own system prompt, tools and permissions, so side tasks (searches, logs, file reads) stay out of the main conversation; Claude Code ships built-in ones (Explore, Plan, general-purpose, helpers) and lets you create your own as Markdown files with YAML frontmatter, whose location sets scope and priority.


- A subagent does noisy work (search results, logs, file contents) in its own context window and returns only a summary; it also sends its own requests, which count toward the same usage limits as the main conversation.
- Claude decides when to delegate by matching the task to each subagent's `description`; if the combined descriptions of non-built-in subagents exceed 15,000 tokens, Claude Code warns at startup with the total token count, and the fix is to trim descriptions and move detail into the system prompt (which loads only when that subagent runs).
- Explore and Plan skip CLAUDE.md files and the git status snapshot to stay fast and cheap; every other built-in and custom subagent loads both, unless its definition sets `omitClaudeMd`.
- Explore is a read-only search agent (Write and Edit denied) with thoroughness levels `quick`, `medium` and `very thorough`; Plan is a read-only research agent used in plan mode; general-purpose has every tool available to subagents and handles multi-step work that mixes exploration and modification.
- Built-in subagents can be restricted: `permissions.deny` for a specific type or the Agent tool itself, `CLAUDE_CODE_DISABLE_EXPLORE_PLAN_AGENTS=1` (v2.1.198+) to drop only Explore and Plan, and `CLAUDE_AGENT_SDK_DISABLE_BUILTIN_AGENTS=1` in non-interactive mode and the Agent SDK to remove all built-ins.
- A custom subagent is a Markdown file with YAML frontmatter (name, description, tools, model) plus a system prompt; saving it in `~/.claude/agents/` makes it available in every project, while `.claude/agents/` scopes it to one project.
- When several subagents share a name, the higher-priority location wins: managed settings (1, highest), `--agents` CLI flag (2), `.claude/agents/` (3), `~/.claude/agents/` (4), plugin `agents/` directory (5, lowest).
- A running session does not detect a newly created `~/.claude/agents/` directory; restart Claude Code if Claude cannot find a new subagent.

---

## 2. [[wiki/02-scopes-and-configuration|Subagent Scopes and Configuration]]

**In one sentence:** Claude Code loads subagents from project, user, CLI, managed and plugin scopes, defined as Markdown files with YAML frontmatter (only `name` and `description` required), hot-reloaded from disk, with rules for name collisions, worktree isolation and plugin security limits.


- Project subagents live in `.claude/agents/`, are checked into version control, and are found by walking up from the working directory to the repository root; if several nested directories define the same name, the definition closest to the working directory wins.
- User subagents (`~/.claude/agents/`) are personal and available in all projects; `--add-dir` / `/add-dir` also loads that directory's `.claude/agents/`, and sharing across projects without it needs `~/.claude/agents/` or a plugin.
- Both directories are scanned recursively, but subfolders (e.g. `agents/review/`) don't affect identity: identity comes only from the `name` frontmatter field. Two files with the same `name` in one tree load only one, chosen by filesystem read order, not documented precedence.
- CLI-defined subagents are passed as JSON via `--agents`, exist only for that session and are not saved to disk; in non-interactive mode `--agents` can take a JSON file path (needs v2.1.281+), while an interactive session refuses a file path.
- Managed subagents (placed in `.claude/agents/` inside the managed settings directory) take precedence over project and user subagents of the same name.
- Plugin subagents ignore the `hooks`, `mcpServers` and `permissionMode` fields for security; a plugin subfolder becomes part of the identifier, so `agents/review/security.md` in plugin `my-plugin` registers as `my-plugin:review:security`.
- Claude Code watches `~/.claude/agents/` and `.claude/agents/` and picks up changes within seconds, but three cases need a restart: a brand-new agents directory, directories added with `--add-dir`, and sessions with `--disable-slash-commands`.
- A subagent receives only its own system prompt plus basic environment details (like working directory), not the Claude Code system prompt; `isolation: worktree` gives it an isolated repository copy, and commands resolving to the main checkout fail.

---

## 3. [[wiki/03-models-tools-and-permissions|Models, Tools and Permissions (frontmatter fields, skipped files, model choice)]]

**In one sentence:** This chunk finishes the subagent frontmatter field table (maxTurns through experimental), lists the five frontmatter problems that make Claude Code silently skip an agent file, and explains how the subagent's model is resolved (per-invocation parameter, frontmatter, `CLAUDE_CODE_SUBAGENT_MODEL`, main model) and forced, before starting the list of tools removed from every subagent.


- `maxTurns` caps agentic turns; when the limit is hit, Claude Code returns the output marked as partial and Claude can resume the subagent (the partial marking needs v2.1.246+).
- `skills` injects the full skill content at startup, not just the description; `memory` takes scope `user`, `project` or `local` for cross-session learning; `mcpServers`, `hooks` and `initialPrompt` are ignored for plugin subagents.
- `omitClaudeMd: true` launches without user, project and local CLAUDE.md files (managed policy files still load, except for managed subagents); it needs v2.1.271+. `isolation: worktree` runs in a temporary git worktree branched by default from the default branch, cleaned up if no changes are made.
- `experimental.cacheTtl` (`5m` or `1h`) sets the prompt cache lifetime; it must be nested inside the `experimental` map, is ignored while the subscription uses usage credits (for `1h`), and needs v2.1.248+.
- A file in an agents directory is skipped silently if it has no name (treated as documentation), has an opening `---` that is not on line 1, has a name starting with `-` or containing `::`, has a name but no description, or has YAML that does not parse; use `--debug` to see the log.
- Model resolution order: per-invocation `model` parameter, then the definition's `model` frontmatter (`inherit` = main model), then `CLAUDE_CODE_SUBAGENT_MODEL`, then the main conversation's model. Before v2.1.251 the environment variable came first.
- Setting `CLAUDE_CODE_SUBAGENT_MODEL_FORCE=1` (v2.1.257+) together with `CLAUDE_CODE_SUBAGENT_MODEL` makes every subagent, teammate and workflow agent use that model, ignoring frontmatter `model` and blocking per-invocation models; forks and `model: inherit` skills still use the main model.
- If a requested model is blocked by the organization's `availableModels` allowlist, a family alias falls back to the newest allowed version of that family; anything else falls back to the inherited model, with a warning in interactive sessions.

---

## 4. [[wiki/04-tool-restrictions-and-mcp|Tool restrictions, MCP scoping, permission modes, skills and memory for subagents]]

**In one sentence:** A subagent's tools are narrowed by a second filter for background runs and by your `tools`/`disallowedTools` fields, while `mcpServers`, `permissionMode`, `skills` and `memory` control which servers, approval mode, preloaded knowledge and persistent state it gets.


- Background subagents keep every MCP tool but only a fixed list of built-in tools (Read, Grep, Glob, LSP, Bash, PowerShell, Edit, Write, NotebookEdit, WebFetch, WebSearch, TodoWrite, Skill, ToolSearch, EnterWorktree, ExitWorktree, Monitor, TaskStop, SendMessage, Artifact, plus SubagentHandback); all other built-ins are removed silently, so one definition can resolve to different tools in the foreground and background.
- `tools` is an allowlist and `disallowedTools` a denylist; if both are set, `disallowedTools` is applied first, then `tools` is resolved against what remains, and a tool in both is removed.
- Both fields accept MCP patterns: `mcp__<server>` or `mcp__<server>__*` grants/removes a whole server; in `disallowedTools`, `mcp__*` removes every MCP tool.
- A `disallowedTools` entry with a specifier such as `Bash(git push *)` removes the whole Bash tool, not just matching commands; to block only specific commands, use a `permissions.deny` rule instead.
- `Agent(agent_type)` allowlists work only for an agent running as the main thread with `claude --agent`; in a subagent definition the type list in parentheses is ignored.
- Inline `mcpServers` connect when the subagent starts and disconnect when it finishes, keeping tool descriptions out of the main conversation; string references share the parent's connection. Inline servers from a project's `.claude/agents/` load only after folder trust (since v2.1.238).
- `permissionMode` is ignored when the main conversation is in `bypassPermissions`, `acceptEdits` or `auto` mode; in `default`, `dontAsk` or `plan` the subagent uses its own value, except it cannot declare `bypassPermissions` (v2.1.267+).
- The `skills` field injects full skill content at startup but does not limit which skills the subagent can invoke; the `memory` field gives a persistent directory that survives across conversations.

---

## 5. [[wiki/05-example-subagents|Subagent Memory, Hooks, Disabling and Invocation]]

**In one sentence:** Subagents can keep persistent memory in three scopes, be governed by hooks (in their own frontmatter or in settings.json), be switched off with deny rules, and be triggered by automatic delegation, natural language, @-mention, or a session-wide `--agent` flag.


- The `memory` frontmatter field has three scopes: `user` (`~/.claude/agent-memory/<name-of-agent>/`), `project` (`.claude/agent-memory/<name-of-agent>/`) and `local` (`.claude/agent-memory-local/<name-of-agent>/`); `project` is the recommended default because it is shareable via version control.
- When memory is on, the subagent's system prompt carries memory read/write instructions plus the first 200 lines or 25KB of `MEMORY.md` (whichever comes first), and Read, Write and Edit tools are enabled automatically. Turning off auto memory (`autoMemoryEnabled` setting or `CLAUDE_CODE_DISABLE_AUTO_MEMORY`) makes the `memory` field have no effect.
- A `PreToolUse` hook can allow some operations of a tool and block others: a script reads the hook JSON from stdin, and exiting with code 2 blocks the command; the `db-reader` example blocks SQL INSERT/UPDATE/DELETE/DROP/CREATE/ALTER/TRUNCATE. On macOS and Linux the script must be `chmod +x`, or the hook fails instead of blocking anything.
- Subagents can be disabled with `"deny": ["Agent(Explore)", "Agent(my-custom-agent)"]` in permissions or `claude --disallowedTools "Agent(Explore)"`; this works for built-in and custom subagents.
- Hooks come from two places: the subagent's frontmatter (run only while that subagent is active, then cleaned up) and settings.json, managed policy and plugins (apply inside subagents too). `SubagentStart` and `SubagentStop` fire on subagent start and finish, and matchers use the agent's `name` (plugin agents use a scoped name such as `my-plugin:db-agent`, evaluated as an unanchored regex because it contains a colon).
- Project-level subagent frontmatter hooks only run after the workspace trust dialog is accepted for the folder holding the agent file; user-level agents in `~/.claude/agents/` and `--agents` definitions run without it. Before v2.1.218, frontmatter hooks could run from untrusted folders.
- Automatic delegation uses the request, the `description` field and current context; include phrases like "use proactively" to encourage it. A startup warning appears when combined descriptions pass 15,000 tokens, though every subagent still loads.
- Invocation escalates in three steps: natural language (Claude decides), @-mention (guarantees the subagent runs for one task), and `--agent <name>` / the `agent` setting (the whole session takes on that subagent's tool restrictions and model).

---

## 6. [[wiki/06-prompts-and-invocation|Prompts, Invocation, Background Runs and Common Patterns]]

**In one sentence:** A custom subagent's prompt replaces the default system prompt, you can start a session as a subagent with `--agent`, subagents run in the foreground or background by a fixed order of rules, their errors and final reports are handled by Claude Code, and the main conversation is better than a subagent for iterative or latency-sensitive work.


- Unless the agent's prompt is empty, a custom subagent's system prompt replaces the default Claude Code system prompt entirely, like `--system-prompt`; CLAUDE.md files and project memory still load through the normal message flow, even when `omitClaudeMd` is set.
- `claude --agent <name>` starts a session as that agent; plugin agents can be scoped (`my-plugin:security-reviewer`, `my-plugin:review:security` for a subfolder), and `"agent": "code-reviewer"` in `.claude/settings.json` sets a project default, which the CLI flag overrides.
- Foreground vs background is picked from the first matching case: team teammate (foreground), `CLAUDE_CODE_DISABLE_BACKGROUND_TASKS=1` (foreground), fork mode on (background, the interactive default), fork mode off (background by default, foreground when Claude needs the result).
- Background subagents surface every permission prompt in the main session; a grant that lasts beyond one tool call (e.g. for the rest of the session) applies to the whole session, including the main conversation. Esc denies one tool call without stopping the subagent.
- When an API error cuts off a subagent: foreground returns partial text with a cut-off note (or fails with "Agent terminated early due to an API error" if there was no text); background is marked failed and the message includes the last output. A configured fallback model chain switches the subagent to the first accepting model.
- Since v2.1.210, each subagent's final report is scanned: backslashes are inserted into text imitating Claude Code output (such as `<system-reminder>`, `Human:`, `Assistant:`), and a `[harness: subagent output matched instruction-shaped pattern(s):` marker line is prepended for tag imitation or permission-setting mentions. Nothing is removed or reworded, and it is not a substitute for restricting what a subagent can reach.
- Common patterns: isolate high-volume output (tests, docs, logs), run parallel research on independent areas, and chain subagents in sequence; parallel subagents cost their own tokens and their results consume main context.
- Use the main conversation for back-and-forth, shared-context phases, quick targeted changes, and latency-sensitive work; use subagents for verbose output, enforced tool restrictions, and self-contained work that returns a summary.

---

## 7. [[wiki/07-skills-vs-subagents-and-patterns|Skills vs Subagents, Nesting, Limits, and Context]]

**In one sentence:** Use Skills for reusable workflows in the main context, and otherwise tune subagents through nesting depth (default three layers), a 20-subagent concurrency cap, a fresh isolated startup context, and resume via SendMessage.


- Skills are for reusable prompts or workflows that run in the main conversation context; subagents run in isolated context. For a question about something already in the conversation, `/btw` sees the full context but has no tool access, and its answer isn't added to history.
- Subagents can spawn subagents by default, up to three layers below the main conversation. At the depth limit, the Agent tool is withheld from every subagent except a fork, whose Agent tool returns an error instead of spawning. `CLAUDE_CODE_MAX_SUBAGENT_SPAWN_DEPTH` changes the limit (`2` caps at two layers, `1` turns nesting off).
- Concurrency is limited separately: by default, with 20 subagents running, spawning another fails with `Concurrent subagent limit reached` (Claude is told not to retry). `CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS` changes it (v2.1.217+); ultracode sessions are exempt; there is no cap on total subagents per session.
- A non-fork subagent starts with a fresh context: its system prompt, the delegation task message, CLAUDE.md files, git status, preloaded skills, and (v2.1.206+) a sibling roster. It does not get your conversation history, invoked skills, or files already read.
- Not passed to a non-fork subagent: output style, the main conversation's auto memory, and the parent's context window size (the window is sized by the subagent's own model).
- Each invocation creates a new instance; to continue work, Claude resumes the subagent via SendMessage (with agent ID or name), and the resumed subagent keeps its full conversation history. Built-in Explore and Plan are one-shot and can't be resumed.
- Agent messages never count as your approval of a permission prompt and can't change a subagent's permissions, CLAUDE.md, or configuration.
- Transcripts live at `~/.claude/projects/{project}/{sessionId}/subagents/agent-{agentId}.jsonl`, survive main-conversation compaction, and are deleted after `cleanupPeriodDays` (30 by default).

---

## 8. [[wiki/08-compaction-resume-and-lifecycle|Subagent Compaction, Forks, and Example Subagents]]

**In one sentence:** Subagents compact automatically like the main conversation, a fork is a subagent that inherits the whole conversation (and shares its prompt cache) to run side tasks in the background, and four example definitions (code reviewer, debugger, data scientist, database query validator) show how to scope tools and prompts.


- Subagents use the same automatic compaction logic as the main conversation, trigger under the same conditions, and `CLAUDE_AUTOCOMPACT_PCT_OVERRIDE` applies to them too.
- Compaction is logged in subagent transcript files as a `compact_boundary` system entry with `"trigger": "auto"`; `preTokens` (e.g. 167189) is the token count before compaction.
- A fork inherits the full conversation, system prompt, tools, and model of the main session, but its own tool calls stay out of your conversation and only its final result comes back.
- Start a fork with `/subtask <task>` (Claude Code v2.1.212+); on v2.1.161 through v2.1.211 the command is `/fork`. When agent view is off, `/fork` starts the forked subagent instead.
- A fork's first request reuses the parent's prompt cache (identical system prompt and tool definitions), making it cheaper than a fresh subagent for tasks needing the same context; a fork can't spawn further forks.
- Fork mode is on by default in interactive sessions (v2.1.232+) and off in `-p` non-interactive mode and the Agent SDK; `CLAUDE_CODE_FORK_SUBAGENT` set to `1` turns it on everywhere and `0` turns it off everywhere. An `Agent(fork)` deny rule stops forks while keeping fork mode.
- Best practices: focused subagents, descriptions that single out one subagent (combined set within the 15,000-token description budget), minimal tool access, and version control for project subagents.
- The db-reader example uses a `PreToolUse` hook on Bash; the validation script exits with code 2 to block a write and returns an error via stderr.

---

## 9. [[wiki/09-hook-validation-script|Hook Validation Script (Read-Only SQL Guard) and Next Steps]]

**In one sentence:** A small bash hook script reads the Bash command from stdin JSON, blocks SQL write keywords with exit code 2, and so acts as a backstop behind the subagent's system prompt, after which the docs point to plugins, the Agent SDK and MCP servers as next steps.


- The script `validate-readonly-query.sh` blocks SQL write operations and allows SELECT queries.
- It reads the hook's JSON input from stdin (`INPUT=$(cat)`) and extracts the command with `jq -r '.tool_input.command // empty'`.
- If the command is empty, the script exits 0 and allows it.
- It blocks case-insensitively, using `grep -iE` with word boundaries, on these keywords: INSERT, UPDATE, DELETE, DROP, CREATE, ALTER, TRUNCATE, REPLACE, MERGE.
- On a match it prints "Blocked: Write operations not allowed. Use SELECT queries only." to stderr and exits with code 2. Otherwise it exits 0.
- Exit code 2 blocks the operation and feeds the error message back to Claude.
- The system prompt already tells the subagent to refuse write requests, so the hook is a backstop: if the subagent tries a write anyway, Claude Code blocks it and the subagent sees the "Blocked" message.
- On macOS and Linux the script must be executable (`chmod +x ./scripts/validate-readonly-query.sh`). On Windows, write it in PowerShell and add `shell: powershell` to the hook entry.

---

## The argument in five moves

1. Subagents are specialized assistants with their own context window, prompt, tools and permissions, so noisy side work stays out of the main conversation, and Claude Code ships built-in ones (Explore, Plan, general-purpose).
2. You define your own as Markdown files with YAML frontmatter, loaded from project, user, CLI, managed and plugin scopes, where location sets priority.
3. Frontmatter fields, model choice and tool lists (`tools`, `disallowedTools`, MCP scoping, permission modes) narrow what each subagent can do, and bad files are silently skipped.
4. Skills, persistent memory, hooks and deny rules add knowledge, state and guardrails, while invocation options (delegation, @-mention, `--agent`) and foreground/background rules decide how subagents run.
5. Skills suit reusable workflows in the main context; subagents suit isolated work, bounded by nesting depth, a concurrency cap, and fresh startup context, with resume via SendMessage.
6. Compaction, forks and example definitions show lifecycle and practice, and a hook script that blocks SQL writes shows how to back up a prompt with enforcement, before pointing to plugins, the Agent SDK and MCP.
