> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Overview and Documentation Index

**In one sentence:** Claude Code can export usage, cost and tool-activity telemetry for a whole organization through OpenTelemetry (OTel), using metrics, events (logs) and optional traces, configured through environment variables.

## Key points
- The page is "Monitoring - Claude Code Docs" and its purpose is to track Claude Code usage, costs, and tool activity across an organization.
- Telemetry is exported through OpenTelemetry (OTel), the standard observability format.
- Metrics are exported as time series data via the standard metrics protocol.
- Events are exported via the logs/events protocol.
- Distributed traces are optional and use the traces protocol.
- The docs publish a full page index at `/docs/llms.txt`, meant to be fetched to discover all pages before exploring further.
- Setup starts with a "Quick start": configuring OpenTelemetry using environment variables.
- This chunk contains only the intro; the actual variable list that follows the quick-start line is not included here.

---

## Documentation Index
> "Fetch the complete documentation index at:/docs/llms.txt"
> "Use this file to discover all available pages before exploring further."

## What is exported
> "Track Claude Code usage, costs, and tool activity across your organization by exporting telemetry data through OpenTelemetry (OTel). Claude Code exports metrics as time series data via the standard metrics protocol, events via the logs/events protocol, and optionally distributed traces via the traces protocol."

| Signal | Protocol | Required? |
|---|---|---|
| Metrics (time series data) | standard metrics protocol | exported |
| Events | logs/events protocol | exported |
| Distributed traces | traces protocol | optional |

## Quick start
> "Configure OpenTelemetry using environment variables:"

The chunk ends at this line; the configuration example itself is not part of it.

**Covers:** Page header, "Documentation Index" note, introduction, and start of the "Quick start" section.
