> [[index|Wiki]] | [[summary|Summary]]

# Introducing advanced tool use on the Claude Developer Platform \ Anthropic — Digest

## 1. [[wiki/01-tool-search-and-on-demand-tools|Tool Search and On-Demand Tools]]

**In one sentence:** Anthropic added three beta features (Tool Search Tool, Programmatic Tool Calling, Tool Use Examples) so agents can work with thousands of tools without loading every definition into context, and the Tool Search Tool alone cuts tool-definition overhead by about 85% (from ~77K to ~8.7K tokens) while raising MCP accuracy.

## Key points
- Tool definitions eat context before work starts: a five-server MCP setup (GitHub, Slack, Sentry, Grafana, Splunk) is 58 tools and ~55K tokens; adding Jira (~17K alone) pushes it past 100K, and Anthropic has seen 134K tokens of definitions before optimization.
- Cost is not the only problem: the most common failures are wrong tool selection and wrong parameters, especially for similar names such as notification-send-user vs. notification-send-channel.
- The Tool Search Tool loads only itself (~500 tokens) plus 3-5 discovered tools (~3K tokens), for ~8.7K total, versus ~77K traditionally: an 85% reduction, preserving 95% of the context window.
- Accuracy on MCP evaluations with large tool libraries improved: Opus 4 from 49% to 74%, Opus 4.5 from 79.5% to 88.1%.
- Tools are marked `defer_loading: true` and stay out of context until Claude searches; matches are expanded into full definitions. Whole MCP servers can be deferred while keeping specific tools (e.g. `search_files`) loaded.
- Prompt caching is not broken, because deferred tools are excluded from the initial prompt, so the system prompt and core tools stay cacheable.
- Built-in search is regex or BM25; custom search (embeddings etc.) is possible. It adds a search step, so it pays off mainly with >10K tokens of definitions, 10+ tools, selection-accuracy problems, or multi-server MCP systems.
- Programmatic Tool Calling lets Claude write code that calls tools and controls what enters context; Claude for Excel uses it to handle spreadsheets with thousands of rows.

## 2. [[wiki/02-programmatic-tool-calling-and-examples|Programmatic Tool Calling and Tool Use Examples]]

**In one sentence:** Programmatic Tool Calling lets Claude write Python that calls many tools inside a code-execution sandbox so only the final result enters its context (37% fewer tokens, fewer round-trips, better accuracy), while Tool Use Examples put concrete sample calls into tool definitions to teach conventions JSON Schema cannot express (accuracy 72% → 90%).

## Key points
- In the travel-budget example, Claude's context receives only the final result (the two to three people over budget); the 2,000+ line items, intermediate sums and budget lookups stay out, cutting 200KB of raw expense data to about 1KB.
- Token savings: average usage dropped from 43,588 to 27,297 tokens, a 37% reduction on complex research tasks.
- Latency: when Claude orchestrates 20+ tool calls in one code block, 19+ model inference passes are eliminated, because the API runs the tools without returning to the model each time.
- Accuracy: explicit orchestration code makes fewer errors than juggling tool results in natural language; internal knowledge retrieval rose from 25.6% to 28.5% and GIA benchmarks from 46.5% to 51.2%.
- Mechanism: tools opt in with `allowed_callers: ["code_execution_20250825"]`, the API turns them into Python functions, tool requests carry a `caller` field, and only the code's stdout returns to Claude.
- Use PTC for large datasets needing only aggregates, workflows with three or more dependent calls, filtering/sorting before Claude sees data, and parallel operations (e.g. 50 endpoints); skip it for single calls, small lookups, or when Claude should see all intermediate results.
- JSON Schema defines what is valid but not usage patterns (date format, ID convention, when to fill nested objects, parameter correlations); `input_examples` fix this, improving accuracy from 72% to 90% on complex parameter handling in internal testing.
- Best practice: start with your biggest bottleneck (Tool Search for definition bloat, PTC for large intermediate results, Examples for malformed calls), then layer the others.

## 3. [[wiki/03-getting-started|Getting started]]

**In one sentence:** The advanced tool use features are in beta and are enabled by passing the beta header `advanced-tool-use-2025-11-20` plus the tools you need, moving tool use from simple function calling toward intelligent orchestration.

## Key points
- The features are in beta; enabling them takes a beta header: `betas=["advanced-tool-use-2025-11-20"]`.
- The call goes through `client.beta.messages.create`, shown with model `claude-sonnet-4-5-20250929` and `max_tokens=4096`.
- Tool Search is enabled by adding a tool of type `tool_search_tool_regex_20251119` (name `tool_search_tool_regex`).
- Programmatic tool calling is enabled by adding a tool of type `code_execution_20250825` (name `code_execution`).
- Your own tools are then added with the per-tool options `defer_loading`, `allowed_callers`, and `input_examples`.
- Documentation exists for Tool Search Tool and Programmatic Tool Calling (each with a cookbook), and for Tool Use Examples (docs only).
- The article's closing claim: as agents tackle workflows spanning dozens of tools and large datasets, dynamic discovery, efficient execution, and reliable invocation become foundational.

## The argument in five moves

1. Agents that use many tools hit a wall: definitions alone can consume 55K–134K tokens of context, and wrong tool choices and parameters follow.
2. The Tool Search Tool fixes discovery by deferring definitions and loading only 3–5 relevant tools on demand, cutting overhead about 85% and raising accuracy.
3. Programmatic Tool Calling fixes execution by letting Claude write code that runs tools in a sandbox, so only the final result enters context (37% fewer tokens, 19+ fewer inference passes).
4. Tool Use Examples fix invocation by showing concrete sample calls that teach conventions schemas cannot express (72% → 90% accuracy).
5. The three are complementary, so start with your biggest bottleneck and layer the others, each used only where its extra step pays off.
6. Enabling all of it takes one beta header and a few tool types, which the article presents as the shift from simple function calling to intelligent orchestration.
