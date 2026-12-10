> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# .release-artifacts
**In one sentence:** `.release-artifacts` is a staging directory where release workflows download PyPI-built wheels before Docker image builds so that ordinary nightly and local builds can reuse the same Dockerfiles without supplying release artifacts.
## Key points
- The component's whole job is to hold release-built wheels as inputs to Docker image builds (`.release-artifacts/README.md:1`).
- Release workflows download "the wheels built for PyPI into this directory" before building Docker images (`.release-artifacts/README.md:1`).
- Keeping the directory in the repository is deliberate, not incidental (`.release-artifacts/README.md:2`).
- Its purpose is Dockerfile reuse: ordinary nightly and local Docker builds use "the same Dockerfiles" (`.release-artifacts/README.md:3`).
- Without this directory, nightly and local builds would need to supply release artifacts themselves; with it, they do not (`.release-artifacts/README.md:3-4`).
- The component's only grounded source file is `.release-artifacts/README.md`, a 5-line file (`.release-artifacts/README.md:1`).
---
## README staging contract
> Release workflows download the wheels built for PyPI into this directory before
> building Docker images. Keeping the directory in the repository lets ordinary
> nightly and local Docker builds use the same Dockerfiles without supplying
> release artifacts.

| Behavior | Value |
|---|---|
| Staging input | wheels built for PyPI, downloaded by release workflows |
| Staging location | `.release-artifacts/` directory |
| Downstream consumer | Docker image builds / Dockerfiles |
| Beneficiaries | ordinary nightly and local Docker builds |
| Invariant | directory is kept in the repository so the same Dockerfiles work without callers supplying release artifacts |

**Covers:** `.release-artifacts/README.md`
