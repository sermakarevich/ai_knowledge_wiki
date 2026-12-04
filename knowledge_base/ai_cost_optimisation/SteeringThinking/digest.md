> [[index|Wiki]] | [[summary|Summary]]

# Steering thinking - Claude Platform Docs — Digest

## 1. [[wiki/01-steering-thinking-guide|Steering Thinking: How Claude Decides When to Think]]

**In one sentence:** Claude decides per request whether and how much to think; you steer that with the effort parameter first and prompt guidance second, and you keep effort and thinking configuration fixed within a conversation because changing effort invalidates the prompt cache.

- Claude's thinking is adaptive: the model evaluates each request and decides whether to think and how much, so a simple factual question may get no thinking block at all while a multistep math or debugging task triggers deep reasoning.
- The decision is per request, so one conversation can mix turns with and without thinking; do not build logic that assumes every assistant turn starts with a thinking block.
- Effort (`output_config.effort`, not inside the `thinking` object) is the primary lever, with five levels: max, xhigh, high (default on most models), medium (default on Claude Opus 5.5), low. No level guarantees a thinking block on every request.
- In a tool-use loop the first request after new user input typically carries most of the reasoning; follow-up requests that only process tool results can skip thinking, even at xhigh and max. Thinking per request also tends to decrease as the conversation grows.
- Steer in order: set the effort level first, then add system-prompt or per-message guidance only if triggering still doesn't match. Per-message phrases ("Please think hard before responding." / "Answer directly without deliberating.") don't touch request parameters.
- Prompt-based steering is a prompt change: measure with and without it on representative traffic (thinking-block frequency, output tokens, latency, quality). Wording sensitivity is real.
- Turn validation is relaxed: assistant turns need not begin with a thinking block, so mixed-source or non-thinking history can be passed as-is. When you do have thinking blocks, pass them back unmodified, especially during tool use.
- Changing effort between requests invalidates prompt-cache breakpoints. In the demo, switching medium to low turned a full cache read (3546 tokens) into a 3546-token cache creation with 0 read. Setting effort explicitly to the model default equals omitting it and keeps the cache.

## 2. [[wiki/02-cost-control|Cost control]]

**In one sentence:** You don't set a thinking token budget; instead `max_tokens` is a hard cap and `effort` is soft guidance on thinking, and thinking is billed as output tokens (plus prior thinking blocks kept in context as input tokens) whether or not you display it.

- There is no thinking token budget; two controls bound cost: `max_tokens` (hard cap) and `effort` (soft guidance).
- `max_tokens` caps total output for the request, thinking and response text combined; Claude never generates past it.
- In a tool-use loop each request has its own `max_tokens`, so it does not bound the whole turn's spend.
- `effort` shapes how much output goes to thinking but does not guarantee a token count.
- At high effort and above, Claude may think extensively and is more likely to exhaust the budget; if you see `stop_reason: "max_tokens"`, raise `max_tokens` or lower effort.
- Thinking is billed as output tokens; prior thinking blocks kept in context are billed as input tokens (all turns on keep-all models, only the last turn elsewhere).
- Billing is identical for `display: "summarized"` and `display: "omitted"`; summary generation is not charged. Only visible output changes.
- `usage.output_tokens_details.thinking_tokens` shows raw reasoning tokens (≤ `output_tokens`); `output_tokens` stays the authoritative billing total.

## The argument in five moves

1. Claude, not you, decides per request whether to think and how deeply, so thinking is adaptive and a conversation can mix thinking and non-thinking turns.
2. You steer that decision with the effort parameter first, and only then with system-prompt or per-message wording.
3. Because prompt wording is fragile, treat any steering change like a prompt change and measure it on representative traffic.
4. Mechanically, keep one thinking configuration and effort per conversation, because changing effort silently invalidates the prompt cache (the 3546-token demo).
5. Cost is bounded not by a thinking budget but by `max_tokens` (hard cap) and effort (soft guidance), so size `max_tokens` for reasoning plus answer.
6. Thinking is billed as output tokens, with kept prior thinking billed as input, regardless of display setting; read `thinking_tokens` to see what you are paying for.
