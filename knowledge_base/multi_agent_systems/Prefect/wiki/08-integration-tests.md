[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# integration-tests
**In one sentence:** End-to-end tests that require a live Prefect server and verify the full orchestration pipeline across process boundaries.
## Key points
- End-to-end scope is live server ↔ worker communication, subprocess flow execution, cross-process cancellation, event delivery, and scheduling statefulness, and it does NOT duplicate unit tests in `tests/` (`integration-tests/AGENTS.md:5-9`).
- Tests are excluded from default `testpaths` in `pyproject.toml` and run via `uv run pytest integration-tests/` or a single file such as `integration-tests/test_nested_cancellation.py` (`integration-tests/AGENTS.md:13-17`).
- A running server pointed to by `PREFECT_API_URL` plus `uv` in `PATH` is required, with optional `SERVER_VERSION`, `PREFECT_SERVER_CONCURRENCY_LEASE_STORAGE`, `PREFECT_API_AUTH_STRING` (`integration-tests/AGENTS.md:19-23`).
- Each test file is self-contained with inline helpers/fixtures; there is no shared `conftest.py` and no fixtures shared across files (`integration-tests/AGENTS.md:27-28`).
- Cross-process assertions poll via `_wait_for()` rather than asserting synchronously or using fixed `asyncio.sleep()`, and subprocess flows signal state with marker files in shared `tmp_path` (`integration-tests/AGENTS.md:31-44`, `integration-tests/test_flow_suspension.py:52-76`, `integration-tests/test_nested_cancellation.py:82-113`).
- Subprocess CLI calls go through `uv.find_uv_bin()` with `run --isolated`, inherit `PREFECT_API_URL` from the parent env, use `uuid4()`-suffixed work-pool names, and clean up pools/deployments/processes manually in `finally` (`integration-tests/AGENTS.md:47-69`, `integration-tests/test_nested_cancellation.py:167-187`).
- Infrastructure setup/teardown uses `get_client(sync_client=True)` API calls, not subprocess CLI; subprocess is only for cross-process behavior such as `worker start` and `flow-run execute` (`integration-tests/AGENTS.md:76-77`).
- WebSocket event subscriptions only deliver after `async with get_events_subscriber(...)` connects, so tests signal readiness from inside the context with `threading.Event` and `assert ready.wait(timeout=30)` before emitting (`integration-tests/AGENTS.md:83-84`, `integration-tests/test_worker.py:108-118`).
---
## Conventions (AGENTS.md)
Polling helper pattern used by suspension/cancellation/worker tests:

```python
_wait_for(
    lambda: Path(marker_dir, HOOK_MARKER).exists(),
    timeout=30,
    message="Hook did not write its marker.\n" + _worker_output(log_path),
)
```
(`integration-tests/AGENTS.md:41-51`)

Subprocess invocation pattern:

```python
subprocess.run([uv.find_uv_bin(), "run", "--isolated", "prefect", "worker", "start", ...])
```
(`integration-tests/AGENTS.md:55-59`)

Manual cleanup pattern:

```python
try:
    # set up pool, deployment, worker, run assertions
finally:
    client.delete_work_pool(pool_name)
    proc.terminate()
    try:
        proc.wait(timeout=5)
    except subprocess.TimeoutExpired:
        proc.kill()
```
(`integration-tests/AGENTS.md:65-77`)

| Env var / flag | Meaning |
|---|---|
| `PREFECT_API_URL` | Must point to running server; missing value yields cryptic errors (`integration-tests/AGENTS.md:19-20`) |
| `SERVER_VERSION` | Skip version-specific tests, e.g. `9.9.9+for.the.tests` skips automation assessments; `2.19` raises `NotImplementedError` in hello-tasks (`integration-tests/test_automation_assessments.py:28`, `integration-tests/test_automation_assessments.py:321-342`, `integration-tests/test_hello_tasks.py:20-21`) |
| `PREFECT_SERVER_CONCURRENCY_LEASE_STORAGE` | Must be `prefect.server.concurrency.lease_storage.filesystem` for lease tests (`integration-tests/test_concurrency_leases.py:6-10`) |
| `PREFECT_SERVER_SERVICES_REPOSSESSOR_LOOP_SECONDS=1` | Fast repossessor loop for lease tests (`integration-tests/test_concurrency_leases.py:6-10`) |
| `PREFECT_API_AUTH_STRING` | Exercised by authed task-worker test (`integration-tests/test_task_worker.py:1-3`) |
| `uv run --isolated` | Clean environment for every CLI call (`integration-tests/AGENTS.md:55-59`) |

## Automation and event delivery (test_automation_assessments.py, test_worker.py)
`create_or_replace_automation(automation: Dict[str, Any])` filters `/automations/filter`, deletes older same-prefix automations, suffixes `automation["name"]` with `:{uuid4()}`, posts to `/automations/`, sleeps 1s for trigger-service load, yields, then deletes `/automations/{id}` (`integration-tests/test_automation_assessments.py:29-69`).

Four flows assessed: `assess_reactive_automation()` (Reactive, `expect: ["integration.example.event"]`, `threshold: 5`, `within: 60`), `assess_proactive_automation()` (Proactive, `for_each: ["prefect.resource.id"]`, `threshold: 5`, `within: 15`, only 2 events emitted so it must still fire proactively), `assess_compound_automation()` (`type: compound`, `require: all`, `within: 60`, events `A`+`B`), `assess_sequence_automation()` (`type: sequence`, `within: 60`, `id=first`/`follows=first` ordering with 1s gap) — all with `actions: [{"type": "do-nothing"}]` and `anyio.fail_after(60)` waiting for `prefect.automation.triggered` (`integration-tests/test_automation_assessments.py:91-316`).

`wait_for_event(listening: asyncio.Event, event: str, resource_id: str)` subscribes with `EventFilter(occurred=EventOccurredFilter(since=now("UTC")), event=EventNameFilter(name=[]), resource=EventResourceFilter(id=[resource_id]))`, sets `listening`, and returns the first event (`integration-tests/test_automation_assessments.py:71-88`).

`test_worker()` starts a `Thread(run_event_listener)` subscribing to `EventNameFilter(prefix=["prefect.worker."])`, asserts `listener_ready.wait(timeout=30)`, creates a `kubernetes` pool named `test-worker-pool`, starts a `--run-once` worker named `test-worker-{uuid4()}`, then polls until `len(evts) >= 2` and asserts exactly one `prefect.worker.started` plus one `prefect.worker.stopped` with `stop.follows == start.id` (`integration-tests/test_worker.py:108-183`).

## Client lifespan and concurrency (test_client_context_lifespan.py, test_concurrency_leases.py, test_concurrent_subflows.py)
`make_lifespan(startup, shutdown)` wraps `startup(); yield; shutdown()` in `asynccontextmanager` for a `FastAPI(lifespan=...)` app passed as `PrefectClient(app)` (`integration-tests/test_client_context_lifespan.py:35-44`).

Three robustness tests assert `startup.call_count == shutdown.call_count` and `> 0`: 100 threads each entering `PrefectClient` with `SettingsContext.get().model_copy()` (`test_client_context_lifespan_is_robust_to_threaded_concurrency`), 1000 tasks via `anyio.create_task_group()` with `fail_after(30)` (`test_client_context_lifespan_is_robust_to_high_async_concurrency`), and 10 threads × 50 tasks mixed (`test_client_context_lifespan_is_robust_to_mixed_concurrency`) (`integration-tests/test_client_context_lifespan.py:47-136`).

Lease tests require `FileSystemConcurrencyLeaseStorage` via `get_concurrency_lease_storage()`; `concurrency_limit` fixture creates `GlobalConcurrencyLimitCreate(name=f"test-{uuid4()}", limit=1)` (`integration-tests/test_concurrency_leases.py:24-33`, `integration-tests/test_concurrency_leases.py:63-67`).

`function_that_uses_async_concurrency_and_goes_belly_up()` / sync variant patch `prefect.concurrency._leases._RENEWAL_FRACTION` to `0.01` and hold `concurrency(name, occupy=1, lease_duration=60, strict=True)` for 120s; async tests poll `read_active_lease_ids()`/`read_lease()`, assert `expiration` is renewed, `kill()` the `Process`, force `renew_lease(id, timedelta(seconds=0))`, and poll the API until `active_slots == 0`; renewal-failure variants call `release_concurrency_slots_with_lease(lease_id=...)` and assert `process.exitcode == 1` after `join(timeout=10)` (`integration-tests/test_concurrency_leases.py:36-56`, `integration-tests/test_concurrency_leases.py:63-183`, `integration-tests/test_concurrency_leases.py:229-267`).

`test_concurrent_subflows()` runs `parent_flow(10, 10)` where the parent `asyncio.gather`s 10 `child_flow`s each gathering 10 `dummy_task`s with `with_options(name=...)` (`integration-tests/test_concurrent_subflows.py:14-37`).

## Deploy, serve, and scheduling (test_deploy.py, test_docker_deploy.py, test_serve_a_flow.py, test_schedule_statefulness.py)
`test_deploy()` creates `test-deploy-pool` (`-t process`) via `uv`, pulls `GitRepository(url="https://github.com/PrefectHQ/examples.git")` with `set_base_path(tmp_dir)`, deploys `flows/hello_world.py:hello` as `demo-deployment` with `parameters={"name": "world"}`, runs `run_deployment("hello/demo-deployment", timeout=0)`, executes via `prefect flow-run execute <id>` in `runner_dir`, asserts `state.is_completed()`, and deletes the pool plus `shutil.rmtree(tmp_dir)` (`integration-tests/test_deploy.py:21-98`).

`test_docker_deploy()` writes `docker-deploy.Dockerfile` (`FROM prefecthq/prefect:3-latest` + copy of the test file), deploys `flow_that_needs_pandas` with `job_variables={"env": {"EXTRA_PIP_PACKAGES": "pandas"}, "image": "prefect-integration-test-docker-deploy"}`, `image=DockerImage(name=..., dockerfile=...)`, `build=True, push=False`, runs the deployment, starts a `prefect-docker` worker with `--run-once`, and asserts completion (`integration-tests/test_docker_deploy.py:40-117`).

`test_serve_a_flow()` serves `may_i_take_your_hat_sir(item, counter_dir)` with `interval=timedelta(seconds=INTERVAL_SECONDS=3)`, `parameters={"item": "hat", ...}`, `temporary_settings({PREFECT_RUNNER_POLL_FREQUENCY: 1})`, `SIGALRM` timeout 20s, and asserts `count_runs(counter_dir) >= 3` (`integration-tests/test_serve_a_flow.py:26-65`).

`test_schedule_statefulness()` case 1: serve with `schedules=[Cron("0 9 * * *")]`, verify `CronSchedule(cron="0 9 * * *")` persists, re-serve with `schedules=[]` and assert no schedules; case 2: serve with `Cron("0 9 * * *", slug="every-day-at-9am")`, re-serve with `[]`, and assert the slugged schedule persists — driven by `run_serve_with_schedule()` / `create_check_handler()` using `signal.SIGALRM` + `KeyboardInterrupt` and checked via `client.read_deployment_by_name()` (`integration-tests/test_schedule_statefulness.py:96-131`).

## Cancellation and suspension (test_nested_cancellation.py, test_flow_suspension.py)
Markers `PARENT_HOOK_MARKER="parent-cancelled"`, `CHILD_HOOK_MARKER="child-cancelled"`, `CHILD_STARTED_MARKER="child-started"`, `BACKGROUND_TASK_STARTED_MARKER`/`BACKGROUND_TASK_CANCELLED_MARKER` written by `_write_marker(marker_dir, marker_name, flow_run_id)` and `on_cancellation=[parent_cancel_hook]` / `[child_cancel_hook]` flows: sync `parent_flow`→`child_flow` (infinite `time.sleep(0.2)` loop) and async `async_parent_flow`→`async_child_flow` (`asyncio.sleep(0.2)`) (`integration-tests/test_nested_cancellation.py:21-64`).

`_run_flow_run_execute_cancellation_test(tmp_path, entrypoint)` creates `nested-cancel-pool-{uuid4()}` via CLI, deploys `from_source(source=str(REPO_ROOT), entrypoint=...)` with `build=False, push=False`, spawns `prefect flow-run execute <parent_id>` via `Popen`, waits for parent `is_running()` (90s) and exactly one running child (marker + `FlowRunFilterParentFlowRunId`, 90s), sets `client.set_flow_run_state(parent_id, Cancelling())`, asserts `execute` exits 0 (120s), then waits for parent and child `is_cancelled()` (60s) and polls 30s for both hook markers with ID-equality asserts (`integration-tests/test_nested_cancellation.py:145-330`).

`externally_suspended_flow(marker_dir)` writes `flow-started`, loops `write_task_marker(marker_dir, index)` (`time.sleep(TASK_SLEEP=0.2)`, `MAX_TASK_MARKERS=100_000` to avoid completing before suspension), and `test_external_suspension_stops_flow_run_at_next_task_boundary` (marked `@pytest.mark.timeout(300)`) waits for `STARTED_MARKER` + task count + `is_running()`, calls `suspend_flow_run(flow_run_id)`, waits for `is_paused()` with `state.name == "Suspended"`, and asserts task markers `> 0` plus no `flow-completed` (`integration-tests/test_flow_suspension.py:17-32`, `integration-tests/test_flow_suspension.py:90-150`).

Truncated in chunk: tail of `test_nested_cancellation.py` (`_run_flow_run_execute_background_task_shutdown_test`, ~4779 characters) was cut; its background-task shutdown assertions are not covered here.

## Flow/task semantics and misc regressions
| Test | Behavior asserted |
|---|---|
| `test_flow_pauses.py:16-31` | `pause_test()` runs `my_task()`, records `flow_run.id` via `Future`, `pause_flow_run()`, resumes from a daemon thread after 5s via `resume_flow_run()`, completes |
| `test_flow_results.py:8-26` | `@flow(persist_result=True)` `hello()` returns `"Hello!"` both locally and via `client.read_flow_run()` state `.result()` |
| `test_task_results.py:12-39` | `@task(persist_result=True)` state round-trips through `client.read_task_run()` after 3s propagation |
| `test_flow_retries.py:15-36` | `@flow(retries=10)` retries to `flow_run_count == 3` while `INPUTS + TASK_SOURCE`-cached `happy_task` runs once (`task_run_count == 1`), result `2` |
| `test_task_retries.py:7-26` | `@task(retries=10)` `sad_task` runs 3 times, result `1` |
| `test_flow_retries_with_subflows.py:8-42` | Parent + child each run 3 times, result `"hello"` |
| `test_hello_world.py:5-12`, `test_hello_tasks.py:12-24` | Basic `@flow`/`@task` with `say_hello.map()` complete; `2.19` server raises `NotImplementedError` |
| `test_secret_block.py:7-25` | `Secret(value=...).save(name=..., overwrite=True)` then `Secret.load(name).get()` round-trips |
| `test_setup_logging.py:9-24` | `dictConfig({"version": 1, "incremental": False})` regression for issue #16115 still returns `"Hello"` |
| `test_multiprocessing_flow.py:24-52` | `mp.Pool(5).map()` inside `@flow main` runs via `Runner().add_flow(..., tags=["unique","integration"])` + `run_once=True` and all runs complete |
| `test_load_flows_concurrently.py:13-42` | 10 iterations × 10 concurrent `Flow.from_source(GitRepository("https://github.com/PrefectHQ/examples.git"), entrypoint)` loads of `hello`/`whoami` |
| `test_runner_resilience.py:14-58` | `Runner` survives flow file deleted before `execute_flow_run` when `on_crashed` hook cannot be loaded |
| `test_task_worker.py:28-46` | Ephemeral `SubprocessASGIServer` with `PREFECT_SERVER_API_AUTH_STRING` + CSRF, client `PREFECT_API_AUTH_STRING` + dummy `PREFECT_API_KEY` (regression #17971), `bump.delay()` + `bump.serve()` yields `counter == 1` |

**Covers:** `integration-tests/AGENTS.md`, `integration-tests/test_automation_assessments.py`, `integration-tests/test_client_context_lifespan.py`, `integration-tests/test_concurrency_leases.py`, `integration-tests/test_concurrent_subflows.py`, `integration-tests/test_deploy.py`, `integration-tests/test_docker_deploy.py`, `integration-tests/test_flow_pauses.py`, `integration-tests/test_flow_results.py`, `integration-tests/test_flow_retries.py`, `integration-tests/test_flow_retries_with_subflows.py`, `integration-tests/test_flow_suspension.py`, `integration-tests/test_hello_tasks.py`, `integration-tests/test_hello_world.py`, `integration-tests/test_load_flows_concurrently.py`, `integration-tests/test_multiprocessing_flow.py`, `integration-tests/test_nested_cancellation.py` (partially truncated), `integration-tests/test_runner_resilience.py`, `integration-tests/test_schedule_statefulness.py`, `integration-tests/test_secret_block.py`, `integration-tests/test_serve_a_flow.py`, `integration-tests/test_setup_logging.py`, `integration-tests/test_task_results.py`, `integration-tests/test_task_retries.py`, `integration-tests/test_task_worker.py`, `integration-tests/test_worker.py`
