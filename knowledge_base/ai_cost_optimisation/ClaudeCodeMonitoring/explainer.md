> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Monitoring - Claude Code Docs — In Plain Language

## What is this about?

Claude Code is Anthropic's coding assistant that runs in a terminal. When a whole company uses it, someone will ask: who is using it, how much does it cost, and what is it doing on our machines?

This documentation page answers that. It explains how Claude Code can send a stream of "telemetry" (small reports about what it is doing) to a tool you already own. The format is OpenTelemetry (OTel), a common standard that many monitoring products understand.

There are three kinds of reports:

- **Metrics**: running numbers, such as dollars spent, tokens used, lines of code changed, or sessions started.
- **Events**: one record per thing that happens, such as a prompt typed, an API call made, a tool allowed or refused.
- **Traces** (optional, beta): a "family tree" that links one prompt to every model call and tool run it caused.

Everything is switched on with environment variables (named settings on the computer). Nothing is sent unless you turn it on.

## Why does it matter?

- **Cost control.** Metrics report cost in US dollars and token counts. You can see which model, team or project spends the most. The docs warn these are estimates; the real bill comes from your API provider.
- **Fair cost sharing.** You can stamp labels such as team, department or cost center on every data point. Finance can then split the bill by group.
- **Security and audit.** Events show which tools Claude was allowed to run, who approved them, which plugins and hooks are installed, and whether company policy is applied.
- **Privacy by default.** The text of your prompts, Claude's answers and tool contents are not exported unless you opt in with separate switches. You can monitor activity without reading what people typed.
- **Fleet health.** You can spot failed API calls, retries, refusals, or machines whose policy did not load.

## How does it work?

**1. Turn it on.** Set `CLAUDE_CODE_ENABLE_TELEMETRY=1`. Pick an exporter for metrics and one for events. Choose a protocol (gRPC or HTTP) and point it at your collector. There is no default protocol, so you must choose one.

**2. Let administrators lock it down.** Admins can set the collector address in "managed settings". If a developer sets a conflicting address or password, Claude Code removes it at startup and logs a warning. A code repository's own settings file cannot turn telemetry on or choose where data goes. A repository can only turn a signal off.

**3. Check it works.** Look for the `claude_code.session.count` metric, or the `claude_code.user_prompt` event. If nothing shows up, run Claude Code with a debug file and look for `[3P telemetry]` errors.

**4. Label the data.** `OTEL_RESOURCE_ATTRIBUTES` takes simple `key=value` pairs, for example `department=engineering,team.id=platform`. The format is strict: no spaces in values, and special characters must be percent-encoded. Each label adds storage cost in your backend, so use few values. Extra switches (`OTEL_METRICS_INCLUDE_*`) choose which built-in labels, such as session ID or repository, are kept.

**5. Read the numbers.** There are eight metrics: session count, lines of code, pull requests, commits, cost, tokens, code-edit decisions and active time. Cost and token numbers are split by model, speed, effort level, and whether the main session, a subagent or a helper made the call.

**6. Follow one prompt.** Every event from one prompt shares a `prompt.id`. Filter on it to see the prompt, each API call and each tool result. Other IDs (`request_id`, `tool_use_id`, `message.uuid`) join events to each other. Sort by timestamp, not by the sequence number, because resumed sessions can break the order.

**7. Know the event types.** There are events for:

- API requests, errors, retries and refusals;
- tool decisions;
- plugins, skills and hooks;
- context compaction (shrinking a long conversation);
- subagent completion;
- cleanup of old files;
- managed-settings state;
- login and MCP server connections.

**8. Control what leaves the machine.** Separate `OTEL_LOG_*` switches control prompts, responses, tool details, tool content and raw API bodies. Without them, names of third-party plugins, skills and MCP tools are replaced by placeholders such as `third-party`, `custom_skill` and `mcp_tool`. Raw API bodies include the whole conversation, so that switch implies consent to all the others. Data goes only to the endpoint you set.

## Where can this be used?

- **Engineering leaders** who need a dashboard of Claude Code spend per team or cost center, with alerts when spend jumps.
- **Finance and platform teams** who want usage per repository, model or workflow to judge return on investment.
- **Security teams** who send events to a SIEM (a central security log system). Claude Code only sends the raw events. Anomaly detection and alerting are done in the SIEM.
- **IT administrators** who check that a policy is applied across all machines, using the managed-settings events and their hash. The same hash means the same policy.
- **Compliance and audit** work that needs to know who approved which tool, or which plugins are installed.
- **Support and debugging** of slow or failing sessions, using retry counts, API errors and traces.
- **Cloud and Desktop sessions.** Cloud sessions need the settings placed in server-managed settings or the cloud environment, never with secrets in the environment. Desktop "Code tab" sessions report a different service name (`claude-code-desktop`), so filters must include both names.

## Conclusions & takeaways

- Telemetry is opt-in, configured with environment variables, and can be locked down by administrators.
- Metrics give headline numbers, events give detail, traces give the full story of one prompt.
- Labels (team, cost center, repository) turn raw cost into cost you can assign to someone.
- Cost figures are estimates. Use your provider's invoice as the source of truth.
- Privacy is the default. Content is hidden until you enable each flag, and the strongest flag (raw API bodies) shows everything.
- More labels mean richer data but higher storage cost. Keep the number of distinct values small.
- Version matters. Many attributes need a recent Claude Code version (for example v2.1.214, v2.1.268 or v2.1.274), so check before building dashboards on them.
- Subprocesses such as Bash commands, hooks and MCP servers do not inherit the OTel variables, so an app you launch through Bash needs its own.
- Start small: turn on metrics, confirm `claude_code.session.count` arrives, add team labels, and only then add events or traces.

## Jargon decoder

| Term | Plain meaning |
|------|---------------|
| OpenTelemetry (OTel) | A common standard for sending usage and health data from software to monitoring tools. |
| OTLP | The "language" OTel data is sent in; it comes in gRPC and HTTP flavors. |
| Metric | A number tracked over time, such as dollars spent or tokens used. |
| Event | A single record of something that happened, such as a tool being approved. |
| Trace / span | A map of one task, with each step (model call, tool run) as a span inside it. |
| Cardinality | How many different label combinations exist. Higher means more detail and more storage cost. |
| Managed settings | Company-controlled settings that developers cannot override. |
| Token | A small chunk of text that models read and write. Cost is based on token counts. |
| Cache tokens | Tokens reused from earlier calls at a lower price, counted separately from normal input. |
| SIEM | A central system that collects security logs and raises alerts. |
| mTLS | Both sides of a connection prove who they are with certificates. |
| Redaction | Replacing sensitive text with a placeholder such as `[REDACTED]`. |
