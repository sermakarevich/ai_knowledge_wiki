# Plan — julep-ai/julep (Codebase)

Source: https://github.com/julep-ai/julep
Research dir: ~/ai/knowledge/research/Julep

Codebase track: one wiki page per macro component, overview first, ordered by structural importance (core package and its consumers first, support scaffolding last).

| Chunk slug | Planned wiki page | Covers |
|---|---|---|
| 01-overview | 01-overview.md | Project definition, durable composable `@flow` model, install, quickstart, and extras matrix |
| 07-julep | 02-julep-core.md | Core `julep/` package: flow DSL, compile/freeze, durable execution backends, and control plane |
| 05-examples | 03-examples.md | End-to-end `@flow` usage patterns and MCP snapshot-backed example agents |
| 04-docs-site | 04-docs-site.md | Published documentation site: CLI guide, control-plane guide, and deployment references |
| 03-docs | 05-docs.md | In-repo docs collection backing the documentation site content |
| 10-tests | 06-tests.md | Test suite layout, coverage areas, and no-Temporal versus full runtime matrices |
| 06-infra | 07-infra.md | Deployment infrastructure, environments, and operational configuration |
| 02-github | 08-github-automation.md | CI workflows, issue scaffolding, and repository automation |
| 11-tooling | 09-tooling.md | Developer tooling, lint/typecheck/test helpers, and repo utilities |
| 08-scripts | 10-scripts.md | Maintenance and release scripts for the repository |
| 09-spikes | 11-spikes.md | Experimental spikes and design explorations |
| 12-top-level-files | 12-top-level-files.md | Root metadata: README, pyproject, changelog, license, and contribution guides |
