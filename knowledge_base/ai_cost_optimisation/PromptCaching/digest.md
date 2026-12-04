> [[index|Wiki]] | [[summary|Summary]]

# Prompt caching - Claude Platform Docs — Digest

## 1. [[wiki/01-caching-basics-and-pricing|Caching basics and pricing]]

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

## 2. [[wiki/02-structuring-your-prompt|Structuring your prompt]]

**In one sentence:** Put static content (tools, system, context, examples) first and place `cache_control` on the last block that is identical across requests, because writes happen only at breakpoints, reads look back at most 20 blocks for earlier writes, and changes to any earlier block invalidate everything after it.

## Key points
- Prefixes are built in the order tools, then system, then messages; each level builds on the previous ones, so a change at one level invalidates that level and all later ones.
- A `cache_control` breakpoint writes exactly one cache entry: a cumulative hash of the prefix ending at that block. Nothing is written for earlier positions.
- On a read, the system computes the hash at the breakpoint and, if there is no match, walks backward one block at a time. It finds prior writes, not stable content.
- The lookback window is 20 positions per breakpoint, counting the breakpoint itself. Consecutive `tool_use` blocks count as one position, and so do consecutive `tool_result` blocks.
- Putting the breakpoint on a block that changes every request (for example a timestamp plus user message) gives a fresh cache write every time and never a read. Put it on the last unchanged block instead.
- Up to 4 breakpoints are allowed. Breakpoints cost nothing themselves. You pay only for writes (25% more than base input for the 5-minute TTL), reads (10% of base input, 2.5% on Claude Fable 5.1 and Claude Mythos 5.1, 5% on Claude Opus 5.5) and uncached input.
- Minimum cacheable length depends on the model (512, 1,024, 2,048 or 4,096 tokens). Shorter prompts are processed without caching and no error is returned.
- Changing tool definitions invalidates the whole cache. Toggles such as web search, citations, speed, tool choice, images, thinking and effort invalidate only parts of it.

## 3. [[wiki/03-tracking-cache-performance|Tracking cache performance]]

**In one sentence:** You monitor caching through three `usage` fields (cache writes, cache reads, uncached input), and hit rates depend on stable prefixes, consistent settings, and choosing between the 5-minute and 1-hour TTL, with special rules for thinking blocks and mixed TTL billing.

## Key points
- Three `usage` fields show cache behaviour: `cache_creation_input_tokens` (written), `cache_read_input_tokens` (read), and `input_tokens` (only tokens after the last cache breakpoint). In streaming they come in the `message_start` event.
- Thinking blocks cannot carry `cache_control`, but they are cached automatically as part of request content when passed back with tool results. When read from cache they count as input tokens.
- On Opus 4.5+ and Sonnet 4.6+, thinking blocks are kept even when non-tool-result user content is added, so the cache stays valid. On earlier Opus/Sonnet and all Haiku models, such content strips all prior thinking blocks and invalidates the cache.
- Caches are isolated between organizations, and per workspace on the Claude API, Claude Platform on AWS and Microsoft Foundry. Bedrock and Google Cloud isolate at organization level only. Hits need 100% identical segments, and caching does not change output.
- The most common failure is a breakpoint on a block that changes (timestamps, per-request context, the incoming message). The prefix hash never matches, and lookback cannot find stable content behind the breakpoint.
- The default TTL is 5 minutes, refreshed at no extra charge when used more often. The 1-hour TTL (`"ttl": "1h"`) costs extra and suits prompts used less often than every 5 minutes but more often than hourly.
- 1-hour cache hits are not deducted from your rate limit, so it also improves rate limit utilization.
- When mixing TTLs, 1-hour entries must come before 5-minute entries. Billing uses positions A (highest hit), B (highest 1-hour block after A), C (last block): reads for A, 1-hour writes for B−A, 5-minute writes for C−B.

## 4. [[wiki/04-how-it-works|How it works: pre-warming the cache and caching examples]]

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

## 5. [[wiki/05-multiple-cache-breakpoints|Putting it all together: Multiple cache breakpoints]]

**In one sentence:** Up to 4 free cache breakpoints (tools, instructions, RAG documents, conversation) let each part of a prompt be cached and invalidated independently, though one breakpoint on the last stable block is usually enough, and the FAQ explains how to read usage fields, TTL, pricing and invalidation.

## Key points
- A request may define up to 4 cache breakpoints (`cache_control` parameters); the worked example uses all 4: last tool definition, static system instructions, RAG documents, and the final user message.
- Changes at any breakpoint invalidate that segment and everything after it, while earlier cached segments remain valid: new turn only = all 4 segments reused; changed RAG docs = first 2 reused; changed conversation = first 3 reused.
- In most cases a single breakpoint at the end of static content is sufficient; cache writes happen only at the block you mark, and a varying block (timestamp, incoming message) should come after the breakpoint.
- Multiple breakpoints are needed only if a growing conversation pushes the breakpoint 20 or more blocks past the last cache write (outside the lookback window), if sections update at different frequencies, or if you need explicit control for cost optimization.
- Breakpoints are free: you pay only for writes (25% more than base input for 5-minute TTL; 2x base for 1-hour), reads (a fraction of base price) and uncached input tokens.
- Total input = `cache_read_input_tokens + cache_creation_input_tokens + input_tokens`; `input_tokens` covers only tokens after the last breakpoint (e.g. 200,000 read + 0 created + 50 = 200,050).
- Default TTL is 5 minutes, refreshed on each use; 1-hour TTL is available. The lifetime is measured from the start of the request, not the end of the response.
- Changing thinking parameters or `output_config.effort`, toggling images, or modifying tool use settings breaks the cache; there is no manual cache clearing.

## 6. [[wiki/06-privacy-and-data-separation|Privacy and Data Separation]]

**In one sentence:** Prompt caches are keyed by a cryptographic hash of the prompt prefix and isolated per workspace or organization (never shared across organizations), so only identical prompts in the same scope can hit a cache; the page also covers Batches API use and two SDK beta-prefix errors.

## Key points
- Cache keys are a cryptographic hash of the prompts up to the cache control point, so only requests with identical prompts can access a given cache.
- On the Claude API, Claude Platform on AWS, and Microsoft Foundry, caches are isolated per workspace within an organization.
- On Bedrock and Google Cloud, caches are isolated per organization.
- In every case caches are never shared across organizations, even for identical prompts.
- It is safe to use `cache_control` anywhere, but to get reads the breakpoint must sit at the end of a stable prefix; on a block that changes every request (timestamp, arbitrary user input) it writes a fresh entry each time and never hits.
- With the Batches API, cache hits are best-effort because batch requests can be processed concurrently and in any order; the 1-hour cache improves hits.
- Cost-effective batch pattern: send one request with the shared prefix and a 1-hour cache block, then submit the rest once it completes (typical batches take 5 minutes to 1 hour, so 1-hour beats 5-minute).
- Prompt caching no longer needs the beta prefix: use `client.messages.create(**params)` instead of `client.beta.prompt_caching.messages.create` (Python) or `client.beta.promptCaching.messages.create` (TypeScript).

## The argument in five moves

1. Prompt caching lets the API resume from a cached prompt prefix, paying a small premium to write (1.25x or 2x) and a steep discount to read (usually 0.1x or less), enabled automatically or per block.
2. The savings depend on prompt structure: static content goes first, the breakpoint sits on the last identical block, and any earlier change invalidates everything after it.
3. You verify the result through the three `usage` fields, and hit rates hinge on stable prefixes, consistent settings and the right 5-minute or 1-hour TTL.
4. Pre-warming with `max_tokens: 0` and the standard patterns for system context, tools and multi-turn chats show how to fill the cache before real traffic arrives.
5. Up to 4 free breakpoints let tools, instructions, documents and conversation be cached and invalidated independently, though one breakpoint is usually enough.
6. Caches are keyed by a hash of the prefix and isolated per workspace or organization, so privacy holds, and Batches API use works best with a 1-hour cache.
