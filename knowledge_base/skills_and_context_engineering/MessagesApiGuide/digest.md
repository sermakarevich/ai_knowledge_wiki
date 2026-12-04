> [[index|Wiki]] | [[summary|Summary]]
# Using the Messages API - Claude Platform Docs — Digest

## 1. [[wiki/01-messages-api-guide|Using the Messages API]]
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

## The argument in five moves
1. Anthropic offers two routes to build with Claude: the Messages API for direct control and custom agent loops, or Managed Agents for a pre-built harness.
2. The Messages API is the simple route: one request with a model, `max_tokens` and `messages` returns a response with `content`, `stop_reason` and `usage`.
3. Because the API is stateless, you resend the full history every turn, which lets you also supply synthetic assistant turns.
4. You can steer the model mid-conversation, either with a later system message that keeps the cached prefix intact or with a prefilled assistant turn that constrains the answer.
5. Input is not limited to text: images arrive as base64, URL or file sources.
6. The guide closes by pointing to next steps: stop reasons, tool use, computer and browser use, structured outputs and task budgets.
