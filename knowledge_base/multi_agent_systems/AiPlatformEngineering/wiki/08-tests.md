> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# tests
**In one sentence:** The `tests/` component holds every executable check for the platform — a Slack-streaming conformance benchmark, shell integration tests, a spec-102 RBAC suite, and pytest Helm/unit tests.
## Key points
- `tests/STREAMING_CONFORMANCE.md` makes the streaming benchmark mandatory: any change touching the files in its Scope table must pass `PYTHONPATH=. uv run python tests/simulate_slack_stream.py --suite` with exit code 0 before merge (`tests/STREAMING_CONFORMANCE.md:12-16`).
- The benchmark defines 4 scenarios (`simple-chat`, `off-topic`, `rag-simple`, `rag-complex`) totalling 22 checks, last validated 2026-04-09 at 22/22, plus 6 invariants (INV-1–INV-6) where any violation is a critical regression (`tests/STREAMING_CONFORMANCE.md:4`, `tests/STREAMING_CONFORMANCE.md:39-101`, `tests/STREAMING_CONFORMANCE.md:105-131`).
- `tests/integration/` contains 7 throwaway-stack shell tests that boot real Keycloak 26.3 containers, reconcile `init-idp.sh` secrets, gate strict secrets/passwords, and pin `setup-caipe.sh` behavior for embeddings, MongoDB passwords, and sudo consent (`tests/integration/test_keycloak_idp_hint_redirect.sh:1-44`, `tests/integration/test_setup_caipe_sudo_consent.sh:1-10`).
- `tests/rbac/` is the spec-102 cross-cutting RBAC suite driven by `rbac-matrix.yaml` as the single source of truth for every gate × every persona, with pytest persona fixtures, TS/Jest and Playwright lanes run via `make test-rbac*` (`tests/rbac/README.md:9-18`, `tests/rbac/conftest.py:40-46`, `tests/rbac/rbac-matrix.yaml:1-21`).
- The cheap RBAC lane (`test-rbac-lint` → `test-rbac-pytest` → `test-rbac-jest`, no Docker) must finish inside 10 minutes and the full Docker lane inside 30 minutes per SC-008; the recorded Phase 4 baseline is 6.22 s warm (`tests/rbac/PERFORMANCE.md:6-8`, `tests/rbac/PERFORMANCE.md:22-26`).
- Top-level `tests/test_*.py` files are Helm `template`/`dry-run` chart tests (AgentGateway token auth, probes, Keycloak secret reconcile, MongoDB strict passwords, webex-bot policies, DocumentDB, dynamic-agents env) plus unit tests for agents, MCP auth, skills catalog, audit sink, and streaming marker-gate logic (`tests/test_agentgateway_provider_token_auth.py:1-10`, `tests/test_helm_probes.py:1-10`, `tests/test_webex_bot_policies.py:19-38`).
- Multimodal coverage is a fixture plus a script: `tests/fixtures/multimodal/sample.txt` with `sample.jpeg`/`sample.pdf`, exercised end-to-end by `validate_multimodal.sh` through the UI gateway → dynamic-agents path after `make e2e-test-minimal` (`tests/fixtures/multimodal/validate_multimodal.sh:1-20`, `tests/fixtures/multimodal/validate_multimodal.sh:87-101`).
---
## Streaming conformance benchmark (`STREAMING_CONFORMANCE.md`)
Active benchmark — all edits to the streaming pipeline must pass it (`tests/STREAMING_CONFORMANCE.md:4`):
```bash
PYTHONPATH=. uv run python tests/simulate_slack_stream.py --suite
```
**Exit code 0** = all checks passed. **Exit code 1** = one or more failures. Verbose per-event output adds `-v` (`tests/STREAMING_CONFORMANCE.md:12-21`).
### Scope — files covered
| File | Role (`tests/STREAMING_CONFORMANCE.md:27-35`) |
|------|------|
| `ai_platform_engineering/integrations/slack_bot/utils/ai.py` | Slack streaming event loop, StreamBuffer, finalization |
| `ai_platform_engineering/multi_agents/platform_engineer/protocol_bindings/a2a/agent.py` | A2A binding — yields streaming events from LangGraph |
| `ai_platform_engineering/multi_agents/platform_engineer/protocol_bindings/a2a/agent_executor.py` | Executor — artifact construction, deterministic chunker |
| `ai_platform_engineering/multi_agents/platform_engineer/rag_tools.py` | RAG cap wrappers, per-tool cap tracking |
| `ai_platform_engineering/utils/deepagents_custom/middleware.py` | DeterministicTaskMiddleware — RAG loop detection |
| `ai_platform_engineering/integrations/slack_bot/utils/event_parser.py` | SSE event parser (EventType enum) |
| `ai_platform_engineering/integrations/slack_bot/a2a_client.py` | A2A SSE client |
### Scenarios (22 checks)
| Scenario | Query | What it validates (`tests/STREAMING_CONFORMANCE.md:39-101`) |
|---|---|---|
| `simple-chat` | `"tell me a joke"` | No-tool path: `startStream` fires and `appendStream` carries content even with zero `TOOL_NOTIFICATION_START` events |
| `off-topic` | `"how is the weather in San Francisco?"` | Polite-decline path reaches the user with `streaming_final_answer == True` |
| `rag-simple` | `"what is agntcy"` | Core RAG path: `search` + `fetch_document`, narrative text, word-by-word final answer in > 1 chunk, response > 200 chars |
| `rag-complex` | `"compare agntcy and caipe onboarding"` | Multi-search synthesis with per-tool RAG cap isolation and plan-step streaming, response > 300 chars |
### Invariants (INV-1–INV-6)
| ID | Rule (`tests/STREAMING_CONFORMANCE.md:109-131`) |
|---|---|
| INV-1 | Every query gets a response — never an empty Slack message |
| INV-2 | No duplicate content in both `appendStream` and `stopStream.chunks` |
| INV-3 | `streaming_final_answer == True` gates `FINAL_RESULT`: skip it when True, deliver it when False |
| INV-4 | Stream opens for `is_final_answer: True` chunks even with no tool notifications (pre-stream typing guard must not swallow them) |
| INV-5 | Per-tool RAG cap isolation — capping `search` must not block `fetch_document` |
| INV-6 | Live streaming preferred — final answer via `appendStream` word-by-word, not deferred to `stopStream.chunks` |
New scenarios are added as entries in the `SCENARIOS` list in `tests/simulate_slack_stream.py`, each check a `(id, description, check_fn)` tuple over result fields `total_chars`, `streamed_chars`, `stopped_chars`, `append_text_calls`, `streaming_final_answer`, `already_streamed`, `plan_steps`, `tool_counts`, `event_counts`, `final_chunk_count`, `elapsed`, `stream_opened` (`tests/STREAMING_CONFORMANCE.md:133-153`).
## Multimodal fixtures (`fixtures/multimodal/`)
`sample.txt` is a 7-line PII-style fixture (`tests/fixtures/multimodal/sample.txt:1-7`):
```
Hi, my name is Jack
I like to eat Apples
I go to MIT
I like to put the milk in before the cereal
My last name is Sparrow
```
`validate_multimodal.sh` boots nothing itself — run `make e2e-test-minimal` first — then applies two idempotent local-dev fixups, mints a `caipe-platform` client-credentials bearer from Keycloak, creates a conversation, and uploads each fixture (`sample.txt`, `sample.jpeg`, `sample.pdf`) through the same UI gateway → dynamic-agents path (`tests/fixtures/multimodal/validate_multimodal.sh:1-20`):
```bash
./tests/fixtures/multimodal/validate_multimodal.sh
AGENT=hello-world ./tests/fixtures/multimodal/validate_multimodal.sh
```
Defaults are `GW=http://localhost:3000`, `KC=http://localhost:7080`, `AGENT=hello-world`, `FGA_HOST=http://localhost:18080`, `NET=ai-platform-engineering_default` (`tests/fixtures/multimodal/validate_multimodal.sh:35-39`). Fixup (a) aliases `caipe-ui-prod -> caipe-ui` on the docker network so the CAS authz call resolves; fixup (b) grants `service_account:<sub> user agent:<AGENT>` in OpenFGA so the decision is not DENY/NO_CAPABILITY (403) (`tests/fixtures/multimodal/validate_multimodal.sh:21-32`).
## Integration shell tests (`integration/`)
All scripts are self-contained throwaway-stack tests (docker + curl + jq + openssl), exit 0 on success, `KEEP=1` leaves containers running (`tests/integration/test_keycloak_idp_hint_redirect.sh:29-44`).
| Script | What it pins (`tests/integration/`) |
|---|---|
| `test_keycloak_idp_hint_redirect.sh` (457 lines) | IdP-redirector / `kc_idp_hint` plumbing: boots Keycloak 26.3, runs `init-idp.sh` with `IDP_*` pointing at the same Keycloak's master realm, asserts 302 to `/broker/<alias>/login` without hint, with valid hint, and no 5xx with a bogus hint |
| `test_keycloak_platform_client_reconcile.sh` (328 lines) | `caipe-platform` secret reconcile: placeholder `caipe-platform-dev-secret` present at import; unset env is a no-op; set env reconciles; second run is idempotent; new secret mints `client_credentials` tokens while the old placeholder gets `invalid_client` |
| `test_keycloak_strict_client_secrets.sh` (502 lines) | `keycloak.strictClientSecrets=true`: rejects the four dev placeholders (`caipe-ui`, `caipe-platform`, `caipe-slack-bot`, `caipe-webex-bot`), passes after rotation, and proves the rotated `caipe-platform` secret still passes the Admin REST contract (`GET /users`, `GET /clients`, `POST /users` → 200/201) |
| `test_mongodb_strict_passwords.sh` (170 lines) | `caipe-ui-mongodb.strictPasswords=true` as a Helm template-time gate via `helm template --dry-run`: placeholder `changeme` fails with a `known placeholder` + `secrets-bootstrap.md` message; real CSPRNG password succeeds; `externalSecrets.enabled=true` bypasses; strict off preserves the dev flow |
| `test_setup_caipe_embeddings_providers.sh` (243 lines) | 8 pins on the `setup-caipe.sh` embeddings matrix: 8-option menu (OpenAI, Azure OpenAI, AWS Bedrock, Cohere, Voyage AI, HuggingFace, Ollama, LiteLLM Proxy), Anthropic→Voyage note, 4 credential collectors, `llm-secret` wiring (`COHERE_API_KEY`, `HUGGINGFACEHUB_API_TOKEN`, `EMBEDDINGS_DEVICE`, `AWS_*`, `OLLAMA_BASE_URL`, `api.voyageai.com/v1`), Azure auto-heal guard, `--help` docs, factory drift guard, `detect_deployed_features` inheritance |
| `test_setup_caipe_mongodb_password.sh` (259 lines) | 5 pins on `_resolve_mongodb_password()` with a mocked kubectl: fresh `openssl rand -hex 24` password generated + persisted on first run, reused on re-run, exactly 48 hex chars with no `@:/?%`, never `changeme`, no active `changeme` literals left in `setup-caipe.sh` |
| `test_setup_caipe_sudo_consent.sh` (230 lines) | Sudo-consent policy by extracting functions from `setup-caipe.sh` into subshells with mocked `sudo`/`brew`/`curl`: `CAIPE_ALLOW_SUDO` unset/`0`/`false` denies unattended sudo, `--allow-sudo`/`--no-sudo` last-flag-wins, invalid values rejected, interactive answers cached, denied policy falls back to `$HOME/.local/bin` installs |
Key env knobs across these scripts: `KC_PORT` (per-script default host port), `KEEP=1`, `INIT_IMAGE` (autoselects `ghcr.io/cnoe-io/keycloak-init:0.5.1-rc.25` → `:latest` → local build from `build/Dockerfile.keycloak-init`), `KEYCLOAK_PLATFORM_CLIENT_SECRET`, `KEYCLOAK_UI_CLIENT_SECRET`, `KEYCLOAK_STRICT_CLIENT_SECRETS=true`, `KEYCLOAK_FORCE_IDP_REDIRECT=true`, `IDP_ALIAS` (default `upstream-oidc`) (`tests/integration/test_keycloak_idp_hint_redirect.sh:49-62`, `tests/integration/test_keycloak_strict_client_secrets.sh:75-84`).
## RBAC suite (`rbac/`)
Layout (single source of truth = `rbac-matrix.yaml`, `tests/rbac/README.md:9-18`):
```text
tests/rbac/
├── conftest.py              # pytest persona fixtures (alice, bob, carol, dave, eve, frank)
├── rbac-matrix.yaml         # single source of truth — every gate × every persona
├── fixtures/                # shared helpers (TS + Py persona token mint, audit assertions, RAG seed, stub MCP)
├── unit/
│   ├── py/                  # pytest matrix driver + per-surface tests
│   └── ts/                  # Jest matrix driver (BFF routes)
└── e2e/                     # Playwright specs — one per user story
```
Run targets (`tests/rbac/README.md:20-27`):
```bash
make test-rbac          # full suite (Jest + pytest + Playwright via the e2e compose stack)
make test-rbac-jest     # BFF unit only (~2 min)
make test-rbac-pytest   # backend unit only (~3 min)
make test-rbac-e2e      # Playwright only (~4 min)
```
There is no separate e2e compose file — the lane reuses `docker-compose.dev.yaml` with `COMPOSE_PROFILES` plus inlined `${VAR:-default}` overrides (`E2E_RUN`, `MONGODB_HOST_PORT=28017`, `RBAC_FALLBACK_*`) set via `E2E_COMPOSE_ENV` (`tests/rbac/README.md:29`).
### Personas and pytest harness
Six seeded personas: `alice_admin`, `bob_chat_user`, `carol_kb_ingestor`, `dave_no_role`, `eve_dynamic_agent_user`, `frank_service_account` (`tests/rbac/conftest.py:91-96`). `conftest.py` adds a `--rbac-online` flag (default off); tests marked `rbac_online` skip cleanly without live Keycloak, and a session-autouse fixture clears the persona token cache before/after each session (`tests/rbac/conftest.py:40-46`, `tests/rbac/conftest.py:69-78`). The persona fixture is parametrised over `PERSONAS` and the Keycloak base URL defaults to `KEYCLOAK_URL=http://localhost:7080` (`tests/rbac/conftest.py:99-108`).
### Matrix, fixtures, unit and e2e
`rbac-matrix.yaml` (2778 lines) starts from a T038 smoke entry and grows per user-story phase; the matrix linter hard-fails the build if any `requireRbacPermission` / `require_rbac_permission` call site is missing (FR-010, SC-006) (`tests/rbac/rbac-matrix.yaml:1-21`):
```yaml
version: 1
routes:
  - id: ui-bff-admin-teams-list
    surface: ui_bff
    method: GET
    path: /api/admin/teams
    resource: admin_ui
    scope: view
```
Expectations use per-persona `status` + `reason` (e.g. `alice_admin: 200`, others `403 DENY_NO_CAPABILITY`) (`tests/rbac/rbac-matrix.yaml:22-40`). Fixtures exist in parallel TS + Py implementations (`keycloak`, `identity_groups`, audit helpers, `rebac_resources`, `slack_rebac`, `webex_rebac`) with a `test_fixture_parity.py` cross-check; `end_to_end/` adds `_lib.sh` plus live DM/1:1/team-grant shell specs for Slack, Webex, and WebUI (`tests/rbac/README.md:13`, `tests/rbac/end_to_end/`). Unit lanes hold the pytest matrix driver (`matrix_driver.py`), audit/JWKS/Keycloak-authz/realm-extras/lint tests, and the Jest universal matrix + ReBAC transition tests; `e2e/` holds one Playwright spec per user story (`story-1-admin-ui`, `story-7-matrix-completeness`, graph/access-checker, identity-group-sync, manual-team-management, policy-authoring, Slack-channel and Webex-space ReBAC) with `playwright.config.ts`, `persona-fixture.ts`, and `package.json` (`tests/rbac/README.md:14-17`). Performance is tracked in `PERFORMANCE.md` with `make test-rbac-up` boot steps and a story-1 blocker note (realm `registrationEmailAsUsername: true` vs `alice_admin` password-grant → `invalid_grant`, fixes tracked as T128–T130) (`tests/rbac/PERFORMANCE.md:45-68`).
## Helm chart template tests (`test_*.py`, chart scope)
Rendered with `helm template`/`helm install --dry-run` and skipped when `helm` is absent (`pytestmark = pytest.mark.skipif(shutil.which("helm") is None, ...)`) (`tests/test_webex_bot_policies.py:16`):
- `test_agentgateway_provider_token_auth.py` — AgentGateway provider-token passthrough rendering (`tests/test_agentgateway_provider_token_auth.py:1-10`).
- `test_caipe_ui_credential_secret_refs.py`, `test_caipe_ui_keycloak_admin_client_env.py`, `test_caipe_ui_oauth_connectors.py`, `test_caipe_ui_webex_link_config.py` — CAIPE UI chart env/secret-ref wiring.
- `test_documentdb_helm.py`, `test_dynamic_agents_chart_caipe_api_url.py`, `test_dynamic_agents_chart_keycloak_env.py`, `test_rag_web_ingestor_chart.py` — datastore and agent chart values rendering.
- `test_helm_probes.py` (398 lines) — container probe definitions.
- `test_keycloak_bot_secret_stability.py`, `test_keycloak_idp_groups_mapper.py`, `test_keycloak_platform_client_secret_reconcile.py`, `test_keycloak_ui_client_secret_reconcile.py`, `test_keycloak_strict_client_secrets.py` — Keycloak client-secret reconcile/strict-mode rendering, mirroring the integration shell tests above.
- `test_mongodb_strict_passwords.py` (257 lines) — Python counterpart of the MongoDB strict-passwords gate.
- `test_openfga_single_model_artifact.py`, `test_validate_fga_create_paths.py` — OpenFGA model artifact and create-path validation.
- `test_webex_bot_policies.py` — renders `webex-bot.bots` JSON via `--set-json` with `tags.webex-bot=true`, asserting runtime-owned policy (`WEBEX_INTEGRATION_BOTS_JSON` ConfigMap holds the bots verbatim, no token values), allowlist defaults, and rejections (`directMessages.defaultAgentId is required`, `spaces.defaultTeamSlug is required`, `inline tokens are forbidden` with the plaintext absent from stdout) (`tests/test_webex_bot_policies.py:19-38`, `tests/test_webex_bot_policies.py:50-111`).
## Agent, tool, and platform unit tests (`test_*.py`, Python scope)
- `test_aws_agent_tools.py` — `EKSKubectlTool` secret restriction and output sanitization; run with `PYTHONPATH=. uv run pytest tests/test_aws_agent_tools.py -v` (`tests/test_aws_agent_tools.py:5-12`).
- `test_caipe_skills_helper.py`, `test_skills_catalog.py` — skills catalog consistency, precedence, backend sync, and the default `SKILL.md` folder-per-skill loader (`TestDefaultLoader.test_load_from_folder_layout`); run with `PYTHONPATH=. uv run pytest tests/test_skills_catalog.py -v` (`tests/test_skills_catalog.py:1-20`).
- `test_audit_stdout_sink.py`, `test_rbac_pdp_metrics.py`, `test_validate_rbac_docs.py` — audit sink, PDP metrics, and RBAC docs validation.
- `test_mcp_auth_middleware.py` — `MCPAuthMiddleware` and `get_request_token` across `none` / `shared_key` / `oauth2` modes, public-path + OPTIONS bypass, SSE `text/event-stream` errors (`SHARED_KEY = "test-" + "mcp-key-" + "abc123"`, `PUBLIC_PATHS = ["/healthz"]`) (`tests/test_mcp_auth_middleware.py:10-32`).
- `test_mcp_dockerfile_venv_layout.py`, `test_middleware_toggles.py`, `test_get_token_script.py` — venv layout, middleware toggles, token script.
- `test_slack_narrative_streaming.py`, `test_marker_gate_buffer_flush.py` — streaming logic: the marker-gate tests reproduce `agent.py stream()` branches (`[FINAL ANSWER]` / `[FINAL_ANSWER]` markers, `_pre_marker_buffer` flush at tool-call boundaries, `is_narration` vs `is_final_answer` tagging, leading-newline stripping) without mocking the LangGraph async generator (`_MARKER = "[FINAL ANSWER]"`, `_MARKER_ALT = "[FINAL_ANSWER]"`) (`tests/test_marker_gate_buffer_flush.py:1-30`).
## Truncated files in this chunk
The chunk excerpts for these 9 files are cut off mid-file, so only the visible portion is grounded above: `tests/integration/test_keycloak_idp_hint_redirect.sh`, `tests/integration/test_keycloak_platform_client_reconcile.sh`, `tests/integration/test_keycloak_strict_client_secrets.sh`, `tests/rbac/rbac-matrix.yaml` (2778 lines, excerpt cut), `tests/test_aws_agent_tools.py`, `tests/test_caipe_ui_keycloak_admin_client_env.py`, `tests/test_helm_probes.py`, `tests/test_marker_gate_buffer_flush.py`, `tests/test_skills_catalog.py`.
**Covers:** `tests/STREAMING_CONFORMANCE.md`, `tests/fixtures/multimodal/`, `tests/integration/`, `tests/rbac/` (`PERFORMANCE.md`, `README.md`, `conftest.py`, `e2e/`, `end_to_end/`, `fixtures/`, `rbac-matrix.yaml`, `unit/py/`, `unit/ts/`), `tests/test_*.py` (84 source files total)
