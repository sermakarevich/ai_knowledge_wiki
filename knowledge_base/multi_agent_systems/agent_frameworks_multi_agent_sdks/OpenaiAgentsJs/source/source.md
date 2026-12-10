> PDF location (no source.pdf in run; repo source): https://github.com/openai/openai-agents-js
# openai/openai-agents-js
Source: https://github.com/openai/openai-agents-js
Kind: repo
Fetched: 2026-10-08T11:09:27.333996+00:00
Tool: git-clone
Research-Target: ~/ai/knowledge/research_topics/multi_agent_systems/research/agentic_factories_survey_202610
Topic: multi_agent_systems

# openai/openai-agents-js

Commit: 05241c7aa3d5629acc7407dd8ee1105637fe0369

## README

# OpenAI Agents SDK (JavaScript/TypeScript)

[![npm version](https://badge.fury.io/js/@openai%2Fagents.svg)](https://badge.fury.io/js/@openai%2Fagents) [![CI](https://github.com/openai/openai-agents-js/actions/workflows/test.yml/badge.svg)](https://github.com/openai/openai-agents-js/actions/workflows/test.yml)

The OpenAI Agents SDK is a lightweight yet powerful framework for building multi-agent workflows in JavaScript/TypeScript. It is provider-agnostic, supporting OpenAI APIs and more.

<img src="https://cdn.openai.com/API/docs/images/orchestration.png" alt="Image of the Agents Tracing UI" style="max-height: 803px;">



## Core concepts

1. [**Agents**](https://openai.github.io/openai-agents-js/guides/agents): LLMs configured with instructions, tools, guardrails, and handoffs
1. [**Sandbox Agents**](https://openai.github.io/openai-agents-js/guides/sandbox-agents): Agents paired with a filesystem workspace and sandbox environment for longer-running work
1. [**Realtime Agents**](https://openai.github.io/openai-agents-js/guides/voice-agents/quickstart/): Low-latency agents for spoken interactions, with tools, guardrails, handoffs, and conversation history
1. **[Agents as tools](https://openai.github.io/openai-agents-js/guides/tools/#4-agents-as-tools) / [Handoffs](https://openai.github.io/openai-agents-js/guides/handoffs/)**: Delegating to other agents for specific tasks
1. [**Tools**](https://openai.github.io/openai-agents-js/guides/tools/): Various Tools let agents take actions (functions, MCP, hosted tools)
1. [**Guardrails**](https://openai.github.io/openai-agents-js/guides/guardrails/): Configurable safety checks for input and output validation
1. [**Human in the loop**](https://openai.github.io/openai-agents-js/guides/human-in-the-loop/): Built-in mechanisms for involving humans across agent runs
1. [**Sessions**](https://openai.github.io/openai-agents-js/guides/sessions/): Automatic conversation history management across agent runs
1. [**Tracing**](https://openai.github.io/openai-agents-js/guides/tracing/): Built-in tracking of agent runs, allowing you to view, debug and optimize your workflows

Explore the [`examples/`](https://github.com/openai/openai-agents-js/tree/main/examples) directory to see the SDK in action.



### Supported environments

- Node.js 22 or later
- Deno
- Bun

#### Experimental support:

- Cloudflare Workers with `nodejs_compat` enabled

[Check out the documentation](https://openai.github.io/openai-agents-js/guides/troubleshooting/) for more detailed information.



### Installation

```bash
npm install @openai/agents zod
```



### Build a text agent

Use a regular [Agent](https://openai.github.io/openai-agents-js/guides/agents) for text-based workflows that do not need a sandbox workspace or Realtime session.

```js
import { Agent, run } from '@openai/agents';

const agent = new Agent({
  name: 'Assistant',
  instructions: 'You are a helpful assistant.',
});
const result = await run(
  agent,
  'Write a haiku about recursion in programming.',
);
console.log(result.finalOutput);
```



### Build a sandbox agent

Use a [Sandbox Agent](https://openai.github.io/openai-agents-js/guides/sandbox-agents) when the agent should work in a filesystem, run commands, or carry workspace state across longer tasks.

This example uses `UnixLocalSandboxClient`, which is supported on macOS and Linux. On Windows, use `DockerSandboxClient` or a hosted sandbox client instead; see [Sandbox clients](https://openai.github.io/openai-agents-js/guides/sandbox-agents/clients) for setup details.

```js
import { run } from '@openai/agents';
import { gitRepo, SandboxAgent } from '@openai/agents/sandbox';
import { UnixLocalSandboxClient } from '@openai/agents/sandbox/local';

const agent = new SandboxAgent({
  name: 'Workspace Assistant',
  model: 'gpt-5.5',
  instructions: 'Inspect the repo before changing files.',
  defaultManifest: {
    entries: { repo: gitRepo({ repo: 'openai/openai-agents-js' }) },
  },
});

const result = await run(
  agent,
  'Inspect the repo README and summarize what this project does.',
  { sandbox: { client: new UnixLocalSandboxClient() } },
);

console.log(result.finalOutput);
```



### Build a realtime agent

Use a [Realtime Agent](https://openai.github.io/openai-agents-js/guides/voice-agents/quickstart/) for low-latency, spoken interactions in the browser.

```js
import { RealtimeAgent, RealtimeSession } from '@openai/agents/realtime';

const agent = new RealtimeAgent({
  name: 'Assistant',
  instructions: 'You are a helpful assistant.',
});
// Automatically connects your microphone and audio output in the browser via WebRTC.
const session = new RealtimeSession(agent);
await session.connect({ apiKey: '<client-api-key>' });
```

Set `OPENAI_API_KEY` in your server environment for text and sandbox agents. For browser-based realtime agents, use your server to create a short-lived ephemeral client token and pass it to `session.connect(...)`.

Explore the [`examples/`](https://github.com/openai/openai-agents-js/tree/main/examples) directory to see the SDK in action.

## package.json

```
{
  "private": true,
  "name": "openai-agents-js",
  "version": "0.0.1",
  "scripts": {
    "clean": "node scripts/clean-package-dists.mjs && tsc-multi --clean",
    "prebuild": "pnpm -F @openai/* -r prebuild",
    "build": "pnpm clean && tsc-multi --maxWorkers 1",
    "build:ci": "pnpm run prebuild && pnpm clean && tsc-multi --maxWorkers 1 && pnpm run postbuild",
    "postbuild": "pnpm -r -F @openai/* bundle",
    "packages:dev": "tsc-multi --watch",
    "docs:dev": "pnpm -F docs dev",
    "docs:translate": "pnpm -F docs translate",
    "docs:build": "pnpm -F docs build",
    "docs:scripts:check": "pnpm exec tsc --pretty false --project docs/tsconfig.scripts.json",
    "test": "vitest run --mode full",
    "test:review": "vitest run --mode review",
    "test:repo-skills": "node scripts/run-repo-skill-tests.mjs",
    "test:coverage": "vitest run --mode full --coverage",
    "test:examples": "pnpm -r build-check",
    "test:integration": "vitest run --config=vitest.integration.config.ts",
    "test:integration:managed": "node scripts/run-integration-tests-managed.mjs",
    "test:integration:sdk-core": "vitest run --config=vitest.integration.config.ts integration-tests/node-sdk-behavior.test.ts -t \"core behavior profile\"",
    "test:integration:sdk-capabilities": "vitest run --config=vitest.integration.config.ts integration-tests/node-sdk-behavior.test.ts -t \"capability behavior profile\"",
    "test:integration:api-contract": "vitest run --config=vitest.integration.config.ts integration-tests/released-api-contract.test.ts",
    "test:rclone-pin": "vitest run --project workspace-test-config scripts/update-rclone-pin.test.mjs",
    "test:workflow-scripts": "vitest run --project workspace-test-config scripts/run-integration-tests-managed.test.mjs scripts/workflow-contracts.test.mjs",
    "api-contract:test": "vitest run --project workspace-test-config scripts/released-api-contract.test.mjs",
    "api-contract:source": "node scripts/released-api-contract.mjs source",
    "api-contract:dist": "node scripts/released-api-contract.mjs dist",
    "api-contract:package": "node scripts/released-api-contract.mjs package",
    "api-contract:promote": "node scripts/released-api-contract.mjs promote",
    "test:watch": "vitest --watch --mode watch",
    "dev": "pnpm --filter openai-agents-js run --parallel \"/^(packages|docs):dev$/\"",
    "format": "prettier --write \"packages/**/*.ts\" \"examples/**/*.ts\" \"integration-tests/**/*.ts\"",
    "format:changed": "node scripts/prettier-changed.mjs",
    "format:check:changed": "node scripts/prettier-changed.mjs --check",
    "update:rclone-pin": "node scripts/update-rclone-pin.mjs",
    "lint": "eslint",
    "lint:fix": "eslint --fix",
    "examples:basic": "pnpm -F basic start",
    "examples:agents-as-tools": "pnpm -F agent-patterns start:agents-as-tools",
    "examples:agents-as-tools-conditional": "pnpm -F agent-patterns start:agents-as-tools-conditional",
    "examples:agents-as-tools-structured": "pnpm -F agent-patterns start:agents-as-tools-structured",
    "examples:deterministic": "pnpm -F agent-patterns start:deterministic",
    "examples:parallelization": "pnpm -F agent-patterns start:parallelization",
    "examples:human-in-the-loop": "pnpm -F agent-patterns start:human-in-the-loop",
    "examples:input-guardrails": "pnpm -F agent-patterns start:input-guardrails",
    "examples:output-guardrails": "pnpm -F agent-patterns start:output-guardrails",
    "examples:streamed": "pnpm -F agent-patterns start:streamed",
    "examples:streamed:human-in-the-loop": "pnpm -F agent-patterns start:human-in-the-loop-stream",
    "examples:routing": "pnpm -F agent-patterns start:routing",
    "examples:customer-service": "pnpm -F customer-service start",
    "examples:standard-schema": "pnpm -F standard-schema start",
    "examples:realtime-demo": "pnpm -F realtime-demo dev",
    "examples:realtime-next": "pnpm -F realtime-next dev",
    "examples:research-bot": "pnpm -F research-bot start",
    "examples:financial-research-agent": "pnpm -F financial-research-agent start",
    "examples:tools-computer-use": "pnpm -F tools start:computer-use",
    "examples:tools-codex": "pnpm -F tools start:codex",
    "examples:tools-codex-same-thread": "pnpm -F tools start:codex-same-thread",
    "examples:tools-file-search": "pnpm -F tools start:file-search",
    "examples:tools-programmatic-tool-calling": "pnpm -F tools start:programmatic-tool-calling",
    "examples:tools-tool-search": "pnpm -F tools start:tool-search",
    "examples:tools-web-search": "pnpm -F tools start:web-search",
    "examples:tools-shell": "pnpm -F tools start:shell",
    "examples:tools-container-shell": "pnpm -F tools start:container-shell",
    "examples:tools-container-shell-inline": "pnpm -F tools start:container-shell-inline",
    "examples:tools-apply-patch": "pnpm -F tools start:apply-patch",
    "examples:sandbox-basic": "pnpm -F sandbox start:basic",
    "examples:sandbox-handoffs": "pnpm -F sandbox start:handoffs",
    "examples:sandbox-memory": "pnpm -F sandbox start:memory",
    "examples:sandbox-memory-multi-agent-multiturn": "pnpm -F sandbox start:memory-multi-agent-multiturn",
    "examples:sandbox-agent-capabilities": "pnpm -F sandbox start:sandbox-agent-capabilities",
    "examples:sandbox-agent-with-tools": "pnpm -F sandbox start:sandbox-agent-with-tools",
    "examples:sandbox-agents-as-tools": "pnpm -F sandbox start:sandbox-agents-as-tools",
    "examples:sandbox-coding-task": "pnpm -F sandbox start:coding-task",
    "examples:sandbox-resume": "pnpm -F sandbox start:resume",
    "examples:sandbox-unix-local-pty": "pnpm -F sandbox start:unix-local-pty",
    "examples:sandbox-unix-local-runner": "pnpm -F sandbox start:unix-local-runner",
    "examples:start-all": "node scripts/run-example-starts.mjs",
    "examples:workflow": "bash scripts/run-examples-workflow.sh",
    "examples:workflow:start": "bash scripts/run-examples-workflow.sh start",
    "examples:workflow:status": "bash scripts/run-examples-workflow.sh status",
    "examples:workflow:stop": "bash scripts/run-examples-workflow.sh stop",
    "examples:workflow:logs": "bash scripts/run-examples-workflow.sh logs",
    "examples:workflow:tail": "bash scripts/run-examples-workflow.sh tail",
    "examples:tool-filter": "node examples/mcp/tool-filter-example.ts",
    "changeset:validate-prompt": "node .agents/skills/changeset-validation/scripts/changeset-prompt.mjs",
    "changeset:validate-lite": "node scripts/changeset-validation-lite.mjs",
    "changeset:validate-result": "node .agents/skills/changeset-validation/scripts/changeset-validation-result.mjs",
    "changeset:assign-milestone": "node .agents/skills/changeset-validation/scripts/changeset-assign-milestone.mjs",
    "ci:publish": "changeset publish",
    "bump-version": "changeset version && pnpm -F @openai/* prebuild",
    "prepare": "husky",
    "clear:deps": "rm -rf node_modules && pnpm -r exec rm -rf node_modules",
    "local-npm:reset": "rm -rf .cache/verdaccio/storage",
    "local-npm:start": "verdaccio --config verdaccio-config.yml",
    "local-npm:publish": "pnpm -r publish --registry http://localhost:4873 --force --no-git-checks",
    "verify:types": "pnpm -r build-check",
    "verify:dist": "pnpm -r -F \"@openai/*\" dist:check",
    "verify:lint": "pnpm lint",
    "verify:test": "pnpm test",
    "verify:format": "pnpm format:check:changed"
  },
  "devDependencies": {
    "@changesets/cli": "^3.0.3",
    "@eslint/js": "^9.39.5",
    "@types/node": "22.19.13",
    "@vitest/coverage-v8": "^5.0.1",
    "eslint": "^9.39.4",
    "eslint-config-prettier": "^10.1.8",
    "execa": "^9.6.1",
    "husky": "^9.1.7",
    "playwright": "^1.63.0",
    "prettier": "^3.9.9",
    "tsc-multi": "^1.1.0",
    "tsx": "^4.23.15",
    "typescript": "^5.9.3",
    "typescript-eslint": "^8.70.1",
    "verdaccio": "^6.10.4",
    "vitest": "^5.0.1"
  },
  "packageManager": "pnpm@12.6.0+sha512.3ef68f951cb111ac204b4a5a16f0b2ddf0da56a96e0413e81d85

... (truncated, 80 more characters)
```

## Top-level layout

- .agents/ (dir, 81 files, ~14509 lines)
- .changeset/ (dir, 14 files, ~92 lines)
- .gitattributes (~2 lines)
- .github/ (dir, 17 files, ~1150 lines)
- .gitignore (~159 lines)
- .husky/ (dir, 1 files, ~38 lines)
- .prettierignore (~3 lines)
- .prettierrc (~13 lines)
- .vscode/ (dir, 2 files, ~16 lines)
- AGENTS.md (~248 lines)
- CLAUDE.md (~248 lines)
- CONTRIBUTING.md (~185 lines)
- docs/ (dir, 156 files, ~32057 lines)
- eslint.config.mjs (~56 lines)
- examples/ (dir, 547 files, ~35613 lines)
- helpers/ (dir, 12 files, ~1269 lines)
- integration-tests/ (dir, 105 files, ~11629 lines)
- LICENSE (~21 lines)
- package.json (~125 lines)
- packages/ (dir, 670 files, ~406806 lines)
- patches/ (dir, 1 files, ~76 lines)
- PLANS.md (~146 lines)
- pnpm-lock.yaml (~20598 lines)
- pnpm-workspace.yaml (~45 lines)
- README.md (~126 lines)
- scripts/ (dir, 20 files, ~9844 lines)
- SECURITY.md (~36 lines)
- tsc-multi.json (~13 lines)
- tsconfig.examples.json (~18 lines)
- tsconfig.json (~117 lines)
- tsconfig.test.json (~12 lines)
- verdaccio-config.yml (~22 lines)
- vitest.config.ts (~169 lines)
- vitest.integration.config.ts (~11 lines)

