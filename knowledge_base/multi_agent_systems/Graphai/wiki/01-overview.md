> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Overview
**In one sentence:** GraphAI is an asynchronous data flow execution engine for building agentic applications as declarative agent-workflow graphs in YAML or JSON.
## Key points
- GraphAI is an asynchronous data flow execution engine for building agentic applications by describing agent workflows as declarative data flow graphs in YAML or JSON (`README.md:18`).
- The repo points developers to a tutorial, a developer samples document, and an end-user samples repo for applications (`README.md:23-25`).
- The stated use case is Mulmocast, a CLI tool that generates podcast and video content from MulmoScript files by automating audio, image, and video creation (`README.md:30-31`).
- Mulmocast grounds GraphAI usage in a GraphAI agent directory, GraphData sources, three `tools/` scripts, and four `actions/` scripts (`README.md:32-42`).
- Distribution is via the `graphai` npm package, the `graphai` and `receptron` npm orgs, plus a web demo repo and the Grapys GUI tool repo (`README.md:46-47`, `README.md:51-52`, `README.md:56-57`, `README.md:61-62`, `README.md:66-67`).
- The repo is laid out as 11 macro components from `.github/` through `top-level-files/` (`01-overview.md:69-82`).
---
## Definition
The positioning statement, verbatim (`README.md:18`):

> GraphAI is an asynchronous data flow execution engine, which allows developers to build *agentic applications* by describing *agent workflows* as declarative data flow graphs in YAML or JSON.

## Application samples
Entry points listed verbatim (`README.md:23-25`):

- [Tutorial](https://graphai.info/guide/tutorial.html)
- [GraphAI samples for developers](./packages/samples/README.md)
- [GraphAI samples for end users](https://github.com/receptron/graphai_samples)

## Use case: Mulmocast
Stated use case, verbatim (`README.md:30-31`):

> - [Mulmocast](https://github.com/receptron/mulmocast-cli)
>   A CLI tool for generating podcast and video content from script files (MulmoScript). Automates the process of creating audio, images, and video from structured MulmoScript files.

GraphAI-specific touchpoints in Mulmocast (`README.md:32-42`):

| Path in Mulmocast | Items named in chunk |
|---|---|
| GraphAI agent | [GraphAI Agent in Mulmocast](https://github.com/receptron/mulmocast-cli/tree/main/src/agents) |
| GraphData | [GraphData in Mulmocast](https://github.com/receptron/mulmocast-cli/tree/main/src) |
| `./tools/` | `story_to_script.ts`, `create_mulmo_script_interactively.ts`, `create_mulmo_script_from_url.ts` |
| `./actions/` | `audio.ts`, `captions.ts`, `images.ts`, `translate.ts` |

## Distribution and ecosystem
Exact links named in the chunk:

| Label | Target | Source |
|---|---|---|
| GraphAI | https://www.npmjs.com/package/graphai | `README.md:46-47` |
| GraphAI Agents | https://www.npmjs.com/org/graphai | `README.md:51-52` |
| GraphAI Utilities | https://www.npmjs.com/org/receptron | `README.md:56-57` |
| GraphAI web demo | https://github.com/receptron/graphai-demo-web | `README.md:61-62` |
| Grapys - GraphAI GUI tool | https://github.com/receptron/grapys | `README.md:66-67` |

## Macro components
Repo layout as enumerated in the chunk (`01-overview.md:69-82`):

- `.github/`
- `.memo/`
- `agent_filters/`
- `agents/`
- `config/`
- `docs/`
- `llm_agents/`
- `packages/`
- `plans/`
- `src/`
- `top-level-files/`

No truncated files are noted in the chunk, so no file contents are omitted here by truncation.

**Covers:** `README.md`, `.github/`, `.memo/`, `agent_filters/`, `agents/`, `config/`, `docs/`, `llm_agents/`, `packages/`, `plans/`, `src/`, `top-level-files/`
