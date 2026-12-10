# Plan — openai/openai-agents-js (Codebase)

Source: https://github.com/openai/openai-agents-js
Research dir: ~/ai/knowledge/research/OpenaiAgentsJs
Type: Codebase

Overview first, ordered by structural importance (core SDK → docs/examples → tests → helpers/tooling → repo meta).

| Chunk slug | Wiki page | Covers |
|---|---|---|
| 01-overview | 01-overview.md | Repo overview: SDK purpose, README quickstarts, package layout |
| 10-packages | 02-packages.md | Core SDK packages: agents, tools, handoffs, guardrails, sessions, tracing, realtime/sandbox |
| 06-docs | 03-docs.md | Documentation site: guides for agents, tools, handoffs, sessions, tracing, sandbox/realtime |
| 07-examples | 04-examples.md | Example apps: agent patterns, customer-service, research-bot, tools, sandbox, realtime demos |
| 09-integration-tests | 05-integration-tests.md | Integration tests: node SDK behavior, capability profiles, API contracts |
| 08-helpers | 06-helpers.md | Helper utilities shared across packages and examples |
| 12-scripts | 07-scripts.md | Build/CI scripts: versioning, releases, example runners, workflow contracts |
| 04-github | 08-github-workflows.md | CI/CD and repo automation: test workflows, lint, release automation |
| 02-agents | 09-agents-config.md | Agentic configs and skills: changesets, repo skills, contributor automation |
| 13-top-level-files | 10-top-level-files.md | Top-level files: package.json scripts, tsconfig, eslint, vitest, AGENTS/CONTRIBUTING |
| 03-changeset | 11-changeset.md | Changeset versioning: pending releases and changelog workflow |
| 11-patches | 12-patches.md | Dependency patches applied on top of upstream packages |
| 05-husky | 13-husky.md | Git hooks: pre-commit/commit-msg automation |
