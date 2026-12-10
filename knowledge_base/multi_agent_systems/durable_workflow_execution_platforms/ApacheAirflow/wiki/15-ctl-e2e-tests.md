[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# airflow-ctl-tests-and-airflow-e2e-tests
**In one sentence:** `airflow-ctl-tests` is a docker-compose-backed integration suite that shells out to `airflowctl <command>` for every CLI group, and `airflow-e2e-tests` is a docker-compose/testcontainers suite that drives full Airflow deployments through the REST API to verify DAGs, remote logging, event-driven/Kafka, XCom object storage, OpenLineage, and Go/Java/TypeScript SDK coordinators.
## Key points
- `airflow-ctl-tests` packages as `name = "apache-airflow-ctl-tests"` depending on `apache-airflow-ctl` and `apache-airflow-devel-common` (airflow-ctl-tests/pyproject.toml:30-47).
- Its pre-commit enforces `check-airflowctl-command-coverage` on `^tests/airflowctl_tests/.*\.py$` plus a full-dist mypy run for `airflow-ctl-tests` (airflow-ctl-tests/.pre-commit-config.yaml:7-23).
- The `run_command` fixture shells `airflowctl auth login && airflowctl <command>`, trims `Login successful! Welcome to airflowctl!`, asserts exit 0 and scans for `Server error`, `command error`, `unrecognized arguments`, `invalid choice`, `Traceback (most recent call last):` (airflow-ctl-tests/tests/airflowctl_tests/conftest.py:180-242).
- XCom `add/get/list/edit/delete` commands block on `_wait_for_dag_run_terminal_state` via `_XCOM_TARGET_PATTERN` and `_DAG_RUN_TERMINAL_STATES = frozenset({"success", "failed"})` with backoff `0.5 → 10.0`s and `AIRFLOW_CTL_TEST_DAG_RUN_TIMEOUT` (default `300`) (airflow-ctl-tests/tests/airflowctl_tests/conftest.py:48-68, airflow-ctl-tests/tests/airflowctl_tests/constants.py:40-44).
- `airflow-e2e-tests` packages as `name = "apache-airflow-e2e-tests"` depending on `apache-airflow-core`, `apache-airflow-devel-common`, `testcontainers>=4.12.0`, `boto3>=1.42.79` (airflow-e2e-tests/pyproject.toml:29-48).
- `AirflowClient` logs in at `POST {host}/auth/token` with `AIRFLOW_WWW_USER_USERNAME/PASSWORD`, then calls `http://{HOST}/api/v2/...` with `Authorization: Bearer <token>`; helpers are `trigger_dag`, `wait_for_dag_run` (terminal `success`/`failed`), `get_xcom_value`, `get_task_state_store`, `set_variable`, `get_task_logs` (airflow-e2e-tests/tests/airflow_e2e_tests/e2e_test_utils/clients.py:47-137).
- E2E modes are selected by `E2E_TEST_MODE` (default `basic`) with compose overlays for `localstack.yml` (S3), `elasticsearch.yml`/`opensearch.yml`, `kafka.yml`, `openlineage.yml`, `go.yml`, `java.yml`, `ts.yml` (airflow-e2e-tests/tests/airflow_e2e_tests/constants.py:24-55, airflow-e2e-tests/docker/go.yml:1-18, airflow-e2e-tests/docker/java.yml:1-10, airflow-e2e-tests/docker/ts.yml:1-8).
- OpenLineage e2e copies `providers/openlineage/tests/system` into the dags folder, strips the `from tests_common.test_utils.system_tests import get_test_run` footer, emits via `system.openlineage.transport.variable.VariableTransport`, and a run ending `success` means the in-DAG `OpenLineageTestOperator` matched expected events (airflow-e2e-tests/tests/airflow_e2e_tests/openlineage_tests/prepare_dags.py:1-35, airflow-e2e-tests/tests/airflow_e2e_tests/openlineage_tests/harness.py:1-8, airflow-e2e-tests/docker/openlineage.yml:1-18).
---
## airflow-ctl-tests packaging and hooks
> `name = "apache-airflow-ctl-tests"` (airflow-ctl-tests/pyproject.toml:30)
> `dependencies = ["apache-airflow-ctl", "apache-airflow-devel-common"]` (airflow-ctl-tests/pyproject.toml:44-47)

| File | Claim |
|---|---|
| `airflow-ctl-tests/pyproject.toml:50-70` | `tool.pytest addopts = ["-rasl", "--verbosity=2", "-p no:flaky/no:nose/no:legacypath"]`, `python_files = ["*.py"]`, `tmp_path_retention_count = "2"`, `tmp_path_retention_policy = "failed"` |
| `airflow-ctl-tests/.pre-commit-config.yaml:7-23` | `check-airflowctl-command-coverage` via `../scripts/ci/prek/check_airflowctl_command_coverage.py`; `mypy-airflow-ctl-tests` via `run_mypy_full_dist_local_venv_or_breeze_in_ci.py airflow-ctl-tests` |
| `airflow-ctl-tests/tests/airflowctl_tests/__init__.py:1-7` | `console = Console(width=400, color_system="standard")`, `__all__ = ["console"]` |

## airflow-ctl harness (`conftest.py`, `constants.py`)
Constants (airflow-ctl-tests/tests/airflowctl_tests/constants.py:22-44):

> `DOCKER_IMAGE = os.environ.get("DOCKER_IMAGE") or DEFAULT_DOCKER_IMAGE` where `DEFAULT_DOCKER_IMAGE = f"ghcr.io/apache/airflow/main/prod/python{DEFAULT_PYTHON_MAJOR_MINOR_VERSION}:latest"`
> `DOCKER_COMPOSE_HOST_PORT = os.environ.get("HOST_PORT", "localhost:8080")`
> `DOCKER_COMPOSE_FILE_PATH = AIRFLOW_ROOT_PATH / "airflow-core" / "docs" / "howto" / "docker-compose" / "docker-compose.yaml"`
> `LOGIN_COMMAND = f"auth login --username {API_USERNAME} --password {API_PASSWORD}"` with `API_USERNAME = "airflow"`, `API_PASSWORD = "airflow"`
> `LOGIN_OUTPUT = "Login successful! Welcome to airflowctl!"`
> `DAG_RUN_WAIT_TIMEOUT = float(os.environ.get("AIRFLOW_CTL_TEST_DAG_RUN_TIMEOUT", "300"))`

Wait helpers (airflow-ctl-tests/tests/airflowctl_tests/conftest.py:48-105):

> `_XCOM_TARGET_PATTERN = re.compile(r'^xcom\s+(?:add|get|list|edit|delete)\s+(\S+)\s+"(manual__[^"]+)"')`
> `_DAG_RUN_TERMINAL_STATES = frozenset({"success", "failed"})`
> `_API_REQUEST_TIMEOUT = 30`, `_POLL_INITIAL_DELAY = 0.5`, `_POLL_MAX_DELAY = 10.0`

| Helper | Behaviour |
|---|---|
| `_get_access_token()` (conftest.py:68-74) | Caches `generate_access_token(API_USERNAME, API_PASSWORD, DOCKER_COMPOSE_HOST_PORT)` in `_CtlTestState.access_token` |
| `_request_api(path)` (conftest.py:77-85) | `GET http://{HOST}/api/v2/{path}` with `Authorization: Bearer <token>`, `timeout=30` |
| `_find_dag_run_state` (conftest.py:88-100) | Returns `None` on `>=500`/connection errors (retryable); re-raises `404`/`401` |
| `_compute_poll_delays` (conftest.py:111-116) | Yields `0.5, 1.0, 2.0, 4.0, 8.0, 10.0, 10.0, ...` |
| `_build_dag_run_waiter` (conftest.py:141-161) | Spends the timeout budget once per `(dag_id, dag_run_id)`; later calls `pytest.skip` if still non-terminal, pass through if finished late |
| `run_command` (conftest.py:180-242) | `Popen("airflowctl auth login && airflowctl <cmd>", ...)`, `communicate(timeout=60)`, trims login output, asserts `returncode == 0` and no error-pattern match |
| `pytest_sessionstart` (conftest.py:252-293) | `uv pip install <root>/airflow-ctl`, verifies `import airflowctl.api.client`, then `docker_compose_up(...)` |

Fixtures (airflow-ctl-tests/tests/airflowctl_tests/conftest.py:164-178): `wait_for_dag_run` (session, returns `_build_dag_run_waiter()`), `api_token` (session, returns `_get_access_token()`), `run_command` (function, takes `wait_for_dag_run`).

## airflowctl command matrix and focused tests
`test_airflowctl_commands.py` builds `TEST_COMMANDS` (airflow-ctl-tests/tests/airflowctl_tests/test_airflowctl_commands.py:51-153) covering `auth token/list-envs`, `assets list/get/create-event/set-state-store/get-state-store/list-state-store/delete-state-store/clear-state-store`, `backfill list`, `config get/list/lint`, `connections create/list/get/update/import/delete`, `dags list/get/get-details/get-stats/get-tags/get-version/list-import-errors/list-version/list-warning/trigger/state/next-execution/pause/unpause/update`, `dagrun get/list/delete`, `tasks failed-deps/states-for-dag-run/state/clear`, `taskinstances get/get-dependencies/list`, `xcom add/get/list/edit/delete`, `jobs list`, `pools create/list/get/update/import/export/delete`, `providers list`, `variables create/list/get/update/import/delete`, `plugins list/list-import-errors`, `version --remote`.

Auth/env matrix (test_airflowctl_commands.py:154-236):

| Test | Env |
|---|---|
| `test_airflowctl_commands` | `{"AIRFLOW_CLI_DEBUG_MODE": "true"}`, `skip_login=True`, commands prefixed with `auth login --username airflow --password airflow` |
| `test_airflowctl_commands_skip_keyring` | `{"AIRFLOW_CLI_TOKEN": api_token, "AIRFLOW_CLI_DEBUG_MODE": "false", "AIRFLOW_CLI_ENVIRONMENT": "nokeyring"}` with `auth login --skip-keyring` prefix |
| `test_airflowctl_no_auth_commands` (`version --remote`) | `{"AIRFLOW_HOME": tmp_path, "AIRFLOW_CLI_ENVIRONMENT": "no-auth", "AIRFLOW_CLI_DEBUG_MODE": "false"}` |
| `test_hardcoded_xcom_key_would_collide` | Regression: derived `_XCOM_KEY_1 != _XCOM_KEY_2` so two parametrized `xcom add` commands never collide |

Sensitive masking (test_config_sensitive_masking.py:1-37): `SENSITIVE_CONFIG_COMMANDS = ["config list", "config get core fernet_key", "config get database sql_alchemy_conn"]`; asserts `"< hidden >" in stdout_result`.

Wait unit tests (test_dag_run_wait.py:1-223): poll-delay growth/cap, return-on-`success`/`failed`, budget clamp (`[0.5, 1.0, 2.0, 1.5]` for `timeout=5`), timeout message contains `dag_id/run_id`, `Dag run state:`, task states and `AIRFLOW_CTL_TEST_DAG_RUN_TIMEOUT_ENV`; `_find_dag_run_state` retries connection-error/`503` but raises `404`/`401`; token fetched once per session; `_request_api` targets `http://{HOST}/api/v2/...` with `Bearer token`.

## e2e packaging, constants, and shared clients
> `name = "apache-airflow-e2e-tests"` (airflow-e2e-tests/pyproject.toml:29)
> `dependencies = ["apache-airflow-core", "apache-airflow-devel-common", "testcontainers>=4.12.0", "boto3>=1.42.79"]` (airflow-e2e-tests/pyproject.toml:43-48)

Key constants (airflow-e2e-tests/tests/airflow_e2e_tests/constants.py:1-60):

| Name | Value |
|---|---|
| `DOCKER_COMPOSE_HOST_PORT` | `os.environ.get("HOST_PORT", "localhost:8080")` |
| `DOCKER_COMPOSE_PATH` | `AIRFLOW_ROOT_PATH / "airflow-core" / "docs" / "howto" / "docker-compose" / "docker-compose.yaml"` |
| `E2E_TEST_MODE` | `os.environ.get("E2E_TEST_MODE", "basic")` |
| `XCOM_BUCKET` | `"test-xcom-objectstorage-backend"` (created by `scripts/init-aws.sh`) |
| `GO_SDK_*` | `GO_SDK_ROOT_PATH=<root>/go-sdk`, `GO_SDK_EXAMPLE_BUNDLE_PKG="./example/bundle"`, `GO_SDK_NATIVE_BUNDLE_PKG="./example/native"`, `GO_SDK_STATE_STORE_RETENTION_DAYS=7`, `GO_BUILDER_IMAGE="golang:1.25-alpine"` |
| `JAVA_SDK_*` | `JAVA_SDK_ROOT_PATH=<root>/java-sdk`, `JAVA_COMPOSE_PATH=docker/java.yml`, `JAVA_DOCKERFILE_PATH=docker/Dockerfile.java` |
| `TS_SDK_*` | `TS_SDK_ROOT_PATH=<root>/ts-sdk`, `TS_COMPOSE_PATH=docker/ts.yml`, `NODE_IMAGE="node:22-slim"` |
| `OPENLINEAGE_*` | `OPENLINEAGE_COMPOSE_PATH=docker/openlineage.yml`, `OPENLINEAGE_COMPAT_DB_COMPOSE_PATH=docker/openlineage-compat-db.yml` |

`AirflowClient` (e2e_test_utils/clients.py:44-137): `create_request_session_with_retries(status_forcelist=[429])`; `token` cached property posts `{"username","password"}` to `{host}/auth/token`; `_make_request(method, endpoint, base_url="http://{HOST}/api/v2")`; `wait_for_dag(dag_id, timeout=120)` retries `404`; `un_pause_dag` PATCHes `{"is_paused": False}`; `trigger_dag` POSTs `dags/{id}/dagRuns`; `wait_for_dag_run(timeout=300)` polls for `success`/`failed`; plus `get_xcom_value`, `get_variable`/`set_variable` (POST then PATCH on `409`), `get_task_state_store`, `get_tasks`, `get_dag_source`, `get_task_logs`, `trigger_dag_and_wait`. `get_s3_client` targets `http://localhost:4566` with `test/test`, `us-east-1` (clients.py:18-26).

`conftest.py` setup modes (names only; body truncated — see below): `_setup_s3_integration`, `_setup_elasticsearch_integration`, `_setup_opensearch_integration`, `_setup_event_driven_integration` (mounts `apache.kafka` + `common.messaging` in-tree sources, writes `AIRFLOW_CONN_KAFKA_DEFAULT` with `bootstrap.servers=broker:29092`), `_setup_xcom_object_storage_integration` (`XCOM_BACKEND=XComObjectStorageBackend`, `XCOM_OBJECTSTORAGE_PATH=s3://aws_default@{XCOM_BUCKET}/xcom`), plus Go/Java/TS/OpenLineage setup helpers, `_SPARK_JAVA_MODULE_OPTIONS`, `_build_dag_bundle_config`, `_create_kafka_topics` (`fizz_buzz`, `dlq`).

## e2e docker overlays and fixtures
| Overlay | Content |
|---|---|
| `docker/Dockerfile.java:8-14` | Extends `${DOCKER_IMAGE}` with `openjdk-17-jre-headless` for `JavaCoordinator` (Spark 3.5.x supports 8/11/17, not 21) |
| `docker/elasticsearch.yml` / `docker/opensearch.yml` | Single-node search backends on `9200` with `curl -f .../_cluster/health` healthchecks (`elasticsearch:9.3.1`, `opensearch:2.19.0`) |
| `docker/go.yml:1-18` | Bind-mounts `./go-bundles:/opt/airflow/go-bundles:ro`, sets `USER/HOME=airflow`, `celery worker -q golang,default` |
| `docker/java.yml:1-10` | Uses `image: airflow-java-worker`, mounts `java-jars/scala-jars/java-test-jars`, `celery worker -q java,scala,java-test,default` |
| `docker/kafka.yml` + `docker/kafka/update_run.sh` | `confluentinc/cp-kafka:7.3.0` KRaft (`broker,controller`), strips `KAFKA_ZOOKEEPER_CONNECT`, formats storage with `kafka-storage random-uuid` |
| `docker/localstack.yml` | `localstack/localstack:4.7`, `SERVICES=s3`, mounts `init-aws.sh` which creates `s3://test-airflow-logs` and `s3://test-xcom-objectstorage-backend` via `http://localhost:4566` |
| `docker/openlineage.yml:1-18` | `AIRFLOW__CORE__LOAD_EXAMPLES='false'`, `PYTHONPATH='/opt/airflow/dags'`, `AIRFLOW__OPENLINEAGE__TRANSPORT='{"type": "system.openlineage.transport.variable.VariableTransport"}'`, versioned-bundle config, `TASK_SUCCESS_OVERTIME='70'` |
| `docker/openlineage-compat-db.yml` | Pins `SQL_ALCHEMY_CONN`/`RESULT_BACKEND` to `postgresql+psycopg2://` for released images predating psycopg3 |
| `docker/ts.yml:1-8` | `node-provider` copies `/usr/local/bin/node` to shared `nodejs-bin`, worker mounts `ts-bundles` + `nodejs-bin`, `celery worker -q typescript,default` |

## Basic, event-driven, logging, and XCom-object-storage e2e
- `basic_tests/test_basic_dag_operations.py:11-27`: triggers `example_xcom_test`, waits, asserts `bash_push/manually_pushed_value == "manually_pushed_value"`.
- `basic_tests/test_example_dags.py:1-62`: parametrized `DAG_IDS` (40 ids from `example_bash_decorator` to `tutorial_taskflow_templates`); `trigger_dag_and_wait(dag_id)` must end `success`.
- `dags/example_xcom_test.py:1-74`: `value_1=[1,2,3]`, `value_2={"a":"b"}`, `push`/`push_by_returning`/`puller`/`pull_value_from_bash_push`, `BashOperator bash_push` pushing `manually_pushed_value`, `do_xcom_push=False`.
- `dags/example_event_driven.py:52-178`: `KAFKA_CONFIG_ID="kafka_default"`, `TOPICS=["fizz_buzz"]`, `DLQ_TOPIC="dlq"`, `RETRY_COUNT=3`; `MessageQueueTrigger(scheme="kafka", kafka_config_id, topics, poll_interval=1, poll_timeout=1, commit_offset=True)`; `kafka_cdc_asset = Asset("kafka_cdc_asset", watchers=[AssetWatcher(name="kafka_cdc", trigger=trigger)])`; `event_driven_consumer` scheduled on `[kafka_cdc_asset]` with `process_message`/`should_handle_dlq`/`handle_dlq`, and `event_driven_producer` (`ProduceToTopicOperator`) emitting 8 orders + 1 malformed message.
- `event_driven_tests/test_event_driven.py:28-133`: `EXPECTED_CONSUMER_RUNS=9`, `EXPECTED_FIZZ_BUZZ_OFFSET=9`, `EXPECTED_DLQ_OFFSET=1`; waits for consumer group (`kafka-consumer-groups --list`), triggers producer, requires 9 `success` consumer runs with 1 DLQ path (`process_message=failed`, `handle_dlq=success`) and 8 normal (`process_message=success`, `handle_dlq=skipped`), then checks topic offsets via `kafka-get-offsets`.
- `e2e_test_utils/base_remote_log_search_test.py:1-118`: `BaseRemoteLoggingSearchTest` (`dag_id="example_xcom_test"`, `task_id="bash_pull"`, `target_index="airflow-e2e-logs"`, `expected_message="finished"`, `max_retries=12`); posts `{"size":200,"query":{"match_all":{}}}` to `{search_url}/{index}/_search`, matches `log_id` prefix + `run_id`, then checks `get_task_logs`; also asserts `error_detail[0]["exc_type"]=="RuntimeError"` on `example_failed_dag/fail_task`.
- `remote_log_elasticsearch_tests/test_remote_logging_elasticsearch.py:5-7` and `remote_log_opensearch_tests/test_remote_logging_opensearch.py:5-7`: subclasses with `search_url = "http://localhost:9200"`.
- `remote_log_tests/test_remote_logging.py:1-64`: S3 remote logging on `example_xcom_test` requires `>=6` objects in `test-airflow-logs` then asserts a task-log `event` source is among `s3://...` keys.
- `xcom_object_storage_tests/test_xcom_object_storage_backend.py:14-60`: triggers `example_xcom_test` with `dag_run_id=test_xcom_object_storage_backend_{uuid4()}`, requires `success`, then requires non-empty `list_objects_v2(Bucket=XCOM_BUCKET)`.

## Go / Java / TypeScript SDK e2e and java-test-bundle
- `go_sdk_tests/test_go_sdk_concurrent_xcom.py:1-41`: `concurrent_xcom_dag/pull_xcoms_concurrently`, single module-scoped `completed_run`, asserts `success`, `num_xcoms==10`, `concurrent_ms < sequential_ms`.
- `go_sdk_tests/test_go_sdk_dag.py:1-109` (tail truncated): `simple_dag` = `python_task_1 >> extract >> transform >> [load, python_task_2]` with `@task.stub(queue="golang")` Go tasks, `ExecutableCoordinator`, `retries=1` on `load` (`RetryTask`/try 2), XCom `go_version`/`timestamp:int`, beep-loop logs, full `sdk.CurrentContext` (`context.ti.*`, `context.dag_run.*`).
- `go_sdk_tests/test_go_sdk_native_dag.py:1-205`: no Python declares `go_native_pipeline/go_native_report/go_native_trigger`; asserts nested groups (`extract.regions.north/south → extract.summarize`), `anyRows → loadRows/reportEmpty`, `pick → publishDaily/publishWeekly`, XComs (`{"region":"north","rows":3}`, `{"total":5}`, `anyRows is True`, `pick=="publishWeekly"`), `seed=={"greeting","host":"example.com"}`, dag-source `language=="go"`, `run_type=="operator_triggered"`.
- `go_sdk_tests/test_go_sdk_task_state.py:1-80`: `task_state_dag/roundtrip_task_state`; `go_e2e_run_id==run_id` with `expires_at is None` (`sdk.NeverExpire`), `go_e2e_counter=={"processed":3,"cursor":"abc-123"}`, `go_e2e_scratch` → `404`, `go_e2e_retained` gap `≈7 days` (`GO_SDK_STATE_STORE_RETENTION_DAYS`).
- `go_sdk_tests/test_go_sdk_taskflow_binding.py:1-96`: `taskflow_binding_dag` asserts `via_flat_args=={"name":"summary","count":3,"ratio":2.5,...,"note_was_null":True}`, struct bindings (`via_struct_no_tags/arg_tag/default/more/fewer/flat_map/struct_map/plain_map`) and mismatch warnings `passed_not_declared`/`declared_not_passed`.
- `go_sdk_tests/test_go_sdk_variable_write.py:1-53`: `variable_write_dag/write_and_delete_variable`; `go_e2e_variable==run_id` with `description="written by the Go SDK e2e test"`, `go_e2e_scratch` → `404`.
- `java_sdk_tests/test_java_sdk_dag.py:1-75` (body truncated): `java_annotation_example` graph `python_task_1 >> extract >> transform >> [load, python_task_2]` via `JavaCoordinator` (`@task.stub(queue="java")`, `AnnotationExample.java`), plus `java_interface_example`, `java_xcom_casting_example`, `scala_spark_example` (`_SPARK_TASK_TIMEOUT=1200`), `java_variable_write`; asserts `success`, numeric `transform` timestamp, `run_label→runLabel` binding, concurrent-client, `load` try 2.
- `java-test-bundle/build.gradle:1-12` + `settings.gradle:1-14` + `gradle.properties:1-3`: `id("org.apache.airflow.sdk") version "${projectVersion}"`, deps `airflow-sdk` + `airflow-sdk-jpl`, Java 11, `airflowBundle { mainClass = "org.apache.airflow.e2e.TestBundleBuilder" }`, `projectVersion=1.0.0-SNAPSHOT`, `rootProject.name = "airflow-e2e-java-test-bundle"`.
- `java-test-bundle/src/java/.../TestBundleBuilder.java:30-48`: `MissingNoArgConstructor`, `NonStaticInner`, `WriteAndDeleteVariable` (`setVariable("java_e2e_variable", runId)`, scratch write+delete); `getDags()` returns `java_uninstantiable` + `java_variable_write`.
- `java-test-bundle/src/resources/dags/java_test_dags.py:8-34`: stub DAGs `@task.stub(queue="java-test")` mirroring the bundle (`java_uninstantiable`, `java_variable_write`).
- `ts_sdk_tests/test_ts_sdk_dag.py:1-120` (tail truncated): `typescript_example` (`python_start/build_message/read_connection/write_and_delete_variable/write_and_read_task_state/clear_task_state`) and `typescript_taskflow_example` (`make_totals/summarize/report/build_message`) from one `airflow-ts-pack` bundle; asserts XCom round-trips (`typescript_message`), connection `typescript_example_http`, variables `typescript_example_last_run/scratch`, state-store `total_entries`/`NEVER_EXPIRE`, `[ts-sdk.runtime] Coordinator runtime started` in logs, `withArgNames` folding.

## OpenLineage e2e harness
- `openlineage_tests/README.md:1-80`: mode `breeze testing airflow-e2e-tests --e2e-test-mode openlineage`; `prepare_dags.py` sources `providers/openlineage/tests/system/openlineage`; overlay `docker/openlineage.yml`; `VariableTransport`; `harness.py` triggers/retries; compat image `docker/openlineage-compat.Dockerfile` (`COPY provider_dist/*.whl` + `pip install`) for `--airflow-version 3.1.8`.
- `openlineage_tests/harness.py:27-192`: `WARMUP_DAG_ID="openlineage_warmup_dag"`, `BATCH_TIMEOUT_SECONDS=360`, `LONG_RUNNING_DAG_IDS=("openlineage_defer_simple_dag",)`, `NO_TRIGGER_MARKER="__notrigger"`; `discover_expected_dag_ids` scans `DAG_ID = "..."`; `OpenLineageE2ERunner.run(expected)` warms up, clears variables, triggers, retries failures once (`{run_id}_retry1`), marks missing DAGs `"missing"`.
- `openlineage_tests/prepare_dags.py:1-63`: `SYSTEM_TESTS_SOURCE=providers/openlineage/tests/system`, `PYTEST_FOOTER_MARKER="from tests_common.test_utils.system_tests import get_test_run"`, `MIN_AIRFLOW_VERSION_FOR_DAG={"example_openlineage_hitl_dag.py": (3,1)}` gated by `E2E_TARGET_AIRFLOW_VERSION`; writes license-free `dag_doc.md="# MD doc file"`.
- `openlineage_tests/dags_extra/e2e_versioned_bundle.py:1-22`: `MockVersionedLocalDagBundle(LocalDagBundle)` with `supports_versioning=True`, SHA1-of-sizes version, `BundleVersion` on new Airflow / bare `str` on compat runs.
- `openlineage_tests/dags_extra/openlineage_warmup_dag.py:15-27`: `DAG_ID="openlineage_warmup_dag"`, single `PythonOperator(task_id="noop")`.
- `openlineage_tests/task_logs.py:22-62`: `LOG_LEVELS_OF_INTEREST={"warning","error","critical"}`, `MAX_HIGHLIGHT_LINES=100`, `format_log_line`/`filter_log_highlights` over structlog JSON-lines, `find_log_paths` picks latest `attempt=N.log` under `dag_id=/run_id=/task_id=`.
- `openlineage_tests/test_openlineage_e2e.py:44-62`: `@pytest.mark.execution_timeout(900)`, `test_all_openlineage_dags_succeed(compose_instance, airflow_dags_path, airflow_logs_path)` asserts zero non-`success` in `runner.run(expected)` and prints `check_events` + failing-task highlights.

## Truncated files (not guessed)
The chunk cuts five bodies with `... (truncated, N more characters)`; only the visible portions are covered above: `airflow-ctl-tests/tests/airflowctl_tests/conftest.py` (419 lines, 4699 chars cut — diagnostics/compose-up tail), `airflow-e2e-tests/tests/airflow_e2e_tests/conftest.py` (1000 lines, 30698 chars cut — most setup/runner bodies), `go_sdk_tests/test_go_sdk_dag.py` (242 chars cut — final `test_transform_logs_...` tail), `java_sdk_tests/test_java_sdk_dag.py` (10443 chars cut — tests after `test_application_logs_preserve_`), `ts_sdk_tests/test_ts_sdk_dag.py` (2352 chars cut — tests after `assert comple`).

**Covers:** airflow-ctl-tests/.gitignore, .pre-commit-config.yaml, pyproject.toml; airflow-ctl-tests/tests/airflowctl_tests/__init__.py, conftest.py, constants.py, fixtures/*.json, test_airflowctl_commands.py, test_config_sensitive_masking.py, test_dag_run_wait.py; airflow-e2e-tests/.gitignore, .pre-commit-config.yaml, pyproject.toml; airflow-e2e-tests/docker/Dockerfile.java, elasticsearch.yml, go.yml, java.yml, kafka/update_run.sh, kafka.yml, localstack.yml, openlineage-compat-db.yml, openlineage-compat.Dockerfile, openlineage.yml, opensearch.yml, ts.yml; airflow-e2e-tests/java-test-bundle/build.gradle, gradle.properties, settings.gradle, src/java/org/apache/airflow/e2e/TestBundleBuilder.java, src/resources/dags/java_test_dags.py; airflow-e2e-tests/scripts/init-aws.sh; airflow-e2e-tests/tests/airflow_e2e_tests/conftest.py, constants.py, dags/example_event_driven.py, dags/example_xcom_test.py, e2e_test_utils/clients.py, e2e_test_utils/base_remote_log_search_test.py, basic_tests/, event_driven_tests/, go_sdk_tests/, java_sdk_tests/, openlineage_tests/ (README, harness.py, prepare_dags.py, task_logs.py, test_openlineage_e2e.py, dags_extra/), remote_log_*_tests/, ts_sdk_tests/, xcom_object_storage_tests/
