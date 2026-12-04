> [[index|Wiki]] | [[summary|Summary]]
# Using the Messages API - Claude Platform Docs — Digest

## 1. [[wiki/01-messages-api-guide|Using the Messages API]]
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

## The argument in five moves
1. Anthropic offers two ways to build with Claude: the Messages API for direct control and Managed Agents for a ready-made harness.
2. A basic request is just a model, a token limit and a message, and the response carries content, a stop reason and token usage.
3. Because the API is stateless, you resend the whole conversation every time, which also lets you supply synthetic earlier turns.
4. You can steer behaviour mid-conversation with system-role messages that keep cached prefixes valid, and by prefilling the assistant's reply.
5. The same message format extends to images through base64, URL or Files API sources.
6. The guide closes by pointing to stop reasons, tool use, structured outputs and task budgets as the next layers.
