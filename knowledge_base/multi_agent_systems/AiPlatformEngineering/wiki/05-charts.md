> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Charts
**In one sentence:** The `charts/` tree is the Helm deployment plane for CAIPE — a parent `ai-platform-engineering` chart plus per-service subcharts and a `rag-stack` chart that render all Deployments, Services, ConfigMaps, RBAC, and platform wiring.
## Key points
- The parent chart declares one `mcp-server` subchart instantiated ~16 times via aliases (`mcp-argocd` … `mcp-netutils`), each importing `agentExports.data` into `global.enabledSubAgents.<agent>` (charts/ai-platform-engineering/Chart.yaml:36-181).
- Mandatory platform services (`audit-service`, `dynamic-agents`, `autonomous-agents`, `keycloak`) are installed without opt-out tags/conditions, while `scheduler`, `mongodb`, `skill-scanner`, `openfga`, `openfga-authz-bridge`, `agentgateway` are gated by `condition:` flags (charts/ai-platform-engineering/Chart.yaml:195-259).
- The umbrella `values.yaml` (1733 lines) defaults every feature tag to `false` and centralises `global.image.tag`, `global.storage.s3`, `global.scheduler`, `global.agentgateway`, `global.vpa`/`global.mcp.vpa` overrides (charts/ai-platform-engineering/values.yaml:20421-20691).
- `agentgateway` runs a standalone static-config proxy (`--file /etc/agentgateway/config.yaml`, ports 4000/15000/15020) with an optional `config-bridge` sidecar that seeds from `<release>-agentgateway-static-config` and hot-reloads `/mcp/<id>` routes polled from the UI BFF target API (charts/ai-platform-engineering/charts/agentgateway/templates/deployment.yaml:678-894).
- The reusable `mcp-server` chart creates one agent's HTTP Deployment + Service only when `mcp.mode` is `"http"` without `useRemoteMcpServer`, with `mcpSecrets` deep-merged over deprecated `agentSecrets` (charts/ai-platform-engineering/charts/mcp-server/values.yaml:10338-10534).
- `audit-service` resolves its backend at render time (`auto` → `s3` only when bucket plus credentials exist, else `local` with PVC or `emptyDir`) and exposes queue/read/verbosity knobs (`verbosity: minimal`, `queue.maxSize: 10000`, `read.maxConcurrent: 2`) (charts/ai-platform-engineering/charts/audit-service/templates/deployment.yaml:1374-1566).
- `keycloak` is an intentional local subchart owning realm import, token-exchange/OBO, IdP/auth-flow reconciliation Jobs, branded theme packaging, and ExternalSecret wiring rather than reusing an upstream chart (charts/ai-platform-engineering/Chart.yaml:234-243).
- `rag-stack` is a separate parent chart (`rag-server`, `agent-ontology`, `rag-ingestors`, `rag-redis` plus Milvus/Neo4j dependencies) sharing one `global.rag` block for `enableGraphRag`, ingestor OIDC, and service hosts/ports (charts/rag-stack/values.yaml:24740-25174).
---
## Parent chart (ai-platform-engineering)
Declares all dependencies in `charts/ai-platform-engineering/Chart.yaml:21-260`:
```yaml
name: ai-platform-engineering
description: Parent chart to deploy CAIPE — dynamic agents, per-agent MCP servers, RBAC, and the UI
version: 1.3.0-rc.6
dependencies:
  - name: mcp-server
    alias: mcp-argocd
    tags: [mcp-argocd, basic, complete]
    import-values:
      - child: agentExports.data
        parent: global.enabledSubAgents.argocd
  # ... repeated for aws/backstage/confluence/github/gitlab/jira/komodor/
  # pagerduty/sharepoint/slack/splunk/victorops/webex/webex-meetings/netutils
  - name: rag-stack
    repository: file://../rag-stack
    tags: [rag-stack, complete]
  - name: caipe-ui
    tags: [caipe-ui]
  - name: audit-service        # no tag/condition: mandatory
  - name: dynamic-agents
    tags: [dynamic-agents]
  - name: autonomous-agents
    tags: [autonomous-agents]
  - name: scheduler
    condition: global.scheduler.enabled
  - name: caipe-ui-mongodb
    condition: caipe-ui.mongodb.enabled
    alias: mongodb
  - name: skill-scanner
    condition: global.skillScanner.enabled
  - name: slack-bot
    tags: [slack-bot]
  - name: webex-bot
    tags: [webex-bot]
  - name: keycloak
    tags: [keycloak]
  - name: openfga
    condition: openfga.enabled
  - name: openfga-authz-bridge
    condition: openfgaAuthzBridge.enabled
  - name: agentgateway
    condition: agentgateway.enabled
```
Packaging ignores secrets/credentials via `charts/ai-platform-engineering/.helmignore:6-19`:
```
.DS_Store
*.tmp
*.swp
*.secret.yaml
secrets/
.kube/
kubeconfig*
*.key
*.crt
```
Umbrella `values.yaml` tag defaults (`charts/ai-platform-engineering/values.yaml:20421-20691`):
```yaml
tags:
  basic: false
  complete: false
  caipe-ui: false
  dynamic-agents: false
  autonomous-agents: false
  mcp-argocd: false
  # ... all mcp-* false, rag-stack/slack-bot/webex-bot/keycloak false
global:
  image: { tag: "" }
  storage: { s3: { bucket: "", region: "", endpointUrl: "" } }
  scheduler: { enabled: false, serviceTokenSecretName: "caipe-scheduler-service-token", serviceTokenSecretKey: "token" }
  createLlmSecret: false
  rag: { enableGraphRag: true, openfga: { httpUrl: "" } }
  metrics: { enabled: true }
```
Key `global.agentgateway` knobs (same file):
| Key | Default | Meaning |
|---|---|---|
| `global.agentgateway.enabled` | `true` | install proxy subchart |
| `global.agentgateway.routingMode` | `static` | `static` = no CRDs, render static config; `gateway-api` = Gateway/HTTPRoute/AgentgatewayBackend/Policy CRs |
| `global.agentgateway.installIstioCrds` | `false` | install Istio CRDs only if absent |
| `global.agentgateway.proxyPort` | `8080` | Gateway-resource proxy listener port |
| `global.agentgateway.static.jwtAuth.enabled` | `false` | listener JWT validation off for plain installs |
| `global.agentgateway.static.configBridge.enabled` | `true` | sidecar reconciles runtime MCP routes from BFF API |
| `global.agentgateway.extAuth.enabled` | `false` | per-route ext_authz; default bridge `<release>-openfga-authz-bridge:9100` |

## Umbrella templates
`charts/ai-platform-engineering/templates/_helpers.tpl:17461-17721` defines `ai-platform-engineering.name/fullname/labels/chart` plus `ai-platform-engineering.externalSecrets.enabled/apiVersion/secretStoreRef` helpers with `global.externalSecrets` → `global.llmSecrets.externalSecrets` fallback. Other umbrella templates (by filename):
- `agentgateway-config-bridge-external-secret.yaml`, `agentgateway-mcp.yaml`, `agentgateway-static-config.yaml` — static proxy config and bridge token wiring.
- `caipe-ui-integration-flags-configmap.yaml`, `externalsecrets.yaml`, `extra-deploy.yaml`, `github-mcp-server.yaml`.
- `grafana-dashboard-configmap.yaml` (from `data/grafana-dashboard-ai-platform.json`), `litellm-mcp-{configmap,deployment,external-secret,secret,service}.yaml`, `scheduler-mcp.yaml`, `secret.yaml`.
- `servicemonitor-{agentgateway,dynamic-agents,keycloak,openfga}.yaml`, `servicemonitor.yaml`.
- `skill-templates-configmap.yaml`, `skills-live-skills-config.yaml` (from `data/skills/`), `tests/test-{ai-platform-engineering,integration}.yaml`.
Example values overlays: `values-autonomous-agents.yaml.example`, `values-documentdb.yaml.example`, `values-existing-secrets.yaml`, `values-external-secrets.yaml`, `values-ingress.yaml.example`, `values-karpenter.yaml`, `values-mongodb.yaml.example`, `values-prompt-examples.yaml`, `values-secrets.yaml.example`.

## agentgateway subchart
`charts/ai-platform-engineering/charts/agentgateway/values.yaml:1010-1137`:
```yaml
replicaCount: 1
image: { repository: cr.agentgateway.dev/agentgateway, tag: v1.1.0, pullPolicy: IfNotPresent }
service: { type: ClusterIP, port: 4000, adminPort: 15000, statsPort: 15020,
  explicitBindAddrs: false, readinessPort: 15021 }
config: { binds: [{ port: 4000, listeners: [{ protocol: HTTP, routes: [] }] }],
  config: { adminAddr: 0.0.0.0:15000, logging: { level: info, format: json } } }
serviceAccount: { create: true, automount: false }
```
`explicitBindAddrs: true` moves stats/readiness off 15020/15021 when an Istio sidecar shares the network namespace (same file:1050-1063). Deployment behaviour (`.../agentgateway/templates/deployment.yaml:678-894`): args switch between `--file /generated/config.yaml` (bridge enabled) and `--file /etc/agentgateway/config.yaml`; initContainer `config-bridge-seed` calls `config_bridge.seed_config_from_bootstrap()`; sidecar `config-bridge` polls `AGENTGATEWAY_TARGETS_URL` (default `http://<release>-caipe-ui:3000/api/internal/agentgateway/mcp-targets`, chunk lines 830-832) every `pollSeconds: 5` with `AGENTGATEWAY_TARGETS_TOKEN` from secret and writes `AGENTGATEWAY_AUTHZ_HOST` (default `<release>-openfga-authz-bridge:9100`, chunk lines 843-846). `configmap.yaml:656-676` skips the subchart ConfigMap in umbrella static mode to avoid a dangling object.

## audit-service subchart
`charts/ai-platform-engineering/charts/audit-service/values.yaml:1665-1837`:
```yaml
replicaCount: 1
image: { repository: ghcr.io/caipe-io/caipe-audit-service, tag: "" }
service: { type: ClusterIP, port: 8010 }
storage: { backend: auto, local: { path: /var/lib/caipe-audit-service, gzip: true, retentionDays: 1 },
  s3: { bucket: "", prefix: audit, region: "", endpointUrl: "", retentionDays: 0,
        useAmbientCredentials: false, existingSecret: { name: "" } } }
verbosity: minimal   # minimal|standard|verbose|il2|il5|soc2
persistence: { enabled: true, storageClass: "", accessModes: [ReadWriteOnce], size: 10Gi }
queue: { maxSize: 10000, flushBatchSize: 500, flushIntervalSeconds: 1.0 }
read: { defaultLimit: 1000, maxLimit: 10000, maxDays: 31, maxConcurrent: 2, timeoutSeconds: 30 }
```
Render logic (`.../audit-service/templates/deployment.yaml:1374-1566`): fails unless `storage.backend` is `auto|local|s3`; subchart `storage.s3` wins, else falls back to `global.storage.s3`; `AUDIT_SERVICE_BACKEND` becomes `s3` only with bucket + credentials, else `local`; PVC `<fullname>-data` only when backend is `local` with `persistence.enabled`, else `emptyDir` (also `templates/persistentvolumeclaim.yaml:1596-1625`). Probes: `startupProbe /readyz`, `livenessProbe /healthz`, `readinessProbe /readyz`.

## autonomous-agents subchart
Fires cron/interval/webhook tasks at the supervisor over A2A (`charts/ai-platform-engineering/charts/autonomous-agents/Chart.yaml:1839-1851`). `values.yaml:2439-2675`:
```yaml
image: { repository: ghcr.io/caipe-io/caipe-autonomous-agents, pullPolicy: Always, tag: "" }
service: { type: ClusterIP, port: 8002 }   # ClusterIP only; no auth layer — never NodePort/LoadBalancer
ingress: { enabled: false, hosts: [{ host: autonomous-agents.local,
  paths: [{ path: /api/v1/hooks, pathType: Prefix }] }] }  # webhooks only, never /
replicaCount: 1   # no leader election: 2 replicas double-fire; strategy Recreate
enabledWebhookProviders: [github, jira, slack, pagerduty]  # allowlist, validated in configmap
config: { SUPERVISOR_URL: "", DYNAMIC_AGENTS_URL: "", MINIMUM_SCHEDULE_INTERVAL_SECONDS: "1800",
  WEBHOOK_MAX_PAYLOAD_BYTES: "1048576", WEBHOOK_MAX_PENDING_PER_TASK: "100",
  WEBHOOK_MAX_PENDING_PER_OWNER: "500", WEBHOOK_MAX_PENDING_GLOBAL: "5000",
  WEBHOOK_MAX_PENDING_PAYLOAD_BYTES_GLOBAL: "67108864",
  WEBHOOK_MAX_CONCURRENT_PER_OWNER: "20", WEBHOOK_MAX_CONCURRENT_GLOBAL: "100",
  MONGODB_DATABASE: "caipe", CHAT_HISTORY_PUBLISH_ENABLED: "false",
  CHAT_HISTORY_OWNER_EMAIL: "autonomous@system", CORS_ORIGINS: "" }
dynamicAgentsAuth: { enabled: false, tokenUrl: "", clientId: caipe-scheduler-runner,
  audience: caipe-platform, clientSecretRef: { name: "", key: KC_SCHEDULER_CLIENT_SECRET } }
```
Helpers (`templates/_helpers.tpl:2000-2098`) default `SUPERVISOR_URL` to `http://<release>-supervisor-agent:8000`, `DYNAMIC_AGENTS_URL` to `http://<release>-dynamic-agents:8001`, token URL to the in-release Keycloak realm, secret name to `<release>-keycloak-scheduler-runner`. Deployment uses `strategy: Recreate` and `DYNAMIC_AGENTS_OAUTH2_*` env only when `dynamicAgentsAuth.enabled` (`templates/deployment.yaml:2126-2251`); ingress ignores `global.ingress.enabled` deliberately (`templates/ingress.yaml:2284-2337`); VPA merges `global.vpa` with local precedence (`templates/vpa.yaml:2397-2437`).

## mcp-server (aliased per agent) and dynamic-agents
`mcp-server/values.yaml:10338-10534`:
```yaml
agentExports: { data: { enabled: true } }
image: { repository: "", pullPolicy: IfNotPresent, tag: "" }
serviceAccount: { create: true, automount: false }
replicaCount: 1; revisionHistoryLimit: 3
autoscaling: { enabled: false, minReplicas: 1, maxReplicas: 100, targetCPUUtilizationPercentage: 80 }
vpa: { enabled: false, updateMode: InPlaceOrRecreate }
llmSecrets: { create: false, secretName: llm-secret }
mcpSecrets: {}   # wins over deprecated agentSecrets on conflict
agentSecrets: { requiresSecret: true, create: false }
mcp: { mode: http, image: { repository: null, tag: "" }, service: { type: ClusterIP, port: 8000 },
  resources: { requests: { cpu: 100m, memory: 500Mi }, limits: { cpu: 500m, memory: 2Gi } },
  startupProbe/livenessProbe/readinessProbe (tcpSocket: http), volumeMounts: [], volumes: [] }
```
Templates: `mcp-deployment.yaml`, `mcp-service.yaml`, `mcp-pdb.yaml`, `mcp-vpa.yaml`, `agent-secret.yaml`, `agent-externalsecrets.yaml`, `llm-secret.yaml`, `llm-externalsecret.yaml`, `serviceaccount.yaml`, `tests/test-connection.yaml`. `dynamic-agents/values.yaml:5927-6190`: image `ghcr.io/caipe-io/caipe-dynamic-agents`, `service.port: 8001` (+ `metricsPort: 0` means metrics on main port), probes `/readyz`/`/health`, `autoscaling.enabled: false`, single replica, HPA/VPA mutually exclusive.

## caipe-ui, mongodb, scheduler, bots, skill-scanner
- `caipe-ui`: chat UI, `service.port: 3000`, image `ghcr.io/caipe-io/caipe-ui`; templates include `app-configmap.yaml`, `configmap.yaml`, `deployment.yaml` (266 lines), `external-secret.yaml`, `hpa.yaml`, `ingress.yaml`, `ingress-redirect.yaml`, `pdb.yaml`, `_validations.tpl`; examples `values-external-secrets.yaml`, `values-ingress-redirect.yaml.example` (`.../caipe-ui/templates/*:2905-3728`, `values.yaml:3964-4260`).
- `caipe-ui-mongodb`: StatefulSet Mongo (`mongo:7.0`, port 27017, `10Gi` PVC), templates `_helpers.tpl`, `_strict-passwords.tpl`, `external-secret.yaml`, `secret.yaml`, `statefulset.yaml`, `service.yaml`, `pdb.yaml`, `vpa.yaml` (`.../caipe-ui-mongodb/*:4260-5195`).
- `scheduler`: `ghcr.io/caipe-io/caipe-scheduler` on port 8080 plus `cronRunner` image `ghcr.io/caipe-io/caipe-cron-runner` (20m/64Mi → 100m/128Mi); Mongo `database: caipe`, collections `schedules`/`schedule_one_off_runs`; runner POSTs chat path and authenticates with `X-Scheduler-Token`, BFF mints owner bearer via Keycloak exchange (`.../scheduler/values.yaml:12908-13071`); templates `configmap.yaml`, `deployment.yaml`, `rbac.yaml` (cronjobs Role), `secret-service-token.yaml`, `validate.yaml`.
- `slack-bot` / `webex-bot`: client (not agent) charts with `bot-configmap.yaml`, `configmap-env.yaml`, `deployment.yaml`, `external-secret.yaml`, `vpa.yaml` (`.../slack-bot/*:13620-14362`, `.../webex-bot/*:14362-15064`).
- `skill-scanner`: `cisco-ai-defense/skill-scanner` REST API for UI skill safety scans, off by default (`Chart.yaml:13071-13086`, `values.yaml:13455-13620`).

## keycloak and openfga (RBAC)
`keycloak/values.yaml:9141-9457`: image `quay.io/keycloak/keycloak:26.3`, init image `ghcr.io/caipe-io/keycloak-init`, job UIDs 65532 (wolfi `nonroot`), admin credentials via explicit password / `admin.secretRef` / `admin.externalSecret`. Templates: `deployment.yaml`, `service.yaml`, `ingress.yaml`, `configmap-realm.yaml` (from 839-line `realm-config.json`), `configmap-theme.yaml` + `themes/caipe/login/` branded theme, `job-auth-reconcile.yaml`, `job-init-idp.yaml`, `job-init-token-exchange.yaml` (backed by `scripts/init-idp.sh`, `scripts/init-token-exchange.sh`), per-client secrets (`platform-client`, `scheduler-runner`, `bot`, `webex-bot`, `ui-client`, `idp`, `database`). `openfga/values.yaml:11765-11890`: image `openfga/openfga:v1.15.1`, ports http 8080 / grpc 8081 / playground 3000 / metrics 2112, `datastore.engine: memory` (postgres for persistent envs), `migrate.enabled: true`, `init` job seeds store `caipe-openfga` with `seedTuples`, templates `configmap-model.yaml` (from large `authorization-model.json`), `job-init.yaml`, `job-migrate.yaml`. `openfga-authz-bridge/values.yaml:12271-12389`: AgentGateway `ext_authz` bridge on port 9100 consumed by `agentgateway.extAuth` and the config-bridge `authzHost`.

## rag-stack chart
`charts/rag-stack/Chart.yaml:20719-20756` + `values.yaml:24740-25174`: `sunnyTesting: true`; `global.rag` shares `enableGraphRag: true`, `ingestorOidc` (issuer/discoveryUrl/jwksUrl/clientId/Secret ref), `caipeApi.url`, `ragServer {host: rag-server, port: 9446}`, `ontologyAgentRestapi {host: agent-ontology, port: 8098}`, `neo4j {host: rag-neo4j, port: 7687}`, `redis {host: rag-redis, port: 6379, db: 0}`; `rag-server` (`ghcr.io/caipe-io/caipe-rag-server`, `ENABLE_MCP: "true"`, embeddings `azure-openai`/`text-embedding-3-small`). Subcharts: `agent-ontology` (Deployment/HPA/Ingress/LLM secrets), `rag-ingestors` (Deployment/RBAC/VPA), `rag-redis` (Deployment/PVC/HPA/Ingress), `rag-server` (Deployment/PDB/VPA); umbrella PDBs for `datanode/etcd/minio/querynode` and `dependency-serviceaccounts.yaml`.

## Bundled data
`charts/ai-platform-engineering/data/` ships a Grafana dashboard JSON, the `skills/` catalog (`SKILL.md` + `metadata.json` per skill: `aws-cost-analysis`, `check-deployment-status`, `cluster-resource-health`, `incident-investigation`, `incident-postmortem-report`, `oncall-handoff`, `release-readiness-check`, `review-open-pull-requests`, `review-specific-pr`, `security-vulnerability-report`, `sprint-progress-report`, plus `caipe-catalog.sh`, `caipe-skills.py`, `live-skills.md`, `update-skills.md`) and `docs/skills-live-skills.md`, all mounted via the skill ConfigMaps above.

**Covers:** charts/ai-platform-engineering/Chart.yaml, charts/ai-platform-engineering/values.yaml, charts/ai-platform-engineering/values-*.yaml(.example), charts/ai-platform-engineering/templates/, charts/ai-platform-engineering/data/, charts/ai-platform-engineering/charts/agentgateway/, charts/ai-platform-engineering/charts/audit-service/, charts/ai-platform-engineering/charts/autonomous-agents/, charts/ai-platform-engineering/charts/caipe-ui/, charts/ai-platform-engineering/charts/caipe-ui-mongodb/, charts/ai-platform-engineering/charts/dynamic-agents/, charts/ai-platform-engineering/charts/keycloak/, charts/ai-platform-engineering/charts/mcp-server/, charts/ai-platform-engineering/charts/openfga/, charts/ai-platform-engineering/charts/openfga-authz-bridge/, charts/ai-platform-engineering/charts/scheduler/, charts/ai-platform-engineering/charts/skill-scanner/, charts/ai-platform-engineering/charts/slack-bot/, charts/ai-platform-engineering/charts/webex-bot/, charts/rag-stack/ (+ subcharts agent-ontology, rag-ingestors, rag-redis, rag-server)

**Truncation note:** the chunk file truncates long values/README/script/model blobs — do not treat the tables above as exhaustive. Cut blobs (chunk line): parent README values table (469), caipe-ui deployment tail (3434), caipe-ui values tail (4257), keycloak README (6441), init-idp.sh body (7125), init-token-exchange.sh body (7370), mcp-server README tail (9454), openfga authorization-model.json body (11222), caipe-skills tail (16019), umbrella _helpers tail (17718), values-external-secrets tail (19722), umbrella values.yaml tail (20688), rag-stack README tail (20976), rag-ingestors values tail (23010), rag-stack values tail (25173).
