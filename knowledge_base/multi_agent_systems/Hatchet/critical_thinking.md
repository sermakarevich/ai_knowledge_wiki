> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Critical Analysis: hatchet-dev/hatchet

## Claims vs. evidence
- Claim: "orchestration engine for background tasks, AI agents, and durable workflows at scale" (digest §1). Evidence: strong — four SDKs, v0/v1 gRPC worker, operator, workflow, and events services, plus OpenAPI REST surface are all pinned verbatim in api-contracts (digest §5).
- Claim: Postgres as single durability + observability layer makes self-hosting easy (digest §1, §7). Evidence: moderate — v0/v1-core/v1-OLAP schemas, Atlas-to-Goose pipeline, and partitioned OLAP tables are documented, but all three schema files are truncated mid-definition, so index, FK, and retention behavior cannot be fully verified.
- Claim: 10k tasks/second, durable full-history queue (digest §1). Evidence: weak-to-moderate — loadtest binary and CI samplers (`cpu/pgstat/pprof`, `load-online-migrate.sh`) show load is taken seriously (digest §6, §11), yet no latency, cost, or agent-workload numbers appear in the digest; the "higher resource cost than Redis/RabbitMQ" caveat is admitted but unquantified.
- Claim: drop-in replacement for Temporal/DBOS with OTel, rate limiting, routing, slots, multi-tenancy (digest §1). Evidence: moderate — CEL guardrails, concurrency/affinity/priority demos, slot_config versioning, and OTel/Prometheus hooks exist, but feature parity (signals, sagas, versioning semantics) is not evidenced.
- Claim: production-grade auth (Tink JWTs, RBAC, OAuth, sessions). Evidence: strong — bearer→custom→cookie order, `CanViewPayloads`, OWNER→VIEWER roles, 90-day token expiry, and auth-enabled CI assertions are all explicit (digest §2, §4).
- Coverage caveat: 109 `pkg/` files and 50 `internal/` files are headers-only or truncated (digest §2, §3), so scheduler, dispatcher, and repository internals are claims without visible proof here.
- Positive counter-signal: the repo enforces `task generate-all` + `git diff --exit-code` in CI, unit/integration/e2e splits, and per-SDK version gates with phased deprecation warnings (digest §8, §12).
- That discipline raises confidence that the evidenced surfaces (contracts, auth, CLI) match the shipped code even where engine internals are cut from view.

## Genuinely new vs. repackaged
- Genuinely distinctive: Postgres-only runtime + append-only OLAP tier (`v1_tasks/dags/runs_olap`, range + hash partitioning) in one self-hostable unit.
- That pairing removes the usual second store (Elasticsearch, separate warehouse sink) that Temporal/Celery stacks require — fewer moving parts is the real innovation.
- Distinctive: CEL as tenant-supplied routing/filtering layer with five pre-declared environments, cost limit (1M), 5s timeout, and `checksum()` extension (digest §3).
- Few queues expose a guardrailed expression plane for filters, affinity, and idempotency keys; most leave it to ad-hoc worker code.
- Distinctive execution model: bidirectional `DurableTask` stream with `invocation_count`-keyed `oneof` unions, eviction-cache + capacity-eviction policies, and `SleepFor`/`WaitForEvent` primitives (digest §5, §8, §10).
- Useful packaging: `hatchet-lite` single-process (API + engine + static UI behind one reverse proxy) and 8-binary `cmd/` split (admin/api/engine/cli/lite/migrate/loadtest/staticfileserver) — genuinely lowers local-to-prod friction.
- Repackaged: queue + retries/backoff + cron + DAG + priority + rate-limit + worker labels/affinity is standard orchestration fare (Celery, Inngest, Trigger.dev, Temporal all offer equivalents); Echo control plane, React dashboard, Cypress gates, and per-language SDK clients follow industry convention.
- Repackaged with polish: 588-file four-SDK example tree, snippet generation from SDK sources, VS Code DAG visualizer, and self-updating agent skills (`.claude/`, `.cursor/`) are excellent DX but not execution innovations.

## Weaknesses and blind spots
- Postgres-at-scale tradeoff: durability and observability in one DB simplifies ops but concentrates write amplification (full history + OLAP + GIN on `additional_metadata`); no cost/latency curve vs. Redis/RabbitMQ or Temporal is evidenced.
- Throughput ceiling signals: 16 MiB cross-backend message cap, per-(tenant,msgId) batching buffers, serial operations with jitter/backoff, and 5s partition heartbeats suggest careful throttling.
- Tail behavior under bursty agent workloads (large prompts, tool payloads, fanout storms) is unproven in the digest; failure-list caps (5 items per alert) hint at noisy-failure regimes the UI deliberately truncates.
- Dual-stack complexity: legacy v0 endpoints (mostly `400 deprecated`) alongside v1 tasks/events/workflows means migrators carry two mental models.
- Worker-registration versioning (unified `slot_config` vs. legacy dual-worker gated on `v0.78.23`) adds an upgrade-compat matrix across four SDKs that must be kept in lockstep with the engine.
- Auth/ops surface is wide: three auth strategies, exchange tokens, Tink keysets, cookie secrets, encryption keysets, x509 certs, Goose migrations.
- Each item is individually reasonable, but together they form a misconfiguration-prone self-hosting checklist with no single "secure by default" path evidenced here.
- Evidence gaps from truncation: scheduler, task/OLAP controllers, dispatcher assignment, and repository queries are largely cut.
- Retention-period semantics, exactly-once vs. at-least-once guarantees, and failure-recovery proofs cannot be judged from this digest alone.
- Agent-specific blind spots: multi-agent and MCP/Zod tool demos exist (digest §10) but there is no evidence on long-horizon plan repair, human-in-the-loop approvals, or idempotency across LLM retries.
- Eval-gated replay, deterministic replay of non-deterministic LLM steps, and secret handling for tool credentials are likewise absent — the hard parts of agentic reliability.
- Governance friction: AI-disclosure mandates plus auto-close of unaccepted PRs (digest §12) signal a guarded contribution path for outside adopters.

## Applicability
- Good fit when: background jobs, webhooks, cron, event-driven fanout, and durable sleeps/waits must share one observable, multi-tenant platform with Python/TS/Go/Ruby workers.
- Poor fit when: sub-10ms queue latency, >100k tasks/s sustained, or payload-heavy (>MB) pipelines dominate — Postgres persistence and the 16 MiB cap argue for a lighter broker or object-store offload.
- Adoptability: `hatchet-lite` + `server start` + version-gated SDKs make a one-day spike realistic; full HA Postgres, partitioning, retention, and GIN-index maintenance are the real adoption costs.
- **Relevance to my work**
  - AI/ML engineering: durable `SleepFor`/`WaitForEvent`, retries with `retry_after_ms`/`should_not_retry`, priority + concurrency + dynamic rate limits map directly onto inference batching, third-party API throttling, and backfill-vs-latency-sensitive isolation.
  - Agentic systems: durable reasoning loops, specialist-plus-orchestrator fanout, and MCP tool adapters provide a ready execution substrate; missing pieces to layer on top are plan versioning, approval gates, eval-driven replay, and cross-run memoization keyed by `invocation_count`.
  - Elisity data platform: Postgres-centric durability matches a data-platform stack, and the OLAP tier (`runs/tasks/dags_olap`) plus OTel/Prometheus hooks fit lineage and observability needs; main work is retention tuning, partition/GIN upkeep, payload-size discipline, and tenant/RBAC mapping onto existing identity.

## What this changes
- It collapses "queue + cron + durable workflows + agent loop runner" into one self-hostable binary family instead of four separate systems.
- It makes Postgres a credible single substrate for both execution and analytics history up to a retention bound — trading peak throughput for operational simplicity.
- It shifts agent reliability work from bespoke retry/sleep/event scaffolding to declared durable primitives (`eviction`, `wait_for`, `branch`, `memo`) with dashboard observability.
- It does not change the need for agent-level correctness (idempotency keys, deterministic replay, eval gates) — Hatchet durable-execution scaffolding still needs those layers built above it.
- For build-vs-buy, it moves the default from "Temporal cluster or vendor queue" to "spike Hatchet lite first, measure Postgres headroom, then decide."
- For platform teams, it reframes SDK maintenance: four version-gated SDKs plus generated docs/snippets become a standing cost, not a one-time integration.
- For agent builders, it normalizes durable sleeps, event waits, and eviction policies as primitives — but leaves plan repair and eval gating as your code to write.

## Verdict
- Use Hatchet when you need one observable, multi-tenant durable-execution plane across languages and want to self-host on Postgres without running a separate visibility store.
- Do not adopt it blind for high-fanout, payload-heavy, or ultra-low-latency agent swarms until Postgres cost, retention, and tail-latency are measured under your workload.
- The strongest near-term play is a scoped pilot: port one retry-heavy pipeline plus one durable agent loop, exercise replay/cancel/branch, priority, and rate limits, and load-test against the 10k tasks/s claim on your instance size.
- Given strong auth/API/DX evidence but truncated engine internals and unquantified scale costs, the proportionate call is: **trial**
