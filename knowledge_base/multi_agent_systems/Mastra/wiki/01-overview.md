[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Overview
**In one sentence:** Mastra is a TypeScript framework for building, tuning, and scaling AI-powered applications and agents from prototype to production.
## Key points
- Mastra is a framework for building AI-powered applications and agents with a modern TypeScript stack (01-overview.md:17).
- It covers the full path from early prototypes to production-ready applications, integrating with React, Next.js, and Node or deploying anywhere as a standalone server (01-overview.md:19).
- Model routing connects to 40+ providers through one standard interface, including OpenAI, Anthropic, and Gemini models (01-overview.md:29).
- Agents are autonomous LLM-plus-tools loops that reason about goals, choose tools, and iterate until a final answer or stopping condition (01-overview.md:31).
- Workflows provide explicit control via a graph-based engine with `.then()`, `.branch()`, and `.parallel()` control flow (01-overview.md:33).
- Human-in-the-loop suspend/resume uses storage to persist execution state for indefinite pauses before resuming where it left off (01-overview.md:35).
- The recommended start is `npm create mastra@latest` with Studio served at `http://localhost:4111` for building, testing, and managing agents, workflows, and tools (01-overview.md:51-53, 01-overview.md:76-78).
- The repo uses a dual-license model: Apache-2.0 for the core framework and Mastra Enterprise License for code under any `ee/` directory (01-overview.md:110-112).
---
## What Mastra is
Purpose-built for TypeScript and designed around established AI patterns, giving everything needed to build AI applications out-of-the-box (01-overview.md:25):

```text
Mastra is a framework for building AI-powered applications and agents with a modern TypeScript stack.
```
(01-overview.md:17)

| Capability | Behavior |
|---|---|
| Prototype to production | Everything needed to go from early prototypes to production-ready applications (01-overview.md:19) |
| Frontend/backend integration | Integrates with React, Next.js, and Node, or deploys anywhere as a standalone server (01-overview.md:19) |
| Product goal | Easiest way to build, tune, and scale reliable AI products (01-overview.md:19) |

## Why Mastra — highlights
Some highlights include (01-overview.md:27):

| Highlight | Claim |
|---|---|
| Model routing | Connect to 40+ providers through one standard interface; use models from OpenAI, Anthropic, Gemini, and more (01-overview.md:29) |
| Agents | Build autonomous agents that use LLMs and tools to solve open-ended tasks; agents reason about goals, decide which tools to use, and iterate internally until the model emits a final answer or an optional stopping condition is met (01-overview.md:31) |
| Workflows | Graph-based workflow engine for explicit control over execution to orchestrate complex multi-step processes with `.then()`, `.branch()`, `.parallel()` syntax (01-overview.md:33) |
| Human-in-the-loop | Suspend an agent or workflow and await user input or approval before resuming; uses storage to remember execution state, so you can pause indefinitely and resume where you left off (01-overview.md:35) |
| Context management | Provide conversation history, retrieve data from sources (APIs, databases, files), and add human-like memory with Observational Memory so agents behave coherently (01-overview.md:37) |
| Integrations | Bundle agents and workflows into existing React, Next.js, or Node.js apps, or ship them as standalone endpoints; UIs integrate with Vercel AI SDK UI and CopilotKit (01-overview.md:39) |
| MCP servers | Author Model Context Protocol servers, exposing agents, tools, and other structured resources via the MCP interface for any MCP-supporting system or agent (01-overview.md:41) |
| Production essentials | Built-in evals and observability to observe, measure, and refine continuously (01-overview.md:43) |

## Get started
The **recommended** way to get started is (01-overview.md:49-53):

```shell
npm create mastra@latest
```

Follow the Installation guide for step-by-step setup with the CLI or a manual install (01-overview.md:55). New users are pointed to templates, course, and YouTube videos (01-overview.md:57).

Pre-built prompt alternative (01-overview.md:63-80):

```md
Create a new Mastra project. Mastra is a framework for AI applications and agents on a modern TypeScript stack. Before running the command, ask these questions one at a time and wait for each answer unless it was already provided:

1. Project name? (default: "my-mastra-app")
2. Provider? (required; options: "openai", "anthropic", "google", "xai")
```

| Parameter / step | Value |
|---|---|
| `project-name` | Default `"my-mastra-app"` (01-overview.md:66) |
| `--llm <provider>` | Required; options `"openai"`, `"anthropic"`, `"google"`, `"xai"`; re-ask if unsupported (01-overview.md:67-69) |
| Create command | `npm create mastra@latest <project-name> -- --llm <provider>` (01-overview.md:71) |
| After creation | Creates default project, installs Mastra skills for detected coding assistants, initializes Git when appropriate (01-overview.md:73) |
| Dev server | Enter project directory and start with `npx bgproc start -n <project-name> -w -- npm run dev` (01-overview.md:75) |
| Studio URL | Open Mastra Studio at `http://localhost:4111`; interface for building, testing, and managing agents, workflows, and tools (01-overview.md:77) |
| Model router | Provides access to thousands of models: `https://mastra.ai/models` (01-overview.md:79) |

## Documentation, Build with AI, Support
| Resource | Location |
|---|---|
| Official documentation | Visit official documentation (01-overview.md:88) |
| Build with AI | Guide for making an agent a Mastra expert (01-overview.md:94) |
| Support | Open community Discord; leave the project a star at the top of the page (01-overview.md:100-102) |

## Licensing and Security
This repository uses a dual-license model (01-overview.md:108):

| License | Scope |
|---|---|
| Apache License 2.0 | The core framework and the vast majority of this codebase is open source under Apache-2.0 (01-overview.md:110) |
| Mastra Enterprise License | Code in any directory named `ee/` (e.g., `packages/core/src/auth/ee/`) is source-available under the Mastra Enterprise License; requires a valid enterprise license for production use but can be freely used for development and testing (01-overview.md:111) |

Full mapping in `LICENSE.md`; enterprise terms in `ee/LICENSE` (01-overview.md:113). Security findings are responsibly disclosed to `security@mastra.ai` (01-overview.md:119).

## Repo layout — macro components
Macro components enumerated in the chunk (01-overview.md:121-143):

```text
.agents-and-.changeset/
.claude-and-.cursor/
.dev-and-.github/
.husky-and-.mastracode/
.opencode-and-.superset/
agent-sdks-and-auth/
browser-and-channels/
client-sdks-and-code-mode/
deployers-and-docs/
e2e-tests-and-ee/
embedders-and-examples/
explorations-and-integrations/
mastracode-and-observability/
packages-and-patches/
pubsub-and-scripts/
server-adapters-and-signals/
stores-and-templates/
test-fixtures-and-voice/
workflows-and-workspaces/
top-level-files/
```

**Covers:** Repo overview: what Mastra is, layout, and entry points — grounded in `01-overview.md:17` (framework definition), `01-overview.md:19` (prototype-to-production/integrations), `01-overview.md:25-43` (Why Mastra highlights), `01-overview.md:49-80` (get-started commands/parameters/Studio URL), `01-overview.md:88-102` (docs/support), `01-overview.md:108-119` (licensing/security), `01-overview.md:121-143` (macro-component layout)
