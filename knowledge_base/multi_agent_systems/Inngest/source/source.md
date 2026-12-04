PDF: https://github.com/inngest/inngest (repo source; no PDF snapshot copied)
# inngest/inngest
Source: https://github.com/inngest/inngest
Kind: repo
Fetched: 2026-10-10T04:57:21.278444+00:00
Tool: git-clone
Research-Target: ~/ai/knowledge/research_topics/multi_agent_systems/research/2026-10-10
Topic: multi_agent_systems

# inngest/inngest

Commit: beb36b58874c689be6fb907ebdc3d9844330160f

## README

# [![Inngest](https://github.com/inngest/.github/raw/main/profile/github-readme-banner-2025-06-20.png)](https://www.inngest.com)

[![Latest release](https://img.shields.io/github/v/release/inngest/inngest?include_prereleases&sort=semver)](https://github.com/inngest/inngest/releases)
[![Test Status](https://img.shields.io/github/actions/workflow/status/inngest/inngest/go.yaml?branch=main&label=tests)](https://github.com/inngest/inngest/actions?query=branch%3Amain)
[![Discord](https://img.shields.io/discord/842170679536517141?label=discord)](https://www.inngest.com/discord)
[![Twitter Follow](https://img.shields.io/twitter/follow/inngest?style=social)](https://twitter.com/inngest)

[Inngest](https://www.inngest.com/?ref=github-inngest-readme)'s durable functions replace queues, state management, and scheduling to enable any developer to write reliable step functions faster without touching infrastructure.

1. Write durable functions using any of [**our language SDKs**](#sdks)
2. Run the [**Inngest Dev Server**](#getting-started) for a complete local development experience, with production parity.
3. Deploy your functions to your own infrastructure
4. Sync your application's functions with the [**Inngest Platform**](https://www.inngest.com/?ref=github-inngest-readme) or a [self-hosted Inngest server](#self-hosting).
5. Inngest invokes your functions securely via HTTPS whenever triggering events are received.



### An example durable function

Inngest Functions enable developers to run reliable background logic, from background jobs to complex workflows. An Inngest Function is composed of three key parts that provide robust support for retrying, scheduling, and coordinating complex sequences of operations:

- [**Triggers**](https://www.inngest.com/docs/features/events-triggers?ref=github-inngest-readme) - Events, Cron schedules or webhook events that trigger the function.
- [**Flow Control**](https://www.inngest.com/docs/guides/flow-control?ref=github-inngest-readme) - Configure how the function runs are enqueued and executed including concurrency, throttling, debouncing, rate limiting, and prioritization.
- [**Steps**](/docs/features/inngest-functions/steps-workflows?ref=github-inngest-readme) - Steps are fundamental building blocks of Inngest, turning your Inngest Functions into reliable workflows that can run for months and recover from failures.

Here is an example function that limits concurrency for each unique user id and performs two steps that will be retried on error:

```typescript
export default inngest.createFunction(
  {
    id: "import-product-images",
    concurrency: {
      key: "event.data.userId",
      limit: 10
    }
  },
  { event: "shop/product.imported" },
  async ({ event, step }) => {
    // Here goes the business logic
    // By wrapping code in steps, each will be retried automatically on failure
    const s3Urls = await step.run("copy-images-to-s3", async () => {
      return copyAllImagesToS3(event.data.imageURLs);
    });
    // You can include numerous steps in your function
    await step.run("resize-images", async () => {
      await resizer.bulk({ urls: s3Urls, quality: 0.9, maxWidth: 1024 });
    })
  };
);

// Elsewhere in your code (e.g. in your API endpoint):
await inngest.send({
  name: "shop/product.imported",
  data: {
    userId: "01J8G44701QYGE0DH65PZM8DPM",
    imageURLs: [
      "https://useruploads.acme.com/q2345678/1094.jpg",
      "https://useruploads.acme.com/q2345678/1095.jpg"
    ],
  },
});
```



## Getting started

Run the Inngest Dev Server using our CLI:

```
npx inngest-cli@latest dev
```

Open the Inngest Dev Server dashboard at http://localhost:8288:

![Screenshot of the Inngest dashboard served by the Inngest Dev Server](.github/assets/dashboard-screenshot-2024-09-23.png)

Follow our [Next.js](https://www.inngest.com/docs/getting-started/nextjs-quick-start?ref=github-inngest-readme), [Node.js](https://www.inngest.com/docs/getting-started/nodejs-quick-start?ref=github-inngest-readme) or [Python](https://www.inngest.com/docs/getting-started/python-quick-start?ref=github-inngest-readme) quick start guides.



### Cloud sandboxes in local development (experimental)

With a CLI and JavaScript SDK build that supports Cloud sandboxes, log in once,
then start the dev server from your project directory:

```sh
inngest login
inngest dev
```

Select a single existing Cloud development environment during login. Cloud
sandboxes require a paid plan; on other plans, sandbox requests are rejected with
a link to upgrade. The environment also needs a default VPC; branch-child
environments without a VPC are not supported. No deployed Cloud app is required.
To change environments, run `inngest login --force`.

Use `inngest.sandboxes` normally, or `step.sandbox` with `sandboxMiddleware`.
No sandbox token or signing key is needed in your local application. Set
`INNGEST_DEV` to your dev-server URL if it differs from the default.
Only sandbox REST requests go to Cloud; functions, events, and runs stay local.
The dev server uses your saved CLI login and refreshes credentials automatically.
Cloud credentials remain in the CLI's OS credential store. On headless machines,
`inngest login --insecure-storage` explicitly opts into private plaintext storage.
Cloud sandbox routes only accept local connections; use a local port forward
for remote development.

Sandboxes are real, billable Cloud resources. Stopping the dev
server does **not** destroy them. The Sandboxes page lists resources created
through this project's bridge and supports pause, resume, and explicit destroy.
Their IDs are saved under `~/.config/inngest/dev-sandboxes` (or
`INNGEST_CONFIG_DIR`) independently of `--persist`. Restart from the same project
directory with the same CLI environment selected to recover the list. Resources
created elsewhere remain accessible through the SDK or Cloud dashboard.

The bridge requires loopback access and the dev server's own UI origin. For a
remote dev server, use a local port forward; there is no public tunnel or sandbox
access to your app's localhost. After an ambiguous connection failure, inspect
the operation's state before repeating a command; the bridge does not retry it.



## SDKs

- **TypeScript / JavaScript** ([inngest-js](https://github.com/inngest/inngest-js)) - [Reference](https://www.inngest.com/docs/reference/typescript?ref=github-inngest-readme)
- **Python** ([inngest-py](https://github.com/inngest/inngest-py)) - [Reference](https://www.inngest.com/docs/reference/python?ref=github-inngest-readme)
- **Go** ([inngestgo](https://github.com/inngest/inngestgo)) - [Reference](https://pkg.go.dev/github.com/inngest/inngestgo)
- **Kotlin / Java** ([inngest-kt](https://github.com/inngest/inngest-kt))



## Project Architecture

To understand how self-hosting works, it's valuable to understand the architecture and system components at a high level. We'll take a look at a simplified architecture diagram and walk through the system.

<br />

<p align="center">
  <img src=".github/assets/architecture-2024-09-23.png" alt="System Architecture" width="660" />
</p>

- **Event API** - Receives events from SDKs via HTTP requests. Authenticates client requests via [Event Keys](https://www.inngest.com/docs/events/creating-an-event-key?ref=github-inngest-readme). The Event API publishes event payloads to an internal event stream.
- **Event stream** - Acts as buffer between the _Event API_ and the _Runner_.
- **Runner** - Consumes incoming events and performs several actions:
  - Scheduling of new “function runs” (aka jobs) given the event type, creating initial run state in the _State store_ database. Runs are added to queues given the function's flow control configuration.
  - Resume functions paused via [`waitForEvent`](https://www.inngest.com/docs/features/inngest-functions/steps-workflows/wait-for-event?ref=github-inngest-readme) with matching expressions.
  - Cancels running functions with matching [`cancelOn`](https://www.inngest.com/docs/features/inngest-functions/cancellation/cancel-on-events?ref=github-inngest-readme) expressions
  - Writes ingested events to a database for historical record and future replay.
- **Queue** - A multi-tenant aware, multi-tier queue designed for fairness and various [flow control](https://www.inngest.com/docs/guides/flow-control?ref=github-inngest-readme) methods (concurrency, throttling, prioritization, debouncing, rate limiting) and [batching](https://www.inngest.com/docs/guides/batching?ref=github-inngest-readme).
- **Executor** - Responsible for executing functions, from initial execution, step execution, writing incremental function run state to the _State store_, and retries after failures.
- **State store (database)** - Persists data for pending and ongoing function runs. Data includes initial triggering event(s), step output and step errors.
- **Database** - Persists system data and history including Apps, Functions, Events, Function run results.
- **API** - GraphQL and REST APIs for programmatic access and management of system resources.
- **Dashboard UI** - The UI to manage apps, functions and view function run history.

<br />



## Community

- [**Join our Discord community for support, to give us feedback, or chat with us**](https://www.inngest.com/discord).
- [Post a question or idea to our GitHub discussion board](https://github.com/orgs/inngest/discussions)
- [Read the documentation](https://www.inngest.com/docs?ref=github-inngest-readme)
- [Explore our public roadmap](http://roadmap.inngest.com/)
- [Follow us on Twitter](https://twitter.com/inngest)
- [Join our mailing list](https://www.inngest.com/mailing-list) for release notes and project updates



## Self-hosting

Self-hosting the Inngest server is possible and easy to get started with. Learn more about self-hosting Inngest in [our docs guide](https://www.inngest.com/docs/self-hosting?ref=github-inngest-readme).

## package.json

```
{
  "packageManager": "pnpm@10.18.2"
}

```

## go.mod

```
module github.com/inngest/inngest

go 1.26.4

require (
	connectrpc.com/connect v1.16.1
	cuelang.org/go v0.4.2
	github.com/99designs/gqlgen v0.17.27
	github.com/MauriceGit/skiplist v0.0.0-20211105230623-77f5c8d3e145
	github.com/VividCortex/ewma v1.2.0
	github.com/alicebob/miniredis/v2 v2.34.0
	github.com/andybalholm/brotli v1.2.0
	github.com/aws/aws-lambda-go v1.41.0
	github.com/aws/smithy-go v1.20.3
	github.com/cespare/xxhash/v2 v2.3.0
	github.com/charmbracelet/lipgloss v0.5.0
	github.com/coder/websocket v1.8.14
	github.com/coocood/freecache v1.2.3
	github.com/davecgh/go-spew v1.1.1
	github.com/dmarkham/enumer v1.5.8
	github.com/doug-martin/goqu/v9 v9.19.0
	github.com/dustinkirkland/golang-petname v0.0.0-20191129215211-8e5a1ed0cff0
	github.com/eko/gocache/lib/v4 v4.1.5
	github.com/eko/gocache/store/freecache/v4 v4.2.1
	github.com/eko/gocache/store/rueidis/v4 v4.1.5
	github.com/elliotchance/orderedmap/v3 v3.1.0
	github.com/fatih/structs v1.1.0
	github.com/felixge/httpsnoop v1.0.4
	github.com/getkin/kin-openapi v0.132.0
	github.com/getsentry/sentry-go v0.27.0
	github.com/go-chi/chi/v5 v5.3.1
	github.com/go-chi/cors v1.2.1
	github.com/gofrs/flock v0.12.1
	github.com/golang-jwt/jwt/v5 v5.3.0
	github.com/google/cel-go v0.27.0
	github.com/google/uuid v1.6.0
	github.com/gosimple/slug v1.12.0
	github.com/gowebpki/jcs v1.0.0
	github.com/graph-gophers/dataloader v5.0.0+incompatible
	github.com/grpc-ecosystem/grpc-gateway/v2 v2.28.0
	github.com/hashicorp/go-multierror v1.1.1
	github.com/inngest/expr v0.0.0-20260516032105-f2cf85864a0e
	github.com/inngest/go-httpstat v0.0.0-20250328150054-dfda91359d48
	github.com/inngest/inngestgo v0.16.5
	github.com/jackc/pgx/v5 v5.9.2
	github.com/jinzhu/copier v0.3.5
	github.com/jonboulle/clockwork v0.5.0
	github.com/karlseguin/ccache/v2 v2.0.8
	github.com/karlseguin/ccache/v3 v3.0.6
	github.com/knadh/koanf/parsers/json v1.0.0
	github.com/knadh/koanf/parsers/yaml v1.1.0
	github.com/knadh/koanf/providers/env v1.1.0
	github.com/knadh/koanf/providers/file v1.2.0
	github.com/knadh/koanf/v2 v2.2.2
	github.com/lib/pq v1.10.9
	github.com/liushuangls/go-anthropic/v2 v2.12.2
	github.com/lmittmann/tint v1.1.0
	github.com/mattn/go-isatty v0.0.20
	github.com/mitchellh/go-homedir v1.1.0
	github.com/moby/moby/api v1.54.1
	github.com/modelcontextprotocol/go-sdk v1.4.1
	github.com/nats-io/nats.go v1.37.0
	github.com/oklog/ulid/v2 v2.1.1
	github.com/pkg/errors v0.9.1
	github.com/pquerna/cachecontrol v0.2.0
	github.com/pressly/goose/v3 v3.27.0
	github.com/prometheus/client_golang v1.17.0
	github.com/prometheus/common v0.45.0
	github.com/redis/rueidis v1.0.68
	github.com/robfig/cron/v3 v3.0.1
	github.com/sashabaranov/go-openai v1.35.6
	github.com/sebdah/goldie/v2 v2.8.0
	github.com/shirou/gopsutil v3.21.11+incompatible
	github.com/sourcegraph/conc v0.3.0
	github.com/spf13/viper v1.10.1
	github.com/sqlc-dev/pqtype v0.3.0
	github.com/stretchr/testify v1.11.1
	github.com/testcontainers/testcontainers-go v0.42.0
	github.com/twmb/franz-go v1.18.1
	github.com/urfave/cli/v3 v3.3.8
	github.com/valyala/fastjson v1.6.4
	github.com/vektah/gqlparser/v2 v2.5.15
	github.com/xhit/go-str2duration/v2 v2.1.0
	github.com/zalando/go-keyring v0.2.8
	go.opentelemetry.io/collector/pdata v1.36.0
	go.opentelemetry.io/otel v1.43.0
	go.opentelemetry.io/otel/exporters/jaeger v1.17.0
	go.opentelemetry.io/otel/exporters/otlp/otlpmetric/otlpmetricgrpc v1.43.0
	go.opentelemetry.io/otel/exporters/otlp/otlptrace v1.43.0
	go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptracegrpc v1.43.0
	go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptracehttp v1.43.0
	go.opentelemetry.io/otel/exporters/prometheus v0.44.0
	go.opentelemetry.io/otel/exporters/stdout/stdoutmetric v1.28.0
	go.opentelemetry.io/otel/exporters/stdout/stdouttrace v1.28.0
	go.opentelemetry.io/otel/log v0.13.0
	go.opentelemetry.io/otel/metric v1.43.0
	go.opentelemetry.io/otel/sdk v1.43.0
	go.opentelemetry.io/otel/sdk/log v0.13.0
	go.opentelemetry.io/otel/sdk/metric v1.43.0
	go.opentelemetry.io/otel/trace v1.43.0
	go.opentelemetry.io/proto/otlp v1.10.0
	go.uber.org/goleak v1.3.0
	gocloud.dev v0.40.0
	gocloud.dev/pubsub/natspubsub v0.25.0
	golang.org/x/mod v0.36.0
	golang.org/x/oauth2 v0.36.0
	golang.org/x/sync v0.21.0
	gonum.org/v1/gonum v0.17.0
	google.golang.org/genproto/googleapis/api v0.0.0-20260414002931-afd174a4e478
	google.golang.org/genproto/googleapis/rpc v0.0.0-20260414002931-afd174a4e478
	google.golang.org/grpc v1.82.1
	google.golang.org/protobuf v1.36.11
	lukechampine.com/frand v1.5.1
	modernc.org/sqlite v1.46.1
)

require (
	cel.dev/expr v0.25.1 // indirect
	cloud.google.com/go/auth v0.8.1 // indirect
	cloud.google.com/go/auth/oauth2adapt v0.2.4 // indirect
	cloud.google.com/go/compute/metadata v0.9.0 // indirect
	cloud.google.com/go/iam v1.1.13 // indirect
	cloud.google.com/go/pubsub v1.41.0 // indirect
	dario.cat/mergo v1.0.2 // indirect
	github.com/Azure/go-ansiterm v0.0.0-20250102033503-faa5f7b0171c // indirect
	github.com/DataDog/zstd v1.5.7 // indirect
	github.com/Microsoft/go-winio v0.6.2 // indirect
	github.com/RaduBerinde/axisds v0.1.0 // indirect
	github.com/RaduBerinde/btreemap v0.0.0-20250419174037-3d62b7205d54 // indirect
	github.com/Songmu/gotesplit v0.4.0 // indirect
	github.com/agnivade/levenshtein v1.1.1 // indirect
	github.com/alicebob/gopher-json v0.0.0-20230218143504-906a9b012302 // indirect
	github.com/antlr4-go/antlr/v4 v4.13.1 // indirect
	github.com/aws/aws-sdk-go v1.55.5 // indirect
	github.com/aws/aws-sdk-go-v2 v1.30.3 // indirect
	github.com/aws/aws-sdk-go-v2/config v1.27.27 // indirect
	github.com/aws/aws-sdk-go-v2/credentials v1.17.27 // indirect
	github.com/aws/aws-sdk-go-v2/feature/ec2/imds v1.16.11 // indirect
	github.com/aws/aws-sdk-go-v2/internal/configsources v1.3.15 // indirect
	github.com/aws/aws-sdk-go-v2/internal/endpoints/v2 v2.6.15 // indirect
	github.com/aws/aws-sdk-go-v2/internal/ini v1.8.0 // indirect
	github.com/aws/aws-sdk-go-v2/service/internal/accept-encoding v1.11.3 // indirect
	github.com/aws/aws-sdk-go-v2/service/internal/presigned-url v1.11.17 // indirect
	github.com/aws/aws-sdk-go-v2/service/sns v1.31.3 // indirect
	github.com/aws/aws-sdk-go-v2/service/sqs v1.34.3 // indirect
	github.com/aws/aws-sdk-go-v2/service/sso v1.22.4 // indirect
	github.com/aws/aws-sdk-go-v2/service/ssooidc v1.26.4 // indirect
	github.com/aws/aws-sdk-go-v2/service/sts v1.30.3 // indirect
	github.com/beorn7/perks v1.0.1 // indirect
	github.com/cenkalti/backoff/v4 v4.3.0 // indirect
	github.com/cenkalti/backoff/v5 v5.0.3 // indirect
	github.com/cockroachdb/apd/v2 v2.0.2 // indirect
	github.com/cockroachdb/crlib v0.0.0-20241112164430-1264a2edc35b // indirect
	github.com/cockroachdb/errors v1.11.3 // indirect
	github.com/cockroachdb/logtags v0.0.0-20230118201751-21c54148d20b // indirect
	github.com/cockroachdb/pebble/v2 v2.1.4 // indirect
	github.com/cockroachdb/redact v1.1.5 // indirect
	github.com/cockroachdb/swiss v0.0.0-20251224182025-b0f6560f979b // indirect
	github.com/cockroachdb/tokenbucket v0.0.0-20230807174530-cc333fc44b06 // indirect
	github.com/containerd/errdefs v1.0.0 // indirect
	github.com/containerd/errdefs/pkg v0.3.0 // indirect
	github.com/containerd/log v0.1.0 // indirect
	github.com/containerd/platforms v0.2.1 // indirect
	github.com/cpuguy83/dockercfg v0.3.2 // indirect
	github.com/cpuguy83/go-md2man/v2 v2.0.4 // indirect
	github.com/danieljoos/wincred v1.2.3 // indirect
	github.com/distribution/reference v0.6.0 // indirect
	github.com/docker/go-connections v0.6.0 // indirect
	github.com/docker/go-units v0.5.0 // indirect
	github.com/dustin/go-humanize v1.0.1 // indirect
	github.com/ebitengine/purego v0.10.0 // indirect
	github.com/emicklei/proto v1.6.15 // indirect
	github.com/fsnotify/fsnotify v1.9.0 // indirect
	github.com/go-logr/logr v1.4.3 // indirect
	github.com/go-logr/stdr v1.2.2 // indirect
	github.com/go-ole/go-ole v1.2.6 // indirect
	github.com/go-openapi/jsonpointer v0.21.0 // indirect
	github.com/go-openapi/swag v0.23.0 // indirect
	githu

... (truncated, 6532 more characters)
```

## Top-level layout

- .devcontainer/ (dir, 2 files, ~65 lines)
- .envrc (~1 lines)
- .gitattributes (~10 lines)
- .github/ (dir, 27 files, ~2219 lines)
- .gitignore (~40 lines)
- .gitmodules (~4 lines)
- .golangci.json (~80 lines)
- .goreleaser.yml (~132 lines)
- .ignore (~7 lines)
- .tool-versions (~2 lines)
- .vscode/ (dir, 1 files, ~16 lines)
- AGENTS.md (~80 lines)
- api.test (~0 lines)
- bin/ (dir, 1 files, ~0 lines)
- buf.gen.yaml (~8 lines)
- buf.yaml (~9 lines)
- CHANGELOG.md (~1787 lines)
- CLAUDE.md (~80 lines)
- cliff.toml (~125 lines)
- cmd/ (dir, 66 files, ~10125 lines)
- CODEOWNERS (~8 lines)
- Dockerfile (~14 lines)
- Dockerfile.goreleaser (~4 lines)
- docs/ (dir, 62 files, ~18243 lines)
- flake.lock (~78 lines)
- flake.nix (~116 lines)
- go.mod (~303 lines)
- go.sum (~1743 lines)
- install.sh (~310 lines)
- internal/ (dir, 1 files, ~14 lines)
- LICENSE.md (~579 lines)
- Makefile (~124 lines)
- npm/ (dir, 9 files, ~1245 lines)
- package.json (~3 lines)
- pkg/ (dir, 1139 files, ~336962 lines)
- pnpm-lock.yaml (~9 lines)
- proto/ (dir, 82 files, ~60745 lines)
- README.md (~179 lines)
- schema.json (~254 lines)
- scripts/ (dir, 8 files, ~314 lines)
- SECURITY.md (~13 lines)
- sqlc.yaml (~320 lines)
- TESTING.md (~18 lines)
- tests/ (dir, 119 files, ~29761 lines)
- tests.sh (~93 lines)
- tmp/ (dir, 1 files, ~0 lines)
- tools/ (dir, 26 files, ~4282 lines)
- tools.go (~10 lines)
- tygo.yaml (~35 lines)
- ui/ (dir, 1540 files, ~185428 lines)
- vendor/ (dir, 5001 files, ~1565248 lines)

