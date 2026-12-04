> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# How it works: pre-warming the cache and caching examples

**In one sentence:** A request with `max_tokens: 0` writes the cache without generating output (pre-warming), and the same `cache_control` mechanism caches large system context, tool definitions and multi-turn conversations, with usage fields showing creation versus read tokens.

## Key points
- Setting `max_tokens: 0` makes the API read the prompt and write the cache at any `cache_control` breakpoint, then return immediately with an empty `content` array, `stop_reason: "max_tokens"` and a full `usage` block.
- The breakpoint must sit on the last block shared with the follow-up request (typically system prompt or tool definitions), not on the placeholder user message, otherwise the cache entry is keyed to the placeholder and the follow-up misses it.
- The pre-warm must use the same thinking configuration and `output_config.effort` as real traffic, because those values are rendered into the prompt; a different configuration writes an entry real traffic never hits.
- The default 5-minute cache needs a new pre-warm at least every 5 minutes; for longer gaps between user requests, use the 1-hour cache duration.
- `max_tokens: 0` is rejected with `invalid_request_error` when `stream: true`, extended thinking (`thinking.type: "enabled"`), structured outputs (`output_config.format`) or `tool_choice` of `tool`/`any` is set, and also inside Message Batches requests.
- `max_tokens: 0` replaces the old `max_tokens: 1` workaround: no single-token reply to discard, no output tokens billed, and unambiguous intent.
- Tool definitions are cached by putting `cache_control` on the last tool; all tools up to and including it form one prefix.
- In multi-turn chats, mark the final block of the final message with `cache_control`; the system uses the longest previously cached block sequence, and earlier hits also refresh the cache if hit within 5 minutes.

---

## Pre-warming with max_tokens: 0
Set `max_tokens: 0`. The API reads the prompt into the model and writes the cache at any `cache_control` breakpoint, then returns without generating output. Response: empty `content` array, `stop_reason: "max_tokens"`, fully populated `usage`.

Breakpoint placement: on the last block shared with the follow-up request (typically system prompt or tool definitions), not on the placeholder user message. This means using an explicit cache breakpoint rather than automatic caching, since automatic caching places the breakpoint on the last block, which here is the placeholder. The placeholder can be any string with non-whitespace content (the examples use `"warmup"`); it is read but never answered.

Python example (from the docs, condensed):

```python
prewarm = client.messages.create(
    model="claude-opus-5-5",
    max_tokens=0,
    system=[{"type": "text", "text": "You are an expert software engineer ...",
             "cache_control": {"type": "ephemeral"}}],
    messages=[{"role": "user", "content": "warmup"}],
)
print(prewarm.stop_reason)  # "max_tokens"
print(prewarm.content)      # []
```

Example response usage: `input_tokens: 8`, `cache_creation_input_tokens: 5120`, `cache_read_input_tokens: 0`, `cache_creation` = `ephemeral_5m_input_tokens: 5120` / `ephemeral_1h_input_tokens: 0`, `output_tokens: 0`, `service_tier: "standard"`, `inference_geo: "global"`. The `iterations` entry shows `output_tokens: 0`.

### Typical usage pattern
Fire a pre-warm when the application starts (or on a schedule), then send real user requests after it completes. The example defines a shared `SYSTEM_PROMPT` with `cache_control`, a `prewarm_cache()` function (`max_tokens=0`, "warmup" message) and a `respond()` function (`max_tokens=1024`) using the same system prompt.

> Keep in mind that the cache TTL still applies. For the default 5-minute cache, send a new pre-warm request at least every 5 minutes to keep the cache warm. For longer gaps between user requests, use the 1-hour cache duration instead.

### Limitations
| Setting | Result with `max_tokens: 0` |
|---|---|
| `stream: true` | `invalid_request_error` |
| Extended thinking (`thinking.type: "enabled"`) | `invalid_request_error` |
| Structured outputs (`output_config.format`) | `invalid_request_error` |
| `tool_choice` of `{"type": "tool", ...}` or `{"type": "any"}` | `invalid_request_error` |
| Inside a Message Batches request | Rejected |

Each implies output that a zero-token budget cannot produce. For batches: pre-warming targets time-to-first-token, which does not apply to batch processing, and a cache entry written during batch processing would likely expire before the follow-up request runs.

### Replacing the max_tokens=1 workaround
Previously some applications used `max_tokens: 1` warm-ups. `max_tokens: 0` is preferred: no output is produced, so there is no single-token reply to discard, no output tokens are billed, and the intent is unambiguous.

## Prompt caching examples
The prompt caching cookbook has more examples and best practices.

### Large context caching
A legal-analysis system prompt with a 50-page agreement block carrying `cache_control`; the user instruction stays uncached.

| Field | First request | Later requests within cache lifetime |
|---|---|---|
| `input_tokens` | tokens in user message only | tokens in user message only |
| `cache_creation_input_tokens` | tokens in entire system message, including the document | 0 |
| `cache_read_input_tokens` | 0 (no hit) | tokens in entire cached system message |

### Caching tool definitions
Place `cache_control` on the last tool in the `tools` array; all tools before and including it are cached as a single prefix. First request: `cache_creation_input_tokens` reflects all tool definitions; later requests within the lifetime show them under `cache_read_input_tokens`. For interaction with `defer_loading` and invalidation, see "Tool use with prompt caching".

### Continuing a multi-turn conversation
The final block of the final message is marked with `cache_control` each turn so the conversation is cached incrementally. The system looks up and uses the longest previously cached sequence of blocks. Blocks previously marked but not marked now still count as a cache hit (and a cache refresh) if hit within 5 minutes. `cache_control` is also kept on the system message so that, if it is evicted after more than 5 minutes unused, it is added back on the next request.

Expected usage per request:
- `input_tokens`: tokens in the new user message (minimal)
- `cache_creation_input_tokens`: tokens in the new assistant and user turns
- `cache_read_input_tokens`: tokens in the conversation up to the previous turn

**Covers:** "How it works" (max_tokens: 0 pre-warming, usage pattern, limitations, max_tokens=1 replacement) through "Prompt caching examples" (large context, tool definitions, multi-turn conversation)
