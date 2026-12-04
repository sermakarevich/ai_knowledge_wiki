> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Overview
**In one sentence:** The OpenAI Agents SDK is a lightweight yet powerful provider-agnostic framework for building multi-agent workflows in JavaScript/TypeScript (README.md:11).
## Key points
- The SDK is a lightweight yet powerful framework for building multi-agent workflows in JavaScript/TypeScript, provider-agnostic and supporting OpenAI APIs and more (README.md:11).
- Agents are LLMs configured with `instructions`, tools, guardrails, and handoffs, with Sandbox Agents adding a filesystem workspace and sandbox environment and Realtime Agents providing low-latency spoken interaction with tools, guardrails, handoffs, and conversation history (README.md:19-21).
- Delegation is done via agents-as-tools and handoffs, actions via Tools (functions, MCP, hosted tools), safety via configurable input/output Guardrails, and human involvement via built-in human-in-the-loop mechanisms (README.md:22-25).
- Conversation history and run observability are built in via Sessions for automatic history management across runs and Tracing for viewing, debugging, and optimizing workflows (README.md:26-27).
- Supported runtimes are Node.js 22 or later, Deno, and Bun, with experimental support for Cloudflare Workers with `nodejs_compat` enabled (README.md:35-41).
- Installation is `npm install @openai/agents zod`, text/sandbox agents use `OPENAI_API_KEY` while browser realtime agents use a short-lived ephemeral client token passed to `session.connect(...)` (README.md:50, README.md:122).
- The `examples/` directory demonstrates the SDK in action and the repo top level is split into `.agents/`, `.changeset/`, `.github/`, `.husky/`, `docs/`, `examples/`, `helpers/`, `integration-tests/`, `packages/`, `patches/`, `scripts/`, and top-level files (README.md:29, README.md:128-140).
---
## Purpose and scope
Provider-agnostic multi-agent framework for JavaScript/TypeScript supporting OpenAI APIs and more (README.md:11).
## Core concepts
The README lists nine concepts with guide links (README.md:17-27):
1. `Agents`: LLMs configured with instructions, tools, guardrails, and handoffs (README.md:19).
2. `Sandbox Agents`: Agents paired with a filesystem workspace and sandbox environment for longer-running work (README.md:20).
3. `Realtime Agents`: Low-latency agents for spoken interactions, with tools, guardrails, handoffs, and conversation history (README.md:21).
4. `Agents as tools` / `Handoffs`: Delegating to other agents for specific tasks (README.md:22).
5. `Tools`: Various Tools let agents take actions (functions, MCP, hosted tools) (README.md:23).
6. `Guardrails`: Configurable safety checks for input and output validation (README.md:24).
7. `Human in the loop`: Built-in mechanisms for involving humans across agent runs (README.md:25).
8. `Sessions`: Automatic conversation history management across agent runs (README.md:26).
9. `Tracing`: Built-in tracking of agent runs, allowing you to view, debug and optimize your workflows (README.md:27).
Explore the `examples/` directory to see the SDK in action (README.md:29).
## Supported environments
| Runtime | Status | Condition (README.md:33-41) |
|---|---|---|
| Node.js 22 or later | Supported | `Node.js 22 or later` (README.md:35) |
| Deno | Supported | listed without qualifier (README.md:36) |
| Bun | Supported | listed without qualifier (README.md:37) |
| Cloudflare Workers | Experimental | requires `nodejs_compat` enabled (README.md:41) |
Troubleshooting details are linked as `guides/troubleshooting/` (README.md:43).
## Installation
Verbatim (README.md:49-51):
```bash
npm install @openai/agents zod
```
## Text agent quickstart
Use a regular `Agent` for text-based workflows that do not need a sandbox workspace or Realtime session (README.md:57). Verbatim (README.md:59-71):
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
Exact parameter names: `new Agent({ name, instructions })` and `run(agent, prompt)` returning `result.finalOutput` (README.md:62-70).
## Sandbox agent quickstart
Use a `Sandbox Agent` when the agent should work in a filesystem, run commands, or carry workspace state across longer tasks (README.md:77). `UnixLocalSandboxClient` is supported on macOS and Linux; on Windows use `DockerSandboxClient` or a hosted sandbox client instead (README.md:79). Verbatim (README.md:81-102):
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
Exact parameter names: `new SandboxAgent({ name, model, instructions, defaultManifest })`, `defaultManifest.entries.repo` via `gitRepo({ repo })`, `run(agent, prompt, { sandbox: { client } })` (README.md:86-99).
## Realtime agent quickstart
Use a `Realtime Agent` for low-latency, spoken interactions in the browser (README.md:108). Verbatim (README.md:110-120):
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
Exact parameter names: `new RealtimeAgent({ name, instructions })`, `new RealtimeSession(agent)`, `session.connect({ apiKey })` (README.md:113-119). The WebRTC microphone/audio auto-connect note applies to the browser (README.md:117).
## Credentials and examples
Set `OPENAI_API_KEY` in the server environment for text and sandbox agents; for browser-based realtime agents, use the server to create a short-lived ephemeral client token and pass it to `session.connect(...)` (README.md:122). The `examples/` directory shows the SDK in action (README.md:124).
## Macro components / package layout
The chunk lists top-level macro components (README.md:126-140):
- `.agents/` (README.md:128)
- `.changeset/` (README.md:129)
- `.github/` (README.md:130)
- `.husky/` (README.md:131)
- `docs/` (README.md:132)
- `examples/` (README.md:133)
- `helpers/` (README.md:134)
- `integration-tests/` (README.md:135)
- `packages/` (README.md:136)
- `patches/` (README.md:137)
- `scripts/` (README.md:138)
- `top-level-files/` (README.md:139)
No truncated files are noted in the chunk, so no contents are omitted as cut.
**Covers:** README.md, `.agents/`, `.changeset/`, `.github/`, `.husky/`, `docs/`, `examples/`, `helpers/`, `integration-tests/`, `packages/`, `patches/`, `scripts/`, top-level files
