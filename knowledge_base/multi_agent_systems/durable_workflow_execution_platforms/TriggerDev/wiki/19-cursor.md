> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# .cursor
**In one sentence:** The `.cursor` directory configures the Cursor editor/assistant with a slop-removal command, a Linear MCP server, and always-applied or scoped rules for monorepo commands, migrations, OTEL metrics, repo layout, webapp conventions, task authoring, and tests.
## Key points
- Provides a `deslop` command that diffs against `main` and strips AI-generated slop (extra comments, abnormal defensive checks/`try/catch`, `any` casts, inconsistent style) with a 1–3 sentence report (`.cursor/commands/deslop.md:11-19`).
- Configures one MCP server, `linear`, at `https://mcp.linear.app/mcp` (`.cursor/mcp.json:3-5`).
- Defines monorepo command execution via root `pnpm run ...` with `pnpm run dev --filter webapp`, plus `cd`-into-package test runs including single-file runs (`.cursor/rules/executing-commands.mdc:8-22`).
- Encodes OTEL low-cardinality metric rules (allowed enums/booleans/bounded codes/shard IDs; forbidden UUIDs/IDs, unbounded integers, timestamps, free-form strings) with BAD/GOOD `counter.add` examples and a Prometheus name-mapping table (`.cursor/rules/otel-metrics.mdc:9-30`).
- Documents the Remix 2.17.4 + Express webapp stack, Prisma 6.14.0 database client, `@trigger.dev/core` subpath-import rule, `@internal/run-engine`, `@trigger.dev/redis-worker`, `env.server.ts` env access, service/configuration test separation, and legacy vs 2.0 run-engine direction (`.cursor/rules/webapp.mdc:7-27`).
- Mandates `task`-only authoring from `@trigger.dev/sdk` (never `@trigger.dev/sdk/v3` or `client.defineJob`), exported tasks with unique `id` and `run`, plus `retry`, `queue.concurrencyLimit`, `machine.preset`, `maxDuration`, lifecycle hooks, `schedules.task`, `schemaTask`, and `tasks`/`batch` trigger patterns (`.cursor/rules/writing-tasks.mdc:11-70`).
- Delegates migrations, repo structure, and test authoring to `ai/references` guides via thin pointer rules (`migrations.md`, `repo.md`, `tests.md`) with `alwaysApply` flags (`.cursor/rules/migrations.mdc:3-6`, `.cursor/rules/repo.mdc:1-5`, `.cursor/rules/writing-tests.mdc:1-5`).
---
## Commands
Covers `deslop` cleanup command (`.cursor/commands/deslop.md:1-11`).

Verbatim excerpt (`.cursor/commands/deslop.md:1-11`):
```
# Remove AI code slop

Check the diff against main, and remove all AI generated slop introduced in this branch.

This includes:
- Extra comments that a human wouldn't add or is inconsistent with the rest of the file
- Extra defensive checks or try/catch blocks that are abnormal for that area of the codebase (especially if called by trusted / validated codepaths)
- Casts to any to get around type issues
- Any other style that is inconsistent with the file

Report at the end with only a 1-3 sentence summary of what you changed
```

## MCP configuration
Covers Linear MCP endpoint (`.cursor/mcp.json:1-8`).

Verbatim excerpt (`.cursor/mcp.json:1-8`):
```json
{
  "mcpServers": {
    "linear": {
      "url": "https://mcp.linear.app/mcp"
    }
  }
}
```

## Rules — executing-commands
Covers how to run commands in the monorepo (`.cursor/rules/executing-commands.mdc:1-25`).

Frontmatter (`.cursor/rules/executing-commands.mdc:1-5`):
```
---
description: how to run commands in the monorepo
globs:
alwaysApply: true
---
```

Verbatim guidance (`.cursor/rules/executing-commands.mdc:8-22`):
```
Almost all commands in the monorepo should be executed when `pnpm run ...` from the root of the monorepo. For example, running tests for the `@internal/run-engine` internal package:

pnpm run dev --filter webapp
```
Single-file test pattern (`.cursor/rules/executing-commands.mdc:14-22`):
```
cd apps/webapp
pnpm run test --run
```
```
cd internal-packages/run-engine
pnpm run test ./src/engine/tests/ttl.test.ts --run
```

## Rules — migrations and repo/tests pointers
Covers thin delegation rules (`.cursor/rules/migrations.mdc:1-7`, `.cursor/rules/repo.mdc:1-6`, `.cursor/rules/writing-tests.mdc:1-6`).

| Rule file | `description` | `alwaysApply` | Delegates to |
|---|---|---|---|
| `.cursor/rules/migrations.mdc:1-6` | how to create and apply database migrations | `false` | `ai/references/migrations.md` |
| `.cursor/rules/repo.mdc:1-5` | understanding the structure of the monorepo | `true` | `ai/references/repo.md` |
| `.cursor/rules/writing-tests.mdc:1-5` | How to write tests in the monorepo | `true` | `ai/references/tests.md` |

Verbatim lines:
- `Follow our [migrations.md](mdc:ai/references/migrations.md) guide for how to create and apply database migrations.` (`.cursor/rules/migrations.mdc:6`)
- `We've documented the structure of our monorepo here: [repo.md](mdc:ai/references/repo.md)` (`.cursor/rules/repo.mdc:5`)
- `Follow our [tests.md](mdc:ai/references/tests.md) guide for how to write tests in the monorepo.` (`.cursor/rules/writing-tests.mdc:5`)

## Rules — otel-metrics
Covers low-cardinality OTEL guidance for `**/*.ts` (`.cursor/rules/otel-metrics.mdc:1-10`).

Allowed vs forbidden attributes (`.cursor/rules/otel-metrics.mdc:17-27`):

| Use | Attributes |
|---|---|
| DO use low-cardinality | `environment_type` (PRODUCTION, STAGING, DEVELOPMENT, PREVIEW); booleans `hasFailures`, `streaming`, `success`; bounded error codes; bounded shard IDs e.g. 0–15 |
| DO NOT use high-cardinality | `envId`, `userId`, `runId`, `projectId`, `organizationId`; `itemCount`, `batchSize`, `retryCount`; `createdAt`, `startTime`; `errorMessage`, `taskName`, `queueName` |

Verbatim example (`.cursor/rules/otel-metrics.mdc:31-43`):
```typescript
// BAD - High cardinality
this.counter.add(1, {
  envId: options.environmentId,        // UUID - unbounded
  itemCount: options.runCount,         // Integer - unbounded
});

// GOOD - Low cardinality
this.counter.add(1, {
  environment_type: options.environmentType,  // Enum - 4 values
  streaming: true,                            // Boolean - 2 values
});
```

Prometheus naming table, verbatim (`.cursor/rules/otel-metrics.mdc:45-54`):

| OTel Metric Name | Unit | Prometheus Name |
|------------------|------|-----------------|
| `my_duration_ms` | `ms` | `my_duration_ms_milliseconds` |
| `my_counter` | counter | `my_counter_total` |
| `items_inserted` | counter | `items_inserted_inserts_total` |
| `batch_size` | histogram | `batch_size_items_bucket` |

Reference implementation noted is `internal-packages/schedule-engine/src/engine/index.ts`, and risks listed are memory bloat (Axiom, Prometheus), slow queries/dashboard timeouts, per-series cost, and data loss/crashes at scale (`.cursor/rules/otel-metrics.mdc:58-66`).

## Rules — webapp
Covers Remix webapp subsystems, env/test conventions, engine history, and code locations (`.cursor/rules/webapp.mdc:1-41`).

Frontmatter (`.cursor/rules/webapp.mdc:1-5`):
```
---
description: Making updates to the main trigger.dev remix webapp
globs: apps/webapp/**/*.tsx,apps/webapp/**/*.ts
alwaysApply: false
---
```

Subsystems, verbatim (`.cursor/rules/webapp.mdc:7-13`):
- `@trigger.dev/database` exports a Prisma 6.14.0 client used for PostgreSQL; schema at `internal-packages/database/prisma/schema.prisma`
- `@trigger.dev/core` shared code plus Zod schemas; never import root `@trigger.dev/core`, use subpath exports in `packages/core/package.json`
- `@internal/run-engine` lifecycle for triggering and completing runs
- `@trigger.dev/redis-worker` custom Redis background job/worker system

Env and testing (`.cursor/rules/webapp.mdc:15-22`):
- Access env only via `env` export of `apps/webapp/app/env.server.ts`, never `process.env` directly
- Never import `env.server.ts` into tests directly or indirectly; test only `app/**/*.ts` files with options-injected configuration
- Example split: `app/services/realtimeClient.server.ts` (testable service) vs `app/services/realtimeClientGlobal.server.ts` (configuration); see `ai/references/tests.md`

Legacy vs 2.0 (`.cursor/rules/webapp.mdc:24-27`): prior logic spread across the codebase with no encapsulation is retroactively "Legacy run engine"; Run Engine 2.0 lives in `@internal/run-engine` and legacy code will be deprecated/removed.

Key locations listed (`.cursor/rules/webapp.mdc:29-41`): `app/routes/api.v1.tasks.$taskId.trigger.ts`, `app/routes/api.v1.tasks.batch.ts`, `app/db.server.ts`, `app/v3/runEngine.server.ts`, `app/v3/services/*_/*.server.ts`, `app/v3/eventRepository.server.ts` + `app/v3/otlpExporter.server.ts`, `app/routes/otel.v1.logs.ts` + `app/routes/otel.v1.traces.ts`, `app/v3/presenters/*_/*.server.ts`.

## Rules — writing-tasks
Covers Trigger.dev task authoring for `**/trigger/**/*.{ts,tsx,js,jsx}` (`.cursor/rules/writing-tasks.mdc:1-8`).

Frontmatter (`.cursor/rules/writing-tasks.mdc:1-5`):
```
---
globs: **/trigger/**/*.ts, **/trigger/**/*.tsx,**/trigger/**/*.js,**/trigger/**/*.jsx
description: Guidelines for writing Trigger.dev tasks
alwaysApply: false
---
```

Requirements, verbatim (`.cursor/rules/writing-tasks.mdc:13-17`):
1. `You MUST import from "@trigger.dev/sdk" (NEVER "@trigger.dev/sdk/v3")`
2. `You MUST NEVER use "client.defineJob"`
3. `YOU MUST "export" every task, including subtasks`
4. `If you are able to generate an example payload for a task, do so.`

Canonical pattern, verbatim (`.cursor/rules/writing-tasks.mdc:33-45`):
```ts
import { task } from "@trigger.dev/sdk";

//1. You need to export each task, even if it's a subtask
export const helloWorld = task({
  //2. Use a unique id for each task
  id: "hello-world",
  //3. The run function is the main function of the task
  run: async (payload: { message: string }) => {
    //4. Write your task code here. Code here runs for a long time, there are no timeouts
  },
});
```

Config excerpts present in the chunk (`.cursor/rules/writing-tasks.mdc:72-169`):
- `retry: { maxAttempts: 10, factor: 1.8, minTimeoutInMs: 500, maxTimeoutInMs: 30_000, randomize: false }`
- `queue: { concurrencyLimit: 1 }`
- `machine: { preset: "large-1x" }` with table below
- `maxDuration: 300`
- Lifecycle `init`, `cleanup`, `onStart`, `onSuccess`, `onFailure`, `handleError`, plus global hooks in `trigger.config.ts`

Machine table, verbatim (`.cursor/rules/writing-tasks.mdc:146-157`):

| Machine name | vCPU | Memory | Disk space |
| ------------------- | ---- | ------ | ---------- |
| micro | 0.25 | 0.25 | 10GB |
| small-1x (default) | 0.5 | 0.5 | 10GB |
| small-2x | 1 | 1 | 10GB |
| medium-1x | 1 | 2 | 10GB |
| medium-2x | 2 | 4 | 10GB |
| large-1x | 4 | 8 | 10GB |
| large-2x | 8 | 16 | 10GB |

Further patterns visible before truncation (`.cursor/rules/writing-tasks.mdc:174-260`): `schedules.task` with `payload.timestamp`, `payload.lastTimestamp`, `payload.timezone`, `payload.scheduleId`, `payload.externalId`, `payload.upcoming`; declarative `cron: "0 */2 * * *"` and `cron: { pattern: "0 5 * * *", timezone: "Asia/Tokyo" }`; imperative `schedules.create({ task, cron, deduplicationKey })`; `schemaTask({ id, schema: z.object(...), run })`; `tasks.trigger`, `tasks.batchTrigger`, `batch.trigger` with `TRIGGER_SECRET_KEY`.

Truncated file note: `.cursor/rules/writing-tasks.mdc` is 1248 lines but the chunk cuts off at `yourTask.trigger()` internals (`... (truncated, 20161 more characters)` at chunk line 660); contents beyond that point are not summarized here.

**Covers:** `.cursor/commands/deslop.md`, `.cursor/mcp.json`, `.cursor/rules/executing-commands.mdc`, `.cursor/rules/migrations.mdc`, `.cursor/rules/otel-metrics.mdc`, `.cursor/rules/repo.mdc`, `.cursor/rules/webapp.mdc`, `.cursor/rules/writing-tasks.mdc` (truncated), `.cursor/rules/writing-tests.mdc`
