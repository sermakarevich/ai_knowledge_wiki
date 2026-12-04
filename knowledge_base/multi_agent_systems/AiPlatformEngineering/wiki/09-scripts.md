> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Scripts
**In one sentence:** The `scripts/` component is the repo's set of one-shot migrations, backfills, linters, validators, and operator utilities that keep OpenFGA tuples, Mongo membership state, Keycloak roles, RBAC matrices, charts, and audit logs consistent.
## Key points
- Derives agent-scoped OpenFGA `caller` tuples from `dynamic_agents.allowed_tools` and diffs them against existing tuples for idempotent writes (`scripts/backfill-agent-tool-openfga.ts:1369`, `scripts/backfill-agent-tool-openfga.ts:1424`).
- Derives universal ReBAC migration plans (team membership, resource grants, default-agent `user:*` grant) with dry-run/apply, force, and migration-record tracking (`scripts/backfill-universal-rebac.ts:1883`, `scripts/__tests__/backfill-universal-rebac.test.ts:310`).
- Migrates legacy embedded `teams.members[]` into canonical `team_membership_sources` rows then `$unset`s the array via a pure planning function (`scripts/migrate-canonical-team-membership.ts:3932`, `scripts/migrate-canonical-team-membership.ts:4047`).
- Repairs bare AgentGateway MCP endpoints to canonical `http://agentgateway:4000/mcp/<server_id>` while refusing config-driven, direct-upstream, and non-HTTP rows (`scripts/fix-mcp-endpoint-routing.ts:2819`, `scripts/fix-mcp-endpoint-routing.ts:2868`).
- Generates and validates the RBAC matrix (`tests/rbac/rbac-matrix.yaml`) against live `requireRbacPermission` / `require_rbac_permission` call sites and realm config (`scripts/generate-rbac-matrix-us1.py:3439`, `scripts/validate-rbac-matrix.py:5307`, `scripts/validate-realm-config.py:5589`).
- Reconciles Keycloak realm state from Mongo (slug-keyed `team_member:<slug>` roles, legacy-role cleanup) and guards chart symlinks and deprecated `requireAdmin` gates (`scripts/reconcile-keycloak-from-mongo.sh:4495`, `scripts/check-no-new-requireAdmin.sh:2040`, `scripts/check-keycloak-init-symlinks.sh:1981`).
- Backfills RAG `metadata.acl_tags=["__public__"]` in Milvus, converts legacy `allowed_tools: []` to `true`, and ships RBAC audit decisions to stdout/Fluent Bit without blocking authz (`scripts/rag-doc-acl-migration.py:4229`, `scripts/migrate_allowed_tools_boolean.js:4168`, `scripts/audit-log-shipping/README.md:1191`).
---
## OpenFGA backfills
Pure planners plus Mongo/OpenFGA I/O wrappers, dry-run by default.

`scripts/backfill-agent-tool-openfga.ts:1304`:
```
export const MIGRATION_ID = "openfga_agent_tool_backfill_v1";
const DEFAULT_STORE_NAME = "caipe-openfga";
const OPENFGA_ID_PATTERN = /^[A-Za-z0-9][A-Za-z0-9._~@|*+=,/-]{0,191}$/;
```

`scripts/backfill-agent-tool-openfga.ts:1369` exports `deriveAgentToolBackfillPlan(agents: DynamicAgentDoc[])`, which maps `allowed_tools` entries to `{ user: "agent:<id>", relation: "caller", object: "tool:<server>/<tool>" }` (`scripts/backfill-agent-tool-openfga.ts:1401`), defaults empty tool lists to `["*"]` (`scripts/backfill-agent-tool-openfga.ts:1394`), and counts `agentsScanned/agentsWithTools/tuplesPlanned/invalidIdentifiers` (`scripts/backfill-agent-tool-openfga.ts:1415`). `scripts/backfill-agent-tool-openfga.ts:1424` exports `buildAgentToolTupleDiff({ desiredTuples, existingTuples })` returning `{ writes, deletes }` (`scripts/backfill-agent-tool-openfga.ts:1432`). CLI requires `MONGODB_URI`, defaults `MONGODB_DATABASE` to `ai_platform_engineering`, and requires `OPENFGA_HTTP` only when `--apply` is set (`scripts/backfill-agent-tool-openfga.ts:1510`).

`scripts/backfill-universal-rebac.ts:1561`:
```
export const MIGRATION_ID = "openfga_relationship_backfill_v1";
export const MIGRATION_SOURCE_ID = "backfill-universal-rebac";
const DEFAULT_STORE_NAME = "caipe-openfga";
const DEFAULT_MODEL_PATH = "deploy/openfga/model.fga";
const PLATFORM_CONFIG_ID = "platform_settings";
```

`scripts/backfill-universal-rebac.ts:1836` exports `resolveDefaultAgent({ platformConfig, envDefaultAgentId, dynamicAgents })` preferring DB `default_agent_id` over env (`scripts/backfill-universal-rebac.ts:1841`). `scripts/backfill-universal-rebac.ts:1883` exports `deriveMigrationPlan(input: DeriveMigrationPlanInput)` emitting team-membership tuples (`scripts/backfill-universal-rebac.ts:1930`), `team_membership_sources` provenance rows (`scripts/backfill-universal-rebac.ts:1932`), and resource grants for `agents/agent_admins/tools/knowledge_bases/skills/tasks` (`scripts/backfill-universal-rebac.ts:1951`). Tests cover dry-run no-write (`scripts/__tests__/backfill-universal-rebac.test.ts:310`), completed-record skip (`scripts/__tests__/backfill-universal-rebac.test.ts:347`), forced idempotent re-apply (`scripts/__tests__/backfill-universal-rebac.test.ts:367`), and failure recording (`scripts/__tests__/backfill-universal-rebac.test.ts:389`).

| Flag / env | Meaning |
|---|---|
| `apply: boolean`, `force: boolean` | `runBackfill({ apply, force, now, modelText, collections, openFga, envDefaultAgentId })` (`scripts/backfill-universal-rebac.ts:1722`) |
| `MONGODB_URI` / `MONGODB_DATABASE` | Source collections for backfills (`scripts/backfill-agent-tool-openfga.ts:1511`) |
| `OPENFGA_HTTP`, `OPENFGA_STORE_ID`, `OPENFGA_STORE_NAME` | Tuple read/write target (`scripts/backfill-agent-tool-openfga.ts:1529`) |

`scripts/rollback-universal-rebac-tuples.ts:4751` requires `MONGODB_URI`, `MONGODB_DATABASE`, and `SOURCE_ID`, with `APPLY === "true"` gating writes (`scripts/rollback-universal-rebac-tuples.ts:4754`); apply path marks `rebac_relationships` as `revoked`, `team_membership_sources` as `removed`, and `slack_channel_grants` as `revoked` (`scripts/rollback-universal-rebac-tuples.ts:4779`).

## Team-membership canonical migration
`scripts/migrate-canonical-team-membership.ts:3860`:
```
export const MIGRATION_ID = "canonical_team_membership_v1";
export const MIGRATION_ACTOR = `migration:${MIGRATION_ID}`;
```

`scripts/migrate-canonical-team-membership.ts:3917` exports `normalizeRelationship(role)` collapsing `owner`/`admin` to `"admin"` and `member` to `"member"` (`scripts/migrate-canonical-team-membership.ts:3919`). `scripts/migrate-canonical-team-membership.ts:3932` exports `planCanonicalTeamMembershipMigration({ teams, existingSources, now })` keyed on `${teamSlug}:${email}` (`scripts/migrate-canonical-team-membership.ts:3985`), skipping already-canonical rows for idempotency (`scripts/migrate-canonical-team-membership.ts:3986`). Apply upserts on `(team_slug, user_email, source_type)` and `$unset`s `members` with ObjectId-or-string `_id` handling (`scripts/migrate-canonical-team-membership.ts:4052`, `scripts/migrate-canonical-team-membership.ts:4076`). CLI is dry-run unless `APPLY=true` with `MONGODB_URI` (`scripts/migrate-canonical-team-membership.ts:4093`). Covered by `scripts/__tests__/migrate-canonical-team-membership.test.ts:887`.

## MCP endpoint routing repair
`scripts/fix-mcp-endpoint-routing.ts:2770` sets `MIGRATION_ID = "mcp_endpoint_routing_repair_v1"` (`scripts/fix-mcp-endpoint-routing.ts:2770`). `scripts/fix-mcp-endpoint-routing.ts:2819` exports `normalizeMcpEndpointForServer({ endpoint, serverId, agentGatewayBaseUrl })`, returning `undefined`/`""` untouched and rewriting gateway origins to `${base}/mcp/${serverId}` (`scripts/fix-mcp-endpoint-routing.ts:2825`). `scripts/fix-mcp-endpoint-routing.ts:2868` exports `buildRepairPlan(servers, agentGatewayBaseUrl)` with reasons `bare_gateway_base | gateway_root_only | wrong_target_suffix | trailing_slash` (`scripts/fix-mcp-endpoint-routing.ts:2783`) and counts `scanned/healthy/untouchedDirectUpstream/untouchedNonHttpTransports/untouchedConfigDriven/proposed` (`scripts/fix-mcp-endpoint-routing.ts:2792`). Config-driven rows are never mutated (`scripts/fix-mcp-endpoint-routing.ts:2902`). CLI env:

| Env | Default |
|---|---|
| `MONGODB_URI` (required) | — (`scripts/fix-mcp-endpoint-routing.ts:2956`) |
| `MONGODB_DATABASE` | `ai_platform_engineering` (`scripts/fix-mcp-endpoint-routing.ts:2945`) |
| `MCP_SERVERS_COLLECTION` | `mcp_servers` (`scripts/fix-mcp-endpoint-routing.ts:2946`) |
| `AGENT_GATEWAY_URL` / `AGENTGATEWAY_URL` | `http://agentgateway:4000` (`scripts/fix-mcp-endpoint-routing.ts:2947`) |

Covered by `scripts/__tests__/fix-mcp-endpoint-routing.test.ts:514`.

## RBAC matrix, realm, and create-path gates
`scripts/generate-rbac-matrix-us1.py:3454` writes between `BEGIN_MARK`/`END_MARK` into `tests/rbac/rbac-matrix.yaml` (`scripts/generate-rbac-matrix-us1.py:3458`), with `ALLOW_TABLE` mapping `(resource, scope)` to allowed personas (`scripts/generate-rbac-matrix-us1.py:3482`) and a hand-curated `ROUTES` inventory (`scripts/generate-rbac-matrix-us1.py:3515`). `scripts/append-pending-rbac-entries.py:1086` appends `migration_status: pending` entries between `BEGIN_MARK`/`END_MARK` for legacy `requireAdmin` routes (`scripts/append-pending-rbac-entries.py:1064`), listing 13 `PENDING` routes such as `POST /api/llm-models` and `POST /api/policies` (`scripts/append-pending-rbac-entries.py:1090`).

`scripts/validate-rbac-matrix.py:5346`:
```
MATRIX_PATH = REPO_ROOT / "tests" / "rbac" / "rbac-matrix.yaml"
REALM_CONFIG_PATH = REPO_ROOT / "deploy" / "keycloak" / "realm-config.json"
```
It scans `ui/src/app/api/**/route.ts` for `requireRbacPermission` and `ai_platform_engineering/**/server.py` + `__main__.py` for `require_rbac_permission` (`scripts/validate-rbac-matrix.py:5349`), requires all six `REQUIRED_PERSONAS` per entry (`scripts/validate-rbac-matrix.py:5355`), and validates OpenFGA `relation: can_use` / `object_type: agent` entries (`scripts/validate-rbac-matrix.py:5520`).

`scripts/validate-realm-config.py:5618` checks `realm-config.example.json`, `realm-config-extras.json`, and `resource-catalog.generated.ts` (`scripts/validate-realm-config.py:5618`), enforcing `version: 1` and `pdp_unavailable_fallback` mode `deny_all | realm_role` (`scripts/validate-realm-config.py:5671`). `scripts/extract-rbac-resources.py:2648` emits `ui/src/lib/rbac/resource-catalog.generated.ts` from `requireRbacPermission` / `require_rbac_permission` regexes (`scripts/extract-rbac-resources.py:2656`). `scripts/validate-fga-create-paths.py:5152` asserts each ownable type (`knowledge_base`, `data_source`, `mcp_tool`, `agent`, `mcp_server`, `llm_model`) has a defined and production-called `reconcile*Relationships` helper (`scripts/validate-fga-create-paths.py:5152`). `scripts/check-no-new-requireAdmin.sh:2061` diffs shared `requireAdmin` hits against `migration_status: pending` allowlist, wired into `make test-rbac-lint` (`scripts/check-no-new-requireAdmin.sh:2056`). `scripts/validate_rbac_docs.py:5851` gates `RBAC_PATHS` changes on updating a `CANONICAL_DOCS` RBAC doc (`scripts/validate_rbac_docs.py:5878`).

## Keycloak and identity maintenance
`scripts/check-keycloak-init-symlinks.sh:2003` expects `deploy/keycloak/init-idp.sh` and `init-token-exchange.sh` to symlink into `charts/.../keycloak/scripts/` (`scripts/check-keycloak-init-symlinks.sh:2003`). `scripts/cleanup-local-keycloak-legacy-roles.py:2485` deletes `LEGACY_ROLE_NAMES` (`admin`, `admin_user`, `chat_user`, `team_member`, `kb_admin`) and `LEGACY_ROLE_PREFIXES` (`team_member:`, `kb_reader:`, …) (`scripts/cleanup-local-keycloak-legacy-roles.py:2485`), configured by `KEYCLOAK_ADMIN`, `KEYCLOAK_ADMIN_PASSWORD`, `KC_URL`, `KC_REALM`, `DRY_RUN` (`scripts/cleanup-local-keycloak-legacy-roles.py:2513`). `scripts/reconcile-keycloak-from-mongo.sh:4530` defaults `KC_URL=http://localhost:7080`, `KC_REALM=caipe`, `MONGO_CONTAINER=caipe-mongodb-dev` (`scripts/reconcile-keycloak-from-mongo.sh:4530`), ensures slug-keyed `team_member:<slug>` roles matching OpenFGA tuples (`scripts/reconcile-keycloak-from-mongo.sh:4500`), renames legacy `team_member:<ObjectId>` roles (`scripts/reconcile-keycloak-from-mongo.sh:4616`), and optionally cleans stale roles via `CLEAN_STALE_TEAM_ROLES` / `DELETE_STALE_TEAM_ROLES` (`scripts/reconcile-keycloak-from-mongo.sh:4525`).

## Data, docs, and ops utilities
`scripts/rag-doc-acl-migration.py:4286` sets `PUBLIC_TAG = "__public__"` (`scripts/rag-doc-acl-migration.py:4286`), never overwrites existing `acl_tags` and skips `_`-prefixed collections (`scripts/rag-doc-acl-migration.py:4265`):

| Flag | Default |
|---|---|
| `--milvus-uri` (`$MILVUS_URI`) | `http://localhost:19530` (`scripts/rag-doc-acl-migration.py:4428`) |
| `--collection` / `--exclude` | all non-internal / none (`scripts/rag-doc-acl-migration.py:4433`) |
| `--batch-size` | `1000` (`scripts/rag-doc-acl-migration.py:4444`) |
| `--dry-run` | log only (`scripts/rag-doc-acl-migration.py:4450`) |

`scripts/migrate_allowed_tools_boolean.js:4185` runs `db.getSiblingDB('caipe')` and rewrites `dynamic_agents.allowed_tools.<server>: []` to `true` (`scripts/migrate_allowed_tools_boolean.js:4185`). `scripts/init-credential-mongo-indexes.ts:3635` requires `MONGODB_URI` and `MONGODB_DATABASE` then ensures `buildCredentialIndexSpecs()` indexes (`scripts/init-credential-mongo-indexes.ts:3648`). `scripts/generate-helm-chart-docs.sh:3048` resolves `OCI_REGISTRY=oci://ghcr.io/caipe-io/charts/ai-platform-engineering` across `PARENT_CHARTS=(ai-platform-engineering rag-stack)` (`scripts/generate-helm-chart-docs.sh:3048`) and runs `helm-docs` plus MDX escaping (`scripts/generate-helm-chart-docs.sh:3193`). `scripts/check_pinned_deps.py:2199` requires `==` pins in `pyproject.toml` and exact versions in `package.json` (`scripts/check_pinned_deps.py:2199`). `scripts/check_uv_lock_sync.sh:2451` runs `uv lock --locked` per `uv.lock` (`scripts/check_uv_lock_sync.sh:2451`). `scripts/scan-packaged-skills.sh:4834` scans `SKILLS_DIR` with `skill-scanner scan-all --recursive --policy ${POLICY}` gated by `SKILL_SCANNER_GATE`/`SKILL_SCANNER_FAIL_ON` (`scripts/scan-packaged-skills.sh:4851`). `scripts/locustfile.py:3694` benchmarks with `NEXTAUTH_SECRET` (required), `LOCUST_USER_EMAIL`, `CAIPE_ORG_KEY` (`scripts/locustfile.py:3694`). `scripts/triage/classify-open-issues.mjs:4889` takes `--repo`, `--out`, `--stale-days` (defaults `caipe-io/ai-platform-engineering`, `open-issues-classification.html`, `90`) (`scripts/triage/classify-open-issues.mjs:4895`). `scripts/audit-log-shipping/README.md:1202` enables additive stdout audit lines via `AUDIT_STDOUT_ENABLED=true` with `AUDIT ` prefix (`scripts/audit-log-shipping/README.md:1202`), parsed by `fluent-bit.conf` grep/parser/modify chain tagging `audit.rbac` (`scripts/audit-log-shipping/fluent-bit.conf:1268`).

**Covers:** `scripts/backfill-agent-tool-openfga.ts`, `scripts/backfill-universal-rebac.ts`, `scripts/rollback-universal-rebac-tuples.ts`, `scripts/migrate-canonical-team-membership.ts`, `scripts/fix-mcp-endpoint-routing.ts`, `scripts/__tests__/backfill-agent-tool-openfga.test.ts`, `scripts/__tests__/backfill-universal-rebac.test.ts`, `scripts/__tests__/fix-mcp-endpoint-routing.test.ts`, `scripts/__tests__/migrate-canonical-team-membership.test.ts`, `scripts/generate-rbac-matrix-us1.py`, `scripts/append-pending-rbac-entries.py`, `scripts/validate-rbac-matrix.py`, `scripts/validate-realm-config.py`, `scripts/validate-fga-create-paths.py`, `scripts/extract-rbac-resources.py`, `scripts/check-no-new-requireAdmin.sh`, `scripts/validate_rbac_docs.py`, `scripts/check-keycloak-init-symlinks.sh`, `scripts/cleanup-local-keycloak-legacy-roles.py`, `scripts/reconcile-keycloak-from-mongo.sh`, `scripts/rag-doc-acl-migration.py`, `scripts/migrate_allowed_tools_boolean.js`, `scripts/init-credential-mongo-indexes.ts`, `scripts/generate-helm-chart-docs.sh`, `scripts/check_pinned_deps.py`, `scripts/check_uv_lock_sync.sh`, `scripts/scan-packaged-skills.sh`, `scripts/locustfile.py`, `scripts/triage/classify-open-issues.mjs`, `scripts/audit-log-shipping/README.md`, `scripts/audit-log-shipping/fluent-bit.conf`
