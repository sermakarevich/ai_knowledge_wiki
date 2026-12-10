> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Overview
**In one sentence:** Temporal is a durable execution platform whose server executes Workflow units of application logic in a resilient manner with automatic handling of intermittent failures and retries.
## Key points
- Temporal is a durable execution platform for building scalable applications without sacrificing productivity or reliability (`README.md:33`).
- The Temporal server executes units of application logic called Workflows in a resilient manner that automatically handles intermittent failures and retries failed operations (`README.md:34`).
- Temporal originated as a fork of Uber's Cadence and is developed by Temporal Technologies, a startup by the creators of Cadence (`README.md:36-37`).
- This repository contains the source code of the Temporal server; Workflows, Activities and Workers are implemented with one of the supported languages (`README.md:82`).
- Local development starts a pre-built image with all dependencies via `brew install temporal` then `temporal server start-dev` (`README.md:48-49`).
- Samples are run from the `samples-go` / `samples-java` repos (including HelloWorld scenarios) against the local server, with different sample sets per language (`README.md:58-59`).
- The running server is operated via Temporal CLI (`temporal operator namespace list`, `temporal workflow list`) and inspected via the Temporal Web UI at `http://localhost:8233` (`README.md:68-70`, `README.md:76`).
---
## Introduction
Temporal is a durable execution platform that enables developers to build scalable applications without sacrificing productivity or reliability (`README.md:33`). The server-side execution model is:

> The Temporal server executes units of application logic called Workflows in a resilient manner that automatically handles intermittent failures, and retries failed operations (`README.md:34`).

Provenance stated verbatim in the chunk (`README.md:36-37`):

> Temporal is a mature technology that originated as a fork of Uber's Cadence. It is developed by [Temporal Technologies](https://temporal.io/), a startup by the creators of Cadence.

## Getting started
### Download and start the server locally
Execute the following commands to start a pre-built image along with all the dependencies (`README.md:45`):

```bash
brew install temporal
temporal server start-dev
```

Further installation options are in the Temporal CLI documentation (`README.md:52`).

### Run the samples
Clone or download samples for Go or Java and run them with the local Temporal server (`README.md:58`). HelloWorld-type scenarios plus more advanced ones are available, with currently different sample sets between Go and Java (`README.md:59`).

### Use the CLI
Use Temporal CLI to interact with the running Temporal server (`README.md:65`):

```bash
temporal operator namespace list
temporal workflow list
```

### Use the Temporal Web UI
Try the Temporal Web UI by opening `http://localhost:8233` for viewing sample workflows executing on Temporal (`README.md:76`).

## Repository and macro-component layout
This repository contains the source code of the Temporal server (`README.md:82`):

> To implement Workflows, Activities and Workers, use one of the [supported languages](https://docs.temporal.io/dev-guide/) (`README.md:82`).

Top-level macro components enumerated verbatim (`README.md:86-106`):

| Directory / group | Role in layout |
|---|---|
| `.claude/`, `.cursor/` | Agent/editor assistant configuration |
| `.github/` | CI workflows and repo automation |
| `api/`, `proto/` | Public API surface and protobuf contracts |
| `chasm/` | Durable state-component framework |
| `client/` | Server-side client handling |
| `cmd/` | Server binary entrypoints and bootstrap |
| `common/` | Shared libraries and utilities |
| `config/` | Static and dynamic configuration |
| `develop/`, `docker/` | Local-development helpers and container setup |
| `docs/` | Operator and developer guides |
| `nexusworkflowref/` | Nexus cross-namespace workflow references |
| `schema/` | Database schemas and migrations |
| `service/` | Core server services (frontend, history, matching, worker) |
| `temporal/` | Top-level server package wiring |
| `temporaltest/`, `tests/` | Test server framework and integration suites |
| `tools/` | Admin, migration, and operator tooling |
| `top-level-files/` | Root build files, license, and repo entry points |

No files were noted as truncated in this chunk, so no contents were guessed beyond what is listed above.

**Covers:** `README.md` (platform definition, provenance, getting-started commands, repository statement), repo-root macro-component listing (`.claude/`, `.cursor/`, `.github/`, `api/`, `chasm/`, `client/`, `cmd/`, `common/`, `config/`, `develop/`, `docker/`, `docs/`, `nexusworkflowref/`, `proto/`, `schema/`, `service/`, `temporal/`, `temporaltest/`, `tests/`, `tools/`, `top-level-files/`)
