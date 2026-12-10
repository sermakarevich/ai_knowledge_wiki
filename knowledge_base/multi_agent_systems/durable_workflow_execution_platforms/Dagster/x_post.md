> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# dagster-io/dagster — X post

## Post
Interesting read on Dagster from Dagster Labs, who make a data orchestrator, saying declare assets not tasks.
Deps are args, it keeps them fresh.
I think asset-first is the real idea.
Airlift eases Airflow exit. Trial for batch, not live loops, on Airflow?
https://github.com/dagster-io/dagster

## Long version
Interesting read on Dagster from Dagster Labs, who make a data orchestrator, saying declare assets not tasks.

Deps are args, Dagster keeps them fresh with checks, sensors and lineage in a single data UI.

I think asset-first is the real idea, rest is solid packaging for batch.

Airlift observe-then-migrate makes leaving Airflow practical without a rewrite, and local dagster dev matches prod. Caveat: heavyweight Postgres/K8s batch, no streaming or live agent runtime. Trial it for one dbt pipeline with freshness checks. Would you run your warehouse this way?

## Reply
Dagster Labs, dagster-io/dagster (2026)

## Media
none

## Why this angle
Core idea: Dagster inverts orchestration from tasks to assets, deriving the graph, freshness and partitions — carried by "saying declare assets not tasks".
Chose Airlift exit plus trial-for-batch verdict over Helm/CI/docs machinery because migration risk and the batch-only boundary matter most for data-platform readers; skipped scale claims since the digest gives no benchmarks.
