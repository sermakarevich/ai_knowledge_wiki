[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# .devcontainer
**In one sentence:** The `.devcontainer` component provides a ready-to-use containerized development environment for Dify based on Python 3.12 with Node.js, Docker-in-Docker, and automated frontend/backend dependency setup.
## Key points
- The container image is based on `mcr.microsoft.com/devcontainers/python:3.12-bookworm` and installs `libgmp-dev libmpfr-dev libmpc-dev` via apt (`.devcontainer/Dockerfile:1-4`).
- The dev container is named `Python 3.12` and builds from context `..` using `Dockerfile`, with a `dify-dev-tmp` volume mounted at `/tmp` (`.devcontainer/devcontainer.json:3-7`).
- Three container features are enabled: Node.js `24.20.0` with `nodeGypDependencies`, the `typescript` npm package, and docker-in-docker with Buildx and Compose v2 (`.devcontainer/devcontainer.json:11-26`).
- VS Code inside the container installs `ms-python.pylint`, `GitHub.copilot`, and `ms-python.python` extensions (`.devcontainer/devcontainer.json:28-35`).
- The create hook runs `./.devcontainer/post_create_command.sh` and the start hook runs `./.devcontainer/post_start_command.sh` (`.devcontainer/devcontainer.json:37-38`).
- The create hook installs workspace JavaScript dependencies via `corepack`/`pnpm install` in `web/` and installs `uv` via `pipx`, then defines `start-api`, `start-worker`, `start-web`, and container-management shell aliases (`.devcontainer/post_create_command.sh:4-15`).
- The start hook synchronizes backend dependencies with `cd api && uv sync` on every container start (`.devcontainer/post_start_command.sh:3`).
---
## Dockerfile
Base image and system packages:

```dockerfile
FROM mcr.microsoft.com/devcontainers/python:3.12-bookworm

RUN apt-get update && export DEBIAN_FRONTEND=noninteractive \
     && apt-get -y install libgmp-dev libmpfr-dev libmpc-dev
```

**Covers:** `.devcontainer/Dockerfile`

## devcontainer.json
Full container definition (`.devcontainer/devcontainer.json:1-48`):

```json
{
	"name": "Python 3.12",
	"build": {
		"context": "..",
		"dockerfile": "Dockerfile"
	},
	"mounts": [
		"source=dify-dev-tmp,target=/tmp,type=volume"
	],
	"features": {
		"ghcr.io/devcontainers/features/node:1": {
			"nodeGypDependencies": true,
			"version": "24.20.0"
		},
		"ghcr.io/devcontainers-extra/features/npm-package:1": {
			"package": "typescript",
			"version": "latest"
		},
		"ghcr.io/devcontainers/features/docker-in-docker:2": {
			"moby": true,
			"azureDnsAutoDetection": true,
			"installDockerBuildx": true,
			"version": "latest",
			"dockerDashComposeVersion": "v2"
		}
	},
	"customizations": {
		"vscode": {
			"extensions": [
				"ms-python.pylint",
				"GitHub.copilot",
				"ms-python.python"
			]
		}
	},
	"postStartCommand": "./.devcontainer/post_start_command.sh",
	"postCreateCommand": "./.devcontainer/post_create_command.sh"
}
```

| Setting | Value |
|---|---|
| `name` | `Python 3.12` (`.devcontainer/devcontainer.json:3`) |
| `build.context` | `..` (`.devcontainer/devcontainer.json:5`) |
| `build.dockerfile` | `Dockerfile` (`.devcontainer/devcontainer.json:6`) |
| `mounts[0]` | `source=dify-dev-tmp,target=/tmp,type=volume` (`.devcontainer/devcontainer.json:9`) |
| `features` node version | `24.20.0`, `nodeGypDependencies: true` (`.devcontainer/devcontainer.json:12-15`) |
| `features` npm package | `typescript@latest` (`.devcontainer/devcontainer.json:16-19`) |
| `features` docker-in-docker | `moby: true`, `azureDnsAutoDetection: true`, `installDockerBuildx: true`, `dockerDashComposeVersion: v2` (`.devcontainer/devcontainer.json:20-26`) |
| `postCreateCommand` | `./.devcontainer/post_create_command.sh` (`.devcontainer/devcontainer.json:38`) |
| `postStartCommand` | `./.devcontainer/post_start_command.sh` (`.devcontainer/devcontainer.json:37`) |

**Covers:** `.devcontainer/devcontainer.json`

## post_create_command.sh
One-time provisioning after container creation (`.devcontainer/post_create_command.sh:1-16`):

```bash
#!/bin/bash
WORKSPACE_ROOT=$(pwd)

export COREPACK_ENABLE_DOWNLOAD_PROMPT=0
corepack enable
cd web && pnpm install
pipx install uv

echo "alias start-api=\"cd $WORKSPACE_ROOT/api && uv run python -m flask run --host 0.0.0.0 --port=5001 --debug\"" >> ~/.bashrc
echo "alias start-worker=\"cd $WORKSPACE_ROOT/api && uv run python -m celery -A app.celery worker -P threads -c 1 --loglevel INFO -Q dataset,dataset_summary,priority_dataset,priority_pipeline,pipeline,mail,ops_trace,app_deletion,plugin,workflow_storage,conversation,workflow,schedule_poller,schedule_executor,triggered_workflow_dispatcher,trigger_refresh_publisher,trigger_refresh_executor,retention\"" >> ~/.bashrc
echo "alias start-web=\"cd $WORKSPACE_ROOT/web && pnpm dev:inspect\"" >> ~/.bashrc
echo "alias start-web-prod=\"cd $WORKSPACE_ROOT/web && pnpm build && pnpm start\"" >> ~/.bashrc
echo "alias start-containers=\"cd $WORKSPACE_ROOT/docker && docker-compose -f docker-compose.middleware.yaml -p dify --env-file middleware.env up -d\"" >> ~/.bashrc
echo "alias stop-containers=\"cd $WORKSPACE_ROOT/docker && docker-compose -f docker-compose.middleware.yaml -p dify --env-file middleware.env down\"" >> ~/.bashrc

source /home/vscode/.bashrc
```

| Alias | Command |
|---|---|
| `start-api` | `cd $WORKSPACE_ROOT/api && uv run python -m flask run --host 0.0.0.0 --port=5001 --debug` |
| `start-worker` | `cd $WORKSPACE_ROOT/api && uv run python -m celery -A app.celery worker -P threads -c 1 --loglevel INFO -Q dataset,dataset_summary,priority_dataset,priority_pipeline,pipeline,mail,ops_trace,app_deletion,plugin,workflow_storage,conversation,workflow,schedule_poller,schedule_executor,triggered_workflow_dispatcher,trigger_refresh_publisher,trigger_refresh_executor,retention` |
| `start-web` | `cd $WORKSPACE_ROOT/web && pnpm dev:inspect` |
| `start-web-prod` | `cd $WORKSPACE_ROOT/web && pnpm build && pnpm start` |
| `start-containers` | `cd $WORKSPACE_ROOT/docker && docker-compose -f docker-compose.middleware.yaml -p dify --env-file middleware.env up -d` |
| `stop-containers` | `cd $WORKSPACE_ROOT/docker && docker-compose -f docker-compose.middleware.yaml -p dify --env-file middleware.env down` |

**Covers:** `.devcontainer/post_create_command.sh`

## post_start_command.sh
Dependency sync on every start (`.devcontainer/post_start_command.sh:1-3`):

```bash
#!/bin/bash

cd api && uv sync
```

**Covers:** `.devcontainer/post_start_command.sh`

## README.md and noop.txt
- `README.md` states the create hook installs workspace JavaScript dependencies and `uv` while the start hook synchronizes backend dependencies, and points to `../api/README.md` and `../web/README.md` for environment files and services (`.devcontainer/README.md:3-4`).
- `README.md` documents one-click open in GitHub Codespaces and in VS Code Dev Containers, plus a workaround for the `/signin` endpoint error in Codespaces: switch the endpoint away, log in with GitHub, close the tab, and switch back (`.devcontainer/README.md:6-27`).
- `noop.txt` is copied into the container with `environment.yml*` to prevent the Dockerfile `COPY` from failing when no `environment.yml` exists (`.devcontainer/noop.txt:1-3`).

**Covers:** `.devcontainer/README.md`, `.devcontainer/noop.txt`
