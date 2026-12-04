# Using the Messages API - Claude Platform Docs

**Article:** [Using the Messages API - Claude Platform Docs](https://docs.anthropic.com/en/docs/build-with-claude/working-with-messages) — Anthropic Claude Platform Docs, date not stated

## Human Readable TL;DR

Talking to Claude through the Messages API is like writing letters to a pen pal with no memory: every time you write, you must enclose the whole earlier correspondence, because the other side remembers nothing between letters. You can also slip in a fresh note from the "manager" (a system message) halfway through, or start the pen pal's reply for them ("The answer is (") so they just finish the sentence. You can even enclose a photo and ask what is in it. If you would rather not run the mailroom yourself, Anthropic also sells a ready-made assistant service called Claude Managed Agents.

## TL;DR

The Messages API is Anthropic's direct, stateless prompting interface, best suited to custom agent loops and fine-grained control, in contrast to Claude Managed Agents, a pre-built harness in managed infrastructure for long-running and asynchronous work. The guide covers basic requests, multi-turn history (sent in full on every call), mid-conversation `"role": "system"` messages on eight listed models, prefilling of the final assistant turn, and image input via base64, URL or Files API references. Responses return `id`, `content`, `stop_reason` and `usage`, and refusals add a `stop_details` object naming the policy category.

---

## Problem & Motivation

Developers building on Claude need to choose how much of the machinery they want to own. The guide frames two options: the Messages API, which gives direct access to the model and leaves the agent loop, state and orchestration to the developer, and Claude Managed Agents, which provides a configurable agent harness running in managed infrastructure and suits long-running or asynchronous tasks. This page serves the first group, explaining the basic request and response shapes and the handful of patterns (multi-turn conversation, mid-conversation instructions, prefill, vision) that most custom integrations are built from.

## Main Original Ideas

1. **Statelessness as the core contract.** The API keeps no conversation memory, so the client sends the full history on every request. Earlier turns can even be synthetic assistant messages that Claude never wrote, which lets developers edit, trim or fabricate history. In the example, the second request carries three turns and uses 30 input tokens, and the response produces 309 output tokens.

2. **Mid-conversation system messages.** On Claude Fable 5.1, Mythos 5.1, Fable 5, Mythos 5, Opus 5.5, Opus 4.8, Opus 5 and Sonnet 5.5, a `"role": "system"` message may follow a user turn to add instructions that only become relevant later. It carries the same authority as the top-level `system` field but cannot be the first entry in `messages`; the top-level field remains the place for instructions that apply from the start. Because the message is appended at the end, it does not invalidate the cached prefix before it, which makes it cache-friendly.

3. **Prefilling the response.** Placing a partial assistant message in the last position makes Claude continue from it. With `max_tokens: 1` and the prefill "The answer is (", a multiple-choice question about the Latin word for ant returns just "C" with `stop_reason: "max_tokens"`, using 42 input and 1 output tokens. This is a cheap way to force a constrained, single-token answer.

4. **Multimodal input through typed sources.** Images are supplied as `base64` (with `media_type` and `data`), `url`, or `file` (a Files API upload), in image/jpeg, image/png, image/gif or image/webp. The example sunset illustration used 1030 input and 350 output tokens, showing that images are a notable token cost.

5. **Structured response metadata.** Every response carries `id`, `type`, `role`, `content`, `stop_reason`, `stop_sequence` and `usage`. The basic example used 12 input and 6 output tokens and ended with `end_turn`. Refusals use `stop_reason: "refusal"` plus a `stop_details` object naming the policy category, on every model.

## Key Findings

The guide is a reference rather than a research piece, so its findings are concrete behaviours. A minimal request needs only a model (the example uses `claude-opus-5-5`), `max_tokens` and a `messages` list. Statelessness means cost and context grow with history length, since all prior turns are resent each time. The system role in messages is limited to eight named models and to positions after a user turn. Prefill with `max_tokens: 1` yields a single-letter answer and a `max_tokens` stop reason, which is expected rather than an error. Image requests can be given by embedding data or pointing to a URL or uploaded file. The page's "Cookie settings" heading is only site-banner boilerplate and not content.

## Suggestions & Future Directions

The guide points readers to related capabilities: stop reasons and fallback handling, tool use for calling external services and APIs, the computer use tool for controlling desktop environments, the browser use tool for navigating webpages in a browser the developer runs, structured outputs for guaranteed schema-validated JSON, and task budgets, an advisory token budget across an agentic loop set through `output_config.task_budget`. For long-running or asynchronous work, Claude Managed Agents is the suggested alternative to hand-built loops.

## Authors & Institutions

No individual authors are named. The article is official documentation published by Anthropic on its Claude Platform Docs site, and no publication date is given.
