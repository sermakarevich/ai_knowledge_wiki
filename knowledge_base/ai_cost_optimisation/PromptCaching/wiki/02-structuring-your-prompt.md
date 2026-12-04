> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Structuring your prompt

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

---

## Structuring your prompt

> Place static content (tool definitions, system instructions, context, examples) at the beginning of your prompt. Mark the end of the reusable content for caching using the cache_control parameter.

Cache prefixes are created in the order tools, system, then messages. This order forms a hierarchy where each level builds upon the previous ones.

### How automatic prefix checking works

One cache breakpoint at the end of your static content is enough. The system automatically finds the longest prefix that a prior request already wrote to the cache. Three core principles:

1. **Cache writes happen only at your breakpoint.** Marking a block with `cache_control` writes exactly one cache entry: a hash of the prefix ending at that block. The hash is cumulative, covering everything up to and including the breakpoint, so changing any block at or before the breakpoint produces a different hash on the next request.
2. **Cache reads look backward for entries that prior requests wrote.** The system computes the prefix hash at your breakpoint and checks for a match. If none exists, it walks backward one block at a time, checking whether the prefix hash at each earlier position matches something already in the cache. It is looking for prior writes, not for stable content.
3. **The lookback window is 20 blocks.** At most 20 positions are checked per breakpoint, counting the breakpoint itself as the first. If nothing matches, checking stops (or resumes from the next explicit breakpoint, if any). On the Claude API, a run of consecutive `tool_use` blocks counts as one position, and so does a run of consecutive `tool_result` blocks, so a turn with many parallel tool calls does not push the previous entry out of the window on its own.

### Example: lookback in a growing conversation

You append new blocks each turn and set `cache_control` on the final block of each request.

| Turn | Blocks | Breakpoint | What happens |
|---|---|---|---|
| 1 | 10 | block 10 | No prior entries. Writes an entry at block 10. |
| 2 | 15 | block 15 | Block 15 has no entry, so the system walks back to block 10 and finds the turn-1 entry. Hit at block 10; only blocks 11-15 are processed fresh; a new entry is written at block 15. |
| 3 | 35 | block 35 | Checks 20 positions (blocks 35 through 16) and finds nothing. The turn-2 entry at block 15 is one position outside the window, so no hit. A second breakpoint at block 15 starts a second lookback window there and finds the turn-2 entry. |

### Common mistake: breakpoint on content that changes every request

The prompt has a large static system context (blocks 1-5) followed by a per-request block with a timestamp and the user message (block 6). You set `cache_control` on block 6.

- **Request 1:** cache write at block 6. The hash includes the timestamp.
- **Request 2:** the timestamp differs, so the hash at block 6 differs. The lookback walks through blocks 5, 4, 3, 2 and 1, but nothing was ever written at those positions. No hit. You pay for a fresh cache write on every request and never get a read.

The lookback does not find stable content behind your breakpoint and cache it. It finds entries that prior requests already wrote, and writes happen only at breakpoints. Move `cache_control` to block 5, the last block that stays the same, and every later request reads the cached prefix. Automatic caching hits the same trap: it places the breakpoint on the last cacheable block, which here is the one that changes every request, so use an explicit breakpoint on block 5.

**Key takeaway:** Place `cache_control` on the last block whose prefix is identical across the requests you want to share a cache. In a growing conversation the final block works as long as each turn adds fewer than 20 blocks. For a prompt with a varying suffix (timestamps, per-request context, the incoming message), put the breakpoint at the end of the static prefix, not on the varying block.

### When to use multiple breakpoints

Up to 4 cache breakpoints can be defined, to:
- Cache sections that change at different frequencies (for example, tools rarely change, but context updates daily).
- Have more control over exactly what gets cached.
- Ensure a cache hit when a growing conversation pushes your breakpoint 20 or more blocks past the last cache write.

## Understanding cache breakpoint costs

Breakpoints themselves add no cost. You are charged only for:

| Item | Price |
|---|---|
| Cache writes | 25% more than base input tokens (5-minute TTL) |
| Cache reads | 10% of base input price; 2.5% on Claude Fable 5.1 and Claude Mythos 5.1; 5% on Claude Opus 5.5 |
| Regular input tokens | Base price, for any uncached content |

Adding more breakpoints does not increase cost; you pay based on what is actually cached and read. Breakpoints give control over which sections can be cached independently.

## Cache limitations

Minimum cacheable prompt length (Claude API, Claude Platform on AWS, Google Cloud, Microsoft Foundry; the same on every platform where the model is available):

| Minimum tokens | Models |
|---|---|
| 512 | Claude Fable 5.1, Claude Mythos 5.1, Claude Opus 5.5, Claude Opus 5, Claude Sonnet 5.5, Claude Fable 5, Claude Mythos 5 |
| 1,024 | Claude Opus 4.8, Claude Sonnet 5, Claude Sonnet 4.6, Claude Sonnet 4.5, Claude Opus 4.1 (retired, except on Bedrock and Google Cloud), Claude Opus 4 (retired, except on Google Cloud), Claude Sonnet 4 (retired, except on Bedrock and Google Cloud) |
| 2,048 | Claude Mythos Preview, Claude Opus 4.7, Claude Haiku 3.5 (retired, except on Bedrock and Google Cloud) |
| 4,096 | Claude Opus 4.6, Claude Opus 4.5, Claude Haiku 4.5 |

- Shorter prompts cannot be cached even if marked with `cache_control`. They are processed without caching and no error is returned.
- To check, read the response usage fields: if both `cache_creation_input_tokens` and `cache_read_input_tokens` are 0, the prompt was not cached (likely too short).
- If a prompt falls just short of the minimum, expanding the cached content to reach it is often worthwhile, since cache reads cost much less than uncached input.
- For concurrent requests, a cache entry only becomes available after the first response begins. To get hits for parallel requests, wait for the first response before sending the rest.
- Currently "ephemeral" is the only supported cache type, with a default 5-minute lifetime.

## What can be cached

Most blocks can be cached, either automatically or by marking them with `cache_control`:
- **Tools:** tool definitions in the `tools` array
- **System messages:** content blocks in the `system` array
- **Text messages:** blocks in `messages.content`, for both user and assistant turns
- **Images & documents:** blocks in `messages.content`, in user turns
- **Tool use and tool results:** blocks in `messages.content`, in both user and assistant turns

## What cannot be cached

- **Thinking blocks** cannot be cached directly with `cache_control`. They CAN be cached alongside other content when they appear in previous assistant turns, and then they DO count as input tokens when read from cache.
- **Sub-content blocks** (like citations) cannot be cached directly; cache the top-level block. The top-level document blocks that serve as citation sources can be cached, so cache the documents the citations reference.
- **Empty text blocks** cannot be cached.

## What invalidates the cache

The hierarchy is tools → system → messages. A change at one level invalidates that level and all later ones. ✘ = invalidated, ✓ = stays valid.

| What changes | Tools | System | Messages | Impact |
|---|---|---|---|---|
| Tool definitions | ✘ | ✘ | ✘ | Modifying names, descriptions or parameters invalidates the entire cache |
| Web search toggle | ✓ | ✘ | ✘ | Enabling/disabling web search modifies the system prompt |
| Citations toggle | ✓ | ✘ | ✘ | Enabling/disabling citations modifies the system prompt |
| Speed setting | ✓ | ✘ | ✘ | Switching between `speed: "fast"` and standard invalidates system and message caches |
| Tool choice | ✓ | ✓ | ✘ | Changes to `tool_choice` only affect message blocks |
| Images | ✓ | ✓ | ✘ | Adding/removing images anywhere in the prompt affects message blocks |
| Thinking parameters | Model-specific | Model-specific | ✘ | The thinking configuration (mode, and `budget_tokens` in extended mode) is rendered into the prompt, so changing it always invalidates message blocks; tool and system caches are also invalidated on models that render the configuration ahead of them |
| Effort setting | Model-specific | Model-specific | ✘ | Changing `output_config.effort` always invalidates message blocks, with the same model-specific effect as thinking parameters. Setting effort explicitly to the model's default equals omitting it and does not invalidate. On models with per-message effort, a change carried in a `role: "system"` message inside `messages` leaves the cached prefix intact |
| Non-tool results passed to extended thinking requests | ✓ | ✓ | Model-specific | On Opus 4.5+ and Sonnet 4.6+, thinking blocks are preserved by default, so the cache stays valid (✓). On earlier Opus/Sonnet models and all Haiku models, previously cached thinking blocks are stripped and messages after them are removed from the cache (✘) |
| Dropped thinking blocks | ✓ | ✓ | ✘ | When the API drops a Claude Fable 5.1, Claude Mythos 5.1, Claude Opus 5.5 or Claude Sonnet 5.5 thinking block that isn't preserved on that request (for example, one replayed to a model that can't read it), the cached prefix changes from that block's position onward. Blocks the receiving model can read, passed back unchanged, keep the cache intact |

### Mid-conversation tool changes

On models that support it, the `inline-tools-2026-09-15` beta header lets you add a tool, or change a tool's definition, partway through a conversation without editing `tools`. Send the definition in a `tool_addition` block in a mid-conversation system message and leave `tools` exactly as first sent. The cached prefix still matches, so only the appended message is processed as new input. The one exception is a `tools` array with no non-deferred tool, where the first tool defined this way costs one full cache miss on that request.

**Covers:** the "Structuring your prompt" section through "What invalidates the cache" (automatic prefix checking, breakpoint costs, limitations, cacheable and non-cacheable blocks, invalidation table).
