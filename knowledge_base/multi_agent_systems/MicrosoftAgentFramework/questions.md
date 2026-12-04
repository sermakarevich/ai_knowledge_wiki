---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---
> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Retrieval Practice: microsoft/agent-framework
### Q1. What is Microsoft Agent Framework built for, and when does its positioning say to use it?
> [!tip]- Answer
> Microsoft Agent Framework is an open multi-language framework for building production-grade agents and multi-agent workflows in .NET, Python, and Go. It targets teams moving from prototype to production with a consistent foundation for building, orchestrating, and operating agent systems. Use it when production operation needs orchestration beyond a single prompt, graph patterns such as sequential, concurrent, handoff, and group collaboration, plus durability, observability, governance, human-in-the-loop, and provider flexibility. See [[wiki/01-overview|Overview]].
### Q2. How do you install MAF and run the HaikuAgent quickstart, and how are samples organized?
> [!tip]- Answer
> Python installs with `pip install agent-framework` and .NET with `dotnet add package Microsoft.Agents.AI` plus Foundry packages, with auth via `az login` and per-sample environment variables. The Python quickstart builds `Agent(client=FoundryChatClient(...))` and calls `agent.run(...)`, while .NET builds `AIProjectClient.AsAIAgent(...)` and calls `agent.RunAsync(...)`. Both languages organize samples as `01-get-started`, `02-agents`, `03-workflows`, `04-hosting`, and `05-end-to-end`. See [[wiki/01-overview|Overview]].
### Q3. What are the core .NET agent abstractions and how do they relate to Microsoft.Extensions.AI?
> [!tip]- Answer
> The abstract base is `AIAgent` with `AgentSession` as the abstract conversation, and `ChatClientAgent` implements an agent over `IChatClient`. The message and tool vocabulary uses `ChatMessage`, `AIContent`, `AITool`/`AIFunction`, and `FunctionInvokingChatClient` for function invocation. These integrate with the external `Microsoft.Extensions.AI` and `Microsoft.Extensions.AI.Abstractions` packages. See [[wiki/02-dotnet|dotnet]].
### Q4. What are the standard .NET build and test commands, and how does the verify-samples tool check samples?
> [!tip]- Answer
> Standard commands run from `dotnet/` are `dotnet restore --tl:off`, `dotnet build --tl:off`, `dotnet test`, and `dotnet format`, with per-package build and `UnitTests` project selection for isolated changes. Only `UnitTests` run locally because `IntegrationTests` need external dependencies. The `verify-samples` tool runs `01-get-started`, `02-agents`, and `03-workflows` samples, verifying deterministic samples by string matching and LLM samples with a verifier agent. See [[wiki/02-dotnet|dotnet]].
### Q5. How is the Python monorepo structured, and what do the package lifecycle states mean?
> [!tip]- Answer
> The `python/` tree is a uv workspace where `agent-framework-core` holds agents, chat clients, tools, sessions, vector stores, and workflows, extended by provider, storage, protocol, and hosting packages. The root `agent-framework==1.21.0` pins `agent-framework-core[all]==1.21.0` and requires Python `>=3.10`. Lifecycle states in `PACKAGE_STATUS.md` mark `released` as stable, `beta` as prerelease, `alpha` as early development, and `deprecated` for the old `agent-framework-azure-ai` moved to foundry. See [[wiki/03-python|Python SDK]].
### Q6. How are Python orchestrations built, and how does hosting state stay separate from web-framework concerns?
> [!tip]- Answer
> Orchestrations use builder-constructed workflows such as `SequentialBuilder`, `ConcurrentBuilder`, `HandoffBuilder`, `GroupChatBuilder`, and `MagenticBuilder`, each ending in `.build()` to produce a `Workflow`. App-owned hosting state lives in `agent-framework-hosting` via `AgentState` holding the agent plus `SessionStore` and `WorkflowState` holding the workflow target plus `CheckpointStorage`. This keeps framework conversational and checkpoint state separate from web-framework routing and auth. See [[wiki/03-python|Python SDK]].
### Q7. What do ADR-0001, ADR-0002, ADR-0036, and ADR-0037 define?
> [!tip]- Answer
> ADR-0001 splits agent output into Primary/Result messages and confirmations versus Secondary/Progress activity such as tool calls, reasoning, handoffs, and typing. ADR-0002 proposes a hybrid tool strategy of generic abstractions plus provider-specific types with a raw-representation fallback. ADR-0036 documents two structured-output paths with `RunAsync<T>` living on `ChatClientAgent`, while ADR-0037 defines multi-source Agent Skills surfaced as `load_skill`, `read_skill_resource`, and `run_skill_script`. See [[wiki/04-docs|docs]].
### Q8. What does the tiered Python package design specify, and what do the specs and features cover?
> [!tip]- Answer
> The design sets flat tiered imports with tier-0 `agent_framework`, tier-1 `agent_framework.<component>`, and tier-2 vendor namespaces, installed via `pip install agent-framework[<extra>]` extras. Feature notes port vector-store and embedding abstractions with `BaseVectorCollection`, `BaseVectorSearch`, filters, and an in-memory store, alongside code-act and durable-agent notes. Specs define Foundry SDK alignment with `CreateAIAgentAsync`/`GetAIAgentAsync` returning `ChatClientAgent` and a proposed Python function-calling loop contract. See [[wiki/04-docs|docs]].
### Q9. How is a declarative Prompt agent defined in YAML across backends and tools?
> [!tip]- Answer
> Each agent is a single YAML file with `kind: Prompt`, `name`, `description`, `instructions`, plus `model`, `outputSchema`, and `tools` sections. The `model` block selects the backend with `id`, `provider`, `apiType` such as `Chat`, `Assistants`, or `Responses`, `options` like temperature, and `connection` with `=Env.*` references. Tools are declared inline as `kind: function` with bindings and JSON-schema parameters or `kind: mcp` with URL, approval mode, and allowed tools. See [[wiki/05-declarative-agents|declarative-agents]].
### Q10. How is a declarative Workflow defined in YAML and executed from code?
> [!tip]- Answer
> Each workflow is a single YAML file with `kind: Workflow` and a `trigger` of `kind: OnConversationStart`, loaded in code with `DeclarativeWorkflowBuilder.Build("Marketing.yaml", options)`. The body is an action list using `InvokeAzureAgent`, `ConditionGroup` with conditions, `GotoAction` with action IDs, `SetVariable` and `SetTextVariable`, `SendActivity`, `CreateConversation`, and `EndWorkflow` or `EndConversation`. Samples cover customer-support escalation, Magentic-style deep research, sequential marketing copy, math chat, and MCP docs research. See [[wiki/05-declarative-agents|declarative-agents]].
### Q11. What contribution contract and CI gates does `.github/` enforce?
> [!tip]- Answer
> Contribution intake uses four issue forms with blank issues disabled, path-driven `CODEOWNERS` reviewers, and `labeler.yml` routing for `python/**`, `dotnet/**`, and docs. The PR template requires motivation, description, linked issue, AI-assistance disclosure, and breaking-change acknowledgement, enforced by the pull-requests skill. Merges are gated by language CI including .NET build/test, Python tests with coverage threshold 85, API compatibility, CodeQL, and link checks, plus devflow fix-ci, review, triage, and merge-gatekeeper automation. See [[wiki/06-github|.github]].
### Q12. What hygiene, AI-contribution, security, and support rules do the top-level files set?
> [!tip]- Answer
> `.gitattributes` forces LF endings and UTF-8 encoding with lockfiles marked linguist-generated, while `.gitignore` excludes build artefacts, local secrets and state, and frontend outputs. `AI_CONTRIBUTIONS.md` requires disclosure of material AI assistance with human ownership and verification, banning bulk or fabricated PRs. `SECURITY.md` forbids public-issue reports and routes vulnerabilities to MSRC, `SUPPORT.md` routes help to GitHub Issues with Unified support limited to Azure AI usage, and `COMMUNITY.md` schedules Wednesday office hours. See [[wiki/07-top-level-files|Top-Level-Files]].
### Q13. What do the Python and .NET devcontainers provide?
> [!tip]- Answer
> The Python container named `Python 3` uses image `mcr.microsoft.com/devcontainers/python:3.14-bookworm` with uv, docker-in-docker, Azure CLI, and Copilot CLI features. It runs `postCreateCommand` `bash ./devsetup.sh` and sets the workspace folder to `/workspaces/agent-framework/python/` with Python and test-adapter extensions. The .NET container named `C# (.NET)` uses the dotnet image with Azure CLI, docker-in-docker, GitHub CLI, PowerShell, azd, dotnet 10.0 runtimes, and Copilot CLI, scoped to `/workspaces/agent-framework/dotnet/`. See [[wiki/08-devcontainer|.devcontainer]].
### Q14. What does the `go/` directory contain in this repository?
> [!tip]- Answer
> The `go/` component covers exactly one source file, `go/README.md`, headed `Microsoft Agent Framework for Go`. The four-line file contains no code, configuration, or API definitions. It states only that the Go implementation lives externally in the `microsoft/agent-framework-go` repository with its URL. See [[wiki/09-go|Go]].
### Q15. Would you recommend MAF with YAML declarative agents plus Python orchestration builders for a team that must version prompts in git and add multi-agent review, and why?
> [!tip]- Answer
> Yes, that combination fits best because YAML `kind: Prompt` and `kind: Workflow` files version cleanly in git and run without code changes, while Python `SequentialBuilder`, `GroupChatBuilder`, or `MagenticBuilder` add structured multi-agent review on top. It preserves provider flexibility and hosting state separation instead of hardcoding prompts or single-loop calls. A code-only or single-provider setup would give up versioning ease and orchestration reuse. See [[wiki/05-declarative-agents|declarative-agents]].
