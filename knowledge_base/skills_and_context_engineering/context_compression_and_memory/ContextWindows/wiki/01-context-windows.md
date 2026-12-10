> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Context Windows

**In one sentence:** The context window is the model's working memory, covering everything in the request plus the output (system prompt, messages, tool definitions, thinking), up to 1M tokens on newer Claude models. More context is not automatically better because of context rot, so long conversations should be managed with server-side compaction, context editing, and token counting.

## Key points
- The context window is all the text a model can reference when generating a response, including the response itself; it is a "working memory", distinct from the training corpus.
- Accuracy and recall degrade as token count grows (context rot), so curating what is in context matters as much as how much space is available.
- Everything counts: the system prompt, every message (tool results, images, documents), tool definitions, and the output including extended thinking. With prompt caching, `input_tokens`, `cache_read_input_tokens` and `cache_creation_input_tokens` all count toward the window.
- Claude Fable 5.1, Mythos 5.1, Fable 5, Mythos 5, Opus 5.5, Opus 5, Opus 4.8/4.7/4.6, Sonnet 5.5, Sonnet 5, Sonnet 4.6 and Mythos Preview have a 1M-token window (default, no beta header, standard pricing) and up to 128k output tokens; other models such as Sonnet 4.5 have 200k.
- Thinking tokens are a subset of `max_tokens`, billed as output tokens. Newer models (Opus 4.5+, Sonnet 4.6+, Fable, Mythos) keep previous thinking blocks by default; earlier Opus/Sonnet and all Haiku strip them automatically.
- When posting tool results with thinking, you must return the entire unmodified thinking block including its signature; modifying it makes the API return an error.
- Sonnet 5, Sonnet 4.6, Sonnet 4.5 and Haiku 4.5 have context awareness: the API injects a token budget and remaining-capacity updates. Opus 4.7+, Sonnet 5.5, Fable and Mythos models do not get these tags and can use task budgets (beta).
- Overflow: input alone over the window gives a 400 `invalid_request_error` ("prompt is too long"). On Claude 4.5 and newer, input plus `max_tokens` over the window is accepted and generation stops with `stop_reason: "model_context_window_exceeded"`.

---

## Intro
"As conversations grow, you'll eventually approach context window limits. For long-running conversations and agentic workflows, server-side compaction is the primary strategy for context management." (The page begins with a cookie-settings banner, which carries no content.)

## How the context window works
- The "context window" refers to all the text a language model can reference when generating a response, including the response itself.
- Larger windows allow more complex and lengthy prompts, but "As token count grows, accuracy and recall degrade, a phenomenon known as context rot."
- Chat interfaces such as claude.ai can also manage the window on a rolling "first in, first out" basis.
- Progressive accumulation: each user message and assistant response accumulates, and previous turns are preserved completely.
- Each turn: input phase (all history plus current user message), then output phase (a text response that becomes part of the next turn's input).
- Every response reports consumption in its `usage` field. Use the token counting API to estimate a request before sending.

## Context window sizes by model
| Group | Context window | Notes |
|---|---|---|
| Fable 5.1, Mythos 5.1, Fable 5, Mythos 5, Opus 5.5, Opus 5, Opus 4.8, Opus 4.7, Opus 4.6, Sonnet 5.5, Sonnet 5, Sonnet 4.6, Mythos Preview | 1M tokens | up to 128k output tokens (`max_tokens`) |
| Other models, incl. Sonnet 4.5 | 200k tokens | |

- 1M is the default: no beta header; long-context requests are billed at standard pricing.
- A request can include up to 600 images or PDF pages (100 for 200k models). Request size limits may be hit before the token limit.

## The context window with thinking
- All input and output tokens, including thinking tokens, count toward the limit.
- Thinking tokens: subset of `max_tokens`, billed as output, count toward rate limits. With adaptive thinking the allocation varies per request.
- Keep vs strip previous thinking blocks: see the key points. Override with thinking block clearing.
- Stripping is automatic: you do not need to strip blocks yourself if you pass them back.
- Billing: thinking tokens are billed as output once, when generated. On models that keep them, the kept blocks are later billed as input.

## The context window with thinking and tool use
| Turn | Input | Output |
|---|---|---|
| 1. First turn | Tools configuration and user message | Thinking + text response + tool use request |
| 2. Tool result | Every block from turn 1 and the `tool_result`; the thinking block must be returned (the only case where thinking blocks must be returned) | Text only (no new thinking until the next user message, unless interleaved thinking is enabled) |
| 3. New user turn | All prior inputs and outputs; the thinking block from the finished tool cycle is dropped (strip models) or stays unless cleared (keep models) | A new thinking block, then continues |

- On strip models, previous thinking tokens no longer count at turn 3; all other previous blocks and the current turn's thinking block still do.
- Include the entire unmodified thinking block with its signature; the API uses cryptographic signatures to verify authenticity.
- To cut tool-definition context, see Manage tool context or defer definitions with the tool search tool.

## Context awareness
- Models: Sonnet 5, Sonnet 4.6, Sonnet 4.5, Haiku 4.5. They track their remaining "token budget". Automatic: nothing to enable, and you never send the tags; the API injects them.
- System prompt gets the total: `<budget:token_budget>200000</budget:token_budget>`.
- After each tool call: `<system_warning>Token usage: 35000/200000; 165000 remaining</system_warning>`.
- Budget equals the request's window: 1M for Sonnet 5 and 4.6; 200k for Sonnet 4.5 and Haiku 4.5. Image tokens are included.
- Opus 4.7 and later Opus, Sonnet 5.5, Fable 5.1, Mythos 5.1, Fable 5, Mythos 5 get no tags; use task budgets (beta).

## Manage context with compaction
- Server-side compaction automatically summarizes earlier parts of the conversation so it can continue past the limit. Beta for Claude 4.6 and later and Mythos Preview.
- Context editing offers: tool result clearing (clear old tool results in agentic workflows) and thinking block clearing.
- "Cached prompt prefixes still occupy the context window: prompt caching changes what you pay for those tokens, not whether they count."

## Context window overflow behavior
- Input alone exceeds the window: 400 `invalid_request_error` ("prompt is too long"), on every model.
- Claude 4.5 and newer: input + `max_tokens` over the window is accepted; generation stops with `stop_reason: "model_context_window_exceeded"`.
- Earlier models return a validation error; opt in to the new behavior with beta header `model-context-window-exceeded-2025-08-26`.
- Use the token counting API to estimate usage beforehand.

## Next steps
Links: Compaction (server-side compaction for long conversations), Context editing, Model comparison table (window sizes and pricing), Thinking (enhanced reasoning, control of returned thinking content).

**Covers:** Whole page: cookie banner, intro, how the window works, sizes by model, thinking, thinking with tool use, context awareness, compaction, overflow behavior, next steps.
