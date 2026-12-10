# Plan — receptron/graphai (Codebase)

Source: https://github.com/receptron/graphai
Kind: repo → Type: Codebase

Codebase track: one wiki page per macro component, overview first, ordered by structural importance.

| Chunk slug | Planned wiki page | Covers |
|---|---|---|
| 01-overview | 01-overview.md | Repo purpose, async dataflow engine positioning, install, samples, package layout |
| 09-packages | 02-packages.md | `packages/` core runtime: graph execution engine, validators, utils, tests |
| 05-agents | 03-agents.md | `agents/` built-in agent library: data, service, LLM and media agents |
| 08-llm-agents | 04-llm-agents.md | `llm_agents/` LLM provider integrations: OpenAI, Anthropic, Gemini, Groq, etc. |
| 04-agent-filters | 05-agent-filters.md | `agent_filters/` stream, token and trace filters around agent execution |
| 07-docs | 06-docs.md | `docs/` guides, tutorials, agent catalog and usage references |
| 06-config | 07-config.md | `config/` shared build, lint and test configuration |
| 11-src | 08-src.md | `src/` monorepo tooling: agent-doc generation and markdown scripts |
| 10-plans | 09-plans.md | `plans/` roadmap and implementation planning notes |
| 12-top-level-files | 10-top-level-files.md | Root packaging, yarn workspaces, entry docs and API/collaboration notes |
| 02-github | 11-github.md | `.github/` CI workflows and repo automation |
| 03-memo | 12-memo.md | `.memo/` internal working notes |
