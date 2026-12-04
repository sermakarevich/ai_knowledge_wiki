[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# MastraCode and Observability
**In one sentence:** MastraCode (`mastracode/*`) is the coding-agent product surface (Factory backend, React UI, web host, code SDK, TUI, scaffolder) while `observability/*` is the tracing/metrics/logging pipeline (`@mastra/observability` core plus vendor bridges/exporters) that instruments agents, workflows, tools, and model calls.
## Key points
- MastraCode is split into six packages with fixed responsibilities: `factory` backend (storage, routes, rules, integrations), `factory-ui` React app, `web` host wiring, `sdk` shared coding-agent runtime, `tui` terminal interface, and `mastra-factory` scaffolder (`mastracode/README.md:42-49`).
- `@mastra/factory` is constructed with `new MastraFactory({ storage })`, prepared with `prepare()` before `new Mastra(...)` and connected with `finalize()` after, keeping the `new Mastra(...)` expression in the host entry file for the deployer (`mastracode/factory/README.md:111-123`).
- The shared agent core is `@mastra/code-sdk`, mounted via `mountAgentControllerOnMastra({ cwd })`; both the `mastracode` CLI/TUI and the web surface build on it (`mastracode/sdk/README.md:3-25`).
- The `mastracode` TUI requires Node.js 22.19.0+, starts with `mastracode` in the project directory, and uses `/setup` to repeat onboarding (`mastracode/tui/README.md:8-30`).
- Factory product telemetry records one `factory_web_activity` PostHog event (`activity: page_view | interaction`, bounded `page` category, `schema_version: 1`, `distinctId: factory:platform:<userId>`) behind `POST /web/telemetry/activity`, gated on the `mastra-studio` provider and `MASTRA_TELEMETRY_DISABLED` (`mastracode/factory/src/telemetry.ts:12-52`, `mastracode/factory/src/routes/telemetry.ts:30-70`).
- `@mastra/observability` configures named instances via `new Observability({ configs: { <name>: { serviceName, exporters, sampling, spanOutputProcessors, ... } } })` on `Mastra({ observability })`, with per-instance `serviceName`, `sampling`, `exporters`, `bridge`, `excludeSpanTypes`/`spanFilter`, and `sensitiveDataFilter` default-on (`observability/mastra/README.md:14-24`, `observability/mastra/src/config.ts:70-170`).
- All observability signals (tracing, logs, metrics, scores, feedback) fan out through the central `ObservabilityBus` to registered exporters plus an optional bridge, with handler presence (`onTracingEvent`, `onLogEvent`, ...) declaring signal support (`observability/mastra/src/bus/observability-bus.ts:1-60`).
- Vendor integration is per-package exporters/bridges with identical shape (`serviceName` + `exporters: [...]`): `OtelBridge`, `OtelExporter({ provider })`, `PosthogExporter`, `SentryExporter`, plus Langfuse/LangSmith/Arize/Braintrust/Datadog and others (`observability/otel-bridge/README.md:12-26`, `observability/otel-exporter/README.md:14-28`, `observability/posthog/README.md:12-26`, `observability/sentry/README.md:12-26`).
---
## MastraCode package layout
`mastracode/README.md:42-49`:

| Package | Responsibility |
|---|---|
| [`factory`](./factory/README.md) | Factory backend: storage, routes, rules, and integrations |
| [`factory-ui`](./factory-ui/README.md) | Factory React application and browser tests |
| [`web`](./web/README.md) | Local and deployable Factory host |
| [`sdk`](./sdk/README.md) | Shared coding-agent runtime |
| [`tui`](./tui/README.md) | Terminal interface |
| [`mastra-factory`](./mastra-factory/README.md) | `create-factory` scaffolder |

Setup from repo root (`mastracode/README.md:51-61`):
```shell
pnpm install
pnpm --dir mastracode/web install
pnpm --dir mastracode/web run prebuild
```
Run modes: integrated `pnpm --dir mastracode/web dev` on `http://localhost:5873`; split-UI `pnpm --dir mastracode/web dev:ui` on `http://localhost:5173` with `db:up` + `api` + `factory-ui dev` as the separated form (`mastracode/README.md:63-81`).

## Factory backend (`@mastra/factory`)
`mastracode/factory/README.md:94-98` states it "owns Factory storage domains, routes, rules, integrations, sandboxes, and Factory-specific agent behavior", with React in `factory-ui`, host wiring in `web`, and shared agent-controller behavior in `sdk`.

```typescript
import { MastraFactory } from '@mastra/factory';
import type { MastraFactoryConfig } from '@mastra/factory';

export function createFactory(storage: MastraFactoryConfig['storage']) {
  return new MastraFactory({ storage });
}
```
Host contract (`mastracode/factory/README.md:121-123`): call `MastraFactory.prepare()`, construct `Mastra`, then call `MastraFactory.finalize()`; the `new Mastra(...)` expression must remain in the host entry file (`mastracode/web/src/mastra/index.ts` is the canonical example).

Board/rule model (same README): installed board definitions own phase entry/exit handlers (`defineBoard()` with `phases.<phase>.onEnter.<source>` / `onExit.<source>`, sources `issue`, `pullRequest`, `linearIssue`, `manual`); Work and Review install automatically; `configVersion` (default `factory-config-v1`, storage column still `rule_set_version`) is an audit label only (`mastracode/factory/README.md:151-261`).

## Factory React UI and web host
`@internal/factory-ui` "owns pages, client state, API access, and browser tests" and keeps "policy, validation, and persistence in `@mastra/factory`, not in React" (`mastracode/factory-ui/README.md:3-14`). Dev: `pnpm --dir mastracode/web dev:ui`, open `http://localhost:5173` (`mastracode/factory-ui/README.md:7-12`).

`mastracode/web` "wires environment-specific storage, authentication, integrations, event bus, and sandboxes into `@mastra/factory`" and is "a separate pnpm project with its own lockfile and `link:` dependencies" (`mastracode/web/README.md:3-7`). Guided setup `pnpm factory:dev` prompts for Mastra org/project/environment, database (local LibSQL, local PostgreSQL, platform-managed PostgreSQL), and sandbox, storing selections in `.factory/settings.json` and runtime values in `mastracode/web/.env` (API `:4111`, Vite `:5173`) (`mastracode/web/README.md:15-34`).

| GitHub App setting | Integrated mode | Split UI mode |
|---|---|---|
| Homepage URL | `http://localhost:5873` | `http://localhost:5173` |
| Callback URL | `http://localhost:5873/auth/github/callback` | `http://localhost:5173/auth/github/callback` |
| Setup URL | `http://localhost:5873/auth/github/callback` | `http://localhost:5173/auth/github/callback` |

Required app permissions: **Contents**, **Issues**, **Pull requests** read/write, **Metadata** read-only; `GITHUB_APP_ID`, `GITHUB_APP_PRIVATE_KEY`, `GITHUB_APP_CLIENT_ID`, `GITHUB_APP_CLIENT_SECRET`, `GITHUB_APP_SLUG`, `GITHUB_APP_WEBHOOK_SECRET` in `mastracode/web/.env` (`mastracode/web/README.md:38-66`).

## Code SDK (`@mastra/code-sdk`) and TUI
```ts
import { mountAgentControllerOnMastra } from '@mastra/code-sdk';
const { mastra, controller } = await mountAgentControllerOnMastra({
  cwd: process.cwd(),
});
```
(`mastracode/sdk/README.md:15-25`). The SDK also defines the experimental plugin background-execution contract (`backgroundTools.enabled` + per-tool `background: { enabled, defaultDisposition: 'foreground', maxRetries }`, `context.background.adopt({ completion, cancel })` before `execute()` returns) and the ACP server (`mastracode --acp`, `acpMain()` from `@mastra/code-sdk/acp/index`, newline-delimited JSON-RPC over stdio, `/skill/<name>` via `available_commands_update`) (`mastracode/sdk/README.md:27-100`).

TUI (`mastracode/tui/README.md:3-30):
```bash
npm install -g mastracode
cd your-project
mastracode
```
Node.js 22.19.0+; first launch runs the onboarding wizard (provider, model packs, tool-call approval); `/setup` repeats it.

## Scaffolder (`create-factory`)
```bash
npx create-factory@latest
npx create-factory@latest -- --no-platform
npx create-factory@latest --help
```
Default setup provisions Mastra platform resources; `--no-platform` self-hosts; requires Node.js 22.13.0+ (`mastracode/mastra-factory/README.md:9-40`).

## Factory product telemetry
Event contract (`mastracode/factory/README.md:125-149`):

| Property | Meaning |
|---|---|
| `activity` | `page_view` or `interaction` |
| `page` | bounded category (`work`, `review`, `settings`, ...); never a URL |
| `platform_user_id`, `platform_org_id` | opaque IDs from authenticated platform account |
| `platform_project_id` | `MASTRA_PROJECT_ID`, when configured |
| `platform_hosted` | whether nonempty `MASTRA_DEPLOYMENT_ID` is present |
| `deployment_id`, `platform_region` | `MASTRA_DEPLOYMENT_ID`, `MASTRA_PLATFORM_REGION` |
| `schema_version` | `1` |

Person ID `factory:platform:<user ID>`; opt-out `MASTRA_TELEMETRY_DISABLED=true` (`1`/`true`/`yes`, case/whitespace-insensitive); interaction events throttled to once per minute per browser app and 60/minute/account/org per server process; no names, emails, tokens, prompts, URLs, replay, or anonymous browser identity (`mastracode/factory/README.md:139-149`).

Implementation (`mastracode/factory/src/telemetry.ts:12-52`):
```typescript
export function isFactoryTelemetryEnabled(providerName: string | undefined): boolean {
  return (
    providerName === 'mastra-studio' &&
    !['1', 'true', 'yes'].includes(process.env.MASTRA_TELEMETRY_DISABLED?.trim().toLowerCase() ?? '')
  );
}
```
`captureFactoryWebActivity(activity, actor)` emits `factory_web_activity` via `posthog-node` (`host: 'https://us.posthog.com'`, `flushAt: 1`, `disableGeoip: true`), best-effort `try/catch`. Browser-safe vocabulary (`mastracode/factory/src/telemetry-types.ts:3-23`): `FACTORY_WEB_PAGES` = `onboarding, work, review, overview, attention, activity, rules, audit, knowledge, settings, slack_connection, workspace, thread, supervisor, new_session, new_factory`; `FactoryWebActivity { activity: 'page_view' | 'interaction'; page: <union> }`.

Route (`mastracode/factory/src/routes/telemetry.ts:30-70`): `POST /web/telemetry/activity` with `bodyLimit({ maxSize: 512 })`, strict zod `{ activity, page }`; returns `401` unauthenticated, `403` foreign `Origin`, `415` non-JSON, `400` bad payload, `204` when disabled or over the per-account 60/minute budget (10k-key map with expired-bucket eviction).

Boot/request timing helper (`mastracode/factory/src/timing.ts:1-33`): `timedPhase(phase, fn)` always writes `[factory:timing] <phase> <ms>ms` to stderr; `timedAboveThreshold(phase, thresholdMs, fn)` writes `[factory:timing] slow <phase> <ms>ms` only over threshold.

## Observability core (`@mastra/observability`)
```typescript
import { Mastra } from '@mastra/core';
import { Observability, MastraStorageExporter, MastraPlatformExporter } from '@mastra/observability';

export const mastra = new Mastra({
  observability: new Observability({
    configs: {
      default: {
        serviceName: 'my-app',
        exporters: [new MastraStorageExporter(), new MastraPlatformExporter()],
      },
    },
  }),
});
```
(`observability/mastra/README.md:14-24`). Instruments agent runs, model generations, tool/MCP calls, processors, workflow runs/steps; each instance has its own service name, exporters, sampling, and span processors; metrics (duration, status, model/cache tokens) are auto-derived; logs inherit trace/span IDs with cardinality filtering (`observability/mastra/README.md:28-36`).

`ObservabilityInstanceConfig` (`observability/mastra/src/config.ts:70-170`):

| Field | Type / meaning |
|---|---|
| `name` | instance key in registry |
| `serviceName` | required tracing service name |
| `sampling` | `always` (default) \| `never` \| `ratio { probability: 0..1 }` \| `custom { sampler }` |
| `exporters` | `ObservabilityExporter[]` |
| `bridge` | `ObservabilityBridge` (e.g. OTel context extraction) |
| `spanOutputProcessors` | `SpanOutputProcessor[]` |
| `includeInternalSpans` | show Mastra-internal spans |
| `excludeSpanTypes` | `SpanType[]`, e.g. `[SpanType.MODEL_CHUNK, SpanType.MODEL_STEP]` |
| `spanFilter` | `(span: AnyExportedSpan) => boolean`, runs after `excludeSpanTypes`/processors |
| `requestContextKeys` | RequestContext keys (dot notation) extracted as span metadata |
| `serializationOptions` | `maxStringLength`, `maxDepth`, `maxArrayLength`, `maxObjectKeys` |
| `cardinality` | `{ blockedLabels?, blockUUIDs? }` |
| `logging` | `{ enabled? (default true), level?: debug\|info\|warn\|error\|fatal (default warn) }` |

Registry (`observability/mastra/src/config.ts:172-230`): `ObservabilityRegistryConfig { default?: { enabled? } (deprecated), configs?: Record<string, config | ObservabilityInstance>, configSelector?, sensitiveDataFilter?: boolean | SensitiveDataFilterOptions (default true) }`. `new Observability(config)` validates with zod (`OBSERVABILITY_INVALID_CONFIG` / `OBSERVABILITY_INVALID_INSTANCE_CONFIG`) and auto-appends `SensitiveDataFilter` last unless disabled or already present (`observability/mastra/src/default.ts:90-160`).

Composable per-call options (`observability/mastra/src/tracing-options.ts:10-31`):
```typescript
import { buildTracingOptions } from '@mastra/observability';
import { withLangfusePrompt } from '@mastra/langfuse';
tracingOptions: buildTracingOptions(withLangfusePrompt(prompt))
```

Bus (`observability/mastra/src/bus/observability-bus.ts:1-60`): `ObservabilityBus.registerExporter/unregisterExporter/getExporters`; routes each `ObservabilityEvent` via `routeToHandler`/`routeDropToHandler`; tracing spans are deep-cleaned at construction, log/metric/score/feedback payloads are `deepClean`-bounded pre-fan-out.

Exporters: `MastraStorageExporter` (persist to Mastra storage for Studio) and `MastraPlatformExporter` (send to Mastra Platform); legacy `DefaultExporter` (`name = 'mastra-default-observability-exporter'`, defaults `maxBatchSize 1000`, `maxBufferSize 10000`, `maxBatchWaitMs 5000ms`, `maxRetries 4`, `retryDelayMs 500ms`, `strategy 'auto'`) is deprecated in favor of `MastraStorageExporter` (`observability/mastra/src/exporters/default.ts:30-110`).

`SensitiveDataFilter` (`observability/mastra/src/span_processors/sensitive-data-filter.ts:30-75`): `SensitiveDataFilterOptions { sensitiveFields?, redactionToken? (default "[REDACTED]"), redactionStyle?: 'full' | 'partial' | 'indexed' }`; indexed redaction is per-trace, LRU over 1000 traces × 1000 values/trace.

## Observability adapters
Each adapter follows the same `new Observability({ configs: { <name>: { serviceName, exporters: [...] } } })` shape:

```typescript
// OTel bridge: real OTEL spans + trace hierarchy
bridge: new OtelBridge()
// OTel exporter: any OTel-compatible backend via OTEL_EXPORTER_OTLP_* env
exporters: [new OtelExporter({ provider: { dash0: {} } })]
// PostHog (requires POSTHOG_API_KEY)
exporters: [new PosthogExporter()]
// Sentry (OTel semantic conventions, zero-config)
exporters: [new SentryExporter()]
```
(`observability/otel-bridge/README.md:12-26`, `observability/otel-exporter/README.md:14-28`, `observability/posthog/README.md:12-26`, `observability/sentry/README.md:12-26`). Additional same-shape vendor packages in this chunk: `arize`, `arthur`, `braintrust`, `datadog`, `deepeval`, `laminar`, `langfuse`, `langsmith` (each with `README.md` + `package.json` under `observability/<vendor>/`).

## Truncation note
The chunk marks long files truncated; the following were cut and are only summarized from their headers/README excerpts, not their full bodies: `mastracode/factory/README.md` (601 lines), `mastracode/factory/src/auth.ts` (940 lines), `mastracode/factory/src/factory.ts` (1632 lines), `mastracode/factory/src/integrations/github/*` (notably `integration.ts`, `routes.ts`, `rules.ts`), `mastracode/sdk/README.md` (285 lines), `observability/mastra/src/default.ts` (539 lines), `observability/mastra/src/exporters/default.ts` (644 lines), `observability/mastra/src/exporters/mastra-platform.ts` (928 lines), `observability/langsmith/src/tracing.ts` (475 lines), and `observability/posthog/src/tracing.ts` (802 lines).

**Covers:** `mastracode/README.md`, `mastracode/AGENTS.md`, `mastracode/factory/README.md`, `mastracode/factory/src/telemetry-types.ts`, `mastracode/factory/src/telemetry.ts`, `mastracode/factory/src/timing.ts`, `mastracode/factory/src/routes/telemetry.ts`, `mastracode/factory-ui/README.md`, `mastracode/web/README.md`, `mastracode/sdk/README.md`, `mastracode/tui/README.md`, `mastracode/mastra-factory/README.md`, `observability/mastra/README.md`, `observability/mastra/src/config.ts`, `observability/mastra/src/default.ts`, `observability/mastra/src/tracing-options.ts`, `observability/mastra/src/bus/observability-bus.ts`, `observability/mastra/src/exporters/default.ts`, `observability/mastra/src/span_processors/sensitive-data-filter.ts`, `observability/otel-bridge/README.md`, `observability/otel-exporter/README.md`, `observability/posthog/README.md`, `observability/sentry/README.md`, vendor READMEs under `observability/{arize,arthur,braintrust,datadog,deepeval,laminar,langfuse,langsmith}/`
