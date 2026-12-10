[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Haystack core package
**In one sentence:** The `haystack/` package is the RAG/agent runtime — `@component` + `Pipeline` orchestration with retrievers, builders, converters, generators, tools, agents with `State` and hooks, document stores, and dataclasses.
## Key points
- The top-level package re-exports the runtime surface (`component`, `Pipeline`, `SuperComponent`/`super_component`, `Document`/`Answer`/`GeneratedAnswer`, `default_to_dict`/`default_from_dict`) and configures logging on import (`haystack/__init__.py:22-33`).
- The `Agent` is a tool-using loop with reserved run-metadata state (`step_count`, `token_usage`, `tool_call_counts`, `exit_reason`) and internal control keys (`continue_run`, `stop_run`, `tools`, `hook_context`, `context_tokens`), exiting on `text`/`length`/`content_filter`/`max_agent_steps` (`haystack/components/agents/agent.py:162-193`).
- Agent `State` is a schema-typed dict (`{"type": ..., "handler": ...}`) that auto-adds `messages: list[ChatMessage]` with `merge_lists` default and `replace_values` for scalars (`haystack/components/agents/state/state.py:478-531`).
- Hooks run at `before_run`/`before_llm`/`before_tool`/`after_tool`/`on_exit`/`after_run` and influence runs only by mutating live `State` in place (`haystack/hooks/protocol.py:10-24`).
- Components follow the `@component` contract (`__init__` lightweight, `warm_up()`, mandatory `run()`, `to_dict`/`from_dict`) and pipelines connect typed input/output sockets with sync/async/streaming execution (`haystack/core/component/component.py:9-70`, `haystack/core/pipeline/pipeline.py:50-110`).
- `Document(id, content, blob, meta, score, embedding, sparse_embedding)` auto-generates `id` and drops legacy fields (`content_type`, `id_hash_keys`, `dataframe`); `ChatRole` is `user`/`system`/`assistant`/`tool` (`haystack/dataclasses/document.py:38-80`, `haystack/dataclasses/chat_message.py:40-70`).
- `InMemoryDocumentStore` implements BM25 + embedding retrieval with `BM25_SCALING_FACTOR=8` / `DOT_PRODUCT_SCALING_FACTOR=100` and CJK-aware tokenization; `Tool` declares `name`, `description`, `parameters` (JSON Schema), `function`/`async_function`, `outputs_to_string`, `inputs_from_state`/`outputs_to_state` (`haystack/document_stores/in_memory/document_store.py:40-70`, `haystack/tools/tool.py:20-100`).
- `SuperComponent` wraps a `Pipeline` with `input_mapping: dict[str, list[str]]` and `output_mapping: dict[str, str]` (e.g. `{"query": ["retriever.query", "prompt_builder.query"]}`) so sub-pipelines act as components (`haystack/core/super_component/super_component.py:27-60`).
---
## Package surface
Top-level re-exports (`haystack/__init__.py:22-33`):
```python
from haystack.core.component import component
from haystack.core.pipeline import Pipeline
from haystack.core.super_component.super_component import SuperComponent, super_component
from haystack.dataclasses import Answer, Document, ExtractedAnswer, GeneratedAnswer
haystack.logging.configure_logging(configure_structlog=False)
```
Subpackage lazy-export pattern (`haystack/components/agents/__init__.py:71`, `haystack/components/builders/__init__.py:1281-1293`):
```python
_import_structure = {"agent": ["Agent"], "state": ["State"]}
_import_structure = {"answer_builder": ["AnswerBuilder"], "chat_prompt_builder": ["ChatPromptBuilder"], "prompt_builder": ["PromptBuilder"]}
```

## Agents, State, tool-calling, hooks
Exit reasons and reserved keys (`haystack/components/agents/agent.py:162-193`):
```python
_EXIT_REASON_TEXT = "text"
_EXIT_REASON_LENGTH = "length"
_EXIT_REASON_CONTENT_FILTER = "content_filter"
_EXIT_REASON_MAX_STEPS = "max_agent_steps"
_RUN_METADATA_STATE_KEYS = {"step_count": ..., "token_usage": ..., "tool_call_counts": ..., "exit_reason": ...}
_INTERNAL_STATE_KEYS = {"continue_run": ..., "stop_run": ..., "tools": ..., "hook_context": ..., "context_tokens": ...}
```
`State` schema and merge handlers (`haystack/components/agents/state/state.py:478-531`):
```python
State(schema={"gh_repo_name": {"type": str}, "user_name": {"type": str}})
# auto-added: self.schema["messages"] = {"type": list[ChatMessage], "handler": merge_lists}
# defaults: list types -> merge_lists, others -> replace_values
state.set(key, value, handler_override=None)
state.get(key, default=None); state.has(key); state.to_dict(skip_keys=None); State.from_dict(data)
```
Merge helpers (`haystack/components/agents/state/state_utils.py:672-698`): `merge_lists(current, new)` concatenates (None → `[]`, scalar → `[scalar]`); `replace_values(current, new)` returns `new`.
Tool execution (`haystack/components/agents/tool_calling.py:750-808`): `_validate_and_prepare_tools` flattens + dedup-checks and indexes by name; `_merge_tool_outputs_into_state` writes per `outputs_to_state`; `_result_to_string` returns strings as-is else `json.dumps(_serializable_value(...))` with `str()` fallback; per-call tracing span `haystack.agent.step.tool` (`haystack/components/agents/tool_calling.py:884-903`).
Run-metadata helpers (`haystack/components/agents/utils.py:1005-1021`): `_INPUT_TOKEN_KEYS = ("prompt_tokens", "input_tokens")`, `_OUTPUT_TOKEN_KEYS = ("completion_tokens", "output_tokens")`; `_record_llm_usage`, `_record_tool_calls`, `_record_context_tokens`, `_select_tools_by_name`, `_spawn_tools`.
Hook points (`haystack/hooks/protocol.py:10-24`):
```python
HookPoint = Literal["before_run", "before_llm", "before_tool", "after_tool", "on_exit", "after_run"]
# Hook.run(state: State) -> None  # mutate State in place; optional run_async / warm_up / close
```

## Builders
`AnswerBuilder(pattern, reference_pattern, last_message_only, *, return_only_referenced_documents=True, expand_reference_ranges=False)` with `run(query, replies, meta=None, documents=None, pattern=None, reference_pattern=None, expand_reference_ranges=None) -> {"answers": list[GeneratedAnswer]}` (`haystack/components/builders/answer_builder.py:1371-1433`):
```python
DEFAULT_REFERENCE_PATTERN = r"\[(\d+)\]"
EXPANDED_REFERENCE_PATTERN = r"\[(\d+(?:[,-]\d+)*)\]"
builder = AnswerBuilder(pattern="Answer: (.*)")
```
Reference parsing adds `source_index` (1-based) and `referenced` booleans to returned `Document` copies; out-of-range index (e.g. `[0]` → `idx=-1`) is skipped with a warning (`haystack/components/builders/answer_builder.py:1523-1537`).
`ChatPromptBuilder(template=None, required_variables="*", variables=None)` with `run(template=None, template_variables=None, **kwargs) -> {"prompt": list[ChatMessage]}`; string templates use `{% message role="system" %}...{% endmessage %}` blocks (`haystack/components/builders/chat_prompt_builder.py:1694-1794`).
`PromptBuilder(template, required_variables="*", variables=None)` with `run(template=None, template_variables=None, **kwargs) -> {"prompt": str}` (`haystack/components/builders/prompt_builder.py:1968-2076`).

| Builder | `required_variables` semantics |
|---|---|
| `ChatPromptBuilder` / `PromptBuilder` | `"*"` (default): every template variable required; explicit list: only listed required, rest default `""`; `None`: all optional with startup warning |

## Caching and converters
`CacheChecker(document_store, cache_field)` with `run(items) -> {"hits": list[Document], "misses": list}` filtering `{"field": cache_field, "operator": "==", "value": item}`; async variant requires `filter_documents_async` (`haystack/components/caching/cache_checker.py:2163-2246`).
Converter registry (`haystack/components/converters/__init__.py:2275-2290`): `CSVToDocument`, `DOCXToDocument`, `FileToFileContent`, `HTMLToDocument`, `JSONConverter`, `MarkdownToDocument`, `MSGToDocument`, `MultiFileConverter`, `OutputAdapter`, `PDFMinerToDocument`, `PPTXToDocument`, `PyPDFToDocument`, `TextFileToDocument`, `XLSXToDocument`.
`CSVToDocument(encoding="utf-8-sig", store_full_path=False, *, conversion_mode="file"|"row", delimiter=",", quotechar='"')` with `run(sources, *, content_column=None, meta=None)`; `row` mode requires `content_column` and warns above ~5 MB (`haystack/components/converters/csv.py:2360-2476`).
Image converters (`haystack/components/converters/image/`): `DocumentToImage`, file→document, file→image, PDF→image plus `image_utils.py` helpers.

## Embedders, evaluators, extractors, fetchers, generators
Embedders (`haystack/components/embedders/`): `AzureDocumentEmbedder`, `AzureTextEmbedder`, `OpenAIDocumentEmbedder`, `OpenAITextEmbedder`, `MockTextEmbedder`/`MockDocumentEmbedder`, `types/protocol.py` generator protocol.
Evaluators (`haystack/components/evaluators/`): `AnswerExactMatch`, `ContextRelevance`, `DocumentMAP`, `DocumentMRR`, `DocumentNDCG`, `DocumentRecall`, `Faithfulness`, `LLMEvaluator`, `SASEvaluator`.
Extractors (`haystack/components/extractors/`): `LLMMetadataExtractor`, `RegexTextExtractor`, `LLMDocumentContentExtractor` (image).
Fetchers (`haystack/components/fetchers/link_content.py:10444+`): link-to-content fetcher.
Generators (`haystack/components/generators/`): `chat/` (`OpenAIChatGenerator`, `OpenAIResponsesChatGenerator`, `AzureOpenAIChatGenerator`, `AzureOpenAIResponsesChatGenerator`, `FallbackChatGenerator`, `InMemoryChatGenerator`, `MockChatGenerator`, `types/protocol.py: ChatGenerator`), `openai_image_generator.py`, `utils.py`.

## Joiners, preprocessors, query, rankers, retrievers, routers, samplers, validators, writers
Joiners (`haystack/components/joiners/`): `AnswerJoiner`, `BranchJoiner`, `DocumentJoiner`, `ListJoiner`, `StringJoiner`. `JoinMode = concatenate | merge | reciprocal_rank_fusion | distribution_based_rank_fusion` (`haystack/components/joiners/document_joiner.py:20-45`).
Preprocessors (`haystack/components/preprocessors/`): `DocumentCleaner`, `DocumentPreprocessor`, `DocumentSplitter`, `CSVDocumentCleaner`/`CSVDocumentSplitter`, `EmbeddingBasedDocumentSplitter`, `HierarchicalDocumentSplitter`, `MarkdownHeaderSplitter`, `PythonCodeSplitter`, `RecursiveSplitter`, `SentenceTokenizer`, `TextCleaner`, `_page_numbers.py`.
`MetaFieldRanker(meta_field, weight=1.0, top_k=None, ranking_mode="reciprocal_rank_fusion"|"linear_score", sort_order="descending"|"ascending", missing_meta="bottom"|"drop"|"top", meta_value_type="float"|"int"|"date"|None)` (`haystack/components/retrievers/in_memory/bm25_retriever.py:40-70`, `haystack/components/rankers/meta_field.py:55-90`); also `LLMRanker`, `LostInTheMiddleRanker`, `MetaFieldGroupingRanker`.
`InMemoryBM25Retriever(document_store, filters=None, top_k=10, scale_score=False, filter_policy=REPLACE|MERGE)` with `run(query)` (`haystack/components/retrievers/in_memory/bm25_retriever.py:40-90`); also `InMemoryEmbeddingRetriever`, `FilterRetriever`, `AutoMergingRetriever`, `MultiQueryEmbedding/TextRetriever`, `MultiRetriever`, `SentenceWindowRetriever`, `TextEmbeddingRetriever`, `types/protocol.py`.
`ConditionalRouter` routes dict `{"condition": Jinja2, "output": Jinja2, "output_name": ..., "output_type": ..., "output_passthrough"?: bool}`; errors `NoRouteSelectedException`/`RouteConditionException` (`haystack/components/routers/conditional_router.py:30-110`); also `DocumentLengthRouter`, `DocumentTypeRouter`, `FileTypeRouter`, `LLMChatMessagesRouter`, `MetadataRouter`.
Others: `query/QueryExpander`, `samplers/TopP`, `validators/JsonSchemaValidator`, `writers/DocumentWriter`.

## Core: component, pipeline, serialization, SuperComponent
`@component` contract (`haystack/core/component/component.py:9-70`): optional lightweight `__init__` (JSON-serializable `init_parameters`), `warm_up()`, mandatory `run()`, `@component.input/output_types` sockets.
`PipelineBase` (`haystack/core/pipeline/base.py:22726+`) owns graph execution, validation, `FIFOPriorityQueue`, `ComponentPriority(HIGHEST=1, READY=2, DEFER=3, BLOCKED=4)`; `Pipeline` (`haystack/core/pipeline/pipeline.py:23904+`) adds `run`/`run_async`, `Pipeline.stream()` → `PipelineStreamHandle` (async iterator of `StreamingChunk`, `cancel_on_abandon=True`), breakpoints/snapshots, drawing (`draw.py`), `descriptions.py`, `utils.py: parse_connect_string`.
Serialization (`haystack/core/serialization.py:24421+`): `component_to_dict(obj, name)`, `component_from_dict`, `default_to_dict`/`default_from_dict`, `generate_qualified_class_name`, `DeserializationCallbacks(component_pre_init)`; `serialization_security.py` allow-lists modules.
`SuperComponent(pipeline, input_mapping=None, output_mapping=None)` (`haystack/core/super_component/super_component.py:27-60`); `type_utils.py` type-compat/conversion helpers.

## Dataclasses, document stores, tools, tracing, utils, misc
`Document` fields (`haystack/dataclasses/document.py:38-80`): `id: str = ""`, `content: str | None`, `blob: ByteStream | None`, `meta: dict = {}`, `score: float | None`, `embedding: list[float] | None`, `sparse_embedding: SparseEmbedding | None`. Also `ChatMessage`/`ChatRole`/`TextContent`/`ImageContent`/`FileContent`, `ByteStream`, `SparseEmbedding`, `StreamingChunk`, `Answer`/`GeneratedAnswer`/`ExtractedAnswer`, `Breakpoints`, `SkillInfo`.
`InMemoryDocumentStore` (`haystack/document_stores/in_memory/document_store.py:29784+`): `write_documents`, `filter_documents`, BM25/embedding retrieval, `DuplicatePolicy`, `filter_policy.py`.
`Tool` (`haystack/tools/tool.py:39438+`): `name`, `description`, `parameters` (JSON Schema), `function`/`async_function`, `outputs_to_string {source, handler, raw_result}`, `inputs_from_state`, `outputs_to_state`; plus `ComponentTool`, `PipelineTool`, `AgentTool`, `Toolset`, `SearchableToolset`, `SkillToolset`, `from_function`, `serde_utils`.
Tracing (`haystack/tracing/`): `Span.set_tag/set_tags/set_content_tag`, `HAYSTACK_CONTENT_TRACING_ENABLED` gate, `LoggingTracer`. Telemetry (`haystack/telemetry/`), logging (`haystack/logging.py`), marshal (`YamlMarshaller`), skill stores (`FileSystemSkillStore`), testing (`testing/` sample components + document-store contract suites), token counters, `utils/` (auth `Secret`, device, filters, Jinja2 sandbox/extensions, http, type/callable/base serialization).
Truncated in this chunk — contents above are from visible heads only, tails not verified: `agents/agent.py`, `agents/tool_calling.py`, `agents/utils.py`, `builders/answer_builder.py`, `builders/chat_prompt_builder.py`, `converters/docx.py`, `converters/image/image_utils.py`, `converters/pdfminer.py`, `converters/pypdf.py`, `embedders/openai_document_embedder.py`, `evaluators/llm_evaluator.py`, `extractors/image/llm_document_content_extractor.py`, `extractors/llm_metadata_extractor.py`, `fetchers/link_content.py`, `generators/chat/azure.py`, `generators/chat/azure_responses.py`, `generators/chat/mock.py`, `generators/chat/openai.py`, `generators/chat/openai_responses.py`, `preprocessors/csv_document_splitter.py`, `preprocessors/document_cleaner.py`, `preprocessors/document_splitter.py`, `preprocessors/embedding_based_document_splitter.py`, `preprocessors/markdown_header_splitter.py`, `preprocessors/python_code_splitter.py`, `preprocessors/recursive_splitter.py`, `query/query_expander.py`, `rankers/llm_ranker.py`, `rankers/meta_field.py`, `retrievers/multi_retriever.py`, `retrievers/sentence_window_retriever.py`, `routers/conditional_router.py`, `core/component/component.py`, `core/pipeline/base.py`, `core/pipeline/breakpoint.py`, `core/pipeline/draw.py`, `core/pipeline/pipeline.py`, `core/serialization.py`, `core/serialization_security.py`, `core/super_component/super_component.py`, `core/type_utils.py`, `dataclasses/chat_message.py`, `document_stores/in_memory/document_store.py`, `document_stores/types/filter_policy.py`, `hooks/compaction/hooks.py`, `hooks/compaction/sliding_window.py`, `hooks/compaction/summarization.py`, `hooks/human_in_the_loop/strategies.py`, `hooks/tool_result_offloading/hooks.py`, `logging.py`, `skill_stores/file_system/skill_store.py`, `testing/document_store.py`, `testing/document_store_async.py`, `tools/agent_tool.py`, `tools/component_tool.py`, `tools/from_function.py`, `tools/searchable_toolset.py`, `tools/tool.py`, `utils/base_serialization.py`, `utils/device.py`, `utils/filters.py`, `utils/jinja2_chat_extension.py`, `utils/type_serialization.py`.
**Covers:** `haystack/__init__.py`; `haystack/components/agents/`, `builders/`, `caching/`, `converters/`, `embedders/`, `evaluators/`, `extractors/`, `fetchers/`, `generators/`, `joiners/`, `preprocessors/`, `query/`, `rankers/`, `retrievers/`, `routers/`, `samplers/`, `validators/`, `writers/`; `haystack/core/component/`, `core/pipeline/`, `core/serialization.py`, `core/serialization_security.py`, `core/super_component/`, `core/type_utils.py`, `core/errors.py`; `haystack/dataclasses/`, `document_stores/`, `hooks/`, `tools/`, `tracing/`, `telemetry/`, `logging.py`, `marshal/`, `skill_stores/`, `testing/`, `token_counters/`, `utils/`, `version.py`, `lazy_imports.py`, `errors.py`, `evaluation/`, `data/abbreviations/`
