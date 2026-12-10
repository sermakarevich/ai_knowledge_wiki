[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# docker
**In one sentence:** The `docker/` directory defines all container images and local-orchestration setups for Langflow, from multi-stage production builds to backend-only, enterprise, frontend-nginx, dev, CDK, and Render targets.
## Key points
- The main production Dockerfile builds three public targets (`base`, `full-bundles`, default) from one shared `runtime` stage pinned to `UV_VERSION=0.10.4`, `ubi10/python-314-minimal`, and `NODE_VERSION=24.21.0` with `CMD ["langflow", "run"]` (`docker/build_and_push.Dockerfile:6-8`, `docker/build_and_push.Dockerfile:240-240`).
- A backend-only image excludes all frontend code/assets and Playwright and installs only `./src/sdk`, `./src/lfx`, and `"./src/backend/base[complete,postgresql]"` via `uv pip install` (`docker/build_and_push_backend.Dockerfile:4-6`, `docker/build_and_push_backend.Dockerfile:119-123`).
- The enterprise (`_ep`) image adds the `nv-ingest` and `postgresql` extras, sets `LANGFLOW_EVENT_DELIVERY=polling`, and runs `python -m langflow run --host 0.0.0.0 --backend-only` (`docker/build_and_push_ep.Dockerfile:69-70`, `docker/build_and_push_ep.Dockerfile:167-175`).
- The standalone frontend image builds the UI with Node and serves it from unprivileged nginx, proxying `/api`, `/health`, and `/health_check` to `BACKEND_URL` (`docker/frontend/build_and_push_frontend.Dockerfile:7-18`, `docker/frontend/default.conf.template:40-51`).
- Dev and CDK compose setups run backend on `7860` (uvicorn factory `langflow.main:create_app`) plus frontend tooling, with dev compose adding `pgvector/pgvector:pg16` Postgres (`docker/dev.docker-compose.yml:17-37`, `docker/cdk-docker-compose.yml:7-18`).
- Render targets are thin wrappers (`FROM langflowai/langflow:latest` / `:1.0-alpha`) with `ENTRYPOINT ["python", "-m", "langflow", "run"]`, and `install_hardened_npm.sh` pins `npm@12.0.2` plus patched `tar`/`undici`/`brace-expansion`/`ip-address` floors (`docker/render.Dockerfile:1-3`, `docker/install_hardened_npm.sh:5-9`).
- `.dockerignore` keeps images lean by excluding `.venv/`, `node_modules`, `dist/`, `build/`, the built frontend tree, and local SQLite files (`docker/.dockerignore:1-9`).
---
## Production application images
Multi-stage build in `docker/build_and_push.Dockerfile` with shared pinned toolchain so base and full targets cannot resolve different build tools (`docker/build_and_push.Dockerfile:4-8`):

```
ARG UV_VERSION=0.10.4
ARG PYTHON_IMAGE=registry.access.redhat.com/ubi10/python-314-minimal
ARG NODE_VERSION=24.21.0
```

| Stage | Job |
|---|---|
| `builder-base` | Installs `curl/gcc/git/make/python3.14-devel`, copies `uv`/`uvx`, fetches pinned Node (`docker/build_and_push.Dockerfile:16-32`) |
| `workspace-metadata` | Copies `uv.lock`, `pyproject.toml`, per-package READMEs/pyprojects, and whole `src/bundles` tree before source copies invalidate cache (`docker/build_and_push.Dockerfile:52-70`) |
| `base-dependencies` / `full-dependencies` | `uv sync --frozen --extra postgresql` for `langflow-base` only vs. full workspace (`docker/build_and_push.Dockerfile:72-79`) |
| `frontend-builder` | `PUPPETEER_SKIP_DOWNLOAD=true npm ci` then `npm run build`, copies output to `/tmp/frontend-build/` (`docker/build_and_push.Dockerfile:92-96`) |
| `base-builder` / `full-builder` / `full-bundles-builder` | Materialize isolated venvs, support `BASE_VERSION`/`MAIN_VERSION` overrides via `sed`, verify distributions with `importlib.metadata` asserts, install release wheels (`docker/build_and_push.Dockerfile:102-179`) |
| `runtime` | Shared user, labels, and defaults for every public target (`docker/build_and_push.Dockerfile:185-240`) |
| `base` / `full-bundles` / default | `COPY --from=*-builder /app/.venv /app/.venv` with titles `langflow-base` / `langflow-all` (`docker/build_and_push.Dockerfile:246-259`) |

Base-builder distribution guard (verbatim, `docker/build_and_push.Dockerfile:118`):

```
required = {"langflow-base", "lfx", "langflow-sdk"}; missing = sorted(required - names); extensions = sorted(name for name in names if name.startswith("lfx-")); forbidden = sorted({"torch", "torchvision"} & names)
```

Shared runtime contract (verbatim, `docker/build_and_push.Dockerfile:225-240`):

```
ENV PATH="/app/.venv/bin:$PATH" \
    HOME=/app/data \
    BASH_ENV="" \
    ENV="" \
    PROMPT_COMMAND="" \
    NPM_CONFIG_CACHE=/app/.npm \
    LANGFLOW_HOST=0.0.0.0 \
    LANGFLOW_PORT=7860
ENV LANGFLOW_AUTO_LOGIN=false
USER user
WORKDIR /app
CMD ["langflow", "run"]
```

> Note: this source file was truncated in the chunk (200 more characters cut after the default-image header), so final default-target lines past `docker/build_and_push.Dockerfile:261` are not covered here.

## Backend-only image
`docker/build_and_push_backend.Dockerfile` builds a backend-only image with no frontend code, assets, or Playwright (`docker/build_and_push_backend.Dockerfile:4-6`). Builder installs only backend sources (`docker/build_and_push_backend.Dockerfile:24-25`, `docker/build_and_push_backend.Dockerfile:119-123`):

```
COPY ./src/backend ./src/backend
COPY ./src/lfx ./src/lfx
COPY ./src/sdk ./src/sdk
RUN --mount=type=cache,target=/root/.cache/uv \
    uv pip install \
        ./src/sdk \
        ./src/lfx \
        "./src/backend/base[complete,postgresql]"
```

The `complete` extra is an empty 1.12 compatibility alias and provider extensions are intentionally absent (`docker/build_and_push_backend.Dockerfile:116-118`). Node is still installed for npx-based MCP stdio servers, with npm major pinned because npm 12 requires `^22.22.2 || ^24.15.0 || >=26.0.0` (`docker/build_and_push_backend.Dockerfile:142-146`). Runtime pre-creates `/app/langflow` owned by uid 1000 so a fresh named volume inherits correct ownership and avoids `PermissionError on /app/langflow/secret_key` (issue #10437) (`docker/build_and_push_backend.Dockerfile:170-181`).

| Setting | Value |
|---|---|
| `LANGFLOW_HOST` | `0.0.0.0` (`docker/build_and_push_backend.Dockerfile:192`) |
| `LANGFLOW_PORT` | `7860` (`docker/build_and_push_backend.Dockerfile:193`) |
| `LANGFLOW_AUTO_LOGIN` | `false` (`docker/build_and_push_backend.Dockerfile:196`) |
| `CMD` | `["python", "-m", "langflow", "run", "--backend-only"]` (`docker/build_and_push_backend.Dockerfile:198`) |

## Enterprise nv-ingest image
`docker/build_and_push_ep.Dockerfile` resolves the workspace with `uv sync --frozen --no-install-project --no-editable --extra nv-ingest --extra postgresql --no-group dev` (`docker/build_and_push_ep.Dockerfile:67-69`), builds the frontend with `PUPPETEER_SKIP_DOWNLOAD=true npm ci` + `npm run build` into `/app/src/backend/base/langflow/frontend` (`docker/build_and_push_ep.Dockerfile:75-82`), then re-syncs with `MAIN_VERSION`/`BASE_VERSION` overrides and release-wheel install in `--mode main` (`docker/build_and_push_ep.Dockerfile:86-111`).

| Setting | Value |
|---|---|
| `LANGFLOW_HOST` | `0.0.0.0` (`docker/build_and_push_ep.Dockerfile:167`) |
| `LANGFLOW_PORT` | `7860` (`docker/build_and_push_ep.Dockerfile:168`) |
| `LANGFLOW_EVENT_DELIVERY` | `polling` (`docker/build_and_push_ep.Dockerfile:169`) |
| `LANGFLOW_AUTO_LOGIN` | `false` (`docker/build_and_push_ep.Dockerfile:172`) |
| `CMD` | `["python", "-m", "langflow", "run", "--host", "0.0.0.0", "--backend-only"]` (`docker/build_and_push_ep.Dockerfile:175`) |

Image label is `org.opencontainers.image.title=langflow` (`docker/build_and_push_ep.Dockerfile:159`).

## Frontend image and nginx proxy
`docker/frontend/build_and_push_frontend.Dockerfile` uses `node:lts-bookworm-slim` (`--platform=$BUILDPLATFORM`) to `npm install && npm run build` with `PUPPETEER_SKIP_DOWNLOAD=true`, then serves `/frontend/build` from `nginxinc/nginx-unprivileged:stable-bookworm-perl` with `ENTRYPOINT ["/start-nginx.sh"]` (`docker/frontend/build_and_push_frontend.Dockerfile:7-18`, `docker/frontend/build_and_push_frontend.Dockerfile:28-31`).

Proxy template (`docker/frontend/default.conf.template:1-6`, `docker/frontend/default.conf.template:40-51`):

```
client_max_body_size ${LANGFLOW_MAX_FILE_SIZE_UPLOAD}M;
listen ${FRONTEND_PORT};
location /api {
    proxy_pass ${BACKEND_URL};
    proxy_http_version 1.1;
}
location /health_check {
    proxy_pass ${BACKEND_URL};
    proxy_http_version 1.1;
}
location /health {
    proxy_pass ${BACKEND_URL};
    proxy_http_version 1.1;
}
```

`docker/frontend/nginx.conf` is the same shape with `__FRONTEND_PORT__` / `__BACKEND_URL__` placeholders (`docker/frontend/nginx.conf:9-29`). `docker/frontend/start-nginx.sh` defaults `FRONTEND_PORT=80` and `LANGFLOW_MAX_FILE_SIZE_UPLOAD=1`, requires `BACKEND_URL` (env or `$1`), then `envsubst` renders the template and `exec nginx -c $CONFIG_DIR/default.conf -g 'daemon off;'` (`docker/frontend/start-nginx.sh:7-27`).

## Dev and CDK environments
Dev image `docker/dev.Dockerfile` copies the whole repo and runs `uv sync --frozen --no-install-project --no-dev --extra postgresql`, exposing `7860`/`3000` with `CMD ["./docker/dev.start.sh"]` (`docker/dev.Dockerfile:20-37`). Start script (verbatim, `docker/dev.start.sh:3-7`):

```
cd src/frontend \
    && rm -rf node_modules \
    && npm install \
    && npm run dev:docker &
make backend
```

Dev compose (`docker/dev.docker-compose.yml:1-42`):

| Service | Image / config |
|---|---|
| `langflow` | Builds `docker/dev.Dockerfile`, ports `7860:7860` + `3000:3000`, `LANGFLOW_DATABASE_URL=postgresql://langflow:langflow@postgres:5432/langflow`, superuser `langflow`/`langflow` |
| `postgres` | `pgvector/pgvector:pg16`, `POSTGRES_USER/DB=langflow`, port `5432:5432` |

CDK compose (`docker/cdk-docker-compose.yml:1-38`) runs backend from `dev.Dockerfile` via `uvicorn --factory langflow.main:create_app --host 0.0.0.0 --port 7860 --reload --loop asyncio` and frontend from `cdk.Dockerfile` with `BACKEND_URL=http://backend:7860` / `VITE_PROXY_TARGET=http://backend:7860` on `8080:3000`. The CDK backend image itself is Poetry-based on `ubi10/python-314-minimal` and adds `botocore` + `pymysql` (`docker/cdk.Dockerfile:1-20`), launched by `docker/container-cmd-cdk.sh` (verbatim, `docker/container-cmd-cdk.sh:1-2`):

```
export LANGFLOW_DATABASE_URL="mysql+pymysql://${username}:${password}@${host}:3306/${dbname}"
uvicorn --factory langflow.main:create_app --host 0.0.0.0 --port 7860 --reload --log-level debug --loop asyncio
```

## Render targets
Thin wrappers with no build logic (`docker/render.Dockerfile:1-3`, `docker/render.pre-release.Dockerfile:1-2`):

```
FROM langflowai/langflow:latest
ENTRYPOINT ["python", "-m", "langflow", "run"]
```

```
FROM langflowai/langflow:1.0-alpha
```

## Hardened npm and ignore rules
`docker/install_hardened_npm.sh` is called by all Python-image runtimes after extracting the pinned Node archive (`docker/build_and_push.Dockerfile:200-207`, `docker/build_and_push_backend.Dockerfile:149-156`). It pins and verifies (`docker/install_hardened_npm.sh:5-9`, `docker/install_hardened_npm.sh:51-56`):

| Package | Pinned version |
|---|---|
| `npm` | `12.0.2` |
| `ip-address` | `10.7.1` |
| `brace-expansion` | `5.0.12` |
| `tar` | `7.5.22` |
| `undici` | `6.28.1` |

It also asserts bundled `sigstore@5.0.0`, `@sigstore/core@4.0.1`, and `tinyglobby/node_modules/picomatch@4.0.5`, then runs `npm ls --global --all --omit=dev` and clears the npm cache (`docker/install_hardened_npm.sh:58-71`).

`.dockerignore` (verbatim, `docker/.dockerignore:1-9`):

```
.venv/
**/aws
node_modules
**/node_modules/
dist/
**/build/
src/backend/langflow/frontend
**/langflow-pre.db
**/langflow.db
```

**Covers:** `docker/.dockerignore`, `docker/build_and_push.Dockerfile` (truncated at default-image header), `docker/build_and_push_backend.Dockerfile`, `docker/build_and_push_ep.Dockerfile`, `docker/cdk-docker-compose.yml`, `docker/cdk.Dockerfile`, `docker/container-cmd-cdk.sh`, `docker/dev.Dockerfile`, `docker/dev.docker-compose.yml`, `docker/dev.start.sh`, `docker/frontend/build_and_push_frontend.Dockerfile`, `docker/frontend/default.conf.template`, `docker/frontend/nginx.conf`, `docker/frontend/start-nginx.sh`, `docker/install_hardened_npm.sh`, `docker/render.Dockerfile`, `docker/render.pre-release.Dockerfile`
