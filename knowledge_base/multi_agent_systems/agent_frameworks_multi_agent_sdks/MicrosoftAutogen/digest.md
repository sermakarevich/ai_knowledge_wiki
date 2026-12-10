> [[index|Wiki]] | [[summary|Summary]]
# microsoft/autogen — Digest
## 1. [[wiki/01-overview|Overview]]
**In one sentence:** AutoGen is a layered Python/.NET framework for building multi-agent AI applications, now in community-managed maintenance mode with new work directed to Microsoft Agent Framework.
## Key points
- AutoGen is defined as a framework for creating multi-agent AI applications that can act autonomously or work alongside humans (01-overview.md:24).
- AutoGen is in maintenance mode, will not receive new features or enhancements, and is community managed going forward (01-overview.md:29).
- New users are directed to start with Microsoft Agent Framework and existing users to migrate via the AutoGen to Microsoft Agent Framework migration guide (01-overview.md:31).
- AutoGen requires Python 3.10 or later and installs via `autogen-agentchat`, `autogen-ext[openai]`, and `autogenstudio` packages (01-overview.md:39-55).
- The framework uses a layered, extensible design where Core, AgentChat, and Extensions APIs build on lower layers with divided responsibilities (01-overview.md:209-212).
- Core API, AgentChat API, and Extensions API plus the AutoGen Studio GUI and AutoGen Bench suite form the framework and developer tools (01-overview.md:211-222).
- Magentic-One, built with AgentChat and Extensions APIs, is given as a state-of-the-art multi-agent team example handling web browsing, code execution, and file handling (01-overview.md:224).
- The repo macro structure spans `.azure/`, `.devcontainer/`, `.github/`, `docs/`, `dotnet/`, `protos/`, `python/`, and `top-level-files/` (01-overview.md:243-250).
## 2. [[wiki/02-python|Python]]
**In one sentence:** The `python/` tree is the main AutoGen implementation, organized as a single `uv` workspace with `autogen-core`, `autogen-agentchat`, `autogen-ext`, and `autogen-studio` packages plus benchmarks, samples, docs sources, and shared dev tooling.
## Key points
- The directory is a single `uv` workspace containing `packages/autogen-core`, `packages/autogen-agentchat`, `packages/autogen-ext`, and `packages/autogen-studio` (08-python.md:199-204).
- `autogen-core` provides the agent runtime, model, tool, workbench, memory, and tracing interfaces and reference implementations (08-python.md:201).
- `autogen-agentchat` provides single and multi-agent workflows (teams, chat agents) built on top of `autogen-core` (08-python.md:202).
- `autogen-ext` provides ecosystem integrations, e.g. `autogen-ext[openai]` provides the OpenAI model client (08-python.md:203).
- `autogen-studio` is the web-based IDE for building and running AutoGen agents, served as a FastAPI app with `ui --port/--appdir` launch flags (08-python.md:204, 08-python.md:81363-81400).
- Development runs on `uv sync --all-extras` plus `poe` tasks (`format`, `lint`, `test`, `mypy`, `pyright`, `docs-build`, `samples-code-check`, or all via `poe check`) (08-python.md:212-262).
- The tree also ships `agbench` benchmarking, `magentic-one-cli`, `autogen-test-utils`, `component-schema-gen`, a `pyautogen` shim, `samples/`, `templates/new-package/`, and the Sphinx docs site under `python/docs/` (08-python.md:17887-17920, 08-python.md:115539-116020, 08-python.md:3308-3360).
## 3. [[wiki/03-dotnet|Dotnet (.NET SDK)]]
**In one sentence:** The `dotnet/` tree is the full .NET port of AutoGen, with a legacy `AutoGen.*` conversable-agent stack plus a new event-driven `Microsoft.AutoGen.*` runtime, per-provider LLM agents, code execution, a source generator, samples, tests, and NuGet/MSBuild packaging.
## Key points
- Two package generations coexist: legacy `AutoGen.*` (AutoGen 0.2-derived, to be deprecated/ported) and new event-driven `Microsoft.AutoGen.*` whose APIs are not yet stable (`dotnet/README.md:1`).
- The legacy core abstraction is `IAgent.GenerateReplyAsync(messages, options, cancellationToken)` with `GenerateReplyOptions{Temperature, MaxToken, StopSequence, Functions, OutputSchema}` (`dotnet/src/AutoGen.Core/Agent/IAgent.cs:14`).
- Conversable agents (`AssistantAgent`, `UserProxyAgent` over `ConversableAgent`) add `systemMessage`, `HumanInputMode{NEVER, ALWAYS, AUTO}`, `functionMap`, and `ConversableAgentConfig{FunctionContracts, ConfigList, Temperature, Timeout}` (`dotnet/src/AutoGen/Agent/ConversableAgent.cs:29`, `dotnet/src/AutoGen/ConversableAgentConfig.cs:9`).
- Group chat in the legacy stack is `GroupChat(members, admin, initializeMessages, workflow)` picking `RolePlayOrchestrator`/`WorkflowOrchestrator`/`RoundRobinOrchestrator`, with `Graph`/`Transition` workflows and name-uniqueness validation (`dotnet/src/AutoGen.Core/GroupChat/GroupChat.cs:28`, `dotnet/src/AutoGen.Core/GroupChat/Graph.cs:16`).
- One LLM connector agent exists per backend (`OpenAI`, `OpenAI.V1`, `Anthropic`, `Mistral`, `Gemini`, `Ollama`, `AzureAIInference`, `LMStudio`, `SemanticKernel`), each an `IStreamingAgent` wrapping a native client plus a `*MessageConnector` middleware (`dotnet/src/AutoGen.OpenAI/Agent/OpenAIChatAgent.cs:41`, `dotnet/src/AutoGen.Anthropic/Agent/AnthropicClientAgent.cs:16`).
- Type-safe tool calling is built from `[Function]`-attributed methods into `FunctionContract{Name, Description, Parameters, ReturnType}` executed by `FunctionCallMiddleware`, with a Roslyn source generator emitting `*FunctionContract`/`*Wrapper` code (`dotnet/src/AutoGen.Core/Function/FunctionAttribute.cs:13`, `dotnet/src/AutoGen.Core/Middleware/FunctionCallMiddleware.cs:50`, `dotnet/src/AutoGen.SourceGenerator/README.md:1`).
- The new stack is address-based: `AgentId(Type, Key)` (`"type/key"`) sent through `IAgentRuntime.SendMessageAsync/PublishMessageAsync`, hosted in-process by `InProcessRuntime` or distributed via `GrpcAgentRuntime` + Orleans-backed `RuntimeGateway.Grpc` (`dotnet/src/Microsoft.AutoGen/Contracts/AgentId.cs:26`, `dotnet/src/Microsoft.AutoGen/Contracts/IAgentRuntime.cs:23`, `dotnet/src/Microsoft.AutoGen/Core/InProcessRuntime.cs:14`, `dotnet/src/Microsoft.AutoGen/Core.Grpc/GrpcAgentRuntime.cs:63`).
- Build/packaging is centralized MSBuild: `AutoGen.sln` projects, `Directory.Build.props` (`TreatWarningsAsErrors`, `IsPackable=false`, `TestTargetFrameworks=net8.0`), `Directory.Packages.props` central versions, `eng/MetaInfo.props` (`VersionPrefix=0.4.0`, `VersionPrefixForAutoGen0_2=0.2.3`), `nuget/nuget-package.props` (`IsPackable=true`), SDK pinned by `global.json` (`dotnet/Directory.Build.props:14`, `dotnet/eng/MetaInfo.props:5`, `dotnet/nuget/nuget-package.props:3`, `dotnet/global.json:3`).
## 4. [[wiki/04-protos|Protos]]
**In one sentence:** The `protos` component defines the cross-language Protobuf contracts — agent RPC messages plus CloudEvent envelopes — and the `AgentRpc` gRPC service used by workers and hosts.
## Key points
- Declares `package agents` with `option csharp_namespace = "Microsoft.AutoGen.Protobuf"` and imports `cloudevent.proto` and `google/protobuf/any.proto` (protos/agent_worker.proto:11-16).
- Models agent identity as `AgentId { string type = 1; string key = 2; }` and generic bytes as `Payload { data_type = 1; data_content_type = 2; data = 3; }` (protos/agent_worker.proto:19-28).
- Models RPC as `RpcRequest { request_id, source, target, method, payload, metadata }` and `RpcResponse { request_id, payload, error, metadata }` (protos/agent_worker.proto:30-44).
- Models pub/sub routing as `TypeSubscription { topic_type, agent_type }`, `TypePrefixSubscription { topic_type_prefix, agent_type }`, and `Subscription { id, oneof { typeSubscription, typePrefixSubscription } }` with `Add/Remove/GetSubscriptions` messages (protos/agent_worker.proto:53-88).
- Multiplexes the data plane in `message Message { oneof { RpcRequest request = 1; RpcResponse response = 2; CloudEvent cloudEvent = 3; } }` (protos/agent_worker.proto:90-96).
- Models state control as `SaveStateRequest/Response { agentId; state; error }`, `LoadStateRequest/Response { agentId; state; error }`, and `ControlMessage { rpc_id, destination, respond_to, google.protobuf.Any rpcMessage }` (protos/agent_worker.proto:98-133).
- Exposes `service AgentRpc` with bidirectional-streaming `OpenChannel` / `OpenControlChannel` plus unary `RegisterAgent`, `AddSubscription`, `RemoveSubscription`, `GetSubscriptions` (protos/agent_worker.proto:135-142).
- Defines `package io.cloudevents.v1` `CloudEvent { id, source, spec_version, type, attributes map, oneof { binary_data, text_data, proto_data } }` with seven-variant `CloudEventAttributeValue` (protos/cloudevent.proto:168-204).
## 5. [[wiki/05-docs|Docs]]
**In one sentence:** The `docs/` component holds the design specifications for the event-driven programming model and the DocFX/Markdown sources for the .NET documentation site.
## Key points
- The programming model is publish-subscribe where agents subscribe to events and can publish events plus use Memory, prompts, data sources, and skills (external APIs) (`docs/design/01 - Programming Model.md:13-14`).
- Every event is defined with the CloudEvents specification requiring `id`, `source`, and `type` context attributes with reverse-DNS namespaced types (`docs/design/01 - Programming Model.md:17-22`).
- Topics use a `TopicId` of (`type`, `source`) and agent instances use an `AgentId` of (`type`, `key`), with topic `type` matching `^[\w\-\.\:\=]+\Z` and agent `type` matching `^[\w\-\.]+\Z` (`docs/design/02 - Topics.md:63-77`).
- Subscriptions are a side-effect-free matcher `TopicId -> bool` plus mapper `TopicId -> AgentId`, and the runtime instantiates a missing agent when a mapped message arrives (`docs/design/02 - Topics.md:87-94`).
- The worker protocol splits worker lifetime into initialization (`RegisterAgentType(name: str)`), operation (`Event(...)`/`RpcRequest(...)` with `RpcResponse` and `RpcRequest.id` timeout), and termination (`docs/design/03 - Agent Worker Protocol.md:144-171`).
- Backend services are selectable as in-memory, Python-hosted in-memory bus plus registry, or Microsoft Orleans for distributed state, persistence, and cross-language communication (`docs/design/05 - Services.md:233-238`).
- The .NET site is built with `dotnet tool restore` plus `dotnet tool run docfx ../docs/dotnet/docfx.json --serve` and served at `http://localhost:8080` requiring dotnet 8.0+ (`docs/dotnet/README.md:287-300`).
## 6. [[wiki/06-top-level-files|Top-level Files]]
**In one sentence:** Repo-root files define text/line-ending/diff/LFS handling, ignored build/secret/test artifacts, Codecov project-status setting, MIT license terms, security/support routing, AutoGen 0.2-vs-0.4 FAQs, and Responsible-AI disclosures.
## Key points
- `.gitattributes` forces per-extension text/line-ending/diff rules and LFS handling for images plus `linguist-generated`/`linguist-documentation` overrides for protos and docs (09-top-level-files.md:9-104).
- `.gitignore` excludes Python, Node, .NET, docs, IDE, credential, cache, and test-output artifacts including `OAI_CONFIG_LIST`, `key_openai.txt`, `registry.json`, and `artifacts` (09-top-level-files.md:108-317).
- `codecov.yml` contains only a `coverage.status.project: off` setting, disabling Codecov project status checks (09-top-level-files.md:321-325).
- `FAQ.md` states AutoGen 0.4 is a ground-up async/distributed/cross-language rewrite and a breaking change, while 0.2 remains maintained and installed via `pip install autogen-agentchat~=0.2` (09-top-level-files.md:330-369).
- `LICENSE-CODE` is the MIT License copyrighted to Microsoft Corporation with `AS IS` no-warranty terms (09-top-level-files.md:427-448).
- `SECURITY.md` is the Microsoft Security Response Center block requiring private reports via MSRC or `secure@microsoft.com` and forbidding public GitHub issues for vulnerabilities (09-top-level-files.md:455-493).
- `SUPPORT.md` routes bugs/features to GitHub Issues, usage questions to GitHub Discussions, and limits support to those resources (09-top-level-files.md:499-516).
- `TRANSPARENCY_FAQS.md` declares AutoGen research-only, documents evaluation on six applications plus GAIA SOTA as of March 1 2024, and prescribes Docker execution, human-in-the-loop, agent modularity, and GPT-4o defaults for responsible use (09-top-level-files.md:523-578).
## 7. [[wiki/07-github|.github]]
**In one sentence:** The `.github` component defines all GitHub-side automation for microsoft/autogen — issue/PR templates, Copilot agent instructions, and CI/CD workflows for Python checks, .NET build/test/release, docs deploy, security scanning, and packaging.
## Key points
- Issue intake is form-based with `blank_issues_enabled: false`, forcing Bug Report, Doc Issue, or Maintainer Only templates and routing questions to Discussions (`.github/ISSUE_TEMPLATE/config.yml:1`, `.github/ISSUE_TEMPLATE/1-bug_report.yml:43-50`).
- The bug-report form requires package, library-version, model/provider, Python/`.NET`, and OS fields, with package options spanning `autogen-core`, `autogen-agentchat`, `autogen-ext`, `.NET Core`, Studio, Bench, Magentic One CLI, and V0.2 (`.github/ISSUE_TEMPLATE/1-bug_report.yml:71-84`).
- Pull requests must answer `Why are these changes needed?`, link `Related issue number`, and tick doc/test/auto-check boxes pointing at `CONTRIBUTING.md` (`.github/PULL_REQUEST_TEMPLATE.md:6-17`).
- `copilot-instructions.md` is the authoritative agent playbook: `uv`-only Python setup, dual .NET 8.0/9.0 runtimes, `poe`/`dotnet` validation commands, and explicit NEVER CANCEL timeouts (`.github/copilot-instructions.md:11-15`, `.github/copilot-instructions.md:143-164`).
- `checks.yml` gates `main`/`staging` pushes and PRs on format, lint, per-package `mypy`/`pyright`, per-package `test` plus gRPC and Windows `autogen-ext` tests, Codecov upload, docs/samples/markdown checks, and proto-drift detection (`.github/workflows/checks.yml:1-12`, `.github/workflows/checks.yml:50-76`, `.github/workflows/checks.yml:335-358`).
- `dotnet-build.yml` runs only when `dotnet/**`, `protos/**`, or workflow files change (via `dorny/paths-filter`), then does format-verify, Release build with `/p:SignAssembly=true`, `Category=UnitV1/UnitV2/GRPC` tests, coverage merge, plus integration, AOT-compatibility, OpenAI-gated, pack, and multi-feed publish jobs (`.github/workflows/dotnet-build.yml:24-42`, `.github/workflows/dotnet-build.yml:85-97`, `.github/workflows/dotnet-build.yml:191-208`).
- Docs, security, and release are separate workflows: `docs.yml` builds a per-tag version matrix (`dev`, `stable`, `0.4.x`–`0.7.x`) plus redirects, component schema, 0.2 site, and .NET `docfx`; `codeql.yml` scans `csharp`, `javascript-typescript`, and `python`; tagged/manual workflows publish `0.2.*` wheels and single Python packages to PyPI (`.github/workflows/docs.yml:21-46`, `.github/workflows/codeql.yml:8-15`, `.github/workflows/single-python-package.yml:1-15`).
## 8. [[wiki/08-azure|.azure]]
**In one sentence:** The `.azure` component defines the Azure DevOps 1ES build pipeline that builds, signs, and publishes the .NET `AutoGen.sln` NuGet packages on a daily schedule.
## Key points
- `.azure/pipelines/build.yaml` schedules a daily midnight build on `main` with `always: true`, including CodeQL on scheduled runs (`.azure/pipelines/build.yaml:9-15`).
- The entry pipeline delegates all work to the `build_test` stage via template `/.azure/pipelines/templates/build.yaml@self` (`.azure/pipelines/build.yaml:81-84`).
- It selects the 1ES pipeline template by project: `1ES.Unofficial.PipelineTemplate.yml` for `GitHub - PR Builds`, otherwise `1ES.Official.PipelineTemplate.yml` (`.azure/pipelines/build.yaml:69-72`).
- The build job builds `AutoGen.sln` with `DotNetCoreCLI@2` (`command: build`) and packs it with `dotnet pack --no-build --no-restore` (`.azure/pipelines/templates/build.yaml:211-215`, `.azure/pipelines/templates/build.yaml:301-305`).
- Publishing is conditional: pipeline artifacts, nightly feed `AGPublic/AutoGen-Nightly`, and external nuget.org publish are gated on `publish_artifacts`, `publish_nightly`, and `codesign + publish_nuget` respectively (`.azure/pipelines/templates/build.yaml:156-178`).
- ESRP code signing of `AutoGen*.dll` / `Microsoft.AutoGen.*.dll` and of `*.nupkg` is gated on `esrp_signing` (derived from `codesign`) using key codes `CP-230012` (Signtool) and `CP-401405` (NuGetSign) (`.azure/pipelines/templates/build.yaml:226-300`, `.azure/pipelines/templates/build.yaml:311-347`).
- `vars.yaml` fixes shared variables (`build_flags`, `solution`, `codesign_runtime`) and makes official builds CodeQL-enabled with `Codeql.SourceRoot: src` and TSA only on scheduled builds (`.azure/pipelines/templates/vars.yaml:355-384`).
## 9. [[wiki/09-devcontainer|.devcontainer]]
**In one sentence:** The `.devcontainer` component defines a reproducible Docker Compose–based VS Code dev container that provisions Python, .NET, Docker, Azure, and Git tooling and auto-bootstraps the repo on creation.
## Key points
- The base image is fixed to `mcr.microsoft.com/devcontainers/base:ubuntu`, a Debian/Ubuntu base, with only a commented-out optional `apt-get` stanza for extra OS packages (`.devcontainer/Dockerfile:2`).
- The container is launched via Docker Compose by selecting the `devcontainer` service from `docker-compose.yml` and mounting the workspace at `/workspaces/${localWorkspaceFolderBasename}` (`.devcontainer/devcontainer.json:4`).
- Docker-outside-of-Docker is enabled through the `ghcr.io/devcontainers/features/docker-outside-of-docker:1` feature with `moby: true`, `installDockerBuildx: true`, `version: latest`, and `dockerDashComposeVersion: none` (`.devcontainer/devcontainer.json:14`).
- The feature set installs both stacks side by side: `dotnet:2`, `python:1`, `azure-cli:1`, `git:1`, `dotnet-aspire-daily:1`, and `azure-dev/azd:0` (`.devcontainer/devcontainer.json:20`).
- Container creation always runs `bash .devcontainer/startup.sh` as `postCreateCommand` and connects as `remoteUser: root` (`.devcontainer/devcontainer.json:31`).
- The Compose service forwards the host Docker socket at `/var/run/docker.sock:/var/run/docker-host.sock`, mounts the repo via `../..:/workspaces:cached`, and keeps the container alive with `entrypoint: /usr/local/share/docker-init.sh` plus `command: sleep infinity` (`.devcontainer/docker-compose.yml:11`).
- The startup script bootstraps both runtimes with `dotnet workload update`, `dotnet dev-certs https --trust`, `pip install uv` plus `uv sync` inside `python/`, and appends the venv `PATH` to `~/.bashrc` (`.devcontainer/startup.sh:3`).
## The system in five moves
1. AutoGen presents itself as a layered multi-agent framework in maintenance mode with succession to Microsoft Agent Framework.
2. The Python workspace implements the layered runtime with Core messaging, AgentChat teams, Ext integrations, and Studio tooling.
3. The .NET tree mirrors that model with legacy conversable agents and a new event-driven address-based runtime, bridged by shared Protobuf contracts and design specs for topics, IDs, and worker protocols.
4. Repo-root policies, responsible-AI disclosures, and reproducible dev-container bootstrapping bound how the code may be built and used.
5. GitHub automation and the Azure 1ES pipeline verify, sign, and publish both stacks across versioned docs and package feeds.
