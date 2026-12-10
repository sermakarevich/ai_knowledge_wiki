> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# .devcontainer
**In one sentence:** The `.devcontainer` component defines a reproducible Docker Compose–based development environment for Activepieces with a Node.js app container plus Postgres and Redis services.
## Key points
- Defines a `javascript-node` dev container on `ARG VARIANT=24-bullseye` via `FROM mcr.microsoft.com/devcontainers/javascript-node:${VARIANT}` (`.devcontainer/Dockerfile:2-3`).
- Installs global tooling with `npm install -g turbo` and `npm i -g bun@1.4.0 cross-env@7.0.3 esbuild@0.25.0 @anthropic-ai/claude-code`, plus `isolated-vm@6.2.0` under `/usr/src` (`.devcontainer/Dockerfile:16,34,38`).
- Installs OS packages `git`, `locales`, `locales-all`, `libcap-dev`, `poppler-utils`, and `poppler-data`, and sets locale to `en_US.UTF-8` via `LANG`, `LANGUAGE`, and `LC_ALL` (`.devcontainer/Dockerfile:17,19-25,28-30`).
- Wires VS Code via `devcontainer.json` with `"name": "Activepieces Dev"`, `"service": "app"`, `"workspaceFolder": "/workspace"`, `"remoteUser": "root"`, and forwarded ports `[3000, 4200, 5432]` (`.devcontainer/devcontainer.json:3-5,20,32`).
- Orchestrates `app`, `db` (`postgres:14.4`), and `redis` (`redis:7.0.7`) services on bridge network `activepieces` with volumes `postgres_data` and `redis_data` (`.devcontainer/docker-compose.yml:5-7,33-34,46-47,55-57`).
- Bootstraps Codespaces by running `.devcontainer/setup.sh` on attach and `codespaces.sh` only when `${CODESPACES}` is set, which installs `gh`, exposes ports `3000` and `4200` public, and rewrites the UI `apiUrl` to the Codespace backend URL (`.devcontainer/devcontainer.json:21`, `.devcontainer/setup.sh:2-8`, `.devcontainer/codespaces.sh:9-12`).
- Configures Linux `isolate` sandboxes via `default.cf` with `box_root = /var/local/lib/isolate`, `cg_root = /sys/fs/cgroup`, `first_uid = 60000`, `first_gid = 60000`, and `num_boxes = 1000`, copied to `/usr/local/etc/isolate` (`.devcontainer/default.cf:7,10,16-19`, `.devcontainer/Dockerfile:32`).
---
## Dockerfile — base image and toolchain
Image base and variant (`.devcontainer/Dockerfile:1-3`):

```dockerfile
# [Choice] Node.js version: 24, 22, 20
ARG VARIANT=24-bullseye
FROM mcr.microsoft.com/devcontainers/javascript-node:${VARIANT}
```

Global installs (`.devcontainer/Dockerfile:16,34,38`):

```dockerfile
RUN npm install -g turbo
RUN npm i -g bun@1.4.0 cross-env@7.0.3 esbuild@0.25.0 @anthropic-ai/claude-code
# install isolated-vm in a parent directory to avoid linking the package in every sandbox
RUN cd /usr/src && bun i isolated-vm@6.2.0
```

OS packages and locale (`.devcontainer/Dockerfile:17,19-30`):

```dockerfile
RUN apt-get update && apt-get install -y git
RUN apt-get update \
  && apt-get install -y --no-install-recommends \
    locales \
    locales-all \
    libcap-dev \
 && rm -rf /var/lib/apt/lists/*
RUN apt-get update && apt-get install -y poppler-utils poppler-data
# Set the locale
ENV LANG en_US.UTF-8
ENV LANGUAGE en_US:en
ENV LC_ALL en_US.UTF-8
```

Isolate config install (`.devcontainer/Dockerfile:32`):

```dockerfile
COPY default.cf /usr/local/etc/isolate
```

| Setting | Value | Source |
|---|---|---|
| `VARIANT` | `24-bullseye` | `.devcontainer/Dockerfile:2` |
| Base image | `mcr.microsoft.com/devcontainers/javascript-node:${VARIANT}` | `.devcontainer/Dockerfile:3` |
| `LANG` / `LC_ALL` | `en_US.UTF-8` | `.devcontainer/Dockerfile:28,30` |
| `LANGUAGE` | `en_US:en` | `.devcontainer/Dockerfile:29` |

## devcontainer.json — VS Code and lifecycle wiring
Full declaration (`.devcontainer/devcontainer.json:1-35`):

```json
{
	"name": "Activepieces Dev",
	"dockerComposeFile": "docker-compose.yml",
	"service": "app",
	"workspaceFolder": "/workspace",
	"customizations": {
		"vscode": {
			"extensions": [
				"cipchk.cssrem",
				"huizhou.githd",
				"Anthropic.claude-code"
			]
		}
	},
	"forwardPorts": [3000, 4200, 5432],
	"postAttachCommand": "/bin/bash .devcontainer/setup.sh",
	"hostRequirements": {
  	  "cpus": 4,
  	  "memory": "8gb"
  	},
	"remoteUser": "root",
	"postCreateCommand": "bun install && HOST_IP=$(getent ahostsv4 host.docker.internal | awk '{print $1}' | head -1) && claude mcp add chrome-devtools --scope user -- npx chrome-devtools-mcp@latest --browserUrl=http://${HOST_IP}:4222"
}
```

| Key | Value | Source |
|---|---|---|
| `name` | `Activepieces Dev` | `.devcontainer/devcontainer.json:3` |
| `dockerComposeFile` | `docker-compose.yml` | `.devcontainer/devcontainer.json:4` |
| `service` | `app` | `.devcontainer/devcontainer.json:5` |
| `workspaceFolder` | `/workspace` | `.devcontainer/devcontainer.json:6` |
| `forwardPorts` | `3000, 4200, 5432` | `.devcontainer/devcontainer.json:20` |
| `postAttachCommand` | `/bin/bash .devcontainer/setup.sh` | `.devcontainer/devcontainer.json:21` |
| `hostRequirements.cpus` / `memory` | `4` / `8gb` | `.devcontainer/devcontainer.json:22-25` |
| `remoteUser` | `root` | `.devcontainer/devcontainer.json:32` |
| `postCreateCommand` | `bun install && ... claude mcp add chrome-devtools ... --browserUrl=http://${HOST_IP}:4222` | `.devcontainer/devcontainer.json:33` |
| VS Code extensions | `cipchk.cssrem`, `huizhou.githd`, `Anthropic.claude-code` | `.devcontainer/devcontainer.json:13-15` |

## docker-compose.yml — app, db, and redis services
App service keeps the container alive and joins the shared network (`.devcontainer/docker-compose.yml:7-24`):

```yaml
services:
  app:
    privileged: true
    build:
      context: .
      dockerfile: Dockerfile
    volumes:
      - ..:/workspace:cached
      - ~/.claude:/root/.claude:cached
    networks:
      - activepieces
    command: sleep infinity
    extra_hosts:
      - "host.docker.internal:host-gateway"
```

Postgres and Redis services (`.devcontainer/docker-compose.yml:33-52`):

```yaml
  db:
    image: postgres:14.4
    environment:
      POSTGRES_DB: activepieces
      POSTGRES_USER: postgres
      POSTGRES_PASSWORD: A79Vm5D4p2VQHOp2gd5
    networks:
      - activepieces
    volumes:
      - postgres_data:/var/lib/postgresql/data
    ports:
      - "5432:5432"
  redis:
    image: redis:7.0.7
    networks:
      - activepieces
    volumes:
      - redis_data:/data
    ports:
      - "6379:6379"
```

| Service | Image / build | Ports | Volumes | Source |
|---|---|---|---|---|
| `app` | build `.` / `Dockerfile`, `privileged: true`, `command: sleep infinity` | via `forwardPorts` | `..:/workspace:cached`, `~/.claude:/root/.claude:cached` | `.devcontainer/docker-compose.yml:7-24` |
| `db` | `postgres:14.4`, `POSTGRES_DB: activepieces`, `POSTGRES_USER: postgres` | `5432:5432` | `postgres_data:/var/lib/postgresql/data` | `.devcontainer/docker-compose.yml:33-44` |
| `redis` | `redis:7.0.7` | `6379:6379` | `redis_data:/data` | `.devcontainer/docker-compose.yml:46-52` |
| network | `activepieces`, `driver: bridge` | — | `postgres_data`, `redis_data` | `.devcontainer/docker-compose.yml:3-5,55-57` |

## setup.sh and codespaces.sh — Codespaces bootstrap
`setup.sh` exits outside Codespaces and otherwise delegates (`.devcontainer/setup.sh:1-9`):

```sh
# exit this file if we are not in Codespaces
if [ -z "${CODESPACES}" ]; then
  exit 0
fi
echo "Running Setup for Codespaces"
sh .devcontainer/codespaces.sh
```

`codespaces.sh` installs the GitHub CLI, makes ports public, and points the UI at the Codespace URL (`.devcontainer/codespaces.sh:1-14`):

```sh
echo "Running Setup for Codespaces"
type -p curl >/dev/null || sudo apt install curl -y
curl -fsSL https://cli.github.com/packages/githubcli-archive-keyring.gpg | sudo dd of=/usr/share/keyrings/githubcli-archive-keyring.gpg \
&& sudo chmod go+r /usr/share/keyrings/githubcli-archive-keyring.gpg \
&& echo "deb [arch=$(dpkg --print-architecture) signed-by=/usr/share/keyrings/githubcli-archive-keyring.gpg] https://cli.github.com/packages stable main" | sudo tee /etc/apt/sources.list.d/github-cli.list > /dev/null \
&& sudo apt update \
&& sudo apt install gh -y
gh codespace ports visibility 3000:public -c $CODESPACE_NAME
gh codespace ports visibility 4200:public -c $CODESPACE_NAME
export BACKEND_URL=$(gh codespace ports -c $CODESPACE_NAME --json sourcePort,browseUrl | jq -r '.[] | select(.sourcePort == 3000) | .browseUrl')
sed -i "s|apiUrl: 'http://localhost:3000/v1'|apiUrl: '${BACKEND_URL}/v1'|g" /workspace/packages/ui/common/src/lib/environments/environment.ts
```

| Step | Command / flag | Source |
|---|---|---|
| Guard | `[ -z "${CODESPACES}" ]` → `exit 0` | `.devcontainer/setup.sh:2-4` |
| Port visibility | `gh codespace ports visibility 3000:public -c $CODESPACE_NAME`, `4200:public` | `.devcontainer/codespaces.sh:9-10` |
| Backend URL | `gh codespace ports -c $CODESPACE_NAME --json sourcePort,browseUrl` filtered by `select(.sourcePort == 3000)` | `.devcontainer/codespaces.sh:11` |
| UI rewrite target | `/workspace/packages/ui/common/src/lib/environments/environment.ts`, replaces `apiUrl: 'http://localhost:3000/v1'` with `'${BACKEND_URL}/v1'` | `.devcontainer/codespaces.sh:12` |

## default.cf — isolate sandbox configuration
Sandbox roots and ID range (`.devcontainer/default.cf:1-19`):

```
box_root = /var/local/lib/isolate
cg_root = /sys/fs/cgroup
first_uid = 60000
first_gid = 60000
num_boxes = 1000
```

| Key | Value | Source |
|---|---|---|
| `box_root` | `/var/local/lib/isolate` | `.devcontainer/default.cf:7` |
| `cg_root` | `/sys/fs/cgroup` | `.devcontainer/default.cf:10` |
| `first_uid` | `60000` | `.devcontainer/default.cf:17` |
| `first_gid` | `60000` | `.devcontainer/default.cf:18` |
| `num_boxes` | `1000` | `.devcontainer/default.cf:19` |

No truncated files were noted in the chunk; all six source files were present.

**Covers:** `.devcontainer/Dockerfile`, `.devcontainer/devcontainer.json`, `.devcontainer/docker-compose.yml`, `.devcontainer/setup.sh`, `.devcontainer/codespaces.sh`, `.devcontainer/default.cf`
