> [[../../index|Research]] | [[../../overview|Overview]] | [[../../digest|Digest]]

# Durable execution engines and workflow orchestrators

**In one sentence:** Durable execution is achieved by persisting execution progress (histories, journals, step outputs, or run records) in a database-backed store so schedulers and dispatchers can retry and resume work across failures, with all seven engines separating SDK authoring from a self-hostable server, scheduler, persistent store, and observable UI.

## Key points
- Durable execution means persisted progress plus resume-without-redo: Temporal persists event-sourced `WorkflowMutableState` and CHASM component trees [[../../../../Temporal/summary|Temporal]], Restate persists invocation journals with K/V state in RocksDB behind the Bifrost log [[../../../../Restate/summary|Restate]], Inngest persists per-`step.run` outputs so retries resume from the last completed step [[../../../../Inngest/summary|Inngest]], and Hatchet persists full task history with retry/backoff controls [[../../../../Hatchet/summary|Hatchet]].
- Every engine splits into SDK authoring, scheduler/dispatcher, durable store, and UI: Hatchet uses SDKs plus scheduler/dispatcher over Postgres [[../../../../Hatchet/summary|Hatchet]], Temporal uses SDK workers plus frontend/history/matching/worker services over Cassandra/SQL/Elasticsearch [[../../../../Temporal/summary|Temporal]], Inngest uses SDK apps plus Event API/Runner/Queue/Executor over Redis/SQLite/Postgres [[../../../../Inngest/summary|Inngest]], and Restate uses SDK endpoints plus ingress/partitions/invoker over RocksDB/Bifrost [[../../../../Restate/summary|Restate]].
- Scheduling controls are a shared vocabulary — retries, backoff, concurrency, rate limits, priority, cron/sensors: Hatchet exposes retries/backoff/concurrency/rate-limits/worker-labels/slots [[../../../../Hatchet/summary|Hatchet]], Inngest exposes concurrency/throttle/debounce/rate-limit/priority/singleton/batch with constraint Lua [[../../../../Inngest/summary|Inngest]], Prefect exposes retries/caching/schedules/concurrency limits via deployments and work pools [[../../../../Prefect/summary|Prefect]], and Airflow exposes retries/timetables/pools over three executors [[../../../../ApacheAirflow/summary|Airflow]].
- Data-oriented engines invert the primitive from tasks to assets: Dagster declares `@asset` Python functions whose arguments are dependencies and runs them when out of date with lineage and asset checks [[../../../../Dagster/summary|Dagster]], while Prefect centers on `@flow`/`@task` run lifecycles with events and automations [[../../../../Prefect/summary|Prefect]] and Airflow centers on mostly static code-defined DAGs with idempotent, metadata-only XCom tasks [[../../../../ApacheAirflow/summary|Airflow]].
- Long waits and suspension are first-class, not polling loops: Restate suspends on durable promises/timers via `SuspensionMessage` futures [[../../../../Restate/summary|Restate]], Inngest supports `sleep`/`waitForEvent`/debounce opcodes with unbounded waits [[../../../../Inngest/summary|Inngest]], Hatchet supports durable sleep/event-wait tasks with eviction policies [[../../../../Hatchet/summary|Hatchet]], and Prefect supports `pause_flow_run`/suspend with resume [[../../../../Prefect/summary|Prefect]].
- None of the runtimes calls an LLM on the hot path: Hatchet ships only mock LLM examples and MCP tool adapters [[../../../../Hatchet/summary|Hatchet]], Temporal reports no model providers or inference calls [[../../../../Temporal/summary|Temporal]], Inngest makes AI surface optional opcodes plus offline model-price data [[../../../../Inngest/summary|Inngest]], Restate treats LLM calls as ordinary journaled SDK side effects [[../../../../Restate/summary|Restate]], and Dagster, Prefect, and Airflow confine model calls to optional integration libraries or provider packages [[../../../../Dagster/summary|Dagster]] [[../../../../Prefect/summary|Prefect]] [[../../../../ApacheAirflow/summary|Airflow]].
- Operability follows the same local-to-production loop: single-binary or compose local start with a dashboard UI (Hatchet `hatchet server start` [[../../../../Hatchet/summary|Hatchet]], Temporal `temporal server start-dev` plus CLI/Web UI [[../../../../Temporal/summary|Temporal]], Inngest `dev` server on `:8288` [[../../../../Inngest/summary|Inngest]], Restate `restate-server` plus `restate dev` and SQL introspection [[../../../../Restate/summary|Restate]], Dagster `dagster dev` plus GraphQL UI [[../../../../Dagster/summary|Dagster]], Prefect `prefect server start` on `:4200` [[../../../../Prefect/summary|Prefect]], Airflow scheduler plus API server/UI) with Postgres as the common production default and explicit payload/time/retention ceilings.

---
## What the sources agree on
- Durability equals persisted progress plus deterministic resume and bounded retries; ephemeral queues without post-execution history are insufficient.
- Architecture converges on SDK-defined work, a server-side scheduler/dispatcher with flow-control, a durable system-of-record database, and a UI/API observability plane.
- Flow control (concurrency, rate limiting, priority, cron/schedule/sensor triggers) and idempotency/metadata-only data passing are standard concerns.
- Core runtimes are LLM-free; model and SaaS calls live in user code, SDK examples, or optional provider/integration packages.
- Self-hosting with a local dev server, Postgres-backed production storage, and explicit operational limits is the default posture.

## Where they differ
- Durability substrate: Temporal event-sourced history plus CHASM trees vs Restate journal plus Bifrost/RocksDB partitions vs Inngest step-memoized outputs vs Hatchet Postgres queue plus OLAP facts vs Dagster/Prefect/Airflow run/event stores.
- Execution trigger style: Temporal long-poll worker dispatch and Restate partition-to-invoker streams vs Inngest HTTPS-invoked step functions vs Hatchet gRPC worker dispatch vs Airflow supervisor-isolated subprocesses vs Dagster daemon-launched runs.
- Target workload: general code-first durable workflows (Temporal, Restate, Hatchet), event-driven background functions (Inngest), asset-graph data pipelines (Dagster), Python run orchestration (Prefect), static batch DAGs with 90+ providers (Airflow).
- State model: per-entity K/V with exactly-once invocation (Restate), asset materializations with lineage (Dagster), flow/task run states with results (Prefect), task instances with XCom metadata (Airflow).

## Evidence quality
- All seven sources are repository code analyses with file-and-line grounded claims (versions pinned for Restate v1.8.0, Dagster 1.13.26, Airflow 3.4.0; Hatchet/Temporal/Inngest/Prefect version unknown), so structural claims are strong.
- Several digests flag truncated generated or large service files (Hatchet internals, Temporal API/persistence tails, Restate protocol schemas), so fine-grained internals should be treated as partial.
- Throughput and limit figures (e.g. Hatchet 10k tasks/s, Inngest 512KB/3MB/4MB/32MB ceilings, Airflow executor counts) are repo-stated defaults and load-test configs, not independently benchmarked here.
- Comparisons between engines reuse each repo's own positioning sections and are one-sided; no cross-engine performance or correctness experiment is in evidence.

## Sources in this sub-topic
| source | kind | what it contributes |
|---|---|---|
| [[../../../../Hatchet/summary\|Hatchet]] | repo | Postgres-backed durable task queue plus DAG and durable engine with CEL routing, multi-tenancy, and four worker SDKs |
| [[../../../../Temporal/summary\|Temporal]] | repo | Code-first durable execution via event-sourced history and CHASM trees with sharded history and partitioned matching dispatch |
| [[../../../../Inngest/summary\|Inngest]] | repo | Event-driven durable step functions with step memoization, sleep/wait/invoke opcodes, and queue plus constraint flow control |
| [[../../../../Restate/summary\|Restate]] | repo | Rust journal-based durable runtime with virtual objects, suspension futures, Bifrost log, and SQL introspection |
| [[../../../../Dagster/summary\|Dagster]] | repo | Asset-centric data orchestration with definitions graph, daemon scheduling, Postgres storage, and GraphQL UI |
| [[../../../../Prefect/summary\|Prefect]] | repo | Python flow/task orchestration with FastAPI server, deployments and work pools, events and automations |
| [[../../../../ApacheAirflow/summary\|Airflow]] | repo | Static batch DAG orchestration with scheduler, three executors, metastore, XCom, and 90+ provider packages |
