[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Docker
**In one sentence:** The `docker/` component builds and documents the single distributable Haystack 2.x base image (`haystack:base-<version>`) from a pinned Python 3.12-slim multi-stage Dockerfile orchestrated by `docker-bake.hcl`.
## Key points
- Ships one image variant for Haystack 2.x, `haystack:base-<version>`, containing a working Python environment with Haystack preinstalled and meant to be derived `FROM` (docker/README.md:57-60).
- Uses a two-stage build (`build-image` then `final`) on a pinned `python:3.12-slim@sha256:090ba77e…` digest so images resolve by hash even when build args are absent (docker/Dockerfile.base:12-15, docker/Dockerfile.base:39-41).
- Build stage shallow-clones the Haystack repo at `${haystack_version}` into `/opt/haystack` and installs it into an isolated `/opt/venv` virtualenv that is copied into the final stage (docker/Dockerfile.base:26-32, docker/Dockerfile.base:41-43).
- Installs via `uv` (`ghcr.io/astral-sh/uv:0.11.17`) copied from image, explicitly upgrading `setuptools` for CVE-2022-40897 before `uv pip install .` (docker/Dockerfile.base:23-37).
- Orchestrates builds with BuildKit `docker buildx bake base`, allowing any `docker-bake.hcl` variable override such as `HAYSTACK_VERSION=mybranch_or_tag BASE_IMAGE_TAG_SUFFIX=latest … --no-cache` (docker/README.md:64-74).
- `docker-bake.hcl` target `base` tags `${IMAGE_NAME}:base-${IMAGE_TAG_SUFFIX}` and conditionally adds `${IMAGE_NAME}:stable` only when `IS_STABLE=true`, building `linux/amd64` and `linux/arm64` (docker/docker-bake.hcl:138-150).
- Documents an Apple-M1 multi-platform workaround limiting bake to `*.platform=linux/arm64` when the `docker` driver reports multi-platform unsupported (docker/README.md:76-93).
---
## Dockerfile.base — pinned multi-stage base image
Verbatim build definition (docker/Dockerfile.base:12-43):
```dockerfile
ARG build_image=python:3.12-slim@sha256:090ba77e2958f6af52a5341f788b50b032dd4ca28377d2893dcf1ecbdfdfe203
ARG base_image=python:3.12-slim@sha256:090ba77e2958f6af52a5341f788b50b032dd4ca28377d2893dcf1ecbdfdfe203

FROM ${build_image} AS build-image

ARG DEBIAN_FRONTEND=noninteractive
ARG haystack_version

RUN apt-get update && \
    apt-get install -y --no-install-recommends git

COPY --from=ghcr.io/astral-sh/uv:0.11.17@sha256:03bdc89bb9798628846e60c3a9ad19006c8c3c724ccd2985a33145c039a0577b /uv /uvx /bin/

# Shallow clone Haystack repo, we'll install from the local sources
RUN git clone --depth=1 --branch=${haystack_version} https://github.com/deepset-ai/haystack.git /opt/haystack
WORKDIR /opt/haystack

RUN python3 -m venv /opt/venv
ENV PATH="/opt/venv/bin:$PATH"

RUN uv pip install --no-cache-dir -U setuptools && \
    uv pip install --no-cache-dir .

FROM ${base_image} AS final

COPY --from=build-image /opt/venv /opt/venv

ENV PATH="/opt/venv/bin:$PATH"
```

| Build ARG | Default | Purpose |
|---|---|---|
| `build_image` | `python:3.12-slim@sha256:090ba77e…` (docker/Dockerfile.base:12) | Base for compile/install stage; overridden by bake at build time (docker/Dockerfile.base:9-11) |
| `base_image` | `python:3.12-slim@sha256:090ba77e…` (docker/Dockerfile.base:13) | Base for slim runtime `final` stage (docker/Dockerfile.base:39) |
| `DEBIAN_FRONTEND` | `noninteractive` (docker/Dockerfile.base:17) | Suppresses interactive apt prompts during `git` install (docker/Dockerfile.base:20-21) |
| `haystack_version` | unset (docker/Dockerfile.base:18) | Branch/tag shallow-cloned from GitHub (docker/Dockerfile.base:26) |

## README.md — image usage and build instructions
Only one Haystack 2.x image is published (docker/README.md:57-60):
> `haystack:base-<version>` contains a working Python environment with Haystack preinstalled. This image is expected to be derived `FROM`.

Standard and custom builds (docker/README.md:64-74):
```sh
docker buildx bake base
HAYSTACK_VERSION=mybranch_or_tag BASE_IMAGE_TAG_SUFFIX=latest docker buildx bake base --no-cache
```
Multi-platform note: images support multiple architectures but local builds may fail with `multiple platforms feature is currently not supported for docker driver`; fix by overriding `platform`, e.g. `docker buildx bake base --set "*.platform=linux/arm64"` on Apple M1 (docker/README.md:76-93). License section defers to `LICENSE` plus contained-software licenses (docker/README.md:95-105).

## docker-bake.hcl — bake variables and `base` target
Verbatim variables and target (docker/docker-bake.hcl:111-150):
```hcl
variable "HAYSTACK_VERSION" { default = "main" }
variable "GITHUB_REF" { default = "" }
variable "IMAGE_NAME" { default = "deepset/haystack" }
variable "IMAGE_TAG_SUFFIX" { default = "local" }
variable "BASE_IMAGE_TAG_SUFFIX" { default = "local" }
variable "IS_STABLE" { default = "false" }

target "base" {
  dockerfile = "Dockerfile.base"
  tags = "${compact([
    "${IMAGE_NAME}:base-${IMAGE_TAG_SUFFIX}",
    equal("${IS_STABLE}", "true") ? "${IMAGE_NAME}:stable" : ""
  ])}"
  args = {
    build_image = "python:3.12-slim@sha256:090ba77e2958f6af52a5341f788b50b032dd4ca28377d2893dcf1ecbdfdfe203"
    base_image = "python:3.12-slim@sha256:090ba77e2958f6af52a5341f788b50b032dd4ca28377d2893dcf1ecbdfdfe203"
    haystack_version = "${HAYSTACK_VERSION}"
  }
  platforms = ["linux/amd64", "linux/arm64"]
}
```

| Variable | Default (docker/docker-bake.hcl:111-133) | Effect |
|---|---|---|
| `HAYSTACK_VERSION` | `main` | Passed as `haystack_version` build arg selecting cloned branch/tag (docker/docker-bake.hcl:147) |
| `GITHUB_REF` | `""` | Declared but unused by the `base` target shown (docker/docker-bake.hcl:115-117) |
| `IMAGE_NAME` | `deepset/haystack` | Tag prefix (docker/docker-bake.hcl:119-121) |
| `IMAGE_TAG_SUFFIX` | `local` | Produces `base-<suffix>` tag (docker/docker-bake.hcl:140-141) |
| `BASE_IMAGE_TAG_SUFFIX` | `local` | Declared; referenced in README custom-build example but not in `base` target args (docker/docker-bake.hcl:127-129, docker/README.md:73) |
| `IS_STABLE` | `false` | When `true`, additionally tags `stable`; `2.Y.Z` releases use this (docker/docker-bake.hcl:131-142) |

**Covers:** `docker/Dockerfile.base`, `docker/README.md`, `docker/docker-bake.hcl`
