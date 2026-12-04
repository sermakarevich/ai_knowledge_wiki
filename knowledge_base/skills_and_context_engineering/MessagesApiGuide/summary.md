# Using the Messages API - Claude Platform Docs

**Article:** [Using the Messages API](https://docs.claude.com/en/docs/build-with-claude/working-with-messages) — Claude Platform Docs (Anthropic), date not stated on page /

## Human Readable TL;DR

The Messages API is like texting with someone who has no memory: every time you send a message, you must paste in the whole earlier conversation, because the model remembers nothing between calls. You can also slip in a note halfway through the chat ("by the way, from now on be brief"), like a manager whispering new instructions mid-meeting, and you can start Claude's answer for it, like handing someone the first words of a sentence so they finish it your way. It also accepts pictures next to text, so you can ask "what is in this photo?" in the same request. Anthropic offers a second, ready-made option (Managed Agents) for long jobs, but this API is the do-it-yourself toolkit.

## TL;DR

The Messages API is Anthropic's direct, stateless prompting interface: each request carries the full conversation (`model`, `max_tokens`, `messages`), and earlier assistant turns may be synthetic. Responses return `id`, `type`, `role`, `content`, `model`, `stop_reason`, `stop_sequence` and `usage`; refusals set `stop_reason: "refusal"` with a `stop_details` policy category. Behaviour can be steered with mid-conversation `"role": "system"` messages (on newer models, never first, same authority as the top-level `system` field, and cache-friendly because they are appended at the end), by prefilling the last assistant turn (with `max_tokens: 1` giving a single multiple-choice letter), and by image inputs (`base64`, `url` or `file` sources; JPEG, PNG, GIF, WebP).

---

## Problem & Motivation

Developers building on Claude need to know the basic mechanics of talking to the model directly: how a request is shaped, how a conversation continues, and how to control or enrich the output. The guide frames a choice between two build paths. The Messages API gives direct model prompting and fine-grained control, which suits custom agent loops. Claude Managed Agents is a pre-built, configurable agent harness running on managed infrastructure, which suits long-running and asynchronous work. This page covers the first path: basic requests, multi-turn conversations, prefill techniques and vision, leaving full specifications to the API reference.

## Main Original Ideas

1. **Stateless conversations.** The API stores nothing between calls, so the caller always sends the full history. A useful consequence is that earlier turns need not have been produced by Claude, so developers can write synthetic assistant messages, for example to seed or edit a conversation.

2. **System role inside messages.** On Claude Fable 5.1, Mythos 5.1, Fable 5, Mythos 5, Opus 5.5, Opus 4.8, Opus 5 and Sonnet 5.5, a `"role": "system"` message can follow a user turn (it cannot be the first entry). It carries the same authority as the top-level `system` field. The guidance is to use the top-level field for instructions that apply from the start and a mid-conversation message for instructions that only become relevant later. Because it is appended at the end, it does not invalidate any cached prefix before it.

3. **Prefilling the response.** Placing partial assistant text in the last position of `messages` makes Claude continue from it. With `max_tokens` of 1 and a prefill such as "The answer is (", the model returns just one letter for a multiple-choice question, and the `stop_reason` is `max_tokens`.

4. **Vision as content blocks.** Content can be a list mixing `image` and `text` blocks. Image sources are `base64`, `url`, or `file` (an image uploaded through the Files API), in image/jpeg, image/png, image/gif or image/webp.

## Key Findings

The basic example sends "Hello, Claude" to `claude-opus-5-5` with `max_tokens=1024` and gets back a one-block text reply, "Hello!", with `stop_reason: "end_turn"`, 12 input tokens and 6 output tokens. A multi-turn example about describing LLMs used 30 input and 309 output tokens. The prefill example (`claude-sonnet-4-5`) answered "C" for the Latin word for ant (Formicidae) using 42 input and 1 output token. The vision example described a flat-design sunset illustration and used 1030 input and 350 output tokens, showing images carry a noticeable token cost. Refusals are reported uniformly on every model through `stop_reason: "refusal"` plus `stop_details`. These are documentation examples, not benchmarks.

## Suggestions & Future Directions

The page points readers onward to guides on stop reasons and fallback handling, tool use with Claude, the computer use tool, the browser use tool, structured outputs (guaranteed, schema-validated JSON), and task budgets (an advisory token budget across an agentic loop set via `output_config.task_budget`). It also points to the "Mid-conversation system messages" guide for combining system messages with prompt caching, and to the Claude Managed Agents overview for teams who prefer a managed harness over building their own loop.

## Authors & Institutions

Published by Anthropic as part of the Claude Platform documentation. No individual authors or publication date are given on the page.
