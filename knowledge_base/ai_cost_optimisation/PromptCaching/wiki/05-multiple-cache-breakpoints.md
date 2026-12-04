> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Putting it all together: Multiple cache breakpoints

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

---

## The multi-breakpoint example

The example is a Python call (`claude-opus-5-5`, `max_tokens=1024`) to a research assistant with two tools (`search_documents`, `get_document`), a two-block system prompt, and a conversation with a tool use/result round trip. `cache_control: {"type": "ephemeral"}` is placed on:

| # | Breakpoint | Where it sits | What it caches |
|---|---|---|---|
| 1 | Tools cache | Last tool definition (`get_document`) | All tool definitions |
| 2 | Reusable instructions cache | First system block (instructions) | Static instructions that rarely change between requests |
| 3 | RAG context cache | Second system block ("Knowledge Base Context" with documents) | Documents, cached independently so RAG docs can change without invalidating tools or instructions |
| 4 | Conversation history cache | Final user message | Incremental caching as the conversation progresses |

The call ends with `print(response.usage.model_dump_json())`.

### Reuse behaviour
- Append a new turn without changing earlier content: all four cache segments are reused.
- Update RAG documents, keep tools and instructions: the first two segments are reused.
- Change the conversation, keep tools, instructions, documents: the first three segments are reused.
- "Changes at any breakpoint invalidate that segment and everything after it, while earlier cached segments remain valid."

### Usage fields
| Request | `input_tokens` | `cache_creation_input_tokens` | `cache_read_input_tokens` |
|---|---|---|---|
| First request | Minimal (tokens after the final breakpoint, near 0 here) | Tokens in all cached segments (tools + instructions + RAG + conversation) | 0 (no hits) |
| Later request with only a new user message (4th breakpoint moved to it) | Minimal (near 0 here) | Tokens in the new user message and the previous assistant turn (new conversation segment) | All previously cached tokens (tools + instructions + RAG + previous conversation) |

Especially powerful for: RAG applications with large document contexts; agent systems with multiple tools; long-running conversations; applications optimizing prompt parts independently.

## Data retention
- Prompt caching (automatic and explicit) is ZDR eligible; Anthropic does not store raw text of prompts or responses.
- KV cache representations and cryptographic hashes are held in memory only, not at rest.
- Minimum lifetime is 5 minutes (standard) or 1 hour (extended), then entries are "promptly, though not immediately" deleted.
- Entries are isolated between organizations and, on the Claude API, Claude Platform on AWS, and Microsoft Foundry, between workspaces within an organization.

## FAQ

**Do I need multiple breakpoints, or is one at the end sufficient?** Usually one at the end of static content: place it on the last block identical across requests; later requests read that entry. Keep it before any per-request varying block. Multiple breakpoints only if: (a) a growing conversation pushes the breakpoint 20+ blocks past the last cache write, outside the lookback window; (b) sections update at different frequencies; (c) you need explicit control for cost optimization. Example: system instructions (rarely change) plus RAG context (changes daily) can use two breakpoints.

**Do breakpoints add cost?** No. "The number of breakpoints doesn't affect pricing; only the amount of content cached and read matters." You pay for cache writes (25% more than base input for 5-minute TTL), cache reads, and regular uncached input.

**How to calculate total input tokens?** `total_input_tokens = cache_read_input_tokens + cache_creation_input_tokens + input_tokens`.
- `cache_read_input_tokens`: retrieved from cache.
- `cache_creation_input_tokens`: new tokens written at breakpoints.
- `input_tokens`: tokens after the last breakpoint, not cached. It does NOT represent all input tokens.
- Example: 200k document cached + 50-token question → 200,000 read, 0 created, 50 input = 200,050 total. This matters for both costs and rate limit usage.

**Cache lifetime?** Default minimum TTL is 5 minutes, refreshed each use; a 1-hour TTL is also offered.

**When does it start?** Measured from the start of the request that writes or reads the entry, not the end of the response. Generation time counts, so the reuse window is the lifetime minus generation time. For long responses where the next request may start after expiry, use the 1-hour TTL.

**How many breakpoints?** Up to 4.

**All models?** Supported on all active Claude models.

**Thinking?** Changing thinking parameters (switching modes, or changing the budget in extended mode) invalidates cached message prefixes, and can invalidate cached system prompts and tools, because thinking configuration is rendered into the prompt. `output_config.effort` behaves the same.

**Enabling?** Easiest: add `"cache_control": {"type": "ephemeral"}` at the top level of the request body (automatic caching). Alternatively, put at least one `cache_control` breakpoint on individual content blocks (explicit).

**Other API features?** Works with tool use and vision, but changing whether images are in the prompt or modifying tool use settings breaks the cache.

**Pricing?** 5-minute writes cost 25% more than base input; 1-hour writes cost 2x base input; hits cost a fraction of base (per-model multiplier in Pricing).

**Manual clearing?** Not possible. Cached prefixes expire automatically after a minimum of 5 minutes of inactivity.

**Tracking effectiveness?** Use `cache_creation_input_tokens` and `cache_read_input_tokens` in the response.

**What breaks the cache?** See "What invalidates the cache" in the docs.

**Covers:** "Putting it all together: Multiple cache breakpoints" through the end of the FAQ (data retention, breakpoints, usage-field arithmetic, TTL, thinking, pricing, clearing, tracking).
