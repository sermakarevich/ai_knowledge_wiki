# Tool use with Claude - Claude Platform Docs

**Article:** [Tool use with Claude](https://docs.anthropic.com/en/docs/build-with-claude/tool-use/overview) — Anthropic, Claude Platform Docs, 2026

## Human Readable TL;DR

Tool use is like giving Claude a phone and a list of contacts: Claude cannot do everything itself, but it can say "please call this person with this question" and wait for the answer. For some contacts (your own functions) your app makes the call and reports back; for others (Anthropic's web search or code sandbox) Anthropic's own servers make the call for you. Claude decides when to reach for the phone by reading each contact's description, and you can nudge it with instructions or force it to call. You pay the usual per-word price, plus a small fixed "instruction sheet" that Anthropic adds whenever tools are on the table.

## TL;DR

Tool use (function calling) lets Claude return a structured call to a function. Client tools, meaning your own tools and Anthropic-schema tools such as bash and text editor, run in your app, while server tools such as web search, web fetch, code execution and tool search run on Anthropic's infrastructure. For client tools the API returns `stop_reason: "tool_use"` with a `tool_use` block, and your code replies with a `tool_result` block in a second request. Behavior is steered by `tool_choice` (default `auto`) and by system prompt wording. Cost is normal input and output tokens, plus an automatic tool-use system prompt (286 tokens on Opus 5.5 and Sonnet 5.5, 496 or 588 on Haiku 4.5) and usage fees for server tools.

---

## Problem & Motivation

A language model alone is limited to what it learned in training and what sits in its prompt. It cannot look up today's news, read your files, run code or change anything in the outside world. Tool use is Anthropic's answer: a standard way for the model to ask that something be done and then use the result. The overview page orients developers on what kinds of tools exist, who runs them, when Claude decides to use them, and what they cost, so a developer can choose the right approach before building.

## Main Original Ideas

1. **Execution location as the main split.** Tools are grouped by where the code runs. Client tools (your own, plus Anthropic-schema tools like Memory, Bash, Text editor, Computer use and Browser use) run in your app. For the Anthropic-schema ones, Anthropic publishes the schema and trains Claude on it. Server tools (Web search, Web fetch, Code execution, Advisor, Tool search, MCP connector) run on Anthropic's infrastructure and return results, often with citations, in the same response.

2. **The request-result round trip.** For a client tool, Claude answers with a `tool_use` block holding the tool name, input and an id. Your code runs the operation, then appends the assistant turn and a user message containing a `tool_result` block carrying the matching `tool_use_id`. A second request yields the final text. The SDK's Tool Runner can automate this loop. Server tools skip it, unless Claude mixes one with a client tool in the same group of parallel calls.

3. **Description-driven tool choice with steering.** With the default `tool_choice` of `{"type": "auto"}`, Claude calls a tool when the request matches a described capability and the answer is not already in context. It answers directly for stable knowledge, creative tasks and conversation. Prompts such as "Always call a tool first before responding" make it call more, while "Use your judgment" keeps it conservative. Setting `tool_choice` forces a call, and `disable_parallel_tool_use` limits it to one call per turn.

4. **Missing-parameter behavior depends on the model.** When a required argument is absent, Opus is much more likely to ask the user, while Sonnet may ask or may infer a value, for example guessing "New York, NY" for "What's the weather?". The docs state this is not guaranteed, especially for ambiguous prompts and weaker models.

5. **Transparent token-based pricing.** Extra tokens come from the `tools` parameter (names, descriptions, schemas), `tool_use` and `tool_result` blocks, and a system prompt the API adds automatically. Server tools add usage-based fees such as per search.

## Key Findings

The fixed tool-use system prompt overhead varies by model. Opus 5.5 and Sonnet 5.5 add 286 tokens for `auto` or `none`. Haiku 4.5 adds 496 (`auto`/`none`) and 588 (`any`/`tool`). Opus 5 adds 286 and 406, Sonnet 5 adds 354 and 474, and older models range from 264 to 804 tokens. These counts are added on top of normal input and output tokens, and with no tools, choice `none` adds nothing. The weather example shows the loop end to end: Claude called `get_weather` with `{"location": "San Francisco, CA"}` and then reported 15 degrees Celsius with partly cloudy skies. A minimal server-tool call needs only a `tools` entry such as `web_search_20260209`, and Claude returns cited results without any client-side handling. Client tools cost the same as any other request apart from the token overhead.

## Suggestions & Future Directions

The page points readers to the following: the "How tool use works" guide on the loop and when to use tools instead of prose; the tutorial on building a tool-using agent, from a single call to a production agentic loop; the tool reference listing Anthropic-provided tools and optional tool properties; and guides on handling tool calls (result formatting, error signaling), parallel tool use, Tool Runner, the MCP connector and building an MCP client. Tool search is offered for working with thousands of tools by loading them on demand, and Advisor lets a faster executor model consult a stronger model mid-generation. Per-model prices and server-tool rates are on the Models overview, web search and code execution pages.

## Authors & Institutions

Anthropic, published in the Claude Platform documentation. No individual authors are named.
