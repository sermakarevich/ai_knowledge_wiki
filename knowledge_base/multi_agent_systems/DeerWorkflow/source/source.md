PDF: https://github.com/deerwork-ai/deer-workflow (no local source.pdf; remote only)
# deerwork-ai/deer-workflow
Source: https://github.com/deerwork-ai/deer-workflow
Kind: repo
Fetched: 2026-10-08T09:42:27.794407+00:00
Tool: git-clone
Research-Target: ~/ai/knowledge/research_topics/multi_agent_systems/research/agentic_factories_survey_202610
Topic: multi_agent_systems

# deerwork-ai/deer-workflow

Commit: b20823012eeec15d41f4969f09964401e00f56e0

## README

English | [简体中文](./README.zh-CN.md)



# deer-workflow

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](./LICENSE)
[![npm](https://img.shields.io/npm/v/@deerwork-ai/deer-workflow)](https://www.npmjs.com/package/@deerwork-ai/deer-workflow)
[![Bun](https://img.shields.io/badge/runtime-Bun-f9f1e1?logo=bun&logoColor=000000)](https://bun.sh)
[![TypeScript](https://img.shields.io/badge/language-TypeScript-3178c6?logo=typescript&logoColor=ffffff)](https://www.typescriptlang.org)
[![Codex CLI](https://img.shields.io/badge/default_agent-Codex_CLI-000000?logo=openai&logoColor=ffffff)](https://github.com/openai/codex)
[![DeerFlow Stars](https://img.shields.io/github/stars/bytedance/deer-flow?label=DeerFlow%20Stars&logo=github)](https://github.com/bytedance/deer-flow)
[![GitHub Stars](https://img.shields.io/github/stars/deerwork-ai/deer-workflow?style=flat&logo=github)](https://github.com/deerwork-ai/deer-workflow)

An open-source Dynamic Workflow runtime for building observable, reusable Agent
graphs.

`deer-workflow` is a pilot project for [**DeerFlow 3.0**](https://github.com/bytedance/deer-flow), also known as **DeerWork**.



## Index

- [Why Deer Workflow](#why-deer-workflow)
- [How to use](#how-to-use)
  - [Quick Start](#quick-start)
  - [Examples](#examples)
  - [Documentation](#documentation)
- [How to develop](#how-to-develop)
  - [Set up](#set-up)
  - [Validate changes](#validate-changes)
  - [Contribute](#contribute)
  - [License](#license)



# Why Deer Workflow

Deer Workflow is a code-first implementation of **[Graph Engineering](https://www.aibuilderclub.com/blog/graph-engineering-guide-2026)**: TypeScript defines the valid execution paths, while Coding Agents perform the semantic work inside each node.

- **Code is the plan.** Control flow, phases, inputs, and failure handling live
  in reviewable TypeScript rather than an opaque Agent conversation.
- **Agents are replaceable.** Codex is the default runtime; Claude Code and Pi
  are built in; and the public Agent interface remains vendor-neutral.
- **Execution is observable.** Interactive runs provide a phase-aware TUI;
  automation can consume a stable JSONL event stream.



## Quick Start

Install [Bun](https://bun.sh) and sign in to
[Codex CLI](https://github.com/openai/codex), then install the released CLI:

```bash
bun install --global @deerwork-ai/deer-workflow
```

Describe the orchestration you want. Deer Workflow asks Codex to apply the
[bundled `workflow-creator` Skill](./skills/workflow-creator/) and writes a
runnable TypeScript module:

```bash
deer-workflow create \
  "Create a Workflow that accepts a topics string array, researches each topic in parallel, and synthesizes a report" \
  > workflow.ts
```

Use `--agent claude` or `--agent pi` to generate with another installed
Harness. Codex remains the default.

Run the generated Workflow with its example input:

```bash
deer-workflow run ./workflow.ts \
  --input '{"topics":["Agent Skills","Dynamic Workflows"]}'
```

Interactive terminals show phases and Markdown logs in a live TUI. For
servers, CI, and process pipelines, add `--print` or `-p` to stream one JSON
event per stdout line.

Want to understand or edit the generated module? Continue with the
[Getting Started guide](./docs/index.md).



## Examples

- [Deep Research](./examples/deep-research/README.md) discovers research
  angles, investigates them in parallel, verifies claims, and produces an
  interactive HTML report.
- [Blog Writer](./examples/blog-writer/README.md) plans an article, drafts its
  sections through a pipeline, reviews them, and returns structured output.

These examples live in the repository. Clone or download it before running
their documented commands.



## Documentation

- [Getting Started](./docs/index.md) — learn the execution model and build a
  Workflow step by step.
- [API Reference](./docs/api.md) — inspect exact functions, types, events, and
  runtime behavior.
- [Workflow Creator Skill](./skills/workflow-creator/SKILL.md) — see the
  instructions used to generate Workflow modules.
- [简体中文文档](./README.zh-CN.md)



## Set up

Clone the repository and install local dependencies and Git hooks:

```bash
git clone https://github.com/deerwork-ai/deer-workflow.git
cd deer-workflow
bun install
```

Run the CLI directly from source:

```bash
bun run dev -- --help
```



## Validate changes

Run the complete quality gate before submitting changes:

```bash
bun run check
```



## Contribute

Codex CLI is the default Agent runtime, not an architectural dependency.
`ClaudeAgent` and `PiAgent` ship as built-in Harnesses; integrations for other
Coding Agents are welcome.

See the [Getting Started guide](./docs/index.md#develop-the-repository) for the
full command reference.

## package.json

```
{
  "name": "@deerwork-ai/deer-workflow",
  "version": "0.2.0",
  "description": "An open-source Dynamic Workflow runtime for AI agents.",
  "type": "module",
  "bin": {
    "deer-workflow": "./src/cli.ts"
  },
  "exports": {
    ".": "./src/index.ts",
    "./agents": "./src/agents/index.ts",
    "./events": "./src/events/index.ts",
    "./flow": "./src/flow/index.ts",
    "./logging": "./src/logging/index.ts",
    "./runner": "./src/runner/index.ts"
  },
  "files": [
    "src",
    "skills/workflow-creator"
  ],
  "scripts": {
    "dev": "bun run src/cli.ts",
    "lint": "eslint . --max-warnings=0",
    "lint:fix": "eslint . --fix --max-warnings=0",
    "format": "prettier . --write",
    "format:check": "prettier . --check",
    "lint:staged": "lint-staged",
    "test": "bun test",
    "typecheck": "bunx tsc --noEmit",
    "check": "bun run typecheck && bun run lint && bun run format:check && bun test",
    "prepare": "husky"
  },
  "repository": {
    "type": "git",
    "url": "git+https://github.com/deerwork-ai/deer-workflow.git"
  },
  "publishConfig": {
    "access": "public"
  },
  "keywords": [
    "agent",
    "codex",
    "dynamic-workflow",
    "pi",
    "workflow"
  ],
  "license": "MIT",
  "devDependencies": {
    "@eslint/js": "^10.0.1",
    "@types/bun": "latest",
    "eslint": "^10.8.0",
    "eslint-config-prettier": "^10.1.8",
    "globals": "^17.7.0",
    "husky": "^9.1.7",
    "lint-staged": "^17.2.0",
    "prettier": "^3.9.6",
    "typescript": "^5.9.3",
    "typescript-eslint": "^8.65.0"
  }
}

```

## Top-level layout

- .github/ (dir, 1 files, ~39 lines)
- .gitignore (~6 lines)
- .husky/ (dir, 1 files, ~2 lines)
- .prettierignore (~4 lines)
- .prettierrc.json (~7 lines)
- AGENTS.md (~323 lines)
- bun.lock (~222 lines)
- CHANGELOG.md (~36 lines)
- CLAUDE.md (~1 lines)
- docs/ (dir, 4 files, ~2128 lines)
- eslint.config.js (~29 lines)
- examples/ (dir, 10 files, ~5355 lines)
- LICENSE (~21 lines)
- lint-staged.config.js (~5 lines)
- package.json (~60 lines)
- README.md (~138 lines)
- README.zh-CN.md (~132 lines)
- skills/ (dir, 5 files, ~1005 lines)
- src/ (dir, 42 files, ~4896 lines)
- tests/ (dir, 15 files, ~2465 lines)
- tsconfig.json (~22 lines)

