PDF: https://github.com/receptron/graphai (no local source.pdf; remote only)
# receptron/graphai
Source: https://github.com/receptron/graphai
Kind: repo
Fetched: 2026-10-08T09:47:55.085605+00:00
Tool: git-clone
Research-Target: ~/ai/knowledge/research_topics/multi_agent_systems/research/agentic_factories_survey_202610
Topic: multi_agent_systems

# receptron/graphai

Commit: c896016a6aa61ddbb09b84b7784420f62233f7ba

## README

<picture>
  <source media="(prefers-color-scheme: light)" srcset="./docs/images/readme_logo_light.png">
  <source media="(prefers-color-scheme: dark)" srcset="./docs/images/readme_logo_dark.png">
  <img alt="GraphAI" src="./docs/images/readme_logo_light.png" width="800">
</picture>

[![Release Notes](https://img.shields.io/github/release/receptron/graphai?style=flat-square)](https://github.com/receptron/graphai/releases)
[![GitHub star chart](https://img.shields.io/github/stars/receptron/graphai?style=flat-square)](https://star-history.com/#receptron/graphai)
![NPM Downloads](https://img.shields.io/npm/dw/graphai)
[![Open Issues](https://img.shields.io/github/issues-raw/receptron/graphai?style=flat-square)](https://github.com/receptron/graphai/issues)

GraphAI is an asynchronous data flow execution engine, which allows developers to build *agentic applications* by describing *agent workflows* as declarative data flow graphs in YAML or JSON.



## Application Samples
- [Tutorial](https://graphai.info/guide/tutorial.html)
- [GraphAI samples for developers](./packages/samples/README.md)
- [GraphAI samples for end users](https://github.com/receptron/graphai_samples)



## Use Case
- [Mulmocast](https://github.com/receptron/mulmocast-cli)  
  A CLI tool for generating podcast and video content from script files (MulmoScript). Automates the process of creating audio, images, and video from structured MulmoScript files.
  - [GraphAI Agent in Mulmocast](https://github.com/receptron/mulmocast-cli/tree/main/src/agents)
  - [GraphData in Mulmocast](https://github.com/receptron/mulmocast-cli/tree/main/src)
    - `./tools/`
      - `story_to_script.ts`
      - `create_mulmo_script_interactively.ts`
      - `create_mulmo_script_from_url.ts`
    - `./actions/`
      - `audio.ts`
      - `captions.ts`
      - `images.ts`
      - `translate.ts`



### GraphAI
https://www.npmjs.com/package/graphai



### GraphAI Agents
https://www.npmjs.com/org/graphai



### GraphAI Utilities
https://www.npmjs.com/org/receptron



### GraphAI web demo
https://github.com/receptron/graphai-demo-web



### Grapys - GraphAI GUI tool
https://github.com/receptron/grapys

## package.json

```
{
  "name": "graphai-wrapper",
  "version": "0.0.1",
  "description": "Monorepo for the graphai ",
  "scripts": {
    "test": "yarn workspaces run test",
    "build": "yarn workspaces run build",
    "eslint": "yarn workspaces run eslint",
    "format": "yarn workspaces run format",
    "format_top": "prettier --write src/*.ts",
    "doc": "yarn workspaces run doc",
    "monoRepoAgentDoc": "npx tsx src/monoRepoAgentDocs.ts",
    "markdown": "npx tsx src/markdown.ts",
    "sample": "npx ts-node docs/async/sample1.ts"
  },
  "private": true,
  "devDependencies": {
    "@eslint/js": "^10.0.1",
    "@types/node": "^26.6.2",
    "eslint": "^10.11.0",
    "eslint-config-prettier": "^10.1.8",
    "globals": "^17.12.0",
    "prettier": "^3.9.8",
    "ts-node": "^10.9.2",
    "tslib": "^2.8.1",
    "typescript": "~6.0.3",
    "typescript-eslint": "^8.70.1"
  },
  "workspaces": [
    "packages/*",
    "agents/*",
    "agent_filters/*",
    "llm_agents/*"
  ],
  "author": "",
  "license": "MIT",
  "dependencies": {
    "yaml": "^2.9.1"
  },
  "resolutions": {
    "minimatch": ">=9.0.7",
    "flatted": ">=3.4.3"
  }
}

```

## Top-level layout

- .github/ (dir, 2 files, ~89 lines)
- .gitignore (~10 lines)
- .memo/ (dir, 1 files, ~51 lines)
- .prettierrc (~3 lines)
- agent_filters/ (dir, 83 files, ~1764 lines)
- agents/ (dir, 271 files, ~22053 lines)
- APIDocument.md (~33 lines)
- Collaboration.md (~99 lines)
- config/ (dir, 2 files, ~143 lines)
- docs/ (dir, 203 files, ~24209 lines)
- llm_agents/ (dir, 188 files, ~11253 lines)
- package.json (~44 lines)
- packages/ (dir, 396 files, ~26604 lines)
- plans/ (dir, 4 files, ~304 lines)
- README.md (~73 lines)
- src/ (dir, 2 files, ~47 lines)
- yarn.lock (~2776 lines)

