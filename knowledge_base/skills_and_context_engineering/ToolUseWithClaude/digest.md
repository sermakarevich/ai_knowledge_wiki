> [[index|Wiki]] | [[summary|Summary]]

# Tool use with Claude - Claude Platform Docs — Digest

## 1. [[wiki/01-tool-use-overview|Tool Use Overview]]

**In one sentence:** Tool use lets Claude return a structured call to a function (yours, run by your app, or Anthropic's, run on Anthropic's servers), decided by the request and the tool description, and you pay normal token prices plus a fixed tool-use system prompt overhead and any server-tool usage fees.

### Key points
- Tool use (also called function calling) lets Claude call functions you define or that Anthropic provides; Claude decides when to call based on the user's request and the tool's description.
- Tools differ mainly by where code executes: client tools (user-defined, plus Anthropic-schema tools like bash and text_editor) run in your app; server tools (web_search, web_fetch, code_execution, tool_search) run on Anthropic's infrastructure.
- For client tools, Claude responds with `stop_reason: "tool_use"` and one or more `tool_use` blocks; your code runs the operation and sends back a `tool_result` block in a second request.
- With the default `tool_choice` of `{"type": "auto"}`, Claude chooses each turn whether to call a tool; system prompt wording ("Use the tools to investigate before responding." / "Always call a tool first before responding.") makes it call more, and "Use your judgment..." keeps it conservative. To force a call, set `tool_choice`.
- When required parameters are missing, Claude Opus is much more likely to ask for them; Claude Sonnet might ask but might infer a value (e.g. guessing "New York, NY" for "What's the weather?"). This is not guaranteed.
- Pricing: input tokens (including the `tools` parameter), output tokens, plus extra usage-based charges for server tools (e.g. web search per search). Client tools cost the same as any request.
- A tool-use system prompt is added automatically: 286 tokens for Opus 5.5 and Sonnet 5.5 (auto/none), 496 (auto/none) and 588 (any/tool) for Haiku 4.5. Older models range from 264 to 804 tokens.
- Tool Runner in the SDK can run tools and return results automatically, skipping the hand-written round trip.

## The argument in five moves
1. Tool use is defined as Claude returning a structured call to a function, chosen from the request and the tool's description.
2. Tools split by where code runs: client tools run in your app, server tools run on Anthropic's infrastructure.
3. For client tools, the round trip is a `tool_use` block out and a `tool_result` block back, with the Tool Runner able to automate it.
4. Claude's decision to call is steerable through system prompt wording and `tool_choice`, and model behavior on missing parameters differs (Opus asks, Sonnet may guess).
5. Cost is normal token pricing plus a fixed per-model tool-use system prompt overhead and usage fees for server tools.
