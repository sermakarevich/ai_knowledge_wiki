> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# apache/airflow — X post

## Post
Interesting read on pipelines from Apache Airflow, the Python DAG scheduler: versioned code with retries.
My take: slow auditable tier around agents, not the agent.
90+ providers; static graphs suit nightly retraining, not live loops.
When is cron enough?
https://github.com/apache/airflow

## Long version
Interesting read on pipelines from Apache Airflow, the Python DAG scheduler: versioned code with retries.
Scheduler runs tasks on workers with dependencies, backfills and UI for troubleshooting.
My take: slow auditable tier around agents, not the agent.
Tasks run supervised now.
90+ providers cover ingestion to ML; graphs stay mostly static and XCom passes metadata only, so nightly retraining fits and live loops do not.
Trial it for eval and retraining DAGs; keep streaming and reactive agents elsewhere.
Where has Airflow paid off for you, and where did you drop it?
https://github.com/apache/airflow

## Reply
Apache Airflow team, apache/airflow repo (v3.4.0, 2026).

## Media
none

## Why this angle
The source's core idea is that Airflow is a platform to author, schedule and monitor workflows as code, carried by the post's opening line on versioned code with retries. The take (slow auditable tier around agents, not the agent) was chosen over provider breadth and polyglot SDKs because critical_thinking.md rates 3.x isolation strong but static-graph limits decisive for agents. Evidence (90+ providers plus static graphs for nightly work, not live loops) was chosen because it makes the boundary concrete in one line.
