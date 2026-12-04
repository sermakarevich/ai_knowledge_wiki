# mastra-ai/mastra
Source: https://github.com/mastra-ai/mastra
Kind: repo
Fetched: 2026-10-10T05:34:42.938240+00:00
Tool: git-clone
PDF: https://github.com/mastra-ai/mastra (no local source.pdf; kind repo, use Source URL)
Research-Target: ~/ai/knowledge/research_topics/multi_agent_systems/research/2026-10-10
Topic: multi_agent_systems

# mastra-ai/mastra

Commit: d0db35e00be93f1339525188c102f73dea5867d8

## README

# Mastra

[![npm version](https://badge.fury.io/js/@mastra%2Fcore.svg)](https://www.npmjs.com/package/@mastra/core)
[![CodeQl](https://github.com/mastra-ai/mastra/actions/workflows/github-code-scanning/codeql/badge.svg)](https://github.com/mastra-ai/mastra/actions/workflows/github-code-scanning/codeql)
[![GitHub Repo stars](https://img.shields.io/github/stars/mastra-ai/mastra)](https://github.com/mastra-ai/mastra/stargazers)
[![Discord](https://img.shields.io/discord/1309558646228779139?logo=discord&label=Discord&labelColor=white&color=7289DA)](https://discord.gg/mastra-ai)
[![Twitter Follow](https://img.shields.io/twitter/follow/mastra?style=social)](https://x.com/mastra)
[![NPM Downloads](https://img.shields.io/npm/dm/%40mastra%252Fcore)](https://www.npmjs.com/package/@mastra/core)
[![Static Badge](https://img.shields.io/badge/Y%20Combinator-W25-orange)](https://www.ycombinator.com/companies?batch=W25)

Mastra is a framework for building AI-powered applications and agents with a modern TypeScript stack.

It includes everything you need to go from early prototypes to production-ready applications. Mastra integrates with frontend and backend frameworks like React, Next.js, and Node, or you can deploy it anywhere as a standalone server. It's the easiest way to build, tune, and scale reliable AI products.



## Why Mastra?

Purpose-built for TypeScript and designed around established AI patterns, Mastra gives you everything you need to build great AI applications out-of-the-box.

Some highlights include:

- [**Model routing**](https://mastra.ai/models): Connect to 40+ providers through one standard interface. Use models from OpenAI, Anthropic, Gemini, and more.

- [**Agents**](https://mastra.ai/docs/agents/overview): Build autonomous agents that use LLMs and tools to solve open-ended tasks. Agents reason about goals, decide which tools to use, and iterate internally until the model emits a final answer or an optional stopping condition is met.

- [**Workflows**](https://mastra.ai/docs/workflows/overview): When you need explicit control over execution, use Mastra's graph-based workflow engine to orchestrate complex multi-step processes. Mastra workflows use an intuitive syntax for control flow (`.then()`, `.branch()`, `.parallel()`).

- [**Human-in-the-loop**](https://mastra.ai/docs/workflows/suspend-and-resume): Suspend an agent or workflow and await user input or approval before resuming. Mastra uses [storage](https://mastra.ai/docs/server-db/storage) to remember execution state, so you can pause indefinitely and resume where you left off.

- **Context management**: Give your agents the right context at the right time. Provide [conversation history](https://mastra.ai/docs/memory/conversation-history), [retrieve](https://mastra.ai/docs/rag/overview) data from your sources (APIs, databases, files), and add human-like memory with [Observational Memory](https://mastra.ai/docs/memory/observational-memory) so your agents behave coherently.

- **Integrations**: Bundle agents and workflows into existing React, Next.js, or Node.js apps, or ship them as standalone endpoints. When building UIs, integrate with agentic libraries like Vercel's AI SDK UI and CopilotKit to bring your AI assistant to life on the web.

- [**MCP servers**](https://mastra.ai/docs/tools-mcp/mcp-overview): Author Model Context Protocol servers, exposing agents, tools, and other structured resources via the MCP interface. These can then be accessed by any system or agent that supports the protocol.

- **Production essentials**: Shipping reliable agents takes ongoing insight, evaluation, and iteration. With built-in [evals](https://mastra.ai/docs/evals/overview) and [observability](https://mastra.ai/docs/observability/overview), Mastra gives you the tools to observe, measure, and refine continuously.



## Get started

The **recommended** way to get started with Mastra is by running the command below:

```shell
npm create mastra@latest
```

Follow the [Installation guide](https://mastra.ai/docs) for step-by-step setup with the CLI or a manual install.

If you're new to AI agents, check out our [templates](https://mastra.ai/docs/getting-started/templates), [course](https://mastra.ai/course), and [YouTube videos](https://youtube.com/@mastra-ai) to start building with Mastra today.

<details>

<summary><strong>Alternative:</strong> Use this pre-built prompt to get started</summary>

```md
Create a new Mastra project. Mastra is a framework for AI applications and agents on a modern TypeScript stack. Before running the command, ask these questions one at a time and wait for each answer unless it was already provided:

1. Project name? (default: "my-mastra-app")
2. Provider? (required; options: "openai", "anthropic", "google", "xai")

If the provider isn't supported, ask again and list the supported values.

Run: `npm create mastra@latest <project-name> -- --llm <provider>`

The command creates a default Mastra project, installs Mastra skills for detected coding assistants, and initializes Git when appropriate.

After creation, enter the project directory and start the dev server: `npx bgproc start -n <project-name> -w -- npm run dev`

Open Mastra Studio at `http://localhost:4111`. Studio is the interface for building, testing, and managing agents, workflows, and tools.

Also mention that the Mastra model router provides access to thousands of models: https://mastra.ai/models
```

</details>



## Documentation

Visit our [official documentation](https://mastra.ai/docs).



## Build with AI

Learn how to make your agent a Mastra expert by following the [Build with AI guide](https://mastra.ai/reference/build-with-ai).



## Support

We have an [open community Discord](https://discord.gg/mastra-ai). Come and say hello and let us know if you have any questions or need any help getting things running.

It's also super helpful if you leave the project a star here, at the [top of the page](https://github.com/mastra-ai/mastra)



## Licensing

This repository uses a dual-license model:

- **Apache License 2.0**: The core framework and the vast majority of this codebase is open source under Apache-2.0.
- **Mastra Enterprise License**: Code in any directory named `ee/` (e.g., `packages/core/src/auth/ee/`) is source-available under the Mastra Enterprise License. These features require a valid enterprise license for production use but can be freely used for development and testing.

See [LICENSE.md](./LICENSE.md) for the full license mapping and [ee/LICENSE](./ee/LICENSE) for the enterprise license terms.



## Security

We are committed to maintaining the security of this repo and of Mastra as a whole. If you discover a security finding we ask you to please responsibly disclose this to us at [security@mastra.ai](mailto:security@mastra.ai) and we will get back to you.

## package.json

```
{
  "name": "mastra-turbo",
  "version": "0.1.11",
  "type": "module",
  "devDependencies": {
    "@changesets/cli": "^2.31.1",
    "@clack/core": "^1.1.0",
    "@clack/prompts": "^1.8.1",
    "@types/node": "22.20.1",
    "@types/semver": "^7.7.1",
    "@vitest/coverage-v8": "catalog:",
    "@vitest/ui": "catalog:",
    "changesets-changelog-github-local": "^1.0.1",
    "dotenv": "17.4.2",
    "eslint": "^10.7.0",
    "husky": "^9.1.7",
    "lint-staged": "^16.4.0",
    "madge": "^8.0.0",
    "npm-run-all2": "^9.0.2",
    "oxfmt": "catalog:",
    "oxlint": "^1.75.0",
    "path-to-regexp": "^8.4.2",
    "prettier": "3.9.5",
    "prettier-plugin-tailwindcss": "^0.7.2",
    "semver": "^7.7.4",
    "tinyexec": "^1.2.4",
    "tsc-files": "^1.1.4",
    "tsx": "catalog:",
    "turbo": "^2.10.5",
    "typescript": "catalog:",
    "typescript-classic": "npm:typescript@^6.0.3",
    "vite": "^7.3.1",
    "vitest": "catalog:",
    "zod": "catalog:"
  },
  "private": true,
  "scripts": {
    "changeset": "pnpm --filter @internal/changeset-cli start",
    "changeset-cli": "changeset",
    "check:core-imports": "tsx scripts/check-core-imports.ts",
    "ci:publish": "pnpm publish -r",
    "build": "pnpm turbo build --filter \"!./examples/*\" --filter \"!./examples/**/*\"",
    "build:server-adapters": "pnpm turbo build --filter \"./server-adapters/*\"",
    "build:integrations": "pnpm turbo build --filter \"./integrations/*\"",
    "build:packages": "pnpm turbo build --filter \"./packages/*\"",
    "build:combined-stores": "pnpm turbo build --filter \"./stores/*\"",
    "build:deployers": "pnpm turbo build --filter \"./deployers/*\"",
    "build:speech": "pnpm turbo build --filter \"./voice/*\"",
    "build:cli": "pnpm turbo build --filter ./packages/cli",
    "build:deployer": "pnpm turbo build --filter ./packages/deployer",
    "build:server": "pnpm turbo build --filter ./packages/server",
    "build:core": "pnpm turbo build --filter ./packages/core",
    "build:mcp": "pnpm turbo build --filter ./packages/mcp",
    "build:playground-ui": "pnpm turbo build --filter ./packages/playground-ui/",
    "build:rag": "pnpm turbo build --filter ./packages/rag",
    "build:memory": "pnpm turbo build --filter ./packages/memory",
    "build:docs-mcp": "pnpm turbo build --filter ./packages/mcp-docs-server",
    "build:evals": "pnpm turbo build --filter ./packages/evals",
    "build:mastracode": "pnpm turbo build --filter ./mastracode/tui",
    "build:clients": "pnpm turbo build --filter \"./client-sdks/*\"",
    "build:schema-compat": "pnpm turbo build --filter ./packages/schema-compat",
    "build:auth": "pnpm turbo build --filter \"./auth/*\" --filter \"./packages/auth\" --filter \"./server-adapters/*\"",
    "build:observability": "pnpm turbo build --filter \"./observability/*\"",
    "build:workspaces": "pnpm turbo build --filter \"./workspaces/*\"",
    "dev:playground": "pnpm turbo run dev --filter ./packages/playground-ui --filter ./packages/playground --filter ./client-sdks/react",
    "dev:playground:full": "pnpm install && pnpm setup && pnpm --dir examples/agent install && pnpm --dir examples/agent dev:ui",
    "factory:build": "pnpm --dir mastracode/web run prebuild",
    "factory:dev": "tsx mastracode/web/src/factory-dev/cli.ts",
    "generate:integration": "tsx ./integration-generator/index.ts",
    "test": "vitest run",
    "test:watch": "vitest watch",
    "test:watch:combined-stores": "pnpm --filter \"./stores/*\" test:watch",
    "test:auth": "pnpm --filter \"./auth/*\" test && pnpm test:server-adapters",
    "test:cli": "pnpm --filter ./packages/cli test && pnpm --filter ./packages/create-mastra test",
    "test:deployer": "pnpm --filter ./packages/deployer test",
    "test:server": "pnpm --filter ./packages/server test",
    "test:server-adapters": "pnpm --filter ./server-adapters/hono test && pnpm --filter ./server-adapters/express test && pnpm --filter ./server-adapters/nestjs test",
    "test:core": "pnpm --filter ./packages/core test",
    "test:mcp": "pnpm --filter ./packages/mcp test",
    "test:rag": "pnpm --filter ./packages/rag test",
    "test:clients": "pnpm --filter \"./client-sdks/*\" test",
    "test:combined-stores": "pnpm --filter \"./stores/*\" test",
    "test:memory": "pnpm --filter ./packages/memory test",
    "test:tool-builder": "pnpm test packages/core/src/tools/tool-builder/**",
    "test:schema-compat": "pnpm --filter ./packages/schema-compat test",
    "test:docs-mcp": "pnpm --filter ./packages/mcp-docs-server test",
    "test:editor": "pnpm --filter ./packages/editor test",
    "test:evals": "pnpm --filter ./packages/evals test",
    "test:durable": "pnpm test:durable:core && pnpm test:durable:inngest",
    "test:durable:core": "pnpm --filter @mastra/core test src/agent/durable/",
    "test:durable:inngest": "pnpm --filter @mastra/inngest test:suite",
    "test:durable:inngest:unit": "pnpm --filter @mastra/inngest test:unit",
    "test:mastracode": "pnpm --filter ./mastracode/sdk --filter ./mastracode/tui test",
    "test:agent-builder": "pnpm --filter ./packages/agent-builder test",
    "test:agent-builder:integration": "pnpm --filter @mastra/agent-builder-integration-tests test",
    "test:observability": "node scripts/test-observability.cjs",
    "test:e2e:client-js": "pnpm --filter \"client-js-e2e-tests-*\" test",
    "affected-tests": "node scripts/affected-tests.mjs",
    "lint-staged": "lint-staged",
    "lint": "pnpm turbo --filter \"!./examples/**/*\" --filter \"!./docs/**/*\" --filter \"!./explorations/**/*\" --filter \"!@internal/playground\" lint lint:format",
    "lint:eslint": "pnpm turbo --filter \"!./examples/**/*\" --filter \"!./docs/**/*\" --filter \"!./explorations/**/*\" --filter \"!@internal/playground\" lint",
    "lint:format": "oxfmt --check . '!docs/**/*' '!examples/**/*' '!explorations/**/*' '!observability/_examples/**/*'",
    "preinstall": "npx only-allow pnpm",
    "prepare": "husky",
    "list-changed-files": "(git diff --name-only --diff-filter=ACMR $(git symbolic-ref refs/remotes/origin/HEAD 2>/dev/null | sed 's@^refs/remotes/origin/@@' || echo 'main')...HEAD && git diff --name-only --diff-filter=ACMR && git diff --cached --name-only --diff-filter=ACMR) | sort -u",
    "typecheck": "pnpm --filter \"!./explorations/**/*\" -r typecheck",
    "format": "pnpm format:eslint && pnpm format:oxfmt",
    "format:eslint": "pnpm turbo --filter \"!./examples/**/*\" --filter \"!./docs/**/*\" --filter \"!@internal/playground\" lint:fix",
    "dev:services:up": "docker compose -f .dev/docker-compose.yaml up -d",
    "dev:services:down": "docker compose -f .dev/docker-compose.yaml down",
    "setup": "pnpm install && pnpm run build",
    "cleanup": "find . -type d \\( -name 'node_modules' -o -name 'dist' -o -name '.turbo' -o -name '.mastra' \\) -prune -exec rm -rf {} +",
    "oxfmt:format": "oxfmt . '!docs/**/*' '!examples/**/*' '!explorations/**/*' '!observability/_examples/**/*'",
    "oxfmt:format:check": "oxfmt --check . '!docs/**/*' '!examples/**/*' '!explorations/**/*' '!observability/_examples/**/*'",
    "list-oxfmt-files": "pnpm --silent list-changed-files | grep -E '\\.(js|jsx|cjs|mjs|ts|tsx|md|mdx|json|jsonc|json5|graphql|gql|css|scss|less|yml|yaml|toml)$' | grep -vE '^(docs/|examples/|explorations/|observability/_examples/)' | while IFS= read -r file; do [ ! -f \"$file\" ] || [ -L \"$file\" ] || printf '%s\\n' \"$file\"; done || true",
    "oxfmt:changed": "files=$(pnpm --silent list-oxfmt-files); [ -z \"$files\" ] || printf '%s\\n' \"$files\" | xargs oxfmt --no-error-on-unmatched-pattern",
    "format:oxfmt": "pnpm oxfmt:format"
  },
  "engines": {
    "node": "^22.19.0 || >=24.11.0",
    "pnpm": ">=11.0.0"
  },
  "license": "Apache-2.0",
  "packageManager": "pnpm@11.21.0+sha512.521705bce689924eac72f5a3587122f362689ef6571e55ba80076fd637c11132ecffada26fad4ea79c485bfddbfd3d5a2a5b05805a77e893de71ec8a6cca3bb1",
  "dependencies": {
    "resolve-from": "^5.0.0",
    "tinyglobby": "^0.2.17",
    "tokenx": "

... (truncated, 14 more characters)
```

## Top-level layout

- .agents/ (dir, 2 files, ~181 lines)
- .changeset/ (dir, 224 files, ~2401 lines)
- .claude/ (dir, 129 files, ~14568 lines)
- .coderabbit.yaml (~192 lines)
- .cursor/ (dir, 12 files, ~462 lines)
- .dev/ (dir, 1 files, ~40 lines)
- .gitattributes (~1 lines)
- .github/ (dir, 81 files, ~11029 lines)
- .gitignore (~102 lines)
- .husky/ (dir, 1 files, ~8 lines)
- .mastra-project.json (~6 lines)
- .mastracode/ (dir, 46 files, ~3633 lines)
- .opencode/ (dir, 12 files, ~455 lines)
- .oxfmtrc.json (~56 lines)
- .prettierrc (~11 lines)
- .stylelintrc.json (~11 lines)
- .superset/ (dir, 1 files, ~8 lines)
- agent-sdks/ (dir, 57 files, ~10436 lines)
- AGENTS.md (~17 lines)
- auth/ (dir, 176 files, ~25522 lines)
- browser/ (dir, 108 files, ~13642 lines)
- channels/ (dir, 73 files, ~15632 lines)
- CLAUDE.md (~1 lines)
- client-sdks/ (dir, 525 files, ~144864 lines)
- code-mode/ (dir, 28 files, ~2450 lines)
- CODE_OF_CONDUCT.md (~125 lines)
- CONTRIBUTING.md (~148 lines)
- deployers/ (dir, 104 files, ~32821 lines)
- DEVELOPMENT.md (~211 lines)
- docs/ (dir, 1553 files, ~342716 lines)
- e2e-tests/ (dir, 301 files, ~52629 lines)
- ee/ (dir, 1 files, ~75 lines)
- embedders/ (dir, 17 files, ~2777 lines)
- examples/ (dir, 189 files, ~24438 lines)
- explorations/ (dir, 68 files, ~30644 lines)
- integrations/ (dir, 148 files, ~18980 lines)
- LICENSE.md (~32 lines)
- mastracode/ (dir, 2399 files, ~491392 lines)
- observability/ (dir, 424 files, ~150779 lines)
- oxlint.config.ts (~217 lines)
- package.json (~130 lines)
- packages/ (dir, 5001 files, ~1785052 lines)
- patches/ (dir, 14 files, ~603 lines)
- pnpm-lock.yaml (~61402 lines)
- pnpm-workspace.yaml (~605 lines)
- pubsub/ (dir, 72 files, ~20834 lines)
- README.md (~107 lines)
- renovate.json (~488 lines)
- scripts/ (dir, 26 files, ~9450 lines)
- server-adapters/ (dir, 239 files, ~70175 lines)
- signals/ (dir, 16 files, ~9111 lines)
- stores/ (dir, 1217 files, ~452496 lines)
- templates/ (dir, 1506 files, ~252990 lines)
- test-fixtures/ (dir, 1 files, ~212 lines)
- tsconfig.build.json (~13 lines)
- tsconfig.json (~28 lines)
- tsconfig.node.json (~34 lines)
- turbo.json (~49 lines)
- vitest.config.observability.ts (~12 lines)
- vitest.config.ts (~139 lines)
- voice/ (dir, 247 files, ~52141 lines)
- workflows/ (dir, 216 files, ~83327 lines)
- workspaces/ (dir, 433 files, ~89324 lines)

