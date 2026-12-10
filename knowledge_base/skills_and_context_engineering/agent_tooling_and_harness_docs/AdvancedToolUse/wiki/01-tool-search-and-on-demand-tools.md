> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Tool Search and On-Demand Tools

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

---

## Introduction (published Nov 24, 2025)
"We've added three new beta features that let Claude discover, learn, and execute tools dynamically."

The vision: agents working across hundreds or thousands of tools, e.g. an IDE assistant (git, files, package managers, testing, deployment) or an operations coordinator (Slack, GitHub, Google Drive, Jira, company databases, dozens of MCP servers).

Three needs the article names:

| Need | Why |
|---|---|
| Discover and load tools on demand | Tool results and definitions can consume 50,000+ tokens before an agent reads a request (from the earlier code-execution-with-MCP article). Keep only what is relevant. |
| Call tools from code | Natural-language tool calling needs a full inference pass per call, and intermediate results pile up in context. Code suits loops, conditionals, data transformations. Agents should choose between code and inference. |
| Learn usage from examples | JSON schemas say what is structurally valid, but cannot express when to include optional parameters, which combinations make sense, or API conventions. |

The three features released:
- **Tool Search Tool**: access thousands of tools without consuming the context window.
- **Programmatic Tool Calling**: invoke tools in a code execution environment, reducing context impact.
- **Tool Use Examples**: a universal standard for demonstrating how to use a tool.

Example: "Claude for Excel uses Programmatic Tool Calling to read and modify spreadsheets with thousands of rows without overloading the model's context window."

## Tool Search Tool: the challenge
Five-server setup:

| Server | Tools | Tokens |
|---|---|---|
| GitHub | 35 | ~26K |
| Slack | 11 | ~21K |
| Sentry | 5 | ~3K |
| Grafana | 5 | ~3K |
| Splunk | 2 | ~2K |

Total: 58 tools, ~55K tokens before the conversation starts. Jira alone is ~17K; 100K+ overhead is quickly reachable; 134K seen at Anthropic.

## Tool Search Tool: our solution
"Tool Search Tool preserves 191,300 tokens of context compared to 122,800 with Claude's traditional approach."

| | Traditional | With Tool Search Tool |
|---|---|---|
| Upfront load | All definitions (~72K tokens for 50+ MCP tools) | Only the search tool (~500 tokens) |
| Discovery | None; history and system prompt compete for the rest | 3-5 relevant tools on demand (~3K tokens) |
| Total before work | ~77K | ~8.7K (95% of context preserved) |

Result: an 85% reduction in token usage with the full library still accessible.

## How it works
- You give the API all tool definitions, marking on-demand ones with `defer_loading: true`. Claude sees only the Tool Search Tool plus tools with `defer_loading: false` (critical, frequently used).
- Claude searches; the tool returns references that expand into full definitions. Example: searching "github" loads only `github.createPullRequest` and `github.listIssues`, not 50+ tools from Slack, Jira and Google Drive.
- Implementation: include a search tool (`{"type": "tool_search_tool_regex_20251119", "name": "tool_search_tool_regex"}`, regex, BM25 or custom) and add `"defer_loading": true` to each deferred tool.
- MCP servers: an `mcp_toolset` entry with `"default_config": {"defer_loading": true}` defers the whole server; `"configs": {"search_files": {"defer_loading": false}}` keeps the most-used tool loaded.
- Regex and BM25 search ship out of the box; custom tools can use embeddings or other strategies.
- Prompt caching note: deferred tools are only added after Claude searches, so the system prompt and core tools remain cacheable.

## When to use it
It adds a search step before invocation, so it has best ROI when context and accuracy gains outweigh the extra latency.

| Use when | Less beneficial when |
|---|---|
| Tool definitions >10K tokens | Small library (<10 tools) |
| Tool selection accuracy issues | All tools used frequently every session |
| MCP systems with multiple servers | Tool definitions are compact |
| 10+ tools available | |

## Programmatic Tool Calling: the challenge (start of next section)
- **Context pollution from intermediate results**: analyzing a 10MB log file puts the whole file in context though only error frequencies are needed; customer data across tables accumulates every record. This can push important information out of the window.
- **Inference overhead and manual synthesis**: each call needs a full inference pass, and Claude must "eyeball" results; a five-tool workflow means five passes plus parsing and comparing. "This is both slow and error-prone."

## Programmatic Tool Calling: our solution (partial)
Claude writes code that calls multiple tools, processes outputs, and controls what enters its context, rather than one API round-trip per tool. Python makes loops, conditionals, transformations and error handling explicit instead of implicit in reasoning.

Budget example ("Which team members exceeded their Q3 travel budget?") with tools `get_team_members(department)`, `get_expenses(user_id, quarter)`, `get_budget_by_level(level)`:
- Traditional: 20 people, 20 expense calls of 50-100 line items each, 2,000+ line items (50 KB+) enter context, Claude sums and compares manually, many round-trips.
- Programmatic: Claude writes a Python script that runs in the sandboxed Code Execution tool, pausing for tool results; results are processed by the script, not the model, and Claude sees only the final output. Allows parallel tool execution (`asyncio.gather`). The chunk ends partway through the script (team lookup, budgets per unique level, parallel expense fetch); the remainder is in the next page.

**Covers:** Introduction, "The challenge" and "Our solution" for Tool Search Tool, how it works, when to use it, and the opening of Programmatic Tool Calling (up to the start of the budget-check script).
