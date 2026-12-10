[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# kubernetes-tests-and-manifests
**In one sentence:** This component is the KubernetesExecutor system-test harness plus lang-SDK (Python+Go+Java) fixtures, worker pod templates, localstack S3 manifests, and packaging config that prove multi-language DAGs run to success on Kubernetes.
## Key points
- The lang-SDK end-to-end test mixes Python, Go, and Java tasks in one `lang_sdk_combined` Dag and asserts every task and the Dag run reach `success` on `KubernetesExecutor` (`kubernetes-tests/lang_sdk/README.md:109-112`, `kubernetes-tests/tests/kubernetes_tests/test_lang_sdk_coordinator_executor.py:2324-2330`).
- Per-queue routing sends `golang`/`java` queues to `ExecutableCoordinator`/`JavaCoordinator`, each carrying `extra.pod_template_file` so each queue launches its own worker pod template (`kubernetes-tests/lang_sdk/config/values.yaml:320-326`).
- Worker pods stage Go/Java artifacts with an init container running `stage_artifacts.py`, which calls `DagBundlesManager().get_bundle(name).initialize()` and restores the Go execute bit dropped by S3 download (`kubernetes-tests/lang_sdk/README.md:130-135`, `kubernetes-tests/lang_sdk/stage_artifacts.py:1114-1125`).
- The shared object store is in-cluster localstack S3 (`localstack/localstack:4.7`, `SERVICES=s3`) with separate `go-artifacts`, `java-artifacts`, and `dags` buckets reached at `http://localstack.airflow.svc.cluster.local:4566` (`kubernetes-tests/lang_sdk/manifests/localstack.yaml:788-792`, `kubernetes-tests/lang_sdk/README.md:150-151`).
- The Java worker image is the prod image plus `default-jre-headless` so `JavaCoordinator` can exec `java`, while the Go queue uses the plain prod image because the Go bundle is a self-contained static binary (`kubernetes-tests/lang_sdk/Dockerfile.java:69-82`).
- The shared test base (`BaseK8STest`) polls the API server (`/api/v2`, `/monitor/health`), manages JWT sessions with 401/403 refresh, and monitors/polls task and Dag states with `monitor_task` / `ensure_dag_expected_state` / `wait_until_task_in_executor` (`kubernetes-tests/tests/kubernetes_tests/test_base.py:1501-1531`, `kubernetes-tests/tests/kubernetes_tests/test_base.py:1649-1710`).
- Executor-gated suites run `example_kubernetes_executor` and mapping/scheduler-failure cases only on `KubernetesExecutor`, and `example_simplest_dag`/`example_xcom` only on non-Kubernetes executors (`kubernetes-tests/tests/kubernetes_tests/test_kubernetes_executor.py:1772-1777`, `kubernetes-tests/tests/kubernetes_tests/test_other_executors.py:2424-2428`).
- Packaging pins the harness as `apache-airflow-kubernetes-tests 0.0.1` (`requires-python >=3.11,!=3.15`) with `mypy-kubernetes-tests` prek hook and pytest `addopts -rasl --verbosity=2 -p no:flaky,no:nose,no:legacypath` (`kubernetes-tests/pyproject.toml:1221-1248`, `kubernetes-tests/.pre-commit-config.yaml:40-46`).

---
## Lang-SDK coordinator system test
End-to-end test that one Dag mixing **Python + Go + Java** tasks runs to success on `KubernetesExecutor`, using per-queue `extra.pod_template_file` routing in `[sdk] coordinators` (`kubernetes-tests/lang_sdk/README.md:107-112`).

Flow (`kubernetes-tests/lang_sdk/README.md:116-128`):
```
                    localstack (S3)                     scheduler (KubernetesExecutor)
   go-artifacts ─┐   ┌ dags bucket ── S3DagBundle ──► dag-processor parses lang_sdk_combined.py
   java-artifacts┘   │                                         │ task on queue golang/java
                     │                                         ▼
   stub Dag ─────────┘                       reads [sdk] coordinators[key].extra.pod_template_file
                                                              │
                          worker pod (from that pod template):
                          initContainer  stage_artifacts.py  ── S3DagBundle.initialize() ──►
                              pulls go-artifacts / java-artifacts bucket into the shared
                              emptyDir = go-task-handlers / java-task-handlers LocalDagBundle
                          base container  supervisor → coordinator forks the Go binary / Java jar
```

| Path | Role |
| --- | --- |
| `dags/lang_sdk_combined.py` | Python stub Dag (`dag_id=lang_sdk_combined`); uploaded to the `dags` bucket |
| `go_example/` | Go bundle sources (own module, `replace` onto `../../../go-sdk`): `go_extract` / `go_transform` under `lang_sdk_combined` |
| `java_example/` | Java bundle sources (standalone Gradle build, SDK from mavenLocal): `java_extract` / `java_transform` under `lang_sdk_combined` |
| `stage_artifacts.py` | Init-container entrypoint; stages an artifact bucket via DagBundle |
| `pod_templates/lang_sdk_golang.yaml` | `golang` queue worker pod: prod image + go-artifacts init container |
| `pod_templates/lang_sdk_java.yaml` | `java` queue worker pod: JVM image + java-artifacts init container |
| `manifests/localstack.yaml` | In-cluster S3 (localstack) |
| `config/values.yaml` | Helm overrides: KubernetesExecutor, coordinators (+extra.pod_template_file), queue routing, stub-Dag S3 bundle, artifact Dag bundles, AWS conn, scheduler pod-template mount |

SDK source resolution (`breeze k8s setup-lang-sdk-test` / `run-complete-tests --lang-sdk-test` via `_lang_sdk_resolve_sdk_sources()` in `kubernetes_commands.py`):

| Checkout | Go/Java SDK sources |
| --- | --- |
| has `go-sdk/` and `java-sdk/` | its own copies |
| has neither (or only one) | upstream `main`, fetched fresh via `_lang_sdk_fetch_upstream_sdk_sources()` |

Run sequence (`kubernetes-tests/lang_sdk/README.md:186-211`):
```bash
breeze k8s create-cluster
breeze k8s configure-cluster
breeze ui compile-assets
breeze k8s build-k8s-image --rebuild-base-image
breeze k8s upload-k8s-image
breeze k8s deploy-airflow --executor KubernetesExecutor
breeze k8s setup-lang-sdk-test
RUN_LANG_SDK_K8S_TESTS=true breeze k8s tests --executor KubernetesExecutor \
    -- -k test_lang_sdk_combined_dag_succeeds
```
CI runs it in a dedicated `tests-kubernetes-lang-sdk` job (single default Python-Kubernetes combo), not the six-job system-test matrix; provisioning builds and localstack deploy run in parallel (`kubernetes-tests/lang_sdk/README.md:213-223`). `LANG_SDK_NATIVE_TOOLCHAIN=true` builds with host `go`/`./gradlew` using `actions/setup-go`, `actions/setup-java`, and `actions/cache` with `lang-sdk-go-v1-` / `lang-sdk-gradle-v1-` keys (`kubernetes-tests/lang_sdk/README.md:225-234`).

## Helm values and Dag-bundle config
Helm overrides applied with `helm ... -f` by `breeze k8s setup-lang-sdk-test` (`kubernetes-tests/lang_sdk/config/values.yaml:257-261`):

```yaml
executor: KubernetesExecutor
extraEnv: |
  - name: AIRFLOW_CONN_AWS_LOCALSTACK
    valueFrom:
      secretKeyRef:
        name: lang-sdk-aws-conn
        key: uri
scheduler:
  extraVolumes:
    - name: lang-sdk-pod-templates
      configMap:
        name: lang-sdk-pod-templates
  extraVolumeMounts:
    - name: lang-sdk-pod-templates
      readOnly: true
      mountPath: /opt/airflow/lang_sdk/pod_templates
dagProcessor:
  dagBundleConfigList:
    - name: dags-folder
      classpath: "airflow.dag_processing.bundles.local.LocalDagBundle"
      kwargs: {}
    - name: lang-sdk-dags
      classpath: "airflow.providers.amazon.aws.bundles.s3.S3DagBundle"
      kwargs:
        bucket_name: "dags"
        aws_conn_id: "aws_localstack"
    - name: go-task-handlers
      classpath: "airflow.dag_processing.bundles.local.LocalDagBundle"
      kwargs:
        path: "/opt/airflow/artifacts/go-artifacts"
    - name: java-task-handlers
      classpath: "airflow.dag_processing.bundles.local.LocalDagBundle"
      kwargs:
        path: "/opt/airflow/artifacts/java-artifacts"
```

Coordinator routing (single-line JSON because `airflow.cfg` is ini; `yamllint disable-line rule:line-length`):
```ini
[sdk]
coordinators={"go-sdk": {"classpath": "airflow.sdk.coordinators.executable.ExecutableCoordinator", "kwargs": {"task_handler_bundle_name": "go-task-handlers"}, "extra": {"pod_template_file": "/opt/airflow/lang_sdk/pod_templates/lang_sdk_golang.yaml"}}, "java-sdk": {"classpath": "airflow.sdk.coordinators.java.JavaCoordinator", "kwargs": {"task_handler_bundle_name": "java-task-handlers"}, "extra": {"pod_template_file": "/opt/airflow/lang_sdk/pod_templates/lang_sdk_java.yaml", "worker_container_repository": "lang-sdk-java-worker", "worker_container_tag": "latest"}}}
queue_to_coordinator={"golang": "go-sdk", "java": "java-sdk"}
```
(`kubernetes-tests/lang_sdk/config/values.yaml:315-326`).

## Stub Dag, Go bundle, and Java bundle
`kubernetes-tests/lang_sdk/dags/lang_sdk_combined.py:348-411`:
```python
@task()
def python_task_1():
    return "value_from_python_task_1"

@task.stub(queue="golang")
def go_extract(): ...

@task.stub(queue="golang")
def go_transform(): ...

@task.stub(queue="java")
def java_extract(): ...

@task.stub(queue="java")
def java_transform(): ...

@task()
def python_task_2():
    print("python_task_2")

@dag(dag_id="lang_sdk_combined")
def lang_sdk_combined():
    (
        python_task_1()
        >> go_extract()
        >> go_transform()
        >> java_extract()
        >> java_transform()
        >> python_task_2()
    )
```
Chain is `python_task_1 >> go_extract >> go_transform >> java_extract >> java_transform >> python_task_2`; `dag_id` and Go/Java task ids must match the identities the bundles expose (`kubernetes-tests/lang_sdk/dags/lang_sdk_combined.py:350-365`).

`kubernetes-tests/lang_sdk/go_example/main.go:498-551`:
```go
const combinedDagID = "lang_sdk_combined"
bundle := airflow.Bundle()
bundle.Register(
    airflow.TaskHandler(combinedDagID, "go_extract", goExtract),
    airflow.TaskHandler(combinedDagID, "go_transform", goTransform),
)
func goExtract(actx airflow.Context) (any, error) {
    actx.Logger().InfoContext(actx, "go_extract running")
    return map[string]any{
        "go_version": runtime.Version(),
        "timestamp":  time.Now().UnixNano(),
    }, nil
}
func goTransform(actx airflow.Context) error {
    val, err := actx.Client().GetVariable(actx, "my_variable")
    ...
}
```
`go.mod` is `module github.com/apache/airflow/kubernetes-tests/lang_sdk/go_example`, `go 1.25.0`, `require github.com/apache/airflow/go-sdk v0.0.0` with `replace github.com/apache/airflow/go-sdk => ../../../go-sdk` and `tool github.com/apache/airflow/go-sdk/cmd/airflow-go-pack` (`kubernetes-tests/lang_sdk/go_example/go.mod:424-445`).

`kubernetes-tests/lang_sdk/java_example/src/java/org/apache/airflow/k8sexample/CombinedExample.java:712-726`:
```java
@Builder.TaskHandler(dag = "lang_sdk_combined", task = "java_extract")
public long extract(Client client) {
  logger.info("java_extract running");
  return new Date().getTime();
}
@Builder.TaskHandler(dag = "lang_sdk_combined", task = "java_transform")
public void transform(Client client) {
  var variable = client.getVariable("my_variable");
  logger.info("java_transform obtained variable {}", variable);
}
```
Bundle builder registers only handlers, no Dag (`kubernetes-tests/lang_sdk/java_example/src/java/org/apache/airflow/k8sexample/K8sBundleBuilder.java:755-765`):
```java
public static Bundle build() {
  return new Bundle().register(CombinedExample.class);
}
public static void main(String[] args) {
  Server.create(args).serve(build());
}
```
Gradle: `id("org.apache.airflow.sdk") version "${projectVersion}"`, `mavenLocal()` + `mavenCentral()`, `airflow-sdk` + `airflow-sdk-processor:${projectVersion}` + `slf4j-simple:2.0.17`, Java 11 toolchain, `srcDir("src/java")`, `airflowBundle { mainClass = "org.apache.airflow.k8sexample.K8sBundleBuilder" }` (`kubernetes-tests/lang_sdk/java_example/build.gradle:583-613`); `projectVersion=1.0.0-SNAPSHOT` (`kubernetes-tests/lang_sdk/java_example/gradle.properties:637`); `rootProject.name = "airflow-java-sdk-k8s-example"` (`kubernetes-tests/lang_sdk/java_example/settings.gradle:675`).

## Pod templates, localstack manifest, and staging script
`Dockerfile.java` worker image (`kubernetes-tests/lang_sdk/Dockerfile.java:69-82`):
```dockerfile
ARG BASE_IMAGE
FROM ${BASE_IMAGE}
USER root
RUN apt-get update \
    && apt-get install --no-install-recommends -y default-jre-headless \
    && apt-get clean \
    && rm -rf /var/lib/apt/lists/*
USER airflow
```

Golang template init container (`kubernetes-tests/lang_sdk/pod_templates/lang_sdk_golang.yaml:886-915`):
```yaml
initContainers:
  - name: stage-go-bundle
    image: __LANG_SDK_GO_IMAGE__
    imagePullPolicy: IfNotPresent
    command: ["python", "/opt/airflow/lang_sdk/stage_artifacts.py"]
    env:
      - name: AIRFLOW_HOME
        value: /opt/airflow
      - name: ARTIFACT_BUNDLE_NAME
        value: go-artifacts
      - name: STAGE_CHMOD_EXEC
        value: "true"
      - name: AIRFLOW__DAG_PROCESSOR__DAG_BUNDLE_STORAGE_PATH
        value: /opt/airflow/artifacts
      - name: AIRFLOW__DAG_PROCESSOR__DAG_BUNDLE_CONFIG_LIST
        value: >-
          [{"name": "go-artifacts",
            "classpath": "airflow.providers.amazon.aws.bundles.s3.S3DagBundle",
            "kwargs": {"bucket_name": "go-artifacts", "aws_conn_id": "aws_localstack"}}]
```
Java template differs by `name: stage-java-jar`, `image: __LANG_SDK_JAVA_IMAGE__`, `ARTIFACT_BUNDLE_NAME: java-artifacts`, no `STAGE_CHMOD_EXEC`, and `bucket_name: java-artifacts` (`kubernetes-tests/lang_sdk/pod_templates/lang_sdk_java.yaml:1009-1030`). Both share `emptyDir` volumes `airflow-logs` and `lang-sdk-artifacts`, `configMap` volumes `lang-sdk-scripts` and `airflow-config`, `restartPolicy: Never`, `serviceAccountName/ServiceAccount: airflow-worker-kubernetes`, `runAsUser/fsGroup: 50000`, `schedulerName: default-scheduler`, and base container env `AIRFLOW__CORE__EXECUTOR: LocalExecutor` plus fernet-key/metadata secrets (`kubernetes-tests/lang_sdk/pod_templates/lang_sdk_golang.yaml:916-971`, `kubernetes-tests/lang_sdk/pod_templates/lang_sdk_java.yaml:1037-1091`).

Localstack (`kubernetes-tests/lang_sdk/manifests/localstack.yaml:793-848`): `Deployment` `localstack` in namespace `airflow`, `image: localstack/localstack:4.7`, `containerPort: 4566`, `SERVICES=s3`, `AWS_DEFAULT_REGION=us-east-1`, readiness/liveness probes on `/_localstack/health`; `Service` `localstack` port `4566->4566`.

`stage_artifacts.py` env contract (`kubernetes-tests/lang_sdk/stage_artifacts.py:1127-1135`): `ARTIFACT_BUNDLE_NAME`, `AIRFLOW__DAG_PROCESSOR__DAG_BUNDLE_CONFIG_LIST`, `AIRFLOW__DAG_PROCESSOR__DAG_BUNDLE_STORAGE_PATH`, `STAGE_CHMOD_EXEC` (`"true"` for Go, unset/false for Java). Core logic (`kubernetes-tests/lang_sdk/stage_artifacts.py:1149-1188`):
```python
def stage_artifacts(bundle_name: str, *, make_executable: bool) -> Path:
    from airflow.dag_processing.bundles.manager import DagBundlesManager
    bundle = DagBundlesManager().get_bundle(name=bundle_name)
    bundle.initialize()
    root = Path(bundle.path)
    staged = sorted(p for p in root.rglob("*") if p.is_file())
    if make_executable:
        for p in staged:
            p.chmod(p.stat().st_mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)
    ...
def main() -> None:
    bundle_name = os.environ["ARTIFACT_BUNDLE_NAME"]  # KeyError -> log + sys.exit(2)
    make_executable = os.environ.get("STAGE_CHMOD_EXEC", "").lower() == "true"
    root = stage_artifacts(bundle_name, make_executable=make_executable)
    if not any(root.rglob("*")):  # log + sys.exit(1)
        ...
```

## Kubernetes test harness
Fixtures (`kubernetes-tests/tests/kubernetes_tests/conftest.py:1364-1398`): `DATA_FILES_DIRECTORY = Path(__file__).resolve().parent`; autouse `initialize_providers_manager` calls `ProvidersManager().initialize_providers_configuration()`; `pod_template` resolves `pod.yaml`; `basic_pod_template` resolves `basic_pod.yaml`; `create_connection_without_db` sets `AIRFLOW_CONN_{conn_id}` via `monkeypatch.setenv(env_var_name, connection.as_json())`.

Pod fixtures: `basic_pod.yaml` is `Pod/test-pod` in `default` running `ubuntu:24.04` with `echo {"hello" : "world"} | cat > /airflow/xcom/return.json` and `restartPolicy: Never` (`kubernetes-tests/tests/kubernetes_tests/basic_pod.yaml:1325-1337`); `pod.yaml` is `Pod/memory-demo` in `mem-example` running `ghcr.io/apache/airflow-stress:1.0.4-2021.07.04` with `200Mi/100Mi` memory limits/requests (`kubernetes-tests/tests/kubernetes_tests/pod.yaml:1421-1437`).

`BaseK8STest` (`kubernetes-tests/tests/kubernetes_tests/test_base.py:1501-1531`): `host = KUBERNETES_HOST_PORT + "/api/v2"` from `CLUSTER_HOST`/`CLUSTER_FORWARDED_PORT` (default `localhost:8080`); `EXECUTOR` from env; `use_fab_auth_manager` from `USE_FAB_AUTH_MANAGER` (default true); `password = "admin"`; `base_tests_setup` ensures `airflow-api-server` health, refreshes JWT via `generate_access_token`, and polls `http://{host}/monitor/health`. Helpers: `_describe_resources` dumps pods/PV/PVCs via `kubectl describe` to `/tmp/k8s_test_resources_{namespace}_{kubeconfig}_{test_id}.txt`; `monitor_task(host, dag_run_id, dag_id, task_id, expected_final_state, timeout)` polls `/dags/{dag_id}/dagRuns/{dag_run_id}/taskInstances/{task_id}` every 5s and breaks early on `failed/upstream_failed/removed`; `wait_until_task_in_executor` polls until `queued/running/success/failed/upstream_failed/removed`; `ensure_resource_health(resource_name, namespace="airflow", ...)` (`kubernetes-tests/tests/kubernetes_tests/test_base.py:1532-1716`).

`TestKubernetesExecutor` (skip unless `EXECUTOR == "KubernetesExecutor"`, `executor_task_key` fixture over `[False, True]` for coordinates/uuid with `supports_task_instance_uuid` monkeypatch): `test_integration_run_dag` (`example_kubernetes_executor`/`start_task`), `test_integration_run_dag_task_mapping` (`example_task_mapping_second_order`/`get_nums`), `test_integration_run_dag_with_scheduler_failure` (deletes scheduler pod, asserts `test-namespace` emptied), plus three `_change_state` logging unit tests for terminated-container details, `failure_details=None`, and non-FAILED state asserting no log/client calls (`kubernetes-tests/tests/kubernetes_tests/test_kubernetes_executor.py:1760-1968`).

`TestKubernetesPodOperatorSystem` (1592-line file): builds `expected_pod` with `ubuntu:24.04`, `bash -cx`/`echo 10`, labels `kubernetes_pod_operator=True`, `airflow_kpo_in_cluster=False`, and `XCOM_STARTUP_TIMEOUT_SECONDS = 300` for alpine sidecar cold-pull on ARM; covers xcom push defaults, config-file move, working pod, skip cleanup, delete pod, `skip_on_exit_code=42 -> AirflowSkipException`, `already_checked` labels on keep-pod success/failure (`kubernetes-tests/tests/kubernetes_tests/test_kubernetes_pod_operator.py:2024-2298`). Truncated in source chunk after line 2298; remaining assertions not verified here.

`TestLangSdkCoordinatorExecutor` (skip unless `EXECUTOR == "KubernetesExecutor"` and `RUN_LANG_SDK_K8S_TESTS` in `true/1`): `DAG_ID = "lang_sdk_combined"`, `TASK_IDS = [python_task_1, go_extract, go_transform, java_extract, java_transform, python_task_2]`, `_TIMEOUT = 600`; `_ensure_variable` POSTs `/variables` accepting `200/201/409`; `test_lang_sdk_combined_dag_succeeds` (execution_timeout 900) monitors each task then the Dag to `success` (`kubernetes-tests/tests/kubernetes_tests/test_lang_sdk_coordinator_executor.py:2342-2392`).

`TestCeleryAndLocalExecutor` (skip when `EXECUTOR == "KubernetesExecutor"`): `test_integration_run_dag` on `example_simplest_dag`/`my_task`, and `test_integration_run_dag_with_scheduler_failure` on `example_xcom` (`push`/`puller`) that waits for executor handoff before killing the scheduler and resolves `deployment` (Celery) vs `statefulset` (Local) health checks (`kubernetes-tests/tests/kubernetes_tests/test_other_executors.py:2424-2509`).

## Packaging, lint, and manifests placeholder
`pyproject.toml` (`kubernetes-tests/pyproject.toml:1210-1281`): `build-system` hatchling 1.32.4 + packaging/plugspec/tomlkit/trove-classifiers; `name = "apache-airflow-kubernetes-tests"`, `requires-python = ">=3.11,!=3.15"`, deps `apache-airflow-core`, `apache-airflow-devel-common`, `apache-airflow-providers-cncf-kubernetes`, `apache-airflow-providers-standard`, `apache-airflow-task-sdk`, `requests>=2.32.0,<3`, `urllib3>=2.1.0,!=2.6.0` (pin avoids kubernetes-client `getheaders()` breakage); pytest `python_files = ["*.py"]`, `tmp_path_retention_count = "2"`, `tmp_path_retention_policy = "failed"`; sdist `exclude = ["*"]`, wheel `bypass-selection = true`; `mypy` group `apache-airflow-devel-common[mypy]`.

Pre-commit (`kubernetes-tests/.pre-commit-config.yaml:33-46`): `default_stages: [pre-commit, pre-push]`, `minimum_prek_version: '0.3.4'`, hook `mypy-kubernetes-tests` via `../scripts/ci/prek/run_mypy_full_dist_local_venv_or_breeze_in_ci.py kubernetes-tests`, `pass_filenames: false`, `require_serial: true`. Ignores: `kubernetes-tests/.gitignore` lists `.env`, `*.iml`; `go_example/.gitignore` lists `/bin/`, `/.home/`; `java_example/.gitignore` lists `.gradle/`, `build/`; `manifests/.gitignore` contains only `*` (`manifests/.gitignore:2518`).

Truncated files in chunk (contents beyond the cut not claimed): `kubernetes-tests/tests/kubernetes_tests/test_base.py` truncated after `ensure_resource_health(resource_name, namespace="airflow", resource_ty...` (chunk line 1716-1717); `kubernetes-tests/tests/kubernetes_tests/test_kubernetes_pod_operator.py` truncated at chunk line 2298-2299 with ~49502 further characters unshown.

**Covers:** `kubernetes-tests/.gitignore`, `kubernetes-tests/.pre-commit-config.yaml`, `kubernetes-tests/pyproject.toml`, `kubernetes-tests/lang_sdk/Dockerfile.java`, `kubernetes-tests/lang_sdk/README.md`, `kubernetes-tests/lang_sdk/config/values.yaml`, `kubernetes-tests/lang_sdk/dags/lang_sdk_combined.py`, `kubernetes-tests/lang_sdk/go_example/.gitignore`, `kubernetes-tests/lang_sdk/go_example/go.mod`, `kubernetes-tests/lang_sdk/go_example/go.sum`, `kubernetes-tests/lang_sdk/go_example/main.go`, `kubernetes-tests/lang_sdk/java_example/.gitignore`, `kubernetes-tests/lang_sdk/java_example/build.gradle`, `kubernetes-tests/lang_sdk/java_example/gradle.properties`, `kubernetes-tests/lang_sdk/java_example/settings.gradle`, `kubernetes-tests/lang_sdk/java_example/src/java/org/apache/airflow/k8sexample/CombinedExample.java`, `kubernetes-tests/lang_sdk/java_example/src/java/org/apache/airflow/k8sexample/K8sBundleBuilder.java`, `kubernetes-tests/lang_sdk/manifests/localstack.yaml`, `kubernetes-tests/lang_sdk/pod_templates/lang_sdk_golang.yaml`, `kubernetes-tests/lang_sdk/pod_templates/lang_sdk_java.yaml`, `kubernetes-tests/lang_sdk/stage_artifacts.py`, `kubernetes-tests/tests/kubernetes_tests/__init__.py`, `kubernetes-tests/tests/kubernetes_tests/basic_pod.yaml`, `kubernetes-tests/tests/kubernetes_tests/conftest.py`, `kubernetes-tests/tests/kubernetes_tests/pod.yaml`, `kubernetes-tests/tests/kubernetes_tests/test_base.py` (truncated), `kubernetes-tests/tests/kubernetes_tests/test_kubernetes_executor.py`, `kubernetes-tests/tests/kubernetes_tests/test_kubernetes_pod_operator.py` (truncated), `kubernetes-tests/tests/kubernetes_tests/test_lang_sdk_coordinator_executor.py`, `kubernetes-tests/tests/kubernetes_tests/test_other_executors.py`, `manifests/.gitignore`
