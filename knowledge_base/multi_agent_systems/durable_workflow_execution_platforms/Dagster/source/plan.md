# Plan — dagster-io/dagster (Codebase)

Source: https://github.com/dagster-io/dagster
Kind: repo → Type: Codebase

Codebase track: one wiki page per macro component, overview first, ordered by structural importance.

| Chunk slug | Planned wiki page | Covers |
|---|---|---|
| 01-overview | 01-overview.md | Repo purpose, asset-centric orchestration model, README, top-level layout, pinned commit |
| 12-python-modules | 02-python-modules.md | Core `python_modules/` — dagster runtime, definitions, execution, storage, GraphQL, integrations |
| 11-js-modules | 03-js-modules.md | `js_modules/` web UI frontend — asset graph, lineage, observability dashboards |
| 07-docs | 04-docs.md | `docs/` guides, tutorials, and repo documentation sources |
| 08-examples | 05-examples.md | `examples/` end-to-end pipelines, assets, and integration demos |
| 10-integration-tests | 06-integration-tests.md | `integration_tests/` cross-package and deployment test suites |
| 09-helm | 07-helm.md | `helm/` charts for deploying Dagster to Kubernetes |
| 02-buildkite | 08-buildkite.md | `.buildkite/` CI pipelines and build automation |
| 04-github | 09-github.md | `.github/` CI workflows, issue templates, repo automation |
| 13-scripts | 10-scripts.md | `scripts/` build, release, and developer maintenance scripts |
| 06-config | 11-config.md | `config/` shared lint, format, and tooling configuration |
| 03-claude | 12-claude.md | `.claude/` agent configuration and assistant rules |
| 14-ty | 13-ty.md | `ty/` type-checking setup and type-test fixtures |
| 05-tmp | 14-tmp.md | `.tmp/` scratch and ephemeral working files (reference only) |
| 15-top-level-files | 15-top-level-files.md | Root manifests, pytest/ruff config, Docker/justfile, license, changelog |
