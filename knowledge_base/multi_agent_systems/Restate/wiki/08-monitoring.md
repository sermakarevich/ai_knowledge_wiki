[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Monitoring
**In one sentence:** The monitoring component provides two linked Grafana dashboards backed by Prometheus scrapes of the Restate Server `/metrics` endpoint for cluster health and deep internals troubleshooting.
## Key points
- Monitoring consists of two Grafana dashboards, `restate-overview.json` (high-level health, resources, throughput) and `restate-internals.json` (Bifrost, Invoker, RocksDB deep-dive), linked for drill-down navigation (monitoring/grafana/README.md:9).
- Restate Server must expose metrics on the `/metrics` endpoint (default port 5122) with Prometheus configured to scrape it, requiring Grafana 9.0+ (tested with 10.x) (monitoring/grafana/README.md:26).
- The Overview dashboard covers Cluster Health & Errors, Resources & Memory, Ingress Traffic, and Processing Pipeline sections (monitoring/grafana/README.md:72).
- The Internals dashboard covers Errors & Diagnostics, Ingress (HTTP & Kafka), Invoker detail, Bifrost log system, Partition Processor, RocksDB, and Metadata Server sections (monitoring/grafana/README.md:79).
- Both dashboards share `datasource`, `cluster`, and `node` template variables, with Internals adding `partition` and `db` filters for per-partition and per-RocksDB selection (monitoring/grafana/README.md:55).
- Cross-dashboard navigation depends on preserving stable UIDs `restate-overview` and `restate-internals`; both dashboards must be imported or links break (monitoring/grafana/README.md:100).
- Some panels only populate conditionally: Kafka metrics need Kafka ingress configured, partition metrics need active partitions, and latency histograms need traffic (monitoring/grafana/README.md:118).
---
## Grafana setup and prerequisites
Requires Grafana 9.0+ (tested with 10.x), a Prometheus datasource scraping Restate metrics, and Restate Server exposing `/metrics` on default port `5122` (monitoring/grafana/README.md:26).

Verbatim Prometheus scrape configuration (monitoring/grafana/README.md:31):

```yaml
scrape_configs:
  - job_name: 'restate'
    metrics_path: '/metrics'
    static_configs:
      - targets: ['restate-server:5122']
    # For multi-node clusters, use service discovery or list all nodes:
    # - targets: ['node1:5122', 'node2:5122', 'node3:5122']
```

Verbatim install steps (monitoring/grafana/README.md:42):

```
1. Open Grafana and go to Dashboards > Import
2. Click Upload JSON file and select restate-overview.json
3. Select your Prometheus datasource
4. Click Import
5. Repeat for restate-internals.json
```

> **Important:** Import both dashboards to ensure the navigation links work correctly (monitoring/grafana/README.md:50).

No-data troubleshooting is verbatim (monitoring/grafana/README.md:107):

```bash
curl http://your-restate-server:5122/metrics
```

plus checking the `cluster` variable has values and using an appropriate time range (default last 30 minutes) (monitoring/grafana/README.md:113).

## Overview dashboard (`restate-overview.json`)
High-level cluster health and performance monitoring for single- and multi-node clusters with per-node breakdowns (monitoring/grafana/overview.md:5).

| Section | Contents |
|---|---|
| Cluster Health & Errors | Node count, partition status, leader distribution, error rates (monitoring/grafana/overview.md:9) |
| Partition Distribution | Leaders and followers per node, partition role changes over time (monitoring/grafana/overview.md:10) |
| Resources & Memory | JEMalloc resident memory, RocksDB write buffer usage, storage size, cache hit rate (monitoring/grafana/overview.md:11) |
| Ingress Traffic | HTTP request rate by service, P99 latency per node, Kafka consumer metrics (monitoring/grafana/overview.md:12) |
| Processing Pipeline | Invoker task throughput, error breakdown, partition commands, Bifrost log I/O (monitoring/grafana/overview.md:13) |

Representative verbatim panel queries from the truncated JSON (monitoring/grafana/restate-overview.json:836):

```
max(restate_failure_detector_nodes_total{cluster_name="$cluster", node_name=~"$node", state="alive"})
sum(restate_num_active_partitions{cluster_name="$cluster", node_name=~"$node"})
sum(restate_num_active_partition_leaders{cluster_name="$cluster", node_name=~"$node"}) / max(restate_num_partitions{cluster_name="$cluster", node_name=~"$node"})
sum(rate(restate_invoker_invocation_tasks_total{cluster_name="$cluster", node_name=~"$node", status="failed"}[$__rate_interval])) or vector(0)
sum(restate_partition_blocked_flare{cluster_name="$cluster", node_name=~"$node"}) or vector(0)
```

`Blocked Partitions` is defined as partitions blocked and unable to start, indicating manual intervention for version mismatch or missing snapshots (monitoring/grafana/restate-overview.json:1075). `Leaders` is effective partition leaders vs total partitions and should equal 100% when healthy (monitoring/grafana/restate-overview.json:911).

## Internals dashboard (`restate-internals.json`)
Detailed visibility into server internals for troubleshooting and performance analysis, used alongside Overview to drill into subsystems (monitoring/grafana/internals.md:5).

| Section | Contents |
|---|---|
| Errors & Diagnostics | Error rates, errors by node and partition, task status comparison (monitoring/grafana/internals.md:9) |
| Ingress (HTTP & Kafka) | Request rates by service, latency percentiles, status breakdown, Kafka consumer lag (monitoring/grafana/internals.md:10) |
| Invoker (Detailed) | Task rates by status, task duration percentiles, invoker capacity per node (monitoring/grafana/internals.md:11) |
| Bifrost – Log System | Sequencer append rates and latency, store latency by target node, record cache hit rate (monitoring/grafana/internals.md:12) |
| Partition Processor | Command processing rate by type, command latency (P99), applied LSN lag (monitoring/grafana/internals.md:13) |
| RocksDB | Read/write ops, get/write latencies, block cache hit/miss, compaction activity, LSM tree structure, write stalls (monitoring/grafana/internals.md:14) |
| Metadata Server | Get/put operations, latencies, Raft replication status (monitoring/grafana/internals.md:15) |

Representative verbatim panel queries from the truncated JSON (monitoring/grafana/restate-internals.json:394):

```
sum(rate(restate_invoker_invocation_tasks_total{cluster_name="$cluster", node_name=~"$node", status="failed"}[$__rate_interval])) or vector(0)
sum(restate_invoker_invocation_tasks_total{cluster_name="$cluster", node_name=~"$node", status="failed"})
sum by (node_name) (rate(restate_invoker_invocation_tasks_total{cluster_name="$cluster", node_name=~"$node", status="failed"}[$__rate_interval]))
topk(10, sum by (partition_id) (rate(restate_invoker_invocation_tasks_total{cluster_name="$cluster", node_name=~"$node", status="failed"}[$__rate_interval])))
```

Panel descriptions are verbatim: "Current invoker failure rate", "Cumulative failed tasks since server start", "Error rate by node - identify problematic nodes", "Which partitions are experiencing failures", "Started vs Completed vs Failed - gap indicates problems" (monitoring/grafana/restate-internals.json:313).

## Variables, linking, and multi-node support
Both dashboards use template variables for flexibility (monitoring/grafana/README.md:55):

| Variable | Description |
|----------|-------------|
| `datasource` | Prometheus datasource to use (monitoring/grafana/README.md:60) |
| `cluster` | Restate cluster name (from `cluster_name` label) (monitoring/grafana/README.md:61) |
| `node` | Filter by specific node(s) - defaults to all (monitoring/grafana/README.md:62) |

Internals-only variables (monitoring/grafana/README.md:64):

| Variable | Description |
|----------|-------------|
| `partition` | Filter by partition ID (monitoring/grafana/README.md:68) |
| `db` | Filter by RocksDB database name (monitoring/grafana/README.md:69) |

Dashboard UIDs must be preserved for navigation (monitoring/grafana/README.md:132):

| Dashboard | UID |
|-----------|-----|
| Overview | `restate-overview` (monitoring/grafana/README.md:138) |
| Internals | `restate-internals` (monitoring/grafana/README.md:139) |

Verbatim link definitions from the truncated JSONs: Internals links to `/d/restate-overview/restate-overview` titled `← Overview` (monitoring/grafana/restate-internals.json:291); Overview links to `/d/restate-internals/restate3a-internals` titled `Internals →` (monitoring/grafana/restate-overview.json:762). Dashes are designed for multi-node clusters: `$node` filters to specific nodes or all, many panels show per-node breakdowns, and aggregated totals/averages work across the cluster (monitoring/grafana/README.md:94).

Customization reuses stable UIDs so panels can be modified and re-imported with `overwrite: true`; only change the `uid` field for rare independent copies (monitoring/grafana/README.md:126).

**Covers:** `monitoring/grafana/README.md`, `monitoring/grafana/overview.md`, `monitoring/grafana/internals.md`, `monitoring/grafana/restate-overview.json` (truncated in chunk after ~1214 lines of 2293), `monitoring/grafana/restate-internals.json` (truncated in chunk after ~700 lines of 6028)
