[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Docs
**In one sentence:** The `docs/` component holds the design specifications for the event-driven programming model and the DocFX/Markdown sources for the .NET documentation site.
## Key points
- The programming model is publish-subscribe where agents subscribe to events and can publish events plus use Memory, prompts, data sources, and skills (external APIs) (`docs/design/01 - Programming Model.md:13-14`).
- Every event is defined with the CloudEvents specification requiring `id`, `source`, and `type` context attributes with reverse-DNS namespaced types (`docs/design/01 - Programming Model.md:17-22`).
- Topics use a `TopicId` of (`type`, `source`) and agent instances use an `AgentId` of (`type`, `key`), with topic `type` matching `^[\w\-\.\:\=]+\Z` and agent `type` matching `^[\w\-\.]+\Z` (`docs/design/02 - Topics.md:63-77`).
- Subscriptions are a side-effect-free matcher `TopicId -> bool` plus mapper `TopicId -> AgentId`, and the runtime instantiates a missing agent when a mapped message arrives (`docs/design/02 - Topics.md:87-94`).
- The worker protocol splits worker lifetime into initialization (`RegisterAgentType(name: str)`), operation (`Event(...)`/`RpcRequest(...)` with `RpcResponse` and `RpcRequest.id` timeout), and termination (`docs/design/03 - Agent Worker Protocol.md:144-171`).
- Backend services are selectable as in-memory, Python-hosted in-memory bus plus registry, or Microsoft Orleans for distributed state, persistence, and cross-language communication (`docs/design/05 - Services.md:233-238`).
- The .NET site is built with `dotnet tool restore` plus `dotnet tool run docfx ../docs/dotnet/docfx.json --serve` and served at `http://localhost:8080` requiring dotnet 8.0+ (`docs/dotnet/README.md:287-300`).
---
## Design specs (`docs/design/`)
Programming model excerpt (`docs/design/01 - Programming Model.md:13-14`):

> The programming model is basically publish-subscribe. Agents subscribe to events they care about and also can publish events that other agents may care about.

Event-handler binding (`docs/design/01 - Programming Model.md:26`):

> Each agent has a set of event handlers, that are bound to a specific match against a CloudEvents *type*.

Built-in event types (`docs/design/01 - Programming Model.md:34-37`):

- *System Events* — starting/stopping agents, broadcast to all agents, other system-level events.
- *Insert other types here* (placeholder in source).

Topics and subscriptions (`docs/design/02 - Topics.md:53-59`, `85-90`):

> Topics are used as the primitive to manage which agents receive a given published message. Agents subscribe to topics.

| Concept | Definition in source |
|---|---|
| `TopicId` | `type` (static, reverse-DNS, `^[\w\-\.\:\=]+\Z`) + `source` (dynamic, SHOULD be URI) |
| `AgentId` | `type` (static, `^[\w\-\.]+\Z`) + `key` (instance key, SHOULD be URI), e.g. `GraphicDesigner:1234` |
| Subscription | Matcher `TopicId -> bool` + Mapper `TopicId -> AgentId`, MUST be side-effect free |

Well-known direct-message topics (`docs/design/02 - Topics.md:105-114`):

- `{AgentType}:` — general-purpose direct messages.
- `{AgentType}:rpc_request={RequesterAgentType}` — RPC requests.
- `{AgentType}:rpc_response={RequestId}` — RPC responses.
- `{AgentType}:error={RequestId}` — request errors.

Agent/topic ID constraints (`docs/design/04 - Agent and Topic ID Specs.md:189-222`):

| ID field | Type | Constraints | Examples |
|---|---|---|---|
| Agent `type` | `string` | UTF8, alphanumerics plus `_`, cannot start with number or contain spaces | `code_reviewer`, `WebSurfer`, `UserProxy` |
| Agent `key` | `string` | UTF8, ASCII 32–126 | `default`, memory address, UUID |
| Topic `type` | `string` | UTF8, alphanumerics plus `:`, `=`, `_`, cannot start with number or contain spaces | `GitHub_Issues` |
| Topic `source` | `string` | UTF8, ASCII 32–126 | `github.com/{repo_name}/issues/{issue_number}` |

Worker protocol flow (`docs/design/03 - Agent Worker Protocol.md:129-171`):

- Agent instances identified by `(namespace: str, name: str)`; `name` routes placement, service keeps name→workers map and active-id→worker directory.
- Initialization: open bi-directional channel, send zero or more `RegisterAgentType(name: str)`; open TODOs on extra metadata and worker unique id.
- Operation: on `Event(...)` process with no response; on `RpcRequest(...)` return `RpcResponse`; track outstanding `RpcRequest.id` promises with e.g. 30s timeout.
- Termination: worker closes connection; service de-registers worker and its agents.

Services (`docs/design/05 - Services.md:240-254`):

- `Worker` — hosts agents, client of Gateway.
- `Gateway` — RPC gateway, RPC bridge worker↔event bus, message session state.
- `Registry` — tracks `{agents:agent types}:{Subscription/Topics}` and handled events.
- `AgentState` — persistent agent state.
- `Routing` — delivers events by subscriptions+topics.
- Roadmap: lookup API, subscription management APIs, management APIs, scheduling/placement, discovery.

## .NET documentation site (`docs/dotnet/`)
Entry points:

- `docs/design/readme.md:260-262` points to `https://microsoft.github.io/autogen/dev/`.
- `docs/dotnet/index.md:875-927` presents Core (event-driven framework) and AgentChat (built on Core, "Coming soon") cards with `dotnet add package` snippets.
- `docs/dotnet/toc.yml:1079-1087` lists `Core → core/`, `API Reference → api/`, `Python⤴ → https://microsoft.github.io/autogen/`.
- `docs/dotnet/core/toc.yml:605-615` lists Overview, Installation, Tutorial, Differences from Python, Protobuf message types.

Build and install:

- Prerequisites: dotnet 8.0 or later (`docs/dotnet/README.md:287-289`).
- Serve: `dotnet tool restore` then `dotnet tool run docfx ../docs/dotnet/docfx.json --serve` (`docs/dotnet/README.md:295-297`).
- Core install (`docs/dotnet/core/installation.md:494-510`): `dotnet add package Microsoft.AutoGen.Contracts --version 0.4.0-dev.1` and `dotnet add package Microsoft.AutoGen.Core --version 0.4.0-dev.1`, or `NuGet\Install-Package` / `<PackageReference>` equivalents.
- `docs/dotnet/.gitignore:271-279` ignores `**/DROP/`, `**/TEMP/`, `**/packages/`, `**/bin/`, `**/obj/`, plus `_site/` and `api/`.

Minimal agent and app (`docs/dotnet/core/index.md:344-375`):

```csharp
public class MyAgent : BaseAgent, IHandle<MyMessage>
{
    public async ValueTask HandleAsync(MyMessage item, MessageContext context)
    {
        // ...logic here...
    }
}
```

```csharp
AgentsAppBuilder appBuilder = new AgentsAppBuilder()
    .UseInProcessRuntime(deliverToSelf: true)
    .AddAgent<HelloAgent>("HelloAgent");
var app = await appBuilder.BuildAsync();
await app.PublishMessageAsync(new NewMessageReceived
{
    Message = "Hello from .NET"
}, new TopicId("HelloTopic"));
await app.WaitForShutdownAsync();
```

Distributed runtime (`docs/dotnet/core/index.md:381-408`): add `Microsoft.AutoGen.Core.Grpc` for the client, `Microsoft.AutoGen.RuntimeGateway` + `Microsoft.AutoGen.AgentHost` for the backend; run via `dotnet run --project Microsoft.AutoGen.AgentHost` or `Grpc.Host.StartAsync(local: false, useGrpc: true)`; Aspire `Hello.AppHost` sample wires backend plus .NET and Python agents via `AGENT_HOST`, `STAY_ALIVE_ON_GOODBYE`, `GRPC_DNS_RESOLVER`.

Notable .NET behaviors:

- Publishing to a topic the sender subscribes to is not delivered to self by default; `Microsoft.AutoGen.Core.InProcessRuntime.DeliverToSelf = true` in the `TopicSubscription` attribute opts in (`docs/dotnet/core/differences-from-python.md:308-314`).
- Non-`InProcessRuntime` messages must be Protocol Buffers messages; `.proto` files use `Grpc.Tools` plus `<Protobuf Include="messages.proto" GrpcServices="Client;Server" ... />`, e.g. `message TextMessage { string Source = 1; string Content = 2; }` in package `HelloAgents` (`docs/dotnet/core/protobuf-message-types.md:544-577`).
- Tutorial builds `Modifier` (`IHandle<CountMessage>`, `[TypeSubscription("default")]`, `PublishMessageAsync(updateMessage, topic: new TopicId("default"))`) and `Checker` (uses `IHostApplicationLifetime` to stop at count 1) (`docs/dotnet/core/tutorial.md:625-770`).

DocFX config (`docs/dotnet/docfx.json:791-864`): metadata from `dotnet/src/Microsoft.AutoGen/{Core, Contracts, Core.Grpc, AgentHost, RuntimeGateway.Grpc, Extensions}` csproj files to `api` with `flattened` namespace and `samePage` member layout; build content `api/**.yml`, `core/**.md`, `toc.yml`; templates `default`, `modern`, `template`; `_appTitle`/`_appName` `AutoGen .NET`; search via `ExtractSearchIndex` and `_enableSearch: true`.

## Version switcher and templates
`docs/switcher.json:1092-1229` lists `dev (main)` plus stable/preferred `0.7.5 (stable)` down through `0.2` (0.7.x, 0.6.x, 0.5.x, 0.4.x entries). `docs/dotnet/template/public/main.js:1065-1073` exports a GitHub icon link to `https://github.com/microsoft/autogen`; `docs/dotnet/template/public/main.css:946-1060` defines navbar, theme, card, and tab styles. No chunk truncation was noted; all 20 files above are the complete evidence set.

**Covers:** `docs/design/01 - Programming Model.md`, `docs/design/02 - Topics.md`, `docs/design/03 - Agent Worker Protocol.md`, `docs/design/04 - Agent and Topic ID Specs.md`, `docs/design/05 - Services.md`, `docs/design/readme.md`, `docs/dotnet/.gitignore`, `docs/dotnet/README.md`, `docs/dotnet/core/differences-from-python.md`, `docs/dotnet/core/index.md`, `docs/dotnet/core/installation.md`, `docs/dotnet/core/protobuf-message-types.md`, `docs/dotnet/core/toc.yml`, `docs/dotnet/core/tutorial.md`, `docs/dotnet/docfx.json`, `docs/dotnet/index.md`, `docs/dotnet/template/public/main.css`, `docs/dotnet/template/public/main.js`, `docs/dotnet/toc.yml`, `docs/switcher.json`
