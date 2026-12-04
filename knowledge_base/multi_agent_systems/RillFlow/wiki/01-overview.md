> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Overview
**In one sentence:** Rill Flow is a high-performance, scalable distributed workflow orchestration service for heterogeneous distributed systems (01-overview.md:9, 01-overview.md:12).
## Key points
- Rill Flow is a high-performance, scalable distributed workflow orchestration service (01-overview.md:9).
- High performance target is tens of millions of tasks per day with task execution latency less than 100ms (01-overview.md:11).
- Distributed orchestration and scheduling covers heterogeneous distributed systems (01-overview.md:12).
- Ease of use comes from visual process orchestration and plug-in access (01-overview.md:13).
- Cloud-native support covers container deployment and cloud-native function orchestration (01-overview.md:14).
- AIGC support covers rapid integration of LLM model services (01-overview.md:15).
- Local deployment is Docker-Compose based and verified via `docker-compose ps` against six expected containers (01-overview.md:35, 01-overview.md:58, 01-overview.md:64-71).
---
## Core features
Rill Flow advertises five core features (01-overview.md:9-15):

| Feature | Claim (verbatim) |
|---|---|
| High performance | Supports the execution of tens of millions of tasks per day, with task execution latency less than 100ms (01-overview.md:11) |
| Distributed | Supports the orchestration and scheduling of heterogeneous distributed systems (01-overview.md:12) |
| Ease to use | supports visual process orchestration and plug-in access (01-overview.md:13) |
| Cloud native | Supports cloud native container deployment and cloud native function orchestration (01-overview.md:14) |
| AIGC | supports rapid integration of LLM model services (01-overview.md:15) |

Live demo is at `https://rill-flow.cloud` with credentials `sandbox/sandbox` (01-overview.md:20).

## Local deployment
Prerequisites are an OSX/Linux environment plus `Docker` and `Docker-Compose` (01-overview.md:26-30).

Deployment commands, verbatim (01-overview.md:38-48):

```shell
git clone https://github.com/weibocom/rill-flow.git
```

```shell
cd rill-flow/docker
docker-compose up -d
```

> If your system has Docker Compose V2 installed instead of V1, please use docker compose instead of docker-compose (01-overview.md:49).

Verification command, verbatim (01-overview.md:55-58):

```shell
docker-compose ps
```

Expected containers and port mappings (01-overview.md:64-71):

```txt
           Name                         Command               State                                           Ports
------------------------------------------------------------------------------------------------------------------------------------------------------------
rill-flow-mysql              docker-entrypoint.sh --bin ...   Up      0.0.0.0:3306->3306/tcp, 33060/tcp
rillflow_cache_1             docker-entrypoint.sh redis ...   Up      6379/tcp
rillflow_jaeger_1            /go/bin/all-in-one-linux         Up      14250/tcp, 14268/tcp, 0.0.0.0:16686->16686/tcp, 5775/udp, 5778/tcp, 6831/udp, 6832/udp
rillflow_rill-flow_1         catalina.sh run                  Up      0.0.0.0:8080->8080/tcp
rillflow_sample-executor_1   uvicorn main:app --host 0. ...   Up
rillflow_ui_1                /docker-entrypoint.sh /bin ...   Up      0.0.0.0:80->80/tcp
```

Matching output means successful installation (01-overview.md:74). Admin console is at `http://localhost` with `admin/admin`, or server IP on port 80 by default (01-overview.md:80).

## Execution example
Minimal flow is created via Flow Definition list Create, then Flow Graph Edit with one-click import switch (01-overview.md:86-87). Verbatim example YAML (01-overview.md:88-114):

```yaml
version: 1.0.0
workspace: rillFlowSimple
dagName: greet
alias: release
type: flow
inputSchema: >-
  [{"required":true,"name":"Bob","type":"String"},{"required":true,"name":"Alice","type":"String"}]
tasks:
  - category: function
    name: Bob
    resourceName: http://sample-executor:8000/greet.json?user=Bob
    pattern: task_sync
    tolerance: false
    next: Alice
    inputMappings:
      - source: "$.context.Bob"
        target: "$.input.Bob"
  - category: function
    name: Alice
    resourceName: http://sample-executor:8000/greet.json?user=Alice
    pattern: task_sync
    tolerance: false
    inputMappings:
      - source: "$.context.Alice"
        target: "$.input.Alice"
```

Exact task parameter names used are `category`, `name`, `resourceName`, `pattern`, `tolerance`, `next`, and `inputMappings` with `source`/`target` entries (01-overview.md:97-113). Both tasks use `category: function` and `pattern: task_sync` with `tolerance: false` (01-overview.md:97-111).

Execution is Test button, fill required parameters, Submit, then Execution Records for status and details (01-overview.md:117-122). Further status docs are referenced at `../user-guide/04-execution/03-status.md` (01-overview.md:124).

## Project layout
Top-level macro components listed for this repo (01-overview.md:146-165):

- `.github/` (01-overview.md:148)
- `docker/` (01-overview.md:149)
- `docs/` (01-overview.md:150)
- `executors/` (01-overview.md:151)
- `flow-graph/` (01-overview.md:152)
- `flow-let/` (01-overview.md:153)
- `rill-flow-common/` (01-overview.md:154)
- `rill-flow-dag/` (01-overview.md:155)
- `rill-flow-impl/` (01-overview.md:156)
- `rill-flow-interfaces/` (01-overview.md:157)
- `rill-flow-plugins/` (01-overview.md:158)
- `rill-flow-service/` (01-overview.md:159)
- `rill-flow-task-template/` (01-overview.md:160)
- `rill-flow-test/` (01-overview.md:161)
- `rill-flow-trigger/` (01-overview.md:162)
- `rill-flow-ui/` (01-overview.md:163)
- `rill-flow-web/` (01-overview.md:164)
- `top-level-files/` (01-overview.md:165)

Maintainers listed are `axb`, `techlog`, and `ch15084` (01-overview.md:134-136); other contributors include `Ocean`, `xilong-t`, `qfl`, `Kylen`, `zzfzzf`, `feifei`, `moqimoqidea`, and `Guo, Jiansheng` (01-overview.md:137-144). No truncated files are noted in the chunk.

**Covers:** README overview, demo, deployment, and execution example; macro-component directory listing (01-overview.md:5-165)
