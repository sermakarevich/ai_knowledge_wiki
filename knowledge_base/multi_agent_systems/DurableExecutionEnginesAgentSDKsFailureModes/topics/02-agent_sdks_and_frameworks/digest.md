> [[../../index|Research]] | [[../../overview|Overview]] | [[../../digest|Digest]]

# Agent SDKs and frameworks

**In one sentence:** The sources jointly establish that current agent SDKs converge on a typed agent-loop-plus-tools core with provider routing, session/memory persistence, and UI/server adapters, but differ sharply in scope — from a CLI-coupled single-provider binding, through typed Python and full-stack TypeScript frameworks, to a frozen multi-agent orchestration laboratory.

## Key points
- The Claude Agent SDK is a thin, version-pinned Python binding over a bundled Claude Code CLI subprocess, exposing one-shot `query()` and stateful `ClaudeSDKClient` with typed messages, in-process MCP tools, hooks, permission verdicts, and store-backed resume rather than a multi-provider framework ([[../../../../ClaudeAgentSdkPython/summary|ClaudeAgentSdkPython]])
- AutoGen is a layered event-driven multi-agent framework where `autogen-core` provides `AgentId`/`TopicId` pub-sub messaging and local/distributed runtimes, `autogen-agentchat` provides teams (`RoundRobin`/`Selector`/`Swarm`) with composable termination conditions, and `autogen-ext` plus Studio/Bench provide models, tools, GUI, and benchmarks — now frozen in community-managed maintenance mode with succession to Microsoft Agent Framework ([[../../../../MicrosoftAutogen/summary|MicrosoftAutogen]])
- Pydantic AI is a typed, provider-agnostic Python SDK built around `Agent[DepsT, OutputDataT]` with `<provider>:<model>` string swaps, composable toolsets and `Capability`/`Hooks` behavior, validated structured output, and sibling packages for graphs (`pydantic-graph`), evals (`pydantic-evals`), and harness coding-agent capabilities, running the same agent behind terminal, web, voice, durable, and UI surfaces ([[../../../../PydanticAi/summary|PydanticAi]])
- Mastra is a TypeScript full-stack monorepo centered on `Agent` loops plus explicit `Workflow` graphs (`.then()`/`.branch()`/`.parallel()`), one-interface routing to 40+ providers, suspend/resume execution persisted in storage, Studio on `:4111`, server adapters, `PubSub`, composite stores, observability exporters, and deployers, including wrappers that expose external Claude/Cursor/OpenAI/ACP runtimes as Mastra agents or tools ([[../../../../Mastra/summary|Mastra]])
- All four frameworks treat tools/MCP, memory/session state, and human-in-the-loop control as first-class: in-process SDK MCP servers and hooks in the Claude SDK, MCP workbenches and `AgentTool` delegation in AutoGen, toolsets plus harness `Coder`/`FileSystem`/`Shell` with deny-lists in Pydantic AI, and ACP tool wrappers plus approval-resume chat routes in Mastra ([[../../../../ClaudeAgentSdkPython/summary|ClaudeAgentSdkPython]], [[../../../../MicrosoftAutogen/summary|MicrosoftAutogen]], [[../../../../PydanticAi/summary|PydanticAi]], [[../../../../Mastra/summary|Mastra]])
- Provider breadth is the sharpest split: the Claude SDK is single-provider and CLI-coupled (all model traffic flows through the spawned CLI), while AutoGen, Pydantic AI, and Mastra are multi-provider with per-backend clients, profiles, and extras ([[../../../../ClaudeAgentSdkPython/summary|ClaudeAgentSdkPython]], [[../../../../MicrosoftAutogen/summary|MicrosoftAutogen]], [[../../../../PydanticAi/summary|PydanticAi]], [[../../../../Mastra/summary|Mastra]])
- Evaluation and observability are built in except in the narrowest SDK: AutoGen ships Bench plus Studio run/session stores, Pydantic AI ships eval datasets/cases with VCR cassettes plus Logfire/OTel tracing, and Mastra ships eval scorers plus an observability bus with vendor exporters, while the Claude SDK relies on mocked unit tests plus live credential-gated e2e ([[../../../../MicrosoftAutogen/summary|MicrosoftAutogen]], [[../../../../PydanticAi/summary|PydanticAi]], [[../../../../Mastra/summary|Mastra]], [[../../../../ClaudeAgentSdkPython/summary|ClaudeAgentSdkPython]])

---
## What the sources agree on
- An agent is a loop over model calls, tool calls, and validation/retry until a stopping condition, exposed via `generate`/`stream`/`run` style entry points across all four sources.
- Tools are exposed through typed schemas with MCP as the common interop surface, plus permission/approval hooks and human-in-the-loop pause/resume.
- Runs need persisted state: session transcripts, resumable team/workflow state, memory/thread stores, and durable-engine journals appear in every succeeded source.
- Shipping an agent means serving it: terminal CLIs, web/streaming adapters (SSE, AI-SDK, AG-UI/Vercel), and server mounts recur across the Python and TypeScript frameworks.

## Where they differ
- Scope: single-provider CLI binding (Claude SDK) vs typed single/multi-agent Python SDK (Pydantic AI) vs full-stack app platform with deploy targets (Mastra) vs experimental multi-agent orchestration lab with distributed cross-language runtime (AutoGen).
- Orchestration model: subprocess-driven control protocol (Claude SDK) vs addressable pub-sub events with group-chat managers (AutoGen) vs graph nodes/edges plus agent-loop tool phases (Pydantic AI) vs agent loops combined with explicit workflow graphs and durable Inngest/Temporal engines (Mastra).
- Lifecycle status: AutoGen is explicitly in maintenance mode directing new work to Microsoft Agent Framework, while the other three are presented as active, versioned products.
- Language and runtime: Python `asyncio`/`trio` (Claude SDK, Pydantic AI, AutoGen Python) vs Python+.NET dual runtime (AutoGen) vs Node `>=22.13.0` TypeScript monorepo with React 19+/Next.js peers (Mastra).

## Evidence quality
- All four claims rest on repo-grounded technical summaries with file:line citations to wiki evidence, version pins where recorded (Claude SDK 0.2.165, AutoGen 0.7.5), and explicit truncation notes.
- Live-behavior evidence varies: the Claude SDK and Pydantic AI document credential-gated live tests (Anthropic keys, VCR cassettes with cache-prefix guards) while AutoGen forbids real API calls in tests via replay clients; Mastra relies on contract suites and e2e Verdaccio harnesses.
- One source (src-07, Google ADK) was skipped at verification and contributes no evidence; no already-in-the-KB sources were assigned to this sub-topic.

## Sources in this sub-topic
| source | kind | what it contributes |
|---|---|---|
| [[../../../../ClaudeAgentSdkPython/summary\|ClaudeAgentSdkPython]] | repo | CLI-coupled Python binding: `query()`/`ClaudeSDKClient`, typed control protocol, in-process MCP tools, hooks/permissions, session stores and transcript mirroring |
| [[../../../../MicrosoftAutogen/summary\|MicrosoftAutogen]] | repo | Layered event-driven multi-agent framework: Core pub-sub runtime, AgentChat teams and termination conditions, Ext integrations, Studio/Bench, gRPC distribution; maintenance-mode status |
| src-07 | skipped | the entry did not pass verification: verify: wiki page 07-contributing.md looks like site chrome (contributing) |
| [[../../../../PydanticAi/summary\|PydanticAi]] | repo | Typed provider-agnostic Python agent loop with toolsets, capabilities/hooks, structured output, graph/evals/harness companions, realtime/durable/UI adapters |
| [[../../../../Mastra/summary\|Mastra]] | repo | TypeScript full-stack agent/workflow platform: 40+ provider routing, suspend/resume, Studio, server adapters, stores/pubsub/observability, deployers, external SDK-agent wrappers |
