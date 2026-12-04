# Technical Analysis: deepset-ai/haystack

**Repository:** https://github.com/deepset-ai/haystack
**Version analyzed:** 3.4.0-rc0
**Date:** 2026-10-08
**Wiki:** [[index]]

## 1. Overview

Problem space: building production retrieval-augmented generation (RAG), semantic search, question answering, multimodal, and autonomous-agent LLM applications with explicit control over retrieval, ranking, routing, memory, and generation, without locking to one model vendor.

How the repo addresses it: Haystack provides a Python orchestration framework where modular components (`@component`) are wired into typed directed-graph `Pipeline`s, plus a tool-using `Agent` loop with lifecycle hooks and run-metadata accounting. The core package (`haystack/`) supplies retrievers, builders, converters, generators, embedders, rankers, routers, evaluators, document stores, tools, `State`, and hooks; `Pipeline` runs synchronously, asynchronously, and with token-by-token streaming, and `Agent` supports concurrent tool calls. Serving is delegated to `Hayhooks` (REST/MCP/OpenAI-compatible endpoints). Distribution is `pip install haystack-ai` (nightly via `--pre`), a pinned `haystack:base-<version>` Docker image, and external `haystack-core-integrations` packages for named providers.

Primary user: Python application/backend engineer building and operating RAG/agent systems in production, including enterprise self-hosted deployments.

## 2. High-Level Architecture

```
Sources (files, URLs, PDFs, CSV, DOCX, HTML)
  │
  ▼
Converters ──► Preprocessors / Splitters ──► Embedders ──► DocumentWriter ──► DocumentStore
  │                                                                              │
  └──────────────────────── QueryExpander ──► Retrievers (BM25 / embedding) ◄────┘
                                                  │
                                                  ▼
                          Routers / Rankers / Joiners / Validators / Samplers
                                                  │
                                                  ▼
                          PromptBuilder / ChatPromptBuilder ──► Generators / ChatGenerators
                                                  │                        │
                                                  ▼                        ▼
                                    AnswerBuilder ◄────────── Evaluators / Agent + Tools + State + Hooks
                                                  │
                                                  ▼
                                    Answers / ChatMessages / EvalRunResult
```

Data-flow narrative:

1. Ingest and normalize: converters (`CSVToDocument`, `PyPDFToDocument`, `DOCXToDocument`, others) emit `Document`s; preprocessors clean and split them (`DocumentSplitter`, `RecursiveSplitter`, `HierarchicalDocumentSplitter`); embedders attach vectors.
2. Index: `DocumentWriter` persists documents into a `DocumentStore` (in-core: `InMemoryDocumentStore` with BM25 plus embedding retrieval; production stores live in external integration packages).
3. Retrieve and shape context: retrievers query the store (`InMemoryBM25Retriever`, `InMemoryEmbeddingRetriever`, `FilterRetriever`, `AutoMergingRetriever`, `MultiQuery*`, `SentenceWindowRetriever`); routers (`ConditionalRouter`, `FileTypeRouter`, `MetadataRouter`, `DocumentLengthRouter`), rankers (`MetaFieldRanker`, `LLMRanker`, `LostInTheMiddleRanker`), and joiners (`DocumentJoiner`, `BranchJoiner`, `ListJoiner`) branch, reorder, and merge streams.
4. Generate: `PromptBuilder`/`ChatPromptBuilder` render Jinja templates into prompts; chat/openai generators call the model; `AnswerBuilder` parses replies and attaches cited documents.
5. Agentic alternative: `Agent` runs an LLM–tool loop over shared `State` with `before_run`/`before_llm`/`before_tool`/`after_tool`/`on_exit`/`after_run` hooks, tool-result merging into state, and `step_count`/`token_usage`/`tool_call_counts`/`exit_reason` accounting.
6. Evaluate and serve: evaluator components (`Faithfulness`, `ContextRelevance`, `SASEvaluator`, `DocumentMAP/MRR/NDCG/Recall`, `LLMEvaluator`) score runs into `EvaluationRunResult`; tested pipelines are exposed via Hayhooks and versioned docs/API reference are published from the repo.

Persistent state lives: in the `DocumentStore` backend (in-memory store is process-local; durable deployments use external store integrations); in serialized `Pipeline` YAML/dicts and `PipelineSnapshot` resume payloads; in `Agent State` dicts (`messages` plus user keys) during a run; in `FileSystemSkillStore` for skills; in `releasenotes/notes/*.yaml`, `docs-website/versioned_docs/`, and Docker/PyPI artifacts for release state. No database is bundled in this repo.

## 3. The Pipeline Graph and Component Contract

Representation: a `Pipeline` is a typed directed graph of `@component` nodes connected socket-to-socket (`output.sender` to `input.receiver`). Sockets carry name, type, default, and variadic metadata. Execution is owned by `PipelineBase` with a `FIFOPriorityQueue` and `ComponentPriority(HIGHEST=1, READY=2, DEFER=3, BLOCKED=4)` (`haystack/core/pipeline/base.py:22726+`); `Pipeline` adds `run`/`run_async`, `Pipeline.stream()` yielding `StreamingChunk` via `PipelineStreamHandle` (`cancel_on_abandon=True`), breakpoints/snapshots, and drawing helpers (`haystack/core/pipeline/pipeline.py:23904+`). Serialization uses `component_to_dict`/`component_from_dict`/`default_to_dict`/`default_from_dict` with `DeserializationCallbacks(component_pre_init)` and a module allow-list (`haystack/core/serialization.py:24421+`, `haystack/core/serialization_security.py`). `SuperComponent(pipeline, input_mapping=None, output_mapping=None)` wraps a sub-pipeline as one node, e.g. `{"query": ["retriever.query", "prompt_builder.query"]}` (`haystack/core/super_component/super_component.py:27-60`).

Named kinds/types with file:line:

- Component contract: lightweight `__init__` with JSON-serializable `init_parameters`, `warm_up()`, mandatory `run()`, `@component.input/output_types` sockets (`haystack/core/component/component.py:9-70`).
- `Document(id, content, blob, meta, score, embedding, sparse_embedding)`, auto-generated `id`, legacy fields dropped (`haystack/dataclasses/document.py:38-80`); `ChatRole` `user`/`system`/`assistant`/`tool` (`haystack/dataclasses/chat_message.py:40-70`).
- Component families: builders (`AnswerBuilder`, `ChatPromptBuilder`, `PromptBuilder`), caching (`CacheChecker`), converters (`CSVToDocument`, `DOCXToDocument`, `HTMLToDocument`, `JSONConverter`, `MarkdownToDocument`, `PyPDFToDocument`, `PDFMinerToDocument`, `TextFileToDocument`, `XLSXToDocument`, image converters), embedders (`OpenAIDocumentEmbedder`, `OpenAITextEmbedder`, `Azure*`, `Mock*`), evaluators (`AnswerExactMatch`, `ContextRelevance`, `DocumentMAP/MRR/NDCG/Recall`, `Faithfulness`, `LLMEvaluator`, `SASEvaluator`), extractors (`LLMMetadataExtractor`, `RegexTextExtractor`, `LLMDocumentContentExtractor`), fetchers (`LinkContentFetcher`), generators (`OpenAIChatGenerator`, `OpenAIResponsesChatGenerator`, `AzureOpenAIChatGenerator`, `FallbackChatGenerator`, `InMemoryChatGenerator`, `MockChatGenerator`), joiners (`AnswerJoiner`, `BranchJoiner`, `DocumentJoiner`, `ListJoiner`, `StringJoiner` with `JoinMode = concatenate | merge | reciprocal_rank_fusion | distribution_based_rank_fusion` in `haystack/components/joiners/document_joiner.py:20-45`), preprocessors (`DocumentCleaner`, `DocumentSplitter`, `RecursiveSplitter`, `HierarchicalDocumentSplitter`, `MarkdownHeaderSplitter`, `PythonCodeSplitter`, `SentenceTokenizer`), rankers (`MetaFieldRanker`, `LLMRanker`, `LostInTheMiddleRanker`, `MetaFieldGroupingRanker`), retrievers (`InMemoryBM25Retriever`, `InMemoryEmbeddingRetriever`, `FilterRetriever`, `AutoMergingRetriever`, `MultiQueryEmbedding/TextRetriever`, `MultiRetriever`, `SentenceWindowRetriever`), routers (`ConditionalRouter`, `DocumentLengthRouter`, `DocumentTypeRouter`, `FileTypeRouter`, `LLMChatMessagesRouter`, `MetadataRouter`), samplers (`TopP`), validators (`JsonSchemaValidator`), writers (`DocumentWriter`).
- `Agent` reserved state: `_RUN_METADATA_STATE_KEYS = {step_count, token_usage, tool_call_counts, exit_reason}`, `_INTERNAL_STATE_KEYS = {continue_run, stop_run, tools, hook_context, context_tokens}`, exits `text`/`length`/`content_filter`/`max_agent_steps` (`haystack/components/agents/agent.py:162-193`); schema-typed `State` auto-adds `messages: list[ChatMessage]` with `merge_lists` default and `replace_values` for scalars (`haystack/components/agents/state/state.py:478-531`); `HookPoint = Literal["before_run", "before_llm", "before_tool", "after_tool", "on_exit", "after_run"]`, hooks mutate live `State` in place (`haystack/hooks/protocol.py:10-24`).
- `Tool(name, description, parameters, function/async_function, outputs_to_string, inputs_from_state/outputs_to_state)` (`haystack/tools/tool.py:20-100`); `InMemoryDocumentStore` BM25 with `BM25_SCALING_FACTOR=8` / `DOT_PRODUCT_SCALING_FACTOR=100` and CJK-aware tokenization (`haystack/document_stores/in_memory/document_store.py:40-70`).

Key queries:

- Filter documents: `CacheChecker(document_store, cache_field)` runs `run(items)` filtering `{"field": cache_field, "operator": "==", "value": item}` into `{"hits", "misses"}` (`haystack/components/caching/cache_checker.py:2163-2246`).
- Route by condition: `ConditionalRouter` routes dict entries `{"condition": Jinja2, "output": Jinja2, "output_name": ..., "output_type": ...}`, raising `NoRouteSelectedException`/`RouteConditionException` (`haystack/components/routers/conditional_router.py:30-110`).
- BM25 retrieve: `InMemoryBM25Retriever(document_store, filters=None, top_k=10, scale_score=False, filter_policy=REPLACE|MERGE)` with `run(query)` (`haystack/components/retrievers/in_memory/bm25_retriever.py:40-90`).

```python
from haystack.core.component import component
from haystack.core.pipeline import Pipeline
from haystack.core.super_component.super_component import SuperComponent, super_component
from haystack.dataclasses import Answer, Document, ExtractedAnswer, GeneratedAnswer
```

## 4. LLM / External Service Integration

Providers (in-core): OpenAI (`OpenAIChatGenerator`, `OpenAIResponsesChatGenerator`, `OpenAIDocumentEmbedder`, `OpenAITextEmbedder`, image generator), Azure OpenAI (`AzureOpenAIChatGenerator`, `AzureOpenAIResponsesChatGenerator`, `AzureDocumentEmbedder`, `AzureTextEmbedder`), plus `FallbackChatGenerator`, `InMemoryChatGenerator`, `MockChatGenerator`/`MockTextEmbedder`/`MockDocumentEmbedder` for tests. Vendor breadth beyond that (Mistral, Anthropic, Cohere, Hugging Face, Google, AWS Bedrock, local models) is delivered through external `haystack-core-integrations` packages, not this repo; v3 migration notes record named components moved out (e.g. `huggingface-api-haystack`, `transformers-haystack`, `sentence-transformers-haystack`, `serperdev-haystack`, `tika-haystack`, `openapi-haystack`) with `pip install <new-package>` and import remapping. Tracers (`DatadogTracer`, `OpenTelemetryTracer`) likewise moved to `datadog-haystack` / `opentelemetry-haystack` and require explicit `DatadogConnector`/`OpenTelemetryConnector` or `tracing.enable_tracing(...)`; `opentelemetry-sdk` is no longer bundled. Docs-site search/MCP proxy calls `https://api.cloud.deepset.ai` but that is website infrastructure, not the runtime.

Required vs optional calls: no LLM call is required to import, build, serialize, or run non-generative pipelines (converters, splitters, BM25/memory retrieval, routers, joiners all run locally). LLM calls become required only when the graph includes a generator/ranker/extractor/evaluator that delegates to a provider (e.g. `OpenAIChatGenerator(model="gpt-4o-mini")`, `LLMDocumentContentExtractor`, `LLMRanker`, `FaithfulnessEvaluator`), or when `OpenAITextEmbedder`/`OpenAIDocumentEmbedder` (`model="text-embedding-3-small"`) is used for indexing/retrieval. E2E RAG, evaluation, and PDF-extraction suites are gated on live keys and skipped otherwise.

Env vars (runtime-attested in wiki):

| Variable | Use |
|---|---|
| `OPENAI_API_KEY` | Live gate for e2e RAG/evaluation/PDF tests and OpenAI integration tests; dummy keys used for non-live tests |
| `HF_API_TOKEN` / `HF_TOKEN` | Deleted in e2e fixture to avoid passing empty tokens to Hugging Face |
| `HAYSTACK_CONTENT_TRACING_ENABLED` | Gates content tracing in `haystack/tracing/` |
| `HAYSTACK_DESERIALIZATION_ALLOWLIST` / `allowed_modules=` | Allow-list for YAML/callable deserialization (`Pipeline.loads`, `import_class_by_name`) |
| Telemetry | Anonymous pipeline-component usage collected on init; opt-out documented in telemetry docs |

## 5. The RAG Indexing-to-Answer and Agent Run Pipeline

Indexing path (write once, read many):

1. `OpenAIDocumentEmbedder(model="text-embedding-3-small")` embeds `documents` (`e2e/pipelines/test_evaluation_pipeline.py:86-99`); `DocumentWriter(document_store, policy=DuplicatePolicy.SKIP)` writes them to `InMemoryDocumentStore` (`e2e/pipelines/test_evaluation_pipeline.py:89-99`); connection `doc_embedder.documents` → `doc_writer.documents` (`e2e/pipelines/test_evaluation_pipeline.py:94-98`).
2. PDF variant: `PyPDFToDocument(store_full_path=True)` (`e2e/pipelines/test_pdf_content_extraction_pipeline.py:387`); `DocumentSplitter(split_by="page", split_length=1, skip_empty_documents=False)` (`e2e/pipelines/test_pdf_content_extraction_pipeline.py:388`); `DocumentLengthRouter(threshold=10)` (`e2e/pipelines/test_pdf_content_extraction_pipeline.py:389`); `LLMDocumentContentExtractor(chat_generator=OpenAIChatGenerator(model="gpt-4o-mini"))` for short docs (`e2e/pipelines/test_pdf_content_extraction_pipeline.py:390`); `DocumentJoiner(sort_by_score=False)` merges short/long branches (`e2e/pipelines/test_pdf_content_extraction_pipeline.py:391`); `DocumentWriter(document_store)` persists (`e2e/pipelines/test_pdf_content_extraction_pipeline.py:391`); connections `pdf_converter.documents` → `pdf_splitter.documents` → `doc_length_router.documents`, `short_documents` → `content_extractor.documents`, `long_documents` + `content_extractor.documents` → `final_doc_joiner.documents` → `document_writer.documents` (`e2e/pipelines/test_pdf_content_extraction_pipeline.py:404-410`).

Retrieval-to-answer path (per query):

3. `OpenAITextEmbedder` embeds the query; `InMemoryEmbeddingRetriever` returns `top_k` candidates (`top_k=2` then `top_k=4` compared in evaluation) (`e2e/pipelines/test_evaluation_pipeline.py:102-129`, `e2e/pipelines/test_evaluation_pipeline.py:266-313`); wiring `embedder` → `retriever.query_embedding`, `retriever` → `prompt_builder.documents` (`e2e/pipelines/test_evaluation_pipeline.py:102-129`).
4. `ChatPromptBuilder(template=None, required_variables="*", variables=None)` renders `run(template=None, template_variables=None, **kwargs)` → `{"prompt": list[ChatMessage]}` with `{% message role="system" %}...{% endmessage %}` blocks (`haystack/components/builders/chat_prompt_builder.py:1694-1794`); `PromptBuilder(template, required_variables="*", variables=None)` renders `run(...)` → `{"prompt": str}` (`haystack/components/builders/prompt_builder.py:1968-2076`); wiring `prompt_builder` → `generator` (`e2e/pipelines/test_evaluation_pipeline.py:102-129`).
5. `OpenAIChatGenerator(model="gpt-4o-mini")` generates replies; `AnswerBuilder(pattern, reference_pattern, ...)` runs `run(query, replies, meta=None, documents=None, ...)` → `{"answers": list[GeneratedAnswer]}` with `DEFAULT_REFERENCE_PATTERN = r"\[(\d+)\]"` and out-of-range refs skipped with warning (`haystack/components/builders/answer_builder.py:1371-1433`, `haystack/components/builders/answer_builder.py:1523-1537`); wiring `generator.replies` → `answer_builder.replies`, `retriever` → `answer_builder.documents` (`e2e/pipelines/test_evaluation_pipeline.py:102-129`).
6. Evaluation (optional): one pipeline with `DocumentMRREvaluator`, `FaithfulnessEvaluator`, `SASEvaluator`, `DocumentMAPEvaluator`, two `DocumentRecallEvaluator` modes (`SINGLE_HIT`, `MULTI_HIT`), `ContextRelevanceEvaluator` (`e2e/pipelines/test_evaluation_pipeline.py:132-152`); inputs mapped to `Mean Reciprocal Rank`, `Semantic Answer Similarity`, `Faithfulness`, `Document MAP`, `Document Recall Single/Multi Hit`, `Contextual Relevance` (`e2e/pipelines/test_evaluation_pipeline.py:155-225`); `EvaluationRunResult` aggregated/detailed/comparative reports asserted (`e2e/pipelines/test_evaluation_pipeline.py:265-326`).

Agent run path (tool loop over `State`):

7. `_validate_and_prepare_tools` flattens and dedup-checks tools indexed by name; `_merge_tool_outputs_into_state` writes per `outputs_to_state`; `_result_to_string` returns strings as-is else `json.dumps(_serializable_value(...))`; per-call span `haystack.agent.step.tool` (`haystack/components/agents/tool_calling.py:750-808`, `haystack/components/agents/tool_calling.py:884-903`); token accounting via `_record_llm_usage`/`_record_tool_calls`/`_record_context_tokens` with `_INPUT_TOKEN_KEYS = ("prompt_tokens", "input_tokens")`, `_OUTPUT_TOKEN_KEYS = ("completion_tokens", "output_tokens")` (`haystack/components/agents/utils.py:1005-1021`); merge helpers `merge_lists` (concatenate) / `replace_values` (return new) (`haystack/components/agents/state/state_utils.py:672-698`).

## 6. Key Files

| File | Lines | What It Does |
|---|---|---|
| `haystack/core/pipeline/pipeline.py` | 23904+ seen | `Pipeline` run/run_async/stream, breakpoints/snapshots, drawing |
| `haystack/core/pipeline/base.py` | 22726+ seen | Graph execution, validation, priority queue, priorities |
| `haystack/core/component/component.py` | 9-70 | `@component` contract, sockets, warm_up/run |
| `haystack/core/serialization.py` | 24421+ seen | component_to_dict/from_dict, qualified names, callbacks |
| `haystack/core/super_component/super_component.py` | 27-60 | Sub-pipeline-as-component with input/output mapping |
| `haystack/components/agents/agent.py` | 162-193 seen | Agent loop, reserved keys, exit reasons |
| `haystack/components/agents/state/state.py` | 478-531 seen | Schema-typed State, messages default, get/set/serde |
| `haystack/components/agents/tool_calling.py` | 750-808, 884-903 seen | Tool validation, state merge, stringification, tracing |
| `haystack/dataclasses/document.py` | 38-80 | Document fields and id generation |
| `haystack/dataclasses/chat_message.py` | 40-70 | ChatMessage roles and content types |
| `haystack/document_stores/in_memory/document_store.py` | 40-70, 29784+ seen | In-memory BM25+embedding store, write/filter/retrieve |
| `haystack/tools/tool.py` | 20-100, 39438+ seen | Tool schema, function binding, state routing |
| `haystack/__init__.py` | 22-33 | Public re-exports and logging setup |
| `haystack/hooks/protocol.py` | 10-24 | HookPoint literals and Hook mutate-in-place protocol |
| `VERSION.txt` | 2 | Snapshot version `3.4.0-rc0` |
| `pyproject.toml` | referenced | Build, `requires-python`, dependencies, Hatch envs |

## 7. Dependencies

Full `pyproject.toml [project] dependencies` table is not recorded in the wiki chunks; only toolchain, platform, and migration-attested entries below are evidenced. Exact strings are quoted verbatim where the wiki gives them.

| Package | Version constraint | Purpose |
|---|---|---|
| `python` | `requires-python` floor `3.10`; mypy targets `3.12`; Docker `python:3.12-slim@sha256:090ba77e2958f6af52a5341f788b50b032dd4ca28377d2893dcf1ecbdfdfe203` | Runtime floor / type-check target / container base |
| `haystack-ai` (this repo) | `pip install haystack-ai`; nightly `pip install --pre haystack-ai` | Primary distribution |
| `huggingface-api-haystack`, `transformers-haystack`, `sentence-transformers-haystack`, `serperdev-haystack`, `tika-haystack`, `openapi-haystack` | `pip install <new-package>` (no pin in chunk) | Externalized named components (post-v3 migration) |
| `datadog-haystack`, `opentelemetry-haystack` (+ `opentelemetry-sdk`, no longer bundled) | explicit connector install | Externalized tracers |
| `hatch`, `uv pip install PACKAGE` (experiments) | `hatch --version`; `hatch -e test run python SCRIPT.py` | Env and runner (direct `python`/`pip` forbidden) |
| `ruff-pre-commit v0.16.0`, `pre-commit-hooks v6.0.0`, `codespell v2.4.1`, `actionlint v1.7.12` | rev pins in pre-commit config | Lint/format/spell/workflow checks |
| `docusaurus 3.8.1` (README) / `3.10.2` (package.json), `react 19.0.0`, `mdx 3.0.0`, `node >=18.0` | as listed | Docs-site build only |
| `astral-sh/uv:0.11.17@sha256:03bdc89b...` | digest pin in Dockerfile | Installer image used in Docker build stage |
| `gcr.io/oss-fuzz-base/base-builder-python@sha256:f606cee8...` | digest pin | Fuzz build image |

## 8. CLI / Usage Surface

No first-party product CLI is documented in the wiki; the surface is Python API plus repo tooling (Hatch, Docker bake, scripts, workflows).

Entry points:

| Entry | Invocation | Effect |
|---|---|---|
| Python `Pipeline` | `from haystack import Pipeline; pipe.run(data)`, `run_async`, `Pipeline.stream()`, `Pipeline.loads/load/from_dict`, `add_component`, `connect` | Build and execute component graphs |
| Python `Agent` | `Agent(..., hooks={...})`, `run(state)` | Tool-using loop with state and hooks |
| Python `@component` / `@super_component` | Decorate class, define `run()` (+ optional `run_async`, `warm_up`) | Create pluggable nodes |
| pip | `pip install haystack-ai`, `pip install --pre haystack-ai` | Install stable / nightly |
| Docker bake | `docker buildx bake base`; `HAYSTACK_VERSION=mybranch_or_tag BASE_IMAGE_TAG_SUFFIX=latest docker buildx bake base --no-cache`; Apple M1 `--set "*.platform=linux/arm64"` | Build `deepset/haystack:base-<suffix>` (`stable` added when `IS_STABLE=true`), `linux/amd64`+`linux/arm64` |
| Hatch | `hatch -e test run python SCRIPT.py`, `hatch -e test shell`, `hatch env prune`, `hatch run test:unit`, `hatch run test:integration`, `hatch run test:types`, `hatch run fmt`, `hatch run docs`, `hatch run release-note SHORT_DESCRIPTION` | Run, test, type-check, format, docs, release notes |
| Scripts | `python scripts/release_note_backticks.py [--check] files...`; `scripts/generate_platform_components_table.py --haystack-src --integrations-src --schema --output` | Enforce RST backticks; regenerate platform-components MDX |
| Docs site | `npm install`, `npm start`, `npm run build && npm run serve`, `npm run generate-llms-txt` | Develop/preview/publish docs at `https://docs.haystack.deepset.ai` |

Env-var table:

| Variable | Required? | Used by |
|---|---|---|
| `OPENAI_API_KEY` | Only for live/OpenAI paths | E2E + OpenAI integration tests, OpenAI generators/embedders at runtime |
| `HF_API_TOKEN`, `HF_TOKEN` | No | Cleared in e2e fixture to avoid empty-token Hugging Face calls |
| `HAYSTACK_CONTENT_TRACING_ENABLED` | No | Content-tracing gate |
| `HAYSTACK_DESERIALIZATION_ALLOWLIST` | Only for untrusted YAML loads | `Pipeline.loads/from_dict` callable allow-list |
| `MCP_WORKSPACE_ID`, `SEARCH_API_TOKEN`, `SEARCH_API_WORKSPACE`, `SEARCH_API_DEPLOYMENT` | Docs-site server only | `/api/mcp`, `/api/search` Vercel functions |
| `HAYSTACK_VERSION`, `IMAGE_TAG_SUFFIX`, `BASE_IMAGE_TAG_SUFFIX`, `IS_STABLE`, `IMAGE_NAME` | Build-time | Docker bake target `base` |

Config tables:

| Config | Keys | Notes |
|---|---|---|
| `Pipeline` YAML/dict | `components` with `type` + `init_parameters`, `connections` | Load via `Pipeline.loads/loads`; serialized Jinja `custom_filters` require `unsafe=True`; resume via `PipelineSnapshot` with no integrity verification by design |
| Component init | e.g. `InMemoryBM25Retriever(filters, top_k=10, scale_score, filter_policy)`; `ChatPromptBuilder(template, required_variables="*", variables)`; `AnswerBuilder(pattern, reference_pattern, ...)`; `ConditionalRouter` route dicts with Jinja `condition`/`output` | `required_variables`: `"*"` all required, list = only listed, `None` = all optional + startup warning |
| `State(schema={"k": {"type": T, "handler": ...}})` | `messages` auto-added (`merge_lists`); lists default `merge_lists`, scalars `replace_values` | Access via `state.data.get(...)` / `state.data[...]`; hooks mutate in place |
| `Tool` | `name`, `description`, `parameters` (JSON Schema), `function`/`async_function`, `outputs_to_string`, `inputs_from_state`/`outputs_to_state` | Wrap via `from_function`, `ComponentTool`, `PipelineTool`, `AgentTool`, `Toolset`/`SearchableToolset`/`SkillToolset` |
| reno note `releasenotes/notes/<slug>-<16hex>.yaml` | one of `highlights`, `upgrade`, `features`, `enhancements`, `issues`, `deprecations`, `security`, `fixes` | RST double-backtick code; one user-facing note per PR |

## 9. Extensibility Points

| Extension | Where / how |
|---|---|
| New component | New file under `haystack/components/<family>/` with `@component`, lightweight `__init__`, `warm_up()` for clients/models, `run()` (+ `run_async` only for a real async path), `@component.input/output_types`; lazy `LazyImport` for optional third-party deps; declare dep in `pyproject.toml`; add tests mirroring `test/components/<group>/test_<component>.py` |
| Sub-pipeline as node | `haystack/core/super_component/super_component.py:27-60` via `SuperComponent(pipeline, input_mapping, output_mapping)` or `@super_component` with `pipeline` attribute |
| Agent behavior | `haystack/hooks/protocol.py:10-24` + `haystack/components/agents/agent.py:162-193`: register hooks at `before_run`/`before_llm`/`before_tool`/`after_tool`/`on_exit`/`after_run` mutating `State`; `from_function` in `haystack/tools/from_function.py` for ad-hoc tools; `Toolset` subclass only when collection APIs match |
| Tool collection | `haystack/tools/tool.py:20-100` family: `Tool`, `ComponentTool`, `PipelineTool`, `AgentTool`, `Toolset`, `SearchableToolset`, `SkillToolset` (progressive skill discovery) |
| State shape | `haystack/components/agents/state/state.py:478-531`: extend `schema` with `{"type", "handler"}`; reuse `merge_lists`/`replace_values` in `haystack/components/agents/state/state_utils.py:672-698` |
| Document store backend | Implement store interface tested by `haystack/testing/document_store.py` mixins; in-core reference is `haystack/document_stores/in_memory/document_store.py` |
| Tracing/observability | `haystack/tracing/` (`Span.set_tag/set_tags/set_content_tag`, `LoggingTracer`); external `DatadogConnector`/`OpenTelemetryConnector` in integration packages |
| Token accounting | `haystack/token_counters/` (`approximate_counter`, `tiktoken_counter`, `openai_counter`) |
| Skills | `haystack/skill_stores/file_system/skill_store.py` (`FileSystemSkillStore`) |
| Serialization compat | `haystack/core/serialization.py:24421+` with `component_to_dict`/`default_from_dict`, pass only present fields with shallow copy; never widen `haystack/core/serialization_security.py` in library code |

## 10. Limitations and Gotchas

- **In-memory store is not durable or distributed.** `InMemoryDocumentStore` suits tests and e2e fixtures; production scale, persistence, and specialized retrieval require an external document-store integration.
- **Provider breadth lives outside this repo.** Many named generators/embedders/retrievers and both hosted tracers moved to `haystack-core-integrations` packages; cloning this repo alone does not provide them, and version skew between core and integrations is a real failure mode.
- **Pipeline YAML and Jinja filters are unsafe by design.** `Pipeline.loads()`, `deserialize_callable()`, and `import_class_by_name()` intentionally import user code; untrusted YAML must not be loaded without `allowed_modules=` / `HAYSTACK_DESERIALIZATION_ALLOWLIST`, serialized `custom_filters` need `unsafe=True`, snapshot resume has no integrity check, and `LinkContentFetcher` does no SSRF gating — all classified as application responsibility.
- **Prompt injection and input validation are the app's job.** Documents and metadata reach prompts unfiltered; the framework provides no built-in injection detector, URL/path/query sanitizer, or host allow-list.
- **Only documented modules render to API reference.** `pydoc/*_api.yml` generation uses `documented_only: true` + `skip_empty_modules: true`; undocumented code silently drops from reference, and hand edits under `docs-website/reference/` are overwritten by `docusaurus_sync.yml`.
- **Docs and examples are split across repos.** `examples/` is a 6-line pointer to `haystack-cookbook`; narrative docs live in `docs-website/docs/` (stable fixes must also patch `versioned_docs/version-<highest>/`), and API pages regenerate from docstrings — local code search misses half the user-facing surface.
- **Strict contributor gates slow casual patches.** Every user-facing PR needs a reno note with double-backtick RST, Hatch-only execution, `hatch run fmt` + mypy on 3.12, serialization round-trip tests, paired `run`/`run_async` integration tests, and community single-open-PR limits.

## 11. How It Compares to Alternatives

- **LangChain / LangGraph:** broader chain/agent abstractions and graph execution with managed deployment options; Haystack differentiates with a narrower RAG-first component catalog, typed socket wiring, built-in evaluators, and explicit `State` merge handlers, at the cost of a smaller hosted ecosystem. Migration page `migrating-from-langgraphlangchain-to-haystack.mdx` signals direct overlap.
- **LlamaIndex:** data-framework optimized for ingestion, indexing, and query engines over private data; Haystack covers the same retrieval core but adds a general pipeline graph, agent hooks/HITL, and converter/preprocessor/ranker breadth in one repo.
- **Haystack integrations + Hayhooks vs. vendor stacks (OpenAI Assistants/API, Azure AI, AWS Bedrock agents):** vendor stacks minimize wiring for one cloud; Haystack is model- and vendor-agnostic (`OpenAI`, `Mistral`, `Anthropic`, `Cohere`, `Hugging Face`, `Google`, `Azure OpenAI`, `AWS Bedrock`, local models) with swappable generators/embedders and self-hostable Docker images.
- **Lightweight RAG kits / cookbook gists:** faster for demos; Haystack targets production operation with async/streaming runs, breakpoints/snapshots, content tracing, telemetry, fuzz/contract test suites, and reno-governed breaking-change notes.

Positioning: Haystack is the explicit-graph, RAG-and-agents-in-one Python framework choice when retrieval control, evaluation, and vendor portability matter more than minimal code or a managed vendor runtime.

## Appendix: Selected Code Snippets

1. Public runtime surface (`haystack/__init__.py:22-33`):

```python
from haystack.core.component import component
from haystack.core.pipeline import Pipeline
from haystack.core.super_component.super_component import SuperComponent, super_component
from haystack.dataclasses import Answer, Document, ExtractedAnswer, GeneratedAnswer
haystack.logging.configure_logging(configure_structlog=False)
```

2. Agent reserved keys and exit reasons (`haystack/components/agents/agent.py:162-193`):

```python
_EXIT_REASON_TEXT = "text"
_EXIT_REASON_LENGTH = "length"
_EXIT_REASON_CONTENT_FILTER = "content_filter"
_EXIT_REASON_MAX_STEPS = "max_agent_steps"
_RUN_METADATA_STATE_KEYS = {"step_count": ..., "token_usage": ..., "tool_call_counts": ..., "exit_reason": ...}
_INTERNAL_STATE_KEYS = {"continue_run": ..., "stop_run": ..., "tools": ..., "hook_context": ..., "context_tokens": ...}
```

3. RAG wiring exercised in e2e (`e2e/pipelines/test_evaluation_pipeline.py:102-129`):

```python
rag.connect("embedder", "retriever.query_embedding")
rag.connect("retriever", "prompt_builder.documents")
rag.connect("prompt_builder", "generator")
rag.connect("generator.replies", "answer_builder.replies")
rag.connect("retriever", "answer_builder.documents")
```

4. PDF indexing branch wiring (`e2e/pipelines/test_pdf_content_extraction_pipeline.py:404-410`):

```python
indexing_pipe.connect("pdf_converter.documents", "pdf_splitter.documents")
indexing_pipe.connect("pdf_splitter.documents", "doc_length_router.documents")
indexing_pipe.connect("doc_length_router.short_documents", "content_extractor.documents")
indexing_pipe.connect("doc_length_router.long_documents", "final_doc_joiner.documents")
indexing_pipe.connect("content_extractor.documents", "final_doc_joiner.documents")
indexing_pipe.connect("final_doc_joiner.documents", "document_writer.documents")
```
