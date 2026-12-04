# Plan — triggerdotdev/trigger.dev (Codebase)

Source: https://github.com/triggerdotdev/trigger.dev
Research dir: ~/ai/knowledge/research/TriggerDev

Codebase track: one wiki page per macro component, overview first, ordered by structural importance (core package and its consumers first, support scaffolding last).

| Chunk slug | Planned wiki page | Covers |
|---|---|---|
| 01-overview | 01-overview.md | Project definition, managed AI agents/workflows model, install, quickstart, and top-level layout |
| 17-packages | 02-packages.md | Public `packages/`: SDKs, CLI, and core runtime for defining durable tasks and triggers |
| 15-internal-packages | 03-internal-packages.md | Shared `internal-packages/`: internal libraries backing packages and apps |
| 10-apps | 04-apps.md | Deployed `apps/`: webapp, APIs, workers, dashboard, and observability consumers of core |
| 09-ai | 05-ai.md | `ai/` integrations: model adapters and agent task helpers |
| 13-docs | 06-docs.md | In-repo `docs/` collection backing the published documentation site |
| 14-hosting | 07-hosting.md | `hosting/` topology: self-hosting, deployment environments, and operational configuration |
| 12-docker | 08-docker.md | `docker/` definitions: containers for apps/workers and local development |
| 11-base-images | 09-base-images.md | `base-images/`: runtime base images for browsers, Python, FFmpeg, and system packages |
| 20-scripts | 10-scripts.md | Maintenance, build, and release scripts for the repository |
| 21-tests | 11-tests.md | Test suite layout, coverage areas, and runtime matrices |
| 18-patches | 12-patches.md | Dependency patches and vendored fixes |
| 16-oxlint-plugins | 13-oxlint-plugins.md | Custom oxlint plugins and code-quality tooling |
| 19-rules | 14-rules.md | Repo rules and coding/agent conventions |
| 07-server-changes | 15-server-changes.md | Server change tracking and migration notes |
| 06-github | 16-github-automation.md | CI workflows, issue scaffolding, and repository automation |
| 02-changeset | 17-changeset.md | Changesets workflow: versioning and release notes |
| 03-claude | 18-claude.md | Claude agent configuration and assistant instructions |
| 05-cursor | 19-cursor.md | Cursor editor configuration and assistant rules |
| 08-zed | 20-zed.md | Zed editor configuration |
| 04-configs | 21-configs.md | Shared monorepo configs: TypeScript, lint, and build presets |
| 22-top-level-files | 22-top-level-files.md | Root metadata: README, package manifests, license, and contribution guides |
