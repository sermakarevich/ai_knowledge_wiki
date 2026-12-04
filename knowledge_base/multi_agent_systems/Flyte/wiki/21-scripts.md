> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Scripts
**In one sentence:** The `scripts/` component provides shell helpers that run repo commands inside the CI Docker image, start a local S3-compatible object store, and stamp release versions into Helm charts.
## Key points
- `scripts/docker-dev.sh` wraps `docker run` against image `ghcr.io/flyteorg/flyte/ci:v2` with the repo root mounted at `/workspace` (scripts/docker-dev.sh:18-19).
- `scripts/docker-dev.sh` supports three invocation modes: no args starts an interactive `bash` shell, `pull` refreshes the CI image, and any other args are executed inside the container (scripts/docker-dev.sh:39-45, scripts/docker-dev.sh:69-85).
- `scripts/docker-dev.sh` resolves the repo root as the parent of the script directory and aborts when `docker info` fails (scripts/docker-dev.sh:27, scripts/docker-dev.sh:63-67).
- `scripts/start-rustfs.sh` starts a detached `rustfs/rustfs:latest` container named `flyte-rustfs` exposing ports `9000`/`9001` with `minioadmin`/`minioadmin` credentials (scripts/start-rustfs.sh:95-107).
- `scripts/start-rustfs.sh` polls `http://localhost:9000/health` up to 15 times, then creates bucket `flyte-data` via S3 `PUT` and prints API, console, credential, and in-cluster endpoints (scripts/start-rustfs.sh:96, scripts/start-rustfs.sh:110-122).
- `scripts/tag-helm.sh` rewrites the `version: ... # VERSION` marker in `charts/flyte-binary/Chart.yaml` and `charts/flyte-core/Chart.yaml` from the `$VERSION` environment variable (scripts/tag-helm.sh:138-139).
- `scripts/tag-helm.sh` replaces the `v0.2.0` placeholder in `charts/flyte-binary/README.md` and the `tag: ... # FLYTE_TAG` marker in both charts' `values.yaml` files with `${VERSION}` (scripts/tag-helm.sh:140-144).
---
## docker-dev.sh — CI container runner
Runs local commands (e.g. `make gen`, `buf lint`, `cargo build`) inside the CI image so the host does not need the toolchain installed (scripts/docker-dev.sh:10-14, scripts/docker-dev.sh:54-58).

Verbatim excerpt:
```bash
IMAGE="ghcr.io/flyteorg/flyte/ci:v2"
WORKSPACE="/workspace"
```
(scripts/docker-dev.sh:18-19)

```bash
REPO_ROOT="$(cd "$(dirname "$0")/.." && pwd)"
```
(scripts/docker-dev.sh:27)

Dispatch table:

| Invocation | Behavior |
|---|---|
| `./scripts/docker-dev.sh` | Starts interactive shell (`docker run --rm -it ... bash`) (scripts/docker-dev.sh:70-76) |
| `./scripts/docker-dev.sh pull` | Runs `docker pull "$IMAGE"` and exits (scripts/docker-dev.sh:40-45) |
| `./scripts/docker-dev.sh help \| --help \| -h` | Prints usage/examples and exits (scripts/docker-dev.sh:46-60) |
| `./scripts/docker-dev.sh <command>` | Runs `docker run --rm -v "$REPO_ROOT:$WORKSPACE" -w "$WORKSPACE" "$IMAGE" "$@"` (scripts/docker-dev.sh:78-85) |

Preconditions and output helpers:

- `set -e` aborts on first error (scripts/docker-dev.sh:16).
- `docker info` check exits `1` with `Error: Docker is not running...` when the daemon is down (scripts/docker-dev.sh:63-67).
- `info()` prefixes messages with `🐳` in blue; `success()` prefixes with `✓` in green (scripts/docker-dev.sh:22-36).

## start-rustfs.sh — local object store
Starts RustFS, described in-script as a lightweight fast alternative to MinIO, for local development (scripts/start-rustfs.sh:91-93).

Verbatim excerpt:
```bash
CONTAINER_NAME="flyte-rustfs"
BUCKET_NAME="flyte-data"
```
(scripts/start-rustfs.sh:95-96)

```bash
docker run --name "$CONTAINER_NAME" \
  -p 9000:9000 -p 9001:9001 \
  -e RUSTFS_ACCESS_KEY=minioadmin \
  -e RUSTFS_SECRET_KEY=minioadmin \
  -d rustfs/rustfs:latest
```
(scripts/start-rustfs.sh:103-107)

| Parameter | Value |
|---|---|
| `CONTAINER_NAME` | `flyte-rustfs` (scripts/start-rustfs.sh:95) |
| `BUCKET_NAME` | `flyte-data` (scripts/start-rustfs.sh:96) |
| Host ports | `9000` (API), `9001` (console) (scripts/start-rustfs.sh:104) |
| `RUSTFS_ACCESS_KEY` / `RUSTFS_SECRET_KEY` | `minioadmin` / `minioadmin` (scripts/start-rustfs.sh:105-106) |

Startup sequence:

- Stops and removes any existing `$CONTAINER_NAME` container, ignoring errors (`|| true`) (scripts/start-rustfs.sh:98-100).
- Polls `http://localhost:9000/health` with `curl -sf` up to 15 one-second retries (scripts/start-rustfs.sh:110-125).
- On success, issues `curl -sf -X PUT "http://localhost:9000/$BUCKET_NAME" -u minioadmin:minioadmin` to create the default bucket, then prints `http://localhost:9000`, `http://localhost:9001`, credentials, bucket, and `http://host.docker.internal:9000` for k3d/orbstack pods (scripts/start-rustfs.sh:113-122).
- On 15 failed polls, prints `RustFS failed to start` and exits `1` (scripts/start-rustfs.sh:127-128).

## tag-helm.sh — release version stamping
Expects `$VERSION` in the environment and rewrites version/tag markers in the two distributable charts (scripts/tag-helm.sh:138-144).

Verbatim excerpt:
```bash
grep -rlZ "version:[^P]*# VERSION" ./charts/flyte-binary/Chart.yaml | xargs -0 sed -i "s/version:[^P]*# VERSION/version: ${VERSION} # VERSION/g"
grep -rlZ "version:[^P]*# VERSION" ./charts/flyte-core/Chart.yaml | xargs -0 sed -i "s/version:[^P]*# VERSION/version: ${VERSION} # VERSION/g"
sed "s/v0.2.0/${VERSION}/g" ./charts/flyte-binary/README.md > temp.txt && mv temp.txt ./charts/flyte-binary/README.md
sed -i "s,tag:[^P]*# FLYTE_TAG,tag: ${VERSION} # FLYTE_TAG," ./charts/flyte-binary/values.yaml
sed -i "s,tag:[^P]*# FLYTE_TAG,tag: ${VERSION} # FLYTE_TAG," ./charts/flyte-core/values.yaml
```
(scripts/tag-helm.sh:138-144)

| Target file | Marker rewritten |
|---|---|
| `charts/flyte-binary/Chart.yaml` | `version: ... # VERSION` → `version: ${VERSION} # VERSION` (scripts/tag-helm.sh:138) |
| `charts/flyte-core/Chart.yaml` | `version: ... # VERSION` → `version: ${VERSION} # VERSION` (scripts/tag-helm.sh:139) |
| `charts/flyte-binary/README.md` | `v0.2.0` → `${VERSION}` (scripts/tag-helm.sh:140) |
| `charts/flyte-binary/values.yaml` | `tag: ... # FLYTE_TAG` → `tag: ${VERSION} # FLYTE_TAG` (scripts/tag-helm.sh:143) |
| `charts/flyte-core/values.yaml` | `tag: ... # FLYTE_TAG` → `tag: ${VERSION} # FLYTE_TAG` (scripts/tag-helm.sh:144) |

The script runs under `#!/usr/bin/env bash` with `set -e` (scripts/tag-helm.sh:134-136). No files in this chunk were noted as truncated.

**Covers:** `scripts/docker-dev.sh`, `scripts/start-rustfs.sh`, `scripts/tag-helm.sh`
