[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Performance and Providers
**In one sentence:** The performance harness generates configurable synthetic DAGs for load testing, while the providers tree ships 90+ independent integration packages (hooks, operators, sensors, triggers) governed by a common lifecycle, versioning, and review policy.
## Key points
- The performance framework generates DAGs whose count, task count, shape, schedule, and operator behavior are all controlled through `PERF_*` environment variables (14-performance-and-providers.md:40, 14-performance-and-providers.md:138).
- Generated DAG topology is selected by the `DagShape` enum (`NO_STRUCTURE`, `LINEAR`, `BINARY_TREE`, `STAR`, `GRID`) and wired by `chain`, `chain_as_binary_tree`, `chain_as_grid`, and `chain_as_star` helpers (14-performance-and-providers.md:308, 14-performance-and-providers.md:375).
- `performance_dag_utils.py` validates every `PERF_*` variable (mandatory set, allowed shapes/operators/trigger rules, time-delta and schedule-interval parsing) before DAG files are materialized (14-performance-and-providers.md:564, 14-performance-and-providers.md:643).
- Each provider is an independent package with its own `pyproject.toml`, `provider.yaml`, tests, and docs, built from Hooks, Operators, Sensors, and Transfers blocks (14-performance-and-providers.md:1633, 14-performance-and-providers.md:1818).
- New community providers enter through Incubation (two stewards plus committer sponsorship, `[DISCUSS]` thread, 7-day lazy consensus) and graduate or retire against quantitative PR/issue/contributor thresholds (14-performance-and-providers.md:1497, 14-performance-and-providers.md:2106).
- Providers release in batches roughly every 2 weeks under SEMVER with `not-ready` / `ready` / `suspended` / `removed` distribution states, and only bump `MINOR` (not `MAJOR`) when raising the minimum Airflow version (14-performance-and-providers.md:2287, 14-performance-and-providers.md:2309, 14-performance-and-providers.md:2351).
- The airbyte provider exemplifies the pattern: `AirbyteHook` + `AirbyteTriggerSyncOperator` + `AirbyteJobSensor` + trigger, declared in `provider.yaml`/`get_provider_info.py` with `airbyte` connection-type UI metadata (14-performance-and-providers.md:2801, 14-performance-and-providers.md:4250).
- Provider PRs are guarded by `prek`/ast-grep checks (e.g. `no-httpx-import` forcing `httpx2`, deferrable/trigger-serialize/templated-conn-id checks) and by the rule never to forward whole `Connection.extra` dicts into clients (14-performance-and-providers.md:1105, 14-performance-and-providers.md:1213, 14-performance-and-providers.md:1671).
---
## Performance DAG generator
> `Module generates number DAGs for the purpose of performance testing.` (14-performance-and-providers.md:132)

Entry point is `performance/src/performance_dags/performance_dag/performance_dag.py` (14-performance-and-providers.md:110). Task construction supports exactly two operator types (14-performance-and-providers.md:210):

```
if operator_type_str == "bash":
    task_list = [
        BashOperator(
            task_id="__".join(["tasks", f"{i}_of_{task_count}"]),
            bash_command=f"sleep {sleep_time}; echo test",
```

```
elif operator_type_str == "python":
    def sleep_function():
        time.sleep(sleep_time)
        print("test")
```

Anything else raises `ValueError(f"Unsupported operator type: {operator_type_str}.")` (14-performance-and-providers.md:238). Topology helpers are verbatim (14-performance-and-providers.md:242, 14-performance-and-providers.md:260, 14-performance-and-providers.md:293):

```
def chain_as_binary_tree(*tasks):
    for i in range(1, len(tasks)):
        tasks[i].set_upstream(tasks[(i - 1) // 2])
```

```
def chain_as_star(*tasks):
    tasks[0].set_downstream(list(tasks[1:]))
```

Grid layout computes `grid_size = min([n for n in range(100) if n * (n + 1) / 2 >= len(tasks)])` and refuses lateral sizes over 100 tasks (14-performance-and-providers.md:277, 14-performance-and-providers.md:279). Shape enum and dispatch map are (14-performance-and-providers.md:308, 14-performance-and-providers.md:375):

```
class DagShape(Enum):
    NO_STRUCTURE = "no_structure"
    LINEAR = "linear"
    BINARY_TREE = "binary_tree"
    STAR = "star"
    GRID = "grid"
```

```
shape_function_map = {
    DagShape.LINEAR: chain,
    DagShape.BINARY_TREE: chain_as_binary_tree,
    DagShape.STAR: chain_as_star,
    DagShape.GRID: chain_as_grid,
}
if SHAPE != DagShape.NO_STRUCTURE:
    shape_function_map[SHAPE](*performance_dag_tasks)
```

Module-level env reads (14-performance-and-providers.md:319):

```
DAG_COUNT = int(os.environ["PERF_DAGS_COUNT"])
TASKS_COUNT = int(os.environ["PERF_TASKS_COUNT"])
SHAPE = DagShape(os.environ["PERF_SHAPE"])
SLEEP_TIME = float(os.environ.get("PERF_SLEEP_TIME", "0"))
OPERATOR_TYPE = os.environ.get("PERF_OPERATOR_TYPE", "bash")
START_PAUSED = bool(int(os.environ.get("PERF_START_PAUSED", "1")))
TASKS_TRIGGER_RULE = os.environ.get("PERF_TASKS_TRIGGER_RULE", TriggerRule.ALL_SUCCESS)
OPERATOR_EXTRA_KWARGS = json.loads(os.environ.get("PERF_OPERATOR_EXTRA_KWARGS", "{}"))
```

`PERF_MAX_RUNS` sets `args["end_date"] = START_DATE + (SCHEDULE_INTERVAL * (num_runs - 1))` and raises if the schedule is string-based or `PERF_START_DATE` is missing (14-performance-and-providers.md:335). DAG ids embed shape/counts via `safe_dag_id()` which does `re.sub("[^0-9a-zA-Z_]+", "_", dag_id)` (14-performance-and-providers.md:182, 14-performance-and-providers.md:346).

## Performance configuration
Env flags (14-performance-and-providers.md:44, 14-performance-and-providers.md:138):

| Variable | Meaning / default |
|---|---|
| `PERF_DAGS_COUNT` | number of DAGs to generate (required) |
| `PERF_TASKS_COUNT` | tasks per DAG (required) |
| `PERF_START_DATE` | explicit start; else `PERF_START_AGO` applies |
| `PERF_START_AGO` | relative start, default `1h` |
| `PERF_SCHEDULE_INTERVAL` / `SCHEDULE_INTERVAL_ENV` | schedule, default `@once` |
| `PERF_SHAPE` | `DagShape`, default `NO_STRUCTURE` |
| `PERF_SLEEP_TIME` | per-task sleep seconds, default `0` |
| `PERF_OPERATOR_TYPE` | `bash` (default) or `python` |
| `PERF_START_PAUSED` | paused on creation, default `1` |
| `PERF_TASKS_TRIGGER_RULE` | default `TriggerRule.ALL_SUCCESS` |
| `PERF_OPERATOR_EXTRA_KWARGS` | JSON dict of extra operator kwargs |
| `PERF_MAX_RUNS` | optional run cap via `end_date` |
| `PERF_DAG_PREFIX` / `PERF_DAG_FILES_COUNT` | harness defaults `perf_scheduler` / `1` (14-performance-and-providers.md:571) |

Shipped JSON presets under `performance_dag_configurations/` (14-performance-and-providers.md:387):

| File | `PERF_DAGS_COUNT` / `PERF_TASKS_COUNT` / `PERF_SHAPE` / `PERF_OPERATOR_TYPE` |
|---|---|
| `bigquery_insert_job_workflow.json` | 10 / 2 / `linear` / `big_query_insert_job` (14-performance-and-providers.md:387) |
| `blocking_workflow.json` | 100 / 100 / `no_structure` / `python`, sleep `31536000` (14-performance-and-providers.md:402) |
| `scheduling_performance.json` | 10 / 100 / `no_structure` / `python` (14-performance-and-providers.md:417) |
| `single_workflow.json` | 1 / 5000 / `no_structure` / `python`, `PERF_MAX_RUNS: 1` (14-performance-and-providers.md:432) |
| `skipping_workflow.json` | 100 / 100 / `linear` / `python`, trigger `all_failed` (14-performance-and-providers.md:448) |
| `tiny_workflow.json` | 10 / 2 / `linear` / `python` (14-performance-and-providers.md:464) |
| `tiny_workflow_extra_kwargs.json` | same as tiny plus `PERF_OPERATOR_EXTRA_KWARGS: {"doc_md": "Test extra kwargs"}` (14-performance-and-providers.md:479) |
| `worker_bash_task_template.json` | 200 / 1 / `no_structure` / `bash` (14-performance-and-providers.md:495) |
| `worker_task_template.json` | 200 / 1 / `no_structure` / `python` (14-performance-and-providers.md:509) |

Packaging: `name = "apache-airflow-performance"`, `version = "0.1.0"`, `requires-python = ">=3.11,!=3.15"`, dependency `apache-airflow>=3.1.3`, classifiers `Private :: Do Not Upload` (14-performance-and-providers.md:85).

## Performance utils and tests
`performance_dag_utils.py` (691 lines; body truncated in chunk at 14-performance-and-providers.md:853) defines (14-performance-and-providers.md:564, 14-performance-and-providers.md:571, 14-performance-and-providers.md:582):

```
MANDATORY_performance_DAG_VARIABLES = {
    "PERF_DAGS_COUNT",
    "PERF_TASKS_COUNT",
    "PERF_SHAPE",
    "PERF_START_DATE",
}
```

```
ALLOWED_SHAPES = ("no_structure", "linear", "binary_tree", "star", "grid")
ALLOWED_OPERATOR_TYPES = ("bash", "big_query_insert_job", "python")
ALLOWED_TASKS_TRIGGER_RULES = ("all_success", "all_failed")
ALLOWED_NON_REGEXP_SCHEDULE_INTERVALS = ("@once",)
```

Time expressions parse via `RE_TIME_DELTA = re.compile(r"^((?P<days>[\.\d]+?)d)?((?P<hours>[\.\d]+?)h)?((?P<minutes>[\.\d]+?)m)?((?P<seconds>[\.\d]+?)s)?$")` (14-performance-and-providers.md:593); `check_and_parse_time_delta` accepts e.g. `8h`, `2d8h5m20s`, `2m4s` (14-performance-and-providers.md:750). `validate_performance_dag_conf` raises `TypeError` (not a dict), `KeyError` (missing mandatory vars), `ValueError` (non-string values) and dispatches per-variable checkers including `check_positive_int_convertibility`, `check_datetime_convertibility` (`%Y-%m-%d %H:%M:%S.%f`), `check_dag_prefix`, `check_schedule_interval`, `check_non_negative_float_convertibility`, `check_valid_json` (14-performance-and-providers.md:615, 14-performance-and-providers.md:643). `check_dag_prefix` rejects prefixes matching forbidden ids in `DAG_IDS_NOT_ALLOWED_TO_MATCH_PREFIX = ("airflow_monitoring",)` (14-performance-and-providers.md:591, 14-performance-and-providers.md:721). `add_perf_start_date_env_to_conf` computes `PERF_START_DATE` as `timezone.utcnow() - check_and_parse_time_delta(...)` when absent (14-performance-and-providers.md:598).

Tests set every env var in `setup_dag()` (`PERF_DAGS_COUNT`, `PERF_TASKS_COUNT`, `PERF_START_DATE`, `PERF_START_AGO`, `PERF_SCHEDULE_INTERVAL`, `PERF_SHAPE`, `PERF_SLEEP_TIME`, `PERF_OPERATOR_TYPE`, `PERF_START_PAUSED`, `PERF_TASKS_TRIGGER_RULE`, `PERF_OPERATOR_EXTRA_KWARGS`) then load a `DagBag` (14-performance-and-providers.md:899, 14-performance-and-providers.md:958). Assertions check dag-id pattern `performance_dag__SHAPE_no_structure__DAGS_COUNT_\d+_of_{dag_count}__TASKS_COUNT_{task_count}__START_DATE_1h__SCHEDULE_INTERVAL_once`, task counts, `trigger_rule == "all_success"`, and `BashOperator` type; binary-tree shape asserts one top-level task with at most 2 downstream each (14-performance-and-providers.md:992, 14-performance-and-providers.md:1009).

## Provider governance and lifecycle
New-provider prerequisites are a working codebase, at least two stewards, one sponsoring committer, Contributing-Guide-quality code/tests/docs, and a live-service system-test plan (14-performance-and-providers.md:1515). Acceptance is a `[DISCUSS]` devlist thread (no formal vote); silence for 7 days means acceptance (14-performance-and-providers.md:1528, 14-performance-and-providers.md:1539). The alternative is a 3rd-party managed provider listed on the Ecosystem page with no technical capability difference (14-performance-and-providers.md:1589, 14-performance-and-providers.md:1601).

Stewardship requires minimum two stewards per provider plus committer sponsorship; sponsors review/merge but stewards own maintenance; accountability stays with the PMC (14-performance-and-providers.md:2066). Lifecycle stages are Incubation, Production, Attic/Deprecation, plus discretionary Mature tags for stable interfaces like HTTP (14-performance-and-providers.md:2089, 14-performance-and-providers.md:2216). Incubation graduation thresholds (14-performance-and-providers.md:2108): minimum 10 PRs / 15 issues / 3 contributors in 6 months, PR review within 14 days, 50% issues closed in 90 days, release/security issues in 60 days, plus governance participation and quality standards. Production maintenance thresholds (14-performance-and-providers.md:2145): 10 PRs / 20 issues / 5 contributors in 6 months, 14-day reviews, 60% issues in 90 days, security/release in 30 days, 1 feature release per 6 months, 2-week question response. Attic triggers (14-performance-and-providers.md:2182): fewer than 5 PRs / 10 issues / 3 contributors, reviews slower than a month, under 30% issues closed in 90 days, no feature release in 6 months; attic modules stay readable but leave main-CI testing, with removal possible after 6 months (14-performance-and-providers.md:2205).

`AGENTS.md` contributor rules: keep `provider.yaml`/docs/tests in sync; do not upper-bound dependencies without justification; never edit an `apache-airflow-providers-*` `>=` floor (only Release Managers do; use `# use next version` marker instead); mirror source paths in test dirs (14-performance-and-providers.md:1633, 14-performance-and-providers.md:1643). Never create newsfragments for providers — edit `docs/changelog.rst` directly only for breaking/important notes; routine entries come from commit messages via the release manager (14-performance-and-providers.md:1655). Security rule: never spread `**conn.extra_dejson` into hooks/operators/clients; allowlist named keys (`conn.extra_dejson.get("region_name")`) and document each new extra key (14-performance-and-providers.md:1669, 14-performance-and-providers.md:1715).

## Provider releases, suspension, removal
Providers release regularly (usually every 2 weeks) in batches chosen by the release manager, who also decides version bumps by breaking/feature/bug classification (14-performance-and-providers.md:2287). Versioning is SEMVER (14-performance-and-providers.md:2297). Distribution states (14-performance-and-providers.md:2304): `not-ready` (excluded from release/docs but still tested and contributing deps), `ready` (normal release state), `suspended` (excluded from release/docs/CI image/tests until deps fixed), `removed` (one final release with removal notice, then code leaves `main`). Minimum-Airflow policy: MINOR-version floor raised ~12 months after a MINOR Airflow release (e.g. to 3.1.0 in the first providers release after 20 May 2026); the bump only raises provider `MINOR`, not `MAJOR` (14-performance-and-providers.md:2339, 14-performance-and-providers.md:2351).

Suspension sets `provider.yaml` state to `suspended`, stops releases/changes (except dep fixes), drops extras/tests/CI-image deps, and requires 1-week upstream notice plus `[LAZY CONSENSUS]`/`[VOTE]`; lifting needs a green PR (14-performance-and-providers.md:2396, 14-performance-and-providers.md:2413, 14-performance-and-providers.md:2423). Removal needs post-deprecation `[VOTE]`: one last PyPI release with a not-maintained notice, `[ANNOUNCE]` to dev/user lists, archives retained, code/tests/docs deleted from `main`, extras and constraints cleaned in the next MINOR (14-performance-and-providers.md:2426, 14-performance-and-providers.md:2444). Re-instatement goes through the new-provider process (14-performance-and-providers.md:2471).

## Provider package anatomy (airbyte example)
Standard layout nests `pyproject.toml` + `provider.yaml` + `src/airflow/providers/<PROVIDER>/` (hooks/operators/notifications/transfers/triggers/executors) + `tests/{unit,integration,system}` + `docs/` (14-performance-and-providers.md:1818, 14-performance-and-providers.md:1918). `provider.yaml` declares `package-name`, `name`, `description`, `versions`, `integrations`, `operators`, `hooks`, `sensors`, `triggers`, `connection-types` (14-performance-and-providers.md:1982). Airbyte 6.2.0 pins `state: ready`, `lifecycle: production`, `apache-airflow>=2.11.0`, `common-compat>=1.12.0`, `airbyte-api>=1.0.0,<2.0`, `httpx>=0.28.1`, Python 3.11–3.14 (14-performance-and-providers.md:2699, 14-performance-and-providers.md:2751, 14-performance-and-providers.md:3750). Its `provider.yaml` registers `airflow.providers.airbyte.{operators,hooks,sensors,triggers}.airbyte` modules and an `airbyte` connection type relabeling host/login/password/schema to Server URL / Client ID / Client Secret / Token URL with hidden `extra`+`port` (14-performance-and-providers.md:3800). `get_provider_info()` returns the same structure programmatically (14-performance-and-providers.md:4050).

`AirbyteHook(airbyte_conn_id="airbyte_default", api_version="v1", timeout=None)` reads host/login/password/schema plus `proxies` and `timeout` extras by name, builds OAuth `SchemeClientCredentials` only when client id+secret exist (OSS-without-auth otherwise), and validates timeout as a positive float (14-performance-and-providers.md:4288). The file header documents staying on `httpx` (not `httpx2`) because `airbyte-api` builds `httpx.Request` objects, tracked at issue #70522 (14-performance-and-providers.md:4290). Connection docs define Host (Cloud `https://api.airbyte.com/v1/`, OSS variants), Token URL, Client ID/Secret, and `proxies`+`timeout` extras with `{"proxies": {...}, "timeout": 60}` example (14-performance-and-providers.md:3330). The operator doc warns `AirbyteTriggerSyncOperator` does not guarantee idempotency and shows sync (`async` unset) vs async (`async = True` + `AirbyteSensor`) patterns via `example_airbyte_trigger_job.py` (14-performance-and-providers.md:3520).

## Tooling and lint guards
`providers/.ast-grep/rules/no-httpx-import.yml` (`id: no-httpx-import`, severity error) bans `httpx` imports in favor of `httpx2`, exempting `airbyte`, `common/ai`, `weaviate`, `microsoft/azure` whose third-party SDKs are themselves built on `httpx` (14-performance-and-providers.md:1105). `sgconfig.yml` sets `ruleDirs: [rules]` for pre-commit enforcement (14-performance-and-providers.md:1152). `.pre-commit-config.yaml` (308 lines; tail truncated at 14-performance-and-providers.md:1467) wires checks including `check-deferrable-default`, trigger `__init__`/serialize sync, deferred AWS hook config, migration patterns, provider-dependency/build-file updates, templated-conn-id validation, SQL common-data-structure deps, `pytest.mark.db_test` bans per provider list, and provider-yaml/docs validation (14-performance-and-providers.md:1211). `.gitignore` suppresses namespace `__init__.py` files for non-provider groupings (`apache`, `atlassian`, `cncf`, `common`, `dbt`, `microsoft`) (14-performance-and-providers.md:1166).

## Truncation note
The chunk contains 16 performance files and 8101 provider files (14-performance-and-providers.md:5, 14-performance-and-providers.md:1084) but truncates 1000+ long files mid-body with `... (truncated, N more characters)` markers, so only the visible prefixes are used here. Cut files include `performance/.../performance_dag_utils.py` (cut at 14-performance-and-providers.md:853), `providers/.pre-commit-config.yaml` (14-performance-and-providers.md:1467), `providers/MANAGING_PROVIDERS_LIFECYCLE.rst` (14-performance-and-providers.md:2016), `providers/airbyte/docs/changelog.rst` (14-performance-and-providers.md:3169), `providers/airbyte/.../hooks/airbyte.py` (14-performance-and-providers.md:4288), `providers/akeyless/.../secrets/akeyless.py` (14-performance-and-providers.md:8271), and the bulk of per-provider `changelog.rst`, hook/operator/sensor/trigger sources, and unit/system tests across the ~90 provider directories (e.g. `airbyte`, `akeyless`, `alibaba`, `amazon`, `google`); their truncated remainders are not described above.

**Covers:** `performance/` (README env flags, `pyproject.toml`, `performance_dag.py` generator + `DagShape`, 9 JSON presets, `performance_dag_utils.py` validators, `tests/test_performance_dag*.py`); `providers/` (`.ast-grep` httpx rule, `.pre-commit-config.yaml` prek checks, `AGENTS.md`, `ACCEPTING_PROVIDERS.rst`, `MANAGING_PROVIDERS_LIFECYCLE.rst`, `PROVIDER_GOVERNANCE.rst`, `PROVIDER_RELEASES.rst`, `SUSPENDING_AND_REMOVING_PROVIDERS.rst`, per-provider `provider.yaml`/`pyproject.toml`/`get_provider_info.py`/hooks/operators/sensors/triggers/docs/tests exemplified by `airbyte`)
