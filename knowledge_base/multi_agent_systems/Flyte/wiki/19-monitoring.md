> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Monitoring
**In one sentence:** Monitoring provides Grafana dashboards for Flyte v2 that chart RPC latency, throughput, and error rates from OTLP-emitted metrics via Prometheus.
## Key points
- Serves as `Monitoring assets` containing `Grafana dashboards for Flyte v2` (monitoring/README.md:9-11).
- The `dashboards/flyte-execution.json` dashboard charts `RPC latency, throughput and error rates per service` (monitoring/README.md:14).
- Charts the `rpc_*` metric family that `flyte2 emits over OTLP` (`rpc_server_duration_milliseconds`, `rpc_client_duration_milliseconds`, request/response sizes), broken down by `service_name`, `rpc_method` and `rpc_service` (monitoring/README.md:19-21).
- Expects a Prometheus datasource with `uid prometheus`, the default that kube-prometheus-stack creates, retargetable by editing the datasource uid or importing through the Grafana UI (monitoring/README.md:21-24).
- Metrics only reach Prometheus if `flyte2` exports them, so the deployment needs an `otel` config section pointing at a collector whose Prometheus exporter is scraped (monitoring/README.md:26-28).
- Devbox bundles monitoring via `make devbox-run` and `make devbox-monitoring` at `http://localhost:30300/d/oss/flyte-execution` (monitoring/README.md:32-37).
- Cluster install provisions via a ConfigMap carrying the `grafana_dashboard: "1"` label, and edits must keep dashboard `uid` stable (`oss`) because links to `/d/oss/flyte-execution` depend on it (monitoring/README.md:39-48, monitoring/README.md:56-58).
---
## Overview and deployment
Dashboard source is two files: `monitoring/README.md` (51 lines) and `monitoring/dashboards/flyte-execution.json` (1653 lines) (19-monitoring.md:5-6, 19-monitoring.md:61).

| Deployment target | Command / mechanism | Citation |
|---|---|---|
| Devbox (bundled, nothing to do) | `make devbox-run` then `make devbox-monitoring` → `http://localhost:30300/d/oss/flyte-execution` | monitoring/README.md:32-37 |
| Cluster with kube-prometheus-stack | `kubectl create configmap flyte-execution-dashboard --from-file=monitoring/dashboards/ -n default` piped through `kubectl label ... grafana_dashboard=1` then `kubectl apply -f -`; sidecar provisions any ConfigMap with `grafana_dashboard: "1"` label from any namespace | monitoring/README.md:39-48 |
| Any other Grafana | Import `dashboards/flyte-execution.json` via Dashboards → New → Import, or mount via file provisioning | monitoring/README.md:51-52 |
| Edit workflow | Edit in Grafana, then export via Share → Export → Save to file and replace the JSON here | monitoring/README.md:56-57 |

Verbatim:
```
Grafana dashboards for Flyte v2.
```
(monitoring/README.md:11) and:
```
dashboards/flyte-execution.json   RPC latency, throughput and error rates per service
```
(monitoring/README.md:14).

## Dashboard definition — `flyte-execution.json`
Top-level dashboard identity (monitoring/dashboards/flyte-execution.json:64-78):

```json
{
  "uid": "oss",
  "title": "Flyte Execution",
  "tags": ["flyte", "otel", "rpc"],
  "timezone": "browser",
  "schemaVersion": 39,
  "refresh": "30s",
  "time": { "from": "now-1h", "to": "now" }
}
```

### Templating variables and datasource
Both variables use `{"type": "prometheus", "uid": "prometheus"}` as datasource (monitoring/dashboards/flyte-execution.json:85-88, monitoring/dashboards/flyte-execution.json:106-109).

| Variable `name` | Query | `includeAll` / `multi` | Default `current` |
|---|---|---|---|
| `service` | `label_values(rpc_server_duration_milliseconds_count, service_name)` | `true` / `true` | `All` / `$__all` |
| `method` | `label_values(rpc_server_duration_milliseconds_count, rpc_method)` | `false` / `false` | `ListProjects` |

Citations: `service` definition (monitoring/dashboards/flyte-execution.json:82-100); `method` definition (monitoring/dashboards/flyte-execution.json:102-122).

### Top-row stat panels and etcd gauge
| Panel `id` / `type` | `title` | PromQL `expr` | Citation |
|---|---|---|---|
| 1 / `stat` | `Total RPC throughput (server)` — `All inbound connect-RPC calls/sec across services.` | `sum(rate(rpc_server_duration_milliseconds_count[5m]))` | monitoring/dashboards/flyte-execution.json:126-182 |
| 2 / `stat` | `Total RPC error rate` | `sum(rate(rpc_server_duration_milliseconds_count{rpc_connect_rpc_error_code!=""}[5m]))` | monitoring/dashboards/flyte-execution.json:184-241 |
| 3 / `stat` | `Active services` | `count(count by (service_name)(rpc_server_duration_milliseconds_count))` | monitoring/dashboards/flyte-execution.json:242-299 |
| 4 / `gauge` | `etcd DB size (of 8 GB)` — `etcd backend DB size from the apiserver (storage_cluster_id=etcd-0). Hard limit 8 GB; yellow at 70%, red at 87.5%.` | `max(apiserver_storage_size_bytes)` | monitoring/dashboards/flyte-execution.json:300-364 |

Gauge config verbatim (monitoring/dashboards/flyte-execution.json:316-337):
```json
"unit": "decbytes",
"max": 8589934592,
"thresholds": {"mode": "absolute", "steps": [
  {"color": "green", "value": null},
  {"color": "yellow", "value": 6012954214.4},
  {"color": "red", "value": 7516192768}
]}
```

### Latency heatmap and task-controller row
- Panel 5 (`heatmap`, `Inbound latency heatmap — $method`, `rpc.server.duration distribution for the selected $method`): `expr` is `sum(rate(rpc_server_duration_milliseconds_bucket{rpc_method="$method"}[5m])) by (le)` with `"format": "heatmap"` (monitoring/dashboards/flyte-execution.json:365-392).
- Panel 6 (`row`, `Task controller (executor)`) is a section header with empty `panels` (monitoring/dashboards/flyte-execution.json:429-441).
- Panel 7 (`timeseries`, `TaskAction CRDs by phase (count / running)`, `Custom gauge taskaction.active: # of TaskAction CRDs by plugin phase (running = non-terminal). Empty when none exist.`): `expr` is `sum by (phase)(taskaction_active{service_name="executor"})` (monitoring/dashboards/flyte-execution.json:442-497).
- Panel 8 (`timeseries`, `Action queue wait p50/p95/p99`, `controller-runtime workqueue: time a TaskAction waits in the queue before reconcile (rising = controller falling behind). Replaces active_workers, which is ~always 0 with a single worker + sub-scrape reconciles.`): p50/p95/p99 exprs are `histogram_quantile(0.50|0.95|0.99, sum by (le)(rate(workqueue_queue_duration_seconds_bucket{name="taskaction"}[5m])))` (monitoring/dashboards/flyte-execution.json:498-571).

### Truncation note
`monitoring/dashboards/flyte-execution.json` is 1653 lines but the chunk excerpt truncates at panel `id` 8 (`... (truncated, 29393 more characters)` at 19-monitoring.md:573-574); panels and fields beyond that point are not described here because their contents were cut instead of being visible.

**Covers:** monitoring/README.md, monitoring/dashboards/flyte-execution.json
