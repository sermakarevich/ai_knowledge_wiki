> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Using the Messages API

**In one sentence:** The Messages API is Anthropic's direct, stateless prompting interface for building custom agent loops, and this guide shows its core patterns: basic requests, multi-turn history, mid-conversation system messages, prefilling, and image input.

## Key points
- Anthropic offers two ways to build with Claude: the Messages API (direct model prompting, best for custom agent loops and fine-grained control) and Claude Managed Agents (a pre-built, configurable agent harness in managed infrastructure, best for long-running and asynchronous work).
- The Messages API is stateless: you send the full conversation history on every request, and earlier turns may be synthetic assistant messages that did not come from Claude.
- On Claude Fable 5.1, Mythos 5.1, Fable 5, Mythos 5, Opus 5.5, Opus 4.8, Opus 5 and Sonnet 5.5, a `"role": "system"` message can follow a user turn to add instructions mid-conversation. It cannot be the first entry in `messages`.
- A mid-conversation system message has the same authority as the top-level `system` field, but because it is appended at the end it does not invalidate the cached prefix before it.
- Prefilling means placing a partial assistant message in the last position of `messages`; with `"max_tokens": 1` it yields a single multiple-choice letter (the example returns "C" with `stop_reason: "max_tokens"`).
- Images can be supplied as `base64`, `url`, or `file` sources (the latter references a Files API upload). Supported types: image/jpeg, image/png, image/gif, image/webp.
- Responses carry `id`, `content`, `stop_reason` and `usage` (input/output tokens). Refusals (`stop_reason: "refusal"`) include a `stop_details` object naming the policy category, on every model.
- The page's "Cookie settings" heading is only site-banner boilerplate, not article content.

---

## Two ways to build with Claude
| | Messages API | Claude Managed Agents |
|---|---|---|
| What it is | Direct model prompting access | Pre-built, configurable agent harness that runs in managed infrastructure |
| Best for | Custom agent loops and fine-grained control | Long-running tasks and asynchronous work |

The guide covers basic requests, multi-turn conversations, prefill techniques and vision.

## Basic request and response
Request: `model="claude-opus-5-5"`, `max_tokens=1024`, `messages=[{"role": "user", "content": "Hello, Claude"}]`.

Response: `id` "msg_01XFDUDYJgAACzvnptvVoYEL", `type` "message", `role` "assistant", text "Hello!", `stop_reason` "end_turn", `stop_sequence` null, `usage` input_tokens 12, output_tokens 6.

Refusal responses (`stop_reason: "refusal"`) also include a `stop_details` object identifying the policy category, on every model.

## Multiple conversational turns
> "The Messages API is stateless, which means that you always send the full conversational history to the API."

Example history: user "Hello, Claude", assistant "Hello!", user "Can you describe LLMs to me?". Response usage: input_tokens 30, output_tokens 309, `stop_reason` "end_turn".

### System role in messages
- Supported on the eight models listed above, placed after a user turn (subject to placement rules).
- Cannot be the first entry; use the top-level `system` field for instructions that apply from the start.
- Use a mid-conversation system message for instructions that only become relevant later.

## Prefilling Claude's response
Put part of the response in the last `messages` position. Example (model `claude-sonnet-4-5`, `max_tokens: 1`): user asks "What is latin for Ant? (A) Apoidea, (B) Rhopalocera, (C) Formicidae", assistant prefill "The answer is (". Output text: "C", `stop_reason` "max_tokens", usage 42 input / 1 output tokens.

## Vision
Two shown options, both with a text question "What is in the above image?":
1. Base64: `source` type `base64`, with `media_type` and `data`.
2. URL: `source` type `url`.

The example response describes a flat-design sunset illustration (sky, sun, three birds, layered mountains, water). Usage: 1030 input tokens, 350 output tokens.

## Next steps
- Stop reasons and fallback: handle each `stop_reason` value.
- Tool use with Claude: call external services and APIs.
- Computer use tool: control desktop environments.
- Browser use tool: navigate and interact with webpages in a browser you run.
- Structured outputs: guaranteed, schema-validated JSON.
- Task budgets: advisory token budget across an agentic loop via `output_config.task_budget`.

**Covers:** Whole article, from the cookie banner through "Next steps".
