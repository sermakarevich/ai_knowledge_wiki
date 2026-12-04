---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---
> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Retrieval Practice: Using the Messages API - Claude Platform Docs

### Q1. What are the two ways to build with Claude described in the guide, and when is each the better fit?
> [!tip]- Answer
> The Messages API gives direct model prompting and suits custom agent loops and fine-grained control. Claude Managed Agents is a pre-built, configurable agent harness in managed infrastructure and suits long-running and asynchronous work. See [[wiki/01-messages-api-guide|Using the Messages API]].

### Q2. What does it mean that the Messages API is stateless, and what must you do on each request?
> [!tip]- Answer
> The server keeps no memory of earlier turns, so you send the full conversation history with every request. This also means earlier assistant turns can be synthetic, written by you rather than produced by Claude. See [[wiki/01-messages-api-guide|Using the Messages API]].

### Q3. Which fields does a response carry, and what extra information appears when Claude refuses?
> [!tip]- Answer
> A response carries `id`, `content`, `stop_reason` and `usage` (input and output tokens). When `stop_reason` is `"refusal"`, a `stop_details` object names the policy category, on every model. See [[wiki/01-messages-api-guide|Using the Messages API]].

### Q4. Where can a `"role": "system"` message go inside `messages`, and where can it not go?
> [!tip]- Answer
> It can follow a user turn to add instructions mid-conversation, on supported models such as Opus 5.5 and Sonnet 5.5. It cannot be the first entry in `messages`; use the top-level `system` field for instructions that apply from the start. See [[wiki/01-messages-api-guide|Using the Messages API]].

### Q5. Why might you prefer a mid-conversation system message over changing the top-level `system` field?
> [!tip]- Answer
> It has the same authority as the top-level `system` field, but it is appended at the end. That means it does not invalidate the cached prefix before it, so you keep the caching benefit. See [[wiki/01-messages-api-guide|Using the Messages API]].

### Q6. How does prefilling work, and what happens in the guide's multiple-choice example with `max_tokens: 1`?
> [!tip]- Answer
> You put a partial assistant message in the last position of `messages`, here "The answer is (". Claude continues from it, and with `max_tokens: 1` it returns just "C" with `stop_reason: "max_tokens"`. See [[wiki/01-messages-api-guide|Using the Messages API]].

### Q7. What ways can you supply an image, and which image types are supported?
> [!tip]- Answer
> The `source` can be `base64` (with `media_type` and `data`), `url`, or `file` (a Files API upload). Supported types are image/jpeg, image/png, image/gif and image/webp. See [[wiki/01-messages-api-guide|Using the Messages API]].

### Q8. (Evaluation) You need a classifier that answers with exactly one letter, and a system prompt that changes late in a long, cached conversation. Which Messages API techniques would you pick, and what trade-offs apply?
> [!tip]- Answer
> Use prefilling with a small `max_tokens` (such as 1) to force a single-letter answer, remembering that output stops with `stop_reason: "max_tokens"`. Use a mid-conversation system message for the late instruction so the cached prefix stays valid, but check that your model supports it. Since the API is stateless, resend the full history each time. See [[wiki/01-messages-api-guide|Using the Messages API]].
