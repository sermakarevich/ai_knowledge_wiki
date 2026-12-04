---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---

> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: Steering thinking - Claude Platform Docs

### Q1. Does Claude think on every request? What does that mean for code that reads the conversation history?

> [!tip]- Answer
> No. Claude decides per request whether to think and how deeply, so a simple question may get no thinking block. One conversation can mix turns with and without thinking, so your code must not assume every assistant turn starts with a thinking block. See [[wiki/01-steering-thinking-guide|Steering Thinking]].

### Q2. In what order should you steer how often Claude thinks, and where does the effort setting go in the request?

> [!tip]- Answer
> Set the effort level first, then add system-prompt or per-message guidance only if triggering still doesn't match. Effort goes in `output_config.effort`, not inside the `thinking` object. The five levels are max, xhigh, high, medium and low. See [[wiki/01-steering-thinking-guide|Steering Thinking]].

### Q3. In a tool-use loop, which request usually carries most of the reasoning?

> [!tip]- Answer
> The first request after new user input. Follow-up requests that only process tool results can skip thinking, even at xhigh and max. Thinking per request also tends to decrease as the conversation grows. See [[wiki/01-steering-thinking-guide|Steering Thinking]].

### Q4. You change effort from medium to low halfway through a conversation. What happens to the prompt cache, and how can you get more or less thinking without that cost?

> [!tip]- Answer
> The cache is invalidated, because the resolved effort value is rendered into the prompt. In the demo, a 3546-token cache read became a 3546-token cache creation with 0 read. Instead, keep one configuration per conversation and append per-message guidance (for example "Answer directly without deliberating.") to the newest user message, which leaves earlier cache breakpoints intact. See [[wiki/01-steering-thinking-guide|Steering Thinking]].

### Q5. What two controls bound thinking cost, and why doesn't `max_tokens` cap the spend of a whole tool-use turn?

> [!tip]- Answer
> `max_tokens` is a hard cap on thinking plus response text, and `effort` is soft guidance that doesn't guarantee a token count. There is no thinking token budget. In a tool-use loop each request has its own `max_tokens`, so the cap doesn't limit the whole turn. See [[wiki/02-cost-control|Cost control]].

### Q6. Does switching `display` from "summarized" to "omitted" lower your bill? How is thinking billed, and where do you see the raw thinking tokens?

> [!tip]- Answer
> No. Billing is identical, and only the visible output changes. Thinking is billed as output tokens, and prior thinking blocks kept in context are billed as input tokens. Read `usage.output_tokens_details.thinking_tokens` for raw reasoning tokens. It is always ≤ `output_tokens`, which stays the authoritative billing total. See [[wiki/02-cost-control|Cost control]].

### Q7. Evaluation: Your agent sees many `stop_reason: "max_tokens"` truncations at high effort. How do you decide between raising `max_tokens` and lowering effort, and how would you validate a prompt-based alternative?

> [!tip]- Answer
> Raise `max_tokens` if quality on the truncated requests matters because they needed the reasoning. Lower effort if they were over-thought, which leaves more room for response text. Lowering effort at the start of a conversation is fine, but don't switch mid-conversation because it breaks the cache. Treat any prompt-based steering as a prompt change: compare runs with and without it on representative traffic for thinking-block frequency, output tokens, latency and quality. See [[wiki/02-cost-control|Cost control]] and [[wiki/01-steering-thinking-guide|Steering Thinking]].
