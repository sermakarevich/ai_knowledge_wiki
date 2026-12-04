> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Cost control

**In one sentence:** You don't set a thinking token budget; instead `max_tokens` is a hard cap and `effort` is soft guidance on thinking, and thinking is billed as output tokens (plus prior thinking blocks kept in context as input tokens) whether or not you display it.

## Key points
- There is no thinking token budget; two controls bound cost: `max_tokens` (hard cap) and `effort` (soft guidance).
- `max_tokens` caps total output for the request, thinking and response text combined; Claude never generates past it.
- In a tool-use loop each request has its own `max_tokens`, so it does not bound the whole turn's spend.
- `effort` shapes how much output goes to thinking but does not guarantee a token count.
- At high effort and above, Claude may think extensively and is more likely to exhaust the budget; if you see `stop_reason: "max_tokens"`, raise `max_tokens` or lower effort.
- Thinking is billed as output tokens; prior thinking blocks kept in context are billed as input tokens (all turns on keep-all models, only the last turn elsewhere).
- Billing is identical for `display: "summarized"` and `display: "omitted"`; summary generation is not charged. Only visible output changes.
- `usage.output_tokens_details.thinking_tokens` shows raw reasoning tokens (≤ `output_tokens`); `output_tokens` stays the authoritative billing total.

---

## Cost control

Two controls bound cost:

- **`max_tokens`**: hard cap on total output for the request, thinking and response text combined. In a tool-use loop each request in the turn has its own `max_tokens`, so it doesn't bound the whole turn's spend.
- **`effort`**: soft guidance on how much of that output Claude allocates to thinking. "It shapes behavior but doesn't guarantee a token count."

Because thinking counts toward `max_tokens`, set it high enough for both reasoning and answer. "A max_tokens sized for a response with no thinking is often too small once Claude starts thinking on hard requests."

If `stop_reason: "max_tokens"` appears (more likely at high effort and above):

| Remedy | When it fits |
|---|---|
| Raise `max_tokens` (more room for thinking plus answer) | Quality on the truncated requests matters, so they needed the reasoning |
| Lower the effort level (Claude thinks less, leaves more for response text) | The requests were over-thought |

## Pricing

Thinking incurs charges for:
1. Tokens Claude uses while thinking (billed as output tokens)
2. Thinking blocks from prior assistant turns that remain in context, per the preservation default: all turns by default on keep-all models, only the last turn elsewhere (billed as input tokens)
3. Standard text output tokens

"What you're billed for is the same regardless of the display setting; only what you see changes":

| | `display: "summarized"` | `display: "omitted"` |
|---|---|---|
| Input tokens | Tokens in your original request | Same as summarized |
| Output tokens (billed) | Full thinking tokens Claude generated internally | Same as summarized |
| Output tokens (visible) | The summarized thinking text | Zero thinking tokens (thinking field is empty) |
| Summary generation | No charge | Not applicable |

### Reading thinking token usage
Read `usage.output_tokens_details.thinking_tokens` for billed output tokens spent on internal reasoning. It reflects raw reasoning (not the summarized text) and is always ≤ `output_tokens`. Subtract it from `output_tokens` to approximate the non-reasoning output. When streaming, the breakdown appears only on the final `message_delta` event.

```json
{ "usage": { "input_tokens": 25, "output_tokens": 348, "output_tokens_details": { "thinking_tokens": 312 } } }
```

`output_tokens` remains the inclusive, authoritative billing total; `output_tokens_details` is a read-only breakdown for observability. Full pricing (base rates, cache writes, cache hits) is on the Pricing page.

## Next steps
Links to: Thinking (turn on, read output, per-model support); Thinking in tool and multi-turn workflows (preserve blocks across tool calls); Effort (control thinking and output per request).

**Covers:** "Cost control", "Pricing" and "Next steps" sections of the page
