[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Docs
**In one sentence:** The `docs/` component is the Mintlify-based documentation site (`.mdx` pages, `docs.json` navigation, Vale linting, and a `pytest-markdown-docs` test harness) that publishes hand-authored v3 guides, concepts, API references, and integration docs to `docs.prefect.io`.
## Key points
- Publishes Mintlify `.mdx` docs to `docs.prefect.io` with site config in `docs/docs.json`, where every `.mdx` file uses YAML frontmatter and all pages must be registered under `navigation.tabs` (docs/AGENTS.md:7, docs/AGENTS.md:45, docs/AGENTS.md:63).
- Separates hand-authored content from generated content: `v3/examples/`, `v3/api-ref/python/`, `v3/api-ref/cli/`, per-endpoint `v3/api-ref/rest-api/` pages, and `integrations/<name>/api-ref/` are auto-generated and must not be edited, while `v3/api-ref/events/` and the `rest-api/.../index.mdx` overviews are hand-authored (docs/AGENTS.md:37, docs/AGENTS.md:103).
- Enforces authoring conventions including absolute extension-less links (`/v3/concepts/flows`), `.mdx` extensions, Mintlify components (`<Note>`, `<Tabs>`, `<Steps>`), body starting at `##`, `redirects` entries on moves, and Cloud-only markings via `<span class="badge cloud"></span>` or `<Note>` callouts (docs/AGENTS.md:67, docs/AGENTS.md:77, docs/AGENTS.md:103, docs/AGENTS.md:115).
- Tests runnable code examples in CI via `pytest-markdown-docs` with two skip mechanisms: per-block `{/* pmd-metadata: notest */}` and per-file entries in `SKIP_FILES` in `docs/conftest.py` (docs/AGENTS.md:107, docs/conftest.py:11).
- Configures the `pytest-markdown-docs` harness in `docs/conftest.py` with a `SKIP_FILES` map, collection-time skips for `api-ref/python/` and generated `integrations/*/api-ref/` pages, autouse mocks for `Runner.start` and `BaseWorker.submit`, markdown globals (`Mapped`, `Run`, `Union`, `mapped_column`, `sa`), and a `mock_post_200` fixture (docs/conftest.py:70, docs/conftest.py:95, docs/conftest.py:114, docs/conftest.py:125).
- Lints prose with Vale (`docs/.vale.ini`, `docs/styles/`): `StylesPath = styles`, `MinAlertLevel = warning`, `Packages = Google`, `BasedOnStyles = Vale, Google, CustomStyles`, plus a `CustomStyles/WordList.yml` enforcing terms such as "Prefect Cloud", "Prefect server", "infrastructure", "Kubernetes", and "open source" (docs/.vale.ini:1, docs/.vale.ini:3, docs/.vale.ini:9, docs/AGENTS.md:81).
- Organizes current content under `docs/v3/` (get-started, concepts, how-to-guides, advanced, examples, api-ref, release-notes), integration docs under `docs/integrations/`, contributor guides under `docs/contribute/`, reusable imports under `docs/snippets/`, and unlisted pages under `docs/resources/` with `hidden: true` (docs/AGENTS.md:11, docs/AGENTS.md:91).
- Provides local workflows `just docs` (dev server at `localhost:3000`), `just links` (broken-link check), `just lint` (Vale), and `just generate-examples` (regenerate `v3/examples/` from top-level `examples/` Python files) (docs/AGENTS.md:95, docs/contribute/docs-contribute.mdx:56).

---
## Site config and local tooling (`docs.json`, `justfile`, `osano.js`/`script.js`)
`docs/docs.json:1` declares the Mintlify schema and site identity:

```json
{
  "$schema": "https://mintlify.com/docs.json",
  "name": "Prefect",
  "favicon": "/logos/favicon.svg",
  "colors": { "dark": "#2D6DF6", "light": "#5F92FF", "primary": "#2D6DF6" }
}
```

`docs/docs.json:59` defines `navigation.tabs` with tabs `Getting Started`, `Concepts`, `How-to Guides`, `Advanced`, `Examples`, and `Integrations`; e.g. the Get-started group registers (docs/docs.json:64):

```json
{ "group": "Get started", "pages": ["v3/get-started/index", "v3/get-started/install", "v3/get-started/quickstart"] }
```

`docs/docs.json` also carries `navbar.primary` (GitHub link), `footer.socials` (bluesky, github, linkedin, slack, x, youtube), `integrations.ga4`/`gtm` tracking IDs, `logo` paths, `appearance`, `contextual.options: ["copy", "view"]`, and a `redirects` array plus `"404": { "redirect": true }` (docs/docs.json:13, docs/docs.json:28, docs/docs.json:39).

Local commands (docs/AGENTS.md:95, docs/contribute/docs-contribute.mdx:40):

| Command | Job |
|---|---|
| `just docs` | Start Mintlify dev server at `http://localhost:3000` |
| `just links` | Check for broken links |
| `just lint` | Run Vale linter |
| `just generate-examples` | Regenerate `v3/examples/*.mdx` from `examples/*.py` |
| `mintlify dev` (manual, from `docs/`) | Manual dev server after `nvm use node` + `npm i -g mintlify` |

`docs/justfile:1` holds the `just` recipes, `docs/osano.js:1` and `docs/script.js:1` are checked-in site scripts (the chunk truncates `docs/script.js`, so its body is not described here).

## Authoring contract (`AGENTS.md`, frontmatter, links, Cloud badges)
`docs/AGENTS.md:7` states the platform rule verbatim: Mintlify docs published to `docs.prefect.io`, all files use `.mdx`, site config lives in `docs/docs.json`. The directory map (docs/AGENTS.md:11) is:

```
docs/
  v3/                     # Primary docs for Prefect 3.x
    get-started/          # Installation, quickstart
    concepts/             # Core concepts (flows, tasks, states, deployments, etc.)
    how-to-guides/        # Practical guides organized by category
    advanced/             # Advanced topics
    examples/             # Auto-generated from examples/ Python files — do NOT edit directly
    api-ref/              # python/ + cli/ auto-generated; rest-api/ endpoints auto-generated, index.mdx hand-authored; events/ hand-authored
    release-notes/        # Version release notes
    img/                  # Images organized by section
  integrations/           # Integration-specific docs (prefect-aws, prefect-gcp, etc.)
  contribute/             # Contributor guides
  snippets/               # Reusable MDX snippets imported across pages
  resources/              # Unlisted pages (hidden: true) outside the v3/ versioning tree
```

Every `.mdx` file starts with lowercase-key YAML frontmatter (docs/AGENTS.md:45):

```yaml
---
title: Page Title
description: Brief description for SEO and navigation
sidebarTitle: Optional shorter sidebar label   # optional
icon: icon-name                                # optional, Mintlify icon
mode: wide                                     # optional; use "custom" for raw JSX/HTML layouts
hidden: true                                   # optional; unlisted page — no nav registration needed
keywords: ["keyword1", "keyword2"]             # optional, for search
---
```

Rules: `title` renders as H1 so body starts at `##` with no extra H1 (docs/AGENTS.md:59); links use absolute docs-root paths without `.mdx`, e.g. `[flows documentation](/v3/concepts/flows)` (docs/AGENTS.md:67); renames add a `redirects` entry in `docs/docs.json` and never remove old redirects without cause (docs/AGENTS.md:77); new current content goes in `docs/v3/`, except `hidden: true` pages which may live in `docs/resources/` (docs/AGENTS.md:91).

Cloud-only features (SSO, audit logs, incidents, SLAs, `send-email-notification`, originating in `nebula`) are documented by staff/agents under `v3/how-to-guides/cloud/` and marked with either a standalone badge line `<span class="badge cloud"></span>` (empty span, blank line before prose) or an inline `<Note>This action is only available in Prefect Cloud.</Note>` (docs/AGENTS.md:113).

## Docs test harness (`conftest.py`)
`docs/conftest.py:11` defines `SKIP_FILES`, mapping page paths to skip reasons such as `"Needs database fixtures"`, `"Needs blocks setup"`, `"Needs block cleanup handling"`, `"Pydantic failures"`, `"Makes live network calls which should be mocked"`, `"Needs Debugging"`, `"Needs Debugging in CI"`, and `"Needs a release of prefect-docker"`; it also marks `docs/AGENTS.md` as `"Not a documentation page; contains raw code examples for agent guidance"` (docs/conftest.py:59). Generated example pages are all skipped (docs/conftest.py:62):

```python
examples = {
    example: "Skipping examples that live in separate repository"
    for example in glob.glob("docs/v3/examples/*.mdx")
}
SKIP_FILES.update(examples)
project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
```

`docs/conftest.py:70` implements `pytest_collection_modifyitems`, which skips anything under `api-ref/python/`, anything matching `/integrations/` + `/api-ref/`, and any `SKIP_FILES` full-path match. Autouse fixtures mock `prefect.cli.flow.Runner.start` and both `prefect.workers.base.BaseWorker.submit` and `prefect_kubernetes.worker.KubernetesWorker.submit` (docs/conftest.py:95, docs/conftest.py:101). Markdown globals expose ORM/import helpers (docs/conftest.py:114):

```python
def pytest_markdown_docs_globals():
    return {
        "Mapped": Mapped,
        "Run": Run,
        "Union": Union,
        "mapped_column": mapped_column,
        "sa": sa,
    }
```

`docs/conftest.py:125` provides `mock_post_200`, which monkeypatches `requests.post` to return a mock with `status_code = 200` and `.json() == []`.

Code-test skip markers used in pages (docs/AGENTS.md:107): per-block `{/* pmd-metadata: notest */}` above a fence; per-file path entry in `SKIP_FILES` when a page needs live infrastructure (database, dbt project/profiles, API credentials — integration pages almost always qualify).

## Lint and style (`vale.ini`, `mintignore`, `styles/`, `assets/code.css`)
`docs/.vale.ini:1` sets `StylesPath = styles`, `docs/.vale.ini:3` sets `MinAlertLevel = warning`, `docs/.vale.ini:5` sets `Packages = Google`, `docs/.vale.ini:9` sets `BasedOnStyles = Vale, Google, CustomStyles`, with noisy Google rules disabled (`Google.Will = NO`, `Google.Quotes = NO`, `Google.OptionalPlurals = NO`, `Google.Exclamation = NO`, `Google.Headings = NO`, `Google.We = NO`) and `[formats] mdx = md` (docs/.vale.ini:11, docs/.vale.ini:20). `docs/.mintignore:1` excludes `AGENTS.md` and `styles/` from the Mintlify build:

```
AGENTS.md
styles/
```

`docs/styles/CustomStyles/WordList.yml:1` enforces preferred terms ("Prefect Cloud" not "Prefect cloud"; "Prefect server" not "Prefect Server"; "infrastructure" not "infra"; "Kubernetes" not "k8s"; "open source" not "open-source") (docs/AGENTS.md:81). `docs/styles/` holds 32 files: `CustomStyles/FirstPerson.yml`, `CustomStyles/WordList.yml`, `Google/*.yml` (AMPM, Acronyms, Colons, Contractions, DateFormat, Ellipses, EmDash, Exclamation, Gender, GenderBias, HeadingPunctuation, Headings, Latin, LyHyphens, OptionalPlurals, Ordinal, OxfordComma, Parens, Passive, Periods, Quotes, Ranges, Semicolons, Slang, Spacing, Spelling, Units, We, Will) plus `Google/meta.json` (docs/styles/CustomStyles/WordList.yml:1, docs/styles/Google/Passive.yml:1). `docs/assets/code.css:3` themes code tokens (`.namespace { opacity: 0.7; }`, `.token.keyword { color: #ff7b72; }`, `.token.function { color: #d2a8ff; }`, JSON light/dark punctuation/property/string/number rules) and `docs/styles.css:1` holds site CSS.

## Contributor guides (`contribute/`)
`docs/contribute/index.mdx:1` is the wide-mode Contribute hub (`mode: "wide"`), linking Slack (~30,000 engineers), GitHub star, docs/code/integration contributions, issue-first workflow, and the code of conduct (docs/contribute/index.mdx:1). `docs/contribute/code-of-conduct.mdx:7` states the pledge, standards (welcoming language vs. harassment/trolling/doxxing), maintainer removal/ban authority, scope (all project spaces plus public representation), enforcement contact `chris@prefect.io`, and Contributor Covenant 1.4 attribution (docs/contribute/code-of-conduct.mdx:7, docs/contribute/code-of-conduct.mdx:59).

`docs/contribute/contribute-integrations.mdx:13` hosts integrations under `src/integrations` with a `<Steps>` flow: fork, `git clone https://github.com/your-username/prefect.git`, `git checkout -b my-new-branch`, per-integration `uv venv --python 3.12` + `uv sync`, changes, `pytest tests`, commit/push, GitHub PR (docs/contribute/contribute-integrations.mdx:13, docs/contribute/contribute-integrations.mdx:34).

`docs/contribute/dev-contribute.mdx:9` defines design principles (user-centered, correct/reliable, minimal/focused, consistent with architecture, well-tested/documented), issue-first/code-second scoping, responsible AI-tool use (reproduce, minimal example, focused PR, local checks, behavior tests), reviewer expectations, fork import (`import fork from '/snippets/fork.mdx'` + `<fork />`), `uv sync` vs `pip install --group dev -e .`, `uv run prefect --version`, `pre-commit install` / `run --all-files` / pre-push hooks, `pytest tests` / `pytest tests/test_flows.py` / `-k cache_policy`, PR checklist, dev UI (`prefect dev ui`, `prefect dev build-ui --include-v2` with `nvm use`), dev server (`prefect dev start`, `prefect dev api`), and DB migrations: edit `src/prefect/server/database/orm_models.py` (e.g. `new_column: Mapped[Union[str, None]] = mapped_column(sa.String, nullable=True)` on `FlowRun`), then `prefect server database revision --autogenerate -m "<migration name>"` (names like `add_flow_run_new_column`), inspect output, `prefect server database upgrade -y`, update `MIGRATION-NOTES.md`, with connection URL via `PREFECT_SERVER_DATABASE_CONNECTION_URL` (docs/contribute/dev-contribute.mdx:9, docs/contribute/dev-contribute.mdx:72, docs/contribute/dev-contribute.mdx:124, docs/contribute/dev-contribute.mdx:184, docs/contribute/dev-contribute.mdx:196).

`docs/contribute/styles-practices.mdx:5` mandates the Google Python Style Guide plus Prefect rules: empty `__init__` unless exposing an interface, relative imports in `__init__` (`from .flows import flow`, `from . import flows`), `import prefect.server.schemas as schemas` over `from prefect.server import schemas`, no relative imports outside `__init__`, deferred function-level imports and `TYPE_CHECKING` quoted annotations for cycles, lazy imports for slow modules, CLI output shape (description + bulleted inputs + next steps + copy-pasteable indented commands, `!r` quoting, `<PLACEHOLDERS>`, `textwrap.dedent`), and API versioning via the `API_VERSION` constant in `prefect.server.api.server` sent as `X-PREFECT-API-VERSION=3.2.1` (major/minor/patch; additive = patch bump, otherwise minor) with user-facing policy at `/v3/release-notes/versioning` (docs/contribute/styles-practices.mdx:5, docs/contribute/styles-practices.mdx:58, docs/contribute/styles-practices.mdx:130).

`docs/contribute/develop-a-new-worker-type.mdx:11` documents `BaseJobConfiguration` (`name`, `env`, `labels`, `command`, plus Pydantic fields like `memory: int = Field(default=1024)` / `cpu: int = Field(default=500)`), `prepare_for_flow_run(self, flow_run, deployment = None, flow = None, work_pool = None, worker_name = None)`, base-job-template `job_configuration` vs `variables` (OpenAPI schema) generation, custom `json_schema_extra=dict(template="{{ memory_request }}Mi")` templates, three interpolation rules (sole placeholder replaced/removed if unset; embedded placeholder interpolated), pass-through vs infrastructure-as-code templating strategies (Docker vs Kubernetes worker), block credentials (e.g. `aws_credentials: AwsCredentials`), and `BaseVariables` defaults (the chunk truncates this file, so template-variable details past the `labels` row are not described here) (docs/contribute/develop-a-new-worker-type.mdx:22, docs/contribute/develop-a-new-worker-type.mdx:60, docs/contribute/develop-a-new-worker-type.mdx:116).

`docs/contribute/docs-contribute.mdx:9` documents the docs workflow itself: Mintlify build, `main` branch to `docs.prefect.io` vs `2.x` branch to `docs-2.prefect.io`, fork snippet, `just docs`, manual `mintlify dev`, `.mdx` Info callouts, example authoring (standalone `examples/*.py` with `# ---` YAML frontmatter `title/description/icon/dependencies/cmd/keywords/draft`, explanatory comments as page body, runnable code, `just generate-examples`), and external-management snippets (`import { TF } from "/snippets/resource-management/terraform.mdx"`, `<TF name="deployments" href={deployments.tf} />`) (docs/contribute/docs-contribute.mdx:9, docs/contribute/docs-contribute.mdx:58, docs/contribute/docs-contribute.mdx:108).

## v3 user docs tree (783 files)
The chunk contains 783 `docs/v3/` files. Major subtrees by section header counts:

| Subtree | Contents |
|---|---|
| `v3/get-started/` | `index`, `install`, `quickstart`, `github-quickstart`, `whats-new-prefect-3` |
| `v3/concepts/` (25 files) | `flows`, `tasks`, `assets`, `caching`, `states`, `runtime-context`, `artifacts`, `task-runners`, `global-concurrency-limits`, `tag-based-concurrency-limits`, `deployments`, `schedules`, `work-pools`, `workers`, `variables`, `blocks`, `settings-and-profiles`, `server`, `telemetry`, `events`, `automations`, `event-triggers`, `rate-limits`, `slas`, `webhooks`, `index` |
| `v3/how-to-guides/` | `workflows/` (write-and-run, assets, retries, pass-inputs, logging, runtime-info, concurrency, caching, background-tasks, hooks, artifacts, testing, GCLs), `deployments/` (create/run/schedules/python/yaml/storage/versioning/job-variables), `configuration/` (secrets, variables, settings), `automations/`, `deployment_infra/` (work-pools, local-processes, managed, managed-aws-federated-identity, serverless, docker, serve-flows-docker, kubernetes, modal, coiled), `cloud/` (connect, manage-users/*, workspaces, webhooks, troubleshoot, scope-of-support), `self-hosted/` (server-cli, server-docker, server-windows, docker-compose), `ai/` (mcp-server, log-summaries), `migrate/` (airflow, upgrade-to-3, agents-to-workers, transfer-resources) |
| `v3/advanced/` (27 files) | `api-client`, `assets`, `background-tasks`, `caching`, `cancel-workflows`, `configure-network-access`, `custom-blocks`, `customize-base-job-templates`, `daemonize-processes`, `database-maintenance`, `debouncing-events`, `deploy-ci-cd`, `detect-zombie-flows`, `developing-a-custom-worker`, `form-building`, `generate-custom-sdk`, `infrastructure-as-code`, `interactive`, `logging-customization`, `plugins`, `results`, `security-settings`, `self-hosted`, `server-helm`, `submit-flows-directly-to-dynamic-infrastructure`, `transactions`, `use-custom-event-grammar`, `worker-healthchecks`, `index` |
| `v3/api-ref/` | `cli/*.mdx` (artifact, automation(s), block(s), concurrency-limit(s), config, dashboard, deployment(s), dev, event(s), experimental, flow(-run(s)), gcl, init, plugins, profile(s), sdk, server, shell, task(-run(s)), transfer, variable, version, work-pool(s), work-queue(s), worker), `events/*.mdx` (hand-authored catalog: artifact-asset, automation, cloud, concurrency, deployment, flow-run, infrastructure, task-run, work-pool-queue, worker-runner, index), `rest-api/server/*` (one 3-line stub per endpoint, e.g. `work-queues/read-work-queue.mdx`), `rest-api/index.mdx` overview, `settings-ref.mdx` (3464 lines), `python/` auto-generated SDK reference |
| `v3/examples/` (10 files) | `index`, `hello-world`, `run-api-sourced-etl`, `run-dbt-with-prefect`, `atproto-dashboard-with-prefect-assets`, `simple-web-scraper`, `ai-data-analyst-with-pydantic-ai`, `ai-database-cleanup-with-approval`, `per-worker-task-concurrency`, `resume-flow-run-on-pr-merge` (generated; do not edit) |
| `v3/release-notes/` | `oss/version-3-0` through `version-3-8`, `integrations/prefect-*`, `cloud/index`, `versioning` |
| `v3/resources/` | `recipes.mdx` |

Example frontmatter + imports follow the same `.mdx` contract (e.g. `docs/v3/api-ref/cli/*.mdx:1`, `docs/v3/concepts/flows.mdx:1`). The chunk truncates several large `v3/advanced/*.mdx` files (`api-client`, `background-tasks`, `database-maintenance`, `deploy-ci-cd`, `developing-a-custom-worker`, `form-building`, `interactive`, `logging-customization`, `plugins`, `results`, `self-hosted`, `submit-flows-directly-to-dynamic-infrastructure`), so only their titles/structure are covered here, not their full bodies.

## Integration docs (161 files)
`docs/integrations/integrations.mdx:1` and `docs/integrations/index.md:1` render a `<CardGroup cols={4} className="text-center">` grid of `<Card>` entries linking `/integrations/prefect-<name>` (or external docs for Coiled/Fivetran/Slurm) with `Maintained by Prefect` except Coiled, Fivetran, and EBI Metagenomics (Slurm) (docs/integrations/integrations.mdx:9, docs/integrations/index.md:1). Each maintained integration has an `index.mdx` guide plus `api-ref/prefect_<name>-*.mdx` generated reference (regenerated via `mdxify` on each release; do not edit) (docs/AGENTS.md:41).

Representative generated signatures preserved verbatim:

```python
abatch_submit(job_name: str, job_queue: str, job_definition: str, aws_credentials: AwsCredentials, **batch_kwargs: Optional[Dict[str, Any]]) -> str
```

```python
download_bundle_from_s3(bucket: str, key: str, output_dir: str | None = None, aws_credentials_block_name: Optional[str] = None) -> DownloadResult
```

```python
upload_bundle_to_s3(local_filepath: str, bucket: str, key: str, aws_credentials_block_name: Optional[str] = None) -> UploadResult
```

```python
aclient_waiter(client: str, waiter_name: str, aws_credentials: AwsCredentials, waiter_definition: Optional[Dict[str, Any]] = None, **waiter_kwargs: Optional[Dict[str, Any]])
```

Covered integrations include `prefect-aws` (assume_role_parameters `AssumeRoleParameters.get_params_override() -> Dict[str, Any]`; batch; bundles execute/upload; client_parameters `AwsClientParameters` with `api_version/use_ssl/verify/verify_cert_path/endpoint_url/config` + `deprecated_verify_cert_path/instantiate_config/verify_cert_path_and_verify/get_params_override`; client_waiter; credentials `ClientType`/`AwsCredentials.get_boto3_session() -> boto3.Session`/`get_client(client_type)`; decorators; deployments-steps; glue_job; lambda_function; plugins; s3; secrets_manager; settings; templates; utilities; workers/ecs_worker; ecs-worker guides + IAM JSON policies), `prefect-azure` (aci_worker, blob_storage, bundles, container_instance, cosmos_db, credentials, decorators, deployments-steps, ml_datastore, plugins, repository, settings, workers), `prefect-bitbucket`, `prefect-dask`, `prefect-databricks`, `prefect-dbt` (cli-commands/configs/credentials, cloud-clients/credentials/jobs/runs, core-runner/settings, plus `dbt-cloud/legacy/orchestrator/runner/install` guides), `prefect-docker`, `prefect-email`, `prefect-gcp` (bigquery, cloud_storage, credentials, deployments-steps, secret_manager, workers/cloud_run/vertex, gcp-worker-guide), plus `prefect-github/gitlab/kubernetes/ray/shell/slack/snowflake/sqlalchemy` and siblings (docs/integrations/prefect-aws/api-ref/prefect_aws-assume_role_parameters.mdx:14, docs/integrations/prefect-aws/api-ref/prefect_aws-batch.mdx:9, docs/integrations/prefect-aws/api-ref/prefect_aws-bundles-execute.mdx:9, docs/integrations/prefect-aws/api-ref/prefect_aws-bundles-upload.mdx:18, docs/integrations/prefect-aws/api-ref/prefect_aws-client_parameters.mdx:8, docs/integrations/prefect-aws/api-ref/prefect_aws-client_waiter.mdx:9, docs/integrations/prefect-aws/api-ref/prefect_aws-credentials.mdx:13). The chunk truncates many large api-ref/guide files (`prefect_aws-s3`, `prefect_aws-secrets_manager`, `ecs-worker/manual-deployment`, `prefect-aws/index`, `aci_worker`, `prefect_azure-blob_storage`, `prefect-dask/index`, `prefect_databricks-jobs`, `prefect_dbt-cli-commands`, `prefect_dbt-cloud-jobs`, `prefect_dbt-cloud-runs`, `orchestrator`, `runner`, `prefect_gcp-bigquery`, `prefect_gcp-cloud_storage`, `gcp-worker-guide`, `prefect_github-*`, `prefect-ray/index`, `prefect_snowflake-database`, `prefect_sqlalchemy-database`), so those bodies are only partially evidenced here.

## Snippets, resources, examples scaffolding, and images
`docs/snippets/` holds 10 reusable imports checked before duplicating content (docs/AGENTS.md:111): `arcade.mdx`, `final-flow-state.mdx`, `fork.mdx` (used as `import fork from '/snippets/fork.mdx'` + `<fork />`), `installation.mdx`, and `resource-management/{api,cli,combined,helm,terraform,vars}.mdx` where `vars.mdx` supplies `{ TF }`/`deployments` link vars consumed as `<TF name="deployments" href={deployments.tf} />` (docs/snippets/fork.mdx:1, docs/snippets/resource-management/vars.mdx:1, docs/snippets/resource-management/terraform.mdx:1, docs/contribute/docs-contribute.mdx:108). `docs/resources/infrastructure-debugging.mdx:1` is an unlisted (`hidden: true`-eligible) page outside the `v3/` tree. `docs/myproject/{flows,tasks,db,utils,cool}.py:1` are minimal fixture sources referenced by docs code samples. Legacy/section images live under `docs/images/` and `docs/logos/`, with section art under `docs/v3/img/` (docs/AGENTS.md:11).

**Covers:** `docs/.mintignore`, `docs/.vale.ini`, `docs/AGENTS.md`, `docs/assets/code.css`, `docs/conftest.py`, `docs/contribute/`, `docs/docs.json`, `docs/justfile`, `docs/myproject/`, `docs/osano.js`, `docs/resources/`, `docs/script.js`, `docs/snippets/`, `docs/styles/`, `docs/styles.css`, `docs/v3/`, `docs/integrations/`, `docs/integrations/index.md`
