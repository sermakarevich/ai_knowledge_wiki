PDF: https://github.com/restatedev/restate (repo source; no PDF snapshot copied)
# restatedev/restate
Source: https://github.com/restatedev/restate
Kind: repo
Fetched: 2026-10-10T05:12:28.784599+00:00
Tool: git-clone
Research-Target: ~/ai/knowledge/research_topics/multi_agent_systems/research/2026-10-10
Topic: multi_agent_systems

# restatedev/restate

Commit: 752283ec6600c45ed8a60c97d132508c5a45f3af

## README

[![Documentation](https://img.shields.io/badge/doc-reference-blue)](https://docs.restate.dev)
[![Examples](https://img.shields.io/badge/view-examples-blue)](https://github.com/restatedev/examples)
[![Discord](https://img.shields.io/discord/1128210118216007792?logo=discord)](https://discord.gg/skW3AZ6uGd)
[![Slack](https://img.shields.io/badge/Slack-4A154B?logo=slack&logoColor=fff)](https://join.slack.com/t/restatecommunity/shared_invite/zt-2v9gl005c-WBpr167o5XJZI1l7HWKImA)
[![Twitter](https://img.shields.io/twitter/follow/restatedev.svg?style=social&label=Follow)](https://x.com/intent/follow?screen_name=restatedev)



# Restate - Building resilient applications made easy!

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://restate.dev/use-cases-dark.png">
    <source media="(prefers-color-scheme: light)" srcset="https://restate.dev/use-cases-light.png">
    <img alt="Restate overview" src="https://restate.dev/use-cases-light.png" width="100%">
  </picture>
</p>

[Restate](https://restate.dev) is the simplest way to build resilient applications.

Restate provides a distributed durable version of your everyday building blocks, letting you build a wide range of use cases:

* [Durable AI Agents](https://github.com/restatedev/ai-examples)
* [Workflows-as-Code](https://docs.restate.dev/use-cases/workflows)
* [Microservice Orchestration](https://docs.restate.dev/use-cases/microservice-orchestration)
* [Event Processing](https://docs.restate.dev/use-cases/event-processing)
* [Async Tasks](https://docs.restate.dev/use-cases/async-tasks)
* [Agents, Stateful Actors, state machines, and much more](https://github.com/restatedev/examples)



## Get started with Restate

1. 🏎 [Follow the Quickstart](https://docs.restate.dev/get_started/quickstart) to get Restate up and running within 2 minutes!
1. 💡 [The Tour of Restate](https://docs.restate.dev/get_started/tour) walks you through the most important features of Restate.



## SDKs

Restate supports the following SDKs:

* [Typescript](https://github.com/restatedev/sdk-typescript)
* [Java and Kotlin](https://github.com/restatedev/sdk-java)
* [Python](https://github.com/restatedev/sdk-python)
* [Go](https://github.com/restatedev/sdk-go)
* [Rust](https://github.com/restatedev/sdk-rust)



## Install

We offer pre-built binaries of the CLI and the server for MacOS and Linux.

Have a look at the [Quickstart](https://docs.restate.dev/get_started/quickstart) or [installation instructions in the docs](https://docs.restate.dev/develop/local_dev). 



### Install the server

Install via Homebrew:
```bash
brew install restatedev/tap/restate-server
```

Run via npx:
```bash
npx @restatedev/restate-server
```

Run via docker:
```bash
docker run --rm -p 8080:8080 -p 9070:9070 -p 9071:9071 \
    --add-host=host.docker.internal:host-gateway docker.restate.dev/restatedev/restate:latest
```



### Install the CLI

Install via Homebrew:
```bash
brew install restatedev/tap/restate
```

Install via npm:
```bash
npm install --global @restatedev/restate
```

Run via npx:
```bash
npx @restatedev/restate
```

You can also download the binaries from the [release page](https://github.com/restatedev/restate/releases) or our [download page](https://docs.restate.dev/installation#download-binaries).



## Community

* 🤗️ Join our online community on [Discord](https://discord.gg/skW3AZ6uGd) or [Slack](https://join.slack.com/t/restatecommunity/shared_invite/zt-2v9gl005c-WBpr167o5XJZI1l7HWKImA) for help, sharing feedback and talking to the community.
* 📖 [Check out our documentation](https://docs.restate.dev) to get started quickly!
* 📣 [Follow us on Twitter](https://twitter.com/restatedev) for staying up to date.
* 🙋 [Create a GitHub issue](https://github.com/restatedev/restate/issues) for requesting a new feature or reporting a problem.
* 🏠 [Visit our GitHub org](https://github.com/restatedev) for exploring other repositories.



## Core primitives

The basic primitives Restate offers to simplify application development are the following:

* **Reliable Execution**: Restate guarantees code runs to completion. Failures result in retries that use the [Durable Execution mechanism](https://docs.restate.dev/concepts/durable_execution) to recover partial progress and prevent re-executing completed steps.
* **Reliable Communication**: Services communicate with exactly-once semantics: whether it's [request-response, one-way messages, or scheduled tasks](https://docs.restate.dev/concepts/invocations). Restate reliably delivers messages and uses Durable Execution to ensure no losses or duplicates can happen.
* **Durable Promises and Timers**: Register Promises/Futures and timers in Restate to make them resilient to failures (e.g. sleep, webhooks, timers). Restate can recover them across failures, processes, and time.
* **Consistent State**: Implement [stateful entities](https://docs.restate.dev/concepts/services) with isolated K/V state per entity. Restate persists the K/V state updates together with the execution progress to ensure consistent state. Restate attaches the K/V state to the request on invocation, and writes it back upon completion. This is particularly efficient for FaaS deployments (stateful serverless, yay!).
* **Suspending User Code**: long-running code suspends when awaiting on a Promise/Future and resumes when that promise is resolved. This is particularly useful in combination with serverless deployments.
* **Observability & Introspection**: Restate includes a UI and CLI to inspect the [state of your application](https://docs.restate.dev/services/introspection) across services and invocations. Restate automatically generates Open Telemetry traces for the interactions between handlers.



## Versions

Restate follows [Semantic Versioning](https://semver.org/).

You can safely upgrade from a Restate `x.y` to `x.(y+1)` release without performing any manual data migration, as Restate performs an automatic data migration for you.

For SDK compatibility, refer to the supported version matrix in the respective READMEs:

* [Restate Java/Kotlin SDK](https://github.com/restatedev/sdk-java#versions)
* [Restate TypeScript SDK](https://github.com/restatedev/sdk-typescript#versions)
* [Restate Go SDK](https://github.com/restatedev/sdk-go#versions)
* [Restate Python SDK](https://github.com/restatedev/sdk-python#versions)
* [Restate Rust SDK](https://github.com/restatedev/sdk-rust#versions)



### Building Restate locally

In order to build Restate locally [follow the build instructions](https://github.com/restatedev/restate/blob/main/docs/dev/local-development.md#building-restate).

## Cargo.toml

```
[workspace]
members = [
    "cli",
    "crates/*",
    "util/*",
    "crates/core/derive",
    "crates/encoding/derive",
    "crates/codederror/derive",
    "server",
    "lite",
    "benchmarks",
    "tools/bifrost-benchpress",
    "tools/logserver-bench",
    "tools/pp-bench",
    "tools/mock-service-endpoint",
    "tools/restate-doctor",
    "tools/restatectl",
    "tools/service-protocol-wireshark-dissector",
    "tools/xtask",
    "workspace-hack",
]
default-members = [
    "cli",
    "util/*",
    "crates/*",
    "crates/core/derive",
    "crates/codederror/derive",
    "server",
    "tools/restate-doctor",
    "tools/restatectl"
]
resolver = "2"

[workspace.package]
version = "1.8.0-rc.2"
authors = ["restate.dev"]
edition = "2024"
rust-version = "1.98.1"
license = "BUSL-1.1"
repository = "https://github.com/restatedev/restate"
homepage = "https://github.com/restatedev/restate"
description = "Restate makes distributed applications easy!"

[workspace.dependencies]
# Own crates
codederror = { path = "crates/codederror" }
mock-service-endpoint = { path = "tools/mock-service-endpoint" }
restate-admin = { path = "crates/admin" }
restate-admin-rest-model = { path = "crates/admin-rest-model" }
restate-base64-util = { path = "crates/base64-util" }
restate-bifrost = { path = "crates/bifrost" }
restate-cli-util = { path = "crates/cli-util" }
restate-clock = { path = "crates/clock" }
restate-cloud-tunnel-client = { path = "crates/cloud-tunnel-client" }
restate-core = { path = "crates/core" }
restate-core-derive = { path = "crates/core/derive" }
restate-encoding = { path = "crates/encoding" }
restate-errors = { path = "crates/errors" }
restate-fs-util = { path = "crates/fs-util" }
restate-futures-util = { path = "crates/futures-util" }
restate-hyper-uds = { path = "crates/hyper-uds" }
restate-ingress-http = { path = "crates/ingress-http" }
restate-ingress-kafka = { path = "crates/ingress-kafka" }
restate-invoker-impl = { path = "crates/invoker-impl" }
restate-local-cluster-runner = { path = "crates/local-cluster-runner" }
restate-log-server = { path = "crates/log-server" }
restate-log-server-grpc = { path = "crates/log-server-grpc" }
restate-memory = { path = "crates/memory" }
restate-metadata-providers = { path = "crates/metadata-providers" }
restate-metadata-server = { path = "crates/metadata-server" }
restate-metadata-server-grpc = { path = "crates/metadata-server-grpc" }
restate-metadata-store = { path = "crates/metadata-store" }
restate-node = { path = "crates/node" }
restate-object-store-util = { path = "crates/object-store-util" }
restate-partition-store = { path = "crates/partition-store" }
restate-platform = { path = "crates/platform" }
restate-rocksdb = { path = "crates/rocksdb" }
restate-serde-util = { path = "crates/serde-util" }
restate-server = { path = "server" }
restate-lite = { path = "lite" }
restate-service-client = { path = "crates/service-client" }
restate-service-protocol = { path = "crates/service-protocol" }
restate-service-protocol-v4 = { path = "crates/service-protocol-v4" }
restate-storage-api = { path = "crates/storage-api" }
restate-storage-query-datafusion = { path = "crates/storage-query-datafusion" }
restate-sharding = { path = "crates/sharding" }
restate-util-bytecount = { path = "util/bytecount" }
restate-util-random = { path = "util/random" }
restate-util-string = { path = "util/string" }
restate-util-time = { path = "util/time" }
restate-test-util = { path = "crates/test-util" }
restate-timer = { path = "crates/timer" }
restate-timer-queue = { path = "crates/timer-queue" }
restate-tracing = { path = "crates/tracing" }
restate-tracing-instrumentation = { path = "crates/tracing-instrumentation" }
restate-types = { path = "crates/types" }
restate-utoipa = { path = "crates/utoipa" }
restate-vqueues = { path = "crates/vqueues" }
restate-wal-protocol = { path = "crates/wal-protocol" }
restate-worker = { path = "crates/worker" }
restate-worker-api = { path = "crates/worker-api" }
restate-ingestion-client = { path = "crates/ingestion-client" }
restate-limiter = { path = "crates/limiter" }

# this workspace-hack package is overridden by a patch below to use workspace-hack subdir when building in this repo
# outside this repo, the crates.io restate-workspace-hack (an empty package) will be used instead
restate-workspace-hack = "0.0.1"

# External crates
adaptive-timeout = { version = "0.0.1-alpha.4" }
ahash = "0.8.12"
anyhow = "1"
arc-swap = "1.9"
arrayvec = { version = "0.7" }
arrow = { version = "59.3.0", default-features = false }
assert2 = "0.4.1"
async-channel = "2.5.0"
async-trait = "0.1.89"
aws-config = "1.11.0"
aws-credential-types = "1.3.0"
aws-msk-iam-sasl-signer = "1.0.0"
aws-sdk-dynamodb = { version = "1.123.0", default-features = false, features = ["behavior-version-latest", "rt-tokio", "default-https-client"] }
aws-smithy-async = { version = "1.3.0", default-features = false }
aws-smithy-runtime-api = { version = "1.15.0", features = ["client", "http-1x"] }
aws-smithy-types = { version = "1.6.2", features = ["http-body-1-x"] }
aws-sigv4 = { version = "1.5" }
axum = { version = "0.8.8", default-features = false }
base64 = "0.23.1"
bilrost = { version = "0.1016.1", default-features = false, features = ["std", "auto-optimize", "derive"] }
bitflags = { version = "2.10.0" }
bm25 = { version = "2.3.2" }
bs58 = { version = "0.5.1" }
bytes = { version = "1.11", features = ["serde"] }
bytes-utils = "0.1.4"
bytesize = { version = "2.3.1" }
bytestring = { version = "1.5", features = ["serde"] }
chrono = { version = "0.4.42", default-features = false, features = ["clock"] }
chrono-humanize = { version = "0.2.3" }
ciborium = { version = "0.2.2" }
clap = { version = "4", default-features = false }
clap-verbosity-flag = { version = "3.0.4" }
clap_complete = { version = "4.5" }
cling = { version = "0.1.3", default-features = false, features = ["derive"] }
comfy-table = { version = "8.0.0", features = ["custom_styling"] }
compact_str = { version = "0.10.0", default-features = false }
const_format = "0.2.35"
criterion = "0.8.2"
crossterm = { version = "0.29.0" }
dashmap = { version = "6" }
datafusion = { version = "55.1.0", default-features = false, features = [
    "crypto_expressions",
    "encoding_expressions",
    "nested_expressions",
    "regex_expressions",
    "unicode_expressions",
    "recursive_protection",
] }
datafusion-functions-json = { version = "0.55.2" }
datafusion-proto = { version = "55.1.0", default-features = false }
derive_builder = "0.20.2"
derive_more = { version = "2.1.1", default-features = false }
dialoguer = { version = "0.12.0" }
downcast-rs = { version = "2.0.2" }
enum-map = { version = "3.1.0" }
enumset = { version = "1.1.10" }
etcd-client = { version = "0.20.0" }
flexbuffers = { version = "25.12.19" }
futures = "0.3.31"
futures-util = "0.3.31"
gardal = { version = "0.0.1-alpha.9" }
generic-array = { version = "1.4.1" }
google-cloud-auth = { version = "1.16", features = ["idtoken"] }
googletest = { version = "0.10", features = ["anyhow"] }
hashbrown = { version = "0.17.1" }
slotmap = { version = "1" }
hostname = { version = "0.4.2" }
http = "1.4.0"
http-body = "1.0.1"
http-body-util = "0.1.3"
http-serde = { version = "2.1.1" }
humantime = "2.3.0"
hyper = { version = "1.11", default-features = false }
hyper-rustls = { version = "0.27.7", default-features = false, features = [
    "http1",
    "http2",
    "ring",
    "native-tokio",
    "tls12",
    "logging",
] }
hyper-util = { version = "0.1" }
indexmap = "2.12"
itertools = "0.15.0"
jiff = "0.2.17"
jsonptr = "0.8.2"
jsonschema = { version = "0.56.0", default-features = false }
jsonwebtoken = { version = "11.1.0", features = ["aws_lc_rs"] }
metrics = { version = "0.24" }
metrics-exporter-prometheus = { version = "0.18.1", default-features = false, features = [
    "async-runtime",
] }
moka = "0.12.12"
mockall = { version = "0.15.0" }
num-traits = { version = "0.2.19" }
num_cpus = { version = "1.17.0" }
object_store = { version = "0.14.2", features = 

... (truncated, 5805 more characters)
```

## Top-level layout

- .cargo/ (dir, 1 files, ~66 lines)
- .config/ (dir, 2 files, ~28 lines)
- .dockerignore (~6 lines)
- .github/ (dir, 18 files, ~2474 lines)
- .gitignore (~31 lines)
- .ignore (~31 lines)
- .watchmanconfig (~3 lines)
- AGENTS.md (~84 lines)
- benchmarks/ (dir, 5 files, ~535 lines)
- buf.lock (~2 lines)
- buf.yaml (~8 lines)
- Cargo.lock (~12406 lines)
- Cargo.toml (~379 lines)
- charts/ (dir, 11 files, ~542 lines)
- CLAUDE.md (~84 lines)
- cli/ (dir, 108 files, ~21265 lines)
- clippy.toml (~8 lines)
- crates/ (dir, 1096 files, ~300420 lines)
- deny.toml (~114 lines)
- dist-workspace.toml (~84 lines)
- docker/ (dir, 7 files, ~393 lines)
- docs/ (dir, 12 files, ~1571 lines)
- justfile (~235 lines)
- LICENSE (~120 lines)
- lite/ (dir, 5 files, ~644 lines)
- monitoring/ (dir, 7 files, ~8516 lines)
- npm/ (dir, 11 files, ~318 lines)
- README.md (~129 lines)
- release-notes/ (dir, 15 files, ~4184 lines)
- rust-toolchain.toml (~4 lines)
- scripts/ (dir, 15 files, ~683 lines)
- server/ (dir, 14 files, ~2943 lines)
- service-protocol/ (dir, 4 files, ~1184 lines)
- tools/ (dir, 132 files, ~22580 lines)
- util/ (dir, 17 files, ~4135 lines)
- workspace-hack/ (dir, 4 files, ~416 lines)

