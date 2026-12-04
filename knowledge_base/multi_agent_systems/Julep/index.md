---
type: index
title: julep-ai/julep
description: "Julep v3 is a durable agent framework that compiles define-by-construction Python flows into frozen, content-hashed IR executed on Temporal/DBOS with capability gates, MCP-surface checks, and derived observability."
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-10-08T10:45:59Z
sources:
  - id: original
    resource: https://github.com/julep-ai/julep
  - id: local-copy
    resource: source/source.md
tags: [durable-agents, temporal, agent-framework, mcp]
---

# julep-ai/julep

Julep builds AI agents as composable, durable dataflows that crash and resume, retry safely, and explain every step. Python `@flow` definitions compile to frozen wire-format IR with capability and MCP-surface gates, then run on Temporal/DBOS/local backends with keyless dry-runs. This folder holds the summary, digest, wiki pages, and study aids for that repository.

## How to work through this

1. Read the [summary](summary.md) (about 2 minutes) for the problem, architecture, and verdict.
2. Read the [digest](digest.md) (about 10 minutes) for the key points of each wiki page.
3. Open the wiki pages below for the details, then use [questions](questions.md) and [critical thinking](critical_thinking.md) to check understanding.

## Read This Folder

- [Summary](summary.md)
- [Digest](digest.md)
- [Explainer](explainer.md)
- [Critical thinking](critical_thinking.md)
- [Questions](questions.md)
- [X post](x_post.md) — the draft post for X about this source.

## Wiki

| Page | Covers |
|---|---|
| [01](wiki/01-overview.md) | Durable dataflow positioning, define-by-construction `@flow`, deploy vs dry-run, CLI module graph, MCP vault with pin preflight |
| [02](wiki/02-julep-core.md) | Combinator DSL, Pipeline-to-Agent shape lattice, freeze/validate/capability/race gates, Temporal/DBOS/local execution, Agent closed vocabulary |
| [03](wiki/03-examples.md) | Runnable `@flow`/`Agent` cookbook: batch each fan-out, MCP-frozen episodes, pure-only demos, dotctx packages, approval-gated email |
| [04](wiki/04-docs-site.md) | Fumadocs/Next.js static-export site, CLI selection grammar guide, control-plane and deployment references |
| [05](wiki/05-docs.md) | In-repo design record: observability/redaction, WASM-tier runbook, dated plans, secret-vault RFC, superpowers plans/specs, rename inventory |
| [06](wiki/06-tests.md) | 312-file conformance harness, registry hygiene, executable docs, golden wire-format hashes, replay corpus, e2e backend matrix |
| [07](wiki/07-infra.md) | Temporal worker Helm chart with KEDA autoscaling plus Terraform EKS/RDS/KMS/S3 platform and ingress |
| [08](wiki/08-github-automation.md) | CI lint/typecheck/matrix-test, docs Pages deploy, and PyPI publish workflows for the julep distribution |
| [09](wiki/09-tooling.md) | Code-as-data proof: generic worker image plus signed bundle publish/drive scripts vs older per-flow baked images |
| [10](wiki/10-scripts.md) | Rename-inventory guard plus EKS demo network/up/down/run and Temporal UI lifecycle helpers |
| [11](wiki/11-spikes.md) | Throwaway spikes: CAS bundles, define-by-construction frontend, WASM pures, Langfuse OTLP ingestion |
| [12](wiki/12-top-level-files.md) | Root scaffolding: gitignore rules, mem-mcp wave-1 feedback, and deferred hardening TODOs |

## Original Source

- [julep-ai/julep on GitHub](https://github.com/julep-ai/julep)
- [Local copy](source/source.md)
