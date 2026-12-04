> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Docs
**In one sentence:** The `docs/` component is the user-facing documentation set covering self-hosted setup, deployment options, localized product overviews, contribution rules, and cross-environment app migration.
## Key points
- `docs/` contains 46 source files: one root `ADVANCED_SETUP.md`, one `cross-env-app-migration/README.md`, plus localized `ADVANCED_SETUP.md` / `README.md` / `CONTRIBUTING.md` copies per locale (`chunks/13-docs.md:5`).
- Custom configuration is done by editing `docker/.env`, where startup defaults live in `docker/.env.example` and optional/service-specific variables live under `docker/envs/`, with `.env` values taking precedence and `docker compose up -d` re-run from `docker/` (`docs/ADVANCED_SETUP.md:5`).
- Metrics monitoring is documented as importing a Grafana dashboard backed by Dify's PostgreSQL database, at app/tenant/message granularity (`docs/ADVANCED_SETUP.md:7-11`).
- Kubernetes deployment is documented via community Helm Charts and YAML files, plus one-click paths with Terraform (Azure, Google Cloud), AWS CDK (EKS/ECS), Alibaba Cloud Computing Nest/Data Management, AKS pipeline, and Sealos (`docs/ADVANCED_SETUP.md:13-22`, `docs/ADVANCED_SETUP.md:24-30`).
- Localized READMEs repeat the same quick-start contract: CPU >= 2 Core and RAM >= 4 GiB, then `cd docker`, `cp .env.example .env`, `docker compose up -d`, then open `http://localhost/install` (`docs/tlh/README.md:113-128`).
- Contribution guides define the PR process (fork, open an issue first, new branch, add/update tests for observable behavior, pass existing tests, link with `fixes #<issue_number>`) and point frontend setup at `web/README.md` and backend setup at `api/README.md` (`docs/es-ES/CONTRIBUTING.md:68-84`).
- Cross-environment migration's recommended path is wizard export in the source environment plus package import in the target, moving workflow/advanced-chat apps and custom API/workflow/MCP tool providers; scripted export is reserved for repeatable automation (`docs/cross-env-app-migration/README.md:5-10`, `docs/cross-env-app-migration/README.md:14-20`).
- Migration secret handling defaults to `include_secrets: false`, under which MCP providers are dependency metadata only, API credentials are omitted, and DSL secrets are omitted/masked; built-in and plugin tools are never serialized, only recorded as dependencies (`docs/cross-env-app-migration/README.md:219`, `docs/cross-env-app-migration/README.md:231-234`).
---
## Advanced setup
Root file `docs/ADVANCED_SETUP.md` (59 lines in chunk) plus translated copies per locale (`docs/ar-SA/`, `docs/bn-BD/`, `docs/de-DE/`, `docs/es-ES/`, `docs/fr-FR/`, `docs/hi-IN/`, `docs/it-IT/`, `docs/ja-JP/`, `docs/ko-KR/`, `docs/pt-BR/`, `docs/sl-SI/`, `docs/tlh/`, `docs/tr-TR/`, `docs/vi-VN/`, `docs/zh-CN/`, `docs/zh-TW/`) (`chunks/13-docs.md:6-70`).

Verbatim custom-configuration rule (`docs/ADVANCED_SETUP.md:5`):

```
If you need to customize the configuration, edit `docker/.env`. The essential startup defaults live in [`docker/.env.example`](../docker/.env.example), and optional advanced variables are split under `docker/envs/` by theme. After making any changes, re-run `docker compose up -d` from the `docker` directory.
```

Verbatim monitoring rule (`docs/ADVANCED_SETUP.md:9`):

```
Import the dashboard to Grafana, using Dify's PostgreSQL database as data source, to monitor metrics in granularity of apps, tenants, messages, and more.
```

Deployment targets listed (`docs/ADVANCED_SETUP.md:13-30`):

| Target | Documented option |
|---|---|
| Kubernetes HA | Community Helm Charts and YAML files (`docs/ADVANCED_SETUP.md:13-22`) |
| Cloud (Terraform) | Azure Global (`@nikawang`), Google Cloud (`@sotazum`) (`docs/ADVANCED_SETUP.md:24-30`) |
| AWS | CDK EKS-based (`@KevinZhao`) and ECS-based (`@tmokmss`) (`docs/ADVANCED_SETUP.md:41-42` in English original ordering) |
| Alibaba Cloud | Computing Nest one-click; Data Management one-click |
| AKS | Azure DevOps Pipeline Helm Chart by `@LeoZhang` |
| Sealos | Sealos App Store one-click |

## Localized READMEs and quick start
Each locale ships a translated `README.md` repeating the same structure: product links (Dify Cloud, self-hosting, documentation, pricing), seven core features (Workflow, model support, Prompt IDE, RAG Pipeline, agent capabilities, LLMOps, Backend-as-a-Service), usage modes (Cloud / self-hosted Community Edition / Enterprise), quick start, contributing, community channels, security disclosure, and license (`docs/tlh/README.md:88-111`, `docs/tlh/README.md:136-169`).

Verbatim quick-start block (`docs/tlh/README.md:122-128`):

```bash
cd docker
cp .env.example .env
docker compose up -d
```

```
After running, you can access the Dify dashboard in your browser at [http://localhost/install](http://localhost/install) and start the initialization process.
```

Requirements table (`docs/tlh/README.md:113-116`):

| Requirement | Minimum |
|---|---|
| CPU | >= 2 Core |
| RAM | >= 4GB |

Locale variants carry the same content in translation; e.g. `docs/ar-SA/README.md`, `docs/bn-BD/README.md`, `docs/de-DE/README.md`, `docs/zh-CN/README.md`, `docs/zh-TW/README.md` (`chunks/13-docs.md:132-295`, `chunks/13-docs.md:4630-4791`). Newer English-derived locales (`docs/tlh/README.md`, `docs/id-ID/README.md`, `docs/zh-CN/README.md`) additionally name observability integrations Opik, Langfuse, and Arize Phoenix (`docs/tlh/README.md:88`).

## Contributing guides
Per-locale `CONTRIBUTING.md` files (e.g. `docs/de-DE/`, `docs/es-ES/`, `docs/fr-FR/`, `docs/hi-IN/`, `docs/ja-JP/`, `docs/ko-KR/`, `docs/pt-BR/`, `docs/tr-TR/`, `docs/vi-VN/`, `docs/zh-CN/`, `docs/zh-TW/`) define identical contribution rules in translation (`chunks/13-docs.md:859-948`, `chunks/13-docs.md:1188-1279`). No `CONTRIBUTING.md` is present in the chunk for `ar-SA`, `bn-BD`, `id-ID`, `it-IT`, `sl-SI`, or `tlh`.

Verbatim PR process (`docs/es-ES/CONTRIBUTING.md:68-74`):

```
1. Haz un fork del repositorio
1. Antes de redactar un PR, por favor crea un issue para discutir los cambios que quieres hacer
1. Crea una nueva rama para tus cambios
1. Añade o actualiza pruebas cuando el cambio afecte al comportamiento observable o implique un riesgo significativo de regresión.
1. Asegúrate de que tu código pasa las pruebas existentes
1. Por favor vincula el issue en la descripción del PR, `fixes #<número_del_issue>`
1. ¡Fusiona tu código!
```

Project setup pointers (`docs/es-ES/CONTRIBUTING.md:80-84`): frontend via `web/README.md`, backend via `api/README.md`. Bug reports must include title, detailed description with error messages, reproduction steps, expected behavior, backend logs from docker-compose, and screenshots/video where applicable (`docs/es-ES/CONTRIBUTING.md:20-25` paraphrase of the `> [!IMPORTANT]` block).

## Cross-environment app migration
`docs/cross-env-app-migration/README.md` explains moving workflow apps, chatflow apps, and custom tool dependencies between Dify environments, recommending wizard export + import and reserving scripted export for automation (`docs/cross-env-app-migration/README.md:3-10`).

Package contents (`docs/cross-env-app-migration/README.md:14-20`):

- Workflow apps and advanced-chat apps.
- Custom API tool providers.
- Workflow tool providers.
- MCP tool providers when secrets are explicitly included.
- Dependency metadata for MCP tools, built-in tools, and plugin tools that must already exist or be configured in the target environment.

Only single source workspace exports are supported; workspace names need not match (`docs/cross-env-app-migration/README.md:22` per chunk ordering).

Wizard command (`docs/cross-env-app-migration/README.md:29-31`):

```bash
cd api
source .venv/bin/activate
uv run flask app-migration-wizard
```

The wizard interactively asks for `Source tenant`, `App selection` (`workflow`/`advanced-chat`, `all`/numbers), referenced-tool auto-export, manual additional tools, `Include secrets in output JSON?` (default `no`), API-token creation, `Import ID strategy` (`preserve-id`/`generate-new-id`), `Import conflict strategy` (`fail`/`skip`/`update`), `Output path` (`migration-data-YYYYMMDD-HHMMSS.json`), and final write confirmation (`docs/cross-env-app-migration/README.md:56-68` per chunk ordering).

Import command and flags (`docs/cross-env-app-migration/README.md:73-91`):

```bash
uv run flask import-app-migration --input migration-package.json --target-tenant "target Workspace"
```

| Flag | Meaning |
|---|---|
| `--input` | Required path to the migration package JSON (`docs/cross-env-app-migration/README.md:80`) |
| `--target-tenant` | Workspace name or UUID; overrides package metadata (`docs/cross-env-app-migration/README.md:81`) |
| `--operator-email` | Target-tenant account used as import operator; defaults to earliest owner (`docs/cross-env-app-migration/README.md:82`) |
| `--id-strategy` | `preserve-id` (recommended default) or `generate-new-id` (`docs/cross-env-app-migration/README.md:83-85`) |
| `--conflict-strategy` | `fail` (no rollback), `skip`, or `update` (`docs/cross-env-app-migration/README.md:86-89`) |
| `--create-app-api-token-on-import` / `--no-create-app-api-token-on-import` | Override package token-creation default (`docs/cross-env-app-migration/README.md:90-91`) |

Scripted-export flow (`docs/cross-env-app-migration/README.md:97-102`): generate a template with `uv run flask app-migration-template --output export-config.json`, edit it, run `uv run flask export-app-migration --input export-config.json --output migration-package.json`, then import. Template flags are `--output` (stdout when omitted) and `--overwrite`; export flags are required `--input`/`--output` plus optional `--overwrite` (`docs/cross-env-app-migration/README.md:132-145` per chunk ordering).

Export config shape (`docs/cross-env-app-migration/README.md:164-187`):

```json
{
  "source_tenant": {
    "mode": "single",
    "id": "",
    "name": "admin's Workspace"
  },
  "apps": {
    "modes": ["workflow", "advanced-chat"],
    "ids": [],
    "all": true
  },
  "include_referenced_tools": true,
  "additional_tools": {
    "api_tools": [],
    "workflow_tools": [],
    "mcp_tools": []
  },
  "include_secrets": false,
  "import_options": {
    "create_app_api_token_on_import": false,
    "id_strategy": "preserve-id",
    "conflict_strategy": "fail"
  }
}
```

Field rules (`docs/cross-env-app-migration/README.md:192-205`): `source_tenant.mode` must be `single`; `source_tenant.name` is required and must match `source_tenant.id` when set; `apps.modes` supports `workflow` and `advanced-chat`; `apps.all: true` exports all supported apps; `include_referenced_tools: true` is recommended; `include_secrets` defaults to `false`; `import_options` defaults are `create_app_api_token_on_import: false`, `id_strategy: preserve-id`, `conflict_strategy: fail`.

Referenced-tool discovery scans selected workflow/chatflow graphs and agent tool configs and de-duplicates custom API, workflow, and MCP references; built-in/plugin tools and (without secrets) MCP providers stay dependency-only (`docs/cross-env-app-migration/README.md:209-215`).

Truncated content in this chunk (not guessed): `docs/cross-env-app-migration/README.md` is cut after fence line 253 (`... (truncated, 2131 more characters)` at `chunks/13-docs.md:794`); `docs/de-DE/README.md` tail is cut (`... (truncated, 340 more characters)` at `chunks/13-docs.md:1123`); `docs/fr-FR/README.md` tail is cut (`... (truncated, 154 more characters)` at `chunks/13-docs.md:1782`); `docs/id-ID/README.md` tail is cut (`... (truncated, 917 more characters)` at `chunks/13-docs.md:2297`, fence holds 168 of 182 declared lines).

**Covers:** `docs/ADVANCED_SETUP.md`, `docs/cross-env-app-migration/README.md`, localized `docs/<locale>/ADVANCED_SETUP.md`, `docs/<locale>/README.md`, `docs/<locale>/CONTRIBUTING.md` for locales `ar-SA`, `bn-BD`, `de-DE`, `es-ES`, `fr-FR`, `hi-IN`, `id-ID` (README only in chunk), `it-IT`, `ja-JP`, `ko-KR`, `pt-BR`, `sl-SI`, `tlh`, `tr-TR`, `vi-VN`, `zh-CN`, `zh-TW`
