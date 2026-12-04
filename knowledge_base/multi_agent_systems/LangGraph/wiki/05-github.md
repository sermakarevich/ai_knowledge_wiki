> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# .github
**In one sentence:** `.github/` is LangGraph's repo-automation layer — issue/PR templates, CI lint/test/integration orchestration, release publishing, benchmark tracking, and external-contributor gating — with no runtime library code.
## Key points
- Bug reports are forced through a structured form (`bug-report.yml`) requiring checkboxes (bug-not-question, descriptive title, GitHub search, latest-version check, minimal reproducible example) plus required `reproduction`, `description`, and `system-info` fields (02-github.md:30-129).
- Free-form issues are disabled (`blank_issues_enabled: false`) and routed to the LangChain Forum, LangGraph docs, API reference, or docs repo via `config.yml` contact links (02-github.md:131-149).
- Maintainer-only issues use `privileged.yml`, which demands the `I am a LangGraph maintainer` checkbox and warns not to start PR work unless explicitly assigned (02-github.md:151-182).
- The PR template requires a `Fixes #xx` line, `TYPE(SCOPE): DESCRIPTION` title per `pr_lint.yml`, `make format/lint/test` evidence, and prior maintainer approval/assignment, and forbids touching `uv.lock` or `pyproject.toml` deps without permission (02-github.md:184-227).
- `ci.yml` is a path-filtered orchestrator (`dorny/paths-filter`) over 8 `libs/*` working-directories that fans out to reusable `_lint.yml`, `_test.yml`, `_test_langgraph.yml`, CLI `_integration_test.yml`, SDK `_sdk_integration_test.yml`, plus `check-sdk-methods`, `check-schema`, and a `ci_success` aggregator gate (02-github.md:1589-1763).
- Releases are manual (`workflow_dispatch` with `working-directory` input, default `libs/langgraph`), keep build and publish in separate jobs for trusted PyPI publishing (`id-token: write`), rehearse on TestPyPI via `_test_release.yml`, and tag releases as `<version>` or `<short-pkg>==<version>` with `ncipollo/release-action` (02-github.md:1875-2196).
- External-contributor governance chains `tag-external-prs.yml` / `tag-external-issues.yml` (`external`/`internal` + `trusted-contributor` at `TRUSTED_THRESHOLD = 5` merged PRs) into `require_issue_link.yml` (closes PRs lacking `closes|fixes|resolves #N` plus author assignment) with recovery via `reopen_on_assignment.yml` and maintainer `bypass-issue-check` override (02-github.md:2198-2656, 2682-3158).
- Dependency maintenance is monthly Dependabot (`github-actions`, `uv` per `libs/*`, `npm` for CLI JS examples, grouped `minor-and-patch` vs `major`) plus a weekly Sunday `uv lock --upgrade` job that opens a `deps/uv-lock-upgrade` PR via `peter-evans/create-pull-request` (02-github.md:405-596, 3160-3206).
---
## Issue and PR templates
Enforces triage quality before CI ever runs.

| File | Mechanism | Exact fields / rules |
|---|---|---|
| `.github/ISSUE_TEMPLATE/bug-report.yml` | Form, `labels: ["bug"]`, `type: bug` | `checks` checkboxes (all `required: true`); `related` (optional); `reproduction` (`required: true`, `render: python`); `Error Message and Stack Trace` (`render: shell`); `description` (`required: true`); `system-info` (`required: true`, `python -m langchain_core.sys_info`) |
| `.github/ISSUE_TEMPLATE/config.yml` | `blank_issues_enabled: false`, `version: 2.1` | 4 `contact_links`: `💬 LangChain Forum`, `📚 LangGraph Documentation`, `📚 API Reference Documentation`, `📚 Documentation issue` |
| `.github/ISSUE_TEMPLATE/privileged.yml` | Form, `name: "🔒 Privileged"` | `privileged` checkbox `I am a LangGraph maintainer` (`required: true`); `Issue Content` textarea; no-PR-without-assignment warnings |
| `.github/PULL_REQUEST_TEMPLATE.md` | Markdown template | Starts with `Fixes #`; title `TYPE(SCOPE): DESCRIPTION`; steps `make format`, `make lint`, `make test`; `Depends on #PR_NUMBER`; optional `Twitter: @` / `LinkedIn:` shoutouts |

Verbatim (02-github.md:187-222):
```
Fixes #

Read the full contributing guidelines: https://docs.langchain.com/oss/python/contributing/overview
...
1. PR title: Should follow the format: TYPE(SCOPE): DESCRIPTION
...
2. PR description:
  - ... The `Fixes #xx` line at the top is **required** for external contributions ...
...
3. Run `make format`, `make lint` and `make test` ...
  - All external PRs must link to an issue or discussion where a solution has been approved by a maintainer, and you must be assigned to that issue.
  - Do not update the `uv.lock` files or add dependencies to `pyproject.toml` files ... unless you have explicit permission ...
```

## Shared setup action
`.github/actions/uv_setup/action.yml` (02-github.md:365-403) is the single setup used by almost every job (`uses: ./.github/actions/uv_setup`).

| Input (`inputs.*`) | `required` | `default` | Purpose |
|---|---|---|---|
| `python-version` | true | — | `MAJOR.MINOR` only; passed to `astral-sh/setup-uv` |
| `enable-cache` | false | `"true"` | Toggles uv cache |
| `cache-suffix` | false | `""` | Cache-key invalidation (e.g. `lint-libs/cli`, `test-libs/langgraph`, `bench`, `release`) |
| `working-directory` | false | `"**"` | Scopes `cache-dependency-glob` to `pyproject.toml` / `uv.lock` / `requirements*.txt` |

Verbatim runs block (02-github.md:390-402):
```yaml
runs:
  using: composite
  steps:
    - name: Install uv and set the python version
      uses: astral-sh/setup-uv@37802adc94f370d6bfd71619e3f0bf239e1f3b78 # v7.6.0
      with:
        python-version: ${{ inputs.python-version }}
        enable-cache: ${{ inputs.enable-cache }}
        cache-dependency-glob: |
          ${{ inputs.working-directory }}/pyproject.toml
          ${{ inputs.working-directory }}/uv.lock
          ${{ inputs.working-directory }}/requirements*.txt
        cache-suffix: ${{ inputs.cache-suffix }}
```

## Dependabot
`.github/dependabot.yml` (02-github.md:405-596): `version: 2`, all entries `schedule.interval: "monthly"` with groups `minor-and-patch` (`update-types: [minor, patch]`) vs `major` (`update-types: [major]`), `patterns: ["*"]`.

| `package-ecosystem` | `directory` |
|---|---|
| `github-actions` | `/` |
| `uv` | `/libs/checkpoint`, `/libs/checkpoint-conformance`, `/libs/checkpoint-postgres`, `/libs/checkpoint-sqlite`, `/libs/cli`, `/libs/langgraph`, `/libs/prebuilt`, `/libs/sdk-py` |
| `npm` | `/libs/cli/js-examples`, `/libs/cli/js-monorepo-example` |

## Helper scripts
- `.github/scripts/check_sdk_methods.py` (02-github.md:598-670): parses `libs/sdk-py/langgraph_sdk/client.py` with `ast`, maps async→sync names via `ASYNC_TO_SYNC_METHOD_MAP = {"aclose": "close", "__aenter__": "__enter__", "__aexit__": "__exit__"}`, pairs each async class with `Sync<Name>`, and raises `ValueError("Mismatches found between sync and async client methods...")` on diff; invoked by `ci.yml` as `python .github/scripts/check_sdk_methods.py` (02-github.md:1673-1685).
- `.github/scripts/run_langgraph_cli_test.py` (02-github.md:672-852): `test(config, port, tag, verbose)` validates config via `langgraph_cli.config.validate_config_file`, builds compose args via `prepare_args_and_stdin`, runs `docker compose up --remove-orphans --wait --wait-timeout 180`, polls `{base_url}/ok` for 30s, then `down -v --remove-orphans`; CLI args are `-t/--tag`, `-c/--config` (default `./langgraph.json`), `-p/--port` (default `DEFAULT_PORT`) (02-github.md:837-850).

## Reusable CI workflows
| Workflow | Trigger | Matrix / key steps |
|---|---|---|
| `workflows/_lint.yml` (02-github.md:1027-1108) | `workflow_call` input `working-directory` | Python `3.12` only; `Ana06/get-changed-files` filter `${{ inputs.working-directory }}/**`; `uv sync --frozen --group lint`; `make lint_package` else `make lint`; `make lint_tests` |
| `workflows/_test.yml` (02-github.md:1200-1266) | `workflow_call` input `working-directory` | Python `3.10`–`3.14`; `uv sync --frozen --group test --no-dev`; `make test`; fails if `git status` is not `nothing to commit, working tree clean` |
| `workflows/_test_langgraph.yml` (02-github.md:1268-1336) | `workflow_call` (fixed `libs/langgraph`) | Python `3.10`–`3.14`; `make test_parallel`; on `3.13` also `LANGGRAPH_STRICT_MSGPACK=true make test TEST="tests/test_pregel.py tests/test_pregel_async.py"` |
| `workflows/_test_release.yml` (02-github.md:1338-1438) | `workflow_call` input `working-directory` | `build` (`uv build`, upload `dist/`, parse `pkg-name`/`version` from `pyproject.toml`) then `publish` to `https://test.pypi.org/legacy/` with `skip-existing: true`, `attestations: false` |
| `workflows/_integration_test.yml` (02-github.md:854-1025) | `workflow_call`, optional `LANGSMITH_API_KEY` | Python `3.10` + `3.14`, examples A–D (`libs/cli/examples*`) plus JS, Python-monorepo, prerelease, and uv examples; `langgraph build -t <tag>` then `run_langgraph_cli_test.py -t <tag>`; prerelease-h asserts `langgraph==1.2.6`, `langchain-openai==1.1.14`, `langchain-anthropic==1.4.6` |
| `workflows/_sdk_integration_test.yml` (02-github.md:1110-1198) | `workflow_call`, secrets `LANGSMITH_API_KEY`, `DOCKERHUB_USERNAME/RO_TOKEN` | Python `3.13`; `docker compose up -d --build` in `libs/sdk-py/integration`; poll `http://localhost:2024/ok`; `uv run pytest tests/integration/ -m integration`; always `docker compose down -v` |

## Main CI orchestration
`workflows/ci.yml` (02-github.md:1562-1763): triggers `workflow_dispatch`, `push: main`, `pull_request`; `permissions: contents: read`; `concurrency.group: ${{ github.workflow }}-${{ github.ref }}`, `cancel-in-progress: true`.
- `changes` job uses `dorny/paths-filter` to set outputs `python` (`libs/langgraph`, `libs/sdk-py`, `libs/cli`, `libs/checkpoint*`, `libs/prebuilt`), `deps` (`**/pyproject.toml`, `**/uv.lock`), `sdk_py` (`libs/sdk-py/**` + `libs/langgraph/**`).
- `lint` matrix over 8 `working-directory` values reuses `_lint.yml`; `test` matrix over 7 values reuses `_test.yml`; `test-langgraph` reuses `_test_langgraph.yml`; `check-sdk-methods` runs on `3.11`; `check-schema` regenerates `libs/cli` schema via `uv run python generate_schema.py` and diffs `schemas/schema.json`; `integration-test` and `sdk-py-integration-test` reuse the integration workflows; `ci_success` aggregates with `EXIT_CODE: ${{!contains(needs.*.result, 'failure') && ...}}`.

## Benchmarks
- `workflows/baseline.yml` (02-github.md:1440-1480): on `push: main` (`paths: libs/**`) or dispatch; Python `3.11` in `libs/langgraph`; `OUTPUT=out/benchmark-baseline.json make -s benchmark`; saves via `actions/cache/save` key `${{ runner.os }}-benchmark-baseline-${{ env.SHA }}`.
- `workflows/bench.yml` (02-github.md:1482-1560): on `pull_request` (`paths: libs/**`); restores baseline cache (`fail-on-cache-miss: true`), runs `make -s benchmark-fast`, compares with `uv run pyperf compare_to out/main.json out/changes.json --table --group-by-speed`, and posts both via `actions/github-script` `core.notice`.

## Release pipeline
`workflows/release.yml` (02-github.md:1875-2196), `run-name: Release ${{ inputs.working-directory }} by @${{ github.actor }}`, `workflow_dispatch` input `working-directory` (default `libs/langgraph`), `PYTHON_VERSION: "3.11"`. Stages:
1. `build`: `uv build`, upload `dist`, derive `pkg-name`/`short-pkg-name`/`version`/`tag` (handles `dynamic = ["version"]` via `__init__.py:__version__`; `TAG="$VERSION"` for bare `langgraph`, else `${SHORT_PKG_NAME}==${VERSION}`).
2. `release-notes`: sparse-checkout `main`, find `PREV_TAG` by regex `^\d+\.\d+\.\d+((a|b|rc)\d+)?$` (prefixed with short name when present), body is `git log --format="%s" "$PREV_TAG"..HEAD -- $WORKING_DIR`.
3. `pre-release-checks`: no cache, `uv run pip install dist/*.whl`, import check (`sed s/-/./g` for checkpoint/prebuilt namespace packages, else `s/-/_/g`), `make test`.
4. `test-pypi-publish` (reuses `_test_release.yml`), `publish` (trusted publishing `id-token: write`, `pypa/gh-action-pypi-publish`, `attestations: false`), `mark-release` (`contents: write`, `ncipollo/release-action` with `tag`, `artifacts: "dist/*"`).

## Contributor gating and labeling
- `workflows/pr_lint.yml` (02-github.md:1823-1873): `amannn/action-semantic-pull-request` with `types: feat|fix|docs|style|refactor|perf|test|build|ci|chore|revert|release`, `scopes: checkpoint|checkpoint-postgres|checkpoint-sqlite|cli|langgraph|prebuilt|scheduler-kafka|sdk-py|docs|ci|deps|deps-dev`, `requireScope: false`, `ignoreLabels: ignore-lint-pr-title`. The PR template points at this file's `L19-L43` for allowed values (02-github.md:199-202).
- `workflows/require_issue_link.yml` (02-github.md:2398-2656): `pull_request_target` on `[edited, reopened, labeled, unlabeled]`, `ENFORCE_ISSUE_LINK: "true"`; only acts on `external`-labeled PRs without `trusted-contributor`/`bypass-issue-check`; extracts issues with `/(?:close[sd]?|fix(?:e[sd])?|resolve[sd]?)\s*#(\d+)/gi`, checks first `MAX_ISSUES = 5` for author assignment, and otherwise labels `missing-issue-link`, comments with `<!-- require-issue-link -->`, closes, and fails. **Truncated in chunk: ~9608 further characters not shown — contents beyond 02-github.md:2655 not verified.**
- `workflows/reopen_on_assignment.yml` (02-github.md:2198-2396): on `issues: assigned`; searches `is:pr is:closed author:<assignee> label:missing-issue-link`; reopens PRs whose body references the assigned issue (same close/fix/resolve pattern), removes the label only after successful reopen, minimizes the stale `<!-- require-issue-link -->` comment, and re-runs failed `require_issue_link.yml` runs by head SHA. Uses default `GITHUB_TOKEN` so events do not retrigger workflows.
- `workflows/tag-external-prs.yml` (02-github.md:2982-3158): on `pull_request_target: opened`; mints a GitHub App token (`ORG_MEMBERSHIP_APP_ID`/`ORG_MEMBERSHIP_APP_PRIVATE_KEY`) to test `langchain-ai` org membership (Bots treated as internal); externals get `external` label and, when merged-PR search count `>= TRUSTED_THRESHOLD (5)`, `trusted-contributor` (`color b76e79`); tier label is applied before `external` so `require_issue_link.yml` sees it.
- `workflows/tag-external-issues.yml` (02-github.md:2659-2979): same membership/tier logic for `issues: opened` (`internal` vs `external`), plus `workflow_dispatch` backfill (`backfill_type: prs|issues|both`, `max_items` default `"100"`). **Truncated in chunk: ~3695 further characters not shown.**

## Docs redirects and lock upgrades
- `workflows/deploy-redirects.yml` (02-github.md:1765-1821): on `push: main` touching `docs/**`, weekly Monday `cron: '17 6 * * 1'`, or dispatch; runs `python docs/generate_redirects.py`, uploads `docs/_site`, deploys via `actions/deploy-pages` (`permissions: contents: read, pages: write, id-token: write`).
- `workflows/uv_lock_ugprade.yml` (02-github.md:3160-3206, filename as in repo): Sundays `cron: '0 0 * * 0'` or dispatch; `make lock-upgrade`, then `peter-evans/create-pull-request` with `branch: deps/uv-lock-upgrade`, `commit-message/title: "chore(deps): upgrade dependencies with \`uv lock --upgrade\`"`, `labels: dependencies`.

## Security / threat-model note
`.github/THREAT_MODEL.md` (02-github.md:229-363): auto-generated (`Generated: 2026-03-28 | Commit: 0ba22143`), experimental disclaimer, vulnerability reports via GitHub Security Advisories; scopes in `libs/langgraph`, `libs/prebuilt`, `libs/checkpoint`, `libs/checkpoint-postgres`, `libs/checkpoint-sqlite`, `libs/cli`, `libs/sdk-py`; out of scope `libs/sdk-js`, conformance suite, closed-source server, `langchain-core`. **Truncated in chunk at 02-github.md:361 (`LANGGRAPH_AES...`, 46220 more characters) — component tables C1–C17 and data-classification details beyond that point not verified.**

**Covers:** `.github/ISSUE_TEMPLATE/bug-report.yml`, `.github/ISSUE_TEMPLATE/config.yml`, `.github/ISSUE_TEMPLATE/privileged.yml`, `.github/PULL_REQUEST_TEMPLATE.md`, `.github/THREAT_MODEL.md` (truncated), `.github/actions/uv_setup/action.yml`, `.github/dependabot.yml`, `.github/scripts/check_sdk_methods.py`, `.github/scripts/run_langgraph_cli_test.py`, `.github/workflows/_integration_test.yml`, `.github/workflows/_lint.yml`, `.github/workflows/_sdk_integration_test.yml`, `.github/workflows/_test.yml`, `.github/workflows/_test_langgraph.yml`, `.github/workflows/_test_release.yml`, `.github/workflows/baseline.yml`, `.github/workflows/bench.yml`, `.github/workflows/ci.yml`, `.github/workflows/deploy-redirects.yml`, `.github/workflows/pr_lint.yml`, `.github/workflows/release.yml`, `.github/workflows/reopen_on_assignment.yml`, `.github/workflows/require_issue_link.yml` (truncated), `.github/workflows/tag-external-issues.yml` (truncated), `.github/workflows/tag-external-prs.yml`, `.github/workflows/uv_lock_ugprade.yml`
