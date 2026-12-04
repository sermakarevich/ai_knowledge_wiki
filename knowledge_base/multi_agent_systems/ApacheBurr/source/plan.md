# Plan — apache/burr (Codebase)

Source: https://github.com/apache/burr
Research dir: ~/ai/knowledge/research/ApacheBurr

Codebase track: one wiki page per macro component, overview first, ordered by structural importance (core package and its consumers first, support scaffolding last).

| Chunk slug | Planned wiki page | Covers |
|---|---|---|
| 01-overview | 01-overview.md | Project definition, state-machine agent model, install, quickstart, and top-level layout |
| 03-burr | 02-burr-core.md | Core `burr/` package: actions, state, application builder, persisters, and integrations |
| 08-telemetry | 03-telemetry.md | Tracking UI and server: execution telemetry, monitoring, tracing, and debug views |
| 06-examples | 04-examples.md | End-to-end usage patterns: chatbots, RAG, simulations, and multi-agent examples |
| 05-docs | 05-docs.md | In-repo documentation collection backing the published docs site |
| 10-website | 06-website.md | Published website sources, guides, and release content |
| 09-tests | 07-tests.md | Test suite layout, coverage areas, and core/telemetry/integration matrices |
| 07-scripts | 08-scripts.md | Maintenance, build, and release scripts for the repository |
| 02-github | 09-github-automation.md | CI workflows, issue scaffolding, and repository automation |
| 04-burr-redirect | 10-burr-redirect.md | PyPI redirect package: legacy `burr` name shim and packaging |
| 11-top-level-files | 11-top-level-files.md | Root metadata: README, pyproject, license, setup config, and contribution guides |
