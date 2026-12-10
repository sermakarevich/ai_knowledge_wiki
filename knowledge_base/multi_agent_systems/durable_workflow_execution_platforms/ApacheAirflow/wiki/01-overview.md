[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Overview
**In one sentence:** Apache Airflow is a platform to programmatically author, schedule, and monitor workflows (DAGs) executed by a scheduler over workers with dependencies, CLI tooling, and a UI for visualization and troubleshooting.
## Key points
- Airflow is a platform to programmatically author, schedule, and monitor workflows, defined as code so they are maintainable, versionable, testable, and collaborative (README.md:53, README.md:55).
- Users author workflows (DAGs) that orchestrate tasks; the scheduler executes tasks on an array of workers while following specified dependencies (README.md:57).
- Rich command line utilities support complex surgeries on DAGs, and the UI visualizes production pipelines, monitors progress, and troubleshoots issues (README.md:57).
- Project focus is mostly static, slowly changing workflows where DAG structure is similar run to run, clarifying unit of work and continuity; peers include Luigi, Oozie, and Azkaban (README.md:95).
- Beyond data pipelines, Airflow orchestrates ML workflows (training, retraining, evaluation, deployment) and agentic/LLM workloads (data prep, tool calls, model invocation, evaluation) rather than acting as the agent itself (README.md:97).
- Tasks should ideally be idempotent and should not pass large data between tasks; tasks pass metadata via XCom, and high-volume work should delegate to external services (README.md:99).
- Airflow is not a streaming solution but is often used to process real-time data by pulling data off streams in batches (README.md:101).
---
## Purpose and orchestration model
> `[Apache Airflow](https://airflow.apache.org/docs/apache-airflow/stable/) (or simply Airflow) is a platform to programmatically author, schedule, and monitor workflows.` (README.md:53)
> `When workflows are defined as code, they become more maintainable, versionable, testable, and collaborative.` (README.md:55)
> `Use Airflow to author workflows (Dags) that orchestrate tasks. The Airflow scheduler executes your tasks on an array of workers while following the specified dependencies. Rich command line utilities make performing complex surgeries on Dags a snap. The rich user interface makes it easy to visualize pipelines running in production, monitor progress, and troubleshoot issues when needed.` (README.md:57)

## Project focus
Airflow works best with workflows that are mostly static and slowly changing; similar DAG structure from run to run clarifies the unit of work and continuity (README.md:95). Similar projects are Luigi, Oozie, and Azkaban (README.md:95). Common use is data processing with two opinions: tasks should ideally be idempotent and should not pass large quantities of data task-to-task (metadata via XCom instead), delegating high-volume data-intensive work to external specialized services (README.md:99). It is not a streaming solution, but often processes real-time data by pulling off streams in batches (README.md:101). ML/AI orchestration (training, retraining, evaluation, deployment; AI-pipeline steps such as data prep, tool calls, model invocation, evaluation) is an established use, supported by a growing AI & ML provider ecosystem, not a new direction (README.md:97).

## Principles
- **Dynamic**: `Pipelines are defined in code, enabling dynamic dag generation and parameterization.` (README.md:107)
- **Extensible**: `The Airflow framework includes a wide range of built-in operators and can be extended to fit your needs.` (README.md:108)
- **Flexible**: `Airflow leverages the [**Jinja**](https://jinja.palletsprojects.com) templating engine, allowing rich customizations.` (README.md:109)

## Requirements
`Apache Airflow is tested with:` (README.md:116):

| | Main version (dev) | Stable version (3.3.2) | Deprecate version (2.11.2) |
|---|---|---|---|
| Python | 3.11, 3.12, 3.13, 3.14 | 3.10, 3.11, 3.12, 3.13, 3.14 | 3.10, 3.11, 3.12 |
| Platform | AMD64/ARM64 | AMD64/ARM64 | AMD64/ARM64(\*) |
| Kubernetes | 1.31, 1.32, 1.33, 1.34, 1.35, 1.36, 1.37 | 1.30, 1.31, 1.32, 1.33, 1.34, 1.35 | 1.26, 1.27, 1.28, 1.29, 1.30 |
| PostgreSQL | 14, 15, 16, 17, 18 | 14, 15, 16, 17, 18 | 12, 13, 14, 15, 16 |
| MySQL | 8.0, 8.4, Innovation | 8.0, 8.4, Innovation | 8.0, Innovation |
| SQLite | 3.15.0+ | 3.15.0+ | 3.15.0+ |

Notes, verbatim: `\* Experimental` (README.md:127); `MariaDB is not tested/recommended.` (README.md:129); `SQLite is used in Airflow tests. Do not use it in production.` with recommendation to use latest stable SQLite for local development (README.md:131-132); Airflow runs on POSIX-compliant OSes, regularly tested on modern Linux distros and recent macOS, and on Windows only via WSL2 or Linux Containers, with Windows support tracked via issue `#10388` but not high priority (README.md:134-138). The chunk cuts the Windows-support sentence mid-phrase at `You should only use Linux-based distros a` (README.md:138), so the remainder is not covered here.

## Layout map (macro components)
The chunk enumerates the repo's macro-component groupings used for the wiki split (README.md:140-158):

- `.agents-and-.apache-magpie-overrides/` (README.md:142)
- `.devcontainer-and-.github/` (README.md:142)
- `airflow-core-and-airflow-ctl/` (README.md:143)
- `airflow-ctl-tests-and-airflow-e2e-tests/` (README.md:144)
- `chart-and-clients/` (README.md:145)
- `constraints-and-contributing-docs/` (README.md:146)
- `dev-and-devel-common/` (README.md:147)
- `docker-context-files-and-docker-stack-docs/` (README.md:148)
- `docker-tests-and-docs/` (README.md:149)
- `empty-and-generated/` (README.md:150)
- `go-sdk-and-java-sdk/` (README.md:151)
- `kubernetes-tests-and-manifests/` (README.md:152)
- `performance-and-providers/` (README.md:153)
- `providers-summary-docs-and-registry/` (README.md:154)
- `scripts-and-shared/` (README.md:155)
- `task-sdk-and-task-sdk-integration-tests/` (README.md:156)
- `ts-sdk-and-top-level-files/` (README.md:157)

**Covers:** README.md (purpose, project focus, principles, requirements table); repo top-level layout map as enumerated in the chunk
