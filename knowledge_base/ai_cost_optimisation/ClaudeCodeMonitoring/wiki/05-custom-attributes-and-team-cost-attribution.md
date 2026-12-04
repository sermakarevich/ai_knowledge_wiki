> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]

# Custom Attributes and Team Cost Attribution

**In one sentence:** Setting `OTEL_RESOURCE_ATTRIBUTES` stamps team, department and cost-center labels on every Claude Code metric and event (with strict formatting rules), and the chunk also covers example exporter configurations, telemetry from cloud sessions and Claude Tag, and the standard attributes shared by all metrics and events.

## Key points

- `export OTEL_RESOURCE_ATTRIBUTES="department=engineering,team.id=platform,cost_center=eng-123"` adds custom attributes to all metrics and events, so you can filter by team or department, track costs per cost center, build team dashboards and set team-specific alerts.
- Claude Code attaches these values to every metric datapoint and event record, and also sends them in the OTLP resource block. Backends that expose datapoint attributes as labels let you group and filter by your custom keys directly.
- Custom keys never override standard attributes such as `user.id` or `session.id` (the built-in value wins on collision), except for the `vcs.*repository` attributes.
- Each custom key becomes a label on every metric series, so high-cardinality values raise storage cost. Setting `OTEL_METRICS_INCLUDE_RESOURCE_ATTRIBUTES=false` sends them in the resource block only.
- Format is strict: comma-separated `key=value` pairs, no spaces in values, only US-ASCII excluding control characters, whitespace, double quotes, commas, semicolons and backslashes; anything else must be percent-encoded. Quotes do not escape spaces (`org.name="My Company"` keeps the quotes literally).
- Cloud sessions (including Claude Tag) need telemetry variables set in server-managed settings `env` block or the cloud environment's variables, not a device-level settings file. Claude Tag sessions don't receive server-managed settings, so only the environment variables route reaches them.
- Never put credentials (e.g. a collector token in `OTEL_EXPORTER_OTLP_HEADERS`) in a cloud environment's variables, since anyone who uses the environment can read them.
- All metrics and events share standard attributes (`session.id`, `organization.id`, `user.id`, `user.email`, etc.), some gated by `OTEL_METRICS_INCLUDE_*` flags; events additionally carry `prompt.id`, `workspace.host_paths` and `workflow.run_id`, which are never attached to metrics because of unbounded cardinality.

---

## Custom attributes for team identification

Example:

```
export OTEL_RESOURCE_ATTRIBUTES="department=engineering,team.id=platform,cost_center=eng-123"
```

These custom attributes are included in all metrics and events, allowing you to:

- Filter metrics by team or department
- Track costs per cost center
- Create team-specific dashboards
- Set up alerts for specific teams

Cardinality: each custom key becomes a label on every metric series, so high-cardinality values increase storage cost in the metrics backend. To send custom attributes in the resource block only, set `OTEL_METRICS_INCLUDE_RESOURCE_ATTRIBUTES=false` (see "Metrics cardinality control").

### Formatting rules for OTEL_RESOURCE_ATTRIBUTES

| Rule | Detail |
|---|---|
| No spaces | Values can't contain spaces. `user.organizationName=My Company` is invalid |
| Format | Comma-separated `key=value` pairs: `key1=value1,key2=value2` |
| Allowed characters | Only US-ASCII excluding control characters, whitespace, double quotes, commas, semicolons, and backslashes |
| Special characters | Characters outside the allowed range must be percent-encoded |

For a value that would need a space, use underscores or camelCase:

```
export OTEL_RESOURCE_ATTRIBUTES="org.name=Johns_Organization"
export OTEL_RESOURCE_ATTRIBUTES="org.name=JohnsOrganization"
```

Any character can be percent-encoded, not only the excluded ones. This encodes both the space and the apostrophe:

```
export OTEL_RESOURCE_ATTRIBUTES="org.name=John%27s%20Organization"
```

Quoting caveat: wrapping values in quotes doesn't escape spaces. `org.name="My Company"` results in the literal value `"My Company"` with the quotes included, not `My Company`.

## Example configurations

Set these variables before running `claude`. To confirm a configuration took effect, check your backend for the `claude_code.session.count` metric after starting a session.

| Scenario | Variables |
|---|---|
| Console debugging, 1-second export interval | `CLAUDE_CODE_ENABLE_TELEMETRY=1`, `OTEL_METRICS_EXPORTER=console`, `OTEL_METRIC_EXPORT_INTERVAL=1000` |
| OTLP over gRPC | `CLAUDE_CODE_ENABLE_TELEMETRY=1`, `OTEL_METRICS_EXPORTER=otlp`, `OTEL_EXPORTER_OTLP_PROTOCOL=grpc`, `OTEL_EXPORTER_OTLP_ENDPOINT=http://localhost:4317` |
| Prometheus, scraped from `http://localhost:9464/metrics` | `CLAUDE_CODE_ENABLE_TELEMETRY=1`, `OTEL_METRICS_EXPORTER=prometheus` |
| Multiple exporters | `CLAUDE_CODE_ENABLE_TELEMETRY=1`, `OTEL_METRICS_EXPORTER=console,otlp`, `OTEL_EXPORTER_OTLP_PROTOCOL=http/json` |
| Metrics and logs to different backends | `OTEL_METRICS_EXPORTER=otlp`, `OTEL_LOGS_EXPORTER=otlp`, `OTEL_EXPORTER_OTLP_METRICS_PROTOCOL=http/protobuf`, `OTEL_EXPORTER_OTLP_METRICS_ENDPOINT=http://metrics.example.com:4318`, `OTEL_EXPORTER_OTLP_LOGS_PROTOCOL=grpc`, `OTEL_EXPORTER_OTLP_LOGS_ENDPOINT=http://logs.example.com:4317` |
| Metrics only (no events/logs) | `OTEL_METRICS_EXPORTER=otlp`, plus gRPC protocol and endpoint as above |
| Events and logs only (no metrics) | `OTEL_LOGS_EXPORTER=otlp`, plus gRPC protocol and endpoint as above |

Prometheus note: on a self-hosted environment, the session binds port 9464 only at the runner's default capacity of one. At higher capacity, the runner re-exposes session counters and gauges on its own `/metrics` endpoint instead.

## Telemetry from cloud sessions and Claude Tag

Cloud sessions, including Claude Tag channel sessions, run in cloud environments rather than on users' devices, so a managed settings file or shell profile on those devices doesn't configure their telemetry. Set `CLAUDE_CODE_ENABLE_TELEMETRY` and the `OTEL_*` variables in one of two places:

- **Server-managed settings:** the `env` block of the organization's server-managed settings. Applies on users' machines and cloud sessions other than Claude Tag channel sessions. Claude Tag sessions don't receive server-managed settings.
- **The environment's variables:** a cloud environment's environment variables configure only sessions in that environment. This route reaches Claude Tag sessions.

Credentials: anyone who uses an environment can read its variables, so don't put a credential there, such as a collector token in `OTEL_EXPORTER_OTLP_HEADERS`. An API credential on the environment doesn't help, because Claude Code's own telemetry export is one of the requests that never get the credential. If the collector requires a credential, configure the whole export through server-managed settings; when you set a credential there, Claude Code removes endpoint variables set outside managed settings.

Constraints:

- **Let sessions reach the collector:** export goes through the session's network, so reaching the host in `OTEL_EXPORTER_OTLP_ENDPOINT` depends on the environment's network access level. If needed, add the domain to the environment's allowlist; no server-managed setting adds domains to an environment's network allowlist.
- **Claude Tag channels use organization-level environments:** make allowlist and environment-variable changes on the shared environment set as the organization's default or pinned to the channel.
- **Cowork is configured separately:** Cowork sessions don't receive server-managed settings, so the server-managed env block doesn't configure their telemetry.

### Attribute telemetry to cloud sessions

By default, cloud-session metrics and events carry standard attributes, including `session.id`, `ccr.session.id` and `organization.id`. `ccr.session.id` is the session's `CLAUDE_CODE_REMOTE_SESSION_ID` (see "Link output back to the session" for the transcript URL).

- **Identify Claude Tag sessions:** set `OTEL_METRICS_INCLUDE_ENTRYPOINT=true`. Metrics then carry `app.entrypoint`, whose value is `claude-in-slack` for Claude Tag sessions.
- **Add custom attributes:** set `OTEL_RESOURCE_ATTRIBUTES` in the same place as the other `OTEL_*` variables. Exporting it in the environment's setup script doesn't work: the setup script is a separate Bash script that runs before Claude Code launches, and variables it exports end with it.

In Claude Tag channel sessions, Claude works as the organization's shared identity rather than any member, so don't rely on `user.*` attributes to identify who tagged Claude.

## Available metrics and events: standard attributes

All metrics and events share these standard attributes:

| Attribute | Description | Controlled by |
|---|---|---|
| `session.id` | Unique session identifier | `OTEL_METRICS_INCLUDE_SESSION_ID` (default: true) |
| `ccr.session.id` | Cloud session identifier (`CLAUDE_CODE_REMOTE_SESSION_ID`), on cloud sessions | `OTEL_METRICS_INCLUDE_SESSION_ID` (default: true) |
| `app.version` | Current Claude Code version | `OTEL_METRICS_INCLUDE_VERSION` (default: false) |
| `app.entrypoint` | How the session was launched: `cli`, `sdk-cli`, `sdk-ts`, `sdk-py`, `claude-vscode`, or `claude-in-slack` | `OTEL_METRICS_INCLUDE_ENTRYPOINT` (default: false) |
| `organization.id` | Organization UUID (when authenticated) | Always included when available |
| `user.account_uuid` | Account UUID (when authenticated) | `OTEL_METRICS_INCLUDE_ACCOUNT_UUID` (default: true) |
| `user.account_id` | Account ID in tagged format matching Anthropic admin APIs, such as `user_01BWBeN28...` | `OTEL_METRICS_INCLUDE_ACCOUNT_UUID` (default: true) |
| `user.id` | Random anonymous identifier generated on first run, persisted in `~/.claude.json`; no personal information, not derived from your Claude account; deleting the file produces a new unrelated value | Always included |
| `user.email` | User email, from sign-in or, in a cloud session, the session's own credentials | Always included when available |
| `terminal.type` | Terminal type, such as `iTerm.app`, `vscode`, `cursor`, `tmux` | Always included when detected |
| Keys from `OTEL_RESOURCE_ATTRIBUTES` | Custom attributes such as `department` or `team.id` (see Multi-team organization support) | `OTEL_METRICS_INCLUDE_RESOURCE_ATTRIBUTES` (default: true) |
| `vcs.repository.url.full`, `vcs.owner.name`, `vcs.repository.name`, `vcs.provider.name` | Session repository identity, from its origin remote (see Repository attributes) | `OTEL_METRICS_INCLUDE_REPOSITORY` (default: false); requires Claude Code v2.1.269+ |

Gateway sessions: in sessions signed in to a Claude apps gateway through `/login`, the CLI stamps exports with the authenticated identity: `user.id` is the IdP subject, `user.email` is the signed-in email, and `user.groups` carries IdP group membership as a comma-separated string. Each export also carries `identity.source: gateway-oidc`. The gateway identity is applied last, so `user.*` and `identity.*` keys set through `OTEL_RESOURCE_ATTRIBUTES` are ignored on those sessions. Identity attributes for Claude Desktop and Cowork sessions through a gateway are in the gateway telemetry reference.

### Event-only attributes

Events additionally include these attributes, never attached to metrics because they would cause unbounded cardinality:

- `prompt.id`: UUID correlating a user prompt with all subsequent events until the next prompt (see Event correlation attributes).
- `workspace.host_paths`: host workspace directories selected in the desktop app, as a string array.
- `workflow.run_id`: run identifier, prefixed `wf_`, on API and tool events from agents belonging to a Workflow tool run. Filtering events by one `workflow.run_id` reconstructs that run's API requests and tool results. Covers agents the workflow script spawns and any agents those spawn in turn, such as skill invocations. Matches the run identifier in the Workflow tool result. Absent on all other events. Requires Claude Code v2.1.202 or later.

**Covers:** "Add custom attributes for team identification" through "Standard attributes" and event-only attributes (example configurations, cloud sessions and Claude Tag telemetry).
