[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Examples
**In one sentence:** The `examples/` component is a set of nine runnable scripts that demonstrate how to turn plain Python functions into production-grade Prefect flows with retries, observability, assets, concurrency limits, approvals, and AI-agent integration.
## Key points
- Provides a minimal `@flow`-only starter (`hello`) that registers a flow run and tracks inputs, outputs, logs, and tags with zero boilerplate (examples/hello_world.py:34, examples/hello_world.py:49).
- Demonstrates the canonical Extract-Transform-Load shape with `@task`-wrapped `fetch_page` / `to_dataframe` / `save_csv` orchestrated by an `etl` flow, including `retries=3` with backoff on the extract step (examples/run_api_sourced_etl.py:73, examples/run_api_sourced_etl.py:126).
- Shows web-scraping as plain `requests` + `BeautifulSoup` plus two decorators, separating retryable network I/O (`fetch_html(retries=3)`) from parsing (`parse_article`) and composing them in a `scrape` flow (examples/simple_web_scraper.py:44, examples/simple_web_scraper.py:94).
- Demonstrates dbt orchestration via `prefect-dbt` (`PrefectDbtRunner`, `PrefectDbtSettings`) with cached project download (`build_dbt_project`), DuckDB `profiles.yml` generation, and a `dbt_flow` running `deps → seed → run → test` (examples/run_dbt_with_prefect.py:100, examples/run_dbt_with_prefect.py:190, examples/run_dbt_with_prefect.py:230).
- Demonstrates asset-based pipelines with `@materialize` and `Asset(key=...)`, where function parameters declare dependencies (`process_data(raw_data)`, `create_analytics(processed_data)`) and a flow materializes `raw → processed → analytics` with markdown artifacts (examples/atproto_dashboard_with_prefect_assets.py:63, examples/atproto_dashboard_with_prefect_assets.py:74, examples/atproto_dashboard_with_prefect_assets.py:164).
- Demonstrates per-worker local-resource control with server-coordinated Global Concurrency Limits, acquiring `concurrency(f"gpu:{worker_id}", occupy=1)` only inside the GPU-bound `run_ml_model` task while `download_image` / `save_results` run unconstrained (examples/per_worker_task_concurrency.py:58, examples/per_worker_task_concurrency.py:82, examples/per_worker_task_concurrency.py:94).
- Demonstrates resumable operations two ways: a Cloud webhook + automation that returns a failed run to `Scheduled` on PR merge (Jinja `flow_run_id` extraction, `github.pull_request.closed` + `pr.merged == True`), and a database-cleanup flow with switchable `human` (`pause_flow_run` + `RunInput` form) vs `ai` (pydantic-ai + MCP investigation) approval (examples/resume_flow_run_on_pr_merge.py:92, examples/ai_database_cleanup_with_approval.py:65, examples/ai_database_cleanup_with_approval.py:97, examples/ai_database_cleanup_with_approval.py:196).
- Demonstrates durable AI workflows by wrapping `pydantic-ai` agents in `PrefectAgent` with per-operation `TaskConfig` retry/timeout policies, structured `BaseModel` outputs, and agent tools auto-wrapped as tasks (examples/ai_data_analyst_with_pydantic_ai.py:58, examples/ai_data_analyst_with_pydantic_ai.py:172, examples/ai_data_analyst_with_pydantic_ai.py:200).

---
## Hello world starter
Minimal flow showing the `@flow` decorator, `log_prints`, and `tags` (examples/hello_world.py:34, examples/hello_world.py:49):

```python
@flow(log_prints=True)
def hello(name: str = "Marvin") -> None:
    """Log a friendly greeting."""
    print(f"Hello, {name}!")
```

```python
if __name__ == "__main__":
    with tags("test"):
        hello()
        hello("Marvin")
        crew = ["Zaphod", "Trillian", "Ford"]
        for name in crew:
            hello(name)
```

Each call registers a flow run tracking inputs, outputs, logs, state, and tags; the same file hot-reloads on re-run with no image builds (examples/hello_world.py:65).

## API-sourced ETL
Three functions plus two decorators: `fetch_page` (extract with retries), `to_dataframe` (transform), `save_csv` (load), orchestrated by `etl` (examples/run_api_sourced_etl.py:73, examples/run_api_sourced_etl.py:126):

```python
@task(retries=3, retry_delay_seconds=[2, 5, 15])
def fetch_page(page: int, api_base: str, per_page: int) -> list[dict[str, Any]]:
    """Return a list of article dicts for a given page number."""
    url = f"{api_base}/articles"
    params = {"page": page, "per_page": per_page}
    print(f"Fetching page {page} …")
    response = httpx.get(url, params=params, timeout=30)
    response.raise_for_status()
    return response.json()
```

```python
@task
def to_dataframe(raw_articles: list[list[dict[str, Any]]]) -> pd.DataFrame:
    """Flatten & normalise JSON into a tidy DataFrame."""
```

```python
@task
def save_csv(df: pd.DataFrame, path: Path) -> None:
    """Persist DataFrame to disk then log a preview."""
    df.to_csv(path, index=False)
    print(f"Saved {len(df)} rows ➜ {path}\n\nPreview:\n{df.head()}\n")
```

```python
@flow(name="devto_etl", log_prints=True)
def etl(api_base: str, pages: int, per_page: int, output_file: Path) -> None:
    """Run the end-to-end ETL for *pages* of articles."""
```

Default run config is `api_base = "https://dev.to/api"`, `pages = 3`, `per_page = 30`, `output_file = Path("devto_articles.csv")` (examples/run_api_sourced_etl.py:149).

## Simple web scraper
Standard `requests` + `BeautifulSoup` with network I/O and parsing split so each is independently retryable/observable (examples/simple_web_scraper.py:44, examples/simple_web_scraper.py:56):

```python
@task(retries=3, retry_delay_seconds=2)
def fetch_html(url: str) -> str:
    """Download page HTML (with retries)."""
    print(f"Fetching {url} …")
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    return response.text
```

```python
@task
def parse_article(html: str) -> str:
    """Extract article text, skipping code blocks."""
```

```python
@flow(log_prints=True)
def scrape(urls: list[str] | None = None) -> None:
    """Scrape and print article content from URLs."""
    if urls:
        for url in urls:
            content = parse_article(fetch_html(url))
            print(content if content else "No article content found.")
```

HTML passes between tasks in memory with no external storage (examples/simple_web_scraper.py:118).

## dbt model orchestration
Self-contained dbt Core (DuckDB) lifecycle using `prefect-dbt`, with no git client or global dbt config required (examples/run_dbt_with_prefect.py:100, examples/run_dbt_with_prefect.py:157, examples/run_dbt_with_prefect.py:190):

```python
@task(
    retries=2,
    retry_delay_seconds=5,
    log_prints=True,
    cache_key_fn=_project_cache_key,
    cache_expiration=timedelta(hours=1),
)
def build_dbt_project(repo_zip_url: str = DEFAULT_REPO_ZIP) -> Path:
```

```python
@task(retries=2, retry_delay_seconds=5, log_prints=True)
def create_dbt_profiles(project_dir: Path) -> None:
```

```python
@task(retries=2, retry_delay_seconds=5, log_prints=True)
def run_dbt_commands(commands: list[str], project_dir: Path) -> None:
    settings = PrefectDbtSettings(
        project_dir=str(project_dir),
        profiles_dir=str(project_dir),
    )
    runner = PrefectDbtRunner(settings=settings)
    for command in commands:
        print(f"Executing: dbt {command}")
        runner.invoke(command.split())
        print(f"Completed: dbt {command}\n")
```

```python
@flow(name="dbt_flow", log_prints=True)
def dbt_flow(repo_zip_url: str = DEFAULT_REPO_ZIP) -> None:
```

| Item | Value |
|---|---|
| `DEFAULT_REPO_ZIP` | `https://github.com/PrefectHQ/examples/archive/refs/heads/examples-markdown.zip` |
| `PROJECT_DIR` | `Path(__file__).parent / "prefect_dbt_project"` |
| `build_dbt_project` cache | `cache_key_fn=_project_cache_key`, `cache_expiration=timedelta(hours=1)`; key folds `PROJECT_DIR.exists()` into the URL so a deleted directory forces re-download |
| DuckDB profile | `demo.outputs.dev: {type: duckdb, path: <project_dir>/demo.duckdb, threads: 1}`, `target: dev` |
| `dbt_flow` steps | `build_dbt_project` → `create_dbt_profiles` → `run_dbt_commands(["deps", "seed", "run", "test"])` |

## Social analytics dashboard with Assets
Declarative pipeline where `@materialize` turns functions into versioned, cacheable assets and parameters declare dependencies (examples/atproto_dashboard_with_prefect_assets.py:63, examples/atproto_dashboard_with_prefect_assets.py:74, examples/atproto_dashboard_with_prefect_assets.py:96):

```python
raw_data_asset = Asset(key="pipeline://raw_data")
processed_data_asset = Asset(key="pipeline://processed_data")
analytics_asset = Asset(key="pipeline://analytics")
```

```python
@materialize(raw_data_asset)
def fetch_raw_data() -> dict[str, Any]:
    """Fetch raw data from an external source."""
```

```python
@materialize(processed_data_asset)
def process_data(raw_data: dict[str, Any]) -> dict[str, Any]:
    """Process raw data into a structured format with automatic dependency tracking."""
```

```python
@materialize(analytics_asset)
def create_analytics(processed_data: dict[str, Any]) -> dict[str, Any]:
    create_markdown_artifact(
        key="analytics-summary",
        markdown=dedent(...),
        description="Analytics summary for this pipeline run",
    )
```

```python
@flow(name="asset-pipeline-demo", log_prints=True)
def run_asset_pipeline() -> dict[str, Any]:
    raw = fetch_raw_data()
    processed = process_data(raw)
    analytics = create_analytics(processed)
```

Full implementation (ATProto API, S3-backed assets, dbt + DuckDB, Streamlit) lives at `https://github.com/zzstoatzz/atproto-dashboard`; this file is the simplified local-storage pattern (examples/atproto_dashboard_with_prefect_assets.py:36).

## Per-worker task concurrency
Limits only the GPU-bound step via a worker-scoped Global Concurrency Limit coordinated by the server across flow-run subprocesses (examples/per_worker_task_concurrency.py:42, examples/per_worker_task_concurrency.py:82, examples/per_worker_task_concurrency.py:94):

```python
def get_worker_id() -> str:
    return os.getenv("WORKER_ID", "default")
```

```python
@task
def download_image(image_id: int) -> dict:
    """Download an image from storage. Network-bound, no local resource contention."""
```

```python
@task
def run_ml_model(data: dict) -> dict:
    worker_id = get_worker_id()
    image_id = data["image_id"]
    # Limit key includes worker ID: each worker has its own limit
    with concurrency(f"gpu:{worker_id}", occupy=1):
        logger.info(f"Image {image_id}: running ML inference (GPU)...")
        time.sleep(3)  # simulate model inference
    return {**data, "predictions": [0.9, 0.1]}
```

```python
@flow(log_prints=True)
def process_image(image_id: int = 1) -> str:
    image = download_image(image_id)
    predictions = run_ml_model(image)
    result = save_results(predictions)
    return result
```

| Setup step | Command |
|---|---|
| Create per-machine limit | `prefect gcl create gpu:gpu-1 --limit 2` (repeat per worker, e.g. `gpu:gpu-2`) |
| Create pool / deploy | `prefect work-pool create ml-pool --type process` then `prefect deploy --all` |
| Start workers | `WORKER_ID=gpu-1 prefect worker start --pool ml-pool --limit 10` (one unique `WORKER_ID` per machine) |
| Submit | `prefect deployment run process-image/process-image --param image_id=$i --timeout 0` |

`--limit 10` allows 10 concurrent flow runs while the GCL holds only ~2 in the ML step (examples/per_worker_task_concurrency.py:151).

## Resume flow run on PR merge (Cloud webhooks)
Prefect Cloud-only pattern: GitHub PR `closed` event → webhook Jinja transform → `github.pull_request.closed` automation → failed run returns to `Scheduled` (examples/resume_flow_run_on_pr_merge.py:9, examples/resume_flow_run_on_pr_merge.py:33, examples/resume_flow_run_on_pr_merge.py:92):

```jinja
{
  "event": "github.{{ headers.get('x-github-event', 'unknown') }}.{{ body.action|default('no-action') }}",
  "resource": {
    "prefect.resource.id": "{% set frid = body.pull_request.body|flow_run_id %}{% if frid %}prefect.flow-run.{{ frid }}{% else %}github.pr.{{ body.pull_request.number|default(0) }}{% endif %}",
    "pr.number": "{{ body.pull_request.number|default(0) }}",
    "pr.merged": "{{ body.pull_request.merged|default(false) }}",
    "pr.title": "{{ body.pull_request.title|default('')|truncate(100) }}"
  }
}
```

| Automation field | Value |
|---|---|
| Trigger type | Event |
| Event name | `github.pull_request.closed` |
| Resource | `prefect.resource.id` starting with `prefect.flow-run.` |
| Resource labels | `pr.merged` equals `True` |
| Action type | Change flow run state |
| New state | Scheduled |
| Force | Yes (required to transition from Failed) |

Example workload reads `config.json` and raises `ValueError(f"Flow failed: {error}")` when an `error` key is present; the fixer pastes the run URL into the PR body, merges, and the automation resumes it (examples/resume_flow_run_on_pr_merge.py:92).

## Database cleanup with human-or-AI approval
Retention policy as a Pydantic model (auto UI form), then a `database-cleanup` flow with pluggable `human` vs `ai` approval (examples/ai_database_cleanup_with_approval.py:65, examples/ai_database_cleanup_with_approval.py:90, examples/ai_database_cleanup_with_approval.py:129, examples/ai_database_cleanup_with_approval.py:196):

```python
class RetentionConfig(BaseModel):
    """Define what to clean and how."""
    retention_period: timedelta = Field(
        default=timedelta(days=30), description="How far back to keep flow runs"
    )
    states_to_clean: list[str] = Field(
        default=["Completed", "Failed", "Cancelled"],
        description="Which states to clean",
    )
    batch_size: int = Field(default=100, ge=10, le=1000)
    dry_run: bool = Field(default=False, description="Preview without deleting")
    approval_type: Literal["human", "ai"] = Field(
        default="human", description="Human form or AI agent approval"
    )
```

```python
class CleanupApproval(RunInput):
    """Human approval form for cleanup operations."""
    approve: bool = Field(default=False)
    notes: str = Field(default="", description="Why approve/reject?")
```

```python
@flow(name="human-approval")
def get_human_approval(preview: str, count: int) -> tuple[bool, str]:
    approval = pause_flow_run(
        wait_for_input=CleanupApproval.with_initial_data(
            description=f"**Preview ({count} runs):**\n{preview}"
        ),
        timeout=3600,
    )
    return approval.approve, approval.notes
```

```python
class CleanupDecision(BaseModel):
    """Structured AI decision."""
    approved: bool
    confidence: float = Field(ge=0.0, le=1.0)
    reasoning: str
    concerns: list[str] | None = None
```

```python
def create_cleanup_agent() -> PrefectAgent[None, CleanupDecision]:
    mcp_server = MCPServerStdio(
        "prefect", "uvx", args=["--from", "prefect-mcp", "prefect-mcp-server"]
    )
    agent = Agent(
        model=AnthropicModel("claude-sonnet-4-5-20250929"),
        output_type=CleanupDecision,
        system_prompt=AGENT_PROMPT,
        mcp_servers=[mcp_server],
    )
    return PrefectAgent(
        agent,
        model_task_config=TaskConfig(retries=2, timeout_seconds=120.0),
    )
```

The main flow filters with `FlowRunFilter(start_time=FlowRunFilterStartTime(before_=cutoff), state=FlowRunFilterStateName(any_=config.states_to_clean))`, previews the first 5 runs, branches on `config.approval_type`, honors `dry_run`, then deletes in `batch_size` batches with `0.1`s rate limiting, treating `ObjectNotFound` as success (examples/ai_database_cleanup_with_approval.py:196).

## AI data analyst with pydantic-ai
`PrefectAgent` wraps a `pydantic-ai` agent so `agent.run` is a flow, LLM calls are tasks with retries, and tool calls are separate tasks (examples/ai_data_analyst_with_pydantic_ai.py:58, examples/ai_data_analyst_with_pydantic_ai.py:172, examples/ai_data_analyst_with_pydantic_ai.py:198):

```python
def calculate_statistics(ctx: RunContext[pd.DataFrame], column: str) -> dict[str, Any]:
    """Calculate descriptive statistics for a column."""
```

```python
def detect_anomalies(
    ctx: RunContext[pd.DataFrame], column: str, threshold: float = 3.0
) -> list[dict[str, Any]]:
    """Detect anomalies using standard deviation method."""
```

```python
def get_column_info(ctx: RunContext[pd.DataFrame]) -> dict[str, Any]:
    """Get overview of all columns in the dataset."""
```

```python
class DataAnalysis(BaseModel):
    """Structured analysis results from the AI agent."""
    summary: str = Field(description="High-level summary of the dataset")
    key_findings: list[str] = Field(
        description="Key findings discovered from the data", min_length=3, max_length=5
    )
    recommendations: list[str] = Field(
        description="Actionable recommendations based on the findings",
        min_length=3,
        max_length=5,
    )
    columns_analyzed: list[str] = Field(
        description="List of columns that were analyzed"
    )
```

```python
agent = Agent(
    "openai:gpt-4o",
    name="data-analyst-agent",
    output_type=DataAnalysis,
    deps_type=pd.DataFrame,
    tools=[calculate_statistics, detect_anomalies, get_column_info],
    system_prompt=(
        "You are an expert data analyst. Analyze the provided dataset using "
        "the available tools. Focus on finding meaningful patterns, anomalies, "
        "and actionable insights. Always start by understanding the dataset "
        "structure with get_column_info."
    ),
)
return PrefectAgent(
    agent,
    model_task_config=TaskConfig(
        retries=3,
        retry_delay_seconds=[1.0, 2.0, 4.0],
        timeout_seconds=60.0,
    ),
    tool_task_config=TaskConfig(
        retries=2,
        retry_delay_seconds=[0.5, 1.0],
    ),
)
```

```python
@task
def create_sample_dataset() -> pd.DataFrame:
```

```python
@flow(name="ai-data-analyst", log_prints=True)
async def analyze_dataset_with_ai() -> DataAnalysis:
    df = create_sample_dataset()
    agent = create_data_analyst_agent()
    result = await agent.run(
        "Analyze this sales dataset. Identify patterns, anomalies, and provide recommendations.",
        deps=df,
    )
    print(result.output)
    return result.output
```

Serving (`analyze_dataset_with_ai.serve(name="ai-data-analyst-deployment", tags=["ai", "pydantic-ai", "data-analysis"])`) unlocks transactional idempotency: retried runs skip completed tasks and re-execute only failures (examples/ai_data_analyst_with_pydantic_ai.py:286).

## Truncation note
The source chunk truncates two files, so contents past the cut are not described here: `examples/ai_data_analyst_with_pydantic_ai.py` (cut after ~348-line mark, 346 characters omitted) and `examples/run_dbt_with_prefect.py` (cut at the `run_dbt_commands(["` invocation, 3762 characters omitted) (08-examples.md:351, 08-examples.md:1774).

**Covers:** `examples/ai_data_analyst_with_pydantic_ai.py`, `examples/ai_database_cleanup_with_approval.py`, `examples/atproto_dashboard_with_prefect_assets.py`, `examples/hello_world.py`, `examples/per_worker_task_concurrency.py`, `examples/resume_flow_run_on_pr_merge.py`, `examples/run_api_sourced_etl.py`, `examples/run_dbt_with_prefect.py`, `examples/simple_web_scraper.py`
