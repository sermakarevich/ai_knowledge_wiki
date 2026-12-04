[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# base-images
**In one sentence:** base-images builds and publishes the pinned Debian `triggerdotdev/node` and `triggerdotdev/bun` container images that deployed task containers run on.
## Key points
- Defines base images for deployed task containers published as `triggerdotdev/node:<major>-bookworm`, `triggerdotdev/bun:<line>-bookworm`, and `triggerdotdev/bun:<line>-node<major>-bookworm`, each with a `-build` variant (base-images/README.md:3-7).
- Selects the runtime stage via `RUNTIME_KIND` (`node` default, `bun` for bun entries) plus `BUN_SOURCE_IMAGE` (default `scratch`), so node builds never pull or copy the `bun-source` stage (base-images/Dockerfile:12-21).
- Composes bun images by copying `/usr/local/bin/bun` from a pinned `oven/bun` image onto either a `node:slim` base (legacy node+bun) or a `debian:bookworm-slim` base (node-less), exposing `BUN_INSTALL_BIN=/usr/local/bin` and a `bun` user/group at uid/gid 1001 (base-images/Dockerfile:23-36).
- Installs runtime `PACKAGES` from a pinned Debian snapshot archive and then restores apt to the live archive, requiring `DEBIAN_SNAPSHOT` and `PACKAGES` build args (base-images/Dockerfile:50-67).
- Provides a `build` stage that additionally installs `BUILD_PACKAGES` (`python3 make g++`) from the same snapshot for the `-build` native-module toolchain variants (base-images/Dockerfile:71-91).
- Pins every input in `images.json`: shared `packages`, `buildPackages`, `suite`, and per-image `repo`/`tag`/`base` digests plus `runtimeKind`/`bunSource` for bun entries (base-images/images.json:1-48).
- Keeps tags mutable (rebuilt in place to pick up security updates) alongside immutable per-publish tags, and consumers pin digests via CLI-generated Containerfiles (base-images/README.md:38-48).
---
## Dockerfile — runtime stage selection
Multi-stage build with `bun-source`, `runtime-node`, `runtime-bun`, `runtime`, and `build` stages (base-images/Dockerfile:31-77).

Verbatim excerpts (base-images/Dockerfile:7-21, 31-46):

```dockerfile
ARG BASE_IMAGE
ARG RUNTIME_KIND=node
ARG BUN_SOURCE_IMAGE=scratch
FROM ${BUN_SOURCE_IMAGE} AS bun-source
FROM ${BASE_IMAGE} AS runtime-node
FROM ${BASE_IMAGE} AS runtime-bun
ARG BUN_INSTALL_BIN=/usr/local/bin
ENV BUN_INSTALL_BIN=${BUN_INSTALL_BIN}
ENV BUN_RUNTIME_TRANSPILER_CACHE_PATH=0
COPY --from=bun-source /usr/local/bin/bun /usr/local/bin/bun
RUN groupadd bun --gid 1001 && \
  useradd bun --uid 1001 --gid bun --shell /bin/sh --create-home && \
  ln -sf /usr/local/bin/bun /usr/local/bin/bunx && \
  bun --version
FROM runtime-${RUNTIME_KIND} AS runtime
```

| Build ARG | Default | Purpose (per chunk) |
|---|---|---|
| `BASE_IMAGE` | (required) | Upstream slim base pinned by digest in `images.json` (base-images/Dockerfile:7) |
| `RUNTIME_KIND` | `node` | Selects `runtime-node` vs `runtime-bun`; bun entries set `RUNTIME_KIND=bun` (base-images/Dockerfile:12) |
| `BUN_SOURCE_IMAGE` | `scratch` | Official `oven/bun` image (pinned by digest) used only for bun builds (base-images/Dockerfile:13) |
| `BUN_INSTALL_BIN` | `/usr/local/bin` | Exported as `ENV`; resolved by `execPathForRuntime` (base-images/Dockerfile:36-37) |
| `DEBIAN_SNAPSHOT` | (required) | Snapshot timestamp, e.g. `20260812-000000` (base-images/Dockerfile:48) |
| `DEBIAN_SUITE` | `bookworm` | Checked against `/etc/os-release` `VERSION_CODENAME`; build fails on mismatch (base-images/Dockerfile:49-58) |
| `PACKAGES` | (required) | Runtime system packages (base-images/Dockerfile:50) |
| `BUILD_PACKAGES` | (required, build stage) | Native-module toolchain packages (base-images/Dockerfile:81) |
| `DEBIAN_FRONTEND` | `noninteractive` | `ARG`, not `ENV`: build-only, must not leak into task containers (base-images/Dockerfile:52-53) |

Ephemeral task containers gain nothing from the on-disk transpiler cache, so `BUN_RUNTIME_TRANSPILER_CACHE_PATH=0` is set (base-images/Dockerfile:39).

## Dockerfile — snapshot apt install and restore
Both `runtime` and `build` stages follow the same pattern (base-images/Dockerfile:58-75, 84-99): move live sources aside, write a `snapshot.list` pointing at `snapshot.debian.org` (`debian`, `debian-security`, `debian-updates`) with `check-valid-until=no`, set retry/timeout `Acquire::Retries "5"` / `Acquire::http::Timeout "30"`, `apt-get update`, install/upgrade, then delete the snapshot list and restore the live sources and clean apt/log caches.

Verbatim runtime core (base-images/Dockerfile:62-75):

```dockerfile
printf '%s\n' \
  "deb [check-valid-until=no signed-by=/usr/share/keyrings/debian-archive-keyring.gpg] http://snapshot.debian.org/archive/debian/${DEBIAN_SNAPSHOT} ${DEBIAN_SUITE} main" \
  "deb [check-valid-until=no signed-by=/usr/share/keyrings/debian-archive-keyring.gpg] http://snapshot.debian.org/archive/debian-security/${DEBIAN_SNAPSHOT} ${DEBIAN_SUITE}-security main" \
  "deb [check-valid-until=no signed-by=/usr/share/keyrings/debian-archive-keyring.gpg] http://snapshot.debian.org/archive/debian/${DEBIAN_SNAPSHOT} ${DEBIAN_SUITE}-updates main" \
  > /etc/apt/sources.list.d/snapshot.list && \
printf 'Acquire::Retries "5";\nAcquire::http::Timeout "30";\n' > /etc/apt/apt.conf.d/99-snapshot-retries && \
apt-get update && \
apt-get upgrade -y --with-new-pkgs && \
apt-get install -y --no-install-recommends ${PACKAGES} && \
apt-get clean && \
rm /etc/apt/sources.list.d/snapshot.list /etc/apt/apt.conf.d/99-snapshot-retries && \
mv /tmp/debian.sources /etc/apt/sources.list.d/debian.sources && \
{ [ ! -f /tmp/upstream-sources.list ] || mv /tmp/upstream-sources.list /etc/apt/sources.list; } && \
rm -rf /var/lib/apt/lists/* /var/log/dpkg.log /var/log/apt /var/log/alternatives.log /var/cache/ldconfig/aux-cache /var/cache/debconf/*-old
```

Notes from the chunk: `http`, not `https`, because slim bases have no `ca-certificates` yet and apt integrity comes from GPG-signed Release files; `check-valid-until=no` because pinned Release files outlive their Valid-Until window (base-images/Dockerfile:56-57). The `runtime` stage runs `apt-get upgrade -y --with-new-pkgs` plus `apt-get install PACKAGES`, while the `build` stage (from `runtime AS build`) runs only `apt-get install BUILD_PACKAGES` (base-images/Dockerfile:68-70, 93-94).

## README — image flavours and system packages
Each image is its upstream slim base (pinned by digest in `images.json`) with all preinstalled Debian packages upgraded to the pinned snapshot state, plus `busybox, ca-certificates, dumb-init, git, openssl`; apt stays configured for the live archive so derived images behave like their upstream bases (base-images/README.md:9-13).

| Published repo:tag | Base | Bun source | Notes |
|---|---|---|---|
| `node:21-bookworm`, `22-bookworm`, `24-bookworm`, `26-bookworm` | pinned `node:<major>-slim` digest | — | Node runtime images (base-images/images.json:8-27) |
| `bun:1.3-node20-bookworm` | pinned `node:20.20.2-bookworm-slim` digest | pinned `oven/bun:1.3.3-slim` digest | `runtimeKind: bun`; legacy node+bun, keeps `node` binary (base-images/images.json:28-33; base-images/README.md:22-24) |
| `bun:1.3-bookworm` | pinned `debian:bookworm-slim` digest | pinned `oven/bun:1.3.14-slim` digest | `runtimeKind: bun`; node-less, no `node` binary (base-images/images.json:35-40; base-images/README.md:25-27) |
| `bun:1.4-bookworm` | pinned `debian:bookworm-slim` digest | pinned `oven/bun:1.4.2-slim` digest | `runtimeKind: bun`; node-less (base-images/images.json:41-46; base-images/README.md:25-27) |

Each also has a `-build` variant adding the native-module toolchain (`python3, make, g++`) (base-images/README.md:5-7; base-images/images.json:2). Bun layout: `bun` on `PATH` at `/usr/local/bin/bun`, `BUN_INSTALL_BIN` pointing there, `bunx` symlink, `bun` user/group uid/gid 1001 (node base already owns 1000; supervisor pins bun tasks to 1001) (base-images/Dockerfile:27-30; base-images/README.md:29-31).

## README — tags, reproducibility, publishing
Tags are mutable and rebuilt in place on demand (each rebuild picks up security updates up to its snapshot date); each publish also pushes an immutable per-publish tag (snapshot timestamp plus commit, e.g. `22-bookworm-20260812-000000-45444a7`) that must never be deleted since shipped CLI releases pin their digests (base-images/README.md:38-42). The node/bun runtime binaries only move when base digests in `images.json` are bumped; when bumping, keep the snapshot at least as new as the upstream image's own archive state or the upgrade step silently becomes a no-op (base-images/README.md:43-46). Consumers pin digests: the CLI's generated Containerfile references e.g. `triggerdotdev/node:22-bookworm@sha256:...`, moving only on CLI releases (base-images/README.md:46-48).

Reproducibility: packages install from the Debian snapshot archive with the timestamp recorded in the `dev.trigger.debian-snapshot` label; the workflow exports layers with timestamps normalized to the snapshot date (`SOURCE_DATE_EPOCH` plus `rewrite-timestamp`), so layers are a pure function of (upstream base digest, snapshot timestamp, package list) (base-images/README.md:52-56). Verification rebuilds with recorded inputs and compares layer digests; manifest/config digests differ due to build-metadata labels like source revision (base-images/README.md:57-60). Verbatim verify sketch inputs (base-images/README.md:64-75):

```bash
SNAPSHOT=$(docker buildx imagetools inspect triggerdotdev/node:22-bookworm \
  --format '{{index (index .Image "linux/amd64").Config.Labels "dev.trigger.debian-snapshot"}}')
EPOCH=$(date -u -d "${SNAPSHOT:0:4}-${SNAPSHOT:4:2}-${SNAPSHOT:6:2} ${SNAPSHOT:9:2}:${SNAPSHOT:11:2}:${SNAPSHOT:13:2}Z" +%s)
docker buildx build base-images --target runtime \
  --build-arg BASE_IMAGE="<base from images.json>" \
  --build-arg PACKAGES="<packages from images.json>" \
  --build-arg DEBIAN_SNAPSHOT="$SNAPSHOT" \
  --build-arg SOURCE_DATE_EPOCH="$EPOCH" \
  --platform linux/amd64,linux/arm64 \
  --provenance false \
  --output type=oci,dest=rebuilt.tar,rewrite-timestamp=true
```

For `-build` use `--target build` plus `--build-arg BUILD_PACKAGES`; layer digests are stable for a given BuildKit version and compression settings (base-images/README.md:78-80). Every published digest carries a GitHub build provenance attestation; a publish whose attestation fails goes red and is re-run, verified via `gh attestation verify oci://index.docker.io/triggerdotdev/node:22-bookworm --repo triggerdotdev/trigger.dev --signer-workflow triggerdotdev/trigger.dev/.github/workflows/base-images.yml` (base-images/README.md:83-90). Publishing: `.github/workflows/base-images.yml` publishes on manual dispatch and on changes to this directory; PRs build without pushing; after publish the job-summary digests update `BASE_IMAGE` pins in `packages/cli-v3/src/deploy/buildImage.ts` (base-images/README.md:93-98).

## images.json — pinned inputs matrix
Shared keys (base-images/images.json:1-4):

```json
{
  "packages": "busybox ca-certificates dumb-init git openssl",
  "buildPackages": "python3 make g++",
  "suite": "bookworm"
}
```

| JSON field | Meaning |
|---|---|
| `packages` | Runtime `PACKAGES` arg value (base-images/images.json:2) |
| `buildPackages` | `BUILD_PACKAGES` arg value for `-build` variants (base-images/images.json:3) |
| `suite` | `DEBIAN_SUITE` value `bookworm` (base-images/images.json:4) |
| `images[].repo` / `images[].tag` | Destination repo (`node`/`bun`) and tag (base-images/images.json:8-46) |
| `images[].base` | Upstream base image ref pinned by digest (base-images/images.json:9-45) |
| `images[].runtimeKind` | `"bun"` only on bun entries; selects `runtime-bun` stage (base-images/images.json:31-46) |
| `images[].bunSource` | Official `oven/bun` slim ref pinned by digest, only on bun entries (base-images/images.json:32-45) |

No files were noted as truncated in this chunk; all claims are grounded in the 3 listed source files.

**Covers:** base-images/Dockerfile, base-images/README.md, base-images/images.json
