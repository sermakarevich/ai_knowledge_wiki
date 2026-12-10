---
type: index
title: apache/airflow
description: Folder index for the apache/airflow research distill — summary, digest, wiki pages, and source links.
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-10-10T06:04:29Z
sources:
  - id: original
    resource: https://github.com/apache/airflow
  - id: local-copy
    resource: source/source.md
tags: [workflow-orchestration, airflow, data-pipelines, task-sdk]
---

# apache/airflow

Apache Airflow (v3.4.0) is a platform to programmatically author, schedule, and monitor batch workflows as code. This folder distills the repo into a fast summary, a verbatim digest, and 18 wiki pages covering core runtime, SDKs, providers, deploy surfaces, and contributor engineering.

## How to work through this

1. Start with [summary](summary.md) (~2 min) for the overview, architecture, and key files.
2. Then read [digest](digest.md) (~10 min) for the section-by-section verbatim key points.
3. Then go deep into the wiki pages in order for full detail with file:line evidence.

## Read This Folder

- [summary](summary.md) — technical analysis of apache/airflow.
- [digest](digest.md) — verbatim digest of all wiki key points.
- [explainer](explainer.md) — plain-language explainer.
- [critical_thinking](critical_thinking.md) — critical analysis.
- [questions](questions.md) — retrieval practice questions (Q1–Q18).
- [x_post](x_post.md) — the draft post for X about this source.

## Wiki

| Page | Covers |
|---|---|
| [01](wiki/01-overview.md) | Platform overview, DAG-as-code model, static-workflow focus, XCom/idempotency opinions |
| [02](wiki/02-airflow-core-and-airflow-ctl.md) | airflow-core scheduler/executor/API runtime and remote airflow-ctl CLI |
| [03](wiki/03-task-sdk.md) | Task SDK authoring namespace, Supervisor/Task-Runner isolation, Execution-API client |
| [04](wiki/04-providers.md) | Performance DAG harness and 90+ provider packages, lifecycle and review guards |
| [05](wiki/05-providers-registry-docs.md) | Provider summary docs and searchable Registry site |
| [06](wiki/06-chart-and-clients.md) | Helm chart for Kubernetes deploys and OpenAPI-generated API clients |
| [07](wiki/07-go-sdk-and-java-sdk.md) | Go and Java non-Python task SDK runtimes over the coordinator protocol |
| [08](wiki/08-ts-sdk-and-top-level.md) | TypeScript SDK authoring/bundling and repo top-level config files |
| [09](wiki/09-kubernetes-manifests.md) | KubernetesExecutor lang-SDK system-test harness and pod/artifact staging |
| [10](wiki/10-docker-stack.md) | Docker build context staging and reference image build/extend docs |
| [11](wiki/11-docker-tests-and-docs.md) | Docker image verification suites and versioned docs publishing |
| [12](wiki/12-dev-tooling.md) | dev/ release/Breeze tooling and devel-common docs-build/test utilities |
| [13](wiki/13-scripts-and-shared.md) | scripts/ CI automation and shared vendored airflow_shared libraries |
| [14](wiki/14-devcontainer-and-github-ci.md) | Devcontainers plus GitHub ownership, issue/PR, and CI workflow machinery |
| [15](wiki/15-ctl-e2e-tests.md) | airflow-ctl-tests CLI suite and airflow-e2e-tests deployment suite |
| [16](wiki/16-constraints-and-dependency-management.md) | Pinned dependency constraints plus dependency/schema/test/merge engineering |
| [17](wiki/17-agent-config.md) | Agent skills and apache-magpie overrides for contributors |
| [18](wiki/18-generated-placeholders.md) | empty/ mount point and generated/ machine-written staging output |

## Original Source

- Upstream: [apache/airflow](https://github.com/apache/airflow)
- Local copy: [source/source.md](source/source.md)
