---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---
> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: Prompt caching - Claude Platform Docs

### Q1. What are the two ways to enable prompt caching, and how do they differ?
> [!tip]- Answer
> Automatic caching uses one top-level `cache_control` field; the breakpoint sits on the last cacheable block and moves forward as the conversation grows. Explicit caching puts `cache_control` on individual content blocks for fine-grained control. The two can be combined, but the automatic one uses one of the 4 breakpoint slots. See [[wiki/01-caching-basics-and-pricing|Caching basics and pricing]].

### Q2. What do cache writes and cache reads cost relative to base input price?
> [!tip]- Answer
> A 5-minute write costs 1.25x base input and a 1-hour write costs 2x. A read or refresh costs 0.1x on most models, 0.05x on Claude Opus 5.5, and 0.025x on Claude Fable 5.1 and Claude Mythos 5.1. See [[wiki/01-caching-basics-and-pricing|Caching basics and pricing]].

### Q3. A response streams for 4 minutes. How long do you have to send a follow-up that reuses the 5-minute cache, and why?
> [!tip]- Answer
> About 1 minute after the response completes. The lifetime is measured from the start of the request that wrote or read the entry, not from the end of its response. See [[wiki/01-caching-basics-and-pricing|Caching basics and pricing]].

### Q4. Why does putting `cache_control` on a block holding a timestamp plus the user message never produce cache reads?
> [!tip]- Answer
> The breakpoint writes a cumulative hash that includes the timestamp, so the hash differs on every request and never matches. The lookback only finds entries earlier requests wrote, and nothing was written at the stable blocks before it. Put the breakpoint on the last unchanged block instead. See [[wiki/02-structuring-your-prompt|Structuring your prompt]].

### Q5. Explain the 20-block lookback window. When do you need a second breakpoint?
> [!tip]- Answer
> On a read, the system checks at most 20 positions per breakpoint (counting the breakpoint itself), walking backward for a prior write. If a growing conversation adds 20 or more blocks since the last write, the old entry is outside the window and misses. A second breakpoint at the earlier position starts its own window and finds it. See [[wiki/02-structuring-your-prompt|Structuring your prompt]].

### Q6. Which three `usage` fields show cache behaviour, and what does `input_tokens` cover?
> [!tip]- Answer
> `cache_creation_input_tokens` (written), `cache_read_input_tokens` (read) and `input_tokens`. The last covers only tokens after the final cache breakpoint. If both cache fields are 0, the prompt was not cached, likely because it is below the model's minimum length. See [[wiki/03-tracking-cache-performance|Tracking cache performance]].

### Q7. When should you choose the 1-hour TTL over the default 5 minutes, and what ordering rule applies when mixing TTLs?
> [!tip]- Answer
> Use 1 hour for prompts reused less often than every 5 minutes but more often than hourly. It also helps rate limits, since 1-hour hits are not deducted from them. When mixing, 1-hour entries must come before 5-minute entries. See [[wiki/03-tracking-cache-performance|Tracking cache performance]].

### Q8. How do you pre-warm a cache, and what must match real traffic?
> [!tip]- Answer
> Send a request with `max_tokens: 0`. It writes the cache at the breakpoints and returns an empty `content` array with `stop_reason: "max_tokens"`. The breakpoint must be on the last block shared with the follow-up, and the thinking configuration and `output_config.effort` must match real traffic. See [[wiki/04-how-it-works|How it works]].

### Q9. With four breakpoints (tools, instructions, RAG documents, conversation), which segments are reused if only the RAG documents change?
> [!tip]- Answer
> The first two (tools and instructions). A change invalidates its own segment and everything after it, while earlier segments stay valid. A new turn alone reuses all four. See [[wiki/05-multiple-cache-breakpoints|Multiple cache breakpoints]].

### Q10. Evaluation: A team runs a large batch job with a shared 50k-token prefix and sees few cache hits. What would you recommend, and why?
> [!tip]- Answer
> Send one request first with the shared prefix in a 1-hour cache block, and submit the rest once it completes. Batch requests run concurrently and in any order, so hits are best-effort, and an entry exists only after the first response begins. Batches take 5 minutes to 1 hour, so the 1-hour TTL beats 5 minutes. Caches are isolated per workspace or organization, so keep the batch in one workspace. See [[wiki/06-privacy-and-data-separation|Privacy and Data Separation]].
