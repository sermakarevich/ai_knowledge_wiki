> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# deploy
**In one sentence:** Local and cloud deploy manifests wire AgentGateway JWT validation plus OpenFGA extAuthz routing, Keycloak identity, OpenFGA model/seed/bridge, and EKS/Kind/storage/secret examples into runnable environments.
## Key points
- AgentGateway standalone configs bind port `4000` with `jwtAuth mode: strict`, `audiences: [caipe-platform, agentgateway]`, Keycloak JWKS `http://keycloak:7080/realms/caipe/protocol/openid-connect/certs`, differing only by issuer (`http://localhost:7080/realms/caipe` vs `https://caipe-rbac.outshift.io/realms/caipe`) and `adminAddr: 0.0.0.0:15000` with `logging level: info format: json` (`deploy/agentgateway/config.yaml:9-25,252-256`, `deploy/agentgateway/config.caipe-rbac.yaml:7-17,231-235`).
- Every `/mcp/<server>` route delegates to `openfga-authz-bridge:9100` via `extAuthz` with `failureMode: { denyWithStatus: 403 }`, `includeRequestBody: { maxRequestBytes: 65536, allowPartialMessage: false, packAsBytes: true }`, gRPC metadata `caipe.auth: '{"sub": jwt.sub, "preferred_username": jwt.preferred_username}'`, followed by `authorization: rules: [{ allow: 'true' }]` (`deploy/agentgateway/config.yaml:33-53`, `deploy/agentgateway/config.caipe-rbac.yaml:22-38`).
- Provider-token routes (`confluence`, `gitlab`, `jira`, `knowledge-base`, plus `github`/`pagerduty` in the bridge) shallow-merge a `transformations.request.set` that rewrites `X-CAIPE-Provider-Token` into `authorization: '"Bearer " + default(request.headers["x-caipe-provider-token"], "")'` (`deploy/agentgateway/config.yaml:83-96,123-135`, `deploy/agentgateway/config_bridge.py:709-738`).
- `config_bridge.py` reconciles BFF-published MCP targets into the standalone file AgentGateway hot-reloads, selecting only `enabled` `http`/`sse` rows with `SAFE_TARGET_ID=^[A-Za-z0-9._-]+$`, valid `http(s)://` upstreams, skipping self-referential AgentGateway `/mcp` URLs, owning only `/mcp/` paths for add/prune while never pruning non-MCP routes (`deploy/agentgateway/config_bridge.py:608-617,774-839,885-893`).
- The OpenFGA bridge implements Envoy `envoy.service.auth.v3.Authorization/Check` and translates it to OpenFGA `Check`, configured by `OPENFGA_HTTP`, `OPENFGA_STORE_NAME=caipe-openfga`, `EXT_AUTHZ_GRPC_BIND=0.0.0.0:9100`, `JWT_JWKS_URL`/`JWT_ISSUER`/`JWT_AUDIENCES`/`JWT_ALGORITHMS=RS256`, `OPENFGA_BYPASS_SUBS`, `CAIPE_CALLER_TOOL_CHECK_ENABLED`, `CAIPE_RESTRICTED_MCP_SERVERS`, and `CAIPE_ORG_KEY=caipe` (`deploy/openfga/bridge/main.py:3432-3483`, `deploy/openfga/bridge/README.md:1-7`).
- Audit decisions aggregate routine `allow` events in memory keyed by `tenant_id/subject_hash/subject_ref/component/action/resource_ref/pdp/source/reason_code` and flush rollups every `AUDIT_ALLOW_ROLLUP_FLUSH_SECONDS=60`, while `deny` events stay full-fidelity unless `AUDIT_FULL_FIDELITY_ALLOWS=1/true/yes/on` restores per-allow events (`deploy/openfga/bridge/audit.py:3205-3233,3269-3311,3334-3382`).
- One-shot `seed.py` waits for `/stores`, reuses or creates store `caipe-openfga`, posts `authorization-model.json`, writes optional `user:<SEED_SUB> caller mcp_gateway:list` plus a platform service-account `auditor organization:caipe` grant resolved via Keycloak client-credentials `sub` (`deploy/openfga/init/seed.py:4529-4540,4606-4660`).
- EKS/Kind/Keycloak/edge artifacts are example-grade: `eksctl` Auto Mode vs static `t3.medium` node groups, Karpenter `rag` NodePool (`workload-type=rag:NoSchedule`, `r` category `>4`, `on-demand`, `limits cpu: 20 memory: 64Gi`, `WhenEmpty`), `auto-ebs-sc` (`gp3`, `encrypted: "true"`, `WaitForFirstConsumer`), Keycloak `quay.io/keycloak/keycloak:26.3 start-dev --import-realm` on `7080/7443`, Ollama `20Gi` PVC, nginx `caipe-rbac.outshift.io` proxy, and `deploy/secrets-examples/*.example` placeholders (`deploy/eks/karpenter/nodepool-rag.yaml:1-54`, `deploy/eks/storage/storageclass.yaml:1-26`, `deploy/keycloak/docker-compose.yml:5-23`, `deploy/kind/ollama.yaml:1-17`, `deploy/caipe-rbac-nginx.conf:1-10`).
---
## AgentGateway static configs
Standalone data-plane proxy for MCP traffic; validates JWTs against Keycloak then calls OpenFGA (`deploy/agentgateway/docker-compose.yml:1-8`, `deploy/openfga/README.md:22-29`).

Listener (local `deploy/agentgateway/config.yaml:9-25`):

```yaml
binds:
- port: 4000
  listeners:
  - protocol: HTTP
    policies:
      jwtAuth:
        mode: strict
        issuer: http://localhost:7080/realms/caipe
        audiences: [caipe-platform, agentgateway]
        jwks:
          url: http://keycloak:7080/realms/caipe/protocol/openid-connect/certs
```

Host variant only changes the expected issuer (`deploy/agentgateway/config.caipe-rbac.yaml:7-17`):

```yaml
      jwtAuth:
        mode: strict
        issuer: https://caipe-rbac.outshift.io/realms/caipe
        audiences: [caipe-platform, agentgateway]
```

Shared per-route authz block (`deploy/agentgateway/config.yaml:32-53`):

```yaml
      policies: &mcpAuthzPolicy
        extAuthz:
          host: openfga-authz-bridge:9100
          failureMode: { denyWithStatus: 403 }
          includeRequestBody:
            maxRequestBytes: 65536
            allowPartialMessage: false
            packAsBytes: true
          protocol:
            grpc:
              metadata:
                caipe.auth: '{"sub": jwt.sub, "preferred_username": jwt.preferred_username}'
        authorization:
          rules:
          - allow: 'true'
```

| Route path | Backend target | Extra policy | Source |
|---|---|---|---|
| `/mcp/argocd` | `http://mcp-argocd:8000/mcp` | `*mcpAuthzPolicy` alias | `deploy/agentgateway/config.yaml:30-44` |
| `/mcp/backstage` | `http://mcp-backstage:8000/mcp` | `*mcpAuthzPolicy` | `deploy/agentgateway/config.yaml:59-65` |
| `/mcp/confluence` | `http://mcp-confluence:8000/mcp` | inlined extAuthz + provider-token transform | `deploy/agentgateway/config.yaml:66-92` |
| `/mcp/gitlab` | `http://mcp-gitlab:8000/mcp` | inlined extAuthz + provider-token transform | `deploy/agentgateway/config.yaml:103-132` |
| `/mcp/jira` | `http://mcp-jira:8000/mcp` | inlined extAuthz + provider-token transform | `deploy/agentgateway/config.yaml:132-157` |
| `/mcp/knowledge-base` | `http://rag-server:9446/mcp` | inlined extAuthz + provider-token transform | `deploy/agentgateway/config.yaml:193-220` |
| `/mcp/slack` | `http://mcp-slack:3001/mcp` | `*mcpAuthzPolicy` | `deploy/agentgateway/config.yaml:221-227` |
| `/mcp/komodor|netutils|pagerduty|sharepoint|splunk|victorops|webex` | `http://mcp-<id>:8000/mcp` | `*mcpAuthzPolicy` | `deploy/agentgateway/config.yaml:158-192,228-248` |

Provider-token rewrite, verbatim (`deploy/agentgateway/config.yaml:123-126`):

```yaml
        transformations:
          request:
            set:
              authorization: '"Bearer " + default(request.headers["x-caipe-provider-token"], "")'
              x-caipe-provider-token: 'default(request.headers["x-caipe-provider-token"], "")'
```

Anchors vs inlining: routes adding `transformations` inline the extAuthz block because the parser supports anchors but not merge keys `<<` (`deploy/agentgateway/config.yaml:99-102,190-192`). Template `deploy/agentgateway/config.yaml.j2:1-55` renders only `jwtAuth` + `extAuthz` with `{{ issuer }}`, `{{ audience }}`, `{{ jwks_url }}` and `{% for backend in backends %}` targets, intentionally omitting CEL rules. Admin (`deploy/agentgateway/config.yaml:252-256`): `adminAddr: 0.0.0.0:15000`, `logging: { level: info, format: json }`. Compose runs `ghcr.io/agentgateway/agentgateway:latest --file /etc/agentgateway/config.yaml` read-only with ports `4000:4000`, `15000:15000` (`deploy/agentgateway/docker-compose.yml:11-24`).

## Config bridge reconciler
Keeps local `/mcp/<server_id>` routes in sync with the BFF internal target API without exposing persistence to the sidecar (`deploy/agentgateway/config_bridge.py:608-617`).

Defaults, verbatim (`deploy/agentgateway/config_bridge.py:651-692,709-738`):

```python
DEFAULT_AUTHZ_HOST = os.getenv("AGENTGATEWAY_AUTHZ_HOST", "openfga-authz-bridge:9100").strip()
DEFAULT_MCP_ROUTE_POLICIES = {
    "extAuthz": {
        "host": DEFAULT_AUTHZ_HOST,
        "failureMode": {"denyWithStatus": 403},
        "includeRequestBody": {"maxRequestBytes": 65536, "allowPartialMessage": False, "packAsBytes": True},
        "protocol": {"grpc": {"metadata": {"caipe.auth": '{"sub": jwt.sub, "preferred_username": jwt.preferred_username}'}}},
    },
    "authorization": {"rules": [{"allow": "true"}]},
}
PROVIDER_TOKEN_BEARER_TRANSFORM = {"transformations": {"request": {"set": {
    "authorization": '"Bearer " + default(request.headers["x-caipe-provider-token"], "")',
    "x-caipe-provider-token": 'default(request.headers["x-caipe-provider-token"], "")'}}}}
DEFAULT_MCP_ROUTE_POLICY_OVERRIDES = {
    "confluence": PROVIDER_TOKEN_BEARER_TRANSFORM, "github": PROVIDER_TOKEN_BEARER_TRANSFORM,
    "gitlab": PROVIDER_TOKEN_BEARER_TRANSFORM, "jira": PROVIDER_TOKEN_BEARER_TRANSFORM,
    "pagerduty": PROVIDER_TOKEN_BEARER_TRANSFORM, "knowledge-base": PROVIDER_TOKEN_BEARER_TRANSFORM}
```

Selection (`deploy/agentgateway/config_bridge.py:815-860`): `select_gateway_targets` keeps `enabled` (default true), `transport in {"http","sse"}`, `SAFE_TARGET_ID` ids, `http(s)://` upstreams from `agentgateway_target_endpoint|agentgateway_upstream_url|endpoint`, drops AgentGateway self-routes via `AGENT_GATEWAY_URL`, dedupes by id. `config_bridge.py` image is Wolfi `python-3.14` + `uv 0.12.6` with `pyyaml==6.0.3`, user `1001:1001`, `CMD ["python", "/app/config_bridge.py"]` (`deploy/agentgateway/Dockerfile.config-bridge:9-35`). Health marker `.reconcile_ok` with mode `0o644` is written after seed/reconcile (`deploy/agentgateway/config_bridge.py:639,750-761`).

## OpenFGA bridge and audit
Small gRPC `Authorization/Check` server translating to OpenFGA `Check` with optional audit forwarding (`deploy/openfga/bridge/README.md:1-7`, `deploy/openfga/bridge/main.py:3388-3393`).

| Env | Default | Purpose |
|---|---|---|
| `OPENFGA_HTTP` | `http://openfga:8080` | OpenFGA API base (`deploy/openfga/bridge/main.py:3432`) |
| `OPENFGA_STORE_NAME` | `caipe-openfga` | store discovery (`deploy/openfga/bridge/main.py:3433`) |
| `EXT_AUTHZ_GRPC_BIND` | `0.0.0.0:9100` | listen addr (`deploy/openfga/bridge/main.py:3434`) |
| `JWT_JWKS_URL` / `JWT_ISSUER` / `JWT_AUDIENCES` / `JWT_ALGORITHMS` | `""` / `""` / `""` / `RS256` | verified-bearer validation (`deploy/openfga/bridge/main.py:3435-3442`) |
| `OPENFGA_STORE_ID` | `""` | skip discovery (`deploy/openfga/bridge/main.py:3444`) |
| `OPENFGA_BYPASS_SUBS` | `""` | allow-without-OpenFGA escape hatch (`deploy/openfga/bridge/main.py:3446-3448`) |
| `CAIPE_AGENT_CONTEXT_HMAC_SECRET` / `CAIPE_AGENT_CONTEXT_MAX_AGE_SECONDS` / `CAIPE_AGENT_CONTEXT_LOCAL_MAX_AGE_SECONDS` | `""` / `300` / `28800` | agent-context HMAC age (`deploy/openfga/bridge/main.py:3449-3460`) |
| `CAIPE_CALLER_TOOL_CHECK_ENABLED` | off (`1/true/yes/on` enables) | caller-keyed tool check rollout (`deploy/openfga/bridge/main.py:3461-3470`) |
| `CAIPE_ORG_KEY` / `SEARCH_CAPABILITY_MCP_SERVERS={knowledge-base}` / `CAIPE_RESTRICTED_MCP_SERVERS` | `caipe` / `knowledge-base` / `""` | org/search/restricted-server gates (`deploy/openfga/bridge/main.py:3471-3483`) |
| `AUDIT_SUBJECT_SALT` / `AUDIT_ALLOW_ROLLUP_FLUSH_SECONDS` / `AUDIT_FULL_FIDELITY_ALLOWS` / `AUDIT_SERVICE_URL` | `caipe-098-audit` / `60` / off / `""` | audit hashing/rollup/posting (`deploy/openfga/bridge/audit.py:3205-3251`) |

Bridge image is two-stage: `python:3.14-slim` builder `uv sync --locked --no-dev`, Wolfi runtime `python-3.14+shadow`, user `1001:1001`, `EXPOSE 9100`, `CMD ["python", "main.py"]` (`deploy/openfga/bridge/Dockerfile:3096-3152`); deps `cryptography==50.0.1 grpcio==1.83.0 httpx==0.28.1 protobuf==6.33.5 pyjwt==2.15.1` with `requires-python >=3.14,<3.15` (`deploy/openfga/bridge/pyproject.toml:3676-3692`).

## OpenFGA model, seed, dev stack
ReBAC model covers `mcp_gateway:list can_call`, `team member/admin`, `agent can_use/can_manage`, `tool caller/can_call`, `knowledge_base reader/ingestor/manager` plus `organization/searcher/automation_eligible`, `slack_channel`/`webex_space` channel grants (`deploy/openfga/README.md:2990-3010`, `deploy/openfga/model.fga:4670-4698`). Seed container `python:3.14-slim + httpx==0.28.1` runs `seed.py` as `1001:1001` (`deploy/openfga/init/Dockerfile:4494-4502`). Dev ports are localhost-only `18080/18081/13002/9100` overridable via `OPENFGA_HTTP_PORT/OPENFGA_GRPC_PORT/OPENFGA_PLAYGROUND_PORT`, quick start `OPENFGA_SEED_SUB=<sub>` then `docker compose -f docker-compose.dev.yaml --profile rbac up -d openfga-postgres openfga-migrate openfga openfga-init openfga-authz-bridge agentgateway`, escape hatch `OPENFGA_BYPASS_SUBS` (`deploy/openfga/README.md:2975-3071`).

## Keycloak local IdP
Chart-local realm/scripts are symlinked for Compose; edit only `charts/ai-platform-engineering/charts/keycloak/scripts/` and `realm-config.json`, never create `deploy/keycloak/realm-config.json` (`deploy/keycloak/README.md:1975-2004`). Compose: `quay.io/keycloak/keycloak:26.3`, `start-dev --import-realm --http-port 7080 --https-port 7443 --features=token-exchange,admin-fine-grained-authz:v1`, admin `admin/admin`, console `http://localhost:7080` realm `caipe` (`deploy/keycloak/docker-compose.yml:5-23`, `deploy/keycloak/README.md:2006-2019`). `export-client-secrets.sh` requires `KC_URL/KEYCLOAK_ADMIN/KEYCLOAK_ADMIN_PASSWORD`, optional `KC_REALM=caipe`, `CLIENT_IDS="caipe-slack-bot caipe-platform"`, `FORMAT=env|dotenv|k8s`, `K8S_SECRET_NAME=caipe-service-secrets` (`deploy/keycloak/export-client-secrets.sh:2087-2116,2150-2181`). Extras file is identity-only stub `{"version":1,"pdp_unavailable_fallback":{}}` (`deploy/keycloak/realm-config-extras.json:2186-2191`). Login theme `parent=keycloak`, `styles=css/login.css css/caipe.css` (`deploy/keycloak/themes/caipe/login/theme.properties:2714-2718`).

## EKS, Kind, proxy, secret examples
ArgoCD `Application ai-platform-engineering` sources chart `ghcr.io/caipe-io/charts` plus values repo ref `values`, auto-sync `prune selfHeal`, `CreateNamespace=true`, retry `limit: 5 backoff 5s*2 max 3m` (`deploy/eks/argocd-application.yaml.example:1524-1562`). Auto Mode cluster `dev-eks-cluster us-east-2` enables `nodePools: [general-purpose, system]`, `authenticationMode: API`, private+public endpoints with `publicAccessCIDRs: [203.0.113.0/24]`, KMS secrets encryption, logging `[audit, authenticator, api]`, IRSA with `external-dns`/`cert-manager` (`deploy/eks/dev-eks-auto-mode-cluster-config.yaml.example:1571-1622`); static alternative is `t3.medium desired 3 min 3 max 6 vol 20` with autoscaler/ebs/cloudwatch/ALB/externalDNS/certManager (`deploy/eks/dev-eks-cluster-config.yaml.example:1631-1650`). Existing-secrets values expect `keycloak-admin-secret/existing-llm-secret/caipe-ui-secret/dynamic-agents-secret/argocd-secret/github-secret/atlassian-secret/pagerduty-secret/slack-secret` and set `createLlmSecret: false`, `rag.enableGraphRag: true`, `agentgateway.enabled: true` (`deploy/eks/dev-eks-cluster-using-existing-secrets.yaml.example:1655-1762`). Karpenter `NodePool rag` uses `NodeClass default`, taint `workload-type=rag:NoSchedule`, `on-demand amd64 linux r >4`, `expireAfter: 480h`, `limits 20/64Gi`, `WhenEmpty consolidateAfter: 60s` (`deploy/eks/karpenter/nodepool-rag.yaml:1886-1940`); general workloads stay on built-in `general-purpose`, RAG tier is `rag-server/agent-ontology/rag-ingestors/rag-redis/neo4j/milvus` (`deploy/eks/karpenter/README.md:1774-1781`). Storage `auto-ebs-sc` is `ebs.csi.eks.amazonaws.com gp3 encrypted WaitForFirstConsumer Delete` pinned to `eks.amazonaws.com/compute-type: auto` (`deploy/eks/storage/storageclass.yaml:1950-1970`). LiteLLM example appends raw `model_list` items keyed by `os.environ/<KEY>` from `litellm-upstream-secret`, e.g. `bedrock-haiku/gemma4/text-embedding-3-large` (`deploy/kind/litellm-models.example.yaml:2723-2756`). Ollama uses `PVC ollama-models 20Gi standard ReadWriteOnce`, init `pull-model` on `${OPENAI_MODEL_NAME}/${EMBEDDINGS_MODEL}`, probes `/api/tags` + `ollama show`, `ClusterIP :11434` (`deploy/kind/ollama.yaml:2775-2953`). Nginx `caipe-rbac-nginx.conf` 301-redirects port 80, proxies `/realms|resources|admin|js|welcome-content/` to `keycloak:7080`, dashboards `/openfga|/agentgateway` behind basic-auth to `openfga:3000/agentgateway:15000`, `/` to `caipe-ui:3000` (`deploy/caipe-rbac-nginx.conf:1444-1510`). Secret examples are empty-key placeholders for argocd/atlassian/backstage/github/llm/pagerduty/slack/webex-bot (`deploy/secrets-examples/argocd-secret.yaml.example:4922-4932` through `deploy/secrets-examples/webex-secret.yaml.example:5058-5072`).

Truncated in source chunk: full bodies of `deploy/agentgateway/config_bridge.py`, `deploy/agentgateway/tests/test_config_bridge.py`, `deploy/keycloak/realm-config.example.json`, `deploy/openfga/bridge/main.py`, `deploy/openfga/bridge/tests/test_grpc_bridge.py`, `deploy/openfga/bridge/tests/test_helm_values.py`, and `deploy/openfga/model.fga` were cut in the chunk, so claims above use only their visible excerpts.
**Covers:** `deploy/agentgateway/` (Dockerfile.config-bridge, config.caipe-rbac.yaml, config.yaml, config.yaml.j2, config_bridge.py, docker-compose.yml, tests/test_config_bridge.py, tests/test_static_config.py); `deploy/caipe-rbac-nginx.conf`; `deploy/data/.gitkeep`; `deploy/eks/` (argocd-application, dev-eks-auto-mode-cluster-config, dev-eks-cluster-config, dev-eks-cluster-using-existing-secrets, karpenter/README + nodepool-rag.yaml, storage/storageclass.yaml); `deploy/keycloak/` (README, docker-compose.yml, export-client-secrets.sh, realm-config-extras.json, realm-config.example.json, themes/caipe/login); `deploy/kind/` (litellm-models.example.yaml, ollama.yaml); `deploy/openfga/` (README, bridge/Dockerfile, bridge/README, bridge/audit.py, bridge/main.py, bridge/pyproject.toml, bridge/tests, init/Dockerfile, init/seed.py, model.fga); `deploy/secrets-examples/` (argocd/atlassian/backstage/github/llm/pagerduty/slack/webex examples)
