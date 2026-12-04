> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Workflow Attributes, Repository Attributes, Metrics and Event Correlation

**In one sentence:** Claude Code's OpenTelemetry output can name workflows, tag data with repository identity (`vcs.*`), export eight metrics (session, lines of code, PRs, commits, cost, tokens, edit decisions, active time) with defined attributes, and correlate events through `prompt.id`, `request_id` and related IDs.

## Key points

- `workflow.name` is the workflow script's `meta.name`, emitted with `workflow.run_id`; built-in names appear verbatim only if the unmodified built-in script runs, while user-authored or edited names become `custom` unless `OTEL_LOG_TOOL_DETAILS=1` is set (requires v2.1.202+).
- Setting `OTEL_METRICS_INCLUDE_REPOSITORY=true` (v2.1.269+) tags metrics and events with `vcs.repository.url.full`, `vcs.owner.name`, `vcs.repository.name` and `vcs.provider.name`, derived once per session from the origin remote; values are lowercased and credentials, query strings and fragments never appear.
- A `vcs.*` key declared in `OTEL_RESOURCE_ATTRIBUTES` replaces the derived value; declaring `vcs.repository.url.full` stops Claude Code from reading the remote at all. Anthropic's telemetry drops every `vcs.*` key.
- Eight metrics are exported: `claude_code.session.count`, `lines_of_code.count`, `pull_request.count`, `commit.count`, `cost.usage` (USD), `token.usage` (tokens), `code_edit_tool.decision`, and `active_time.total` (s).
- Cost and token counters are incremented after each API request and carry `model`, `query_source` (`main`, `subagent`, `auxiliary`), `speed` (`fast`), `effort` (`low` to `max`), plus agent, skill, plugin and MCP attribution; token `type` is `input`, `output`, `cacheRead` or `cacheCreation`, with `input` excluding cache tokens.
- When `prometheus` is the only exporter in `OTEL_METRICS_EXPORTER`, the USD, tokens and s units are omitted so the scrape stays valid Prometheus text; combined exporters such as `otlp,prometheus` keep units.
- Events are tied to one user prompt by `prompt.id` (UUID v4); `event.sequence` orders events per process, `message.uuid` links to the transcript, and `request_id` / `client_request_id` pair events with API requests and trace spans.

---

## workflow.name

`workflow.name`: name of the workflow, its script's `meta.name`, emitted alongside `workflow.run_id`.
- Built-in workflow names appear verbatim when the run executes the unmodified built-in script.
- User-authored names, including edited copies of built-in scripts, are replaced with `custom` unless `OTEL_LOG_TOOL_DETAILS=1` is set.
- Requires Claude Code v2.1.202 or later.

## Repository attributes

Set `OTEL_METRICS_INCLUDE_REPOSITORY=true` to tag metrics and events with the identity of the session's repository, so a shared collector can attribute usage per repository. Requires v2.1.269 or later. Claude Code derives these attributes once per session from the repository's origin remote. When the HTTPS and SSH remotes name the same host and path (GitHub, GitLab, Bitbucket Cloud), both produce identical values.

| Attribute | Value |
|---|---|
| `vcs.repository.url.full` | Browser URL without `.git`, such as `https://github.com/example-org/example-repo` |
| `vcs.owner.name` | Owner or group path, such as `example-org`; omitted when the remote path has a single segment |
| `vcs.repository.name` | Bare repository name, such as `example-repo` |
| `vcs.provider.name` | `github`, `gitlab`, `bitbucket`, or `gitea` when the host or URL shape is recognized; omitted otherwise |

- Values are lowercased; credentials, query strings and fragments never appear.
- Attributes are omitted when the session has no origin remote, the remote isn't URL-shaped, or the only enclosing repository is your home directory.
- For a cloud session, set the telemetry variables (including `OTEL_METRICS_INCLUDE_REPOSITORY`) on its cloud environment and allow the collector's domain in the environment's network access.
- A `vcs.*` key declared in `OTEL_RESOURCE_ATTRIBUTES` replaces the derived value for that key. Declaring `vcs.repository.url.full` means Claude Code never reads the remote and reports only the declared keys.
- If HTTPS and SSH clones report different values (for example a self-hosted install whose HTTPS clone URL has a path prefix the SSH URL lacks), declare `vcs.repository.url.full` plus every other `vcs.*` key you want, so every clone reports the same identity.
- The attributes flow only to your own exporters; Anthropic's telemetry drops every `vcs.*` key.

## Metrics

The Unit column is the OpenTelemetry unit string; count metrics carry none.

| Metric name | Description | Unit |
|---|---|---|
| `claude_code.session.count` | Count of CLI sessions started | none |
| `claude_code.lines_of_code.count` | Count of lines of code modified | none |
| `claude_code.pull_request.count` | Number of pull requests created | none |
| `claude_code.commit.count` | Number of git commits created | none |
| `claude_code.cost.usage` | Cost of the Claude Code session | USD |
| `claude_code.token.usage` | Number of tokens used | tokens |
| `claude_code.code_edit_tool.decision` | Count of code editing tool permission decisions | none |
| `claude_code.active_time.total` | Total active time | s |

When `prometheus` is the only exporter listed in `OTEL_METRICS_EXPORTER`, Claude Code omits the USD, tokens, and s units so the scrape stays valid Prometheus text format. Metric names don't change, and combined exporters such as `otlp,prometheus` keep the units. Before v2.1.216, the Prometheus scrape included OpenMetrics-only `# UNIT` lines that some scrapers rejected.

## Metric details

Each metric includes the standard attributes listed earlier; extra attributes are noted below.

### Session counter
Incremented at the start of each session. Extra attribute `start_type`: `"fresh"`, `"resume"`, `"continue"`, or `"agents_view"`. `"agents_view"` identifies the `claude agents` dashboard process, a user-launched local UI rather than a conversational session; filter on it to separate UI launches from conversational sessions.

### Lines of code counter
Incremented when code is added or removed. Attributes: `type` (`added`, `removed`); `model` (for example `claude-sonnet-5`).

### Pull request counter
Incremented when Claude Code creates a pull request or merge request through a shell command or an MCP tool. Standard attributes only.

### Commit counter
Incremented when creating git commits via Claude Code. Standard attributes only.

### Cost counter
Incremented after each API request. The `agent.name`, `skill.name`, `plugin.name`, `mcp_server.name` and `mcp_tool.name` attributes each redact some names to a `"custom"` or `"third-party"` placeholder by default; `OTEL_LOG_TOOL_DETAILS=1` shows real names. Before v2.1.273, the cost and token counters and the `api_request`, `api_error` and `api_refusal` events carried redacted values even with that variable set.

| Attribute | Meaning |
|---|---|
| `model` | Model identifier (for example `claude-sonnet-5`) |
| `query_source` | Subsystem that issued the request: `"main"`, `"subagent"`, or `"auxiliary"` |
| `speed` | `"fast"` when fast mode was used; absent otherwise |
| `effort` | `"low"`, `"medium"`, `"high"`, `"xhigh"`, or `"max"`; absent when no effort level is sent (for example a model without effort support) |
| `agent.name` | Subagent type that issued the request. Built-in agents and official-marketplace plugin agents appear verbatim; other user-defined names become `"custom"`; absent when no named subagent issued it |
| `skill.name` | Skill active for the request (Skill tool, `/` command, or inherited by a spawned subagent). Built-in, bundled, user-defined and official-marketplace skills appear verbatim; third-party plugin skills become `"third-party"`; absent when none is active |
| `plugin.name` | Owning plugin of the active skill or subagent. Official-marketplace names verbatim; third-party become `"third-party"`; absent without an owning plugin |
| `marketplace.name` | Marketplace the owning plugin was installed from. Emitted only for official-marketplace plugins, even with `OTEL_LOG_TOOL_DETAILS=1`; absent otherwise |
| `mcp_server.name` | MCP server whose tool result this request consumed. Built-in, claude.ai-proxied and official-registry names verbatim; user-configured become `"custom"`; absent when no MCP tool result was consumed. Before v2.1.222 it was set on every request after an MCP tool call, so dashboards show a step down after upgrading |
| `mcp_tool.name` | MCP tool whose result the request consumed; same redaction and version behavior as `mcp_server.name` |

### Token counter
Incremented after each API request. Attributes: `type` (`"input"`, `"output"`, `"cacheRead"`, `"cacheCreation"`; `"input"` excludes tokens read from or written to the prompt cache, which are counted under `cacheRead` and `cacheCreation`); `model`; `query_source`; `speed`; `effort`; and the agent/skill/plugin/marketplace/MCP attribution attributes, defined as in the Cost counter.

### Code edit tool decision counter
Incremented when the user accepts or rejects Edit, Write, or NotebookEdit usage. Attributes: `tool_name` (`Edit`, `Write`, `NotebookEdit`); `decision` (`accept`, `reject`); `source` (`config`, `hook`, `user_permanent`, `user_temporary`, `user_abort`, `user_reject`; see the Tool decision event); `language` (such as TypeScript, Python, JavaScript, Markdown; `"unknown"` for unrecognized extensions).

### Active time counter
Tracks actual time spent actively using Claude Code, excluding idle time. Incremented during user interactions (typing, reading responses) and CLI processing (tool execution, AI response generation). Attribute `type`: `"user"` for keyboard interactions, `"cli"` for tool execution and AI responses.

## Events

Claude Code exports events via OpenTelemetry logs/events when `OTEL_LOGS_EXPORTER` is configured.

### Event correlation attributes

When a user submits a prompt, Claude Code may make multiple API calls and run several tools. `prompt.id` ties all those events back to the single prompt.

| Attribute | Description |
|---|---|
| `prompt.id` | UUID v4 identifier linking all events produced while processing a single user prompt |
| `event.sequence` | 0-based counter for ordering events, counted per Claude Code process rather than per session |
| `message.uuid` | UUID of the message as persisted in the session transcript (`~/.claude/projects/*/*.jsonl`). Present on `assistant_response`, `api_response_body`, and `user_prompt` except for command dispatches (which can produce zero or many messages). On `assistant_response` and `api_response_body` it is the response's final transcript entry, which the next turn's `parentUuid` chains from. Requires v2.1.214+, or v2.1.274+ on `api_response_body` |
| `request_id` | Server-assigned API request ID from the `request-id` response header, such as `req_011...`. With no such header (as on Amazon Bedrock) it comes from `x-amzn-requestid`. Present on `api_request`, `api_error`, `api_refusal`, `assistant_response`, `api_response_body` when the response carries either header. Matches the same attribute on the `llm_request` trace span. The `x-amzn-requestid` source requires v2.1.282+ |
| `client_request_id` | Client-generated UUID sent as the `x-client-request-id` header. Present on `api_request` and `api_error` on first-party API connections; absent on third-party provider backends and when the request was retried through the non-streaming fallback. Pairs a request with its response and remains available for failures such as timeouts that never produced a server `request_id`. Matches the `llm_request` trace span. Requires v2.1.214+ |

**Covers:** `workflow.name` attribute, repository (`vcs.*`) attributes, the metrics list and metric details, and the start of the Events section (event correlation attributes).
