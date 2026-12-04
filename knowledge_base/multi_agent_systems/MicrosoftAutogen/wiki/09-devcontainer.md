[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# .devcontainer
**In one sentence:** The `.devcontainer` component defines a reproducible Docker Compose–based VS Code dev container that provisions Python, .NET, Docker, Azure, and Git tooling and auto-bootstraps the repo on creation.
## Key points
- The base image is fixed to `mcr.microsoft.com/devcontainers/base:ubuntu`, a Debian/Ubuntu base, with only a commented-out optional `apt-get` stanza for extra OS packages (`.devcontainer/Dockerfile:2`).
- The container is launched via Docker Compose by selecting the `devcontainer` service from `docker-compose.yml` and mounting the workspace at `/workspaces/${localWorkspaceFolderBasename}` (`.devcontainer/devcontainer.json:4`).
- Docker-outside-of-Docker is enabled through the `ghcr.io/devcontainers/features/docker-outside-of-docker:1` feature with `moby: true`, `installDockerBuildx: true`, `version: latest`, and `dockerDashComposeVersion: none` (`.devcontainer/devcontainer.json:14`).
- The feature set installs both stacks side by side: `dotnet:2`, `python:1`, `azure-cli:1`, `git:1`, `dotnet-aspire-daily:1`, and `azure-dev/azd:0` (`.devcontainer/devcontainer.json:20`).
- Container creation always runs `bash .devcontainer/startup.sh` as `postCreateCommand` and connects as `remoteUser: root` (`.devcontainer/devcontainer.json:31`).
- The Compose service forwards the host Docker socket at `/var/run/docker.sock:/var/run/docker-host.sock`, mounts the repo via `../..:/workspaces:cached`, and keeps the container alive with `entrypoint: /usr/local/share/docker-init.sh` plus `command: sleep infinity` (`.devcontainer/docker-compose.yml:11`).
- The startup script bootstraps both runtimes with `dotnet workload update`, `dotnet dev-certs https --trust`, `pip install uv` plus `uv sync` inside `python/`, and appends the venv `PATH` to `~/.bashrc` (`.devcontainer/startup.sh:3`).
---
## Dockerfile
Minimal base image with a commented-out extension point:

```dockerfile
# Note: You can use any Debian/Ubuntu based image you want.
FROM mcr.microsoft.com/devcontainers/base:ubuntu

# [Optional] Uncomment this section to install additional OS packages.
# RUN apt-get update && export DEBIAN_FRONTEND=noninteractive \
#     && apt-get -y install --no-install-recommends <your-package-list-here>
```

**Covers:** `.devcontainer/Dockerfile`

## devcontainer.json
Top-level wiring (`name`, compose file, service, workspace, remote env):

```json
{
	"name": "AutoGen devcontainer",
	"dockerComposeFile": "docker-compose.yml",
	"service": "devcontainer",
	"workspaceFolder": "/workspaces/${localWorkspaceFolderBasename}",
	"remoteEnv": {
		"LOCAL_WORKSPACE_FOLDER": "${localWorkspaceFolder}"
	},
	"postCreateCommand": "bash .devcontainer/startup.sh",
	"remoteUser": "root"
}
```

| Config / flag | Value |
|---|---|
| `name` | `AutoGen devcontainer` (`.devcontainer/devcontainer.json:3`) |
| `dockerComposeFile` | `docker-compose.yml` (`.devcontainer/devcontainer.json:4`) |
| `service` | `devcontainer` (`.devcontainer/devcontainer.json:5`) |
| `workspaceFolder` | `/workspaces/${localWorkspaceFolderBasename}` (`.devcontainer/devcontainer.json:6`) |
| `remoteEnv.LOCAL_WORKSPACE_FOLDER` | `${localWorkspaceFolder}` (`.devcontainer/devcontainer.json:10`) |
| `postCreateCommand` | `bash .devcontainer/startup.sh` (`.devcontainer/devcontainer.json:31`) |
| `remoteUser` | `root` (`.devcontainer/devcontainer.json:34`) |

Features table (exact feature IDs and parameters):

| Feature | Parameters |
|---|---|
| `ghcr.io/devcontainers/features/docker-outside-of-docker:1` | `moby: true`, `installDockerBuildx: true`, `version: latest`, `dockerDashComposeVersion: none` (`.devcontainer/devcontainer.json:14`) |
| `ghcr.io/elanhasson/devcontainer-features/dotnet-aspire-daily:1` | `{}` (`.devcontainer/devcontainer.json:20`) |
| `ghcr.io/devcontainers/features/azure-cli:1` | `{}` (`.devcontainer/devcontainer.json:21`) |
| `ghcr.io/devcontainers/features/git:1` | `{}` (`.devcontainer/devcontainer.json:22`) |
| `ghcr.io/devcontainers/features/dotnet:2` | `{}` (`.devcontainer/devcontainer.json:23`) |
| `ghcr.io/azure/azure-dev/azd:0` | `{}` (`.devcontainer/devcontainer.json:24`) |
| `ghcr.io/devcontainers/features/python:1` | `{}` (`.devcontainer/devcontainer.json:25`) |

VS Code customizations (exact extension IDs):

```json
"customizations": {
	"vscode": {
		"extensions": [
			"ms-python.python",
			"ms-python.debugpy",
			"GitHub.copilot",
			"ms-dotnettools.csdevkit",
			"ms-dotnettools.vscodeintellicode-csharp",
			"github.vscode-github-actions"
		]
	}
}
```

**Covers:** `.devcontainer/devcontainer.json`

## docker-compose.yml
Single-service Compose definition that builds the local `Dockerfile` and persists the container:

```yaml
version: '3'

services:
  devcontainer:
    build:
      context: .
      dockerfile: Dockerfile

    volumes:
      # Forwards the local Docker socket to the container.
      - /var/run/docker.sock:/var/run/docker-host.sock
      # Update this to wherever you want VS Code to mount the folder of your project
      - ../..:/workspaces:cached

    # Overrides default command so things don't shut down after the process ends.
    entrypoint: /usr/local/share/docker-init.sh
    command: sleep infinity
```

| Setting | Value |
|---|---|
| `build.context` | `.` (`.devcontainer/docker-compose.yml:6`) |
| `build.dockerfile` | `Dockerfile` (`.devcontainer/docker-compose.yml:7`) |
| `volumes[0]` | `/var/run/docker.sock:/var/run/docker-host.sock` (`.devcontainer/docker-compose.yml:11`) |
| `volumes[1]` | `../..:/workspaces:cached` (`.devcontainer/docker-compose.yml:13`) |
| `entrypoint` | `/usr/local/share/docker-init.sh` (`.devcontainer/docker-compose.yml:16`) |
| `command` | `sleep infinity` (`.devcontainer/docker-compose.yml:17`) |

Commented-out optional debugger support (`cap_add: SYS_PTRACE`, `security_opt: seccomp:unconfined`) and the note that `forwardPorts` belongs in `devcontainer.json`, not as `ports:` here for Codespaces (`.devcontainer/docker-compose.yml:20`).

**Covers:** `.devcontainer/docker-compose.yml`

## startup.sh
Post-creation bootstrap for .NET and Python, run verbatim on every fresh container:

```bash
#!/bin/bash

# dotnet setup
dotnet workload update
dotnet dev-certs https --trust

# python setup
pushd python
pip install uv
uv sync
source .venv/bin/activate
echo "export PATH=$PATH" >> ~/.bashrc
popd
```

| Step | Command |
|---|---|
| Update .NET workloads | `dotnet workload update` (`.devcontainer/startup.sh:4`) |
| Trust HTTPS dev certs | `dotnet dev-certs https --trust` (`.devcontainer/startup.sh:5`) |
| Enter Python package dir | `pushd python` (`.devcontainer/startup.sh:8`) |
| Install `uv` | `pip install uv` (`.devcontainer/startup.sh:9`) |
| Sync Python deps | `uv sync` (`.devcontainer/startup.sh:10`) |
| Activate venv + persist `PATH` | `source .venv/bin/activate` then `echo "export PATH=$PATH" >> ~/.bashrc` (`.devcontainer/startup.sh:11`) |

**Covers:** `.devcontainer/startup.sh`

**Covers:** `.devcontainer/Dockerfile`, `.devcontainer/devcontainer.json`, `.devcontainer/docker-compose.yml`, `.devcontainer/startup.sh`
