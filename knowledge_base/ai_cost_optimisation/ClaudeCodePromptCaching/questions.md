---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---

> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: How Claude Code uses prompt caching - Claude Code Docs

### Q1. Why does Claude Code re-send the full context on every turn, and what makes this affordable?
> [!tip]- Answer
> The model remembers nothing between requests, so each request carries the system prompt, project context, all prior messages and tool results, and the new message. Prompt caching bills the unchanged start of the request at the cheaper cached rate and fully processes only what changed. See [[wiki/01-overview-and-how-caching-works|Overview]].

### Q2. In what order is a request laid out, and why does that order matter?
> [!tip]- Answer
> It goes from most stable to most volatile: system prompt (core instructions, tool definitions), then project context (CLAUDE.md, auto memory, unscoped rules), then the conversation. The match is an exact prefix, so a change early on forces recomputation of everything after it. A system prompt change invalidates everything. See [[wiki/01-overview-and-how-caching-works|Overview]].

### Q3. What happens to the cache when you switch model, change effort, or turn on fast mode?
> [!tip]- Answer
> Each model has its own cache, so switching models recomputes the whole request. Effort levels usually have separate caches too, except on Opus 5.5, Sonnet 5.5 and Fable 5.1 where effort changes keep the cache. Fast mode adds a header that is part of the cache key, so the first fast request misses once; later toggles keep the cache. See [[wiki/01-overview-and-how-caching-works|Overview]].

### Q4. Name several everyday actions that keep the cache and several that rebuild it.
> [!tip]- Answer
> Keeping it: editing repo files, editing CLAUDE.md, changing permission mode or output style, invoking skills, /recap, /rewind, plugin components, MCP reconnects. Rebuilding it: removing a tool definition, compaction, image/PDF trimming, and Claude Code upgrades. See [[wiki/02-what-breaks-the-cache|What breaks the cache]].

### Q5. How do bare deny rules like `Bash` differ from scoped ones like `Bash(rm *)` with respect to the cache?
> [!tip]- Answer
> Scoped deny rules and all allow/ask rules never change the prefix. A bare deny rule keeps the cache when tool search is active (the default on supported models), but removes the tool definition and invalidates the cache when tool search is unavailable or disabled. See [[wiki/02-what-breaks-the-cache|What breaks the cache]].

### Q6. Why is /compact most expensive when resuming an old session?
> [!tip]- Answer
> Compaction invalidates the conversation layer on purpose. On a warm cache the prefix is read from cache, so it costs a fraction of the context size. After a break longer than the cache lifetime, the full history is reprocessed uncached. See [[wiki/02-what-breaks-the-cache|What breaks the cache]].

### Q7. What are the default cache TTLs, and how can you change them?
> [!tip]- Answer
> The TTL is one hour only on a Claude subscription within included plan usage. It is five minutes for usage credits, API key, or cloud provider, and the main conversation drops to five minutes once a subscription goes over its limit. You set `5m` or `1h` per bucket with `promptCacheTtl` / `CLAUDE_CODE_PROMPT_CACHE_TTL` (main) and `subagentPromptCacheTtl` / `CLAUDE_CODE_SUBAGENT_PROMPT_CACHE_TTL` (others), on v2.1.242+. See [[wiki/03-resume-ttl-and-cost-practices|Resume, TTL and controls]].

### Q8. How can you tell whether caching is healthy, and what does persistently high `cache_creation_input_tokens` mean?
> [!tip]- Answer
> Compare `cache_creation_input_tokens` (written, at write rate) with `cache_read_input_tokens` (served from cache, cheaper). A high read-to-creation ratio is good. Persistently high creation means the prefix keeps changing. `/usage` shows a "Prompt cache (main)" line. See [[wiki/03-resume-ttl-and-cost-practices|Resume, TTL and controls]].

### Q9. Evaluation: You pay by API key and often take 10-minute breaks mid-task. Would you set the one-hour TTL, and what else would you do to protect the cache?
> [!tip]- Answer
> Likely yes: the API-key default is five minutes, so each 10-minute break expires the cache and forces a full re-read. The one-hour TTL costs more per cache write, so it only pays off if you really idle past five minutes; it wastes money on short bursts. Also pick model and effort at the start and save /compact for natural breaks. See [[wiki/03-resume-ttl-and-cost-practices|Resume, TTL and controls]] and [[wiki/01-overview-and-how-caching-works|Overview]].
