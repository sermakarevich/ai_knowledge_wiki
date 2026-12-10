# Context windows - Claude Platform Docs

**Article:** [Context windows - Claude Platform Docs](https://platform.claude.com/docs/en/build-with-claude/context-windows) — Anthropic, Claude Platform Docs, 2026

## Human Readable TL;DR

A context window is like a desk: everything the model can look at while answering has to fit on it, including your question, the earlier conversation, the tool manuals, and the answer it is writing. Newer Claude models have a very big desk (1 million tokens), but a messy, overloaded desk makes the model worse at finding things, so you still have to tidy up. Compaction works like a secretary who replaces old meeting notes with a short summary, and context editing is like throwing away papers you no longer need. If you try to pile on more than the desk can hold, the API either refuses (input too big) or simply stops writing when the desk is full.

## TL;DR

The context window is the model's working memory: all text it can reference when generating, including the response. It covers the system prompt, every message (tool results, images, documents), tool definitions, and output including extended thinking. Newer Claude models (Fable 5.1, Mythos 5.1, Opus 5.5, Sonnet 5.5, Sonnet 4.6 and others) have a 1M-token window by default with up to 128k output tokens, at standard pricing and with no beta header. Other models such as Sonnet 4.5 have 200k. Accuracy and recall degrade as tokens grow ("context rot"), so server-side compaction, context editing and token counting are the main tools for managing long conversations.

---

## Problem & Motivation

Language models only "know" what is in their current context, and that context grows with every turn: each user message and assistant reply is kept in full, and the whole history is re-sent as input next time. Long conversations and agentic workflows therefore eventually approach the limit. The page stresses that a bigger window does not solve this by itself: as token count rises, accuracy and recall fall, a phenomenon called context rot. The practical problem is deciding what stays in the window, what is summarized or removed, and how to predict usage so requests do not fail.

## Main Original Ideas

1. **Context window as working memory.** The window is everything the model can see, including its own output, and is distinct from the training corpus. Because the response is part of the window, input and output compete for the same budget. Every turn has an input phase (history plus new message) and an output phase whose text feeds the next turn.

2. **Context rot and curation.** Size is not the only issue; quality of what is inside matters just as much. Chat apps like claude.ai may roll the window first-in, first-out, but API users are expected to curate deliberately.

3. **Everything counts.** System prompt, tool definitions, tool results, images, documents and thinking all consume tokens. With prompt caching, `input_tokens`, `cache_read_input_tokens` and `cache_creation_input_tokens` all count; caching changes the price, not whether tokens occupy the window.

4. **Thinking-token rules.** Thinking tokens are part of `max_tokens`, billed as output (once, when generated) and count toward rate limits. Newer models (Opus 4.5+, Sonnet 4.6+, Fable, Mythos) keep earlier thinking blocks by default, which are then billed as input. Earlier Opus/Sonnet and Haiku strip them automatically. During a tool-use cycle the thinking block must be passed back entire and unmodified, with its cryptographic signature, or the API errors.

5. **Context awareness.** Sonnet 5, Sonnet 4.6, Sonnet 4.5 and Haiku 4.5 are told their token budget by the API: a budget tag in the system prompt and a running usage warning after tool calls. Users do not send these tags. Opus 4.7+, Sonnet 5.5, Fable and Mythos models do not get them and can use task budgets (beta).

6. **Active management tools.** Server-side compaction summarizes earlier turns so a conversation can continue past the limit (beta for Claude 4.6 and later). Context editing clears old tool results and thinking blocks. The token counting API estimates a request before sending.

## Key Findings

The window sizes split into two groups: 1M tokens (with up to 128k output) for the newest models, and 200k for others like Sonnet 4.5. A request may carry up to 600 images or PDF pages (100 on 200k models), and request size limits can bite before the token limit does. Overflow behaves in two ways. If input alone exceeds the window, every model returns a 400 `invalid_request_error` ("prompt is too long"). On Claude 4.5 and newer, input plus `max_tokens` over the window is accepted and generation simply stops with `stop_reason: "model_context_window_exceeded"`; earlier models return a validation error unless you opt in with the beta header `model-context-window-exceeded-2025-08-26`. Every response reports consumption in its `usage` field. In tool use with thinking, the thinking block must be returned only during the tool-result turn; on a new user turn, strip-models drop it and keep-models retain it unless cleared.

## Suggestions & Future Directions

The page names server-side compaction as the primary strategy for long-running conversations and agent workflows. It also recommends context editing (tool result and thinking block clearing), the tool search tool or tool-context management to shrink tool definitions, token counting before sending, and task budgets on models without context awareness. Compaction and context awareness are still labeled beta or model-specific, so behavior may change. Linked next reading: compaction, context editing, the model comparison table, and extended thinking.

## Authors & Institutions

Published by Anthropic as part of the Claude Platform documentation (Build with Claude section). No individual authors are named.
