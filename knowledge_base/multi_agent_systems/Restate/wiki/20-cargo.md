[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# .cargo
**In one sentence:** The `.cargo` component centralizes Cargo build behavior for the Restate workspace via `.cargo/config.toml`, fixing test threading, vergen fallbacks, an `xtask` alias, and global plus per-target `rustflags`.
## Key points
- The component consists of a single file, `.cargo/config.toml` with 67 lines (`.cargo/config.toml:1`).
- The `[env]` section forces single-threaded tests with `RUST_TEST_THREADS = "1"` (`.cargo/config.toml:2`).
- The `[env]` section sets `VERGEN_DEFAULT_ON_ERROR = "1"` so builds without git metadata (e.g. Sapling checkouts, tarballs) fall back to placeholder `VERGEN_GIT_*` values instead of failing (`.cargo/config.toml:3-5`).
- The `[alias]` section defines `xtask = "run --package xtask --"` as the workspace task-runner shortcut (`.cargo/config.toml:7-8`).
- The `[build]` section sets global `rustflags` including `-C force-unwind-tables`, `--cfg uuid_unstable`, `--cfg tokio_unstable`, and `--cfg zerocopy_inline_always` (`.cargo/config.toml:10-18`).
- Per-target `rustflags` scope `-Ctarget-cpu` to Docker image builds only, because the cargo-dist release pipeline sets `RUSTFLAGS` in `.github/workflows/steps/release-build-setup.yml`, which mutually exclusively overrides config `rustflags` (`.cargo/config.toml:20-32`).
- The `x86_64-unknown-linux-gnu` and `x86_64-unknown-linux-musl` targets use `-Ctarget-cpu=broadwell` for SSE4.2/AVX2, while `aarch64-unknown-linux-gnu` and `aarch64-unknown-linux-musl` use `-Ctarget-cpu=neoverse-n1` for NEON (`.cargo/config.toml:35-38`, `.cargo/config.toml:45-47`, `.cargo/config.toml:55-57`, `.cargo/config.toml:65-66`).
- The `aarch64` targets add `-C force-frame-pointers=yes` for Parca support and the `musl` targets add `-C link-self-contained=yes` for static linking (`.cargo/config.toml:51`, `.cargo/config.toml:61`, `.cargo/config.toml:71-72`).
---
## [env] — test and vergen defaults
Verbatim excerpt:
```toml
[env]
RUST_TEST_THREADS = "1"
# Fall back to placeholder VERGEN_GIT_* values when the source tree has no git
# metadata (e.g. Sapling checkouts, tarballs) instead of failing the build.
VERGEN_DEFAULT_ON_ERROR = "1"
```
| Parameter | Value | Purpose (`.cargo/config.toml:1-5`) |
|---|---|---|
| `RUST_TEST_THREADS` | `"1"` | Run tests single-threaded |
| `VERGEN_DEFAULT_ON_ERROR` | `"1"` | Use placeholder `VERGEN_GIT_*` when git metadata is absent |

## [alias] — task runner shortcut
Verbatim excerpt (`.cargo/config.toml:7-8`):
```toml
[alias]
xtask = "run --package xtask --"
```
Exact parameter name: `xtask`; it expands `cargo xtask <args>` to `cargo run --package xtask -- <args>`.

## [build] — global rustflags
Verbatim excerpt (`.cargo/config.toml:10-18`):
```toml
[build]
# when changing these please also change .github/workflows/steps/release-build-setup.yml
rustflags = [
    "-C", "force-unwind-tables", # Include full unwind tables when aborting on panic
    "--cfg", "uuid_unstable", # Enable unstable Uuid
    "--cfg", "tokio_unstable", # Enable unstable tokio
    "--cfg", "tokio_unstable", # Enable unstable tokio
    "--cfg", "zerocopy_inline_always", # Optimize zerocopy usage
]
```
| Flag | Effect |
|---|---|
| `-C force-unwind-tables` | Include full unwind tables when aborting on panic (`.cargo/config.toml:13`) |
| `--cfg uuid_unstable` | Enable unstable Uuid (`.cargo/config.toml:14`) |
| `--cfg tokio_unstable` | Enable unstable tokio, listed twice (`.cargo/config.toml:15-16`) |
| `--cfg zerocopy_inline_always` | Optimize zerocopy usage (`.cargo/config.toml:17`) |

## Per-target rustflags — CPU tuning and linking
Scope note, verbatim (`.cargo/config.toml:20-34`):
```toml
# The `-Ctarget-cpu` flags below are intentionally scoped to Docker image builds only.
# Our cargo-dist release pipeline (npm/tarball artifacts) sets `RUSTFLAGS` as an env var
# in .github/workflows/steps/release-build-setup.yml, which fully overrides these per-target
# `rustflags` (Cargo treats env RUSTFLAGS and config rustflags as mutually exclusive).
# This preserves the broader-microarchitecture floor for the published binaries.
# If a future change needs `-Ctarget-cpu` to also apply to npm/tarball dists,
# update the RUSTFLAGS line in release-build-setup.yml (and regenerate release.yml).
```

| Target table | Extra flags vs. global set |
|---|---|
| `[target.x86_64-unknown-linux-gnu]` (`.cargo/config.toml:35-43`) | `-Ctarget-cpu=broadwell` — Enable SSE4.2 and AVX2 instructions |
| `[target.aarch64-unknown-linux-gnu]` (`.cargo/config.toml:45-53`) | `-Ctarget-cpu=neoverse-n1` — Enable NEON instructions; `-C force-frame-pointers=yes` — Enable frame pointers to support Parca |
| `[target.x86_64-unknown-linux-musl]` (`.cargo/config.toml:55-63`) | `-Ctarget-cpu=broadwell` — Enable SSE4.2 and AVX2 instructions; `-C link-self-contained=yes` — Link statically |
| `[target.aarch64-unknown-linux-musl]` (`.cargo/config.toml:65-74`) | `-Ctarget-cpu=neoverse-n1` — Enable NEON instructions; `-C force-frame-pointers=yes`; `-C link-self-contained=yes` — Link statically |

All per-target tables otherwise repeat the global set: `-C force-unwind-tables`, `--cfg uuid_unstable`, `--cfg tokio_unstable`, `--cfg zerocopy_inline_always` (`.cargo/config.toml:37-43`, `.cargo/config.toml:46-53`, `.cargo/config.toml:56-63`, `.cargo/config.toml:66-74`).

**Covers:** `.cargo/config.toml`
