> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Caching basics and pricing

**In one sentence:** Prompt caching lets the API resume from a cached prompt prefix (enabled automatically with one top-level `cache_control` field or explicitly per block), charging a small premium to write the cache (1.25x for 5 minutes, 2x for 1 hour) and a steep discount (usually 0.1x, as low as 0.025x) to read it.

## Key points
- Prompt caching "optimizes your API usage by allowing resuming from specific prefixes in your prompts", cutting processing time and cost for repetitive tasks or prompts with consistent elements.
- Two ways to enable it: automatic caching (one top-level `cache_control` field; the breakpoint is placed on the last cacheable block and moves forward as the conversation grows) and explicit breakpoints (`cache_control` on individual content blocks).
- Default cache lifetime is 5 minutes, refreshed at no extra cost on every use; a 1-hour TTL is available at 2x the base input price. The lifetime is measured from the *start* of the request that writes or reads the entry, so a 4-minute streaming response leaves only about 1 minute for the follow-up.
- Cache hits and refreshes cost 0.1x base input on most models, 0.05x on Claude Opus 5.5, and 0.025x on Claude Fable 5.1 and Claude Mythos 5.1. 5-minute writes cost 1.25x base input; 1-hour writes cost 2x.
- Caching works on all active Claude models, both automatic and explicit.
- Automatic and explicit breakpoints can be combined, but the automatic one consumes one of the 4 available breakpoint slots.
- Pricing, minimum token thresholds, context ordering requirements and the 20-block lookback window are the same for automatic and explicit caching.
- Edge cases: same-TTL explicit marker on the last block makes automatic caching a no-op; different TTL, or 4 explicit breakpoints already present, gives a 400 error; an ineligible last block makes the system walk backward to the nearest eligible one, else caching is skipped.

---

## Note on the source
The page opens with a cookie-settings banner (Customize / Reject all / Accept all). It is noise and carries no technical content.

## What prompt caching is
"Prompt caching optimizes your API usage by allowing resuming from specific prefixes in your prompts. This significantly reduces processing time and costs for repetitive tasks or prompts with consistent elements."

Two ways to enable it:
- **Automatic caching:** add a single `cache_control` field at the top level of the request. The system applies the cache breakpoint to the last cacheable block and moves it forward as conversations grow. Best for multi-turn conversations.
- **Explicit cache breakpoints:** place `cache_control` directly on individual content blocks for fine-grained control.

Minimal example (Python): `client.messages.create(model="claude-opus-5-5", max_tokens=1024, cache_control={"type": "ephemeral"}, system=..., messages=[...])`. The system caches all content up to and including the last cacheable block; later requests with the same prefix reuse it.

## How prompt caching works
1. The system checks whether a prompt prefix, up to a cache breakpoint, is already cached from a recent query.
2. If found, it uses the cached version, reducing processing time and cost.
3. Otherwise it processes the full prompt and caches the prefix once the response begins.

Especially useful for: prompts with many examples; large context or background information; repetitive tasks with consistent instructions; long multi-turn conversations.

Lifetime: default 5 minutes, refreshed at no additional cost each time the cached content is used. It is measured from the start of the request that writes or reads the entry, not from the end of its response: "if a response takes 4 minutes to stream, a follow-up request that reuses the same cached prefix must start within about 1 minute of that response completing."

## Pricing (per million tokens)

| Model | Input | Output | 5m writes | 1h writes | Hits and refreshes |
|---|---|---|---|---|---|
| Claude Fable 5.1 | $10 | $50 | $12.50 | $20 | $0.25 (0.025x) |
| Claude Opus 5.5 | $4 | $20 | $5 | $8 | $0.20 (0.05x) |
| Claude Sonnet 5.5 | $2 | $10 | $2.50 | $4 | $0.20 |
| Claude Haiku 4.5 | $1 | $5 | $1.25 | $2 | $0.10 |
| Claude Mythos 5.1 | $10 | $50 | $12.50 | $20 | $0.25 (0.025x) |
| Claude Fable 5 | $10 | $50 | $12.50 | $20 | $1 |
| Claude Mythos 5 | $10 | $50 | $12.50 | $20 | $1 |
| Claude Opus 5 | $5 | $25 | $6.25 | $10 | $0.50 |
| Claude Opus 4.8 / 4.7 / 4.6 / 4.5 | $5 | $25 | $6.25 | $10 | $0.50 |
| Claude Opus 4.1 / Opus 4 | $15 | $75 | $18.75 | $30 | $1.50 |
| Claude Sonnet 5 | $2 | $10 | $2.50 | $4 | $0.20 |
| Claude Sonnet 4.6 / 4.5 / 4 | $3 | $15 | $3.75 | $6 | $0.30 |
| Claude Haiku 3.5 | $0.80 | $4 | $1 | $1.60 | $0.08 |

Footnotes from the source:
- Cache hits and refreshes on Claude Fable 5.1 and Claude Mythos 5.1 are priced at 0.025x the base input price.
- Cache hits and refreshes on Claude Opus 5.5 are priced at 0.05x the base input price.
- "All other models use the standard 0.1x multiplier."

## Supported models
"Prompt caching (both automatic and explicit) is supported on all active Claude models."

## Automatic caching
Add a single `cache_control` field at the top level of the request body instead of on individual blocks; the breakpoint goes on the last cacheable block.

### Multi-turn behaviour
The cache point moves forward automatically as the conversation grows. Each new request caches everything up to the last cacheable block; earlier content is read from cache.

| Request | Content (cache point at last user turn) | Cache behavior |
|---|---|---|
| 1 | System + User(1) + Asst(1) + User(2) | Everything written to cache |
| 2 | System + User(1) + Asst(1) + User(2) + Asst(2) + User(3) | System through User(2) read from cache; Asst(2) + User(3) written |
| 3 | System + ... + Asst(3) + User(4) | System through User(3) read from cache; Asst(3) + User(4) written |

"The cache breakpoint automatically moves to the last cacheable block in each request, so you don't need to update any cache_control markers as the conversation grows."

### TTL support
Automatic caching uses a 5-minute TTL by default. A 1-hour TTL costs 2x the base input token price: `{ "cache_control": { "type": "ephemeral", "ttl": "1h" } }`.

### Combining with block-level caching
Compatible with explicit breakpoints; the automatic breakpoint uses one of the 4 available slots. Example: explicit breakpoint on the system prompt block, plus a top-level `cache_control` so automatic caching handles the conversation.

### What stays the same
"Pricing, minimum token thresholds, context ordering requirements, and the 20-block lookback window all apply the same as with explicit breakpoints."

### Edge cases
- Last block already has explicit `cache_control` with the same TTL: automatic caching is a no-op.
- Last block has explicit `cache_control` with a different TTL: the API returns a 400 error.
- 4 explicit block-level breakpoints already exist: 400 error (no slot left).
- Last block not eligible: the system silently walks backward to the nearest eligible block; if none, caching is skipped.

## Explicit cache breakpoints
Place `cache_control` directly on individual content blocks. Useful when different sections change at different frequencies, or when you need fine-grained control over exactly what is cached.

**Covers:** cookie banner, introduction, "How prompt caching works", Pricing, Supported models, Automatic caching (all subsections), opening of Explicit cache breakpoints.
