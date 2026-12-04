# Introducing advanced tool use on the Claude Developer Platform \ Anthropic

**Article:** [Introducing advanced tool use on the Claude Developer Platform](https://www.anthropic.com/engineering/advanced-tool-use) — Anthropic Engineering, 2025-11-24

## Human Readable TL;DR

Imagine a handyman who has to carry every tool in the shop to every job: the truck is so full he can barely find the hammer. Anthropic's new beta features let Claude leave most tools in the shop and fetch only what it needs (Tool Search). Instead of phoning the shop after every single step, Claude writes a short to-do script, lets a helper run it, and only reads the final result (Programmatic Tool Calling). And each tool now ships with a few sample jobs, like a recipe card, so Claude uses it correctly the first time (Tool Use Examples).

## TL;DR

Anthropic released three beta features on the Claude Developer Platform for agents that work with many tools. The Tool Search Tool defers tool definitions (`defer_loading: true`) and loads only 3-5 relevant ones on demand, cutting tool overhead from about 77K to about 8.7K tokens (85%) and lifting MCP accuracy (Opus 4: 49% to 74%; Opus 4.5: 79.5% to 88.1%). Programmatic Tool Calling lets Claude write Python that calls tools inside a code-execution sandbox so only the final output reaches its context, saving 37% of tokens (43,588 to 27,297) and removing many inference passes. Tool Use Examples (`input_examples`) raised complex-parameter accuracy from 72% to 90% in internal tests. All are enabled with the beta header `advanced-tool-use-2025-11-20`.

---

## Problem & Motivation

Agents are increasingly expected to work across hundreds or thousands of tools, such as an IDE assistant covering git, files, testing and deployment, or an operations coordinator spanning Slack, GitHub, Jira, Google Drive and many MCP servers. Three things break at that scale. First, tool definitions and results eat context before any work starts: a five-server MCP setup (GitHub, Slack, Sentry, Grafana, Splunk) is 58 tools and about 55K tokens, adding Jira pushes it past 100K, and Anthropic has seen 134K tokens of definitions. Cost is not the only issue, since models also pick the wrong tool or pass wrong parameters, especially among similar names such as notification-send-user versus notification-send-channel.

Second, natural-language tool calling needs a full inference pass per call, and intermediate results pile up in context. Analyzing a 10MB log file or pulling customer records across tables floods the window with data that only needs to be aggregated, and having the model "eyeball" results is slow and error-prone. Third, JSON Schema says what is structurally valid but cannot express usage conventions: date formats, ID styles, when to fill optional nested objects, or how parameters relate to each other. The result is malformed or inconsistent calls.

## Main Original Ideas

1. **Tool Search Tool (discover on demand).** Tools are marked `defer_loading: true` and stay out of context. Claude sees only the search tool (about 500 tokens) plus any critical tools left loaded, searches by regex, BM25 or a custom method such as embeddings, and matches expand into full definitions. Whole MCP servers can be deferred while specific tools stay loaded. Because deferred tools are not in the initial prompt, prompt caching of the system prompt and core tools is preserved.

2. **Programmatic Tool Calling (call tools from code).** Tools opt in with `allowed_callers: ["code_execution_20250825"]` and the API exposes them as Python functions. Claude emits a code block that loops, branches, filters and runs calls in parallel (for example with `asyncio.gather`). Each tool request carries a `caller` field, results are handled by the sandbox rather than the model, and only stdout returns to Claude. The model chooses between code and plain inference as the task demands.

3. **Tool Use Examples (learn usage from samples).** Concrete `input_examples` placed in the tool definition show format conventions (YYYY-MM-DD dates, USR-XXXXX IDs, kebab-case labels), nested structure patterns, and which optional parameters go together, using minimal, partial and full examples.

4. **Complementary layering.** The three features target different bottlenecks and stack: search finds the right tools, programmatic calling executes efficiently, and examples ensure correct invocation.

## Key Findings

On MCP evaluations with large tool libraries, the Tool Search Tool improved accuracy from 49% to 74% for Opus 4 and from 79.5% to 88.1% for Opus 4.5. In the traditional setup roughly 77K tokens are spent before work starts; with search it is about 8.7K, preserving 95% of the context window (191,300 tokens remaining versus 122,800).

In the travel-budget example (who exceeded their Q3 budget), 2,000+ expense line items stay in the sandbox and Claude sees only the two or three people over budget: about 200KB of raw data reduced to 1KB. Across complex research tasks, average tokens fell 37% (43,588 to 27,297). Orchestrating 20+ calls in one block eliminates 19+ inference passes. Accuracy also improved: internal knowledge retrieval from 25.6% to 28.5%, and GIA benchmarks from 46.5% to 51.2%. Tool Use Examples raised complex parameter handling from 72% to 90% in Anthropic's internal testing. These figures are the vendor's own measurements.

Guidance on when to use each: Tool Search pays off with more than 10K tokens of definitions, 10+ tools, selection-accuracy problems or multi-server MCP, but is less useful for small libraries since it adds a search step. Programmatic calling suits large datasets needing aggregates, three or more dependent calls, filtering before the model sees data, and parallel operations; skip it for single calls or when Claude should see every intermediate result. Examples help with complex nested inputs and domain conventions, not simple tools or standard formats like URLs. Practical tips: write clear, searchable tool names and descriptions, keep the 3-5 most-used tools always loaded, document return formats since Claude writes code to parse them, opt in only parallel-safe or idempotent tools, and use 1-5 realistic examples per tool.

## Suggestions & Future Directions

Anthropic recommends starting with your biggest bottleneck (Tool Search for definition bloat, Programmatic Tool Calling for large intermediate results, Tool Use Examples for malformed calls) and layering the others afterward. Custom search strategies beyond regex and BM25 are explicitly supported. The closing claim is that as agents handle workflows spanning dozens of tools and large datasets, dynamic discovery, efficient execution and reliable invocation will become foundational, moving tool use from simple function calling toward intelligent orchestration. Getting started requires the beta header `advanced-tool-use-2025-11-20` with `client.beta.messages.create`, plus the `tool_search_tool_regex_20251119` and `code_execution_20250825` tools; documentation and cookbooks exist for search and programmatic calling, and docs for examples. Claude for Excel is cited as an early user of programmatic calling for spreadsheets with thousands of rows.

## Authors & Institutions

Published by Anthropic on its Engineering blog (Claude Developer Platform team) on November 24, 2025. The wiki pages do not name individual authors.
