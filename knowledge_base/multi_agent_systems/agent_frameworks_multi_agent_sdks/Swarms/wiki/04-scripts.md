> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Scripts
**In one sentence:** The `scripts/` component automates Swarms build, publishing, Docker packaging/CI, environment setup, and repo/test maintenance via shell, PowerShell, Python, Compose, and workflow files.
## Key points
- `scripts/cleanup_and_publish.sh` chains format, lint, docs bundling, build, publish, and git commit/push in one interactive flow (scripts/cleanup_and_publish.sh:11-33).
- `scripts/docker/Dockerfile` uses a multi-stage `python:3.11-slim-bullseye` build with UV, a copied `/opt/venv`, a non-root `swarms` user, and a `swarms` import healthcheck (scripts/docker/Dockerfile:573-619).
- `scripts/docker/docker-compose.yml` defines `swarms`, `swarms-dev`, and `swarms-api` services with shared volumes, env, healthcheck, and a uvicorn API entrypoint (scripts/docker/docker-compose.yml:628-691).
- Docker CI is split across `docker-image.yml` (build on `master`), `docker-test.yml` (PR build + `test_docker.py` + image-size report), and `docker-publish.yml` (multi-platform push to `docker.io` with Buildx/QEMU and metadata tags) (scripts/docker/docker-image.yml:703-718; scripts/docker/docker-test.yml:835-862; scripts/docker/docker-publish.yml:751-799).
- `scripts/setup.sh` enforces Python `>=3.10`, installs/configures Poetry, runs `poetry install --with dev,lint,test`, creates a `.env` template, and prints next-step commands (scripts/setup.sh:1767-1921).
- `scripts/llm_txt.py:concat_all_md_files(root_dir, output_filename="llm.txt")` recursively merges all `.md` files under a root into one `llm.txt` with `# File: <rel_path>` headers and `"-" * 50` separators (scripts/llm_txt.py:1620-1675).
- `scripts/github_commits.py:fetch_github_commits(repo_url, *, start_date, end_date, days, months)` pages GitHub commits API results (`per_page=100`) and returns `sha/title/description/date/author_login/url` dicts filtered to `[since_iso, end_iso]` (scripts/github_commits.py:1491-1601).
- `scripts/tests/` helpers run every `.py` file under base folders with timing/memory logging (`run_all_tests.py`), dry-run rename of test files to `test_*` (`test_rename_recursive.py`), and pytest-failure-to-GitHub-issue upload (`test_upload_tests_to_issues.py`) (scripts/tests/run_all_tests.py:1948-2041; scripts/tests/test_rename_recursive.py:2051-2166; scripts/tests/test_upload_tests_to_issues.py:2193-2237).
---
## Release and publish automation
Covers `scripts/cleanup_and_publish.sh` (30 lines).

Sequential flow, each step echoing success/failure (scripts/cleanup_and_publish.sh:9-35):

```sh
black . && echo "✅ Code formatting complete!" || echo "❌ Black formatting failed!"
ruff check . --fix && echo "✅ Linting complete!" || echo "❌ Linting failed!"
python3 llm_txt.py && echo "✅ llm.txt file created!" || echo "❌ llm.txt file creation failed!"
poetry build && echo "✅ Build successful!" || echo "❌ Build failed!"
poetry publish && echo "✅ Package published!" || echo "❌ Publishing failed!"
```

Interactive commit tail (scripts/cleanup_and_publish.sh:27-33):

```sh
echo "📝 Enter your commit message:"
read commit_message
git add . && echo "✅ Changes staged!"
git commit -m "$commit_message" && echo "✅ Changes committed!"
git push && echo "✅ Changes pushed to remote!"
```

## Docker packaging and distribution
Covers `scripts/docker/.dockerignore`, `scripts/docker/Dockerfile`, `scripts/docker/DOCKER.md`, `scripts/docker/docker-compose.yml`.

- `.dockerignore` (297 lines) excludes VCS, envs, caches, packaging output, notebooks, IDE/tooling state, and many `*_state.json` / `artifacts_*` runtime leftovers (scripts/docker/.dockerignore:41-337).
- `Dockerfile` (49 lines) builder stage (scripts/docker/Dockerfile:573-589):

```dockerfile
FROM python:3.11-slim-bullseye as builder
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential gcc curl \
    && rm -rf /var/lib/apt/lists/*
RUN curl -LsSf https://astral.sh/uv/install.sh | sh
ENV PATH="/root/.cargo/bin:${PATH}"
RUN uv venv /opt/venv
ENV PATH="/opt/venv/bin:$PATH"
RUN uv pip install --system -U swarms
```

- `Dockerfile` final stage (scripts/docker/Dockerfile:592-619):

```dockerfile
FROM python:3.11-slim-bullseye
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PATH="/opt/venv/bin:${PATH}" \
    PYTHONPATH="/app:${PYTHONPATH}" \
    USER=swarms
WORKDIR /app
COPY --from=builder /opt/venv /opt/venv
RUN useradd -m -s /bin/bash -U $USER && \
    chown -R $USER:$USER /app
COPY --chown=$USER:$USER . .
USER $USER
HEALTHCHECK --interval=30s --timeout=30s --start-period=5s --retries=3 \
    CMD python -c "import swarms; print('Health check passed')" || exit 1
```

- `DOCKER.md` (226 lines) documents `kyegomez/swarms:latest` and versioned pulls (e.g. `v8.0.4`), local `docker build -t swarms:latest .`, volume-mounted development, and `test_docker.py` validation (scripts/docker/DOCKER.md:351-389).
- Supported container env vars (scripts/docker/DOCKER.md:445-449):

| Variable | Meaning |
|---|---|
| `OPENAI_API_KEY` | OpenAI API key |
| `ANTHROPIC_API_KEY` | Anthropic API key |
| `GOOGLE_API_KEY` | Google API key |
| `PYTHONPATH` | Additional Python path entries |
| `PYTHONUNBUFFERED` | Set to 1 for unbuffered output |

- `docker-compose.yml` (72 lines) services (scripts/docker/docker-compose.yml:628-691):

| Service | Image | Command | Notes |
|---|---|---|---|
| `swarms` | `swarms:latest` | `python test_docker.py` | Mounts `.:/app`, `./data:/app/data`, `./models:/app/models`; `restart: unless-stopped`; healthcheck `python -c "import swarms; print('Health check passed')"` |
| `swarms-dev` | `swarms:dev` | `bash` + `stdin_open: true`, `tty: true` | Same volumes/env for interactive dev |
| `swarms-api` | `swarms:api` | `python -m uvicorn main:app --host 0.0.0.0 --port 8000 --reload` | Publishes `8000:8000`; `depends_on: [swarms]` |

Shared env in Compose files is `PYTHONUNBUFFERED=1` and `PYTHONPATH=/app`, with commented `OPENAI_API_KEY/ANTHROPIC_API_KEY/GOOGLE_API_KEY` placeholders (scripts/docker/docker-compose.yml:634-643).

## Docker CI workflows
Covers `scripts/docker/docker-image.yml`, `scripts/docker/docker-publish.yml`, `scripts/docker/docker-test.yml`.

- `docker-image.yml` (19 lines): on `push`/`pull_request` for `master`, builds with `docker build . --file Dockerfile --tag my-image-name:$(date +%s)` on `ubuntu-latest` (scripts/docker/docker-image.yml:703-718).
- `docker-test.yml` (59 lines): on `pull_request` to `master` plus `workflow_dispatch`; sets `REGISTRY: docker.io`, `IMAGE_NAME: ${{ github.repository }}`; Buildx build with `push: false`, `platforms: linux/amd64`, then `docker run ... python test_docker.py`, then `docker images ... --format "table {{.Repository}}\t{{.Tag}}\t{{.Size}}"`, then `docker rmi ... || true` cleanup (scripts/docker/docker-test.yml:806-862).
- `docker-publish.yml` (77 lines): on `push` to `master` and tags `v*.*.*` (plus `pull_request` to `master`); `REGISTRY: docker.io`, `IMAGE_NAME: ${{ github.repository }}`; QEMU + Buildx setup; DockerHub login only when `github.event_name != 'pull_request'` via `DOCKERHUB_USERNAME`/`DOCKERHUB_TOKEN`; metadata tags `ref/branch`, `ref/pr`, `semver {{version}}/{{major}}.{{minor}}/{{major}}`, `sha`, `latest` on default branch; `build-push-action@v6` with `platforms: linux/amd64,linux/arm64`, `cache-from/type=gha`, `cache-to/type=gha,mode=max` (scripts/docker/docker-publish.yml:726-799).
- `setup_docker_secrets.MD` (114 lines) requires `DOCKERHUB_USERNAME` and `DOCKERHUB_TOKEN` repo secrets (`Read & Write` token), verify by pushing to `main` and checking the “Docker Build and Publish” run, and shows custom-registry override `REGISTRY`/`IMAGE_NAME` (scripts/docker/setup_docker_secrets.MD:1211-1286).

## Docker helper CLIs
Covers `scripts/docker/docker-utils.sh`, `scripts/docker/docker-utils.ps1`, `scripts/docker/test_docker.py`.

Both CLIs share config `IMAGE_NAME="swarms"`, `REGISTRY="kyegomez"`, `FULL_IMAGE_NAME="${REGISTRY}/${IMAGE_NAME}"` (scripts/docker/docker-utils.sh:1027-1029; scripts/docker/docker-utils.ps1:877-879) and command dispatch `build/test/run/push/clean/logs/shell/compose-up/compose-down/help` (scripts/docker/docker-utils.sh:1142-1178; scripts/docker/docker-utils.ps1:990-1006).

| Command | Bash action (scripts/docker/docker-utils.sh) | PowerShell action (scripts/docker/docker-utils.ps1) |
|---|---|---|
| `build` | `docker build -t "${IMAGE_NAME}:latest" .` (scripts/docker/docker-utils.sh:1051-1055) | `docker build -t "$ImageName:latest" .` (scripts/docker/docker-utils.ps1:901-905) |
| `test` | `docker run --rm "${IMAGE_NAME}:latest" python test_docker.py` (scripts/docker/docker-utils.sh:1057-1061) | `docker run --rm "$ImageName:latest" python test_docker.py` (scripts/docker/docker-utils.ps1:907-911) |
| `run` | `docker run -it --rm -v "$(pwd):/app" -w /app ... bash` (scripts/docker/docker-utils.sh:1063-1069) | `docker run -it --rm -v "${PWD}:/app" -w /app ... bash` (scripts/docker/docker-utils.ps1:913-916) |
| `push` | `docker tag ... "${FULL_IMAGE_NAME}:latest"` then `docker push ...` (scripts/docker/docker-utils.sh:1071-1082) | Same tag/push via `$FullImageName` (scripts/docker/docker-utils.ps1:918-929) |
| `clean` | `docker ps -aq \| xargs -r docker rm -f`, image remove, `docker image prune -f` (scripts/docker/docker-utils.sh:1084-1097) | `docker ps -aq \| ForEach-Object { docker rm -f $_ }`, image remove, prune (scripts/docker/docker-utils.ps1:931-944) |
| `logs` | Lists containers then `docker logs "$container" --tail 20` for `name=swarms` (scripts/docker/docker-utils.sh:1099-1110) | Same with `Select-Object`/`docker logs $container --tail 20` (scripts/docker/docker-utils.ps1:946-958) |
| `shell` | `docker exec -it "$container" bash`, errors when no `swarms` container (scripts/docker/docker-utils.sh:1112-1126) | Same via `docker exec -it $container bash` (scripts/docker/docker-utils.ps1:960-974) |
| `compose-up/down` | `docker-compose up -d` / `docker-compose down` (scripts/docker/docker-utils.sh:1128-1139) | `docker-compose up -d` / `docker-compose down` (scripts/docker/docker-utils.ps1:976-987) |

`test_docker.py` (73 lines) entry `main() -> None` prints `sys.version`, calls `test_swarms_import() -> Dict[str, Any]`, exits `0` on `"status": "success"` else `1`; the import test checks `import swarms`, `swarms.__version__`, and `from swarms import Agent` (scripts/docker/test_docker.py:1311-1373).

## Environment setup scripts
Covers `scripts/setup.sh`, `scripts/python_314t.sh`.

`scripts/setup.sh` (205 lines, `set -e`) flow (scripts/setup.sh:1724-1921):

- Colored helpers `print_status/print_success/print_warning/print_error` and `command_exists()` checking `command -v "$1"` (scripts/setup.sh:1739-1759).
- Python discovery prefers `python` (if `sys.version_info[0] == 3`) else `python3`, then requires `sys.version_info >= (3, 10)` (scripts/setup.sh:1767-1792).
- Poetry install: Unix `curl -sSL https://install.python-poetry.org | $PYTHON_CMD -`, Windows/GitBash `$PYTHON_CMD -m pip install --user poetry`, PATH fixups `$HOME/.local/bin` vs `$HOME/AppData/Roaming/Python/Scripts`, with fallback search over `poetry`/`poetry.exe` paths (scripts/setup.sh:1795-1853).
- Config: `poetry config virtualenvs.in-project true`, optional `virtualenvs.prefer-active-python true` only if `poetry config --list | grep -q` finds it (scripts/setup.sh:1857-1865).
- Install: `poetry install --with dev,lint,test` (scripts/setup.sh:1869).
- Creates `.env` only if missing, with `OPENAI_API_KEY`, commented `ANTHROPIC_API_KEY/COHERE_API_KEY`, `LOG_LEVEL=INFO`, `DEVELOPMENT=true` (scripts/setup.sh:1877-1899).
- Ends with `poetry env info`, `poetry show --tree`, and next steps `poetry shell`, fill `.env`, `poetry run pytest` (scripts/setup.sh:1909-1928).

`scripts/python_314t.sh` (31 lines, `set -e`) installs free-threaded Python: installs `uv` if missing, then `uv self update`, `uv python install 3.14t`, `uv venv --python 3.14t`, `uv pip install swarms`, and prints `uvx python@3.14t your_script.py` usage (scripts/python_314t.sh:1689-1720).

## Repo utilities
Covers `scripts/examples.py`, `scripts/github_commits.py`, `scripts/llm_txt.py`.

- `scripts/examples.py:get_example_py_urls()` (36 lines) hardcodes `owner="kyegomez"`, `repo="swarms"`, `branch="master"`, `examples_path="examples"`, queries `https://api.github.com/repos/{owner}/{repo}/git/trees/{branch}?recursive=1`, and returns `raw.githubusercontent.com/...` URLs for blobs under `examples` ending in `example.py` (scripts/examples.py:1382-1413).
- `scripts/github_commits.py` (193 lines) date handling: `_DATE_FORMATS` accepts `%Y-%m-%d`, `%m/%d/%Y`, `%b %d, %Y`, `%B %d, %Y`, `%b %d %Y`, `%B %d %Y`, `%d %b %Y`, `%d %B %Y`; `_parse_date(value: str | datetime)` tries each format (scripts/github_commits.py:1430-1458).
- `parse_github_repo_url(repo_url: str) -> str | None` supports `https://github.com/owner/repo[/]`, `git@github.com:owner/repo.git` (via `removesuffix(".git")`), and bare `github.com/owner/repo` (scripts/github_commits.py:1461-1488).
- `fetch_github_commits(repo_url, *, start_date, end_date, days, months)` signature and semantics (scripts/github_commits.py:1491-1539):

| Parameter | Meaning |
|---|---|
| `repo_url` | GitHub URL parsed to `owner/repo` |
| `start_date` / `end_date` | Strings in `_DATE_FORMATS` or `datetime`; `end_date` defaults to `datetime.utcnow()` |
| `days` / `months` | Alternative window (`months * 30 + days` before now) |
| Validation | Raises if neither date nor window given, or `end_dt < since_dt`, or repo URL invalid |

- Fetch loop uses `https://api.github.com/repos/{repo}/commits` with `Accept: application/vnd.github.v3+json`, `per_page=100`, `page`, `since=since_iso`, `timeout=30`; skips entries `> end_iso` or `< since_iso`, splits `commit.message` into `title` (first line) and `description` (rest), and shortens `sha` to 7 chars (scripts/github_commits.py:1545-1601). Module tail runs an example query for `kyegomez/swarms` from `2025-01-15` to `2025-02-02` and prints it (scripts/github_commits.py:1604-1610).
- `scripts/llm_txt.py:concat_all_md_files(root_dir, output_filename="llm.txt")` (69 lines): resolves `Path(root_dir)`, raises `ValueError` if not a dir, walks for `*.md` (case-insensitive), writes sorted files to `root_dir/output_filename` as `# File: {rel_path}` + content + `"\n\n" + "-" * 50 + "\n\n"`, and `__main__` calls `concat_all_md_files("docs")` (scripts/llm_txt.py:1620-1684).

## Test maintenance helpers
Covers `scripts/tests/run_all_tests.py`, `scripts/tests/test_rename_recursive.py`, `scripts/tests/test_upload_tests_to_issues.py`.

- `run_all_tests.py:run_tests_in_subfolders(base_folders: list, file_extension=".py", python_interpreter="python")` (109 lines): walks each existing base folder, `subprocess.run([python_interpreter, file_path], capture_output=True, text=True)` per file, measures `time.time()` duration and `psutil.Process.memory_info().rss` delta (MB), appends stdout/stderr plus `Execution Time`/`Memory Used` to `test_report.txt`, and logs to `test_runner.log`; example defaults `base_folders=["folder1","folder2"]` (scripts/tests/run_all_tests.py:1941-2041).
- `test_rename_recursive.py:rename_test_files(tests_dir: str = "tests", dry_run: bool = True) -> List[Tuple[str, str]]` (121 lines): `rglob("*.py")`, skips names containing `test_` (case-insensitive) and `__init__.py`, skips when `test_<name>` exists, otherwise dry-run prints `🔍 DRY RUN: Would rename ...` or renames via `Path.rename`; `main()` dry-runs first, prompts `Do you want to proceed with the actual renaming? (y/N):`, and re-runs with `dry_run=False` on `y/yes` (scripts/tests/test_rename_recursive.py:2051-2166).
- `test_upload_tests_to_issues.py` (67 lines): loads `GITHUB_USERNAME/GITHUB_REPO_NAME/GITHUB_TOKEN` env into `ISSUES_URL=https://api.github.com/repos/{user}/{repo}/issues` with `Authorization: token ...` headers; `run_pytest()` runs `["pytest"]`, `parse_pytest_output()` splits on lines starting `_________________________` into `{title, body}` errors, `create_github_issue(title, body)` POSTs each error, and `main()` prints `Issue created: {html_url}` (scripts/tests/test_upload_tests_to_issues.py:2181-2237). Note the chunk shows bare `load_dotenv` without call parentheses at line 2178.

**Covers:** `scripts/cleanup_and_publish.sh`; `scripts/docker/.dockerignore`; `scripts/docker/DOCKER.md`; `scripts/docker/Dockerfile`; `scripts/docker/docker-compose.yml`; `scripts/docker/docker-image.yml`; `scripts/docker/docker-publish.yml`; `scripts/docker/docker-test.yml`; `scripts/docker/docker-utils.ps1`; `scripts/docker/docker-utils.sh`; `scripts/docker/setup_docker_secrets.MD`; `scripts/docker/test_docker.py`; `scripts/examples.py`; `scripts/github_commits.py`; `scripts/llm_txt.py`; `scripts/python_314t.sh`; `scripts/setup.sh`; `scripts/tests/run_all_tests.py`; `scripts/tests/test_rename_recursive.py`; `scripts/tests/test_upload_tests_to_issues.py`
