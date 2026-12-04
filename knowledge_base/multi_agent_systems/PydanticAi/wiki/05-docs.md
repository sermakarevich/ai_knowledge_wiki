[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# docs
**In one sentence:** `docs/` is the published Pydantic AI documentation corpus — task guides, provider setup pages, and MkDocs API stubs — that tells one story from `index.md` through agents, tools, models, and integrations.
## Key points
- `docs/` holds 332 source files spanning guides (`agent.md`, `tools.md`, `output.md`), capability pages, per-provider `models/` setup guides, `api/` MkDocs stubs, and `harness/`, `realtime/`, `evals/`, `graph/`, `mcp/`, `ui/` tracks (docs/navigation.yml (chunk:36554)).
- The front door `docs/index.md` frames Pydantic AI as "typed agent loop with every model a string swap away" running behind web frontends, terminals, voice calls, durable queues, GitHub Actions, or plain `run()` calls (docs/index.md (chunk:30264)).
- Authoring rules in `docs/AGENTS.md` require reference-style API links `[ElementName][module.path.ElementName]`, admonitions over blockquotes, provider-agnostic general guides with provider detail in `docs/models/{provider}.md`, and executable examples unless external services intervene (docs/AGENTS.md (chunk:17)).
- Core agent behavior is documented in `docs/agent.md` (five run methods `run`/`run_sync`/`run_stream`/`run_stream_events`/`iter`), `docs/agent-spec.md` (`Agent.from_file`/`Agent.from_spec` with `AgentSpec`), plus `dependencies.md`, `tools.md`, `toolsets.md`, `output.md`, and `message-history.md` (docs/agent.md (chunk:261), docs/agent-spec.md (chunk:58)).
- Reusable behavior is documented as capabilities in `docs/capabilities/overview.md` (`capabilities=` bundles tools, hooks, instructions, settings, models) with per-capability pages for caching, compaction, thinking, MCP, web search/fetch, and custom-capability subclassing of `AbstractCapability` (docs/capabilities/overview.md (chunk:2898), docs/capabilities/custom.md (chunk:2130)).
- Model selection uses `<provider>:<model>` strings (e.g. `openai:`, `anthropic:`, `google:`, `bedrock:`, `gateway/<provider>:`) with one setup page per provider under `docs/models/` and a directory table in `docs/models/overview.md` (docs/models/overview.md (chunk:35134)).
- `docs/api/` is MkDocs `:::` stubs (one per module, e.g. `::: pydantic_ai.agent`, `::: pydantic_ai.models.function`) with setup cross-links to `docs/models/`, while `docs/navigation.yml` is the canonical sidebar/slug/alias map (docs/api/agent.md (chunk:462), docs/api/models/function.md (chunk:830), docs/navigation.yml (chunk:36554)).
---
## Front door and authoring rules
`docs/.cursor/rules.mdc` (chunk:6), `docs/AGENTS.md` (chunk:17), `docs/index.md` (chunk:30264), `docs/install.md` (chunk:30711), `docs/coding-agent-skills.md` (chunk:4143):

```
Always reference the python code in the docs e.g. `ModelSettings` should link to [`ModelSettings`][pydantic_ai.settings.ModelSettings].
```

Authoring rules verbatim (chunk:17):

- Use reference-style links `[ElementName][module.path.ElementName]`; write project name as `Pydantic AI`.
- Use admonitions (`!!! note`, `!!! warning`), not blockquotes or GitHub alerts.
- Keep provider-specific config in `docs/models/{provider}.md` and `docs/api/models/{provider}.md`.
- Keep examples executable unless they need external services/credentials; put exclusions on the fence (`{test="skip" lint="skip"}`); render in unified-docs preview before merging.
- `docs/index.md` vs `README.md` stay synchronized: relative links/tabs/annotations vs absolute links/`###` sections/plain `#` comments; README exclusions live in `tests/test_examples.py`.

Front-door claim (chunk:30264):

> **Pydantic AI** is the Python AI SDK: a typed, extensible agent loop with every model a string swap away.

Install entry points (chunk:30711):

```bash
pip/uv-add pydantic-ai
pip/uv-add "pydantic-ai-slim[openai]"
pip/uv-add "pydantic-ai[examples]"
```

Requires Python 3.11+; full `pydantic-ai` pulls OpenAI/Anthropic/Google plus CLI, MCP, Evals, Web UI, Logfire; other providers via extras e.g. `pydantic-ai[bedrock,temporal]` (chunk:30711).

## Core agent guides
`docs/agent.md` (chunk:261), `docs/agent-spec.md` (chunk:58), `docs/dependencies.md` (chunk:5325), `docs/tools.md` (chunk:40839), `docs/tools-advanced.md` (chunk:40615), `docs/toolsets.md` (chunk:41114), `docs/output.md` (chunk:36938), `docs/message-history.md` (chunk:31588), `docs/input.md` (chunk:30496):

Five run methods (chunk:261):

1. `agent.run()` — async, returns `RunResult`
2. `agent.run_sync()` — sync wrapper via `loop.run_until_complete(self.run())`
3. `agent.run_stream()` / `run_stream_sync()` — async/sync context managers yielding `StreamedRunResult`
4. `agent.run_stream_events()` — yields `AgentStreamEvent`s ending with `AgentRunResultEvent`
5. `agent.iter()` — returns `AgentRun`, async iterable over graph nodes

Agent container components table in-chunk (chunk:261):

| Component | Description |
|---|---|
| Instructions | developer instructions for the LLM |
| Function tools / toolsets | `tools.md`, `toolsets.md` functions the LLM may call |
| Structured output type | `output.md` datatype the LLM must return |
| Dependency type constraint | `dependencies.md` types for instructions/tools/output functions |
| LLM model | default model, overridable per run |
| Model Settings | default settings, overridable per run |
| Capabilities | reusable bundles extending behavior |

Declarative specs (chunk:58):

```yaml {title="agent.yaml" test="skip"}
model: anthropic:claude-opus-4-6
instructions: You are a helpful research assistant.
model_settings:
  max_tokens: 8192
capabilities:
  - WebSearch:
      local: duckduckgo
```

```python
agent = Agent.from_file('agent.yaml')
agent = Agent.from_spec({'model': 'anthropic:claude-opus-4-6', 'instructions': '...', 'capabilities': [{'WebSearch': {'local': 'duckduckgo'}}]}, deps_type=UserContext)
```

Merge rules: scalar fields (`model`, `name`, `end_strategy`, `retries`) override; `instructions`/`capabilities` merge (spec first); `model_settings` merges additively; `output_type` beats spec `output_schema` (chunk:58).

`AgentSpec` reference fields (chunk:58):

| Field | Type |
|---|---|
| `model` | `str \| None` |
| `name` | `str \| None` |
| `description` | `str \| None` (templates supported) |
| `instructions` | `str \| list[str] \| None` (templates supported) |
| `model_settings` | `dict \| None` |
| `capabilities` | `list` |
| `deps_schema` | `dict \| None` (validates `{{variable}}` names only) |
| `output_schema` | `dict \| None` (builds `StructuredDict`, not runtime-validated) |
| `retries` | `int \| AgentRetries \| None` |
| `end_strategy` | `'early' \| 'graceful' \| 'exhaustive'` |
| `tool_timeout` | `float \| None` |
| `instrument` | `bool \| None` |
| `metadata` | `dict \| None` |

Tool registration (chunk:40839): `@agent.tool` (needs `RunContext`), `@agent.tool_plain` (no context), `tools=[...]` (`Tool(fn)` or plain functions); advanced collections via `toolsets=[...]` (MCP, third-party) gathered into one combined toolset. Message history accessors: `all_messages()` / `all_messages_json()`, `new_messages()` / `new_messages_json()` on `RunResult`/`StreamedRunResult` (chunk:31588).

## Capabilities guides
`docs/capabilities/overview.md` (chunk:2898), `docs/capabilities/custom.md` (chunk:2130), `caching.md` (chunk:1952), `compaction.md` (chunk:2084), `thinking.md` (chunk:3414), `on-demand.md` (chunk:2758), plus `handle-deferred-tool-calls.md`, `image-generation.md`, `include-tool-return-schemas.md`, `instrumentation.md`, `mcp.md`, `prefix-tools.md`, `prepare-tools.md`, `process-event-stream.md`, `process-history.md`, `raise-content-filter-error.md`, `reinject-system-prompt.md`, `resolve-model-id.md`, `select-model.md`, `set-tool-metadata.md`, `third-party.md`, `thread-executor.md`, `tool-search.md`, `web-fetch.md`, `web-search.md`, `x-search.md` (chunk:2367-3728):

> A capability is a reusable, composable unit of agent behavior ... pass it via the `capabilities` parameter. (chunk:2898)

Capability provides (chunk:2898): Tools (toolsets/native tools), lifecycle hooks, instructions (static/dynamic), model settings (static/per-step), models (static/adaptive selection). Custom capabilities subclass `AbstractCapability` with config methods re-run at run setup when `for_run` returns a replacement, plus per-run `get_wrapper_toolset`; shared metadata `id`/`description`/`defer_loading` (deferred requires stable `id`) (chunk:2130).

Caching entry (chunk:1952):

```python
agent = Agent('anthropic:claude-opus-5-5', capabilities=[Caching()])
agent = Agent('anthropic:claude-opus-5-5', capabilities=[Caching(messages=False)])
```

`Caching.retention` accepts `True` (default), `False`, `'5m'`/`'30m'`/`'1h'` snapped to provider tiers; equivalent `model_settings={'cache': True}` / `{'cache': {'retention': '1h', 'messages': False}}` (chunk:1952). Compaction levels: provider-native (`OpenAICompaction`, `AnthropicCompaction`), model-agnostic history editing via `ProcessHistory` capability checking `ctx.context_window_used`, Harness menu (`TieredCompaction`) (chunk:2084).

## Models and providers guides
`docs/models/overview.md` (chunk:35134), `docs/models/anthropic.md` (chunk:32002), `bedrock.md` (chunk:32360), `openai.md` (chunk:34684), `google.md` (chunk:33829), `decision.md` (chunk:33155), `compatible-apis.md` (chunk:32728), plus `azure.md`, `cerebras.md`, `cohere.md`, `crusoe.md`, `deepseek.md`, `github-copilot.md`, `google-cloud.md`, `groq.md`, `huggingface.md`, `mistral.md`, `moonshotai.md`, `ollama.md`, `openai-codex.md`, `openrouter.md`, `snowflake.md`, `system-one.md`, `typesafe.md`, `xai.md`, `zai.md` (chunk:32231-36000):

| Provider and setup | Service | Model selection |
|---|---|---|
| Gateway | Gateway | `gateway/<provider>:` |
| OpenAI | Model developer | `openai:`, `openai-chat:`, `openai-responses:` |
| Anthropic | Model developer | `anthropic:` |
| Google / Gemini API | Model developer | `google:` |
| AWS Bedrock | Cloud platform | `bedrock:`, `bedrock-mantle:` |
| Azure / Foundry | Cloud platform | `azure:`, `azure-responses:` |
| Decision APIs | Decision models | `openai-decisions:`, `system-one:`, `typesafe:` |

Pass `<provider>:<model>` to `Agent`; some routes need explicit model/client; Gateway uses one key `PYDANTIC_AI_GATEWAY_API_KEY` with `gateway/` prefix e.g. `Agent('gateway/anthropic:claude-fable-5-1')` (chunk:35134, chunk:16268).

## API reference stubs (`docs/api/`)
`docs/api/agent.md` (chunk:462), `capabilities.md` (chunk:494), `messages.md` (chunk:669), `models/base.md` (chunk:723), `models/function.md` (chunk:830), `models/test.md` (chunk:1096), `providers.md` (chunk:1247), `profiles.md` (chunk:1201), `realtime.md` (chunk:1611), `settings.md` (chunk:1809), `tools.md` (chunk:1833), `toolsets.md` (chunk:1850), `workspaces.md` (chunk:1917), plus per-provider `models/*.md`, `realtime/*.md`, `pydantic_evals/*.md`, `pydantic_graph/*.md`, `ui/*.md` (chunk:502-1905):

```md
# `pydantic_ai.agent`
::: pydantic_ai.agent
    options:
        members:
            - Agent
            - AbstractAgent
            - WrapperAgent
            - AgentRun
            - AgentSpec
```

`docs/api/agent.md` lists `Agent`, `AbstractAgent`, `WrapperAgent`, `AgentRetries`, `AgentRealtime`, `AgentRun`, `AgentRunResult`, `EndStrategy`, `AgentSpec`, `AgentInstructions`, plus `CancellationToken` (chunk:462). Per-model pages link setup (`For details ... see [model configuration for X](../../models/x.md)`) then a single `:::` directive (chunk:711-1159). `docs/api/realtime.md` documents the session flow `RealtimeModel.connect()` → `RealtimeConnection` → `RealtimeSession` with `send`/`stream_audio`/`stream_transcripts`/`wait_for_reply` views (chunk:1611).

## Evals, graph, MCP, realtime, UI
`docs/evals.md` (chunk:14320), `docs/evals/core-concepts.md` (chunk:7221), `docs/graph.md` (chunk:18671), `docs/graph/builder/*.md` (chunk:16622-18225), `docs/mcp/client.md` (chunk:31091), `docs/mcp/server.md` (chunk:31410), `docs/realtime/overview.md` (chunk:39102), `docs/ui/ag-ui.md` (chunk:41464), `docs/ui/vercel-ai.md` (chunk:41841), `docs/ui/overview.md` (chunk:41677):

- Evals: code-first `Dataset`/`Case`/`Evaluator`/`ReportEvaluator`/experiment/`EvaluationReport`; grades final outputs and tool-call trajectories, plus online evaluation on live traffic (chunk:14320, chunk:7221).
- Graph: typed control flow in separate `pydantic-graph` package with builder pages for decisions, joins, parallel, steps (chunk:18671).
- MCP: client (`toolsets` from MCP servers) and server pages plus `overview.md` (chunk:31091).
- Realtime: live speech-to-speech over one persistent connection reusing text-agent tools/dependencies/instructions/history/capabilities/usage-limits/Logfire across five providers; call becomes message history handable to `Agent.run()` (chunk:39102).
- UI adapters: `VercelAIAdapter` transforming `Agent.run_stream_events()` into Vercel Data Stream Protocol events (`sdk_version=6` for AI SDK v6); AG-UI protocol via `ag-ui-protocol` + `starlette` (chunk:41841, chunk:41464).

## Durable execution, harness, and operations
`docs/durable_execution/overview.md` (chunk:6440), `airflow.md`/`dbos.md`/`prefect.md`/`temporal.md`/`restate.md`/`backends.md`/`kitaru.md` (chunk:5808-6791), `docs/harness/index.md` (chunk:23634) plus ~50 `docs/harness/*.md` capability pages (chunk:18968-29521), `docs/hooks.md` (chunk:29813), `docs/deferred-tools.md` (chunk:5185), `docs/retries.md` (chunk:40004), `docs/testing.md` (chunk:40221), `docs/logfire.md` (chunk:30836), `docs/gateway.md` (chunk:16268), `docs/cli.md` (chunk:3898), `docs/migration.md` (chunk:31847), `docs/changelog.md` (chunk:3763), `docs/version-policy.md` (chunk:42039):

- Durability is not storage: engines (Temporal, DBOS, Prefect, Restate, AWS Lambda, plus Airflow task-level cache and generic builder) keep one run alive across crashes; chat persistence is separate (`persistence.md`) (chunk:6440, chunk:5808, chunk:37264).
- Retry layers table (chunk:40004): Transport (`AsyncHTTPX2TenacityTransport`), provider SDK, durable execution (`retry_policy`/`max_attempts`/`retries`), model fallback (`FallbackModel`), tool (`retries={'tools': N}` + `RetryPromptPart`), output (`retries={'output': N}`, `ToolOutput(max_retries=N)`), model-request hooks (`ModelRetry` on output budget).
- Testing: `pytest` + `TestModel`/`FunctionModel` via `Agent.override`, `ALLOW_MODEL_REQUESTS=False` guard, `TestImageGenerationModel` for images (chunk:40221).
- Versioning: V1 (Sep 2025) → V2.0 stable 2026-06-23; no intentional minor breaking changes; new message parts/stream events/optional fields and OTel span attributes may change in minors (chunk:42039, chunk:3763).

## Navigation and truncated files
`docs/navigation.yml` (chunk:36554) is the canonical sidebar with `section`/`slug`/`contents` (`page`/`path`/`slug`/`aliases`), e.g. `Agents → agent.md → core-concepts/agent` aliased to `agents`, `agent`. `docs/realtime/AGENTS.md` (chunk:37264) and `docs/harness/AGENTS.md` (chunk:18968) scope per-directory charters.

Truncated in this chunk — contents beyond the visible excerpts were not reviewed, do not infer: `docs/agent.md` (1978 lines, cut chunk:459), `docs/capabilities/custom.md` (1322 lines, cut chunk:2364), `docs/capabilities/caching.md` remainder (cut chunk:2081), `docs/message-history.md`, `docs/tools.md`, `docs/toolsets.md`, `docs/output.md`, `docs/native-tools.md`, `docs/models/*` long guides, `docs/harness/*` long pages, and most `docs/evals/**`, `docs/realtime/**`, `docs/graph/**` bodies — the chunk marks each with `... (truncated, N more characters)`.

**Covers:** `docs/.cursor/rules.mdc`, `docs/AGENTS.md`, `docs/agent.md`, `docs/agent-spec.md`, `docs/dependencies.md`, `docs/tools.md`, `docs/tools-advanced.md`, `docs/toolsets.md`, `docs/output.md`, `docs/message-history.md`, `docs/input.md`, `docs/capabilities/`, `docs/models/`, `docs/api/`, `docs/evals.md`, `docs/evals/`, `docs/graph.md`, `docs/graph/builder/`, `docs/mcp/`, `docs/realtime/`, `docs/ui/`, `docs/durable_execution/`, `docs/harness/`, `docs/examples/`, `docs/comparisons/`, `docs/navigation.yml`, `docs/index.md`, `docs/install.md`, `docs/cli.md`, `docs/hooks.md`, `docs/deferred-tools.md`, `docs/retries.md`, `docs/testing.md`, `docs/logfire.md`, `docs/gateway.md`, `docs/native-tools.md`, `docs/common-tools.md`, `docs/image-generation.md`, `docs/embeddings.md`, `docs/workspace.md`, `docs/multi-agent-applications.md`, `docs/migration.md`, `docs/changelog.md`, `docs/version-policy.md`
