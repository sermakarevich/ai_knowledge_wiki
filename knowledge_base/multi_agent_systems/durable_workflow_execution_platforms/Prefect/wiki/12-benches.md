[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Benches
**In one sentence:** The `benches/` directory holds pytest-benchmark and standalone timing harnesses that measure flow/task orchestration, cold imports, CLI startup, and server query paths.
## Key points
- Benchmarks run on `pytest-benchmark` and are launched via `python benches`, with subset (`python benches <file>`) and passthrough (`python benches --<option>=<value>`) forms (benches/README.md:11-17).
- Benchmarks do _not_ use a temporary database by default; the operator must provide a target API or database or current settings are used (benches/README.md:19).
- The `benches/__main__.py` runner shells out to `pytest --no-cov --timeout=180` with fixed `--benchmark-group-by=func --benchmark-columns=mean,stddev,min,max,rounds --benchmark-sort=mean --benchmark-min-rounds=1` flags (benches/__main__.py:42-51).
- `bench_block_schemas.py` compares pre-PR linear `next()` checksum lookup (`O(M*K*N)`) against a one-time `checksum_index` dict build plus `dict.get()` (`O(N+M*K)`) on synthetic in-memory `BlockSchema` rows with no database (benches/bench_block_schemas.py:78-92).
- `bench_count_flow_runs.py` compares the verbatim pre-PR `count_flow_runs` body (correlated `EXISTS` per filter via `_apply_flow_run_filters`) against the JOIN-based fast path when `task_run_filter` is absent, timing full query construction, compilation, and execution (benches/bench_count_flow_runs.py:313-323).
- `bench_flows.py` / `bench_tasks.py` benchmark `flow`/`task` decorator cost, flow calls (including `timeout_seconds: 10`), submitted/called/async tasks, and subflows/concurrent subflows at parametrized scales (benches/bench_flows.py:667-765; benches/bench_tasks.py:895-919).
- `bench_import.py` measures cold imports from an empty `sys.modules` via `benchmark.pedantic(setup=_reset_to_cold_state, rounds=1, warmup_rounds=0, iterations=1)` over 7 leaf modules plus `from prefect import flow` (benches/bench_import.py:771-799, 811-877).
- `bench_cli.py` and `cli-bench.toml` cover CLI startup: four `subprocess.check_call(["prefect", ...])` benches (`--help`, `version`, `--version`, `profile ls`) plus a 28-command `python-cli-bench` config with `import_path = "prefect.cli"` (benches/bench_cli.py:285-298; benches/cli-bench.toml:929-932).
---
## Runner (`README.md`, `__main__.py`)
How to run (verbatim, benches/README.md:11-19):

```
To run, use `python benches`.
To run a subset of benchmarks, use `python benches <file>` e.g. `python benches bench_flows.py`
To run benchmarks with additional options, use `python benches --<option>=<value>` e.g. `python benches --min-rounds 2`
**WARNING**: Benchmarks do _not_ run against a temporary database by default. You must provide a target API or database or your current settings will be used.
```

`benches/__main__.py` argument split (verbatim, benches/__main__.py:29-39):

```python
default_target = Path(__file__).parent
targets = []
options = []

for arg in sys.argv[1:] if len(sys.argv) > 1 else []:
    if arg.startswith("-"):
        options.append(arg)
    else:
        if not Path(arg).exists() and (default_target / arg).exists():
            arg = str(default_target / arg)
        targets.append(arg)
```

Fixed pytest invocation (verbatim, benches/__main__.py:42-61):

```python
process = subprocess.run(
    [
        "pytest",
        "--no-cov",
        "--timeout=180",
        # TODO: These should be overridable
        "--benchmark-group-by=func",
        "--benchmark-columns=mean,stddev,min,max,rounds",
        "--benchmark-sort=mean",
        "--benchmark-min-rounds=1",
        # Ignore benchmark machine info warnings that occur due to different CI runner CPU frequencies
        # see https://github.com/ionelmc/pytest-benchmark/issues/255
        "-W",
        "ignore::pytest_benchmark.logger.PytestBenchmarkWarning",
    ]
    + (targets or [default_target])
    + options,
    stdout=sys.stdout,
    stderr=sys.stderr,
)
sys.exit(process.returncode)
```

| Flag | Value |
|---|---|
| `--no-cov` | disable coverage |
| `--timeout` | `180` |
| `--benchmark-group-by` | `func` |
| `--benchmark-columns` | `mean,stddev,min,max,rounds` |
| `--benchmark-sort` | `mean` |
| `--benchmark-min-rounds` | `1` |
| `-W` | `ignore::pytest_benchmark.logger.PytestBenchmarkWarning` |

## Block-schema checksum bench (`bench_block_schemas.py`)
Standalone script (`uv run python benches/bench_block_schemas.py`, benches/bench_block_schemas.py:104-105) with `WARMUP = 50`, `REPS = 500` (benches/bench_block_schemas.py:115-116) over `N` values `10, 50, 100, 500, 1_000` (benches/bench_block_schemas.py:240).

Before-PR lookup (verbatim, benches/bench_block_schemas.py:124-135):

```python
def _find_block_schema_via_checksum_before(
    block_schemas_with_references: List[Tuple[BlockSchema, Optional[str], Any]],
    checksum: str,
) -> Optional[BlockSchema]:
    return next(
        (
            block_schema
            for block_schema, _, _ in block_schemas_with_references
            if block_schema.checksum == checksum
        ),
        None,
    )
```

After-PR index build (verbatim, benches/bench_block_schemas.py:159-167):

```python
def _build_index_after_pr(
    rows: List[Tuple[BlockSchema, None, None]],
) -> Dict[str, BlockSchema]:
    """Verbatim index-build loop from read_block_schemas (this PR)."""
    checksum_index: Dict[str, BlockSchema] = {}
    for bs, _, _ in rows:
        if bs.checksum is not None and bs.checksum not in checksum_index:
            checksum_index[bs.checksum] = bs
    return checksum_index
```

Methodology: 50 paired warmup iterations per scenario (benches/bench_block_schemas.py:98), 500 interleaved before-then-after observations sharing Python object/GC state (benches/bench_block_schemas.py:99-100, 204-205), correctness assert `before_result is after_result` (benches/bench_block_schemas.py:189-194), statistics `p50, p95, mean, stddev` in ms with `speedup = mean_before / mean_after` (benches/bench_block_schemas.py:101-102, 221-231).

## Flow-run count bench (`bench_count_flow_runs.py`)
Standalone script with `--db-url` option defaulting to per-scenario SQLite files `_bench_cfr_<n_total>.db` (benches/bench_count_flow_runs.py:361, 491-495, 617-625). Scenarios are `(n_total, n_matching)` = `(1_000, 100)`, `(10_000, 1_000)`, `(100_000, 5_000)` (benches/bench_count_flow_runs.py:628-632), with `WARMUP = 20`, `REPS = 100` paired interleaved calls (benches/bench_count_flow_runs.py:362-363, 573-588).

Before-PR body (verbatim, benches/bench_count_flow_runs.py:366-389):

```python
async def _count_flow_runs_before_pr(
    db,
    session,
    flow_filter=None,
    flow_run_filter=None,
    task_run_filter=None,
    deployment_filter=None,
    work_pool_filter=None,
    work_queue_filter=None,
):
    """Verbatim pre-PR body of count_flow_runs (no fast path)."""
    query = select(sa.func.count(None)).select_from(db.FlowRun)
    query = await _apply_flow_run_filters(
        db,
        query,
        flow_filter=flow_filter,
        flow_run_filter=flow_run_filter,
        task_run_filter=task_run_filter,
        deployment_filter=deployment_filter,
        work_pool_filter=work_pool_filter,
        work_queue_filter=work_queue_filter,
    )
    result = await session.execute(query)
    return result.scalar_one()
```

Filter dimensions exercised independently and combined: `deployment`, `work_queue`, `work_pool`, `flow`, `all four` (benches/bench_count_flow_runs.py:541-555); correctness asserts `before_count == after_count == n_matching` (benches/bench_count_flow_runs.py:562-570); matching rows carry all four target FKs while decoy rows carry decoy FKs over indexed `deployment_id / work_queue_id / flow_id` (benches/bench_count_flow_runs.py:327-329, 458-485).

Truncated in source chunk: the file's tail (result-table formatting and `main()` print loop after the `filter` header row) was cut, so per-filter table output details beyond the header are not covered here.

## Flow benches (`bench_flows.py`)
Decorator/call cost (verbatim, benches/bench_flows.py:667-674):

```python
def bench_flow_decorator(benchmark: "BenchmarkFixture"):
    benchmark(flow, noop_function)

@pytest.mark.parametrize("options", [{}, {"timeout_seconds": 10}])
def bench_flow_call(benchmark: "BenchmarkFixture", options):
    noop_flow = flow(**options)(noop_function)
    benchmark(noop_flow)
```

| Benchmark | Scale params | Notes |
|---|---|---|
| `bench_flow_with_submitted_tasks` | `num_tasks` in `[10, 50, 100]` via `test_task.submit()` | (benches/bench_flows.py:684-693) |
| `bench_flow_with_called_tasks` | `num_tasks` in `[10, 50, 100, 250]`; `benchmark.pedantic` when `> 100` | (benches/bench_flows.py:696-708) |
| `bench_async_flow_with_async_tasks` | `num_tasks` in `[10, 50, 100, 250]` via `anyio.create_task_group` + `tg.start_soon`; `pedantic(anyio.run, ...)` when `> 100` | (benches/bench_flows.py:711-724) |
| `bench_flow_with_subflows` | `num_flows` in `[5, 10, 20]` | (benches/bench_flows.py:727-736) |
| `bench_async_flow_with_sequential_subflows` | `num_flows` in `[5, 10, 20]`, `await test_flow()` | (benches/bench_flows.py:739-750) |
| `bench_async_flow_with_concurrent_subflows` | `num_flows` in `[5, 10, 20]`, `tg.start_soon(test_flow)` | (benches/bench_flows.py:753-765) |

Benchmarks below the CodSpeed comment take too long for CodSpeed and run locally only, one large run each (benches/bench_flows.py:677-681); higher task counts are blocked by engine deadlocks in CI (benches/bench_flows.py:644-646).

## Cold-import benches (`bench_import.py`)
Parametrized module list (verbatim, benches/bench_import.py:811-823):

```python
IMPORT_MODULES = [
    "prefect",
    "prefect.client.schemas.objects",
    "prefect.flows",
    "prefect.deployments",
    "prefect.events",
    "prefect.server.api.server",
    "prefect.task_runners",
]
```

Cold-state reset (verbatim, benches/bench_import.py:826-846): unregisters `prefect`-prefixed Prometheus collectors from `REGISTRY`, deletes `prefect*` entries from `sys.modules`, invalidates import caches, and asserts no `prefect` modules leaked. It runs as `benchmark.pedantic(setup=...)` so cleanup executes outside CodSpeed callgrind markers and only `importlib.import_module` instructions are counted (benches/bench_import.py:776-786, 827-833). Measurement form (verbatim, benches/bench_import.py:851-861):

```python
def bench_import_module(benchmark: "BenchmarkFixture", module_name: str):
    def do_import():
        importlib.import_module(module_name)
    benchmark.pedantic(
        do_import,
        setup=_reset_to_cold_state,
        rounds=1,
        warmup_rounds=0,
        iterations=1,
    )
```

A second bench covers the public-API form `from prefect import flow` (benches/bench_import.py:865-877). CI runs each parametrized test in its own `pytest` process with `-o 'filterwarnings='` to avoid resolving `PrefectDeprecationWarning` filters (which would import prefect at startup) (benches/bench_import.py:788-793).

## Task benches (`bench_tasks.py`)
```python
def bench_task_decorator(benchmark: "BenchmarkFixture"):
    benchmark(task, noop_function)   # benches/bench_tasks.py:895-896

def bench_task_call(benchmark: "BenchmarkFixture"):   # benches/bench_tasks.py:899-906
    noop_task = task(noop_function)
    @flow
    def benchmark_flow():
        benchmark(noop_task)
    benchmark_flow()

def bench_task_submit(benchmark: "BenchmarkFixture"):  # benches/bench_tasks.py:909-919
    noop_task = task(noop_function)
    # The benchmark occurs within the flow to measure _submission_ time without
    # measuring any other part of orchestration / collection of results
    @flow
    def benchmark_flow():
        benchmark(noop_task.submit)
    benchmark_flow()
```

## CLI benches (`bench_cli.py`, `cli-bench.toml`)
Subprocess benches (verbatim, benches/bench_cli.py:285-298) — hard to read in CodSpeed because CodSpeed excludes system calls, so local measurement is preferred (benches/bench_cli.py:280-282):

```python
def bench_prefect_help(benchmark):
    benchmark(subprocess.check_call, ["prefect", "--help"])
def bench_prefect_version(benchmark):
    benchmark(subprocess.check_call, ["prefect", "version"])
def bench_prefect_short_version(benchmark):
    benchmark(subprocess.check_call, ["prefect", "--version"])
def bench_prefect_profile_ls(benchmark):
    benchmark(subprocess.check_call, ["prefect", "profile", "ls"])
```

`cli-bench.toml` (`python-cli-bench` config, benches/cli-bench.toml:925-932):

```toml
[project]
name = "prefect"
import_path = "prefect.cli"
version_module = "prefect"
version_command = ["prefect", "--version"]
```

28 `[[commands]]` entries, all `category = "startup"`: `prefect --help`, `prefect --version`, `prefect version`, `config view`, `profile ls`, `server services ls`, `worker start --help`, `shell --help`, `flow --help`, `flow-run --help`, `deployment --help`, `concurrency-limit --help`, `events --help`, `experimental --help`, `dashboard --help`, `task --help`, `sdk --help`, `variable --help`, `artifact --help`, `task-run --help`, `api --help`, `dev --help`, `global-concurrency-limit --help`, `block --help`, `work-pool --help`, `transfer --help`, `cloud --help`, `work-queue --help` (benches/cli-bench.toml:934-1100).

**Covers:** benches/README.md; benches/__main__.py; benches/bench_block_schemas.py; benches/bench_cli.py; benches/bench_count_flow_runs.py (tail truncated in chunk — result-table/main-loop lines cut); benches/bench_flows.py; benches/bench_import.py; benches/bench_tasks.py; benches/cli-bench.toml
