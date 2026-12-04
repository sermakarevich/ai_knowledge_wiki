> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Overview
**In one sentence:** Restate is a distributed durable-execution platform that provides resilient building blocks for agents, workflows, orchestration, event processing, and async tasks.
## Key points
- Restate is described as "the simplest way to build resilient applications" (`README.md:25`) and "Building resilient applications made easy!" (`README.md:15`).
- Restate provides "a distributed durable version of your everyday building blocks" for Durable AI Agents, Workflows-as-Code, Microservice Orchestration, Event Processing, Async Tasks, and stateful actors/state machines (`README.md:27`, `01-overview.md:29-34`).
- The entry path is the Quickstart ("up and running within 2 minutes") plus the Tour of Restate for the most important features (`01-overview.md:40-41`).
- Five SDKs are supported: TypeScript, Java and Kotlin, Python, Go, and Rust (`01-overview.md:49-53`).
- Pre-built server and CLI binaries are offered for MacOS and Linux, with Homebrew, npx, npm, Docker, and release-page installs (`01-overview.md:59-60`, `01-overview.md:67-102`).
- Six core primitives are Reliable Execution, Reliable Communication, Durable Promises and Timers, Consistent State, Suspending User Code, and Observability & Introspection (`01-overview.md:116-125`).
- Restate follows Semantic Versioning with automatic data migration on `x.y` to `x.(y+1)` upgrades, plus per-SDK version matrices (`01-overview.md:131-141`).
---
## Purpose and positioning
Restate positions itself with the tagline (`01-overview.md:15`):
> Restate - Building resilient applications made easy!
and the summary line (`01-overview.md:25`):
> [Restate](https://restate.dev) is the simplest way to build resilient applications.
It provides (`01-overview.md:27`):
> Restate provides a distributed durable version of your everyday building blocks, letting you build a wide range of use cases:
| Use case | Target link in chunk |
|---|---|
| Durable AI Agents | https://github.com/restatedev/ai-examples (`01-overview.md:29`) |
| Workflows-as-Code | https://docs.restate.dev/use-cases/workflows (`01-overview.md:30`) |
| Microservice Orchestration | https://docs.restate.dev/use-cases/microservice-orchestration (`01-overview.md:31`) |
| Event Processing | https://docs.restate.dev/use-cases/event-processing (`01-overview.md:32`) |
| Async Tasks | https://docs.restate.dev/use-cases/async-tasks (`01-overview.md:33`) |
| Agents, Stateful Actors, state machines, and much more | https://github.com/restatedev/examples (`01-overview.md:34`) |
## Get started
Ordered steps given verbatim (`01-overview.md:40-41`):
1. 🏎 [Follow the Quickstart](https://docs.restate.dev/get_started/quickstart) to get Restate up and running within 2 minutes!
2. 💡 [The Tour of Restate](https://docs.restate.dev/get_started/tour) walks you through the most important features of Restate.
## SDKs
Supported SDKs listed verbatim (`01-overview.md:47-53`):
> Restate supports the following SDKs:
| SDK | Repository link in chunk |
|---|---|
| Typescript | https://github.com/restatedev/sdk-typescript (`01-overview.md:49`) |
| Java and Kotlin | https://github.com/restatedev/sdk-java (`01-overview.md:50`) |
| Python | https://github.com/restatedev/sdk-python (`01-overview.md:51`) |
| Go | https://github.com/restatedev/sdk-go (`01-overview.md:52`) |
| Rust | https://github.com/restatedev/sdk-rust (`01-overview.md:53`) |
## Install
Pre-built binaries statement verbatim (`01-overview.md:59-61`):
> We offer pre-built binaries of the CLI and the server for MacOS and Linux.
> Have a look at the [Quickstart](https://docs.restate.dev/get_started/quickstart) or [installation instructions in the docs](https://docs.restate.dev/develop/local_dev).
### Install the server
| Method | Exact command (`01-overview.md:67-81`) |
|---|---|
| Homebrew | `brew install restatedev/tap/restate-server` |
| npx | `npx @restatedev/restate-server` |
| Docker | `docker run --rm -p 8080:8080 -p 9070:9070 -p 9071:9071 --add-host=host.docker.internal:host-gateway docker.restate.dev/restatedev/restate:latest` |
Exposed Docker ports in the verbatim command are `8080:8080`, `9070:9070`, `9071:9071` (`01-overview.md:79-80`).
### Install the CLI
| Method | Exact command (`01-overview.md:87-99`) |
|---|---|
| Homebrew | `brew install restatedev/tap/restate` |
| npm | `npm install --global @restatedev/restate` |
| npx | `npx @restatedev/restate` |
Alternative source verbatim (`01-overview.md:102`):
> You can also download the binaries from the [release page](https://github.com/restatedev/restate/releases) or our [download page](https://docs.restate.dev/installation#download-binaries).
## Community
Channels listed verbatim (`01-overview.md:108-112`):
| Channel | Link in chunk |
|---|---|
| Discord / Slack help and feedback | https://discord.gg/skW3AZ6uGd, Slack invite (`01-overview.md:108`) |
| Documentation | https://docs.restate.dev (`01-overview.md:109`) |
| Twitter updates | https://twitter.com/restatedev (`01-overview.md:110`) |
| GitHub issues (feature / bug) | https://github.com/restatedev/restate/issues (`01-overview.md:111`) |
| GitHub org | https://github.com/restatedev (`01-overview.md:112`) |
## Core primitives
Intro line verbatim (`01-overview.md:118`):
> The basic primitives Restate offers to simplify application development are the following:
- **Reliable Execution**: "Restate guarantees code runs to completion. Failures result in retries that use the Durable Execution mechanism to recover partial progress and prevent re-executing completed steps." (`01-overview.md:120`)
- **Reliable Communication**: "Services communicate with exactly-once semantics: whether it's request-response, one-way messages, or scheduled tasks. Restate reliably delivers messages and uses Durable Execution to ensure no losses or duplicates can happen." (`01-overview.md:121`)
- **Durable Promises and Timers**: "Register Promises/Futures and timers in Restate to make them resilient to failures (e.g. sleep, webhooks, timers). Restate can recover them across failures, processes, and time." (`01-overview.md:122`)
- **Consistent State**: "Implement stateful entities with isolated K/V state per entity. Restate persists the K/V state updates together with the execution progress to ensure consistent state. Restate attaches the K/V state to the request on invocation, and writes it back upon completion." (`01-overview.md:123`)
- **Suspending User Code**: "long-running code suspends when awaiting on a Promise/Future and resumes when that promise is resolved." (`01-overview.md:124`)
- **Observability & Introspection**: "Restate includes a UI and CLI to inspect the state of your application across services and invocations. Restate automatically generates Open Telemetry traces for the interactions between handlers." (`01-overview.md:125`)
## Versions and local build
- Versioning: "Restate follows Semantic Versioning." (`01-overview.md:131`)
- Upgrade guarantee verbatim (`01-overview.md:133`):
> You can safely upgrade from a Restate `x.y` to `x.(y+1)` release without performing any manual data migration, as Restate performs an automatic data migration for you.
- SDK compatibility is deferred to "the supported version matrix in the respective READMEs" for Java/Kotlin, TypeScript, Go, Python, and Rust SDKs (`01-overview.md:135-141`).
- Local build instruction verbatim (`01-overview.md:147`):
> In order to build Restate locally [follow the build instructions](https://github.com/restatedev/restate/blob/main/docs/dev/local-development.md#building-restate).
## Macro components (repo map)
Top-level component list given verbatim in the chunk (`01-overview.md:149-171`):
`.cargo/`, `.config/`, `.github/`, `benchmarks/`, `charts/`, `cli/`, `crates/`, `docker/`, `docs/`, `lite/`, `monitoring/`, `npm/`, `release-notes/`, `scripts/`, `server/`, `service-protocol/`, `tools/`, `util/`, `workspace-hack/`, `top-level-files/` (`01-overview.md:151-170`).
No truncated files are noted in this chunk.
**Covers:** `README.md` (repo tagline, use cases, quickstart/tour, SDKs, server/CLI install, community, core primitives, versions) and top-level macro-component listing under `Macro components` (`01-overview.md:1-171`)
