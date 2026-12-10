> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# .devcontainer
**In one sentence:** Provides a reproducible VS Code containerized Go development environment for `inngest/inngest`.
## Key points
- Defines a 2-file VS Code Dev Container under `.devcontainer/` for local development of `inngest/inngest` (`.devcontainer/Dockerfile:1`, `.devcontainer/devcontainer.json:32`).
- Bases the image on `mcr.microsoft.com/vscode/devcontainers/go:0-${VARIANT}` with default `ARG VARIANT="1.18-bullseye"` (`.devcontainer/Dockerfile:12`, `.devcontainer/Dockerfile:13`).
- Installs OS packages `curl`, `build-essential`, and `goreleaser` via apt plus the Goreleaser apt source (`.devcontainer/Dockerfile:16`, `.devcontainer/Dockerfile:18`).
- Installs `cuelang.org/go/cmd/cue@latest` as the `vscode` user via `go install` (`.devcontainer/Dockerfile:21`, `.devcontainer/Dockerfile:22`).
- Installs `golangci-lint` version `v2.1.2` into `$(go env GOPATH)/bin` via the upstream install script (`.devcontainer/Dockerfile:23`).
- Configures the container build from `Dockerfile` with build arg `"VARIANT": "1-bullseye"`, including Apple Silicon guidance (`.devcontainer/devcontainer.json:33`, `.devcontainer/devcontainer.json:39`).
- Sets VS Code defaults `go.toolsManagement.checkForUpdates: local`, `go.useLanguageServer: true`, `go.gopath: /go`, plus five extensions and `remoteUser: vscode` (`.devcontainer/devcontainer.json:50`, `.devcontainer/devcontainer.json:56`, `.devcontainer/devcontainer.json:73`).
---
## Dockerfile
Base image and Go variant selection:

```dockerfile
ARG VARIANT="1.18-bullseye"
FROM mcr.microsoft.com/vscode/devcontainers/go:0-${VARIANT}
```

`.devcontainer/Dockerfile:12` defines `ARG VARIANT="1.18-bullseye"` with choices `1, 1.18, 1.17, 1-bullseye, 1.18-bullseye, 1.17-bullseye, 1-buster, 1.18-buster, 1.17-buster` (`.devcontainer/Dockerfile:11`); `.devcontainer/Dockerfile:13` pins `FROM mcr.microsoft.com/vscode/devcontainers/go:0-${VARIANT}`.

Additional OS packages (`.devcontainer/Dockerfile:15`):

```dockerfile
RUN echo 'deb [trusted=yes] https://repo.goreleaser.com/apt/ /' | sudo tee /etc/apt/sources.list.d/goreleaser.list \
  && apt-get update && export DEBIAN_FRONTEND=noninteractive \
  && apt-get -y install --no-install-recommends curl build-essential goreleaser
```

Non-apt installs run as `USER vscode` (`.devcontainer/Dockerfile:21`):

```dockerfile
RUN go install cuelang.org/go/cmd/cue@latest
RUN curl -sSfL https://raw.githubusercontent.com/golangci/golangci-lint/master/install.sh | sh -s -- -b $(go env GOPATH)/bin v2.1.2
```

`.devcontainer/Dockerfile:22` installs `cue`; `.devcontainer/Dockerfile:23` installs `golangci-lint v2.1.2`.

## devcontainer.json
Container identity and build (`.devcontainer/devcontainer.json:32`):

| Field | Value |
|---|---|
| `name` | `"inngest/inngest"` (`.devcontainer/devcontainer.json:32`) |
| `build.dockerfile` | `"Dockerfile"` (`.devcontainer/devcontainer.json:34`) |
| `build.args.VARIANT` | `"1-bullseye"` (`.devcontainer/devcontainer.json:39`) |
| `runArgs` | `["--cap-add=SYS_PTRACE", "--security-opt", "seccomp=unconfined"]` (`.devcontainer/devcontainer.json:42`) |
| `remoteUser` | `"vscode"` (`.devcontainer/devcontainer.json:73`) |

VS Code customizations (`.devcontainer/devcontainer.json:45`, `.devcontainer/devcontainer.json:47`):

| Setting | Value |
|---|---|
| `go.toolsManagement.checkForUpdates` | `"local"` (`.devcontainer/devcontainer.json:50`) |
| `go.useLanguageServer` | `true` (`.devcontainer/devcontainer.json:51`) |
| `go.gopath` | `"/go"` (`.devcontainer/devcontainer.json:52`) |

Extensions installed on create (`.devcontainer/devcontainer.json:56`):

| Extension ID |
|---|
| `golang.Go` (`.devcontainer/devcontainer.json:57`) |
| `brody715.vscode-cuelang` (`.devcontainer/devcontainer.json:58`) |
| `HashiCorp.terraform` (`.devcontainer/devcontainer.json:59`) |
| `ms-azuretools.vscode-docker` (`.devcontainer/devcontainer.json:60`) |
| `GraphQL.vscode-graphql` (`.devcontainer/devcontainer.json:61`) |

Features (`.devcontainer/devcontainer.json:74`):

| Feature | Value |
|---|---|
| `docker-from-docker` | `"20.10"` (`.devcontainer/devcontainer.json:75`) |
| `git` | `"os-provided"` (`.devcontainer/devcontainer.json:76`) |

Commented-out / inactive options preserved verbatim: `"forwardPorts": []` (`.devcontainer/devcontainer.json:67`) and `"postCreateCommand": "go version"` (`.devcontainer/devcontainer.json:70`).

**Covers:** `.devcontainer/Dockerfile`, `.devcontainer/devcontainer.json`
