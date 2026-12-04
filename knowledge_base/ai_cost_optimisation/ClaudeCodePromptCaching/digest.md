> [[index|Wiki]] | [[summary|Summary]]

# How Claude Code uses prompt caching - Claude Code Docs — Digest

## 1. [[wiki/01-overview-and-how-caching-works|Overview and How Prompt Caching Works in Claude Code]]

**In one sentence:** Claude Code re-sends the full context every turn and relies on exact prefix matching so the API bills the unchanged start of each request at the cached rate, which means anything that changes the prefix (model, effort, fast mode, tool definitions, and so on) forces a slower, costlier full re-read.

## Key points
- Without caching the API would reprocess the full history on every turn; with caching it reuses processed content, bills the re-read at the cached token rate, and fully processes only what changed.
- The model remembers nothing between requests, so each request re-sends the system prompt, project context, every prior message and tool result, and the new message.
- The match is exact on the prefix: a change anywhere recomputes everything after it. There is no per-file or per-segment caching.
- Requests are ordered by stability: system prompt (core instructions, tool definitions), then project context (CLAUDE.md, auto memory, unscoped rules), then conversation (changes every turn). A system prompt change invalidates everything.
- Each model has its own cache, so switching models recomputes the whole request. On most models each effort level also has its own cache; on Opus 5.5, Sonnet 5.5 and Fable 5.1 with an API key or subscription, effort changes keep the cache.
- Turning on fast mode adds a header that is part of the cache key, so the first fast request has no cache hits; the cost is paid once per conversation, and later toggles keep the cache.
- Where the cache lives depends on authentication; a gateway that strips `cache_control` markers while returning success makes the entire conversation bill as uncached input on every turn.
- Advice: pick model and effort level at the top of a session and save `/compact` for natural breaks between tasks.

## 2. [[wiki/02-what-breaks-the-cache|What breaks the cache (and what keeps it)]]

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

## 3. [[wiki/03-resume-ttl-and-cost-practices|Resuming Sessions, Cache Lifetime (TTL), Scope and Controls]]

**In one sentence:** On resume Claude Code re-sends the whole conversation and reads whatever unchanged prefix is still within the cache lifetime (five minutes or one hour depending on plan, billing and settings), the cache is effectively per machine and directory, and you can tune the TTL, check hit rates and disable caching through settings and environment variables.

## Key points
- On resume, Claude Code sends the whole conversation again; the request reads from the cache whatever part of the prefix is unchanged and still within the cache lifetime. The resumed conversation keeps the system prompt it started with, so a Claude Code upgrade or different `--append-system-prompt` takes effect only after compaction or in a new conversation.
- Cached prefixes expire after inactivity; each cache hit resets the timer. The API offers a five-minute TTL and a one-hour TTL, and the one-hour TTL bills cache writes at a higher rate, so it costs more on short bursts that never idle past five minutes.
- Default TTL: one hour only on a Claude subscription within included plan usage (main conversation plus a few server-controlled helper requests); five minutes for usage credits, API key or cloud provider. Once a subscription goes over its limit and draws on usage credits, the main conversation drops to five minutes.
- You set TTLs per bucket (`5m` or `1h`) with `promptCacheTtl` / `CLAUDE_CODE_PROMPT_CACHE_TTL` (main conversation) and `subagentPromptCacheTtl` / `CLAUDE_CODE_SUBAGENT_PROMPT_CACHE_TTL` (everything else); these need Claude Code v2.1.242 or later. Precedence starts with `FORCE_PROMPT_CACHING_5M=1`.
- The cache is effectively scoped to one machine and directory because the system prompt embeds auto memory paths and the conversation opens with working directory, platform, shell and OS version. Parallel sessions in the same directory share cache; sequential ones only if the startup git status snapshot matches.
- Cache health is two numbers per response: `cache_creation_input_tokens` (written, at write rate) and `cache_read_input_tokens` (served from cache, below standard input rate). High read-to-creation is good; persistently high creation means the prefix keeps changing. `/usage` shows a "Prompt cache (main)" line (v2.1.251+), with likely cause of the last miss (v2.1.260+).
- Subagents start with their own prefix, so they do not read the parent's cache and get a five-minute TTL by default even on a subscription; forks, `/fork` copies, compaction, resumed subagents and workflow fan-outs can read an earlier cached prefix.
- Caching can be disabled via `DISABLE_PROMPT_CACHING` and per-model variants, useful for debugging; for normal use leave it enabled.

## The argument in five moves

1. Claude Code is stateless between requests, so every turn re-sends the whole context, and prompt caching makes that affordable by billing the unchanged start at a cheaper cached rate.
2. Caching works only on an exact prefix match, ordered from stable (system prompt, tools) to volatile (conversation), so any change early in the prefix forces a costly recompute of everything after it.
3. Model, effort, fast mode and gateway behavior are the main prefix-changing choices, so pick them at the start of a session.
4. Most everyday actions (file edits, CLAUDE.md edits, mode changes, skills, plugins, MCP reconnects) append to the conversation and keep the cache.
5. A few actions deliberately or unavoidably rebuild it: removing tools, compaction, image trimming and upgrades.
6. Cache entries expire, with a five-minute or one-hour lifetime depending on plan and settings, so resuming after a break costs more and the cache is tied to machine and directory.
7. You can tune TTLs, watch cache read and creation tokens in responses and `/usage`, and disable caching for debugging.
