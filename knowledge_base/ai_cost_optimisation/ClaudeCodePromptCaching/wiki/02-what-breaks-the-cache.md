> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# What breaks the cache (and what keeps it)

**In one sentence:** Most Claude Code changes (MCP reconnects, plugin components, scoped deny rules, file or CLAUDE.md edits, mode/style switches, skills, /recap, /rewind) append to the conversation and keep the cache, while removing a tool definition, compaction, image trimming, and upgrades rebuild some or all of the prefix.

## Key points
- A remote MCP server that reconnects after a drop keeps the cache, unless a request sent during the reconnect adds the `WaitForMcpServers` tool; that invalidates the cache once, and the tool then stays listed for the rest of the conversation.
- Removing a tool on purpose (a deny rule, or disabling its server in /mcp) invalidates the cache because the definition is removed. Editing MCP config alone does not change the cache; it takes effect only after a restart.
- Plugin skills, commands, agents, hooks, monitors, and themes never invalidate the cache: their content is appended after the existing conversation. Plugins with MCP servers follow the MCP connect/remove rules.
- A bare deny rule such as `Bash` or `WebFetch` keeps the cache when tool search is active (the default on supported models), but removes the definition and invalidates the cache when tool search is unavailable or disabled. Scoped deny rules like `Bash(rm *)` and all allow/ask rules never change the prefix.
- Compaction deliberately invalidates the conversation layer. A mid-session /compact on a warm cache reads the prefix from cache and costs a fraction of the context size; after a break longer than the cache lifetime it reprocesses the full history uncached, so it costs the most when resuming an old session.
- Images and PDFs are removed in batches (oldest first) when a request would pass the API count limit or Claude Code's total-size cap. Each batch makes the conversation reprocess from the earliest changed message, so you see one slower turn per batch, not one per screenshot.
- A Claude Code upgrade usually changes the system prompt or tool definitions, so the first conversation after it builds the cache from the top; auto-update applies only on next launch, and `DISABLE_AUTOUPDATER=1` controls timing.
- Cache-safe actions: editing repo files (a `<system-reminder>` is appended), editing CLAUDE.md (not applied until /clear, /compact, or restart), changing permission mode, changing output style, invoking skills/commands, /recap, /rewind, and spawning a subagent.

---

## MCP servers: reconnects, removals, and config

| Event | Cache effect | Why |
|---|---|---|
| Remote server reconnects automatically after its connection drops | Kept, unless a request sent during the reconnect adds `WaitForMcpServers`, which invalidates the cache once | The server's definitions stay unchanged. The tool is added only if the conversation hasn't listed it yet, and then stays listed for the rest of the conversation |
| You remove a tool on purpose (deny rule, or disabling its server in /mcp) | Invalidated | The definition is removed |

- Resuming a conversation whose tools load into the prefix: one MCP server can still be connecting when the first request goes out. If the transcript recorded that server's tool definitions, the request includes them as recorded, so it doesn't change when the server finishes connecting with the same tools.
- "Editing your MCP config does not by itself change the cache. The new config takes effect only after a restart, which is when the server connects or disconnects."

## Enabling or disabling a plugin

Cost depends on which component types the plugin provides.

- **Components that keep the cache:** "Claude Code never invalidates the cache for a plugin's skills, commands, agents, hooks, monitors, or themes. It appends their content after the existing conversation, so the next request pays for that content and still reads everything before it from the cache."
- **Plugins with MCP servers:** same rules as connecting or removing an MCP server.
- **Code intelligence plugins:** enabling one gives Claude the LSP tool.

### When plugin changes apply
- A change in the /plugin menu goes through `/reload-plugins`, which Claude Code runs when you close the menu. You pay the cost (appended announcements or a full re-read) on the first turn after the change applies.
- Claude Code can also apply changes itself: it can reload a plugin with a command source, and it can activate a plugin during install from /plugin (the install summary says whether it did).
- `/cd` on v2.1.246 or later applies the plugins the new directory's settings enable as part of the move, without the full re-read warning that holds a /reload-plugins.
- In interactive sessions, adding or removing a plugin in a folder passed with `--plugin-dir` applies right away. If that would trigger a full re-read, Claude Code holds the change and shows a notice to run /reload-plugins. Requires v2.1.265 or later.
- If /reload-plugins would trigger a full re-read, Claude Code warns and doesn't apply it; `/reload-plugins --force` applies it anyway.
- /reload-plugins also runs in sessions without an interactive terminal (desktop app, Agent SDK, `-p` non-interactive mode) when typed directly (v2.1.260 or later). There it applies everything except plugin MCP server changes, which take effect next session, so they never cost a full re-read mid-session.

### Plugins you enable and then disable in one session
Disabling a plugin enabled earlier in the session restores the previous request shape. If that prefix is still within its cache lifetime, the next request reads the older cache entry instead of rebuilding.

## Denying an entire tool

- A bare tool name like `Bash` or `WebFetch` as a deny rule means Claude can't call that tool from your next request on, whether added through /permissions (including mid-turn) or by editing a settings file directly.
- Tool search active (default on supported models): tool definitions don't change and the cached prefix survives.
- Tool search unavailable or disabled: Claude Code removes the definition from the next request, which invalidates the cache; removing the rule later does too.
- Rules that block a tool this way match in the tool-name position: a bare tool name, the equivalent `Bash(*)`, or a tool-name glob like `"*"`. A glob matching only MCP tools, such as `"mcp__*"`, blocks those tools the same way.
- Scoped deny rules like `Bash(rm *)`, and all allow and ask rules, don't change which tools Claude sees. They are checked when Claude attempts a call, leaving the prefix intact.

## Compacting the conversation

- Compaction replaces message history with a summary. By design this invalidates the conversation layer: the new, shorter history doesn't share a prefix with the old one.
- The system prompt layer is reused, unless the conversation was resumed while keeping a system prompt that would otherwise have changed; then the first compaction switches to the current prompt and that layer rebuilds once.
- Project context reloads from disk and cache-hits only if CLAUDE.md and memory are unchanged since session start.
- The summary comes from a separate request with the same system prompt, tools, and history, plus a summarization instruction appended as a final user message.

| Situation | What the summarization request does |
|---|---|
| Cache warm | Reads the prefix from cache; a mid-session /compact "costs a fraction of what the context size suggests" and spends most time generating the summary |
| After a break longer than the cache lifetime | No cache to read; reprocesses the full history as uncached input, which is why /compact costs the most when you resume an old session |

In both cases the turn after compaction rebuilds the conversation cache for only the much shorter summary, so that turn is not the slow part.

**Practice:** compaction works in your favor when the discarded context is no longer needed. Run /compact at a natural break (between tasks) rather than waiting for auto-compaction mid-task. To abandon a path entirely, /rewind to an earlier turn: it truncates back to an already-cached prefix instead of building a new one.

## Accumulating many images

- The API limits images and PDFs per request (see Request limits in the API docs); Claude Code also caps their total size, so large screenshots hit the limit with fewer images.
- When the next request would pass either limit, Claude Code removes a batch of the oldest images and PDFs, leaving room for more before it must remove again. Claude can no longer see removed images; share one again if needed.
- Removal changes the messages that held them, so the next request reprocesses the conversation from the earliest of those messages onward. One slower turn per batch.

## Upgrading Claude Code

- A new version typically updates the system prompt or tool definitions, so the first conversation after an upgrade builds its cache from the top.
- Auto-update downloads in the background but applies on next launch, never mid-session, so it shows up as an uncached first turn after restart.
- Set `DISABLE_AUTOUPDATER=1` to control when upgrades apply. For the cost of resuming a conversation started before the upgrade, see Resuming a session.

## Actions that keep the cache

These either append to the end of the conversation or don't touch the request at all. Some, like editing CLAUDE.md, keep the cache for the same reason the change doesn't reach the running session until /clear, /compact, or a restart.

| Action | Why it is cache-safe |
|---|---|
| Editing files in your repository | File contents enter context only when read, and reads append. Editing a previously read file doesn't change the earlier read; Claude Code appends a `<system-reminder>` noting the change, and Claude re-reads if needed |
| Editing CLAUDE.md mid-session | Project-root and user-level CLAUDE.md are read once at start and held in memory; the edit doesn't invalidate the cache, but also doesn't apply until the next /clear, /compact, or restart |
| Changing permission mode | System prompt and tool definitions don't change. Exception: plan mode with the `opusplan` model setting switches between Opus and Sonnet, making the toggle a model switch |
| Changing output style | Via /output-style, /config, or `outputStyle`, applies from the next message; instructions arrive as a conversation message, so the system prompt and earlier conversation are still read from cache. Before v2.1.251 the switch kept the cache but didn't apply until /clear or a new session |
| Invoking skills and commands | Instructions are injected as user messages at the point of invocation. A skill or command whose frontmatter names a model can be a model switch for that turn |
| Running /recap | Appends the summary as command output rather than replacing history (unlike /compact), so the cached prefix stays intact |
| Rewinding the conversation | /rewind truncates to an earlier turn; the remaining history is what the cache was built from, so the next request hits the earlier entry. Every turn since then read through that prefix, keeping it warm even if the original turn was older than the TTL. Restoring file checkpoints has no separate cache effect |
| Spawning a subagent | Listed as cache-safe; no further detail in this section |

Nested CLAUDE.md files in subdirectories and rules with `paths:` frontmatter load later, on demand. Editing one yourself before it loads takes effect; after it loads it is part of the conversation history, so a mid-session edit doesn't retroactively change it.

**Covers:** "A remote server reconnects automatically after…" through the "Resuming a session" heading (MCP reconnects, plugins, deny rules, compaction, images, upgrades, and the cache-keeping actions list).
