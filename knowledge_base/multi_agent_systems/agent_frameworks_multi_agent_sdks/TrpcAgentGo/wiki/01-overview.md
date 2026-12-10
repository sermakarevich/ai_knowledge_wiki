[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Overview
**In one sentence:** tRPC-Agent-Go is a Go framework for building production agent systems with LLM agents, graph workflows, tools, state, knowledge, self-evolution, evaluation, and observability in one Go-native stack.
## Key points
- tRPC-Agent-Go is a Go framework for building production agent systems, providing LLM agents, graph workflows, tool calling, session and memory state, knowledge retrieval, self-evolution, evaluation, and OpenTelemetry observability in one stack (README.md:34-37).
- It targets agent applications that fit Go services: concurrent, observable, easy to deploy, and ready to integrate with A2A, AG-UI, and MCP (README.md:39-40).
- Its runtime is Go-native with streaming runners, context cancellation, and service-friendly APIs, plus type-safe GraphAgent workflows with multi-conditional routing (README.md:44-47).
- It orchestrates multi-agent collaboration via chain, parallel, and cycle-based workflows (README.md:48).
- It combines a rich tool ecosystem (function tools, MCP tools, web search, code execution, custom services) with persistent state (session, memory, artifacts, knowledge retrieval) (README.md:49-51).
- It adds reusable `SKILL.md` workflows with safe execution plus Hermes-style self-evolution that reviews sessions, gates quality, and publishes reusable skills (README.md:52-54).
- It optimizes cost with automatic prompt caching and measures quality over time with eval sets plus metrics, while integrating AG-UI/A2A/MCP and OpenTelemetry tracing, metrics, and Langfuse examples (README.md:55-60).
- The entry path is Go 1.21+, an LLM provider API key, clone plus `OPENAI_API_KEY`/`OPENAI_BASE_URL` config, and `cd examples/runner; go run . -model="gpt-4o-mini" -streaming=true` for an interactive streaming chat with calculator, time tools, and multi-turn memory (README.md:270-305).

---
## Positioning and scope
**Covers:** `README.md:34-40`

> **tRPC-Agent-Go is a Go framework for building production agent systems.** (README.md:34)

It provides LLM agents, graph workflows, tool calling, session and memory
state, knowledge retrieval, agent self-evolution, evaluation, and OpenTelemetry
observability in one Go-native stack (README.md:34-37).

Use it when you want agent applications that fit Go services: concurrent,
observable, easy to deploy, and ready to integrate with A2A, AG-UI, and MCP (README.md:39-40).

Why tRPC-Agent-Go (README.md:42-60):

| Claim | Source |
|---|---|
| Go-Native Agent Runtime: streaming runners, context cancellation, service-friendly APIs | README.md:44-45 |
| GraphAgent: type-safe graph workflows with multi-conditional routing, functionally equivalent to LangGraph for Go | README.md:46-47 |
| Multi-Agent Collaboration: chain, parallel, cycle-based workflows | README.md:48 |
| Rich Tool Ecosystem: function tools, MCP tools, web search, code execution, custom services | README.md:49-50 |
| Persistent State: session, memory, artifacts, knowledge retrieval | README.md:51 |
| Agent Skills: reusable `SKILL.md` workflows with safe execution | README.md:52 |
| Agent Self-Evolution: Hermes-style session reviews that extract, gate, publish reusable `SKILL.md` workflows | README.md:53-54 |
| Prompt Caching: automatic cost optimization with 90% savings on cached content | README.md:55 |
| Evaluation & Benchmarks: eval sets + metrics to measure quality over time | README.md:56 |
| Protocol Integration: AG-UI for frontends, A2A for agent interoperability, MCP for tools | README.md:57-58 |
| Production Observability: OpenTelemetry tracing, metrics, Langfuse examples | README.md:59-60 |

## Use cases
**Covers:** `README.md:64-72`

Perfect for building (README.md:66):

- Customer Support Bots - intelligent agents that understand context and solve complex queries (README.md:68).
- Data Analysis Assistants - agents that query databases, generate reports, and provide insights (README.md:69).
- DevOps Automation - smart deployment, monitoring, and incident response systems (README.md:70).
- Business Process Automation - multi-step workflows with human-in-the-loop capabilities (README.md:71).
- Research & Knowledge Management - RAG-powered agents for document analysis and Q&A (README.md:72).

## Key features
**Covers:** `README.md:76-235`

### Multi-Agent Orchestration
**Covers:** `README.md:84-96`

```go
// Chain agents for complex workflows
pipeline := chainagent.New("pipeline",
    chainagent.WithSubAgents([]agent.Agent{
        analyzer, processor, reporter,
    }))

// Or run them in parallel
parallel := parallelagent.New("concurrent",
    parallelagent.WithSubAgents(tasks))
```

Exact parameters: `chainagent.New("pipeline", chainagent.WithSubAgents(...))` and `parallelagent.New("concurrent", parallelagent.WithSubAgents(tasks))` (README.md:88-95).

### Advanced Memory System
**Covers:** `README.md:103-117`

```go
// Persistent memory with search
memory := memorysvc.NewInMemoryService()
agent := llmagent.New("assistant",
    llmagent.WithTools(memory.Tools()),
    llmagent.WithModel(model))

// Memory service managed at runner level
runner := runner.NewRunner("app", agent,
    runner.WithMemoryService(memory))

// Agents remember context across sessions
```

Exact parameters: `memorysvc.NewInMemoryService()`, `llmagent.WithTools(memory.Tools())`, `llmagent.WithModel(model)`, `runner.WithMemoryService(memory)` (README.md:107-114).

### Rich Tool Integration
**Covers:** `README.md:126-137`

```go
// Any function becomes a tool
calculator := function.NewFunctionTool(
    calculate,
    function.WithName("calculator"),
    function.WithDescription("Math operations"))

// MCP protocol support
mcpTool := mcptool.New(serverConn)
```

Exact parameters: `function.WithName("calculator")`, `function.WithDescription("Math operations")`, `mcptool.New(serverConn)` (README.md:130-136).

### Production Observability
**Covers:** `README.md:144-159`

```go
// Start Langfuse integration
clean, _ := langfuse.Start(ctx)
defer clean(ctx)

runner := runner.NewRunner("app", agent)
// Run with Langfuse attributes
events, _ := runner.Run(ctx, "user-1", "session-1", 
    model.NewUserMessage("Hello"),
    agent.WithSpanAttributes(
        attribute.String("langfuse.user.id", "user-1"),
        attribute.String("langfuse.session.id", "session-1"),
    ))
```

Exact parameters: `langfuse.Start(ctx)`, `runner.Run(ctx, "user-1", "session-1", ...)`, `agent.WithSpanAttributes(attribute.String("langfuse.user.id", "user-1"), attribute.String("langfuse.session.id", "session-1"))` (README.md:147-158).

### Agent Skills
**Covers:** `README.md:168-194`

```go
// Skills are folders with a SKILL.md spec.
repo, _ := skill.NewFSRepository("./skills")

// Let the agent load and run skills on demand.
tools := []tool.Tool{
    skilltool.NewLoadTool(repo),
    skilltool.NewRunTool(repo, localexec.New()),
}
```

Behavioral notes present in the chunk: `NewFSRepository` also accepts an HTTP(S) URL (for example a `.zip` or `.tar.gz` archive), downloaded and cached locally with `SKILLS_CACHE_DIR` to override the cache location (README.md:181-183); it accepts multiple roots for combining shared and user-private skills, with `repo.Refresh()` after install/delete/rename so the next turn sees updates (README.md:185-188); when wiring Skills through `LLMAgent` with `llmagent.WithCodeExecutor(...)`, consider `llmagent.WithEnableCodeExecutionResponseProcessor(false)` so Markdown fenced code blocks in assistant text do not auto-execute while `skill_run` is enabled (README.md:190-194).

### Agent Self-Evolution
**Covers:** `README.md:201-215`

```go
repo, _ := skill.NewFSRepository("./managed_skills")
evo := evolution.NewService(reviewerModel,
    evolution.WithManagedSkillsDir("./managed_skills"),
    evolution.WithSkillRepository(repo))
defer evo.Close()

runner := runner.NewRunner("app", agent,
    runner.WithEvolutionService(evo))
```

Completed sessions can be reviewed asynchronously, promoted through quality gates, and published back as managed Agent Skills for future turns (README.md:214-215). Exact parameters: `evolution.WithManagedSkillsDir("./managed_skills")`, `evolution.WithSkillRepository(repo)`, `runner.WithEvolutionService(evo)` (README.md:205-211).

### Evaluation & Benchmarks
**Covers:** `README.md:224-231`

```go
evaluator, _ := evaluation.New("app", runner, evaluation.WithNumRuns(3))
defer evaluator.Close()
result, _ := evaluator.Evaluate(ctx, "math-basic")
_ = result.OverallStatus
```

Exact parameters: `evaluation.New("app", runner, evaluation.WithNumRuns(3))`, `Evaluate(ctx, "math-basic")`, `result.OverallStatus` (README.md:227-230).

## Documentation and blog
**Covers:** `README.md:239-255`

Documentation covers basic concepts to advanced techniques for building AI applications; linked site is `https://trpc-group.github.io/trpc-agent-go/` (README.md:241).

Blog posts listed as needed reading (README.md:247-255):

| Post | Path |
|---|---|
| A Go Agent Framework for Building Intelligent AI Applications | `docs/mkdocs/en/blog/trpcagentgo.md` |
| GraphAgent Seamlessly Combines AI Workflows and Agents | `docs/mkdocs/en/blog/graphagent.md` |
| Quickly Build AG-UI-Based Agent Services | `docs/mkdocs/en/blog/agui.md` |
| A Go-Native Implementation of the Anthropic Agent Skills Specification | `docs/mkdocs/en/blog/skill.md` |
| Building an Enterprise-Grade, Secure, and Controllable OpenClaw Runtime | `docs/mkdocs/en/blog/openclaw.md` |
| A Complete Guide to AI Agent Automated Evaluation Paradigms and Engineering Practice | `docs/mkdocs/en/blog/evaluation.md` |
| A Complete Guide to Automated Prompt Iteration and Engineering Practice for AI Agents | `docs/mkdocs/en/blog/promptiter.md` |

## Quick start
**Covers:** `README.md:259-331`

The AG-UI report-agent demo streams agent events to an AG-UI client while the agent plans, calls tools, and updates the interface (README.md:263-264).

### Prerequisites
**Covers:** `README.md:268-272`

| Requirement | Value in chunk |
|---|---|
| Go | 1.21 or later (README.md:270) |
| LLM provider API key | OpenAI, DeepSeek, etc. (README.md:271) |
| Time | 5 minutes to build first intelligent agent (README.md:272) |

### Run the example
**Covers:** `README.md:276-307`

```bash
# 1. Clone and setup
git clone https://github.com/trpc-group/trpc-agent-go.git
cd trpc-agent-go


# 2. Configure your LLM
export OPENAI_API_KEY="your-api-key-here"
export OPENAI_BASE_URL="your-base-url-here"  # Optional



# 3. Run your first agent!
cd examples/runner
go run . -model="gpt-4o-mini" -streaming=true
```

Config and flags:

| Config / flag | Meaning in chunk |
|---|---|
| `OPENAI_API_KEY` | LLM credential (README.md:291) |
| `OPENAI_BASE_URL` | Optional base URL override (README.md:292) |
| `-model="gpt-4o-mini"` | Model passed to `examples/runner` (README.md:297) |
| `-streaming=true` | Enables streaming run (README.md:297) |

What you will see: interactive chat, real-time streaming responses, tool usage (calculator + time tools), multi-turn conversations with memory (README.md:301-305). Suggested probe: `What's the current time? Then calculate 15 * 23 + 100` (README.md:307).

### Basic Usage
**Covers:** `README.md:311-331` (truncated)

Verbatim imports present in the chunk:

```go
package main

import (
    "context"
    "fmt"
    "log"

    "trpc.group/trpc-go/trpc-agent-go/agent/llmagent"
    "trpc.group/trpc-go/trpc-agent-go/model"
    "trpc.group/trpc-go/trpc-agent-go/model/openai"
    "trpc.group/trpc-go/trpc-agent-go/runner"
    "trpc.group/trpc-go/trpc-agent-go/tool"
    "trpc.group/trpc-go/trpc-agent-go/tool/function"
)

func main() {
    // Create model.
    modelInstance := openai.
```

The chunk ends mid-statement at `modelInstance := openai.` (README.md:329-331); the remainder of this `Basic Usage` example was cut in the chunk, so no claims are made about code after that point.

## Repo layout referenced by this overview
**Covers:** `chunks/01-overview.md:333-349`

Macro-component slugs listed for the codebase track (README.md:333-349):

- `.github-and-.resource/`, `agent-and-artifact/`, `codeexecutor-and-docs/`, `evaluation-and-event/`, `evolution-and-examples/`, `graph-and-internal/`, `knowledge-and-log/`, `memory-and-model/`, `openclaw-and-planner/`, `plugin-and-prompt/`, `runner-and-server/`, `session-and-skill/`, `storage-and-team/`, `telemetry-and-test/`, `tool-and-top-level-files/`.

**Covers:** `README.md:34-60, 64-72, 76-235, 239-255, 259-331; chunks/01-overview.md:333-349`
