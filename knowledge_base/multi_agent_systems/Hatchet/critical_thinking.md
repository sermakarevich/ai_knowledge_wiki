> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Critical Analysis: hatchet-dev/hatchet
## Claims vs. evidence
- Claim: one platform for queues, DAGs, and durable execution.
- Evidence: strong on breadth — strict OpenAPI/gRPC contracts, Echo strict handlers.
- RBAC (OWNER>ADMIN>MEMBER>VIEWER), populator hydration, and payload gating back the auth story.
- Partitioned Postgres schemas plus a separate v1 OLAP layer back the observability story.
- OTel collector support, Prometheus metrics, and a real-time dashboard are concrete, not slides.
- Claim: Postgres durability eases self-hosting.
- Evidence: partial — Goose migrations, quickstart/seed tooling, and hatchet-lite help.
- But Postgres pub/sub needs <8KB NOTIFY inline plus fallback rows and 1s polls.
- Large-message fanout goes to exactly one subscriber, so ease trades against ops tuning.
- Claim: 10k tasks/s durable throughput.
- Evidence: weak — README assertion plus loadtest binary and sampler/loadreport harnesses.
- No sustained latency percentiles, cost-per-task, or backend-by-backend numbers in the digest.
- Claim: drop-in Temporal/DBOS replacement with extras.
- Evidence: moderate — durable sleep/event-wait, eviction, rate limits, affinity, slots exist.
- Non-determinism error typing exists, but no migration matrix or parity proof was shown.
- Claim: four first-class SDKs (Go/TS/Python/Ruby).
- Evidence: moderate — shared eviction, batch, cron, and trigger concepts across SDKs.
- Per-language freshness gates and live-engine CI suggest real effort, but also drift risk.
## Genuinely new vs. repackaged
- New: Postgres-native durable queue fused with OLAP observability in one control plane.
- Range/hourly/weekly/monthly partition helpers plus status-priority functions are distinctive.
- GIN indexes on additional_metadata tie scheduling metadata directly to analytics.
- New: durable-task eviction as a scheduling primitive (TTL, capacity eviction, priority).
- Default 15m/true/0 across SDKs, with durable slots and restore paths, is opinionated and useful.
- Repackaged: DAGs, retries with backoff, cron/schedule/event/webhook triggers.
- Worker affinity, concurrency strategies, rate limits, and slot bounds are standard fare.
- Well integrated here, but not a new execution model.
- Repackaged: CEL routing/filters with cost/time caps and compiled-program LRU.
- Sound tenant-input guardrail borrowed from policy engines, not novel semantics.
- Repackaged: dashboard, CLI TUI, VS Code DAG viewer, MCP/docs skills, snippet generators.
- Good operator DX, but presentation rather than invention.
- Net: Hatchet innovates in packaging and operability, not in workflow semantics.
## Weaknesses and blind spots
- Postgres is moat and anchor: partition upkeep, autovacuum tuning, and GIN maintenance burden.
- TTL caches, polling loops, and queue-row upserts add hidden knobs under load.
- Three backends (NATS, Postgres, RabbitMQ) mean three delivery semantics to reason about.
- NATS best-effort at-most-once with stale-skip favors liveness over guarantees.
- Stream errors swallowed after durable send complicate exactly-once reasoning.
- Workloads needing strict semantics must add their own idempotency layer.
- Version gating (slot-config v0.78.23, eviction v0.80.0) confirms recent protocol churn.
- Legacy dual-worker fallback adds a compatibility path that can surprise operators.
- Security surface is wide: three auth strategies, exchange tokens, CEL, SNS, populator.
- Compile-time authdisabled build plus fixed 2100-expiry token is convenient but risky.
- Governance automation (close-unaccepted-PRs, 90+5-day stale close) hints at bandwidth limits.
- External contributors should expect a narrow acceptance funnel.
- Evidence gaps: no Cloud-vs-self-host cost model or multi-region consistency story.
- No chaos/backpressure numbers; truncated schemas and controllers leave tails unverified.
## Applicability
- Good fit: background jobs, fan-out, cron/scheduled runs, and webhook ingestion.
- Good fit: long sleeps, event-waits, streaming updates, and human-in-the-loop approvals.
- Good fit: polyglot workers needing one control plane with tenant isolation.
- Good fit: rate-limited third-party calls with priority and fair-share scheduling.
- Poor fit: sub-100ms Redis-style throughput where broker persistence is enough.
- Poor fit: connector-rich ETL where Airflow/Prefect/Dagster integrations win.
- Poor fit: strict exactly-once streaming without extra idempotency work.
- **Relevance to my work**
  - AI/ML engineering: durable LLM steps, retries, batching, concurrency caps, OTel/log capture for RAG and eval pipelines.
  - Agentic systems: reasoning loops, orchestrator-to-specialist fan-out, evaluator-optimizer loops, voting/sectioning, approval-gated waits map directly.
  - Elisity data platform: event/cron/schedule triggers, per-user dynamic rate limits, GPU/model affinity labels, and OLAP run history suit pipeline orchestration if Postgres ops cost is accepted.
## What this changes
- Buy queue plus durable execution plus observability as one unit.
- Stop assembling Celery/BullMQ plus Temporal plus bespoke dashboards by default.
- Move agent reliability from ad-hoc retry/sleep/webhook code into engine primitives.
- Use durable tasks, eviction, wait-for-event, batching, and concurrency policies instead.
- Move scaling conversation toward Postgres: partitions, retention, and quotas.
- Treat online migrations, OLAP growth, and per-tenant limits as first-order design inputs.
- Prototype agents and data jobs on Cloud/lite first; justify bespoke infra only on proof.
## Verdict
- Hatchet is coherent and heavily engineered; Postgres-first durability and eviction-aware tasks are credible.
- Throughput, cost, and exactly-once claims remain under-evidenced in the digest and wiki.
- Main risk is operational complexity and backend-semantics sprawl, not missing features.
- A bounded pilot on durable agents or rate-limited pipelines would resolve it fast.
- Scope the pilot: one Postgres instance, one agent loop, strict SLOs and cost tracking.
- Call: **trial**
