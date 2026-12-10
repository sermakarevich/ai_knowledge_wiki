---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---
> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Retrieval Practice: apache/airflow

### Q1. What is Apache Airflow and what kind of workflows does it suit best?
> [!tip]- Answer
> Airflow is a platform to programmatically author, schedule, and monitor workflows defined as code, so they are maintainable, versionable, testable, and collaborative, with the scheduler executing tasks on workers per dependencies and CLI plus UI tooling for surgery and monitoring.
> It suits mostly static, slowly changing workflows with idempotent tasks that pass only metadata via XCom, and it orchestrates data, ML, and agentic/LLM workloads rather than streaming. See [[wiki/01-overview|Overview]].

### Q2. How do airflow-core and airflow-ctl differ in how they drive an Airflow deployment?
> [!tip]- Answer
> airflow-core is the scheduler/DAG-model/executor/API-server runtime invoked locally via the `airflow` CLI, which builds its parser, applies kerberos env vars when configured, and dispatches through `args.func(args)`, with the scheduler running a `SchedulerJobRunner` over `Job` rows.
> airflow-ctl is a separate remote CLI that drives the same deployments through the REST API without scheduler access, dispatching via `safe_call_command`. See [[wiki/02-airflow-core-and-airflow-ctl|airflow-core-and-airflow-ctl]].

### Q3. How does the Task SDK isolate task execution and what is the stable authoring namespace?
> [!tip]- Answer
> The stable authoring namespace is `airflow.sdk` (`DAG`, `dag`, `task`, operators, assets, timetables), replacing legacy paths like `airflow.models.dag.DAG`, and each task runs in an isolated Task-Runner subprocess managed by a Supervisor parent process.
> The two communicate over a length-prefixed msgpack protocol on stdin plus a JSON logs socket, and only the Supervisor holds the identity JWT while proxying Execution-API calls made through a tenacity-retried client. See [[wiki/03-task-sdk|Task SDK]].

### Q4. What does the performance harness generate and how are providers governed?
> [!tip]- Answer
> The performance framework generates synthetic DAGs whose count, task count, shape (`NO_STRUCTURE`, `LINEAR`, `BINARY_TREE`, `STAR`, `GRID`), schedule, and operator behavior are controlled through `PERF_*` environment variables validated before materialization.
> The providers tree ships 90+ independent integration packages of hooks, operators, sensors, and triggers that enter through Incubation, release in batches under SEMVER, and are guarded by prek/ast-grep checks. See [[wiki/04-providers|Performance and Providers]].

### Q5. How is the provider ecosystem published through summary docs and the Registry?
> [!tip]- Answer
> `providers-summary-docs/` builds a Sphinx site aggregating per-extension pages under `core-extensions/` rendered by custom `airflow-*` directives, and documents the custom-provider contract of an `apache_airflow_provider` entry point conforming to the provider info schema.
> The Registry is an Eleventy static site fed by a `provider.yaml` extraction pipeline into JSON APIs, with Pagefind plus build-time category matching for search. See [[wiki/05-providers-registry-docs|Providers Summary Docs and Registry]].

### Q6. What does the Helm chart deploy and how are the API clients produced?
> [!tip]- Answer
> The `chart/` Helm v3 chart deploys Airflow on Kubernetes with a default `CeleryExecutor`, per-component templates for api-server, scheduler, triggerer, workers, and supporting services, plus `check-values.yaml` guards that fail renders on inconsistent combinations.
> The `clients/` tree holds only OpenAPI client definitions, with the Python client generated via Breeze release-management commands and published as `apache-airflow-client` without committing generated code. See [[wiki/06-chart-and-clients|Chart and Clients]].

### Q7. How do the Go and Java SDKs let authors write tasks outside Python?
> [!tip]- Answer
> Both SDKs build on the Task Execution Interface from AIP-72, where a small Python `@task.stub(queue=...)` stub declares DAG shape and the `queue=` value routes the task to the Go or Java runtime over the coordinator protocol with `--comm`/`--logs` channels.
> Go ships self-contained `AFBNDL01` executables packed by `airflow-go-pack`, while the Kotlin-implemented Java SDK serves JAR bundles via `Server.create(args).serve(bundle)` carrying Dag sources under `META-INF/airflow/`. See [[wiki/07-go-sdk-and-java-sdk|Go SDK and Java SDK]].

### Q8. How does the TypeScript SDK author tasks and what do the top-level files configure?
> [!tip]- Answer
> The ESM-only `apache-airflow-ts-sdk` package offers full-Dag declaration via `new Dag(...)` plus `dag.task(...)` and stub-task implementation via `new TaskHandler(dagId, taskId, handler)`, with handlers as single named-argument functions whose return becomes the `return_value` XCom and `airflow-ts-pack` bundling entries into `bundle.min.mjs`.
> The repo top level holds identity and build context such as `.asf.yaml` merge protections, the `.dockerignore` allowlist, and `AGENTS.md`/`CLAUDE.md` contributor rules. See [[wiki/08-ts-sdk-and-top-level|TypeScript SDK and Top-Level Files]].

### Q9. What does the KubernetesExecutor lang-SDK test harness prove and how is it staged?
> [!tip]- Answer
> The harness proves multi-language DAGs run to success on Kubernetes by mixing Python, Go, and Java tasks in one `lang_sdk_combined` Dag routed per queue to `ExecutableCoordinator`/`JavaCoordinator`, each with its own worker pod template.
> Worker pods stage Go/Java artifacts with an init container running `stage_artifacts.py` from in-cluster localstack S3 buckets, with the Java image adding a JRE while Go uses the plain prod image as a static binary. See [[wiki/09-kubernetes-manifests|kubernetes-tests-and-manifests]].

### Q10. What are the reference Docker image flavors and the extend-versus-customize choice?
> [!tip]- Answer
> The reference images come in `regular` (common extras/providers) and `slim` (core only, about half size) flavors with `latest`, versioned, and `-pythonX.Y` tags, defaulting to `AIRFLOW_HOME=/opt/airflow` and an OpenShift-compatible entrypoint that waits on the DB and broker.
> Extending via `FROM apache/airflow:...` is fast and needs only basic knowledge, while customizing with a full Dockerfile build yields size-optimized or air-gapped images, and the two approaches can be combined. See [[wiki/10-docker-stack|Docker Context Files and Docker Stack Docs]].

### Q11. How are built Docker images verified and where are versioned docs published?
> [!tip]- Answer
> `docker-tests` verifies built images with pytest suites asserting entrypoint exit codes, exact provider coverage against the installed provider list, dependency-conflict checks, plus compose quick-start and example-Dockerfile builds.
> Versioned docs from split source locations publish via a docs workflow to live or staging S3 buckets behind CloudFront distributions, with site rebuilds in the `airflow-site` repo. See [[wiki/11-docker-tests-and-docs|docker-tests-and-docs]].

### Q12. What roles do `dev/` and `devel-common/` play in Airflow development?
> [!tip]- Answer
> `dev/` holds release manuals, the Docker-based Breeze development CLI with its testing, kubernetes, CI, and release-management command groups, plus perf DAGs, registry extraction helpers, and contributor scripts written as standalone `uv run` Python files.
> `devel-common/` holds the shared Sphinx docs-build machinery invoked through `breeze build-docs` and the `tests_common` pytest fixtures and DB utilities reused across test suites. See [[wiki/12-dev-tooling|Dev tooling (dev + devel-common)]].

### Q13. What automation lives in `scripts/` and how are `shared/` libraries consumed?
> [!tip]- Answer
> `scripts/` is the largest automation surface, spanning CI watchdogs that query GitHub and emit Slack payloads, the Python-only prek hook library, per-backend and per-integration docker-compose overlays, image build and in-container CI helpers, per-distribution coverage drivers, and systemd units.
> `shared/` holds vendored `airflow_shared` libraries consumed via in-repo symlinks rather than PyPI, declared through `shared_distributions` config, to avoid cross-distribution version hell. See [[wiki/13-scripts-and-shared|Scripts and Shared]].

### Q14. How do devcontainers and GitHub machinery gate contributions?
> [!tip]- Answer
> Three devcontainer variants (sqlite, mysql, postgres) target the same `airflow` service and workspace with backend-specific compose overlays for reproducible VS Code environments.
> GitHub gates contributions through `CODEOWNERS` reviewer mapping, four structured issue forms with blank issues disabled, a PR template with Gen-AI disclosure and newsfragments, composite setup actions, declarative auto-labeling and merge gates, and reusable Breeze-backed workflows. See [[wiki/14-devcontainer-and-github-ci|Devcontainer and GitHub CI]].

### Q15. How do the airflow-ctl and e2e test suites exercise Airflow end to end?
> [!tip]- Answer
> `airflow-ctl-tests` is a compose-backed integration suite shelling out to `airflowctl <command>` for every CLI group, asserting clean exits and scanning for server or argument errors, with XCom commands blocking on terminal Dag-run states.
> `airflow-e2e-tests` drives full deployments through the REST API via an `AirflowClient`, selecting modes like basic, remote logging, Kafka, XCom object storage, OpenLineage, and Go/Java/TypeScript SDK coordinators through compose overlays. See [[wiki/15-ctl-e2e-tests|airflow-ctl-tests-and-airflow-e2e-tests]].

### Q16. How are dependencies pinned and contributions merged in Airflow?
> [!tip]- Answer
> Reproducible dependency sets are pinned through constraints files used as dev-only overrides for CI image builds, regenerated from installed packages and removed before merging to `main`.
> Contributions need no prior issue or assignment, cap non-committer authors at 5 open PRs, require Draft-until-green with squash-and-merge and rebasing, and evolve dependencies and schemas through workspace rules, provider manifests, Alembic migrations, and CalVer Execution API versioning. See [[wiki/16-constraints-and-dependency-management|Constraints and Contributing Docs]].

### Q17. What do agent skills and magpie overrides standardize for contributors?
> [!tip]- Answer
> `.agents/skills/` holds contributor-facing agent skills for AIP playbooks, Java and new-language SDKs, imperative PR drafting without Conventional Commits prefixes, upstream/origin publication flows, UI translations, provider-docs preparation, and FAB upgrades.
> `.apache-magpie-overrides/` holds Airflow-specific config overriding framework skills for issue tracking, PR triage and quick-merge, the providers release train, reproducer execution, and Breeze-only runtime invocation, never patching the installed plugin. See [[wiki/17-agent-config|Agent Config (.agents and .apache-magpie-overrides)]].

### Q18. Should a contributor hand-edit files in `generated/` or commit files into `empty/`?
> [!tip]- Answer
> No: `generated/` is fully machine-written staging output that must not be hand-edited, since pre-commit hooks and Breeze regenerate artifacts like the PyPI README, dependency snapshots, and exception/import inventories from Airflow sources.
> Likewise `empty/` must stay an intentionally empty mount point for PROD image builds and `--mount-sources=remove` runs, so committing files there or editing generated output would be overwritten or break builds. See [[wiki/18-generated-placeholders|Empty and Generated Placeholders]].
