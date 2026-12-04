---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---
> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: Using the Messages API - Claude Platform Docs

### Q1. What are the two ways to build with Claude, and when is each the better fit?
> [!tip]- Answer
> The Messages API gives direct model prompting and suits custom agent loops and fine-grained control. Claude Managed Agents is a pre-built, configurable agent harness on managed infrastructure and suits long-running and asynchronous work. See [[wiki/01-messages-api-guide|Using the Messages API]].

### Q2. What does it mean that the Messages API is stateless, and what follows from it for multi-turn chats?
> [!tip]- Answer
> The server keeps no memory between calls, so every request must carry the full conversation history. Because you supply the history, earlier assistant turns do not have to come from Claude, so synthetic assistant messages are allowed. See [[wiki/01-messages-api-guide|Using the Messages API]].

### Q3. Which fields does a response return, and how do you spot a refusal?
> [!tip]- Answer
> A response has `id`, `type`, `role`, `content`, `model`, `stop_reason`, `stop_sequence` and `usage` (input and output token counts). A refusal has `stop_reason: "refusal"` and adds a `stop_details` object naming the policy category, on every model. See [[wiki/01-messages-api-guide|Using the Messages API]].

### Q4. How does a mid-conversation system message work, and what are its placement limits?
> [!tip]- Answer
> You add a `"role": "system"` entry after a user turn, on supported models such as Opus 5.5 and Sonnet 5.5. It cannot be the first entry in `messages`, and it has the same authority as the top-level `system` field. See [[wiki/01-messages-api-guide|Using the Messages API]].

### Q5. Why does a mid-conversation system message keep prompt caching intact?
> [!tip]- Answer
> It is appended at the end of the history, so the prefix before it is unchanged. Cached prefixes therefore stay valid. A change to the top-level `system` field sits at the start and would not have this benefit. See [[wiki/01-messages-api-guide|Using the Messages API]].

### Q6. How would you use prefill with `max_tokens: 1` to get a single multiple-choice letter, and what `stop_reason` results?
> [!tip]- Answer
> Put a partial assistant message such as "The answer is (" in the last position of `messages` and set `max_tokens` to 1. The model returns just the letter (for example "C"), and `stop_reason` is `max_tokens` because the limit was hit. See [[wiki/01-messages-api-guide|Using the Messages API]].

### Q7. Evaluation: you need to send a user's screenshot that is already uploaded to your Files API storage, and you want instructions that apply only later in the chat. What would you choose?
> [!tip]- Answer
> Use a `file` image source (a Files API reference) rather than re-encoding as `base64`, since the image is already uploaded. Use a mid-conversation system message for the later instructions, because it only becomes relevant then and keeps the cached prefix valid. Put start-of-conversation rules in the top-level `system` field. See [[wiki/01-messages-api-guide|Using the Messages API]].
