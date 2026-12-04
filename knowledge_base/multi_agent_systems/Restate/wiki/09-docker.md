[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Docker
**In one sentence:** The `docker/` component defines multi-stage, multi-arch Docker builds that compile the `restate-server`, `restate` CLI, `restatectl` (and `restate-doctor`) Rust binaries and package them into minimal `debian:trixie-slim` (or Fedora) runtime images.
## Key points
- The release build (`docker/Dockerfile`) is a multi-stage `planner → base → builder → upload-* → runtime` pipeline that compiles `restate-cli`, `restate-server`, and `restatectl` with `just chef-cook`/`just build` (docker/Dockerfile:14, docker/Dockerfile:62, docker/Dockerfile:72).
- The build is multi-arch via `base-amd64`/`base-arm64` stages selected by `base-$TARGETARCH`, with per-arch sccache ports `4226` (amd64) and `4227` (arm64) (docker/Dockerfile:24, docker/Dockerfile:27, docker/Dockerfile:29).
- Build behaviour is controlled by `ARG`s `UPLOAD_DEBUGINFO=false`, `CARGO_PROFILE=release`, `BUILD_INDIVIDUALLY=false`, and `RESTATE_FEATURES=''` (docker/Dockerfile:11, docker/Dockerfile:53, docker/Dockerfile:55, docker/Dockerfile:56).
- The `upload-false` vs `upload-true` stages (selected by `FROM upload-$UPLOAD_DEBUGINFO`) decide whether debug symbols are discarded or split out with `objcopy`, uploaded to PolarSignals with `parca-debuginfo upload`, and shipped with a `download-restate-debug-symbols.sh` helper (docker/Dockerfile:70, docker/Dockerfile:87, docker/Dockerfile:116).
- Every runtime stage is `debian:trixie-slim`, installs only `jq` and `curl` for health checks, copies `NOTICE`/`LICENSE`, `/etc/ssl`, and the three binaries to `/usr/local/bin`, and sets `ENTRYPOINT ["/usr/local/bin/restate-server"]` (docker/Dockerfile:125, docker/Dockerfile:127, docker/Dockerfile:131, docker/Dockerfile:140).
- `docker/Dockerfile.refresh` rebuilds only the runtime layer from `SOURCE_IMAGE` plus `BASE_IMAGE` to pick up security updates without recompiling binaries (docker/Dockerfile.refresh:20, docker/Dockerfile.refresh:25).
- `docker/tools.Dockerfile` builds a diagnostics image containing `restatectl`, `restate`, and `restate-doctor` plus `iproute2`, `tcpdump`, `procps`, `htop`, `rocksdb-tools` and friends, defaulting to `CMD ["/bin/bash"]` (docker/tools.Dockerfile:40, docker/tools.Dockerfile:51, docker/tools.Dockerfile:63).
---
## Release image build (`Dockerfile`)
Verbatim stage skeleton:

```
ARG UPLOAD_DEBUGINFO=false
FROM --platform=$BUILDPLATFORM ghcr.io/restatedev/dev-tools:1.19.0 AS planner
COPY . .
RUN just chef-prepare
```

```
FROM base-$TARGETARCH AS builder
ARG SCCACHE_SERVER_PORT
ARG TARGETARCH
ARG UPLOAD_DEBUGINFO
ENV RUSTC_WRAPPER=/usr/bin/sccache
ENV SCCACHE_DIR=/var/cache/sccache
```

Cross-compilation shims (verbatim):

```
ENV krb5_cv_attr_constructor_destructor=yes
ENV ac_cv_func_regcomp=yes
ENV ac_cv_printf_positional=yes
ENV ac_cv_gssapi_supports_spnego=yes
```
(docker/Dockerfile:42, docker/Dockerfile:43, docker/Dockerfile:44, docker/Dockerfile:48).

Build args table:

| Arg | Default | Effect |
|---|---|---|
| `UPLOAD_DEBUGINFO` | `false` | selects `upload-false` vs `upload-true` final stage (docker/Dockerfile:11) |
| `CARGO_PROFILE` | `release` | Cargo profile passed as `--profile="$CARGO_PROFILE"` (docker/Dockerfile:53) |
| `BUILD_INDIVIDUALLY` | `false` | `true` builds `-p restate-cli`, `-p restate-server`, `-p restatectl` one by one to avoid feature unification; `false` builds them together (docker/Dockerfile:55) |
| `RESTATE_FEATURES` | `''` | forwarded as `features="$RESTATE_FEATURES"` (docker/Dockerfile:56) |
| `SCCACHE_SERVER_PORT` | `4226` amd64 / `4227` arm64 | avoids sharing the sccache port between multiplatform builds (docker/Dockerfile:24, docker/Dockerfile:27) |

The cook step (verbatim, joint-build branch):

```
just arch="$TARGETARCH" libc=gnu features="$RESTATE_FEATURES" chef-cook --profile="$CARGO_PROFILE" -p restate-cli -p restate-server -p restatectl;
```
(docker/Dockerfile:66).

The `upload-false` stage builds, generates the notice file, remaps the profile directory (`dev|test → debug`, `release|bench → release`), and flattens the output to `target/` (docker/Dockerfile:72, docker/Dockerfile:79, docker/Dockerfile:81):

```
just notice-file && \
case "$CARGO_PROFILE" in dev|test) profile_dir=debug ;; release|bench) profile_dir=release ;; *) profile_dir="$CARGO_PROFILE" ;; esac && \
target_dir="target/$(just arch="$TARGETARCH" libc=gnu print-target)/$profile_dir" && \
mv "$target_dir/restate-server" target/restate-server && \
mv "$target_dir/restatectl" target/restatectl && \
mv "$target_dir/restate" target/restate
```

It then installs the placeholder helper (docker/Dockerfile:85):

```
RUN cp docker/scripts/no-restate-debug-symbols.sh target/download-restate-debug-symbols.sh
```

The `upload-true` stage additionally keeps full debug info (`CARGO_PROFILE_${profile_env}_DEBUG=true`), splits it with `objcopy --only-keep-debug`, strips the binaries, re-links with `--add-gnu-debuglink`, and uploads (docker/Dockerfile:87, docker/Dockerfile:106, docker/Dockerfile:111):

```
$(just --set arch $TARGETARCH --evaluate _arch)-linux-gnu-objcopy --only-keep-debug target/restate-server target/restate-server.debug && \
$(just --set arch $TARGETARCH --evaluate _arch)-linux-gnu-objcopy --strip-debug target/restate-server && \
$(just --set arch $TARGETARCH --evaluate _arch)-linux-gnu-objcopy --add-gnu-debuglink=target/restate-server.debug target/restate-server && \
parca-debuginfo upload --store-address=grpc.polarsignals.com:443 --bearer-token-file=/run/secrets/parca --no-extract --type=debuginfo target/restate-server.debug || \
echo "parca-debuginfo upload failed; debug symbols will be available as build artifact"
```

A minimal `scratch` stage exposes only the symbols for artifact extraction (docker/Dockerfile:120):

```
FROM scratch AS debug-symbols
COPY --from=upload-true /restate/target/restate-server.debug /
```

Runtime stage (verbatim excerpt, docker/Dockerfile:125, docker/Dockerfile:127, docker/Dockerfile:140):

```
FROM debian:trixie-slim AS runtime
RUN apt-get update && apt-get install --no-install-recommends -y jq curl && rm -rf /var/lib/apt/lists/*
RUN mkdir -p /usr/local/bin/.debug && \
    ln -s /tmp/.debug/restate-server.debug /usr/local/bin/.debug/restate-server.debug
COPY --from=upload /restate/target/restate-server /usr/local/bin
COPY --from=upload /restate/target/restatectl /usr/local/bin
COPY --from=upload /restate/target/restate /usr/local/bin
WORKDIR /
ENTRYPOINT ["/usr/local/bin/restate-server"]
```

## Refresh build (`Dockerfile.refresh`)
Re-applies the current binaries onto a fresh base image without recompiling. Usage is documented in the file header (docker/Dockerfile.refresh:5, docker/Dockerfile.refresh:8):

```
# Refreshes an existing Restate image with an updated base image to include
# the latest security updates without rebuilding the binaries.
#   docker buildx build \
#     --build-arg SOURCE_IMAGE=ghcr.io/restatedev/restate:1.6.0 \
#     --build-arg BASE_IMAGE=debian:trixie-slim \
#     -f docker/Dockerfile.refresh .
```

Verbatim logic (docker/Dockerfile.refresh:20, docker/Dockerfile.refresh:25, docker/Dockerfile.refresh:33):

```
ARG SOURCE_IMAGE
ARG BASE_IMAGE
FROM ${SOURCE_IMAGE} AS source
FROM ${BASE_IMAGE} AS runtime
RUN apt-get update && apt-get install --no-install-recommends -y jq curl && rm -rf /var/lib/apt/lists/*
COPY --from=source /usr/local/bin/restate-server /usr/local/bin/
COPY --from=source /usr/local/bin/restatectl /usr/local/bin/
COPY --from=source /usr/local/bin/restate /usr/local/bin/
WORKDIR /
ENTRYPOINT ["/usr/local/bin/restate-server"]
```

| Arg | Meaning |
|---|---|
| `SOURCE_IMAGE` | existing Restate image to copy binaries, `NOTICE`/`LICENSE`, and `/etc/ssl` from (docker/Dockerfile.refresh:20) |
| `BASE_IMAGE` | fresh runtime base (e.g. `debian:trixie-slim`) receiving the copies (docker/Dockerfile.refresh:21) |

## Debug image (`debug.Dockerfile`)
Same `planner → base(-amd64/-arm64) → builder` front end as the release build, but always builds the `debug` profile with `CARGO_INCREMENTAL=0`, never strips symbols, and ends in a `debian:trixie-slim` runtime with the unstripped binaries (docker/debug.Dockerfile:1, docker/debug.Dockerfile:22, docker/debug.Dockerfile:60):

```
ENV CARGO_INCREMENTAL=0
```

```
just arch=$TARGETARCH libc=gnu features=$RESTATE_FEATURES build -p restate-cli -p restate-server -p restatectl; \
just notice-file && \
mv target/$(just arch=$TARGETARCH libc=gnu print-target)/debug/restate-server target/restate-server && \
mv target/$(just arch=$TARGETARCH libc=gnu print-target)/debug/restatectl target/restatectl && \
mv target/$(just arch=$TARGETARCH libc=gnu print-target)/debug/restate target/restate
```

```
FROM debian:trixie-slim AS runtime
COPY --from=builder /restate/target/restate-server /usr/local/bin
COPY --from=builder /restate/target/restatectl /usr/local/bin
COPY --from=builder /restate/target/restate /usr/local/bin
ENTRYPOINT ["/usr/local/bin/restate-server"]
```

## Local binary image (`local-fedora.Dockerfile`)
Thin wrapper around a locally built binary; takes the host-built path as a build arg (docker/local-fedora.Dockerfile:14, docker/local-fedora.Dockerfile:17):

```
FROM fedora:latest
ARG RESTATE_BINARY_PATH
COPY $RESTATE_BINARY_PATH /usr/local/bin/restate-server
WORKDIR /
ENTRYPOINT ["/usr/local/bin/restate-server"]
```

## Debug-symbols helper scripts (`scripts/`)
`download-restate-debug-symbols.sh` fetches the matching `restate-server.debug` from the PolarSignals debuginfod server by `BUILD_ID` (the release Dockerfile patches the `BUILD_ID` placeholder with `readelf -n` output at build time). Verbatim fetch line (docker/scripts/download-restate-debug-symbols.sh:30):

```
curl --compressed -sL https://4bafe29d-dd3e-4c65-ba1d-54be833b2b69.debuginfod.polarsignals.com/buildid/BUILD_ID/debuginfo -o "$DEBUG_DIR/restate-server.debug"
```

It picks a writable directory first, because `/usr/local/bin` may be read-only; the image pre-creates the fallback symlink (docker/Dockerfile:129, docker/scripts/download-restate-debug-symbols.sh:20):

```
# The docker image has a symlink from /usr/local/bin/.debug/restate-server.debug -> /tmp/.debug/restate-server.debug
if rm -f /usr/local/bin/.debug/restate-server.debug 2>/dev/null; then
    DEBUG_DIR="/usr/local/bin/.debug"
else
    DEBUG_DIR="/tmp/.debug"
    mkdir -p "$DEBUG_DIR"
fi
```

`no-restate-debug-symbols.sh` is the placeholder installed when `UPLOAD_DEBUGINFO=false`; its entire body is (docker/scripts/no-restate-debug-symbols.sh:16):

```
echo "No debug symbols were uploaded at build time"
```

## Tools image (`tools.Dockerfile`)
Builds the operator/debugging trio `restate-cli`, `restate-doctor`, `restatectl` in release mode and ships them with a network/storage diagnostic toolkit (docker/tools.Dockerfile:40, docker/tools.Dockerfile:44, docker/tools.Dockerfile:51):

```
RUN just arch=$TARGETARCH libc=gnu features=$RESTATE_FEATURES chef-cook --release -p restate-cli -p restate-doctor -p restatectl
```

```
RUN --mount=type=cache,target=/var/cache/sccache \
    just arch=$TARGETARCH libc=gnu features=$RESTATE_FEATURES build --release -p restate-cli -p restate-doctor -p restatectl && \
    just notice-file && \
    mv target/$(just arch=$TARGETARCH libc=gnu print-target)/release/restate-doctor target/restate-doctor;
```

```
FROM debian:trixie-slim AS tools
RUN apt-get update && apt-get install --no-install-recommends -y \
    jq curl iproute2 iputils-ping tcpdump procps htop sysstat iotop \
    less ca-certificates file neovim binutils linux-perf du-dust hwinfo rocksdb-tools \
    && rm -rf /var/lib/apt/lists/*
COPY --from=builder /restate/target/restate-doctor /usr/local/bin
WORKDIR /
CMD [ "/bin/bash" ]
```

No truncated files were noted in the chunk; all seven source files above are fully covered.

**Covers:** `docker/Dockerfile`, `docker/Dockerfile.refresh`, `docker/debug.Dockerfile`, `docker/local-fedora.Dockerfile`, `docker/scripts/download-restate-debug-symbols.sh`, `docker/scripts/no-restate-debug-symbols.sh`, `docker/tools.Dockerfile`
