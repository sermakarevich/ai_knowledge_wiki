> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Using the Messages API

**In one sentence:** The Messages API is Anthropic's direct, stateless prompting interface, where you resend the full conversation each call and can steer output with mid-conversation system messages, prefilled replies, and image inputs.

## Key points
- Anthropic offers two build paths: the Messages API (direct model prompting, best for custom agent loops and fine-grained control) and Claude Managed Agents (a pre-built, configurable agent harness on managed infrastructure, best for long-running and asynchronous work).
- The API is stateless: every request must carry the full conversation history, and earlier turns need not have come from Claude, so synthetic assistant messages are allowed.
- A `"role": "system"` message can be placed after a user turn on Claude Fable 5.1, Mythos 5.1, Fable 5, Mythos 5, Opus 5.5, Opus 4.8, Opus 5 and Sonnet 5.5; it cannot be the first entry in `messages`, and it has the same authority as the top-level `system` field.
- Because a mid-conversation system message is appended at the end of the history, it does not invalidate any cached prefix before it.
- Responses return `id`, `type`, `role`, `content`, `model`, `stop_reason`, `stop_sequence` and `usage` (input and output token counts).
- Refusals have `stop_reason: "refusal"` and include a `stop_details` object naming the policy category, on every model.
- Prefilling the last assistant message shapes the reply; with `"max_tokens": 1` it yields a single multiple-choice letter and `stop_reason` is `max_tokens`.
- Images can be sent as `base64`, `url` or `file` sources (file = uploaded via the Files API); supported types are image/jpeg, image/png, image/gif and image/webp.

---

## Page preamble (cookie banner)
The chunk opens with a cookie-consent banner (Customize / Reject all / Accept all cookies) that carries no technical content.

## Two ways to build with Claude
| | Messages API | Claude Managed Agents |
|---|---|---|
| What it is | Direct model prompting access | Pre-built, configurable agent harness that runs in managed infrastructure |
| Best for | Custom agent loops and fine-grained control | Long-running tasks and asynchronous work |

The guide covers common Messages API patterns: basic requests, multi-turn conversations, prefill techniques and vision. Full specs are in the Messages API reference; for the managed harness see the Claude Managed Agents overview.

## Basic request and response
Request: `model="claude-opus-5-5"`, `max_tokens=1024`, `messages=[{"role": "user", "content": "Hello, Claude"}]`.

Response example:
- `id`: `msg_01XFDUDYJgAACzvnptvVoYEL`, `type`: `message`, `role`: `assistant`
- `content`: one text block, `"Hello!"`
- `stop_reason`: `end_turn`, `stop_sequence`: null
- `usage`: 12 input tokens, 6 output tokens

> Refusal responses (stop_reason: "refusal") also include a stop_details object identifying the policy category that triggered the refusal, on every model.

See "Handling stop reasons" for the field reference.

## Multiple conversational turns
> The Messages API is stateless, which means that you always send the full conversational history to the API.

Example history: user "Hello, Claude", assistant "Hello!", user "Can you describe LLMs to me?". The response (`stop_reason` `end_turn`) used 30 input tokens and 309 output tokens. Earlier turns can be synthetic assistant messages.

### System role in messages
- Supported on Claude Fable 5.1, Claude Mythos 5.1, Claude Fable 5, Claude Mythos 5, Claude Opus 5.5, Claude Opus 4.8, Claude Opus 5 and Claude Sonnet 5.5.
- Include `"role": "system"` after a user turn, subject to placement rules; it cannot be the first entry.
- Use the top-level `system` field for instructions that apply from the start; use a mid-conversation system message for instructions that only become relevant later.
- Same authority as the top-level field, but appended to the end, so cached prefixes stay valid.
- The "Mid-conversation system messages" guide covers combining this with prompt caching.

## Prefilling Claude's response
Put part of Claude's reply in the last position of `messages` to shape it. Example (`claude-sonnet-4-5`, `max_tokens=1`):
- User: "What is latin for Ant? (A) Apoidea, (B) Rhopalocera, (C) Formicidae"
- Assistant prefill: "The answer is ("
- Response text: "C"; `stop_reason`: `max_tokens`; usage 42 input, 1 output tokens.

## Vision
> Claude can read both text and images in requests.

- Source types: `base64`, `url`, `file` (file references an image uploaded through the Files API).
- Media types: image/jpeg, image/png, image/gif, image/webp.
- Content is a list mixing an `image` block and a `text` block ("What is in the above image?").
- Example (`claude-opus-5-5`): the model described a flat-design sunset illustration (sky gradient, pale sun, three birds, layered purple/maroon mountains, water with sun reflection); usage 1030 input, 350 output tokens.

## Next steps
Linked guides: Stop reasons and fallback; Tool use with Claude; Computer use tool; Browser use tool; Structured outputs (guaranteed, schema-validated JSON); Task budgets (advisory token budget across an agentic loop via `output_config.task_budget`).

**Covers:** Whole page, from the cookie banner through "Next steps".
