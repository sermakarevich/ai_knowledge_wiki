> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# examples
**In one sentence:** Runnable `@flow` / `Agent` cookbook demonstrating batch, approval-gated, MCP-frozen, and provider-backed usage patterns with keyless dry-runs.
## Key points
- `examples/` holds 34 source files rooted by `examples/__init__.py:1` (`"""Runnable examples for julep."""`) covering flows, agents, dotctx packages, and harnesses (05-examples.md:6-10).
- `cluster_labeling_flow.py` ports `apps/memory-api/mcp_memory_server/workflows/cluster_labeling.py` as a snapshot-read → bounded `each(..., max_parallel=3)` → compare-and-swap `write_label_snapshot` with `retries=` pipeline over `STORE_BATCH = ["store-clean", "store-stale", "store-missing"]` (examples/cluster_labeling_flow.py:15-22, examples/cluster_labeling_flow.py:74).
- Episode flows (`episode_summarizer/flow.py`, `episode_summary_flow.py`) read episodes via frozen MCP listings (`snapshot_from_listings`, `mcp_listings()`), branch on `episode_found` via `cond`, and fan out with `each(..., max_parallel=2, reducer=tally_statuses)` (examples/episode_summarizer/flow.py:1547-1583, examples/episode_summary_flow.py:2653-2665).
- Pure-only code-as-data demos (`grade_scores_flow.py`, `native_extract_flow.py`, `regex_extract_flow.py`) use no reasoners/tools, only custom `@pure` plus `each` with reducers (`tally_grades`, `merge_summaries`, `merge_extractions`) and `deploy(batch, tools=[])` (examples/grade_scores_flow.py:2825-2832, examples/grade_scores_flow.py:2910-2911, examples/native_extract_flow.py:3155-3156, examples/regex_extract_flow.py:3624-3625).
- `Agent`-facade cookbook (`research_assistant.py`, `support_triage.py`, `cma_managed_agent.py`, `multi_provider_agent.py`, `temporal_durable_agent.py`) contrasts keyless scripted loops (`budget_cost=8.0`), live CMA (`run_on_cma`), any-llm multi-provider (`make_local_reasoner`), and durable Temporal `AgentWorkflow` runs (examples/research_assistant.py:3695-3707, examples/cma_managed_agent.py:436-449, examples/multi_provider_agent.py:2975-2980, examples/temporal_durable_agent.py:4265-4283).
- dotctx packages (`dotctx/ticket_triage/`, `dotctx/issue_dedup/`) describe one model call via `settings.yaml` + `system.md`/`prompt.j2` + schema, loaded by `load_dotctx` / `load_rich_dotctx` and lowered by `reasoner_to_flow` to Pipeline/Feedback/Agent shapes (examples/dotctx_triage.py:777-782, examples/dotctx_triage.py:827-835, examples/dotctx_issue_dedup.py:704-720).
- `email_approval.py` enforces reversibility as `seq(call("draft_email"), human_gate(prompt="Approve outbound email?"), call("send_email"))` with `send_email` declared `effect: dangerous`, `idempotency: none`, `approval: required` behind `HUMAN_GATE_TOOL` (examples/email_approval.py:1282-1285, examples/email_approval.py:1271-1276).
---
## Batch `@flow` patterns
`examples/cluster_labeling_flow.py:56-66` imports the flow surface verbatim:
```python
from julep import (
    Reasoner,
    Deployment,
    deploy,
    each,
    flow,
    pure,
    switch,
    think,
    tool,
)
```
`examples/cluster_labeling_flow.py:74`:
```python
STORE_BATCH = ["store-clean", "store-stale", "store-missing"]
```
`examples/cluster_labeling_flow.py:181-224`:
```python
@tool(effect="read", idempotent=True)
def read_macrocluster_snapshot(store_id: str) -> dict[str, Any]:
```
`examples/cluster_labeling_flow.py:224-225`:
```python
@tool(effect="write", idempotent=True)
def write_label_snapshot(payload: dict[str, Any]) -> dict[str, Any]:
```
`examples/episode_summarizer/flow.py:1519-1521` freezes MCP refs:
```python
read_episode = mcp_tool(MCP_SERVER, "read-episode")
write_summary = mcp_tool(MCP_SERVER, "write-summary")
write_one_liner = mcp_tool(MCP_SERVER, "write-one-liner")
```
`examples/episode_summarizer/flow.py:1576-1583`:
```python
@flow
def batch(episode_ids: list[str]) -> dict[str, Any]:
    return each(
        summarize_one,
        episode_ids,
        max_parallel=2,
        reducer=tally_statuses,
    )
```
`examples/episode_summary_flow.py:2581-2582` uses the older two-tool vocabulary (examples/episode_summary_flow.py:2581-2582):
```python
read_episode = mcp_tool(MCP_SERVER, "read_episode")
write_summary_surfaces = mcp_tool(MCP_SERVER, "write_summary_surfaces")
```
`examples/episode_summary_flow.py:2524` and `examples/episode_summarizer/flow.py:1475-1476` pin batches/models:
```python
EPISODE_BATCH = ["ep-1001", "ep-1002", "ep-1003", "ep-9999"]
```
```python
SUMMARIZER = os.environ.get("EPISODE_SUMMARIZER_MODEL", "anthropic:claude-sonnet-5")
ONE_LINER = os.environ.get("EPISODE_ONE_LINER_MODEL", "openai:gpt-4o-mini")
```
`examples/grade_scores_flow.py:2856-2858`, `examples/grade_scores_flow.py:2899-2907`:
```python
@pure("cad.demo.normalize_record.v1")
def normalize_record(record: dict[str, Any]) -> dict[str, Any]:
```
```python
@flow
def grade_record(record: dict[str, Any]) -> dict[str, Any]:
    clean = normalize_record(record)
    return grade_one(clean)
```
```python
@flow
def batch(records: list[dict[str, Any]]) -> dict[str, Any]:
    return each(grade_record, records, max_parallel=4, reducer=tally_grades)
```
`examples/fixtures/episode_mcp_listings.json:2765-2766` freezes the `episodes` server with `read_episode` + `write_summary_surfaces` (examples/fixtures/episode_mcp_listings.json:2764-2817).

## Agent-facade cookbook
`examples/research_assistant.py:3662-3663` and `examples/support_triage.py:4076-4077`:
```python
@tool(effect="read", idempotent=True)
def web_search(query: str) -> list[dict[str, str]]:
```
```python
@tool(effect="read", idempotent=True)
def search_kb(ticket: str) -> dict[str, str]:
```
`examples/research_assistant.py:3695-3703`:
```python
def build() -> Agent:
    return Agent(
        "scripted-research-assistant",
        tools=[web_search],
        name="cookbook_research_assistant",
        llm=scripted_llm,
        budget_cost=8.0,
        instructions="Gather two fixed sources, then synthesize a short answer.",
    )
```
`examples/cma_managed_agent.py:401-402` and `examples/cma_managed_agent.py:436-449`:
```python
MODEL = "claude-haiku-4-5-20251001"
QUESTION = "What is the weather in Tokyo right now, in Fahrenheit?"
```
```python
def run_demo(*, client: Optional[CMAClient] = None) -> Optional[dict[str, Any]]:
```
Live CMA requires `export ANTHROPIC_API_KEY=sk-ant-...` plus `pip install 'julep[cma]'` and no-ops returning `None` without a key (examples/cma_managed_agent.py:379-389, examples/cma_managed_agent.py:442-444).
`examples/multi_provider_agent.py:2975-2980`:
```python
MODELS: list[tuple[str, str]] = [
    ("anthropic:claude-haiku-4-5-20251001", "ANTHROPIC_API_KEY"),
    ("openai:gpt-4o-mini", "OPENAI_API_KEY"),
    ("groq:llama-3.3-70b-versatile", "GROQ_API_KEY"),
    ("gemini:gemini-2.5-flash", "GEMINI_API_KEY"),
]
```
`examples/multi_provider_agent.py:3043` uses `llm=make_local_reasoner()` with `budget_cost=30.0` (examples/multi_provider_agent.py:3015-3044).
`examples/temporal_durable_agent.py:4269` and `examples/temporal_durable_agent.py:4271-4276`:
```python
agent = Agent(reasoner="triage-controller", tools=TOOLS, name="triage_agent", max_rounds=6)
```
```python
ctx = WorkerContext(
    tool_urls={t.name: f"http://127.0.0.1:{TOOL_PORT}/{t.name}" for t in TOOLS},
    llm=scripted_controller,
    capabilities=agent.deployment().capabilities,  # resolveAgentSpec grants from here
)
```
`examples/reasoner_batch_anthropic.py:3278` and `examples/reasoner_batch_openai.py:3464` share the batchable shape (examples/reasoner_batch_anthropic.py:3277-3279, examples/reasoner_batch_openai.py:3463-3465):
```python
flow = think("batch_sentiment", ann=Ann(batchable=True))
```
with `N = 4`, `TEMPORAL_HOST = "localhost:7233"`, and shared `DEMO_PRINCIPAL = {"qos": "BATCH", ...}` partitioning (examples/reasoner_batch_anthropic.py:3212-3227).
`examples/session_demo.py:3815-3817`:
```python
MODEL = "anthropic:claude-haiku-4-5-20251001"
REASONER = "session_demo.assistant"
CODEWORD = "BANANA"
```
driven as `local` / `temporal` / `cma` backends proving `STATEFUL_RECALL=yes` (examples/session_demo.py:3744-3754, examples/session_demo.py:3977-3979).

## dotctx one-call packages
`examples/dotctx/ticket_triage/settings.yaml:642-658`:
```yaml
name: ticket_triage
model: anthropic:claude-haiku-4-5-20251001
temperature: 0.0
system_file: system.md
schema_file: schema.json
# max_rounds: 3   # uncomment -> Feedback shape (bounded refinement loop)
# agent: true     # uncomment -> Agent shape (open-ended controller loop)
```
| key | value in `ticket_triage/settings.yaml` |
|---|---|
| `name` | `ticket_triage` (examples/dotctx/ticket_triage/settings.yaml:642) |
| `model` | `anthropic:claude-haiku-4-5-20251001` (examples/dotctx/ticket_triage/settings.yaml:647) |
| `temperature` | `0.0` (examples/dotctx/ticket_triage/settings.yaml:649) |
| `system_file` / `schema_file` | `system.md` / `schema.json` (examples/dotctx/ticket_triage/settings.yaml:653-654) |
`examples/dotctx/issue_dedup/settings.yaml:571-586`:
```yaml
name: issue_dedup
model: anthropic:claude-haiku-4-5-20251001
temperature: 0.1
output_retries: 1
max_rounds: 4
require_tool_call: true
```
`examples/dotctx_issue_dedup.py:698-701`:
```python
HERE = os.path.dirname(os.path.abspath(__file__))
DOTCTX_DIR = os.path.join(HERE, "dotctx", "issue_dedup")
ALIAS = "search_similar_posts"
WIRE_TOOL = "tracker/search-similar-posts"
```
`examples/dotctx/issue_dedup/tools.pyi:598-606` declares only `def search_similar_posts(query: str) -> list[dict]:` (examples/dotctx/issue_dedup/tools.pyi:598-607); `examples/dotctx/issue_dedup/schema.pyi:559-563` declares `action: Literal["create", "comment", "upvote"]` with optional `matched_post_id`, `title`, `comment`, required `reason` (examples/dotctx/issue_dedup/schema.pyi:559-563).

## Approval-gated and native/wasm flows
`examples/email_approval.py:1282-1285`:
```python
def build() -> Deployment:
    # Reversibility rule: every path to send_email is dominated by human_gate().
    flow = seq(call(TOOL_DRAFT_EMAIL), human_gate(prompt="Approve outbound email?"), call(TOOL_SEND_EMAIL))
    return deploy(flow, snapshot(), capabilities=capabilities())
```
`examples/native_extract_flow.py:3107-3112` and `examples/regex_extract_flow.py:3580-3584` declare env-pinned pures:
```python
@pure("cad.demo.native_summarize_scores.v1")
# /// script
# dependencies = ["numpy==2"]
# requires-python = ">=3.11"
# ///
```
```python
@pure("cad.demo.extract_emails.v1")
# /// script
# dependencies = ["regex==2024.11.6"]
# requires-python = ">=3.11"
# ///
```

## El Nino swarm and episode tooling
`examples/elnino/swarm.py:939-971` composes `hedge`, `quorum`, `sub`, `app`, `stage`, `human_gate` with `ZONE_FANOUT = 12` (examples/elnino/swarm.py:939-976); forecast diversity uses three registered reasoners `forecast_interp_gfs` / `forecast_interp_ecmwf` / `forecast_interp_regional` (examples/elnino/swarm.py:1124-1146).
`examples/episode_summarizer/tools_server.py:2210-2213`:
```python
MCP_SERVER = "episodes"
MCP_AUDIENCE = MCP_SERVER
MCP_PATH = "/mcp"
MISSING_EPISODE_ID = "ep-missing"
```
`examples/episode_summarizer/README.md:1364-1366` keyless demo is `uv run --no-sync python -m examples.episode_summarizer.flow` (examples/episode_summarizer/README.md:1359-1366); live harness needs `ANTHROPIC_API_KEY`, `temporal` CLI, and PostgreSQL / `EPISODE_E2E_PG_DSN` (examples/episode_summarizer/README.md:1382-1394).

## Truncated sources (not guessed)
The chunk truncates four files, so claims above avoid their cut regions: `examples/cluster_labeling_flow.py` (458 lines, cut at `tally_cluster_label_statuses`), `examples/elnino/swarm.py` (757 lines, cut after tool refs), `examples/episode_summarizer/harness.py` (986 lines, cut after API-wait helpers), `examples/session_demo.py` (348 lines, cut in CMA backend).

**Covers:** `examples/__init__.py`, `examples/cluster_labeling_flow.py`, `examples/cma_managed_agent.py`, `examples/dotctx/issue_dedup/prompt.j2`, `examples/dotctx/issue_dedup/schema.pyi`, `examples/dotctx/issue_dedup/settings.yaml`, `examples/dotctx/issue_dedup/tools.pyi`, `examples/dotctx/ticket_triage/schema.json`, `examples/dotctx/ticket_triage/settings.yaml`, `examples/dotctx/ticket_triage/system.md`, `examples/dotctx_issue_dedup.py`, `examples/dotctx_triage.py`, `examples/elnino/__init__.py`, `examples/elnino/swarm.py`, `examples/email_approval.py`, `examples/episode_summarizer/README.md`, `examples/episode_summarizer/__init__.py`, `examples/episode_summarizer/flow.py`, `examples/episode_summarizer/harness.py`, `examples/episode_summarizer/run_live.py`, `examples/episode_summarizer/tools_server.py`, `examples/episode_summarizer/worker_context.py`, `examples/episode_summary_flow.py`, `examples/fixtures/episode_mcp_listings.json`, `examples/grade_scores_flow.py`, `examples/multi_provider_agent.py`, `examples/native_extract_flow.py`, `examples/reasoner_batch_anthropic.py`, `examples/reasoner_batch_openai.py`, `examples/regex_extract_flow.py`, `examples/research_assistant.py`, `examples/session_demo.py`, `examples/support_triage.py`, `examples/temporal_durable_agent.py`
