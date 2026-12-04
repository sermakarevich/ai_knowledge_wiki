[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Overview
**In one sentence:** Microsoft Agent Framework is an open, multi-language framework for building production-grade AI agents and multi-agent workflows in .NET, Python, and Go (README.md:16).
## Key points
- MAF targets teams taking agents from prototype to production with a consistent foundation for building, orchestrating, and operating agent systems across Python, .NET and Go (README.md:18).
- MAF keeps architecture choices open and supports Foundry, Azure OpenAI, OpenAI, and GitHub Copilot SDK, with local and cloud hosting patterns (README.md:18).
- MAF is a fit for production agents needing orchestration beyond a single prompt, graph patterns (sequential, concurrent, handoff, group collaboration), durability, observability, governance, human-in-the-loop, and provider flexibility (README.md:39-44).
- MAF ships Python (`pip install agent-framework`) and .NET (`dotnet add package Microsoft.Agents.AI`) packages plus Foundry integration packages (README.md:79-95).
- MAF quickstarts build a `HaikuAgent` via Python `Agent(client=FoundryChatClient(...))` + `agent.run(...)` and .NET `AIProjectClient.AsAIAgent(...)` + `agent.RunAsync(...)` (README.md:131-165).
- MAF organizes samples as `01-get-started`, `02-agents`, `03-workflows`, `04-hosting`, `05-end-to-end` in both `python/samples/` and `dotnet/samples/` (README.md:170-187).
- MAF troubleshooting covers `az login` for Azure credential errors, API-key checks, `DefaultAzureCredential` vs `ManagedIdentityCredential` guidance, and per-sample env-var READMEs (README.md:201-211).
---
## Positioning and fit
MAF is "built for teams taking agents from prototype to production" providing "a consistent foundation for building, orchestrating, and operating agent systems across Python, .NET and Go" (README.md:18).

Use MAF if you (README.md:39-44):
- "are building agents and workflows you expect to run in production" (README.md:40)
- "need orchestration beyond a single prompt or stateless chat loop" (README.md:41)
- "want graph-based patterns such as sequential, concurrent, handoff, and group collaboration" (README.md:42)
- "care about durability, restartability, observability, governance, or human-in-the-loop control" (README.md:43)
- "need provider flexibility so your architecture can evolve without major rewrites" (README.md:44)

Go SDK pointer (README.md:21):
> "For the Go SDK, including its documentation, samples, contribution guidance, and issue tracker, visit [microsoft/agent-framework-go](https://github.com/microsoft/agent-framework-go/)."

## Key features
Features and sample paths verbatim from the chunk (README.md:51-71):

- **Python and C#/.NET Support**: "Full framework support for both Python and C#/.NET implementations with consistent APIs" — `[Python packages](./python/packages/) | [.NET source](./dotnet/src/)` (README.md:51-52)
- **Go Support**: "For the Go SDK ... visit [microsoft/agent-framework-go](https://github.com/microsoft/agent-framework-go/)" (README.md:53)
- **Multiple Agent Provider Support**: "Support for various LLM providers" — `[Python examples](./python/samples/02-agents/providers/) | [.NET examples](./dotnet/samples/02-agents/AgentProviders/)` (README.md:54-55)
- **Middleware**: "Flexible middleware system for request/response processing, exception handling, and custom pipelines" — `[Python middleware](./python/samples/02-agents/middleware/) | [.NET middleware](./dotnet/samples/02-agents/Agents/Agent_Step11_Middleware/)` (README.md:56-57)
- **Orchestration Patterns & Workflows**: "graph-based workflows supporting sequential, concurrent, handoff, and group collaboration patterns; includes checkpointing, streaming, human-in-the-loop, and time-travel" — `[Python workflows](./python/samples/03-workflows/) | [.NET workflows](./dotnet/samples/03-workflows/)` (README.md:58-59)
- **Foundry Hosted Agents (new)**: "Deploy and host your agents to Foundry-hosted infrastructure with just 2 additional lines of code" — `[Python samples](./python/samples/04-hosting/foundry-hosted-agents/) | [.NET samples](./dotnet/samples/04-hosting/FoundryHostedAgents/)` (README.md:60-61)
- **Observability**: "Built-in OpenTelemetry integration for distributed tracing, monitoring, and debugging" — `[Python observability](./python/samples/02-agents/observability/) | [.NET telemetry](./dotnet/samples/02-agents/AgentOpenTelemetry/)` (README.md:62-63)
- **Declarative Agents**: "Define agents using YAML for faster setup and versioning" — `[Declarative agent samples](./declarative-agents/)` (README.md:64-65)
- **Agent Skills**: "Build domain-specific knowledge bases from multiple sources—files, inline code, class libraries—for agents to discover and use" — `[Skills design](./docs/decisions/0037-agent-skills-design.md)` (README.md:66-67)
- **AF Labs**: "Experimental packages ... including benchmarking, reinforcement learning, and research initiatives" — `[Labs directory](./python/packages/lab/)` (README.md:68-69)
- **DevUI**: "Interactive developer UI for agent development, testing, and debugging workflows" (README.md:70-71)

## Installation
Verbatim commands (README.md:76-95):

Python (README.md:76-83):
```bash
pip install agent-framework


# It may take a minute on first install on Windows.
```

.NET (README.md:85-95):
```bash
dotnet add package Microsoft.Agents.AI


# For Foundry integration (used in the .NET quickstart below):
dotnet add package Microsoft.Agents.AI.Foundry
dotnet add package Azure.AI.Projects
dotnet add package Azure.Identity
```

## Learning resources
Verbatim links (README.md:101-106):

| Label | Target |
|---|---|
| Overview | `https://learn.microsoft.com/agent-framework/overview/agent-framework-overview` |
| Quick Start | `https://learn.microsoft.com/agent-framework/tutorials/quick-start` |
| Tutorials | `https://learn.microsoft.com/agent-framework/tutorials/overview` |
| User Guide | `https://learn.microsoft.com/en-us/agent-framework/user-guide/overview` |
| Migration from Semantic Kernel | `https://learn.microsoft.com/en-us/agent-framework/migration-guide/from-semantic-kernel` |
| Migration from AutoGen | `https://learn.microsoft.com/en-us/agent-framework/migration-guide/from-autogen` |

Blog: "Explore new MAF capabilities and real implementation patterns on the [official blog](https://devblogs.microsoft.com/agent-framework/)" (README.md:49).

## Quickstart
Basic Agent - Python: "Create a simple Azure Responses Agent that writes a haiku about the Microsoft Agent Framework" (README.md:114), auth via "`az login` to authenticate with Azure CLI" (README.md:119):

```python
import os
import asyncio
from agent_framework import Agent
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential


async def main():
    # Initialize a chat agent with Microsoft Foundry
    # the endpoint, deployment name, and api version can be set via environment variables
    # or they can be passed in directly to the FoundryChatClient constructor
    agent = Agent(
      client=FoundryChatClient(
          credential=AzureCliCredential(),
          # project_endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"],
          # model=os.environ["FOUNDRY_MODEL"],
      ),
      name="HaikuAgent",
      instructions="You are an upbeat assistant that writes beautifully.",
    )

    print(await agent.run("Write a haiku about Microsoft Agent Framework."))

if __name__ == "__main__":
    asyncio.run(main())
```
Exact parameter names: `client`, `credential`, `project_endpoint` (commented), `model` (commented), `name="HaikuAgent"`, `instructions`, `agent.run(...)` (README.md:131-144).

Basic Agent - .NET: "Create a simple Agent, using Microsoft Foundry that writes a haiku" (README.md:148):

```csharp
// This sample shows how to create and run a basic agent with AIProjectClient.AsAIAgent(...).

using Azure.AI.Projects;
using Azure.Identity;
using Microsoft.Agents.AI;

string endpoint = Environment.GetEnvironmentVariable("FOUNDRY_PROJECT_ENDPOINT") ?? throw new InvalidOperationException("FOUNDRY_PROJECT_ENDPOINT is not set.");
string deploymentName = Environment.GetEnvironmentVariable("FOUNDRY_MODEL") ?? "gpt-5.4-mini";

AIAgent agent =
    new AIProjectClient(new Uri(endpoint), new DefaultAzureCredential())
    .AsAIAgent(model: deploymentName, instructions: "You are an upbeat assistant that writes beautifully.", name: "HaikuAgent");

// Once you have the agent, you can invoke it like any other AIAgent.
Console.WriteLine(await agent.RunAsync("Write a haiku about Microsoft Agent Framework."));
```
Exact parameter names: `endpoint`, `deploymentName`, `model: deploymentName`, `instructions:`, `name: "HaikuAgent"`, `RunAsync(...)` (README.md:157-165).

## Sample map
Python (README.md:172-176):

| Sample | Description |
|---|---|
| `./python/samples/01-get-started` | "progressive tutorial from hello-world to workflows" |
| `./python/samples/02-agents` | "deep-dive samples by topic (tools, middleware, providers, etc.)" |
| `./python/samples/03-workflows` | "workflow creation and integration with agents" |
| `./python/samples/04-hosting` | "A2A, self-hosted protocol helpers, and Foundry hosted agents. Durable Task and Azure Functions samples are in the [Durable Agent Framework extension](https://github.com/microsoft/agent-framework-durable-extension/tree/main/python/samples)" |
| `./python/samples/05-end-to-end` | "full applications, evaluation, and demos" |

.NET (README.md:182-187):

| Sample | Description |
|---|---|
| `./dotnet/samples/01-get-started` | "progressive tutorial from hello agent to workflows" |
| `./dotnet/samples/02-agents/Agents` | "basic agent creation and tool usage" |
| `./dotnet/samples/02-agents/AgentProviders` | "samples showing different agent providers" |
| `./dotnet/samples/03-workflows` | "advanced multi-agent patterns and workflow orchestration" |
| `./dotnet/samples/04-hosting` | "A2A and Foundry hosted agents. Durable agent and workflow samples are in the [Durable Agent Framework extension](https://github.com/microsoft/agent-framework-durable-extension/tree/main/dotnet/samples)" |
| `./dotnet/samples/05-end-to-end` | "full applications and demos" |

## Auth, environment, and contributor pointers
Authentication table verbatim (README.md:201-204):

| Problem | Cause | Fix |
|---------|-------|-----|
| Authentication errors when using Azure credentials | Not signed in to Azure CLI | Run `az login` before starting your app |
| API key errors | Wrong or missing API key | Verify the key and ensure it's for the correct resource/provider |

Tip verbatim (README.md:206): "`DefaultAzureCredential` is convenient for development but in production, consider using a specific credential (e.g., `ManagedIdentityCredential`) to avoid latency issues, unintended credential probing, and potential security risks from fallback mechanisms."

Environment variables: "For environment variable configuration specific to each sample, refer to the README in the sample directory ([Python samples](./python/samples/) | [.NET samples](./dotnet/samples/))" (README.md:211).

Community (README.md:193-195): file a [GitHub issue](https://github.com/microsoft/agent-framework/issues) for bugs; star on GitHub; questions via [Discord](https://discord.gg/b5zjErwbQM) or [weekly office hours](./COMMUNITY.md#public-community-office-hours).

Contributor resources (README.md:217-222): `[Contributing Guide](./CONTRIBUTING.md)`, `[AI-Assisted Contributions Policy](./AI_CONTRIBUTIONS.md)`, `[Code of Conduct](./CODE_OF_CONDUCT.md)`, `[Python Development Guide](./python/DEV_SETUP.md)`, `[Design Documents](./docs/design)`, `[Architectural Decision Records](./docs/decisions)`.

## Top-level layout
Macro components listed in the chunk (README.md:224-233):

- `.devcontainer/` (README.md:226)
- `.github/` (README.md:227)
- `declarative-agents/` (README.md:228)
- `docs/` (README.md:229)
- `dotnet/` (README.md:230)
- `go/` (README.md:231)
- `python/` (README.md:232)
- `top-level-files/` (README.md:233)

No truncated files are noted in this chunk.

**Covers:** README.md (repo overview, positioning, features, install, quickstart, samples, auth, contributor links); top-level macro-component layout (`.devcontainer/`, `.github/`, `declarative-agents/`, `docs/`, `dotnet/`, `go/`, `python/`, `top-level-files/`)
