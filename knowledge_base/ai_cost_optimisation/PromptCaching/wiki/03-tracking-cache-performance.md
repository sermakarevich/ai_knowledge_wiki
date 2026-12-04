> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Tracking cache performance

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

---

## Tracking cache performance
Monitor these fields within `usage` in the response (or `message_start` event if streaming):
- `cache_creation_input_tokens`: tokens written to the cache when creating a new entry.
- `cache_read_input_tokens`: tokens retrieved from the cache for this request.
- `input_tokens`: input tokens not read from or used to create a cache (tokens after the last cache breakpoint).

## Caching with thinking blocks
- **Automatic caching alongside other content:** thinking blocks cannot be explicitly marked with `cache_control`, but are cached as part of request content on later calls with tool results (common in tool use).
- **Input token counting:** thinking blocks read from cache count as input tokens, which matters for cost calculation and token budgeting.
- **Cache invalidation patterns:**
  - Cache remains valid when only tool results are provided as user messages.
  - Opus 4.5+ and Sonnet 4.6+: thinking blocks preserved by default even with non-tool-result user content, so the cache remains valid.
  - Earlier Opus/Sonnet and all Haiku: cache is invalidated when non-tool-result user content is added, and all previous thinking blocks are stripped.
  - This happens even without explicit `cache_control` markers.

Example with tool use (weather in Paris):
- Request 1: user question → response `[thinking_block_1] + [tool_use block 1]`.
- Request 2: user question, assistant `[thinking_block_1] + [tool_use block 1]`, user `[tool_result_1, cache=True]` → response `[thinking_block_2] + [text block 2]`. The cache holds the request content (not the response): user message, thinking_block_1, tool_use block 1, tool_result_1.
- Request 3: adds assistant `[thinking_block_2] + [text block 2]` and a user text response with `cache=True`. On earlier Opus/Sonnet and all Haiku, this non-tool-result block strips prior thinking blocks; on Opus 4.5+/Sonnet 4.6+ they are kept and remain in the cached prefix.

See also "Thinking and prompt caching" and "What invalidates the cache".

## Cache storage and sharing
- **Organization and workspace isolation:** different organizations never share caches, even with identical prompts. Workspace isolation applies on the Claude API, Claude Platform on AWS and Microsoft Foundry; Bedrock and Google Cloud use organization-level isolation only.
- **Exact matching:** 100% identical prompt segments, including all text and images up to and including the block marked with cache control.
- **Output token generation:** caching has no effect; the response is identical to one without caching.

## Best practices for effective caching
- Start with automatic caching for multi-turn conversations (handles breakpoints automatically).
- Use explicit block-level breakpoints for sections with different change frequencies.
- Cache stable, reusable content: system instructions, background information, large contexts, frequent tool definitions.
- Place cached content at the beginning of the prompt.
- Use breakpoints to separate cacheable prefix sections.
- Put the breakpoint on the last block that stays identical across requests: for a static prefix plus varying suffix, the end of the prefix, not the varying block.
- Regularly analyze cache hit rates and adjust.

## Optimizing for different use cases
| Use case | Benefit |
|---|---|
| Conversational agents | Lower cost and latency for long conversations with long instructions or uploaded documents |
| Coding assistants | Better autocomplete and code base Q&A by keeping relevant sections or a summarized code base in the prompt |
| Large document processing | Include full long-form material, including images, without increasing response latency |
| Detailed instruction sets | Include 20+ diverse high-quality example answers instead of one or two |
| Agentic tool use | Faster multi-call workflows and iterative code changes, where each step needs a new API call |
| Talk to books, papers, docs, transcripts | Embed the entire document(s) and let users ask questions |

## Troubleshooting common issues
- Ensure cached sections are identical across calls; for explicit breakpoints, `cache_control` markers in the same locations.
- Check calls are within the cache lifetime (5 minutes by default).
- Verify `tool_choice`, image usage, the thinking configuration, and `output_config.effort` stay consistent.
- Validate you cache at least the minimum tokens for your model and platform (see Cache limitations).
- Confirm the breakpoint is on a block that stays identical. Cache writes happen only at the breakpoint; if that block changes, the prefix hash never matches. "The lookback does not find stable content behind the breakpoint; it only finds entries that earlier requests wrote at their own breakpoints."
- Verify stable key ordering in `tool_use` content blocks; some languages (for example, Swift, Go) randomize key order during JSON conversion, breaking caches.
- Use cache diagnostics to have the API compare consecutive requests and report which part diverged.

## 1-hour cache duration
If 5 minutes is too short, a 1-hour duration is offered at additional cost:

```json
"cache_control": { "type": "ephemeral", "ttl": "1h" }
```

Example response usage:

```json
{ "usage": { "input_tokens": 2048, "cache_read_input_tokens": 1800, "cache_creation_input_tokens": 248, "output_tokens": 503, "cache_creation": { "ephemeral_5m_input_tokens": 148, "ephemeral_1h_input_tokens": 100 } } }
```

`cache_creation_input_tokens` equals the sum of the values in the `cache_creation` object (148 + 100 = 248). Unrequested `ephemeral_5m_input_tokens` writes with server tools such as web search: see "Tool use with prompt caching".

### When to use the 1-hour cache
- Prompts used more often than every 5 minutes: keep the 5-minute cache, which is refreshed at no additional charge.
- Use 1 hour when prompts are used less often than every 5 minutes but more often than hourly, for example an agentic side-agent taking longer than 5 minutes, or a long chat where the user may not reply within 5 minutes.
- When latency matters and follow-ups may arrive after 5 minutes.
- To improve rate limit utilization, since cache hits are not deducted against your rate limit.

### Mixing different TTLs
Both can be used in one request, but longer-TTL entries must appear before shorter ones (1-hour before any 5-minute). The API determines three billing positions:
- **Position A:** token count at the highest cache hit (0 if no hits).
- **Position B:** token count at the highest 1-hour `cache_control` block after A (equals A if none).
- **Position C:** token count at the last `cache_control` block.

| Charge | Tokens |
|---|---|
| Cache read | A |
| 1-hour cache write | B − A |
| 5-minute cache write | C − B |

The source shows three example requests with different hits and misses and a different price each (illustrated in colored boxes, not reproduced here).

## Pre-warming the cache
Pre-warming loads your system prompt or tool definitions into the cache before a user triggers a real request. This removes the cache-miss latency penalty on the first interaction, reducing time-to-first-token (TTFT) for latency-sensitive applications.

**Covers:** "Tracking cache performance" through "Pre-warming the cache" (usage fields, thinking blocks, storage and sharing, best practices, use cases, troubleshooting, 1-hour cache, mixed TTLs, pre-warming).
