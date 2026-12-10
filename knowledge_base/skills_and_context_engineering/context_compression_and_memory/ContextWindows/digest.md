> [[index|Wiki]] | [[summary|Summary]]

# Context windows - Claude Platform Docs — Digest

## 1. [[wiki/01-context-windows|Context Windows]]

**In one sentence:** The context window is the model's working memory, covering everything in the request plus the output (system prompt, messages, tool definitions, thinking), up to 1M tokens on newer Claude models. More context is not automatically better because of context rot, so long conversations should be managed with server-side compaction, context editing, and token counting.

### Key points
- The context window is all the text a model can reference when generating a response, including the response itself; it is a "working memory", distinct from the training corpus.
- Accuracy and recall degrade as token count grows (context rot), so curating what is in context matters as much as how much space is available.
- Everything counts: the system prompt, every message (tool results, images, documents), tool definitions, and the output including extended thinking. With prompt caching, `input_tokens`, `cache_read_input_tokens` and `cache_creation_input_tokens` all count toward the window.
- Claude Fable 5.1, Mythos 5.1, Fable 5, Mythos 5, Opus 5.5, Opus 5, Opus 4.8/4.7/4.6, Sonnet 5.5, Sonnet 5, Sonnet 4.6 and Mythos Preview have a 1M-token window (default, no beta header, standard pricing) and up to 128k output tokens; other models such as Sonnet 4.5 have 200k.
- Thinking tokens are a subset of `max_tokens`, billed as output tokens. Newer models (Opus 4.5+, Sonnet 4.6+, Fable, Mythos) keep previous thinking blocks by default; earlier Opus/Sonnet and all Haiku strip them automatically.
- When posting tool results with thinking, you must return the entire unmodified thinking block including its signature; modifying it makes the API return an error.
- Sonnet 5, Sonnet 4.6, Sonnet 4.5 and Haiku 4.5 have context awareness: the API injects a token budget and remaining-capacity updates. Opus 4.7+, Sonnet 5.5, Fable and Mythos models do not get these tags and can use task budgets (beta).
- Overflow: input alone over the window gives a 400 `invalid_request_error` ("prompt is too long"). On Claude 4.5 and newer, input plus `max_tokens` over the window is accepted and generation stops with `stop_reason: "model_context_window_exceeded"`.

## The argument in five moves

1. The context window is the model's working memory: everything in the request plus its own output counts against it.
2. Windows are big (1M tokens on newer models, 200k on others), but accuracy and recall degrade as tokens grow, so size is not the same as quality.
3. Hidden consumers fill the window too: tool definitions, tool results, cached prefixes, and thinking blocks, which must be passed back unmodified with their signature.
4. Some models see their own token budget through injected tags, while newer ones rely on task budgets, and overflow is handled by a 400 error or a clean stop reason.
5. The answer to long conversations is active management: server-side compaction, context editing, and token counting before sending.
