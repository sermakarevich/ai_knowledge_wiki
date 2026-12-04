> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# .devcontainer
**In one sentence:** The `.devcontainer` component defines a reproducible UV-Python container, VS Code settings, and Codespaces demo flow for Langflow development.
## Key points
- The image is built `FROM ghcr.io/astral-sh/uv:python3.14-bookworm-slim` with `ENV TZ=UTC` and `WORKDIR /workspace` (`.devcontainer/Dockerfile:1,4,7` — `04-devcontainer.md:9,12,15`).
- The Dockerfile installs dev packages via `apt-get` (`zsh`, `curl`, `git`, `build-essential`, `npm`, `lsof`, `procps`, `vim`, `less`, `net-tools`, `sudo`) and cleans apt lists (`.devcontainer/Dockerfile:10-22` — `04-devcontainer.md:18-30`).
- It creates group/user `langflow` with UID/GID `1000`, shell `/bin/zsh`, and `NOPASSWD` sudo, then sets `SHELL ["/bin/zsh", "-c"]`, a `PS1` prompt, and `USER langflow` (`.devcontainer/Dockerfile:24-35` — `04-devcontainer.md:32-43`).
- `devcontainer.json` names the container `Langflow Dev Container`, builds with `"context": ".."` and `"dockerfile": "Dockerfile"`, sets `"remoteUser": "langflow"`, `"workspaceFolder": "/workspace"` and bind mount `source=${localWorkspaceFolder},target=/workspace,type=bind` (`.devcontainer/devcontainer.json:2-4,37-40` — `04-devcontainer.md:115-118,149-151`).
- The `postCreateCommand` runs `sudo chown -R langflow .venv .mypy_cache src/frontend/node_modules src/frontend/build src/backend/base/langflow/frontend && make install_frontend && make install_backend` (`.devcontainer/devcontainer.json:11` — `04-devcontainer.md:124`).
- The container forwards ports `7860, 3000`, sets `containerEnv` `FRONTEND_START_FLAGS` to `--host`, enables `node` and `hadolint` features, pre-installs 10 VS Code extensions, and mounts 7 named volumes for `node_modules`, `build`, `frontend`, `.venv`, `.mypy_cache`, and `dist` paths (`.devcontainer/devcontainer.json:8-10,14-35,40-41` — `04-devcontainer.md:120-147,152-193`).
- The demo README describes a Codespaces flow: create a codespace from the `Code <>` button, wait ≈5–10 minutes through Building Container plus `Running postCreateCommand...`, run `make build_frontend`, then run `uv run langflow run` and open `http://localhost:7860` or forward port `7860` (`.devcontainer/README.md:7-60` — `04-devcontainer.md:55-108`).
---
## Dockerfile
Base image, locale, and work directory (`.devcontainer/Dockerfile:1-7` — `04-devcontainer.md:9-15`):

```dockerfile
FROM ghcr.io/astral-sh/uv:python3.14-bookworm-slim
ENV TZ=UTC
WORKDIR /workspace
```

Dev-package install (`.devcontainer/Dockerfile:10-22` — `04-devcontainer.md:18-30`):

```dockerfile
RUN apt-get update && apt-get install -y \
    zsh \
    curl \
    git \
    build-essential \
    npm \
    lsof \
    procps \
    vim \
    less \
    net-tools \
    sudo \
    && apt-get clean && rm -rf /var/lib/apt/lists/*
```

User, shell, and prompt (`.devcontainer/Dockerfile:24-35` — `04-devcontainer.md:32-43`):

```dockerfile
RUN groupadd -g 1000 langflow && \
    useradd -m -u 1000 -g 1000 -s /bin/zsh langflow && \
    echo "langflow ALL=(ALL) NOPASSWD:ALL" >> /etc/sudoers
SHELL ["/bin/zsh", "-c"]
RUN echo 'export PS1="%~ %# "' >> /home/langflow/.zshrc
USER langflow
```

| Directive | Value |
|---|---|
| `FROM` | `ghcr.io/astral-sh/uv:python3.14-bookworm-slim` |
| `ENV TZ` | `UTC` |
| `WORKDIR` | `/workspace` |
| `SHELL` | `["/bin/zsh", "-c"]` |
| `USER` | `langflow` |
| user/group IDs | `1000:1000` |

## devcontainer.json
Identity and build (`.devcontainer/devcontainer.json:2-6` — `04-devcontainer.md:115-119`):

```json
{
  "name": "Langflow Dev Container",
  "build": {
    "context": "..",
    "dockerfile": "Dockerfile"
  }
}
```

Features, bootstrap command, and runtime (`.devcontainer/devcontainer.json:7-11,37-42` — `04-devcontainer.md:120-124,149-155`):

```json
  "features": {
    "ghcr.io/devcontainers/features/node": {},
    "ghcr.io/dhoeric/features/hadolint:1": {}
  },
  "postCreateCommand": "sudo chown -R langflow .venv .mypy_cache src/frontend/node_modules src/frontend/build src/backend/base/langflow/frontend && make install_frontend && make install_backend",
  "remoteUser": "langflow",
  "workspaceMount": "source=${localWorkspaceFolder},target=/workspace,type=bind",
  "workspaceFolder": "/workspace",
  "forwardPorts": [7860, 3000],
  "containerEnv": {
    "FRONTEND_START_FLAGS": "--host"
  }
```

| Key | Value |
|---|---|
| `name` | `Langflow Dev Container` |
| `build.context` | `..` |
| `build.dockerfile` | `Dockerfile` |
| `postCreateCommand` | `sudo chown -R langflow ... && make install_frontend && make install_backend` |
| `remoteUser` | `langflow` |
| `workspaceFolder` | `/workspace` |
| `workspaceMount` | `source=${localWorkspaceFolder},target=/workspace,type=bind` |
| `forwardPorts` | `[7860, 3000]` |
| `containerEnv.FRONTEND_START_FLAGS` | `--host` |
| `terminal.integrated.defaultProfile.linux` | `zsh` |
| `terminal.integrated.profiles.linux.zsh.path` | `/bin/zsh` |

VS Code extensions (`.devcontainer/devcontainer.json:14-27` — `04-devcontainer.md:127-138`):

| Extension ID |
|---|
| `charliermarsh.ruff` |
| `njpwerner.autodocstring` |
| `oderwat.indent-rainbow` |
| `exiasr.hadolint` |
| `actboy168.tasks` |
| `GitHub.copilot` |
| `ms-python.python` |
| `eamodio.gitlens` |
| `ms-vscode.makefile-tools` |
| `GitHub.vscode-pull-request-github` |

Persistent volume mounts (`.devcontainer/devcontainer.json:44-68` — `04-devcontainer.md:156-193`):

| Volume source suffix | Target |
|---|---|
| `-frontend-node_modules` | `/workspace/src/frontend/node_modules` |
| `-frontend-build` | `/workspace/src/frontend/build` |
| `-backend-frontend` | `/workspace/src/backend/base/langflow/frontend` |
| `-venv` | `/workspace/.venv` |
| `-mypy-cache` | `/workspace/.mypy_cache` |
| `-dist` | `/workspace/dist` |
| `-backend-dist` | `/workspace/src/backend/base/dist` |

## README.md — Codespaces demo
Creation and two-phase install (`.devcontainer/README.md:7-28` — `04-devcontainer.md:55-76`):

- `Navigate to the Langflow repo`, `Code <>` button, `Codespaces` tab, `Create codespace on...`.
- `Phase 1: Building Container` and `Phase 2: Building Langflow` take ≈5–10 minutes with `Running postCreateCommand...`.
- Reported bootstrap command: `sudo chown -R langflow .venv .mypy_cache src/frontend/node_modules src/frontend/build src/backend/base/langflow/frontend && make install_frontend && mak…`.

Manual frontend build and service start (`.devcontainer/README.md:30-60` — `04-devcontainer.md:78-108`):

```bash
make build_frontend
```

```bash
uv run langflow run
```

Ready signal is the welcome banner containing `🟢 Open Langflow → http://localhost:7860`; if no auto-forward dialog appears, use the `Ports` tab `Forward a Port` for `7860` (`.devcontainer/README.md:42-60` — `04-devcontainer.md:90-108`).

No truncated files were noted in this chunk; all 3 source files were fully present.

**Covers:** `.devcontainer/Dockerfile`, `.devcontainer/devcontainer.json`, `.devcontainer/README.md`
