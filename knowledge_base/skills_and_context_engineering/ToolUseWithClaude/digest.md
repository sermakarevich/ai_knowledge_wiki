> [[index|Wiki]] | [[summary|Summary]]

# Tool use with Claude - Claude Platform Docs — Digest

## 1. [[wiki/01-tool-use-overview|Tool use with Claude: overview]]

**In one sentence:** Tool use lets Claude return a structured call to a function (defined by you or by Anthropic) based on the request and the tool's description, where client tools run in your application and server tools run on Anthropic's infrastructure, and you pay for the extra tokens (tool definitions, tool_use/tool_result blocks, and a fixed tool-use system prompt) plus any server-tool usage fees.

## Key points
- Tool use (function calling) means Claude decides when to call a tool from the user's request and the tool's description, then returns a structured call that either your application executes (client tools) or Anthropic executes (server tools).
- Tools differ mainly by where code runs: client tools (user-defined, plus Anthropic-schema tools like `bash` and `text_editor`) run in your app and need a `tool_result` back; server tools (`web_search`, `web_fetch`, `code_execution`, `tool_search`) run on Anthropic's side.
- The client round trip is: send request with `tools` → Claude replies with `stop_reason: "tool_use"` and `tool_use` block(s) → your code runs the operation → a second request sends a `tool_result` block (with the matching `tool_use_id`) → Claude answers.
- With the default `tool_choice` of `{"type": "auto"}`, Claude decides each turn whether to call a tool; it calls when the request maps to a described capability and the answer isn't in context, and answers directly for stable knowledge, creative tasks, and conversation.
- Tool-calling behavior is steerable by system prompt ("Use the tools to investigate before responding." → more; "Always call a tool first before responding." → even more; "Use your judgment..." → conservative), and `tool_choice` forces a call.
- When required parameters are missing, Claude Opus is much more likely to ask for them; Claude Sonnet might ask but may infer a value (e.g. guessing `"New York, NY"` and `"fahrenheit"`), and this is not guaranteed for ambiguous prompts or less capable models.
- Pricing = input tokens (including the `tools` parameter) + output tokens + extra usage fees for server tools (e.g. web search per search); client tools cost the same as any request.
- The tool-use system prompt adds a fixed token count per model: 286 for Claude Opus 5.5 and Sonnet 5.5 (auto/none), 496 (auto/none) and 588 (any/tool) for Haiku 4.5; none is added if no tools are provided and `tool_choice` is `none`.

## The argument in five moves

1. Claude can't act on the world directly, so tool use lets it return a structured call to a function, chosen from the request and the tool's description.
2. Tools split by where the code runs: client tools run in your app, server tools run on Anthropic's infrastructure.
3. A client call is a round trip: request with `tools`, a `stop_reason: "tool_use"` reply, your code runs the operation, then a `tool_result` goes back and Claude answers.
4. Whether Claude calls a tool is steerable: `tool_choice` defaults to auto, system-prompt wording pushes it up or down, and `tool_choice` can force a call.
5. Missing parameters are handled unevenly: Opus is more likely to ask, Sonnet may infer a value, and neither is guaranteed.
6. Tools cost extra: definitions and tool blocks add input tokens, a fixed tool-use system prompt is added per model, and server tools can add usage fees.
