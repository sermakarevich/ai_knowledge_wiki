[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Chart and Clients
**In one sentence:** The `chart/` Helm chart deploys Airflow on Kubernetes and the `clients/` tree defines the OpenAPI-generated API client packages.
## Key points
- The chart is Helm v3 (`apiVersion: v2`), named `airflow`, version `2.0.0` with `appVersion: 3.3.2`, gated on PostgreSQL subchart `13.2.24` via `condition: postgresql.enabled` (chart/Chart.yaml:254-273).
- Default deployment is `executor: "CeleryExecutor"`, `airflowVersion: "3.3.2"`, `defaultAirflowTag: "3.3.2"`, with per-image `repository/tag/pullPolicy` under `images:` (chart/values.yaml:31021-31160).
- `templates/check-values.yaml` fails the render on inconsistent combos, e.g. Airflow `<3.1.0`, `redis.password` + `redis.passwordSecretName`, both `elasticsearch.enabled` and `opensearch.enabled`, and `executor` vs `config.core.executor` mismatch (chart/templates/check-values.yaml:7599-7701).
- Shared rendering lives in `templates/_helpers.yaml` (`airflow.fullname`, `standard_airflow_environment`, `custom_airflow_environment`, `git_sync_container`, `keda_airflow_environment`, `jwt_secret_environment`) and `templates/NOTES.txt` prints port-forward, credentials, and deprecation/`fail` guards (chart/templates/_helpers.yaml:6547-6884, chart/templates/NOTES.txt:6390-6547).
- Per-component templates cover `api-server/`, `scheduler/`, `triggerer/`, `workers/`, `dag-processor/`, `flower/`, `pgbouncer/`, `redis/`, `statsd/`, `otel-collector/`, `secrets/`, `configmaps/`, `rbac/`, `jobs/`, `cleanup/`, `database-cleanup/` plus `dags-/logs-persistent-volume-claim.yaml`, `limitrange.yaml`, `resourcequota.yaml` (chart/templates:6884-14866).
- Chart ships companion images (`dockerfiles/pgbouncer`, `dockerfiles/pgbouncer-exporter`), a KubernetesExecutor pod template (`files/pod-template-file.kubernetes-helm-yaml`), StatsD mappings, reference Kustomize overlays, and a pytest suite that renders with `helm template` and validates objects (`chart/tests/chart_utils/helm_template_generator.py:14887-15081`).
- `clients/` holds only OpenAPI client definitions; Python is generated via `breeze release-management prepare-python-client --distribution-format both` (OpenAPI Generator + Hatch), generated code is not committed and is published to `apache/airflow-client-python`, package `apache-airflow-client` version `3.3.2` (clients/README.md:31574-31627, clients/python/version.txt:32797-32801).
---
## Chart identity and install
`chart/Chart.yaml:254-277`:
```yaml
apiVersion: v2
name: airflow
version: 2.0.0
appVersion: 3.3.2
description: The official Helm chart to deploy Apache Airflow, a platform to
  programmatically author, schedule, and monitor workflows
home: https://airflow.apache.org/
sources:
  - https://github.com/apache/airflow
dependencies:
  - name: postgresql
    version: 13.2.24
    repository: https://charts.bitnami.com/bitnami
    condition: postgresql.enabled
```
Packaging excludes VCS, IDE, test, docs, and overlay sources (chart/.helmignore:41-79):
```
.git/
.tests → `tests`
pyproject.toml
.pre-commit-config.yaml
docs/
newsfragments/
kustomize-overlays/
```
Install entry (chart/INSTALL:414-428, chart/docs/index.rst:2228-2267):
```bash
helm install airflow .
helm repo add apache-airflow https://airflow.apache.org
helm upgrade --install airflow apache-airflow/airflow --namespace airflow --create-namespace
```

| Flag / file | Exact name | Meaning (per chunk) |
|---|---|---|
| `fullnameOverride` / `nameOverride` | chart/values.yaml:31021-31040 | substitute full/chart names |
| `useStandardNaming` | chart/values.yaml:31040-31048 | opt-in standard naming; recreates resources + PVCs |
| `revisionHistoryLimit` | chart/values.yaml:31050 | retained ReplicaSets, overridable per Deployment |
| `uid: 50000`, `gid: 0` | chart/values.yaml:31052-31054 | Airflow user/group |
| `airflowHome: /opt/airflow` | chart/values.yaml:31068-31070 | mount-path base |

## Values and schema
Defaults excerpt (chart/values.yaml:31052-31160):
```yaml
defaultAirflowRepository: apache/airflow
defaultAirflowTag: "3.3.2"
airflowVersion: "3.3.2"
executor: "CeleryExecutor"
allowPodLaunching: true
allowJobLaunching: false
env: []
volumes: []
secret: []
enableBuiltInSecretEnvVars:
  AIRFLOW__CORE__FERNET_KEY: true
  AIRFLOW__DATABASE__SQL_ALCHEMY_CONN: true
```
Image pins in chunk (chart/values.yaml:31080-31130): `statsd: quay.io/prometheus/statsd-exporter:v0.31.0`, `redis: 7.2-bookworm`, `pgbouncer: airflow-pgbouncer-2026.04.17-1.23.1`, `pgbouncerExporter: airflow-pgbouncer-exporter-2026.04.17-0.18.0`, `gitSync: registry.k8s.io/git-sync/git-sync:v4.4.2`, `otelCollector: otel/opentelemetry-collector-contrib:0.70.0`.
Top-level value groups visible in chunk include `ingress.{apiServer,web,flower,statsd,pgbouncer}`, `networkPolicies.enabled`, `airflowPodAnnotations`, `rbac.create`, `labels`, `ipFamilyPolicy/ipFamilies`, `imagePullSecrets` (chart/values.yaml:31130-31383, truncated).
Schema meta-enforcement (chart/values_schema.schema.json:31386-31574): every leaf requires `description` + `default`, top-level properties require `x-docsSection`, plus required `x-docsSectionOrder`; `chart/docs/conf.py:1655-1756` flattens `values.schema.json` properties into `sections`/`ordered_sections` for the parameters reference.

## Shared template helpers and guards
Key helpers defined in `chart/templates/_helpers.yaml:6547-6884`:
`airflow.fullname`, `airflow.serviceAccountName`, `airflow.tplDict`, `standard_airflow_environment`, `jwt_secret_environment`, `keda_airflow_environment`, `custom_airflow_environment`, `custom_airflow_environment_from`, `git_sync_container`, `git_sync_ssh_key_volume`.
Verbatim core (chart/templates/_helpers.yaml:6547-6620):
```
{{- define "airflow.fullname" -}}
  {{- if not .Values.useStandardNaming }}
    {{- .Release.Name }}
  {{- else if .Values.fullnameOverride }}
```
Hard-coded env wiring (chart/templates/_helpers.yaml:6620-6680): `AIRFLOW_HOME`, `AIRFLOW__CORE__FERNET_KEY`, `AIRFLOW__DATABASE__SQL_ALCHEMY_CONN`, `AIRFLOW_CONN_AIRFLOW_DB`, `AIRFLOW__API__SECRET_KEY`, conditional `AIRFLOW__CELERY__RESULT_BACKEND` / `AIRFLOW__CELERY__BROKER_URL`, `AIRFLOW__ELASTICSEARCH__HOST` / `AIRFLOW__OPENSEARCH__HOST`, `OTEL_*`.
`check-values.yaml:7599-7701` guard examples:
```
{{ required "This chart only supports Apache Airflow version 3.1.0 and above." nil }}
{{ required "You must not set both values data.brokerUrlSecretName and data.brokerUrl" nil }}
{{ required "You must not set both values elasticsearch.enabled and opensearch.enabled" nil }}
{{ fail "Please configure the executor with `executor`, not `config.core.executor`." }}
```
`NOTES.txt:6390-6547` renders `kubectl port-forward svc/<fullname>-api-server`, Flower port-forward, default user/Postgres credentials, Fernet-key retrieval, KubernetesExecutor log-persistence warning, gitSync `knownHosts` warning, and `fail` on legacy `postgresql.postgresqlUsername/postgresqlPassword`.

## Component templates
Per-component directories (chart/templates:6884-14866) each emit Deployment/StatefulSet plus Service, ServiceAccount, NetworkPolicy, PDB, HPA/KEDA where applicable: `api-server/` (deployment, hpa, httproute, ingress, networkpolicy, pdb, service, serviceaccount), `scheduler/` (deployment, networkpolicy, pdb, service, serviceaccount), `triggerer/` (+ `triggerer-kedaautoscaler.yaml`), `workers/` (`worker-deployment.yaml` 531 lines, `worker-hpa.yaml`, `worker-kedaautoscaler.yaml`, two serviceaccounts, networkpolicy, pdb, service), `dag-processor/`, `flower/`, `pgbouncer/`, `redis/` (statefulset), `statsd/`, `otel-collector/`.
Cross-cutting: `secrets/` (api-secret-key, elasticsearch, fernetkey, flower, git-ssh-key, jwt, kerberos-keytab, metadata-connection, opensearch, pgbouncer x3, redis x2, registry, result-backend), `configmaps/` (api-server, main, extra, otel-collector, statsd), `rbac/` (job-launcher, pod-cleanup, pod-database-cleanup, pod-launcher, pod-log-reader, scc-rolebinding), `jobs/` (create-user, migrate-database + serviceaccounts), `cleanup/` CronJob (only when `cleanup.enabled` and `KubernetesExecutor`), `database-cleanup/` CronJob, `dags-/logs-persistent-volume-claim.yaml`, `limitrange.yaml`, `resourcequota.yaml`, `priorityclasses/`.
KEDA default query (chart/docs/keda.rst:2570-2591):
```sql
SELECT ceil(COUNT(*)::decimal / {{ .Values.config.celery.worker_concurrency }})
FROM task_instance WHERE (state='running' OR state='queued') AND queue IN <queue names>
```
enabled via `workers.celery.keda.enabled=true` (chart/docs/keda.rst:2551-2561).

## Files, docs, overlays, images
- `chart/files/pod-template-file.kubernetes-helm-yaml:4405-4638`: `kind: Pod`, `name: placeholder-name`, base container `name: base` with `DUMB_INIT_SETSID: "0"`, `AIRFLOW__CORE__EXECUTOR`, git-sync init container, kerberos init/sidecar, `workers.kubernetes.{nodeSelector,affinity,tolerations,topologySpreadConstraints,priorityClassName,command,resources,extraContainers}` overrides.
- `chart/files/statsd-mappings.yml:4638-4785` (content truncated in chunk): StatsD exporter mappings.
- Docs (`chart/docs/`): `index.rst` toctree (quick-start, airflow-configuration, adding-connections-and-variables, manage-dag-files, manage-logs, setting-resources-for-containers, keda, using-additional-containers, customizing-workers, customizing-labels, installing-from-sources, extending-the-chart; guides: production-guide, service-account-token-examples, upgrading-to-airflow-3; refs: parameters-ref, release_notes), plus `conf.py:1436-1775` (`PACKAGE_NAME = "helm-chart"`, builds `params`/`ordered_sections`/`jinja_contexts` from `values.schema.json`).
- `chart/kustomize-overlays/`: `README.rst`, `CONTRIBUTING.rst`, `keda/` (`kustomization.yaml`, `scaledobject.yaml`, `triggerauthentication.yaml`, `STATUS.yaml`), `kerberos/` (`kdc-deployment.yaml`, `kdc-service.yaml`, `keytab-bootstrap-job.yaml`, `krb5-configmap.yaml`, `kustomization.yaml`, `rbac.yaml`, `STATUS.yaml`); `.helmignore` states overlays are published in-tree but NOT shipped in the `.tgz` (chart/.helmignore:74-78).
- Images (`chart/dockerfiles/`): `pgbouncer/Dockerfile:981-1062` (`ARG ALPINE_VERSION="3.23"`, builds `pgbouncer-1.23.1`, `EXPOSE 6432`, `USER nobody`, `ENTRYPOINT ["/usr/bin/pgbouncer", "-u", "nobody", ...]`), `pgbouncer-exporter/Dockerfile:1144-1213` (Go `1.23.7` builder fetching `jbub/pgbouncer_exporter` by commit SHA, `ENTRYPOINT ["/bin/pgbouncer_exporter"]`), each with `build_and_push.sh` tagging `apache/airflow:airflow-pgbouncer(-exporter)-<date>-<ver>` multi-arch `linux/amd64,linux/arm64` (chart/dockerfiles/pgbouncer/build_and_push.sh:1064-1142, chart/dockerfiles/pgbouncer-exporter/build_and_push.sh:1215-1293).
- `chart/pyproject.toml:6258-6383`: package `apache-airflow-helm-chart`, deps `apache-airflow-core`, `apache-airflow-devel-common`, `apache-airflow-providers-cncf-kubernetes`; pytest `norecursedirs` includes `overlay_tests`.
- `chart/values.yaml` Argo/Flux/Terraform note (chart/docs/index.rst:2275-2338): must set `createUserJob.useHelmHooks: false`, `createUserJob.applyCustomEnv: false`, `migrateDatabaseJob.useHelmHooks: false`, `migrateDatabaseJob.applyCustomEnv: false`.

## Chart tests
Harness (`chart/tests/chart_utils/helm_template_generator.py:14887-15081`):
```python
def render_chart(name="release-name", values=None, show_only=None, chart_dir=None,
    kubernetes_version=DEFAULT_KUBERNETES_VERSION, namespace=None, api_versions=None):
```
runs `helm template <name> <chart_dir> --values <tmp> --kube-version <v> --namespace <ns> [--show-only ...] [--api-versions ...]`, validates each object against k8s JSON schemas (skipping `postgresql` charts) and CRD fixtures (`keda.sh_scaledobjects.yaml`, Gateway `httproutes.yaml`); `prepare_k8s_lookup_dict` keys objects by `(kind, metadata.name)`.
Suites under `chart/tests/helm_tests/`: `airflow_aux/` (common, annotations, basic chart, chart quality, cleanup pods, configmap, lifecycle, create-user-job, database-cleanup, extra env, roles, PVC, migrate job, pod template, remote logging), `airflow_core/` (api-server, dag-processor, scheduler, triggerer, worker, worker-sets, env, PDBs), `apiserver/`, `dagprocessor/`, `otel_collector/`, `other/` (flower, git-sync x3, hpa, httproute, keda, pgbouncer, redis, statsd, limits, quotas), `redis/`, `security/` (secrets, rbac, scc, security-context), `statsd/`, plus `overlay_tests/` (`_helpers.py`, `conftest.py`, `test_kerberos.py`).

## API clients
`clients/README.md:31574-31627`:
```bash
breeze release-management prepare-python-client --distribution-format both
breeze release-management prepare-python-client --distribution-format both --use-local-hatch
```
Only `Python` listed, via `./gen/python.sh`; generator: OpenAPI Generator image + Hatch (dockerized by default, `--use-local-hatch` for local).
`clients/python/`: `pyproject.toml:32496-32630` (`name = "apache-airflow-client"`, `requires-python = ">=3.11,!=3.15"`, deps `pydantic>=2.11.0`, `python-dateutil`, `urllib3>=2.1.0,!=2.6.0`; hatch sdist/wheel artifacts include `/airflow_client`, `v2.yaml`), `version.txt:32797-32801` (`3.3.2`), `test_python_client.py:32642-32797` (live test: `generate_access_token("admin","admin","localhost:8080")`, `DAGApi.get_dags`, `TaskApi.get_tasks`, `DagRunApi.trigger_dag_run`, `ConfigApi.get_config`), `README.md:32148-32496` (REST conventions: `limit`/`offset`, `update_mask`, CRUD status codes, RFC 7807 errors, `pip install apache-airflow-client`, API version `2.9.0`), `.openapi-generator-ignore:31643-31656` (drops `travis/gitlab/setup.py/tox.ini` etc.), `CHANGELOG.md:31656-31874` (per-release API changes, latest `v3.3.2`).
Truncated in chunk, not paraphrased: `chart/RELEASE_NOTES.rst` (after 1.20.0 header), `chart/docs/conf.py` tail, `chart/docs/manage-dag-files.rst`, `chart/docs/production-guide.rst`, `chart/files/pod-template-file.kubernetes-helm-yaml` tail, `chart/files/statsd-mappings.yml`, `chart/kustomize-overlays/CONTRIBUTING.rst`, `chart/templates/_helpers.yaml` body, `chart/templates/scheduler/scheduler-deployment.yaml`, `chart/templates/triggerer/triggerer-deployment.yaml`, `chart/templates/workers/worker-deployment.yaml`, `chart/values.yaml` body, `clients/python/CHANGELOG.md` tail, `clients/python/README.md` getting-started tail, and most `chart/tests/helm_tests/**` bodies (chunk `... (truncated, N more characters)` markers).

**Covers:** `chart/Chart.yaml`, `chart/values.yaml`, `chart/values.schema.json`, `chart/values_schema.schema.json`, `chart/templates/`, `chart/files/`, `chart/docs/`, `chart/dockerfiles/`, `chart/kustomize-overlays/`, `chart/tests/`, `chart/pyproject.toml`, `clients/README.md`, `clients/python/`
