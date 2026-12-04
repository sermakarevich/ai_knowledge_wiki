PDF: https://github.com/triggerdotdev/trigger.dev (repo source; no PDF snapshot copied)

# triggerdotdev/trigger.dev
Source: https://github.com/triggerdotdev/trigger.dev
Kind: repo
Fetched: 2026-10-08T10:41:39.400344+00:00
Tool: git-clone
Research-Target: ~/ai/knowledge/research_topics/multi_agent_systems/research/agentic_factories_survey_202610
Topic: multi_agent_systems

# triggerdotdev/trigger.dev

Commit: 34ec7eebd1dc416bd918bd3ed3559db2e18ba179

## README

### Build and deploy fully‑managed AI agents and workflows

[Website](https://trigger.dev) | [Docs](https://trigger.dev/docs) | [Issues](https://github.com/triggerdotdev/trigger.dev/issues) | [Example projects](https://github.com/triggerdotdev/examples) | [Feature requests](https://triggerdev.featurebase.app/) | [Public roadmap](https://triggerdev.featurebase.app/roadmap) | [Self-hosting](https://trigger.dev/docs/self-hosting/overview) 

[![Open Source](https://img.shields.io/badge/Open%20Source-%E2%9D%A4-red.svg)](https://github.com/triggerdotdev/trigger.dev)
[![License](https://img.shields.io/badge/license-Apache%202.0-blue.svg)](https://github.com/triggerdotdev/trigger.dev/blob/main/LICENSE)
[![npm](https://img.shields.io/npm/v/@trigger.dev/sdk.svg?label=npm)](https://www.npmjs.com/package/@trigger.dev/sdk)
[![SDK downloads](https://img.shields.io/npm/dm/@trigger.dev/sdk.svg?label=SDK%20downloads)](https://www.npmjs.com/package/@trigger.dev/sdk)

[![Twitter Follow](https://img.shields.io/twitter/follow/triggerdotdev?style=social)](https://twitter.com/triggerdotdev)
[![Discord](https://img.shields.io/discord/1066956501299777596?logo=discord&logoColor=white&color=7289da)](https://discord.gg/nkqV9xBYWy)
[![Ask DeepWiki](https://deepwiki.com/badge.svg)](https://deepwiki.com/triggerdotdev/trigger.dev)
[![GitHub stars](https://img.shields.io/github/stars/triggerdotdev/trigger.dev?style=social)](https://github.com/triggerdotdev/trigger.dev)

</div>



## About Trigger.dev

Trigger.dev is the open-source platform for building AI workflows in TypeScript. Long-running tasks with retries, queues, observability, and elastic scaling.



## The platform designed for building AI agents

Build [AI agents](https://trigger.dev/product/ai-agents) using all the frameworks, services and LLMs you're used to, deploy them to Trigger.dev and get durable, long-running tasks with retries, queues, observability, and elastic scaling out of the box.

- **Long-running without timeouts**: Execute your tasks with absolutely no timeouts, unlike AWS Lambda, Vercel, and other serverless platforms.

- **Durability, retries & queues**: Build rock solid agents and AI applications using our durable tasks, retries, queues and idempotency.

- **True runtime freedom**: Customize your deployed tasks with system packages – run browsers, Python scripts, FFmpeg and more.

- **Human-in-the-loop**: Programmatically pause your tasks until a human can approve, reject or give feedback.

- **Realtime apps & streaming**: Move your background jobs to the foreground by subscribing to runs or streaming AI responses to your app.

- **Observability & monitoring**: Each run has full tracing and logs. Configure error alerts to catch bugs fast.



## Key features

- **[JavaScript and TypeScript SDK](https://trigger.dev/docs/tasks/overview)** - Build background tasks using familiar programming models
- **[Long-running tasks](https://trigger.dev/docs/runs/max-duration)** - Handle resource-heavy tasks without timeouts
- **[Durable cron schedules](https://trigger.dev/docs/tasks/scheduled#scheduled-tasks-cron)** - Create and attach recurring schedules of up to a year
- **[Trigger.dev Realtime](https://trigger.dev/docs/realtime/overview)** - Trigger, subscribe to, and get real-time updates for runs, with LLM streaming support
- **[Build extensions](https://trigger.dev/docs/config/extensions/overview#build-extensions)** - Hook directly into the build system and customize the build process. Run Python scripts, FFmpeg, browsers, and more.
- **[React hooks](https://trigger.dev/docs/frontend/react-hooks#react-hooks)** - Interact with the Trigger.dev API on your frontend using our React hooks package
- **[Batch triggering](https://trigger.dev/docs/triggering#tasks-batchtrigger)** - Use batchTrigger() to initiate multiple runs of a task with custom payloads and options
- **[Structured inputs / outputs](https://trigger.dev/docs/tasks/schemaTask#schematask)** - Define precise data schemas for your tasks with runtime payload validation
- **[Waits](https://trigger.dev/docs/wait)** - Add waits to your tasks to pause execution for a specified duration
- **[Preview branches](https://trigger.dev/docs/deployment/preview-branches)** - Create isolated environments for testing and development. Integrates with Vercel and git workflows
- **[Waitpoints](https://trigger.dev/docs/wait-for-token#wait-for-token)** - Add human-in-the-loop judgment at critical decision points without disrupting workflow
- **[Concurrency & queues](https://trigger.dev/docs/queue-concurrency#concurrency-and-queues)** - Set concurrency rules to manage how multiple tasks execute
- **[Multiple environments](https://trigger.dev/docs/how-it-works#dev-mode)** - Support for DEV, PREVIEW, STAGING, and PROD environments
- **[No infrastructure to manage](https://trigger.dev/docs/how-it-works#trigger-dev-architecture)** - Auto-scaling infrastructure that eliminates timeouts and server management
- **[Automatic retries](https://trigger.dev/docs/errors-retrying)** - If your task encounters an uncaught error, we automatically attempt to run it again
- **[Checkpointing](https://trigger.dev/docs/how-it-works#the-checkpoint-resume-system)** - Tasks are inherently durable, thanks to our checkpointing feature
- **[Versioning](https://trigger.dev/docs/versioning)** - Atomic versioning allows you to deploy new versions without affecting running tasks
- **[Machines](https://trigger.dev/docs/machines)** - Configure the number of vCPUs and GBs of RAM you want the task to use
- **[Observability & monitoring](https://trigger.dev/product/observability-and-monitoring)** - Monitor every aspect of your tasks' performance with comprehensive logging and visualization tools
- **[Logging & tracing](https://trigger.dev/docs/logging)** - Comprehensive logging and tracing for all your tasks
- **[Tags](https://trigger.dev/docs/tags#tags)** - Attach up to ten tags to each run, allowing you to filter via the dashboard, realtime, and the SDK
- **[Run metadata](https://trigger.dev/docs/runs/metadata#run-metadata)** - Attach metadata to runs which updates as the run progresses and is available to use in your frontend for live updates
- **[Bulk actions](https://trigger.dev/docs/bulk-actions)** - Perform actions on multiple runs simultaneously, including replaying and cancelling
- **[Real-time alerts](https://trigger.dev/docs/troubleshooting-alerts#alerts)** - Choose your preferred notification method for run failures and deployments



## Write tasks in your codebase

Create tasks where they belong: in your codebase. Version control, localhost, test and review like you're already used to.

```ts
import { task } from "@trigger.dev/sdk";

//1. You need to export each task
export const helloWorld = task({
  //2. Use a unique id for each task
  id: "hello-world",
  //3. The run function is the main function of the task
  run: async (payload: { message: string }) => {
    //4. You can write code that runs for a long time here, there are no timeouts
    console.log(payload.message);
  },
});
```



## Deployment

Use our SDK to write tasks in your codebase. There's no infrastructure to manage, your tasks automatically scale and connect to our cloud. Or you can always self-host.



## Environments

We support `Development`, `Staging`, `Preview`, and `Production` environments, allowing you to test your tasks before deploying them to production.



## Full visibility of every job run

View every task in every run so you can tell exactly what happened. We provide a full trace view of every task run so you can see what happened at every step.

![Trace view image](https://content.trigger.dev/trace-view.png)



# Getting started

The quickest way to get started is to create an account and project in our [web app](https://cloud.trigger.dev), and follow the instructions in the onboarding. Build and deploy your first task in minutes.



### Useful links:

- [Quick start](https://trigger.dev/docs/quick-start) - get up and running in minutes
- [How it works](https://trigger.dev/docs/how-it-works) - understand how Trigger.dev works under the hood
- [Guides and examples](https://trigger.dev/docs/guides/introduction) - walk-through guides and code examples for popular frameworks and use cases



## Self-hosting

If you prefer to self-host Trigger.dev, you can follow our [self-hosting guides](https://trigger.dev/docs/self-hosting/overview):

- [Docker self-hosting guide](https://trigger.dev/docs/self-hosting/docker) - use Docker Compose to spin up a Trigger.dev instance
- [Kubernetes self-hosting guide](https://trigger.dev/docs/self-hosting/kubernetes) - use our official Helm chart to deploy Trigger.dev to your Kubernetes cluster



## Support and community

We have a large active community in our official [Discord server](https://trigger.dev/discord) for support, including a dedicated channel for self-hosting.



## Development

To setup and develop locally or contribute to the open source project, follow our [development guide](./CONTRIBUTING.md).

## package.json

```
{
  "name": "triggerdotdev",
  "private": true,
  "workspaces": [
    "apps/*",
    "packages/*",
    "integrations/*"
  ],
  "version": "0.0.1",
  "scripts": {
    "build": "turbo run build",
    "build:force": "turbo run build --force",
    "build:db:seed": "turbo run build:db:seed",
    "db:migrate": "turbo run db:migrate:local --filter=!@internal/run-ops-database && turbo run generate",
    "env": "varlock run --inject vars --",
    "env:check": "varlock load --agent",
    "db:seed": "turbo run db:seed",
    "db:studio": "turbo run db:studio --filter=!@internal/run-ops-database",
    "db:populate": "turbo run db:populate",
    "dev": "turbo run dev",
    "i:dev": "infisical run -- turbo run dev",
    "generate": "turbo run generate",
    "format": "oxfmt .",
    "format:prisma": "pnpm --filter @trigger.dev/database run format:prisma && pnpm --filter @internal/run-ops-database run format:prisma",
    "lint": "oxlint",
    "lint:fix": "oxlint --fix",
    "knip": "knip --cache --include files,exports,types,dependencies,unlisted,binaries,unresolved,catalog",
    "docker": "node scripts/docker.mjs -f docker/docker-compose.yml up -d --build --remove-orphans",
    "docker:stop": "node scripts/docker.mjs -f docker/docker-compose.yml stop",
    "docker:full": "node scripts/docker.mjs -f docker/docker-compose.yml -f docker/docker-compose.extras.yml up -d --build --remove-orphans",
    "docker:full:stop": "node scripts/docker.mjs -f docker/docker-compose.yml -f docker/docker-compose.extras.yml stop",
    "dev:docker": "node scripts/docker.mjs --app-env -p triggerdotdev-dev-docker -f docker/dev-compose.yml up -d --build --remove-orphans",
    "dev:docker:build": "node scripts/docker.mjs --app-env -p triggerdotdev-dev-docker -f docker/dev-compose.yml up -d --build",
    "dev:docker:stop": "node scripts/docker.mjs -p triggerdotdev-dev-docker -f docker/dev-compose.yml stop",
    "test": "turbo run test --concurrency=1 -- --run",
    "test:webapp": "turbo run test --filter webapp -- --run",
    "test:packages": "turbo run test --concurrency=1 --filter \"@trigger.dev/*\" -- --run",
    "test:internal": "turbo run test --concurrency=1 --filter \"@internal/*\" -- --run",
    "test:dev": "turbo run test:dev",
    "start": "turbo run start",
    "check-exports": "turbo run check-exports",
    "clean": "turbo run clean",
    "clean:node_modules": "find . -name 'node_modules' -type d -prune -exec rm -rf '{}' +",
    "typecheck": "turbo run typecheck",
    "map": "pnpm --filter @internal/observability-map run map",
    "test:e2e": "playwright test",
    "test:e2e:ui": "playwright test --ui",
    "test:e2e:dev": "turbo run test:e2e:dev",
    "test:e2e:ci": "turbo run test:e2e:ci",
    "setup": "turbo run generate db:migrate:force db:seed",
    "env:pull": "turbo run env:pull",
    "changeset:add": "changeset",
    "changeset:version": "changeset version && pnpm install --lockfile-only && node scripts/bump-helm-chart.mjs && node scripts/cleanup-server-changes.mjs",
    "changeset:release": "pnpm run build --filter \"@trigger.dev/*\" --filter \"trigger.dev\" && changeset publish",
    "changeset:v4": "changeset pre enter v4",
    "changeset:normal": "changeset pre exit",
    "clean:sourcemaps": "turbo run clean:sourcemaps",
    "storybook": "turbo run storybook"
  },
  "devDependencies": {
    "@playwright/test": "^1.36.2",
    "@trigger.dev/database": "workspace:*",
    "@types/node": "24.13.3",
    "@vitest/coverage-v8": "4.1.7",
    "knip": "6.25.0",
    "lefthook": "^2.1.10",
    "oxfmt": "^0.54.0",
    "oxlint": "^1.79.0",
    "pkg-pr-new": "0.0.75",
    "pkg-types": "1.1.3",
    "tsx": "^3.7.1",
    "turbo": "^1.13.4",
    "typescript": "catalog:",
    "varlock": "1.18.0",
    "vitest": "4.1.7"
  },
  "packageManager": "pnpm@10.33.2",
  "dependencies": {
    "@changesets/cli": "2.26.2",
    "@remix-run/changelog-github": "^0.0.5",
    "agentcrumbs": "^0.5.0"
  },
  "pnpm": {
    "patchedDependencies": {
      "@changesets/assemble-release-plan@5.2.4": "patches/@changesets__assemble-release-plan@5.2.4.patch",
      "engine.io-parser@5.2.2": "patches/engine.io-parser@5.2.2.patch",
      "redlock@5.0.0-beta.2": "patches/redlock@5.0.0-beta.2.patch",
      "@kubernetes/client-node@1.0.0": "patches/@kubernetes__client-node@1.0.0.patch",
      "@sentry/remix@9.46.0": "patches/@sentry__remix@9.46.0.patch",
      "@upstash/ratelimit@1.1.3": "patches/@upstash__ratelimit.patch",
      "antlr4ts@0.5.0-alpha.4": "patches/antlr4ts@0.5.0-alpha.4.patch",
      "@window-splitter/state@1.1.3": "patches/@window-splitter__state@1.1.3.patch",
      "streamdown@2.5.0": "patches/streamdown@2.5.0.patch",
      "@remix-run/router@1.23.3": "patches/@remix-run__router@1.23.3.patch",
      "@clickhouse/client-common@1.12.1": "patches/@clickhouse__client-common@1.12.1.patch",
      "@ai-sdk/anthropic@3.0.125": "patches/@ai-sdk__anthropic@3.0.125.patch"
    },
    "overrides": {
      "@types/node": "24.13.3",
      "react@^18": "18.3.1",
      "react-dom@^18": "18.3.1",
      "ai@^6": "6.0.116",
      "@ai-sdk/provider-utils@^4": "4.0.29",
      "@ai-sdk/anthropic@3.0.125>@ai-sdk/provider-utils": "4.0.56",
      "@ai-sdk/amazon-bedrock@4.0.186>@ai-sdk/provider-utils": "4.0.56",
      "axios@>=1.15.2 <1.20.0": "^1.20.0",
      "express@^4>body-parser": "^1.20.6",
      "@remix-run/dev@2.17.5>tar-fs": "2.1.4",
      "tar": "7.5.21",
      "form-data@^2": "2.5.4",
      "form-data@^3": "3.0.5",
      "form-data@^4": "4.0.6",
      "ws@>=7 <7.5.11": "7.5.11",
      "ws@>=8 <8.21.0": "8.21.0",
      "hono@>=4 <4.13.5": "^4.13.5",
      "undici@>=6 <6.28.1": "^6.28.1",
      "undici@>=7 <7.29.1": "^7.29.1",
      "js-yaml@>=3.0.0 <3.15.2": "^3.15.2",
      "js-yaml@>=4.0.0 <4.3.2": "^4.3.2",
      "jws@<3.2.3": "3.2.3",
      "qs@>=6.0.0 <6.15.2": "^6.15.2",
      "lodash@>=4.17 <4.18.0": "^4.18.0",
      "lodash-es@>=4.17 <4.18.0": "^4.18.0",
      "dompurify@>=3 <3.4.13": "^3.4.13",
      "vite@>=5.0.0 <6.4.3": "^6.4.3",
      "rollup@>=4 <4.59.0": "^4.59.0",
      "flatted@>=3 <3.4.2": "^3.4.2",
      "picomatch@>=2 <2.3.2": "^2.3.2",
      "picomatch@>=4 <4.0.4": "^4.0.4",
      "minimatch@>=3 <3.1.3": "^3.1.3",
      "protobufjs@>=7 <7.6.5": "^7.6.5",
      "@grpc/grpc-js@>=1.12.0 <1.13.6": "^1.13.6",
      "fast-xml-parser@>=4 <4.5.5": "^4.5.5",
      "fast-xml-parser@>=5 <5.7.0": "^5.7.0",
      "path-to-regexp@>=0.1 <0.1.13": "^0.1.13",
      "ajv@>=8 <8.18.0": "^8.18.0",
      "socket.io-parser@>=4 <4.2.7": "^4.2.7",
      "postcss@>=8 <8.5.23": "^8.5.23",
      "yaml@>=2 <2.8.3": "^2.8.3",
      "semver@>=5 <5.7.2": "^5.7.2",
      "defu@>=6 <6.1.5": "^6.1.5",
      "fast-uri@>=3 <3.1.7": "^3.1.7",
      "js-cookie@<3.0.8": "3.0.8",
      "tmp@<0.2.7": "0.2.7",
      "brace-expansion@<1.1.18": "1.1.18",
      "brace-expansion@>=2 <2.1.7": "^2.1.7",
      "brace-expansion@>=5 <5.0.12": "^5.0.12",
      "mermaid@>=11 <11.16.1": "^11.16.1",
      "@jsonhero/json-infer-types>ip-address": "^10.3.1",
      "express-rate-limit>ip-address": "^10.3.1",
      "find-my-way@>=9 <9.7.0": "^9.7.0",
      "@modelcontextprotocol/sdk@>=1.26.0>express-rate-limit": "^8.6.0",
      "zod": "4.5.4",
      "undici@>=8 <8.10.2": "^8.10.2",
      "@smithy/config-resolver@>=4 <4.4.0": "^4.4.0",
      "body-parser@>=2 <2.3.0": "^2.3.0",
      "fflate@>=0.4.0 <0.4.9": "^0.4.9",
      "glob@>=10 <10.5.0": "^10.5.0",
      "@hono/node-server@>=1 <1.19.15": "^1.19.15",
      "mdast-util-to-hast@>=13 <13.2.1": "^13.2.1",
      "path-to-regexp@>=8 <8.4.0": "^8.4.0",
      "tar-fs@>=2.0.0 <2.1.4": "^2.1.4",
      "baseline-browser-mapping@>=2 <2.11.0": "^2.11.0",
      "@babel/core@>=7 <7.29.6": "^7.29.6",
      "@babel/helpers@>=7 <7.26.10": "^7.26.10",
      "@babel/runtime@>=7 <7.26.10": "^7.26.10",
      "fastify@>=5 <5.12.5": "^5.12.5",
      "browserslist@>=4 <4.28.7": "^4.28.7",
      "morgan@>=1 <1.12.1": "^1.12.1",
      "minimatch@>=5 <5.1.8": "^5.1.8"
    },
    "onlyBuiltDependencies": [
      "@depot/cli",
   

... (truncated, 306 more characters)
```

## Top-level layout

- .changeset/ (dir, 2 files, ~31 lines)
- .claude/ (dir, 20 files, ~2580 lines)
- .configs/ (dir, 1 files, ~35 lines)
- .cursor/ (dir, 9 files, ~1413 lines)
- .cursorignore (~6 lines)
- .dockerignore (~50 lines)
- .env.example (~21 lines)
- .env.schema (~200 lines)
- .gitattributes (~5 lines)
- .github/ (dir, 59 files, ~4881 lines)
- .gitignore (~96 lines)
- .gitmodules (~3 lines)
- .infisical.json (~1 lines)
- .nvmrc (~1 lines)
- .oxfmtrc.json (~33 lines)
- .oxlintrc.json (~210 lines)
- .repo-ops-baseline (~0 lines)
- .server-changes/ (dir, 7 files, ~127 lines)
- .vouch.yml (~4 lines)
- .vscode/ (dir, 3 files, ~98 lines)
- .zed/ (dir, 1 files, ~45 lines)
- AGENTS.md (~301 lines)
- ai/ (dir, 3 files, ~243 lines)
- ailogger-output.log (~0 lines)
- apps/ (dir, 3023 files, ~581693 lines)
- base-images/ (dir, 3 files, ~236 lines)
- CHANGESETS.md (~74 lines)
- CLAUDE.md (~1 lines)
- CODE_OF_CONDUCT.md (~43 lines)
- CONTRIBUTING.md (~372 lines)
- depot.json (~3 lines)
- docker/ (dir, 26 files, ~3808 lines)
- DOCKER_INSTALLATION.md (~135 lines)
- docs/ (dir, 543 files, ~72272 lines)
- hosting/ (dir, 43 files, ~5643 lines)
- internal-packages/ (dir, 1959 files, ~390074 lines)
- internal-test-projects.mts (~37 lines)
- knip.ts (~102 lines)
- lefthook.yml (~50 lines)
- LICENSE (~201 lines)
- ONBOARDING.md (~221 lines)
- oxlint-plugins/ (dir, 4 files, ~562 lines)
- package.json (~190 lines)
- packages/ (dir, 874 files, ~237088 lines)
- patches/ (dir, 13 files, ~1303 lines)
- playwright.config.ts (~60 lines)
- pnpm-lock.yaml (~31380 lines)
- pnpm-workspace.yaml (~27 lines)
- README.md (~130 lines)
- RELEASE.md (~36 lines)
- rules/ (dir, 11 files, ~3059 lines)
- scripts/ (dir, 16 files, ~1895 lines)
- SECURITY.md (~62 lines)
- server.json (~31 lines)
- test-timings.json (~973 lines)
- tests/ (dir, 4 files, ~182 lines)
- turbo.json (~116 lines)
- vitest.internal-reports.config.mjs (~3 lines)
- vitest.internal.config.ts (~18 lines)

