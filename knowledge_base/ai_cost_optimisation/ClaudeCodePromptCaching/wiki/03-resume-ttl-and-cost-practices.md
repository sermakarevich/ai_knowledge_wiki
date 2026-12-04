> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Resuming Sessions, Cache Lifetime (TTL), Scope and Controls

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

---

## Resuming a session
When you resume a session, Claude Code sends the whole conversation again, and the request reads from the cache whatever part of its prefix is unchanged and still within the cache lifetime. The system prompt would change after a Claude Code upgrade or with different `--append-system-prompt` text on the resume. By default, the resumed conversation keeps the system prompt it started with, so its history still sits behind the same prompt, and the change takes effect once the conversation is compacted or in a new conversation. The source points to "System prompt flags in resumed conversations" for the cases where Claude Code rebuilds the prompt on every request instead.

## Cache lifetime
- Cached prefixes expire after a period of inactivity. Each request that hits the cache resets the timer, so the cache stays warm while you keep working.
- After a long enough gap, the next request recomputes the full input and re-establishes the cache, which is why the first turn back after stepping away can be noticeably slower.
- On a Pro or Max plan, when you resume a large session after a long break, Claude Code offers to resume from a summary so later requests don't carry the full history.
- The time to live (TTL) controls how long a gap the cache survives. The API offers a five-minute TTL, and a one-hour TTL that keeps the cache warm through longer breaks but bills cache writes at a higher rate.
- The longer TTL helps when you leave a session idle and come back, because you skip the reprocessing an expired prefix costs. It costs more on short bursts that never idle past five minutes, where the higher write rate applies and the longer lifetime goes unused.

### Which TTL each request gets
Claude Code decides the TTL per request; every request falls in one of two fixed buckets:
- **Main conversation:** interactive turns, non-interactive `-p` runs, Agent SDK turns, plus helpers run inline with them.
- **Everything else:** subagents, workflows, in-process teammates, forks, compaction, session titles.

Unless you choose a TTL, Claude Code requests the one-hour TTL only on a Claude subscription within your plan's included usage: for the main conversation plus a small set of helper requests Anthropic controls server-side.

| Request bucket | Claude subscription, within plan usage | Usage credits, API key, or cloud provider |
|---|---|---|
| Main conversation | One hour | Five minutes |
| Everything else | Five minutes, except server-controlled helper requests, which get one hour | Five minutes |

Once you go over your plan's usage limit and draw on usage credits, you are billed for that usage, so Claude Code drops the main conversation to the cheaper five-minute TTL. To keep one hour there, choose the TTL yourself.

### Choose the TTL yourself
Each control takes `5m` or `1h`; any other value is ignored.
- Main conversation: `promptCacheTtl` setting or `CLAUDE_CODE_PROMPT_CACHE_TTL` env var.
- Everything else: `subagentPromptCacheTtl` setting or `CLAUDE_CODE_SUBAGENT_PROMPT_CACHE_TTL` env var.

Both settings and both env vars require Claude Code v2.1.242 or later. With an API key or cloud provider, set `promptCacheTtl` to `1h` for a one-hour main-conversation cache; requests outside it keep five minutes until you choose a TTL for that bucket too.

Precedence (first match wins):
1. `FORCE_PROMPT_CACHING_5M=1` — forces five minutes for both buckets
2. The bucket's environment variable
3. The bucket's setting
4. For a subagent's requests, `cacheTtl` in the subagent's experimental frontmatter (requires v2.1.248+; a `1h` there is ignored while your subscription is using usage credits)
5. `ENABLE_PROMPT_CACHING_1H=1` — requests one hour for both buckets
6. The default for the request's bucket

Set `FORCE_PROMPT_CACHING_5M=1` when debugging cache behavior, comparing the two TTLs, or overriding a longer TTL set in managed settings.

To confirm which TTL the main conversation's cache writes used, run `claude -p "hello" --output-format json` and read `usage.cache_creation`: one-hour writes appear under `ephemeral_1h_input_tokens`, five-minute writes under `ephemeral_5m_input_tokens`.

Gateways and providers: through an LLM gateway set with `ANTHROPIC_BASE_URL`, part of the one-hour request travels in the `anthropic-beta` header, so configure the gateway to forward it unchanged. The one-hour TTL isn't available through the Claude apps gateway. On Amazon Bedrock, caching support, minimum cacheable prefix length and one-hour TTL availability vary by model; if cache token counts stay at zero, check supported models, regions and limits in the Bedrock docs.

## Cache scope
- In Claude Code, the cache is effectively scoped to one machine and directory. The system prompt embeds your auto memory paths, and the conversation opens with an announcement of working directory, platform, shell and OS version. Sessions in different directories build different prefixes and miss each other's cache.
- Parallel sessions in the same directory build matching prefixes and read each other's cache. Sequential sessions share the prefix only when the git status snapshot taken at startup matches (branch and recent commits).
- The underlying API cache is broader: isolated between organizations, and on some providers between workspaces. Within those boundaries, any two requests with the same model and prefix read the same cache.
- For Agent SDK fleets, the source points to "improve prompt caching across users and machines" to move the auto memory location out of the system prompt and share its cache entry.

## Check cache performance
Two token counts are reported on every response; the most direct live view is a statusline script reading the `current_usage` object.

| Field | Meaning |
|---|---|
| `cache_creation_input_tokens` | Tokens written to the cache this turn, billed at the cache write rate |
| `cache_read_input_tokens` | Tokens served from cache this turn, billed at the model's cached token rate, below the standard input rate |

- A high read-to-creation ratio means caching works well. If creation stays high turn after turn, something is changing in your prefix (see the "actions that invalidate the cache" section).
- `/usage`: after the main conversation's first response, a **Prompt cache (main)** line in the Session block shows hit ratio, miss count and whether the cache is warm now. A status line script can read the same numbers from the `prompt_cache` object. Both need Claude Code v2.1.251+.
- The line also names the likely cause of the last miss when identifiable, e.g. "likely cause: tool definitions changed" (v2.1.260+).
- Organization-wide: the OpenTelemetry exporter reports cache read and creation tokens per user and session (see Monitor usage).

## Subagents and the cache
- A subagent starts its own conversation with its own system prompt and tool set. Its first request doesn't read the parent's cache (prefixes differ); it warms its own cache across its turns. Subagents are outside the main-conversation TTL bucket, so they get five minutes even on a subscription until you choose longer.
- The parent's cache is unaffected: the subagent's call and result append to the conversation, leaving the parent's prefix intact.
- A fork inherits the parent's system prompt, tools and history exactly, so its first request reads the parent's cache.

Other requests that can read an earlier cached prefix:
- **Session copies:** a session copied with `/fork` receives its isolation instruction as a message at the end of the copied conversation, so the original's cache stays intact.
- **Compaction:** the summarization call uses the same prefix-sharing approach.
- **Resumed subagents:** the resumed run's first request can read the cache the original run warmed.
- **Workflow fan-outs:** for same-prefix agents, Claude Code holds all but the first for up to 5 seconds by default, so their first requests can read the prefix the first agent cached.

## Disable prompt caching
Occasionally useful when debugging with a specific model or provider. Set one of these to `1`:

| Variable | Effect |
|---|---|
| `DISABLE_PROMPT_CACHING` | Disable for all models |
| `DISABLE_PROMPT_CACHING_HAIKU` | Disable for the default Haiku model |
| `DISABLE_PROMPT_CACHING_SONNET` | Disable for the default Sonnet model |
| `DISABLE_PROMPT_CACHING_OPUS` | Disable for the default Opus model |
| `DISABLE_PROMPT_CACHING_FABLE` | Disable for Fable only |

- `DISABLE_PROMPT_CACHING_HAIKU` applies to the model the `haiku` alias resolves to, wherever it runs, including as main model (that coverage needs v2.1.283+). It also covers a background model set with the deprecated `ANTHROPIC_SMALL_FAST_MODEL` when it differs from the main model.
- A different Haiku version pinned as main model keeps caching; set `DISABLE_PROMPT_CACHING` for it.
- `..._SONNET` and `..._OPUS` apply to the model the `sonnet` / `opus` alias resolves to. Any other Sonnet or Opus ID as main model keeps caching: a session on `claude-sonnet-5` keeps caching while `sonnet` resolves to `claude-sonnet-5-5`. Use `DISABLE_PROMPT_CACHING` to disable it.
- To set policy across an organization, put these or the TTL variables in the `env` block of managed settings. "For normal use, leave caching enabled."

## Related resources
- Lessons from building Claude Code: Prompt caching is everything (design rationale for plan mode, deferred tool loading, compaction)
- Explore the context window
- Reduce token usage
- Track and reduce costs (cache token tracking and TTL configuration for Agent SDK callers)
- Prompt caching (underlying API mechanism, breakpoints, pricing)

**Covers:** "When you resume a session, Claude" through "Related resources" (resume, cache lifetime/TTL, cache scope, performance checks, subagents, disabling caching)
