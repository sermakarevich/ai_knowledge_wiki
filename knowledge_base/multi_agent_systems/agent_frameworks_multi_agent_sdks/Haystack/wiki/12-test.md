[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Test
**In one sentence:** The `test/` tree is Haystack's unit and integration suite, mirroring the source layout with behavior-named tests, shared fixtures, serialization round-trips, and live-path gating (test/AGENTS.md:13).
## Key points
- Test files mirror the source layout as `test/components/<group>/test_{component}.py` and tests are named after the behavior they verify, with files split only when hard to navigate (test/AGENTS.md:13).
- Serialization is tested via public round trips — `component_to_dict`/`component_from_dict`, `to_dict()`/`from_dict()`, or constructors — avoiding hardcoded deep dicts (test/AGENTS.md:15).
- Splitter tests use real multi-chunk fixtures asserting exact ordered content, metadata, per-source `split_id`s, joined content equality, and `split_idx_start`/`_split_overlap` character ranges per `split_unit` (test/AGENTS.md:16).
- `haystack/core/pipeline/` changes are covered in the matching pipeline test module with end-to-end edge cases plus `Variadic`/`GreedyVariadic` socket-metadata regressions and fan-in order assertions (test/AGENTS.md:18).
- Sync `run` integration tests are paired with `run_async` tests, and OpenAI integration tests are skipped without `OPENAI_API_KEY` while non-live tests use dummy keys (test/AGENTS.md:19-20).
- The root `test/conftest.py` disables tracing by default, seeds all randomness via `set_all_seeds(0)`, extends the deserialization allowlist for test modules, and provides `in_memory_doc_store`, `waiting_component`, and `mock_tokenizer` fixtures (test/conftest.py:29-62).
- Fuzz targets under `test/fuzz/` feed raw bytes through `json.loads` into `Document.from_dict`, `document_matches_filter`, and `Pipeline.loads` via Atheris, treating only unexpected exception types as findings (test/fuzz/fuzz_document_from_dict.py:18-37).
---
## Test conventions (test/AGENTS.md, test/CLAUDE.md)
`test/CLAUDE.md` contains only `@AGENTS.md` (test/CLAUDE.md:1-2), delegating all guidance to `test/AGENTS.md`. Verbatim testing rules (test/AGENTS.md:13-22):
```
- Name tests after the behavior they verify and group them by behavior in the existing file mirroring the source layout (`test/components/<group>/test_{component}.py`); keep the suite minimal — one smoke/contract test for brittle live paths such as chat generators, preprocessors, and `test_agent.py` — and split a file only when it becomes hard to navigate
- Keep test imports at module scope and share `pytest` fixtures/helpers/constants only for truly common setup — prevents brittle coupling
- Test serialization via public round trips — use `component_to_dict`/`component_from_dict`, `to_dict()`/`from_dict()`, or constructors; avoid hardcoded deep dicts
- In splitter tests use real multi-chunk fixtures and assert exact ordered content, metadata, and per-source `split_id`s; assert the joined split content equals the input text; check `split_idx_start`/`_split_overlap` as character ranges into the original text for each `split_unit`
- Assert exception messages with `pytest.raises(..., match=...)`; fully match one related invalid case — catches user-visible error regressions while keeping tests readable
- Cover `haystack/core/pipeline/` changes in the matching pipeline test module with end-to-end edge cases (shorthands, early returns, errors, empty inputs, outputs); add regression tests for socket metadata around `Variadic`/`GreedyVariadic`; assert fan-in order from runtime semantics and use joiners when a custom order matters
- Pair sync `run` integration tests with `run_async` tests — keep async behavior covered
- Skip OpenAI integration tests without `OPENAI_API_KEY`; use dummy keys for non-live tests — keeps local and CI runs credential-free unless testing live
- Test PEP 604 unions (`X | Y`, `X | None`) with `typing.Union`/`Optional` — catches annotation-compat bugs
- Assert full dict shapes in `test/components/generators/chat/` — catches schema regressions
```
General rule: avoid `# type: ignore` in tests; narrow with `hasattr(...)` or `assert isinstance(...)` first (test/AGENTS.md:26).

## Shared fixtures (test/conftest.py)
Root conftest items (fully visible in chunk):

| Fixture / setup | What it does |
|---|---|
| `set_all_seeds(0)` | Seeds all randomness suite-wide (test/conftest.py:29) |
| `tracing.disable_tracing()` | Tracing off by default to avoid CI failures (test/conftest.py:32) |
| `allow_deserialization_module(...)` loop | Allows `test_*`, `*.test_*`, `test.*`, `pydantic`, `httpx` for deserialization tests (test/conftest.py:40-48) |
| `in_memory_doc_store` | Yields `InMemoryDocumentStore()`, shuts down after test (test/conftest.py:51-55) |
| `waiting_component` | Builds a `Waiter` component with `waited_for: int` output and sync+async `run` sleeping `wait_for` (test/conftest.py:58-72) |
| `mock_tokenizer` | `encode = text.split`, `decode = " ".join(tokens)` (test/conftest.py:75-81) |
| `haystack.testing.telemetry` imports | Autouse `block_telemetry_network_calls`, `tag_pipeline_telemetry_as_test`, `telemetry_instance` for whole suite (test/conftest.py:20-24) |

## Component tests (test/components/)
Each group has an `__init__.py` license-header file plus `test_*.py` modules (e.g. test/components/builders/__init__.py:1-4, test/components/agents/__init__.py:1-4). Truncated in this chunk (heads visible, bodies cut — see cut list below): `test_answer_builder.py`, `test_chat_prompt_builder.py`, `test_prompt_builder.py`, `test_csv_to_document.py`, `test_docx_file_to_document.py`, `test_json.py`, `test_output_adapter.py`, `test_pdfminer_to_document.py`, `test_pypdf_to_document.py`, `test_xlsx_to_document.py`, `test_image_utils.py`, all Azure/OpenAI embedder tests, `test_context_relevance_evaluator.py`, `test_document_ndcg.py`, `test_document_recall.py`, `test_faithfulness_evaluator.py`, `test_llm_evaluator.py`, both LLM extractor tests, `test_link_content_fetcher.py`, all chat-generator tests (`test_azure.py`, `test_azure_responses.py`, `test_fallback.py`, `test_llm.py`, `test_mock.py`, `test_openai.py`, `test_openai_async.py`, `test_openai_responses.py`, `test_openai_responses_conversion.py`), `conftest.py`, `test_openai_image_generator.py`, `test_utils.py`, `test_document_joiner.py`, `test_csv_document_splitter.py`, `test_document_cleaner.py`, `test_document_splitter.py`, `test_embedding_based_document_splitter.py`, `test_hierarchical_doc_splitter.py`, `test_markdown_header_splitter.py`, `test_python_code_splitter.py`, `test_recursive_splitter.py`, `test_query_expander.py`, `test_llm_ranker.py`, `test_meta_field_grouping_ranker.py`, `test_metafield.py`, `test_auto_merging_retriever.py`, `test_in_memory_bm25_retriever.py`, `test_multi_query_embedding_retriever.py`, `test_multi_query_embedding_retriever_async.py`, `test_multi_retriever.py`, both `test_sentence_window_retriever*.py`, `test_text_embedding_retriever.py`, `test_conditional_router.py`, `test_document_type_router.py`, `test_file_router.py`, `test_llm_messages_router.py`.
Fully visible examples:
- `CacheChecker` round-trip asserts `{"type": "haystack.components.caching.cache_checker.CacheChecker", "init_parameters": {"document_store": {...}, "cache_field": "url"}}` and `from_dict` type-checks `document_store`/`cache_field` (test/components/caching/test_cache_checker.py:20-62).
- `BranchJoiner(int).run(value=[2])` returns `{"value": 2}`; wrong types pass through unchecked; 0 or 3 inputs raise `ValueError("BranchJoiner expects only one input, but N were received.")` (test/components/joiners/test_branch_joiner.py:30-51).
- `StringJoiner` serializes as `{"type": "haystack.components.joiners.string_joiner.StringJoiner", "init_parameters": {}}` and `run("a")` returns `{"strings": ["a"]}` (test/components/joiners/test_string_joiner.py:12-34).
- `TopPSampler` rejects `min_top_k` of `-1, -10, 1.5, 2.0, "2", True, False` with `ValueError("min_top_k must be a non-negative integer or None")`, rejects `top_p=2.0` at init and run, and supports `score_field="similarity_score"` (test/components/samplers/test_top_p.py:28-53).
- `JsonSchemaValidator` tests use a GitHub-compare function-call fixture and schema requiring `function`/`type` with `basehead` pattern `^[^\\.]+(\\.{3}).+$` (test/components/validators/test_json_schema.py:8-39).
- `DocumentWriter` round-trip asserts `policy: "NONE"` default and `"SKIP"` custom with `DuplicatePolicy` (test/components/writers/test_document_writer.py:13-45).
- Image converter, HTML/Markdown/MSG/multi-file/PPTX/textfile converter tests and `test_utils.py` are fully included but assert per-format conversion details (chunk headers only summarized here).
- Retriever async variants (`test_auto_merging_retriever_async.py`, `test_filter_retriever*.py`, `test_multi_query_text_retriever*.py`, `test_text_embedding_retriever_async.py`, `test_in_memory_embedding_retriever.py`) and `test_document_length_router.py`, `test_metadata_router.py`, `test_lost_in_the_middle.py` are fully included.

## Agent tests (test/components/agents/)
Truncated in this chunk (imports, fixtures, and class names visible; bodies cut): `test_agent.py` (2357 lines), `test_agent_hitl.py` (384 lines), `test_agent_hooks.py` (909 lines), `test_state_class.py` (598 lines), `test_tool_calling.py` (1182 lines), `test_utils.py` (387 lines). Visible heads show:
- `test_agent.py` imports `Agent`, `_get_model_exit_reason`, `State`/`merge_lists`/`replace_values`, `_run_tool`, `ChatPromptBuilder`, `PromptBuilder`, `MockChatGenerator`, `OpenAIChatGenerator`, `BranchJoiner`, `ListJoiner`, `InMemoryBM25Retriever`, `ConditionalRouter`, `ComponentTool`/`SearchableToolset`/`Tool`/`warm_up_tools` and defines `weather_function`, `weather_tool`, `component_tool`, `make_agent` fixtures plus `MockChatGeneratorWithoutTools` / `MockChatGeneratorWithoutRunAsync` / `ToolAssertingChatGenerator` helpers and `TestAgentInit` asserting `resolved_state_schema` with `messages`/`step_count`/`token_usage`/`tool_call_counts`/`exit_reason`/`continue_run`/`stop_run`/`tools`/`hook_context`/`context_tokens` handlers (test/components/agents/test_agent.py:72-289).
- `test_agent_hitl.py` defines `MockUserInterface`, `addition_tool`, `confirmation_strategies`/`confirmation_hook` fixtures, asserts `Agent` accepts `hooks={"before_tool": [confirmation_hook]}` but rejects `before_llm`/`on_exit` with `ValueError("only supports")`, and round-trips `to_dict`/`from_dict` including `BlockingConfirmationStrategy`/`NeverAskPolicy`/`SimpleConsoleUI` (test/components/agents/test_agent_hitl.py:372-519).
- `test_agent_hooks.py` defines module-level `@hook` functions (`record_a`, `record_b`, `record_before_run`, `restore_step_count`, `record_on_exit`, `record_after_run`, `rewrite_query_into_brief`, `write_report`, `build_context`, `record_tool_calls`, `replace_pending_save_call`, `offload_tool_results`, `require_save`, `always_continue`, `stop_for_budget`, `critique`, `request_shorter_answer`) plus `LifecycleHook` with `warm_up`/`warm_up_async`/`close`/`close_async` counters and validation tests for invalid hook points and unwrapped functions (test/components/agents/test_agent_hooks.py:648-844).
- `test_state_class.py` covers `_is_list_type`, `merge_lists`, `_is_valid_type` (incl. PEP 604 `X | Y` / `X | None`), `_validate_schema`, and `State` get/set/has with `handler_override` (test/components/agents/test_state_class.py:988-1244).
- `test_tool_calling.py` imports `_build_tool_result_message`, `_inject_state_args`, `_merge_tool_outputs_into_state`, `_process_tool_output`, `_result_to_string`, `_run_tool`, `_run_tool_async`, `_schedule_tool_calls`, `_validate_and_prepare_tools` (test/components/agents/test_tool_calling.py:1316-1327).

## Core pipeline and component tests (test/core/)
- `test_sockets.py` builds components via `component_class("SomeComponent", input_types={"input_1": int, "input_2": int})` and asserts `Sockets` attribute access, `AttributeError` on `io.input_3`, and repr behavior (test/core/component/test_sockets.py:11-50).
- `test_types.py` asserts `InputSocket(name="value", type=DataFrame, default_value=...)` has `is_mandatory is False` because `==` on DataFrames is elementwise (test/core/component/test_types.py:11-15).
- `test_component_signature_validation.py` (95 lines) and `future_annotations_functions.py` (14 lines) are fully included.
- `pipeline_run.feature` is a Gherkin outline: `Given a pipeline <kind> / When I run the Pipeline / Then components are called with the expected inputs / And it should return the expected result` over ~26 `kind` rows (linear, complex forks/loops, default inputs, merging/non-merging branches, variadic, intermediate outputs) (test/core/pipeline/features/pipeline_run.feature:1-33).
- `test_telemetry_tagging.py` asserts pipeline runs report `"Pipeline run (3.x) (tests)"` via the real `Telemetry.send_event()` path to the `posthog.capture` mock (test/core/pipeline/test_telemetry_tagging.py:9-28).
- Breakpoint suites (`test_pipeline_breakpoints_*.py`, `conftest.py`), `features/README.md`, `features/conftest.py`, `test_draw.py`, `test_pipeline_crash_regular_pipeline_snapshot_is_raised.py`, `test_pipeline_lifecycle.py`, `test_tracing.py`, `test_type_syntax_compatibility.py`, `test_utils.py`, `test_validation_pipeline_io.py`, all `test/core/sample_components/test_*.py`, and `test_utils.py` (super-component) are fully included.
- Truncated (bodies cut): `test_component.py`, `test_async_pipeline.py`, `test_async_pipeline_stream.py`, `test_breakpoint.py`, `test_component_checks.py`, `test_pipeline.py`, `test_pipeline_base.py` (2939 lines), `test_super_component.py`, `test_serialization.py`, `test_serialization_security.py`, `test_type_utils.py`.

## Dataclasses, document stores, evaluation (test/dataclasses/, test/document_stores/, test/evaluation/)
- Fully included: `test_breakpoints.py`, `test_byte_stream.py`, `test_file_content.py`, `test_image_content.py`, `test_sparse_embedding.py`, `test_filter_policy.py`, `test_eval_run_result.py`.
- Truncated: `test_answer.py`, `test_chat_message.py`, `test_document.py`, `test_streaming_chunk.py`, `test_in_memory.py`.

## Fuzz harness (test/fuzz/)
Verbatim target shape, e.g. `fuzz_filters.py` (test/fuzz/fuzz_filters.py:7-33):
```
_DOCUMENT = Document(content="the quick brown fox", meta={"page": 1, "name": "fuzz"})
_EXPECTED = (FilterError, ValueError, TypeError, KeyError)
def TestOneInput(data: bytes) -> None: ... json.loads(data) ... document_matches_filter(filters, _DOCUMENT)
def main() -> None: ... atheris.Setup(sys.argv, TestOneInput) ... atheris.Fuzz()
```
- `fuzz_document_from_dict.py` targets `Document.from_dict` with `_EXPECTED = (ValueError, TypeError, KeyError)` (test/fuzz/fuzz_document_from_dict.py:14-37).
- `fuzz_pipeline_loads.py` targets `Pipeline.loads(data)` as YAML, expects `(DeserializationError, PipelineError, ValueError, TypeError, KeyError)` and tolerates known `AttributeError` on non-dict YAML documents (test/fuzz/fuzz_pipeline_loads.py:16-27).
- Seed corpora: `corpus/fuzz_document_from_dict/{flattened_meta,minimal,with_meta,with_score_embedding}.json` and `corpus/fuzz_filters/{comparison,content_equals,logical_and,logical_not_in}.json` (chunk headers).
- `test/fuzz/README.md` (53 lines) fully included.

## Hooks, marshal, skills (test/hooks/, test/marshal/, test/skill_stores/)
- Fully included: `budget/test_hooks.py`, `compaction/helpers.py` (89 lines), `compaction/test_utils.py`, `human_in_the_loop/test_dataclasses.py`, `test_policies.py`, `test_user_interfaces.py`, `test_from_function.py`, `test_invocation.py`, `test_utils.py`, `tool_result_offloading/test_policies.py`, `test_stores.py`, `test_yaml.py`, `skill_stores` `__init__` files.
- `YamlMarshaller` round-trips `{"key": "value", 1: 0.221, "list": [1, 2, 3], "tuple": (1, None, True), "dict": {"set": {False}}}` and raises `TypeError("basic Python types")` on `InvalidClass` payloads (test/marshal/test_yaml.py:14-48).
- Truncated: `compaction/test_hooks.py`, `test_sliding_window.py`, `test_summarization.py`, `test_tool_result_pruning.py`, `human_in_the_loop/test_hooks.py`, `test_strategies.py`, `tool_result_offloading/test_hooks.py`, `file_system/test_skill_store.py`.

## Fixtures, imports, logging, telemetry (test/test_files/, test/test_*.py)
- `test_lazy_importer_avoids_importing_unused_modules` asserts importing `OpenAIChatGenerator` pulls `chat.openai` but not `chat.azure` into `sys.modules`; `test_import_error_is_suppressed_and_deferred` asserts `LazyImport()._deferred` holds the `ImportError` with `pip install a_module` hint (test/test_imports.py:12-37).
- `test_pipeline_running` asserts `telemetry.send_event("Pipeline run (3.x)", {...components...})` fires once, is throttled within a minute, and refires after backdating `_last_telemetry_sent` (test/test_telemetry.py:19-61).
- `test_factory.py` asserts `document_store_class("MyStore")` defaults to `count_documents() == 0`, `filter_documents() == []`, `to_dict() == {"type": "haystack.testing.factory.MyStore", ...}` plus `documents`/`documents_count`/`bases`/`extra_fields` variants (test/testing/test_factory.py:9-47).
- `test_release_note_backticks.py` (92 lines) fully included; `test_logging.py` (946 lines) truncated.
- Static fixtures fully included: `csv/sample_{1,2,3}.csv`, `json_conversion_testfile.json`, `markdown/sample.md`, `txt/doc_{1,2,3,4}`, `yaml/test_pipeline.yaml`; HTML fixtures (`paul_graham_superlinear.html`, `what_is_haystack.html`) truncated.

## Testing utils, token counters, tools, tracing, utils
- Fully included: `test_approximate_counter.py`, `test_openai_counter.py`, `test_tiktoken_counter.py`, `token_counters/test_utils.py`, `test_tools_utils.py`, `test_logging_tracer.py`, `test_tracer.py`, `tracing/test_utils.py`, `tracing/utils.py`, `test_async_utils.py`, `test_auth.py`, `test_callable_serialization.py`, `test_deserialization.py`, `test_device.py`, `test_experimental.py`, `test_hf.py`, `test_http_client.py`, `test_jinja2_extensions.py`, `test_jinja2_sandbox.py`, `test_misc.py`, `test_url_validation.py`.
- `NullTracer` is the default `tracer.actual_tracer`; `ProxyTracer(provided_tracer=spying_tracer)` records `operation_name`, `parent_span`, merged tags; `enable_tracing`/`disable_tracing` swap the actual tracer (test/tracing/test_tracer.py:22-66).
- `SpyingSpan`/`SpyingTracer` in `tracing/utils.py` record spans in creation order with an `_open_spans` stack and `trace_id`/`span_id` correlation data (test/tracing/utils.py:12-60).
- Truncated: `skills/test_skill_toolset.py`, `test_agent_tool.py`, `test_component_tool.py`, `test_from_function.py`, `test_parameters_schema_utils.py`, `test_pipeline_tool.py`, `test_searchable_toolset.py`, `test_serde_utils.py`, `test_tool.py`, `test_toolset.py`, `test_base_serialization.py`, `test_filters.py`, `test_jinja2_chat_extension.py`, `test_requests_utils.py`, `test_type_serialization.py`.

**Covers:** test/AGENTS.md, test/CLAUDE.md, test/__init__.py, test/conftest.py, test/components/ (agents, builders, caching, converters, embedders, evaluators, extractors, fetchers, generators, joiners, preprocessors, query, rankers, retrievers, routers, samplers, validators, writers), test/core/ (component, pipeline incl. breakpoints/features, sample_components, super_component, serialization, type_utils), test/dataclasses/, test/document_stores/, test/evaluation/, test/fuzz/ (targets + corpus), test/hooks/ (budget, compaction, human_in_the_loop, tool_result_offloading), test/marshal/, test/skill_stores/, test/test_files/, test/test_imports.py, test/test_logging.py, test/test_release_note_backticks.py, test/test_telemetry.py, test/testing/, test/token_counters/, test/tools/, test/tracing/, test/utils/. 108 of 288 files truncated in chunk (listed per section above); no claims made about cut bodies.
