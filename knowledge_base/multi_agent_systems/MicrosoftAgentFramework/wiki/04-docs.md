[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# docs
**In one sentence:** The `docs/` tree is the design-record plane for Agent Framework — FAQs, Architectural Decision Records (`decisions/`), language designs (`design/`), feature notes (`features/`), and cross-package specs (`specs/`).

## Key points
- `docs/` contributes 64 source files covering FAQs, ADRs, designs, features, and specs (chunks/05-docs.md:5).
- `docs/FAQS.md` explains nightly builds via GitHub Packages (`read:packages` PAT, SSO authorize `Microsoft`, `dotnet nuget add source ... https://nuget.pkg.github.com/microsoft/index.json`) (chunks/05-docs.md:11-25).
- ADRs are tracked by copying `docs/decisions/adr-template.md` to `NNNN-title-with-dashes.md` with initial `status: proposed`, short decider lists, good/neutral/bad per option, PR approval, and `accepted` on agreement (chunks/05-docs.md:8010-8024).
- ADR-0001 splits agent output into **Primary/Result** (response messages, confirmations) vs **Secondary/Progress** (tool activity, reasoning, handoffs, typing) plus complete-messages-when-streaming and long-running references (chunks/05-docs.md:82-111).
- ADR-0002 evaluates provider-tool integration (`RawRepresentationFactory` vs provider `AITool` types vs generic `M.E.AI.Abstractions` types) and proposes a hybrid: generic abstractions + provider types + raw-factory fallback (chunks/05-docs.md:245-316).
- ADR-0037 defines multi-source Agent Skills surfaced as `load_skill(skillName)`, `read_skill_resource(...)`, `run_skill_script(...)` over `AgentSkill` / `AgentSkillResource` / `AgentSkillScript` / `AgentSkillsSource` with file, inline, and class-backed variants (chunks/05-docs.md:7116-7199).
- ADR-0036 documents two structured-output paths (`ChatOptions.ResponseFormat` + `Deserialize<T>` vs generic `RunAsync<T>` + `Result`), noting `RunAsync<T>` lives on `ChatClientAgent` not `AIAgent` and is lost under decorators like `OpenTelemetryAgent` (chunks/05-docs.md:6836-6893).
- `docs/design/python-package-setup.md` sets flat tiered imports (`agent_framework` tier-0, `agent_framework.<component>` tier-1, `agent_framework.<vendor>` tier-2) with namespace subpackages and `pip install agent-framework[<extra>]` extras (chunks/05-docs.md:8168-8188).

---
## FAQS
Nightly `.NET` packages live under GitHub Packages (`chunks/05-docs.md:11-13`):

```powershell
dotnet nuget add source --username GITHUBUSERNAME --password GITHUBPERSONALACCESSTOKEN --store-password-in-clear-text --name GitHubMicrosoft "https://nuget.pkg.github.com/microsoft/index.json"
```

with manual `NuGet.Config` mapping `*nightly` to `GitHubMicrosoft`, e.g. `dotnet add package Microsoft.Agents.AI --version 0.0.1-nightly-250731.6-alpha` and floating `<PackageReference Include="Microsoft.Agents.AI" Version="*-*" />` (chunks/05-docs.md:27-60).

## Decisions (ADRs)
Process (`docs/decisions/README.md`, `adr-template.md`, `adr-short-template.md`) (chunks/05-docs.md:7999-8067):

- Copy template to `NNNN-title-with-dashes.md`, check PRs for sequence number.
- Initial `status: proposed`; `deciders` = GitHub IDs + EM/architect; `consulted`/`informed` tracked separately.
- Each option lists good/neutral/bad; detail goes in `More Information`.
- Deciders are required reviewers; `accepted` + date update on agreement; later changes via superseding ADR.

Selected records visible in this chunk (many files truncated in chunk excerpt — summaries below do not guess beyond excerpt text):

| ADR | Claim (verbatim gist) |
|---|---|
| `0001-agent-run-response.md` | Primary = result messages/confirmations; Secondary = tool activity, separate reasoning, handoffs, typing; nested agents bubble Primary only to save context (chunks/05-docs.md:82-119). |
| `0002-agent-tools.md` | Hybrid tool strategy (generic + provider-specific + raw fallback) (chunks/05-docs.md:311-316). |
| `0036-structured-output.md` | `ResponseFormat` passthrough cannot wrap primitives/arrays (`type: "object"` required); `RunAsync<T>` is convenient but compile-time-typed (chunks/05-docs.md:6886-6893). |
| `0037-agent-skills-design.md` (`status: proposed`, `2026-03-23`, `sergeymenshykh`) | Drivers: multi-source, uniform abstractions, custom executors, filtering, composition, custom sources (chunks/05-docs.md:7091-7110); `run_skill_script` hidden when no scripts exist (chunks/05-docs.md:7124). |
| `0010-ag-ui-support.md`, `0020-foundry-agent-type-naming.md`, `0021-provider-leading-clients.md`, `0040-isolate-python-lab-workspace.md`, `0041-handle-provider-invalidated-responses.md`, `0043-python-mcp-runtime-context.md` | Present as headers in chunk index (chunks/05-docs.md:1601, 3584, 3714, 7800, 7870, 7946); content not excerpted beyond headers in sampled ranges — not summarized here. |

Full ADR index in this chunk spans `0001`–`0043` plus `README.md` and two templates (chunks/05-docs.md:65-8161).

## Design
`docs/design/python-package-setup.md` — Python package design (chunks/05-docs.md:8161-8290):

- Tier-0 (`agent_framework`): agents/threads, tools (MCP/OpenAPI), types, context providers, logging, workflows, middleware, telemetry.
- Tier-1 (`agent_framework.<component>`): `vector_data`, `text_search`, `exceptions`, `evaluations`, `utils`, `observability`.
- Tier-2/vendor (`agent_framework.<vendor>`): e.g. `agent_framework.openai.OpenAIChatClient`; flat structure, `__init__.py` + `_files.py`, `__all__`, optional lazy loading; internals use relative imports (chunks/05-docs.md:8168-8173, 8215-8242).
- Connectors as namespace subpackages with independent lifecycle; main `pyproject.toml` `[project.optional-dependencies]` e.g. `google = ["agent-framework-google == 1.0.0"]`, install via `pip install agent-framework[google] --pre` (chunks/05-docs.md:8176-8188).
- Getting-started verbatim: `from agent_framework import Agent, ai_function`, `from agent_framework.openai import OpenAIChatClient`, `@ai_function(description=...)`, `Agent(name=..., model_client=..., tools=..., description=...)`, `await agent.run(...)` (chunks/05-docs.md:8191-8210).

## Features
- `features/vector-stores-and-embeddings/README.md`: ports SK vector/embedding abstractions to AF; `SupportsGetEmbeddings` + `BaseEmbeddingClient`, `SupportsVectorUpsert`/`SupportsVectorSearch` + `BaseVectorCollection`/`BaseVectorSearch`/`BaseVectorStore`, `Embedding`/`GeneratedEmbeddings` types, `search(search_type="vector"|"keyword_hybrid")`, `@vectorstoremodel`, `Filter`/`FilterGroup`/`Param`, `_in_memory.py` zero-dependency store, 13+ connectors (chunks/05-docs.md:9080-9126, 9149-9164).
- `features/code_act/{dotnet,python}-implementation.md`: CodeAct feature implementations for .NET and Python (headers at chunks/05-docs.md:8631, 8854); content not sampled — see chunk.
- `features/durable-agents/README.md` (10 lines) and `features/FIDES_IMPLEMENTATION_SUMMARY.md` (367 lines): present in index (chunks/05-docs.md:8364, 9063); content not sampled — see chunk.

## Specs
- `specs/001-foundry-sdk-alignment.md` (`status: accepted`, `2025-08-06`): Foundry SDK = thin autogenerated REST client; Agent Framework SDK = general-purpose orchestration; goal = frictionless combined use; adds `PersistentAgentsClient.GetAIAgentAsync(agentId, chatOptions?, ct)` / `CreateAIAgentAsync(model, name?, description?, instructions?, tools?, ...)` returning `ChatClientAgent` (chunks/05-docs.md:9259-9273, 9294-9374).
- `specs/004-python-function-calling-loop.md` (`status: proposed`): stable contract for `FunctionInvocationLayer.get_response(...)` in `agent_framework/_tools.py` (+ `_sessions.py`, serializers, hosting/UI); covers local execution, streaming aggregation, approval resume/replay, reasoning signatures, history persistence, error/middleware/loop-limit paths; changes must map scenario-matrix rows, update regressions, validate streaming + history, run core + affected packages with typing checks (chunks/05-docs.md:10296-10346).
- `specs/002-python-hosting-channels.md`, `specs/003-dotnet-hosting-protocol-helpers.md`, `specs/004-feature-usage-telemetry.md`, `specs/feature-usage-bit-registry.md`, `specs/spec-template.md`: present in index (chunks/05-docs.md:9519, 9777, 10026, 10519, 10709); content not sampled — see chunk.

Note: many embedded files are truncated in the chunk excerpt; only sections actually read above are summarized with citations.

**Covers:** docs/FAQS.md (nightlies); docs/decisions/ (ADR process + 0001 run-response, 0002 tools, 0036 structured-output, 0037 skills design; full 0001–0043 index); docs/design/python-package-setup.md (tiered package design); docs/features/ (vector-stores/embeddings, code_act, durable-agents, FIDES); docs/specs/ (001 Foundry alignment, 004 Python function-calling loop + remaining spec index)
