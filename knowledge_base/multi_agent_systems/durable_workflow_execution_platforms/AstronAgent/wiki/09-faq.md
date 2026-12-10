[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# faq
**In one sentence:** The `faq/` component answers setup, configuration, model, feature-use, and troubleshooting questions for deploying and operating AstronAgent.
## Key points
- `faq/` contains 5 source files: `config.md`, `features.md`, `models.md`, `setup.md`, `troubleshooting.md` (09-faq.md:5).
- `config.md` fixes Casdoor login loops by requiring Casdoor `origin` and `redirect_uri` to match the browser address and checking the Application callback on port 8000 (faq/config.md:5).
- `features.md` splits runtime responsibility: Java (Console/hub) handles management APIs while Python Workflow Service executes workflow logic, on separate databases `astron_console` and `workflow` (faq/features.md:92).
- `models.md` documents two coexisting model setups: bound Spark-platform apps versus any OpenAI-compatible third-party model added via Model Management (faq/models.md:74).
- `setup.md` attributes `Download failed`/slow pulls to Docker Hub access from China and prescribes domestic mirror configuration plus `ghcr.io/` → mirror replacement in `docker-compose.yaml` (faq/setup.md:5).
- `troubleshooting.md` treats `Validate failed: Migrations have failed validation` as Flyway conflict, fixed by `docker compose down -v` in test or repairing `flyway_schema_history` in production (faq/troubleshooting.md:15).
- `features.md` was truncated in the source chunk (3855 more characters cut), so claims cover only the visible portion (09-faq.md:423).
---
## config.md — 配置与认证
Covers login-loop, default accounts, HTTPS, 403, env/port changes, org switching, and disabling signup.

- Login loop / localhost redirect: `Casdoor 的 origin 和 redirect_uri 必须与浏览器访问的地址一致` and check the Application callback in the Casdoor admin backend (default port 8000) (faq/config.md:5).
- Default credentials:
  | System | Account | Password |
  |---|---|---|
  | Casdoor (admin backend) | `admin` | `123` |
  | Ragflow | self-register | — |

  (faq/config.md:8).
- Casdoor HTTPS: built-in Casdoor config may not support HTTPS directly; add an Nginx reverse proxy in front for SSL/HTTPS (faq/config.md:13).
- App-creation 403: usually permission/auth; check env vars such as API Key/Secret against deployment docs (faq/config.md:18).
- IP/port change not taking effect: after editing `.env` or `docker-compose.yaml` must restart:
  ```
  docker compose down
  docker compose up -d
  ```
  (faq/config.md:22).
- Switching organizations: supported; client login is Casdoor-based, configure orgs/users per the authenticated deployment guide (faq/config.md:27).
- Disabling open registration in `astron-agent-app`:
  ```
  1. 登录 Casdoor 控制台（默认 8000 端口）。
  2. 进入 `astron-agent-app` 应用的编辑页面。
  3. 找到「启用注册」开关并关闭，保存退出即可。
  ```
  After that new users cannot self-register; admins add them in Casdoor (faq/config.md:31).

## features.md — 功能与使用
Covers agent creation, workflow schema errors, knowledge base, virtual humans, variables, custom components, MCP, RAG, publishing, runtime split, observability, HTTPS, import/export, file fields, and SkillHub.

- One-sentence agent creation failure: bind AstronAgent to an iFlytek open-platform app and claim model quota, or click skip to use a third-party model (faq/features.md:5).
- Workflow `Unknown column` failure: DB schema is behind; check backend logs for `Unknown column 'module_id'` or `type` and run e.g.:
  ```
  alter table c_param add column module_id varchar(50) DEFAULT NULL
  ```
  (faq/features.md:10).
- Knowledge Base:
  - Upload failure: check MinIO health, ports `18998/18999`, Agent↔RAGFlow↔MinIO connectivity and env vars (faq/features.md:19).
  - Sync is one-way Agent upload → RAGFlow; files uploaded directly in RAGFlow must be linked on the Agent side (faq/features.md:22).
  - Spark knowledge base enables Rerank by default (faq/features.md:23).
- Virtual humans (`https://virtual-man.xfyun.cn/`): apply for service, get the app triple, fill the corresponding `.env` entries, then start/restart `docker compose`; insecure origins need `chrome://flags/#unsafely-treat-insecure-origin-as-secure` with `Insecure origins treated as secure` enabled for e.g. `http://172.29.192.11` because `navigator.mediaDevices` requires HTTPS or localhost (faq/features.md:25).
- Variables: reference upstream/global outputs with `{{变量名}}`; inside iteration nodes use the current item variable such as `item` (faq/features.md:53).
- Custom atomic components: currently requires code changes plus manual DB atom-tree updates (faq/features.md:58).
- MCP support: MCP works as a standalone `MCP 节点` in workflows and as a tool inside Agent decision nodes (faq/features.md:62).
- RAG quoting: early conversational Agents may have a knowledge-base bug — update images; workflow mode is more stable; retrieved content is filled into the Prompt, and hallucination is constrained via prompts like `请仅依据检索到的内容回答，如果检索内容中没有答案，请直接回复不知道，不要编造` (faq/features.md:66).
- Publishing review: personal space needs no review; team/enterprise space lets Owner/Admin publish directly while Member publishes to market/API channels require Owner/Admin approval (faq/features.md:85).
- Runtime split:
  | Side | Responsibility |
  |---|---|
  | Java (Console backend / hub) | Management APIs: CRUD, auth, config |
  | Python (Workflow Service) | Engine execution: parse logic, schedule nodes |

  Default is one MySQL instance with independent DBs `astron_console` and `workflow` (faq/features.md:92).
- Observability/Trace (off by default): uncomment `elasticsearch`, `kibana`, `kafka`, `logstash` in `docker-compose.yaml`, set `KAFKA_ENABLE=1`, restart, then view call chains in workflow Trace logs (faq/features.md:99).
- HTTPS access: add HTTPS endpoint and change `CONSOLE_DOMAIN`, expose HTTPS/Casdoor ports and map cert files in `docker-compose.yaml` nginx service, adapt `docker/astronAgent/nginx/nginx.conf` (full `nginx.conf` with `:80`→HTTPS redirect, `:443` frontend/backend/SSE proxies, and `:8000` Casdoor proxy with `ssl_certificate /etc/nginx/certs/localhost.pem`) (faq/features.md:107).
- Workflow import/export: export from list/orchestration menu; import entry is `导入工作流` on the creation/template-selection page; upload must be `yml`/`yaml` ≤ 20M (faq/features.md:337).
- Start-node `file` (e.g. pdf) fields: no built-in file-parse node; route via plugin/API/code nodes, RPA nodes, or upload to knowledge base then RAG retrieval rather than feeding files directly to LLM nodes (faq/features.md:346).
- SkillHub in Agent: import skills under Skill config; each skill yields `read_skill_*` (reads `SKILL.md`/relative paths like `references/beijing.md`, no sandbox) and `run_skill_*` (executes in script sandbox, requires admin-configured sandbox); it cannot read arbitrary local files and multi-script skills must document dispatch in `SKILL.md` (faq/features.md:354).
- Truncation note: `features.md` source is cut at `... (truncated, 3855 more characters)` (09-faq.md:423); content beyond SkillHub is not covered.

## models.md — 模型与AI功能
Covers empty model lists, OpenAI-compatible setup, blacklist, token usage, local services, OCR, Spark RAG, membership, and long-reasoning models.

- Empty model dropdown: add models in Astron Console Model Management and ensure containers can reach external APIs (Spark, DeepSeek, OpenAI) (faq/models.md:3).
- DeepSeek / OpenAI-compatible: create model in Model Management, fill API URL and API Key (faq/models.md:8).
- Local-model blacklist IP error: default config blocks private ranges; delete/clear `config_info` rows where `category = 'NETWORK_SEGMENT_BLACK_LIST'` (faq/models.md:14).
- `消耗 0 token` with success: some models return `usage=null` via OpenAI SDK (faq/models.md:20).
- Local services for Agent calls:
  | Rule | Value |
  |---|---|
  | Do not use | `localhost`, `127.0.0.1` (points at container itself) |
  | Use instead | host LAN IP like `192.168.x.x` or `host.docker.internal` |
  | Private-range block | edit `config_info` (or `config_info_en`) blacklist |

  (faq/models.md:27).
- Image/OCR plugin errors: set `PLATFORM_APP_ID`, `PLATFORM_API_KEY`, `PLATFORM_API_SECRET` in `.env` and ensure the APPID has image/OCR permission on the iFlytek platform (faq/models.md:37).
- Spark knowledge base resources:
  ```
  cd astron-agent/docs/
  open xinghuo_rag_tool.html
  wget https://raw.githubusercontent.com/iflytek/astron-agent/refs/heads/main/docs/xinghuo_rag_tool.html
  ```
  Flow: open capability at `https://console.xfyun.cn/services/aidoc`, create base, get `XINGHUO_DATASET_ID`, set env `XINGHUO_DATASET_ID`, use `xinghuo_rag_tool` (needs browser-opened html) (faq/models.md:42).
- Web (`agent.xfyun.cn`) membership/token cannot be shared with self-hosted; self-hosted quotas come from `https://www.xfyun.cn` or `https://maas.xfyun.cn` (faq/models.md:59).
- Spark model in RAGFlow ineffective: RAGFlow (third-party) does not support Spark models including embeddings; skip RAGFlow or use other embeddings; Astron itself and standard OpenAI-protocol Spark calls work (faq/models.md:67).
- Two coexisting model options: (1) bind Astron Agent to an iFlytek open-platform app and claim quota for Spark models; (2) add any OpenAI-compatible model under Model Management → New Model where `model` must be the real third-party model name while display name/description are free-form (faq/models.md:74).
- Long-reasoning models (e.g. `deepseek-reasoner`) timeouts: switch to non-reasoning model like `deepseek-chat`; `CODE_EXEC_TIMEOUT_SEC` adjustment is limited because core timeout is hard to change (faq/models.md:88).
- Third-party (e.g. silicon-flow) image/video generation: not supported in open edition (relies on iFlytek paid resource packs); text models accept any OpenAI-compatible endpoint (faq/models.md:94).

## setup.md — 安装与启动
Covers image pulls, ports, 404/502, Docker requirement, updates, Windows, 500 errors, port 80, `latest` tag, ARM, data loss, and RPA client.

- Pull `Download failed`/slow: configure domestic mirrors in `/etc/docker/daemon.json` (e.g. `ghcr.nju.edu.cn` for `ghcr.io`), replace `ghcr.io/` in `docker-compose.yaml`, ensure network/proxy (faq/setup.md:3).
- Port occupied: defaults `8000` (Casdoor), `80` (Nginx), `18998` (MINIO); change mappings in `.env`; `docker compose down` to clear old containers (faq/setup.md:9).
- Post-deploy 404/502: run `docker compose logs -f` (check `astron-agent-console-hub`/`nginx`), wait for first-time init, verify `.env` `HOST_BASE_ADDRESS` is public IP/domain for remote deploys (faq/setup.md:14).
- Docker is required for containerized deployment (faq/setup.md:19).
- Update flow:
  ```
  git pull origin main
  docker compose pull
  docker compose down
  docker compose up -d
  ```
  DB-field changes may need migration; `docker compose down -v` resets all data (destructive) (faq/setup.md:21).
- Windows: use Docker Desktop 4.x+, preferably latest stable (faq/setup.md:31).
- `request returned 500 Internal Server Error` reset: backup data, `docker compose -f docker-compose-with-auth.yaml down -v`, `git restore docker`, set `ASTRON_AGENT_VERSION` to stable (e.g. `v1.0.0-rc.x`), `docker compose -f docker-compose-with-auth.yaml up -d`, clear cache/incognito (faq/setup.md:35).
- Changing default port 80: edit `EXPOSE_NGINX_PORT` in `.env` then `docker compose down` + `docker compose up -d`; with auth also update Casdoor callback or `redirect_uri` mismatch breaks login (faq/setup.md:47).
- `latest` is stale: Docker reuses local cache; must run `docker compose pull` + `up -d` to update; pin `ASTRON_AGENT_VERSION` (e.g. `v1.0.0`) in `.env` for production (faq/setup.md:52).
- ARM support: `docker compose up` → `docker pull` auto-selects `arm64`/`amd64` per engine (faq/setup.md:60).
- Data loss after restart: check `docker/astronAgent/casdoor/conf/app.conf` key `initDataNewOnly` must be `true`, else Casdoor reinitializes and user IDs change (faq/setup.md:64).
- RPA client stuck loading: verify RPA server components, then check client `resources` conf `remote_addr` points at RPA server nginx address/port (default `32742`) and is reachable (faq/setup.md:71).
- RPA client OS: open edition supports Windows only; domestic/Kylin only in enterprise edition (faq/setup.md:78).

## troubleshooting.md — 故障排查
Covers DB errors, Flyway, auth headers, SSL, startup exits, CORS, tenant/AITools restarts, page loads, missing fields, workflow API, MinIO 403, and missing Python deps.

- DB `PostgreSQL node request error` / `SQLSyntaxErrorException`: validate SQL/fields, run `docker compose up -d atlas` or manual `ALTER`, note table fields allow only letters/underscores and require complete legal SQL (LLM-generated fragments cause e.g. `err code 25030`) (faq/troubleshooting.md:3).
- `Validate failed: Migrations have failed validation`: Flyway conflict; test: `docker compose down -v`; prod: fix `flyway_schema_history` manually (faq/troubleshooting.md:13).
- `auth name: Authorization, auth value: None`: missing `Authorization` Token header or Casdoor Client ID/Secret mismatch with `.env` (faq/troubleshooting.md:18).
- Third-party tool SSL errors: container cert/network issue accessing public HTTPS (faq/troubleshooting.md:23).
- Startup failure (e.g. `astron-core-link returned non-zero exit status 1`): check port conflicts and `docker logs <container_name>` (faq/troubleshooting.md:26).
- CORS: check Nginx proxy or backend CORS allowed domains (faq/troubleshooting.md:31).
- `core-tenant`/`core-aitools` restart loop with DB errors: check `.env` MySQL config, `docker restart astron-agent-mysql` (confirm via `docker ps`), else `docker compose down -v` and restart (faq/troubleshooting.md:34).
- Blank/error pages: open DevTools (`Ctrl + Shift + I` / `Cmd + Option + I`), inspect Network 4xx/500, check `docker compose logs -f` and `docker compose logs -f <服务名>` (e.g. `astron-agent-console-hub`, `astron-agent-core-tenant`), focusing on `core-tenant` and `console-hub` (faq/troubleshooting.md:40).
- Missing fields after update: `git pull` then `docker compose up -d atlas` (faq/troubleshooting.md:53).
- Workflow API `Failed to get application`: send `Authorization: Bearer {API_KEY}:{API_SECRET}`, align `flow_id` with published API ID (distinguish App ID vs Flow ID), verify Host/Port (console-hub/gateway), replace `xxx` placeholders (faq/troubleshooting.md:56).
- AITools→MinIO/OSS 403: domain-forwarding issue; fix Nginx/proxy path rules and auth-header forwarding (faq/troubleshooting.md:65).
- Code-node `ModuleNotFoundError: No module named 'json5'`: workflow container lacks the dep; temporary fix:
  ```bash
  docker exec -it astron-agent-core-workflow \
    pip install json5 -i https://pypi.tuna.tsinghua.edu.cn/simple
  ```
  Permanent fix:
  ```dockerfile
  FROM ghcr.io/iflytek/astron-agent-core-workflow:latest
  RUN pip install json5
  ```
  then use it in `docker-compose.yaml` and `docker compose up -d --build` (faq/troubleshooting.md:68).

**Covers:** faq/config.md, faq/features.md, faq/models.md, faq/setup.md, faq/troubleshooting.md as embedded in 09-faq.md
