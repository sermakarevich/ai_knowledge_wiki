# Mastra — Wiki Plan (Codebase)

Source: https://github.com/mastra-ai/mastra
Type: Codebase
Research dir: ~/ai/knowledge/research_topics/multi_agent_systems/Mastra

Ordered by structural importance, overview first. Core runtime packages first, agent/workflow/memory layers next, SDKs/adapters/integrations after, deploy/observability/support then, repo meta and editor/CI config last.

| Chunk slug | Wiki page | Covers |
|---|---|---|
| 01-overview | 01-overview.md | Repo overview: what Mastra is, layout, and entry points |
| 15-packages-and-patches | 02-packages-and-patches.md | Core `packages/*` runtime (agents, core, memory, workflows) and patches |
| 07-agent-sdks-and-auth | 03-agent-sdks-and-auth.md | Agent SDKs and auth primitives |
| 20-workflows-and-workspaces | 04-workflows-and-workspaces.md | Workflow engine, graphs, and workspace structure |
| 18-stores-and-templates | 05-stores-and-templates.md | Storage/memory backends (stores) and project templates |
| 09-client-sdks-and-code-mode | 06-client-sdks-and-code-mode.md | Client SDKs and code-mode execution |
| 17-server-adapters-and-signals | 07-server-adapters-and-signals.md | Server adapters, runtime wiring, and signals |
| 13-explorations-and-integrations | 08-explorations-and-integrations.md | Third-party integrations and exploration spikes |
| 14-mastracode-and-observability | 09-mastracode-and-observability.md | MastraCode tooling plus observability/telemetry |
| 08-browser-and-channels | 10-browser-and-channels.md | Browser automation and messaging channels |
| 12-embedders-and-examples | 11-embedders-and-examples.md | Embedders/providers and runnable examples |
| 10-deployers-and-docs | 12-deployers-and-docs.md | Deploy targets/adapters and docs site |
| 16-pubsub-and-scripts | 13-pubsub-and-scripts.md | Pub/sub layer and repo scripts |
| 19-test-fixtures-and-voice | 14-test-fixtures-and-voice.md | Voice stack and shared test fixtures |
| 11-e2e-tests-and-ee | 15-e2e-tests-and-ee.md | End-to-end tests and EE-gated code |
| 21-top-level-files | 16-top-level-files.md | Root config, manifests, and top-level files |
| 02-agents-and-changeset | 17-agents-and-changeset.md | Repo agent instructions (`.agents`) and changesets |
| 03-claude-and-cursor | 18-claude-and-cursor.md | Claude/Cursor editor and assistant config |
| 04-dev-and-github | 19-dev-and-github.md | Devcontainer/dev setup and GitHub CI workflows |
| 05-husky-and-mastracode | 20-husky-and-mastracode.md | Git hooks (husky) and `.mastracode` config |
| 06-opencode-and-superset | 21-opencode-and-superset.md | OpenCode config and misc superset/dotfiles |
