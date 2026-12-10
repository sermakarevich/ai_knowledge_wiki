> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# dotnet
**In one sentence:** The `dotnet/` tree is the .NET SDK of Agent Framework — `src/` agent abstractions, core agents, providers, workflows and hosting packages plus `samples/`, `tests/` and `eng/` build/verification tooling.
## Key points
- The solution is organized as `src/` source projects, `tests/` (`<Source-Code-Project>.UnitTests` or `.IntegrationTests`) and `samples/` sample projects, with `src/Shared` and `src/LegacySupport` files included by multiple projects (dotnet/.github/skills/project-structure/SKILL.md:370-393).
- Core agent types are `AIAgent` (abstract base), `AgentSession` (abstract conversation), `ChatClientAgent` (`AIAgent` over `IChatClient`), `FunctionInvokingChatClient`, `AITool`/`AIFunction`, `ChatMessage` and `AIContent`, integrating with external `Microsoft.Extensions.AI` / `Microsoft.Extensions.AI.Abstractions` (dotnet/AGENTS.md:1294-1307).
- Only `UnitTest` projects run locally because `IntegrationTests` require external dependencies (dotnet/.github/skills/build-and-test/SKILL.md:232).
- Standard commands run from `dotnet/` are `dotnet restore --tl:off`, `dotnet build --tl:off`, `dotnet test` and `dotnet format`, with per-package `dotnet build src/Microsoft.Agents.AI.<Package> --tl:off` and `dotnet test --project tests/Microsoft.Agents.AI.<Package>.UnitTests` for isolated changes (dotnet/.github/skills/build-and-test/SKILL.md:239-247).
- The quickstart builds an agent via `OpenAIClient(...).GetResponsesClient().AsAIAgent(model: deploymentName, name: "HaikuBot", instructions: "...")` and `await agent.RunAsync(...)`, reading `AZURE_OPENAI_ENDPOINT` / `AZURE_OPENAI_DEPLOYMENT_NAME` from the environment (dotnet/README.md:1636-1645).
- The release surface is the `agent-framework-release.slnf` project list (A2A, Abstractions, AgentHooks, Anthropic, GitHub.Copilot, Harness, AzureAI.Persistent, Foundry, Foundry.Hosting, CopilotStudio, CosmosNoSql, Declarative, DevUI, Hosting.*, LocalCodeAct, Mcp, Mem0, OpenAI, Purview, Tools.Shell, Valkey, Workflows.*, core AI, Aspire DevUI, Hyperlight) (dotnet/agent-framework-release.slnf:1820-1855).
- The `verify-samples` tool runs `01-get-started`, `02-agents` and `03-workflows` samples, verifying deterministic samples by string matching and LLM samples with an agent-framework verifier agent (dotnet/eng/verify-samples/Program.cs:3129-3131).
---
## Solution and build system
The `agent-framework-dotnet.slnx` solution groups `eng/verify-samples`, `01-get-started` (hello agent, tools, multi-turn, memory, workflow), `02-agents` (providers, step samples, Declarative, AGUI, skills, harness, DevUI), workflows, hosting and end-to-end samples (dotnet/agent-framework-dotnet.slnx:1676-1711). `New-FilteredSolution.ps1` generates filtered `.slnx` files; exact parameters (dotnet/eng/scripts/New-FilteredSolution.ps1:2100-2116):

```powershell
param(
    [Parameter(Mandatory)] [string]$Solution,
    [Parameter(Mandatory)] [string]$TargetFramework,
    [string]$Configuration = "Debug",
    [string]$TestProjectNameIncludeFilter,
    [string[]]$TestProjectNameExcludeFilter,
    [switch]$ExcludeSamples,
    [string]$OutputPath
)
```

It removes `samples/` projects when `-ExcludeSamples` is set, filters `*tests/*` projects by name pattern, and queries each remaining project's `TargetFrameworks` via `dotnet msbuild -getProperty:TargetFrameworks` (dotnet/eng/scripts/New-FilteredSolution.ps1:2135-2198).

Shared MSBuild defaults (dotnet/Directory.Build.props:1355-1366):

```xml
<RunAnalyzersDuringBuild>true</RunAnalyzersDuringBuild>
<EnableNETAnalyzers>true</EnableNETAnalyzers>
<AnalysisLevel>10.0-all</AnalysisLevel>
<GenerateDocumentationFile>true</GenerateDocumentationFile>
<LangVersion>latest</LangVersion>
<Nullable>enable</Nullable>
<NoWarn>$(NoWarn);NU5128;CS8002</NoWarn>
<TreatWarningsAsErrors>true</TreatWarningsAsErrors>
<TargetFrameworksCore>net10.0;net9.0;net8.0</TargetFrameworksCore>
<TargetFrameworks>$(TargetFrameworksCore);netstandard2.0;net472</TargetFrameworks>
```

| Config file | Key setting |
|---|---|
| `dotnet/Directory.Build.props:1363-1364` | `TargetFrameworksCore` = `net10.0;net9.0;net8.0`; `TargetFrameworks` adds `netstandard2.0;net472` |
| `dotnet/Directory.Packages.props:1451-1452` | `ManagePackageVersionsCentrally=true`, `CentralPackageTransitivePinningEnabled=true` |
| `dotnet/Directory.Build.targets:1435` | `DotnetFormatOnBuild` runs `dotnet format` only on Release, non-GHA, `net10.0` builds |
| `dotnet/global.json:4417-4421` | SDK `10.0.401`, `rollForward: minor`; test runner `Microsoft.Testing.Platform` |
| `dotnet/nuget/nuget-package.props:4460-4466` | `VersionPrefix=1.24.0`, RC/preview/released `PackageVersion` conditions; `IsPackable=true` |

Selected pinned versions (dotnet/Directory.Packages.props:1533-1582):

| Package | Version |
|---|---|
| `Microsoft.Extensions.AI` | `10.10.0` |
| `Microsoft.Extensions.AI.Abstractions` | `10.10.1` |
| `OpenAI` | `2.14.0` |
| `ModelContextProtocol` | `2.2.0` |
| `A2A` / `A2A.AspNetCore` | `1.0.0-preview2` |

## Core abstractions (`src/Microsoft.Agents.AI.Abstractions`)
`AIAgent` is "the abstract base class that all agents derive from" and `AgentSession` the abstract session base; `ChatClientAgent` uses `IChatClient`, with `FunctionInvokingChatClient`, `AITool`/`AIFunction`, `ChatMessage`, `AIContent` as the message/tool vocabulary (dotnet/AGENTS.md:1294-1302). The abstractions package ships per-TFM public-API baselines under `PublicAPI/{net10.0,net9.0,net8.0,net472,netstandard2.0}/PublicAPI.{Shipped,Unshipped}.txt` (chunk file list, e.g. dotnet file list: `src/Microsoft.Agents.AI.Abstractions/PublicAPI/net10.0/PublicAPI.Shipped.txt`).

## Core agents (`src/Microsoft.Agents.AI`)
`src/Microsoft.Agents.AI/` holds the `ChatClient/*` agent/decorator pipeline (`AIAgentChatClient`, `ChatClientAgent`, `ChatClientAgentOptions`, `ChatClientAgentSession`, approval/bypass/routing/history-persisting chat clients), `Compaction/*` strategies, `Evaluation/*`, `Harness/*` providers, `Memory/*`, plus `OpenTelemetryAgent`, `AIAgentBuilder`, `AgentExtensions` and function-invocation/middleware support (dotnet file list: `src/Microsoft.Agents.AI/ChatClient/*`, `src/Microsoft.Agents.AI/Compaction/*`, `src/Microsoft.Agents.AI/Evaluation/*`). Conventions: UTF-8-with-BOM for `dotnet format`, `// Copyright (c) Microsoft. All rights reserved.` header, XML docs on public APIs, `Async` suffix for `Task`/`ValueTask` methods, `sealed` private classes, `UPPER_SNAKE_CASE` env config, Arrange/Act/Assert tests with Moq (dotnet/AGENTS.md:1311-1318).

## Providers (`src/Microsoft.Agents.AI.*`)
Provider packages listed in the project-structure skill and release filter include OpenAI, Foundry (v2) / AzureAI.Persistent (legacy v1), Anthropic, A2A, plus CopilotStudio, GitHub.Copilot, CosmosNoSql, Mem0, Valkey, Purview, Mcp, LocalCodeAct, Hyperlight, Tools.Shell (dotnet/.github/skills/project-structure/SKILL.md:372-380; dotnet/agent-framework-release.slnf:1820-1855). Samples mirror this: `samples/02-agents/AgentProviders/{a2a,anthropic,azure,custom,dapr,github-copilot,google-gemini,ollama,onnx,openai}` (dotnet/agent-framework-dotnet.slnx:1690-1704). Minimal Foundry hello-agent excerpt (dotnet/samples/01-get-started/01_hello_agent/Program.cs:4610-4620):

```csharp
var endpoint = Environment.GetEnvironmentVariable("FOUNDRY_PROJECT_ENDPOINT") ?? throw new InvalidOperationException("FOUNDRY_PROJECT_ENDPOINT is not set.");
var model = Environment.GetEnvironmentVariable("FOUNDRY_MODEL") ?? "gpt-5.4-mini";
AIAgent agent = new AIProjectClient(new Uri(endpoint), new DefaultAzureCredential())
    .AsAIAgent(model: model, instructions: "You are good at telling jokes.", name: "Joker");
Console.WriteLine(await agent.RunAsync("Tell me a joke about a pirate."));
```

## Workflows (`src/Microsoft.Agents.AI.Workflows*`)
Workflow packages are `Workflows`, `Workflows.Generators`, `Workflows.Declarative`, `Workflows.Declarative.Foundry` and `Workflows.Declarative.Mcp` (dotnet/agent-framework-release.slnf:1848-1852). The `05_first_workflow` and `05-end-to-end/DevUIAspireIntegration` (AppHost, ServiceDefaults, EditorAgent, WriterAgent) samples show executor/agent composition and Aspire-hosted DevUI integration (dotnet/agent-framework-dotnet.slnx:1679-1710). Deterministic workflow verification uses exact markers such as `MustContain = ["UppercaseExecutor: HELLO, WORLD!", "ReverseTextExecutor: !DLROW ,OLLEH"]` (dotnet/eng/verify-samples/GetStartedSamples.cs:2782-2786) and checkpoint markers `Workflow completed with result:`, `Number of checkpoints created:` (dotnet/eng/verify-samples/WorkflowSamples.cs:4277-4296).

## Hosting (`src/Microsoft.Agents.AI.Hosting*`, `samples/04-hosting`)
Hosting packages are `Hosting`, `Hosting.A2A`, `Hosting.A2A.AspNetCore`, `Hosting.AGUI.AspNetCore`, `Hosting.AspNetCore`, `Hosting.AzureStorage` and `Hosting.OpenAI` (dotnet/agent-framework-release.slnf:1834-1840). Hosting samples cover "authentication, endpoint authorization, and caller isolation across hosting protocols" (dotnet/README.md:1653), and per-sample notes point at the shared `04-hosting/README.md` model including AG-UI vs A2A vs OpenAI differences (chunk line 5921: `See the [shared hosting guide](../../04-hosting/README.md) ... including differences between AG-UI, A2A, and OpenAI hosting`).

## Samples (`samples/`)
Step samples progress `Agent_Step01` (function tools with approvals) through `Agent_Step24` (multi-model routing), plus AgentSkills (file/code/class/mixed/DI/MCP/auto-approval), Harness (BuildYourOwnClaw, research, data, code-exec, loop), AGUI Steps 01–05, DevUI, A2A, RAG, OpenTelemetry and provider tracks (dotnet/agent-framework-dotnet.slnx:1714-1800). Sample project conventions: standalone project with matching directory/project names, `README.md`, solution entry, parent README reference; source order is copyright header, description comment, usings, main logic, bottom helpers, env-var config, no hardcoded secrets (dotnet/AGENTS.md:1331-1346).

## Verification tooling (`eng/verify-samples`, `eng/scripts`)
`SampleDefinition` exact properties (dotnet/eng/verify-samples/SampleDefinition.cs:3275-3340): `Name` (required), `ProjectPath` (required, relative to `dotnet/`), `RequiredEnvironmentVariables = []`, `OptionalEnvironmentVariables = []`, `SkipReason`, `MustContain = []`, `MustNotContain = []`, `IsDeterministic`, `ExpectedOutputDescription = []`, `Inputs = []`, `InputDelayMs = 2000`. CLI flags parsed in `VerifyOptions.Parse` (dotnet/eng/verify-samples/VerifyOptions.cs:4004-4015):

| Flag | Effect |
|---|---|
| `--category <01-get-started\|02-agents\|03-workflows>` | Select registered set from `s_sampleSets` (dotnet/eng/verify-samples/VerifyOptions.cs:3988-3994) |
| `--parallel <n>` | `MaxParallelism`, default `8` (dotnet/eng/verify-samples/VerifyOptions.cs:3957-4015) |
| `--log <path>` | Sequential log via `LogFileWriter` (dotnet/eng/verify-samples/Program.cs:3204-3208) |
| `--csv <path>` | `Sample,ProjectPath,Status,FailedChecks,Failures` summary (dotnet/eng/verify-samples/CsvResultWriter.cs:2727) |
| `--md <path>` | Markdown table plus collapsible AI-reasoning failure details (dotnet/eng/verify-samples/MarkdownResultWriter.cs:3054-3100) |
| `--build` | Build during `dotnet run` instead of `--no-build` (dotnet/eng/verify-samples/SampleRunner.cs:3393-3394) |
| positional names | Filter to named samples only (dotnet/eng/verify-samples/VerifyOptions.cs:4017-4044) |

`SampleRunner` executes `run {(build ? "" : "--no-build")} --framework net10.0` with optional delayed stdin lines, a linked-timeout kill, and captured stdout/stderr/exit code (dotnet/eng/verify-samples/SampleRunner.cs:3393-3486). `VerificationOrchestrator` skips on `SkipReason` or missing required/optional env vars, runs up to `maxParallelism` samples concurrently, then verifies exit code, `MustContain`/`MustNotContain` substrings and AI expectations (dotnet/eng/verify-samples/VerificationOrchestrator.cs:3758-3821; dotnet/eng/verify-samples/SampleVerifier.cs:3521-3567). PR rules require draft PRs, the repo PR template headings (`Motivation & Context`, `Description & Review Guide`, `Related Issue`, `AI Assistance`, `Contribution Checklist`), no ad-hoc sections, and a plan-first flow for review comments (reply to all, resolve completed threads) (dotnet/.github/skills/pull-requests/SKILL.md:412-501).

Note on truncation: the chunk elides long excerpts with `... (truncated, N more characters)` (389 markers); contents beyond the visible excerpt were not used. Notable cut files include `dotnet/.editorconfig:221`, `dotnet/Directory.Packages.props:1616`, `dotnet/agent-framework-dotnet.slnx:1810`, `dotnet/eng/verify-samples/AgentsSamples.cs:2598`, `dotnet/eng/verify-samples/WorkflowSamples.cs:4382`, `dotnet/src/Microsoft.Agents.AI/ChatClient/ChatClientAgent.cs:80937`, `dotnet/src/Microsoft.Agents.AI/Harness/ToolApproval/ToolApprovalAgent.cs:93177`, plus many long sample `Program.cs` files and `PublicAPI.Shipped.txt` baselines — claims above cite only the visible portions.

**Covers:** `dotnet/AGENTS.md`, `dotnet/README.md`, `dotnet/.github/skills/`, `dotnet/Directory.Build.props`, `dotnet/Directory.Build.targets`, `dotnet/Directory.Packages.props`, `dotnet/global.json`, `dotnet/nuget/`, `dotnet/agent-framework-dotnet.slnx`, `dotnet/agent-framework-release.slnf`, `dotnet/agent-framework-src-and-tests.slnf`, `dotnet/eng/MSBuild/`, `dotnet/eng/scripts/`, `dotnet/eng/verify-samples/`, `dotnet/src/Microsoft.Agents.AI.Abstractions/`, `dotnet/src/Microsoft.Agents.AI/`, `dotnet/src/Microsoft.Agents.AI.Workflows*/`, `dotnet/src/Microsoft.Agents.AI.Hosting*/`, provider packages (`OpenAI`, `Anthropic`, `Foundry`, `AzureAI.Persistent`, `A2A`, `Mcp`, `CopilotStudio`, `GitHub.Copilot`, `Mem0`, `Valkey`, `CosmosNoSql`, `Purview`, `Declarative`, `DevUI`, `Harness`, `LocalCodeAct`, `Hyperlight`, `Tools.Shell`), `dotnet/samples/`, `dotnet/tests/` (via solution filters)
