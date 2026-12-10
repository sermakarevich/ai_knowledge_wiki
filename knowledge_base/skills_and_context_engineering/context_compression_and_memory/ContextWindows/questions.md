---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---
> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: Context windows - Claude Platform Docs

### Q1. What does the context window include, and why is a bigger window not automatically better?
> [!tip]- Answer
> It covers everything the model can reference, including the system prompt, all messages, tool definitions, and the model's own output. As tokens grow, accuracy and recall degrade, which is called context rot. So what you put in matters as much as how much room there is. See [[wiki/01-context-windows|Context Windows]].

### Q2. Which items count toward the window besides the visible chat messages?
> [!tip]- Answer
> Tool definitions, tool results, images and documents, and thinking tokens all count. With prompt caching, `input_tokens`, `cache_read_input_tokens` and `cache_creation_input_tokens` all count too. Caching changes what you pay, not whether the tokens occupy the window. See [[wiki/01-context-windows|Context Windows]].

### Q3. How large are the windows for newer Claude models versus models like Sonnet 4.5, and what is the output limit?
> [!tip]- Answer
> Newer models (Fable, Mythos, Opus 4.6+, Sonnet 4.6+ and so on) have a 1M-token window by default, with no beta header and standard pricing, and up to 128k output tokens. Others, such as Sonnet 4.5, have 200k. Image or PDF page limits also differ: 600 versus 100. See [[wiki/01-context-windows|Context Windows]].

### Q4. How do thinking blocks behave across turns, and what must you do when returning tool results?
> [!tip]- Answer
> Thinking tokens are part of `max_tokens` and are billed as output. Newer models keep earlier thinking blocks by default, while older Opus/Sonnet and Haiku strip them. When posting a tool result, you must return the whole unmodified thinking block with its signature, or the API returns an error. See [[wiki/01-context-windows|Context Windows]].

### Q5. What is context awareness, which models have it, and what do the others use?
> [!tip]- Answer
> The API injects a token budget tag in the system prompt and a remaining-capacity warning after each tool call. This works for Sonnet 5, Sonnet 4.6, Sonnet 4.5 and Haiku 4.5, automatically. Opus 4.7+, Sonnet 5.5, Fable and Mythos get no tags and can use task budgets (beta). See [[wiki/01-context-windows|Context Windows]].

### Q6. What happens when a request is too large for the window?
> [!tip]- Answer
> If input alone exceeds the window, every model returns a 400 `invalid_request_error` ("prompt is too long"). On Claude 4.5 and newer, input plus `max_tokens` over the window is accepted and generation stops with `stop_reason: "model_context_window_exceeded"`. Earlier models need a beta header to opt in. See [[wiki/01-context-windows|Context Windows]].

### Q7. Evaluation: You run a long agentic workflow on a 1M-window model that keeps filling up with old tool results. Would you just rely on the big window? What would you do instead?
> [!tip]- Answer
> No, because context rot means quality drops as tokens grow, even with room left. Recommended: use server-side compaction as the primary strategy, add context editing (tool result clearing, thinking block clearing), and count tokens before sending. This keeps the context curated rather than merely large. See [[wiki/01-context-windows|Context Windows]].

