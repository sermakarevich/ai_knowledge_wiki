> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# .clusterfuzzlite
**In one sentence:** The `.clusterfuzzlite` component builds Haystack's Atheris fuzz targets inside a pinned OSS-Fuzz base-builder image and declares the ClusterFuzzLite project configuration.
## Key points
- Provides a pinned ClusterFuzzLite / OSS-Fuzz build environment for Haystack's Atheris fuzz targets via `FROM gcr.io/oss-fuzz-base/base-builder-python@sha256:...` (`.clusterfuzzlite/Dockerfile:9`).
- Copies the repository into `$SRC/haystack` and sets it as the build workdir (`.clusterfuzzlite/Dockerfile:11-12`).
- Stages the build script at `$SRC/` via `COPY .clusterfuzzlite/build.sh $SRC/` (`.clusterfuzzlite/Dockerfile:13`).
- Installs the package under test with `python3 -m pip install --upgrade pip` followed by `pip3 install . --uploaded-prior-to=P1D` (`.clusterfuzzlite/build.sh:9-10`).
- Compiles every harness matching `"$SRC"/haystack/test/fuzz/fuzz_*.py` with `compile_python_fuzzer "$harness" --collect-submodules numpy` (`.clusterfuzzlite/build.sh:12-18`).
- Bundles NumPy submodules because PyInstaller's static analysis misses dynamically-loaded submodules such as `numpy._core._exceptions`, which would crash the frozen binary with `ModuleNotFoundError` and fail the bad-build check (`.clusterfuzzlite/build.sh:14-17`).
- Ships an optional libFuzzer seed corpus as `"$OUT/${name}_seed_corpus.zip"` when `"$SRC/haystack/test/fuzz/corpus/$name"` exists (`.clusterfuzzlite/build.sh:22-25`).
- Declares the project as `language: python` with the `address` sanitizer (`.clusterfuzzlite/project.yaml:3-5`).
---
## Dockerfile — pinned build environment
Verbatim excerpt (`.clusterfuzzlite/Dockerfile:9-13`):
```dockerfile
FROM gcr.io/oss-fuzz-base/base-builder-python@sha256:f606cee856c34585c314af4fbc41940bce398f5244fbfc757116188828f473c6

COPY . $SRC/haystack
WORKDIR $SRC/haystack
COPY .clusterfuzzlite/build.sh $SRC/
```

| Instruction | Value |
|---|---|
| `FROM` | `gcr.io/oss-fuzz-base/base-builder-python@sha256:f606cee856c34585c314af4fbc41940bce398f5244fbfc757116188828f473c6` (`.clusterfuzzlite/Dockerfile:9`) |
| `COPY` | `.` → `$SRC/haystack` (`.clusterfuzzlite/Dockerfile:11`) |
| `WORKDIR` | `$SRC/haystack` (`.clusterfuzzlite/Dockerfile:12`) |
| `COPY` | `.clusterfuzzlite/build.sh` → `$SRC/` (`.clusterfuzzlite/Dockerfile:13`) |

The base image is pinned by digest for supply-chain integrity and is bumped periodically as the OSS-Fuzz base-builder receives toolchain fixes; a fresh digest is resolved with `docker buildx imagetools inspect gcr.io/oss-fuzz-base/base-builder-python:latest --format '{{.Manifest.Digest}}'` (`.clusterfuzzlite/Dockerfile:5-8`).

## build.sh — compile fuzz targets and seed corpora
Verbatim excerpt (`.clusterfuzzlite/build.sh:1-12`):
```bash
#!/bin/bash -eu
# Builds the Atheris fuzz targets for ClusterFuzzLite / OSS-Fuzz.
# `compile_python_fuzzer` is provided by the base-builder-python image.

python3 -m pip install --upgrade pip
pip3 install . --uploaded-prior-to=P1D

for harness in "$SRC"/haystack/test/fuzz/fuzz_*.py; do
  name=$(basename "$harness" .py)
```

Verbatim excerpt (`.clusterfuzzlite/build.sh:14-25`):
```bash
  compile_python_fuzzer "$harness" --collect-submodules numpy

  # Ship a seed corpus if one exists for this harness. The runner unpacks
  # "<fuzzer>_seed_corpus.zip" next to the binary and seeds libFuzzer with it.
  corpus_dir="$SRC/haystack/test/fuzz/corpus/$name"
  if [ -d "$corpus_dir" ]; then
    zip -j "$OUT/${name}_seed_corpus.zip" "$corpus_dir"/*
  fi
done
```

| Parameter / variable | Meaning |
|---|---|
| `"$SRC"/haystack/test/fuzz/fuzz_*.py` | Glob selecting each harness to compile (`.clusterfuzzlite/build.sh:12`) |
| `name=$(basename "$harness" .py)` | Derives the fuzzer name from the harness filename (`.clusterfuzzlite/build.sh:13`) |
| `--collect-submodules numpy` | Bundles NumPy submodules to avoid frozen-binary `ModuleNotFoundError` on startup (`.clusterfuzzlite/build.sh:14-18`) |
| `corpus_dir="$SRC/haystack/test/fuzz/corpus/$name"` | Per-harness seed corpus location (`.clusterfuzzlite/build.sh:22`) |
| `"$OUT/${name}_seed_corpus.zip"` | Seed-corpus archive the runner unpacks next to the binary for libFuzzer (`.clusterfuzzlite/build.sh:24`) |

## project.yaml — ClusterFuzzLite project configuration
Verbatim excerpt (`.clusterfuzzlite/project.yaml:1-5`):
```yaml
# Project configuration for ClusterFuzzLite (and a starting point for OSS-Fuzz).
# https://google.github.io/clusterfuzzlite/
language: python
sanitizers:
  - address
```

| Key | Value |
|---|---|
| `language` | `python` (`.clusterfuzzlite/project.yaml:3`) |
| `sanitizers` | `[address]` (`.clusterfuzzlite/project.yaml:4-5`) |

**Covers:** `.clusterfuzzlite/Dockerfile`, `.clusterfuzzlite/build.sh`, `.clusterfuzzlite/project.yaml`
