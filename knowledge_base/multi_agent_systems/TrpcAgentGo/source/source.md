# trpc-group/trpc-agent-go
Source: https://github.com/trpc-group/trpc-agent-go
Kind: repo
Fetched: 2026-10-08T09:05:07.607193+00:00
Tool: git-clone
Research-Target: ~/ai/knowledge/research_topics/multi_agent_systems/research/agentic_factories_survey_202610
Topic: multi_agent_systems

# trpc-group/trpc-agent-go

Commit: 5534810f9c466ecd0853bbac147421c9a7f02df4

## README

<div align="center">
  <img src="docs/mkdocs/assets/img/logo-readme-blue.png" alt="tRPC logo" width="260">

  <a id="trpc-agent-go"></a>
  <h1>tRPC-Agent-Go</h1>

  <p>
    English | <a href="README.zh_CN.md">中文</a>
  </p>

<p align="center">
  <a href="https://trendshift.io/repositories/15288"><img src="https://trendshift.io/api/badge/repositories/15288" alt="GitHub Trending #3 Repository Of The Day archived by Trendshift" width="250" height="55"></a>
  <a href="https://trendshift.io/repositories/15288"><img src="https://trendshift.io/api/badge/trendshift/repositories/15288/daily?language=Go" alt="Trendshift #1 Go Repository Of The Day" width="250" height="55"></a>
</p>

<p align="center">
  <a href="https://pkg.go.dev/trpc.group/trpc-go/trpc-agent-go"><img src="https://pkg.go.dev/badge/trpc.group/trpc-go/trpc-agent-go.svg" alt="Go Reference"></a>
  <a href="https://github.com/trpc-group/trpc-agent-go/blob/main/LICENSE"><img src="https://img.shields.io/badge/license-Apache--2.0-green.svg" alt="LICENSE"></a>
  <a href="https://github.com/trpc-group/trpc-agent-go/releases"><img src="https://img.shields.io/github/release/trpc-group/trpc-agent-go.svg?style=flat-square" alt="Releases"></a>
  <a href="https://github.com/trpc-group/trpc-agent-go/actions/workflows/prc.yml"><img src="https://github.com/trpc-group/trpc-agent-go/actions/workflows/prc.yml/badge.svg" alt="Tests"></a>
  <a href="https://app.codecov.io/gh/trpc-group/trpc-agent-go/tree/main"><img src="https://codecov.io/gh/trpc-group/trpc-agent-go/branch/main/graph/badge.svg" alt="Coverage"></a>
  <a href="https://trpc-group.github.io/trpc-agent-go/"><img src="https://img.shields.io/badge/Docs-Website-blue.svg" alt="Documentation"></a>
</p>

  <hr />
</div>

**tRPC-Agent-Go is a Go framework for building production agent systems.**
It provides LLM agents, graph workflows, tool calling, session and memory
state, knowledge retrieval, agent self-evolution, evaluation, and OpenTelemetry
observability in one Go-native stack.

Use it when you want agent applications that fit Go services: concurrent,
observable, easy to deploy, and ready to integrate with A2A, AG-UI, and MCP.

**Why tRPC-Agent-Go?**

- **Go-Native Agent Runtime**: Streaming runners, context cancellation, and
  service-friendly APIs
- **GraphAgent**: Type-safe graph workflows with multi-conditional routing,
  functionally equivalent to LangGraph for Go
- **Multi-Agent Collaboration**: Chain, parallel, and cycle-based workflows
- **Rich Tool Ecosystem**: Function tools, MCP tools, web search, code
  execution, and custom services
- **Persistent State**: Session, memory, artifacts, and knowledge retrieval
- **Agent Skills**: Reusable `SKILL.md` workflows with safe execution
- **Agent Self-Evolution**: Hermes-style session reviews that extract, gate,
  and publish reusable `SKILL.md` workflows
- **Prompt Caching**: Automatic cost optimization with 90% savings on cached content
- **Evaluation & Benchmarks**: Eval sets + metrics to measure quality over time
- **Protocol Integration**: AG-UI for frontends, A2A for agent
  interoperability, and MCP for tools
- **Production Observability**: OpenTelemetry tracing, metrics, and Langfuse
  examples



## Use Cases

**Perfect for building:**

- **Customer Support Bots** - Intelligent agents that understand context and solve complex queries
- **Data Analysis Assistants** - Agents that query databases, generate reports, and provide insights
- **DevOps Automation** - Smart deployment, monitoring, and incident response systems
- **Business Process Automation** - Multi-step workflows with human-in-the-loop capabilities
- **Research & Knowledge Management** - RAG-powered agents for document analysis and Q&A



## Key Features

<table>
<tr>
<td width="50%" valign="top">



### Multi-Agent Orchestration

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

</td>
<td width="50%" valign="top">



### Advanced Memory System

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

</td>
</tr>
<tr>
<td valign="top">



### Rich Tool Integration

```go
// Any function becomes a tool
calculator := function.NewFunctionTool(
    calculate,
    function.WithName("calculator"),
    function.WithDescription("Math operations"))

// MCP protocol support
mcpTool := mcptool.New(serverConn)
```

</td>
<td valign="top">



### Production Observability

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

</td>
</tr>
<tr>
<td valign="top">



### Agent Skills

```go
// Skills are folders with a SKILL.md spec.
repo, _ := skill.NewFSRepository("./skills")

// Let the agent load and run skills on demand.
tools := []tool.Tool{
    skilltool.NewLoadTool(repo),
    skilltool.NewRunTool(repo, localexec.New()),
}
```

`NewFSRepository` also accepts an HTTP(S) URL (for example, a `.zip` or
`.tar.gz` archive). The payload is downloaded and cached locally (set
`SKILLS_CACHE_DIR` to override the cache location).

`NewFSRepository` also accepts multiple roots, which is useful for
combining shared skills with user-private skills. In a long-lived
process, call `repo.Refresh()` after installing, deleting, or renaming a
skill so the next turn sees the updated skill set.

If you wire Skills through `LLMAgent` with `llmagent.WithCodeExecutor(...)`,
consider also setting
`llmagent.WithEnableCodeExecutionResponseProcessor(false)` so Markdown fenced
code blocks embedded in assistant text do not auto-execute while `skill_run` is
enabled.

</td>
<td valign="top">



### Agent Self-Evolution

```go
repo, _ := skill.NewFSRepository("./managed_skills")
evo := evolution.NewService(reviewerModel,
    evolution.WithManagedSkillsDir("./managed_skills"),
    evolution.WithSkillRepository(repo))
defer evo.Close()

runner := runner.NewRunner("app", agent,
    runner.WithEvolutionService(evo))
```

Completed sessions can be reviewed asynchronously, promoted through quality
gates, and published back as managed Agent Skills for future turns.

</td>
</tr>
<tr>
<td colspan="2" valign="top">



### Evaluation & Benchmarks

```go
evaluator, _ := evaluation.New("app", runner, evaluation.WithNumRuns(3))
defer evaluator.Close()
result, _ := evaluator.Evaluate(ctx, "math-basic")
_ = result.OverallStatus
```

</td>
</tr>
</table>



## Documentation

Ready to dive into tRPC-Agent-Go? Our [documentation](https://trpc-group.github.io/trpc-agent-go/) covers everything from basic concepts to advanced techniques, helping you build powerful AI applications with confidence. Whether you're new to AI agents or an experienced developer, you'll find detailed guides, practical examples, and best practices to accelerate your development journey.



### Blog

These blog posts cover the framework overview, core capabilities, and engineering practices—read as needed:

- [A Go Agent Framework for Building Intelligent AI Applications](docs/mkdocs/en/blog/trpcagentgo.md)
- [GraphAgent Seamlessly Combines AI Workflows and Agents](docs/mkdocs/en/blog/graphagent.md)
- [Quickly Build AG-UI-Based Agent Services](docs/mkdocs/en/blog/agui.md)
- [A Go-Native Implementation of the Anthropic Agent Skills Specification](docs/mkdocs/en/blog/skill.md)
- [Building an Enterprise-Grade, Secure, and Controllable OpenClaw Runtime](docs/mkdocs/en/blog/openclaw.md)
- [A Complete Guide to AI Agent Automated Evaluation Paradigms and Engineering Practice](docs/mkdocs/en/blog/evaluation.md)
- [A Complete Guide to Automated Prompt Iteration and Engineering Practice for AI Agents](docs/mkdocs/en/blog/promptiter.md)



## Quick Start

![AG-UI report agent demo](docs/mkdocs/assets/gif/agui/report.gif)

The demo above shows a tRPC-Agent-Go service streaming agent events to an
AG-UI client while the agent plans, calls tools, and updates the interface.



### Prerequisites

- Go 1.21 or later
- LLM provider API key (OpenAI, DeepSeek, etc.)
- 5 minutes to build your first intelligent agent



### Run the Example

**Get started in 3 simple steps:**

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

**What you'll see:**

- **Interactive chat** with your AI agent
- **Real-time streaming** responses
- **Tool usage** (calculator + time tools)
- **Multi-turn conversations** with memory

Try asking: "What's the current time? Then calculate 15 \* 23 + 100"



### Basic Usage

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

... (truncated, 17904 more characters)

## go.mod

```
module trpc.group/trpc-go/trpc-agent-go

go 1.21

require (
	connectrpc.com/connect v1.18.1
	github.com/bmatcuk/doublestar/v4 v4.9.1
	github.com/bufbuild/protocompile v0.14.1
	github.com/creack/pty v1.1.24
	github.com/go-ego/gse v1.0.0
	github.com/gomutex/godocx v0.1.5
	github.com/gonfva/docxlib v0.0.0-20210517191039-d8f39cecf1ad
	github.com/google/go-cmp v0.6.0
	github.com/google/uuid v1.6.0
	github.com/hashicorp/go-multierror v1.1.1
	github.com/mattn/go-sqlite3 v1.14.32
	github.com/openai/openai-go v1.12.0
	github.com/panjf2000/ants/v2 v2.10.0
	github.com/santhosh-tekuri/jsonschema/v6 v6.0.2
	github.com/stretchr/testify v1.11.1
	github.com/tencentyun/cos-go-sdk-v5 v0.7.69
	github.com/yuin/goldmark v1.4.13
	go.opentelemetry.io/otel v1.29.0
	go.opentelemetry.io/otel/exporters/otlp/otlpmetric/otlpmetricgrpc v1.29.0
	go.opentelemetry.io/otel/exporters/otlp/otlpmetric/otlpmetrichttp v1.29.0
	go.opentelemetry.io/otel/exporters/otlp/otlptrace v1.29.0
	go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptracegrpc v1.29.0
	go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptracehttp v1.29.0
	go.opentelemetry.io/otel/metric v1.29.0
	go.opentelemetry.io/otel/sdk v1.29.0
	go.opentelemetry.io/otel/sdk/metric v1.29.0
	go.opentelemetry.io/otel/trace v1.29.0
	go.opentelemetry.io/proto/otlp v1.3.1
	go.uber.org/zap v1.27.0
	golang.org/x/net v0.34.0
	golang.org/x/sync v0.10.0
	golang.org/x/sys v0.30.0
	golang.org/x/text v0.21.0
	google.golang.org/grpc v1.65.0
	google.golang.org/protobuf v1.34.2
	gopkg.in/yaml.v3 v3.0.1
	trpc.group/trpc-go/trpc-a2a-go v0.2.6-0.20260721084546-18c8244d0acb
	trpc.group/trpc-go/trpc-mcp-go v0.0.10
)

require (
	github.com/cenkalti/backoff/v4 v4.3.0 // indirect
	github.com/clbanning/mxj v1.8.4 // indirect
	github.com/davecgh/go-spew v1.1.1 // indirect
	github.com/decred/dcrd/dcrec/secp256k1/v4 v4.4.0 // indirect
	github.com/getkin/kin-openapi v0.124.0 // indirect
	github.com/go-logr/logr v1.4.3 // indirect
	github.com/go-logr/stdr v1.2.2 // indirect
	github.com/go-openapi/jsonpointer v0.20.2 // indirect
	github.com/go-openapi/swag v0.22.8 // indirect
	github.com/goccy/go-json v0.10.3 // indirect
	github.com/golang-jwt/jwt/v5 v5.2.3 // indirect
	github.com/golang/glog v1.2.4 // indirect
	github.com/google/go-querystring v1.0.0 // indirect
	github.com/grpc-ecosystem/grpc-gateway/v2 v2.22.0 // indirect
	github.com/hashicorp/errwrap v1.1.0 // indirect
	github.com/invopop/yaml v0.2.0 // indirect
	github.com/josharian/intern v1.0.0 // indirect
	github.com/lestrrat-go/blackmagic v1.0.2 // indirect
	github.com/lestrrat-go/httpcc v1.0.1 // indirect
	github.com/lestrrat-go/httprc v1.0.6 // indirect
	github.com/lestrrat-go/iter v1.0.2 // indirect
	github.com/lestrrat-go/jwx/v2 v2.1.4 // indirect
	github.com/lestrrat-go/option v1.0.1 // indirect
	github.com/mailru/easyjson v0.9.0 // indirect
	github.com/mitchellh/mapstructure v1.5.0 // indirect
	github.com/mohae/deepcopy v0.0.0-20170929034955-c48cc78d4826 // indirect
	github.com/mozillazg/go-httpheader v0.2.1 // indirect
	github.com/perimeterx/marshmallow v1.1.5 // indirect
	github.com/pmezard/go-difflib v1.0.0 // indirect
	github.com/segmentio/asm v1.2.0 // indirect
	github.com/stretchr/objx v0.5.2 // indirect
	github.com/tidwall/gjson v1.14.4 // indirect
	github.com/tidwall/match v1.1.1 // indirect
	github.com/tidwall/pretty v1.2.1 // indirect
	github.com/tidwall/sjson v1.2.5 // indirect
	github.com/vcaesar/cedar v0.20.2 // indirect
	github.com/yosida95/uritemplate/v3 v3.0.2 // indirect
	go.uber.org/multierr v1.10.0 // indirect
	golang.org/x/crypto v0.32.0 // indirect
	golang.org/x/oauth2 v0.26.0 // indirect
	google.golang.org/genproto/googleapis/api v0.0.0-20240822170219-fc7c04adadcd // indirect
	google.golang.org/genproto/googleapis/rpc v0.0.0-20240822170219-fc7c04adadcd // indirect
	trpc.group/trpc-go/trpc-a2a-go/v2 v2.0.0-alpha.3.0.20260813112030-aed2c1f02f9c
)

```

## Top-level layout

- .coderabbit.yaml (~329 lines)
- .dockerignore (~9 lines)
- .github/ (dir, 37 files, ~4929 lines)
- .gitignore (~52 lines)
- .gitmodules (~4 lines)
- .golangci.yml (~36 lines)
- .resource/ (dir, 9 files, ~5 lines)
- .typos.toml (~42 lines)
- agent/ (dir, 191 files, ~99897 lines)
- AGENTS.md (~211 lines)
- artifact/ (dir, 17 files, ~4587 lines)
- benchmark/ (dir, 0 files, ~0 lines)
- CODE-OF-CONDUCT.md (~50 lines)
- codeexecutor/ (dir, 157 files, ~62320 lines)
- CONTRIBUTING.md (~299 lines)
- CONTRIBUTORS.md (~33 lines)
- docs/ (dir, 327 files, ~142476 lines)
- evaluation/ (dir, 308 files, ~72688 lines)
- event/ (dir, 7 files, ~2167 lines)
- evolution/ (dir, 41 files, ~18966 lines)
- examples/ (dir, 1160 files, ~196403 lines)
- go.mod (~90 lines)
- go.sum (~205 lines)
- graph/ (dir, 83 files, ~67923 lines)
- internal/ (dir, 299 files, ~129816 lines)
- knowledge/ (dir, 303 files, ~122630 lines)
- LICENSE (~202 lines)
- LICENSE.original (~65 lines)
- log/ (dir, 3 files, ~737 lines)
- memory/ (dir, 131 files, ~70359 lines)
- model/ (dir, 105 files, ~62347 lines)
- NOTICE (~5 lines)
- openclaw/ (dir, 434 files, ~206027 lines)
- planner/ (dir, 9 files, ~2557 lines)
- plugin/ (dir, 85 files, ~22639 lines)
- prompt/ (dir, 5 files, ~1151 lines)
- README.md (~845 lines)
- README.zh_CN.md (~793 lines)
- runner/ (dir, 44 files, ~32938 lines)
- server/ (dir, 128 files, ~73430 lines)
- session/ (dir, 239 files, ~128783 lines)
- skill/ (dir, 12 files, ~3804 lines)
- storage/ (dir, 73 files, ~14507 lines)
- team/ (dir, 11 files, ~6047 lines)
- telemetry/ (dir, 40 files, ~8731 lines)
- test/ (dir, 8 files, ~3374 lines)
- tool/ (dir, 244 files, ~102404 lines)

