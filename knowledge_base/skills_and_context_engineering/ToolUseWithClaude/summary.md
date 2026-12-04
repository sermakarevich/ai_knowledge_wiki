# Tool use with Claude - Claude Platform Docs

**Article:** [Tool use with Claude - Claude Platform Docs](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview) — Anthropic (Claude Platform Docs), 2026

## Human Readable TL;DR

Think of Claude as a very smart colleague locked in a room with only a phone: it cannot press buttons itself, but it can tell you exactly which button to press and what to type. Tool use is that arrangement: Claude writes a neat, structured "work order", and either your program carries it out (like you running the errand) or Anthropic's own servers do (like hiring a courier who brings back the answer). You pay for the extra paperwork, meaning the tool descriptions and the work orders going back and forth. You can nudge how eagerly Claude calls tools with a plain instruction, or force it with a setting.

## TL;DR

Tool use (function calling) lets Claude return a structured call to a function, chosen from the request and the tool's description. Client tools (your own, plus Anthropic-schema tools such as `bash` and `text_editor`) run in your application and need a `tool_result` sent back. Server tools (`web_search`, `web_fetch`, `code_execution`, `tool_search`) run on Anthropic's infrastructure. Cost is the normal input and output tokens, including the `tools` parameter and the tool blocks, plus a fixed tool-use system prompt (286 tokens for Opus 5.5 and Sonnet 5.5) and usage fees for some server tools.

---

## Problem & Motivation

A language model on its own only produces text from what it learned in training. It cannot check today's weather, search the web or run code, and its knowledge stops at a cutoff date. The page presents tool use as the bridge: instead of guessing, Claude can ask for a capability that has been described to it. The practical questions the page answers are who runs the code, how the request and response flow, when Claude decides to use a tool, and what it costs.

## Main Original Ideas

1. **Split by where the code runs.** The page's organizing idea is that "tools differ primarily by where the code executes". Client tools run in your application, and you handle the call and return the result. Server tools run on Anthropic's side, so you see results directly and write no handler. One exception is noted: a server tool is not fully hands-off if Claude calls it in the same parallel group as one of your client tools.

2. **The client round trip.** A request carries `tools`. Claude replies with `stop_reason: "tool_use"` and one or more `tool_use` blocks. Your code does the work, then a second request sends a `tool_result` block with the matching `tool_use_id`, and Claude writes the final answer. The weather example ends with Claude saying it is 15 degrees Celsius and partly cloudy in San Francisco.

3. **Claude decides when to call, and you can steer it.** With the default `tool_choice` of `auto`, Claude calls a tool when the request fits a described capability and the answer is not already in context. It answers directly for stable knowledge, creative tasks and conversation. A system prompt can push it: "Use the tools to investigate before responding" raises usage, "Always call a tool first" raises it more, and "Use your judgment" keeps it conservative. Setting `tool_choice` forces a call instead of relying on wording.

4. **Three families of tools.** Your own tools, where you write the schema. Anthropic-schema client tools (memory, bash, text editor, computer use, browser use), where Anthropic publishes and trains on the schema but you still execute. Server tools (web search, web fetch, code execution, advisor, tool search, MCP connector), where Anthropic executes. The tool search tool is aimed at working with thousands of tools by loading them on demand.

5. **Tool use has a visible token price.** Extra tokens come from the `tools` parameter, from `tool_use` and `tool_result` blocks, and from an automatically added tool-use system prompt whose size depends on the model and `tool_choice`.

## Key Findings

The page is documentation, not an experiment, so its findings are stated behaviors and numbers. When required parameters are missing, Claude Opus is much more likely to notice and ask the user. Claude Sonnet might ask, especially if prompted to think first, but may also guess, for example inventing "New York, NY" and "fahrenheit" for a bare "What's the weather?". The page states this "is not guaranteed, especially for more ambiguous prompts and for less capable models".

The fixed system-prompt overhead varies a lot by model. For `auto` or `none` it is 286 tokens for Opus 5.5, Sonnet 5.5 and Opus 5, 354 for Sonnet 5, and 496 for Haiku 4.5, with the Haiku 4.5 `any` or `tool` setting costing 588. Older models range from 264 (Haiku 3.5) to 675 (Opus 4.7). If no tools are given and `tool_choice` is `none`, nothing is added. Client tools are priced like any other request, while some server tools add usage fees, such as web search charging per search.

## Suggestions & Future Directions

The page points readers onward rather than predicting the future. For handling calls, it points to the "Handle tool calls" and "Parallel tool use" pages, and to the Tool Runner, which has the SDK run your tools and send results back automatically. For the full loop, it recommends "How tool use works" and the tutorial "Build a tool-using agent", which goes from one call to a production-ready agentic loop. The Tool reference lists type strings, versions and beta headers. For external systems, it suggests the MCP connector or building an MCP client.

## Authors & Institutions

Anthropic, published as part of the Claude Platform Docs. No individual authors are named, and the page gives no publication date.
