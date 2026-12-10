> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# dev
**In one sentence:** The `dev/` component is a set of local-development shell scripts that bootstrap env files and dependencies, start the API/web/middleware/Celery processes, and run lint, format, and type checks.
## Key points
- Provides a one-command environment bootstrap that copies three `.env.example` files into place and installs API plus web dependencies (`dev/setup:13-22`, `dev/setup:24-28`).
- Defines a fixed lint/format/type pipeline that runs `lint-imports`, `ruff check --fix`, `ruff format`, `dotenv-linter`, then `pyrefly-check-local` in order (`dev/reformat:10-22`).
- Runs Pyrefly type checking in three scopes — repo root plus `tests/unit_tests/pyrefly.toml` and `tests/test_containers_integration_tests/pyrefly.toml` configs — when no explicit target paths are given (`dev/pyrefly-check-local:18-20`, `dev/pyrefly-check-local:85-113`).
- Starts the Flask API locally by running `flask db upgrade` followed by `python -m app` under `dotenv` without overriding existing env vars (`dev/start-api:8-12`).
- Starts background task processing via dedicated Celery beat and worker launchers with explicit log-level, scheduler, queue, concurrency, and pool controls (`dev/start-beat:51-55`, `dev/start-worker:409-411`).
- Encodes edition-aware Celery queue defaults, selecting a CLOUD queue set versus a self-hosted COMMUNITY queue set from `DEPLOYMENT_EDITION` when `--queues` is omitted (`dev/start-worker:388-398`).
- Manages `uv` dependency locking with separate sync (`uv lock --project api`) and upgrade-plus-check (`uv lock --project api --upgrade`, `--check`) helpers (`dev/sync-uv:11-14`, `dev/update-uv:21-23`).
---
## Type checking
Pyrefly entrypoint `dev/pyrefly-check-local` normalizes CLI targets and builds a shared argument base (`dev/pyrefly-check-local:22-38`):

```bash
target_paths=()
for target_path in "$@"; do
  if [[ "$target_path" == api/* ]]; then
    target_paths+=("${target_path#api/}")
  else
    target_paths+=("$target_path")
  fi
done
```

```bash
pyrefly_args=(
  "--summary=none"
  "--use-ignore-files=false"
  "--disable-project-excludes-heuristics=true"
  "--project-excludes=.venv"
  "--project-excludes=migrations/"
  "--project-excludes=tests/"
)
```

| Flag / variable | Meaning (`dev/pyrefly-check-local:31-49`) |
|---|---|
| `--summary=none` | Suppress summary output |
| `--use-ignore-files=false` | Do not honor ignore files |
| `--disable-project-excludes-heuristics=true` | Disable automatic exclude heuristics |
| `--project-excludes=.venv`, `migrations/`, `tests/` | Always excluded paths |
| `api/pyrefly-local-excludes.txt` | Optional extra `--project-excludes=` entries, skipping blank lines and `#` comments |
| `PYREFLY_OUTPUT_FORMAT=github` | Adds `--output-format=github` and bypasses the diagnostics filter |

Execution goes through `run_pyrefly()` (`dev/pyrefly-check-local:51-71`): in `github` mode it passes the exit status through directly; otherwise it captures output to a temp file and pipes it to `libs/pyrefly_diagnostics.py --status "$pyrefly_status"`. The main check runs `uv run --directory api --dev pyrefly check` plus any stripped `target_paths` (`dev/pyrefly-check-local:75-83`). Only when no targets are given, it additionally checks the unit-tests config (`tests/unit_tests/pyrefly.toml`) and the containers config (`tests/test_containers_integration_tests/pyrefly.toml`) via `--config=` (`dev/pyrefly-check-local:85-113`).

The `ty` checker is a separate thin wrapper (`dev/ty-check:8-11`):

```bash
uv run --directory api --dev \
  ty check
```

## Lint and format pipeline
`dev/reformat` runs five steps in fixed order (`dev/reformat:10-22`):

```bash
uv run --directory api --dev lint-imports
uv run --directory api --dev ruff check --fix ./
uv run --directory api --dev ruff format ./
uv run --project api --dev dotenv-linter ./api/.env.example ./web/.env.example
dev/pyrefly-check-local
```

## Environment bootstrap and dependency locking
`dev/setup` copies example env files then installs dependencies (`dev/setup:13-28`):

| Source | Destination |
|---|---|
| `$ROOT/api/.env.example` (`dev/setup:15`) | `$ROOT/api/.env` (`dev/setup:16`) |
| `$ROOT/web/.env.example` (`dev/setup:16`) | `$ROOT/web/.env.local` (`dev/setup:17`) |
| `$ROOT/docker/envs/middleware.env.example` (`dev/setup:17`) | `$ROOT/docker/middleware.env` (`dev/setup:18`) |

```bash
cp "$API_ENV_EXAMPLE" "$API_ENV"
cp "$WEB_ENV_EXAMPLE" "$WEB_ENV"
cp "$MIDDLEWARE_ENV_EXAMPLE" "$MIDDLEWARE_ENV"
cd "$ROOT/api"
uv sync --group dev
pnpm --dir "$ROOT" install
```

`dev/sync-uv` installs `uv` via `pip` when missing, then refreshes the lockfile without upgrading (`dev/sync-uv:5-14`):

```bash
uv lock --project api
```

`dev/update-uv` does the same bootstrap but upgrades locked versions and then verifies sync (`dev/update-uv:10-23`):

```bash
uv lock --project api --upgrade
uv lock --project api --check
```

## Runtime starters: API, web, middleware
`dev/start-api` changes into `api/` and runs migrations before launch (`dev/start-api:8-12`):

```bash
uv run flask db upgrade
uv run \
  dotenv -f .env run --no-override -- python -m app
```

`dev/start-web` reinstalls the repo and starts the inspected web dev server (`dev/start-web:10-10`):

```bash
pnpm --dir "$ROOT_DIR" install && pnpm --dir "$ROOT_DIR/web" dev:inspect
```

`dev/start-docker-compose` launches only the middleware stack from `docker/` (`dev/start-docker-compose:8-9`):

```bash
docker compose --env-file middleware.env -f docker-compose.middleware.yaml -p dify up -d
```

## Celery beat scheduler
`dev/start-beat` accepts two long options with defaults set before parsing (`dev/start-beat:19-21`, `dev/start-beat:22-42`):

| Option | Default (`dev/start-beat:19-20`) |
|---|---|
| `--loglevel LEVEL` | `INFO` |
| `--scheduler SCHEDULER` | `celery.beat:PersistentScheduler` |
| `-h`, `--help` | Print usage and exit `0`; unknown options exit `1` |

Launch command (`dev/start-beat:51-55`):

```bash
uv --directory api run \
  celery -A app.celery beat \
  --loglevel ${LOGLEVEL} \
  --scheduler ${SCHEDULER}
```

## Celery worker and queue defaults
`dev/start-worker` parses five options with defaults (`dev/start-worker:330-369`):

| Option | Variable / default |
|---|---|
| `-q`, `--queues QUEUES` | `QUEUES=""` (empty triggers edition defaults, `dev/start-worker:330`) |
| `-c`, `--concurrency NUM` | `CONCURRENCY=1` (`dev/start-worker:331`) |
| `-P`, `--pool POOL` | `POOL="gevent"` (`dev/start-worker:332`) |
| `--loglevel LEVEL` | `LOGLEVEL="INFO"` (`dev/start-worker:333`) |
| `-e`, `--env-file FILE` | `ENV_FILE=""`; when set, the file must exist and is sourced with `set -a` (`dev/start-worker:335`, `dev/start-worker:374-385`) |

Documented queue names in `--help` (`dev/start-worker:307-326`): `dataset`, `dataset_summary`, `workflow`, `workflow_professional`, `workflow_team`, `workflow_sandbox`, `schedule_poller`, `schedule_executor`, `mail`, `ops_trace`, `app_deletion`, `plugin`, `workflow_storage`, `conversation`, `priority_pipeline`, `pipeline`, `triggered_workflow_dispatcher`, `trigger_refresh_executor`, `retention`.

When `--queues` is omitted, the script branches on `DEPLOYMENT_EDITION` (`dev/start-worker:388-398`):

```bash
if [[ "${DEPLOYMENT_EDITION:-COMMUNITY}" == "CLOUD" ]]; then
  QUEUES="dataset,dataset_summary,priority_dataset,priority_pipeline,pipeline,mail,ops_trace,app_deletion,plugin,workflow_storage,conversation,workflow_professional,workflow_team,workflow_sandbox,schedule_poller,schedule_executor,triggered_workflow_dispatcher,trigger_refresh_executor,retention,workflow_based_app_execution"
else
  QUEUES="dataset,dataset_summary,priority_dataset,priority_pipeline,pipeline,mail,ops_trace,app_deletion,plugin,workflow_storage,conversation,workflow,schedule_poller,schedule_executor,triggered_workflow_dispatcher,trigger_refresh_executor,retention,workflow_based_app_execution"
fi
```

The difference is the workflow queue segment: CLOUD uses `workflow_professional,workflow_team,workflow_sandbox` where self-hosted editions use `workflow` (`dev/start-worker:392-395`). Final launch (`dev/start-worker:409-411`):

```bash
uv run \
  celery -A app.celery worker \
  -P ${POOL} -c ${CONCURRENCY} --loglevel ${LOGLEVEL} -Q ${QUEUES}
```

**Covers:** `dev/pyrefly-check-local`, `dev/reformat`, `dev/setup`, `dev/start-api`, `dev/start-beat`, `dev/start-docker-compose`, `dev/start-web`, `dev/start-worker`, `dev/sync-uv`, `dev/ty-check`, `dev/update-uv`
