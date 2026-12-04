[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]

# .github

**In one sentence:** The `.github/` tree is the repo's governance and automation layer: ownership, issue/PR templates, release procedure, dependency policy, helper scripts, and CI/release workflows.

## Key points

- Default code ownership is `* @seratch @rm-openai @openai/sdks-team`, covering source, workflows, release/build tooling, dependency manifests/locks, security policy, and the file itself (chunk 03-github.md:9-11).
- Four issue templates route intake: `bug_report.md`, `feature_request.md` (`labels: enhancement`), `model_provider.md` for non-OpenAI models, and `question.md` (`labels: question`), each requiring docs/related-issue pre-reads (chunk 03-github.md:18-22, 03-github.md:79, 03-github.md:97-101, 03-github.md:158-160).
- The PR template requires Summary, Test plan, Issue number, and checks for new tests, `.agents/skills/code-change-verification/scripts/run.sh`, all verification passing, and `/review` when using Codex (chunk 03-github.md:176-194).
- `RELEASING.md` makes Release Please the owner of the release PR, version, changelog, tag, and GitHub Release, with a maintainer local-Codex review and exact `Approve local release review <full candidate SHA>` approval body gating merge and PyPI publish (chunk 03-github.md:202-205, 03-github.md:209-238).
- `dependabot.yml` pins `version: 2` with a 7-day cooldown, weekly `uv` + `pip` updates and monthly `github-actions` updates, grouped CodeQL pins, and `open-pull-requests-limit: 5` (chunk 03-github.md:306-361).
- `detect-changes.sh` emits `run=true/false` to `GITHUB_OUTPUT` for `code`, `docs`, `docs-only`, and `docs-deploy` modes with path regexes gating lint/typecheck/test/docs jobs (chunk 03-github.md:726-728, 03-github.md:799-823).
- Release automation (`release_automation.py`, `verify_release.py`, `update_released_api_contract.py`) enforces candidate identity, human approval on the exact head SHA, tag/`pyproject.toml` agreement, and contract freezing before OIDC PyPI publish (chunk 03-github.md:844-854, 03-github.md:1038-1063, 03-github.md:2694-2713, 03-github.md:2559-2569).

---

## Ownership, issue templates, and PR template

Default ownership (chunk 03-github.md:9-11):

> `# Default ownership includes source, workflows, release/build tooling,`
> `# dependency manifests and locks, security policy, and this file.`
> `* @seratch @rm-openai @openai/sdks-team`

Issue templates (chunk 03-github.md:14-171):

| Template | Front matter | Required content |
|---|---|---|
| `ISSUE_TEMPLATE/bug_report.md` | `name: Bug report` | Docs link `https://openai.github.io/openai-agents-python/`, debug fields (Agents SDK version, related libs, Python, OS, model/provider, latest-release repro, consistency), traceback without secrets, minimal `Agent`/`Runner.run_sync` repro (chunk 03-github.md:28-66) |
| `ISSUE_TEMPLATE/feature_request.md` | `name: Feature request`, `labels: enhancement` | Docs + related-issue pre-read, `### Describe the feature` with examples (chunk 03-github.md:76-90) |
| `ISSUE_TEMPLATE/model_provider.md` | `name: Custom model providers` | Model-provider docs link `.../models/#non-openai-models`, plus `Integration method (e.g. Any-LLM, LiteLLM, custom ModelProvider, or direct Model implementation)` and minimal provider repro (chunk 03-github.md:107-146) |
| `ISSUE_TEMPLATE/question.md` | `name: Question`, `labels: question` | Docs + related-issue pre-read, `### Question` (chunk 03-github.md:156-170) |

PR template (chunk 03-github.md:176-194):

> `### Summary`, `### Test plan`, `### Issue number` (`Closes #1234`), `### Checks`
> `- [ ] I've added new tests, if relevant`
> `- [ ] I've run \`.agents/skills/code-change-verification/scripts/run.sh\``
> `- [ ] I've confirmed all verification steps pass`
> `- [ ] If using Codex, I've run \`/review\` before submitting this PR`

## Release procedure (`RELEASING.md`)

Normal checklist (chunk 03-github.md:209-238): wait for Release Please branch `release-please--branches--main`; wait for **Release Candidate** to freeze the API snapshot (isolated, uncredentialed, atomic single-file writer, no AI); run `$final-release-review <release PR URL>` in local Codex; paste the exact approval body whose first line is `Approve local release review <full candidate SHA>` via **Files changed -> Review changes -> Approve**; wait for **Release readiness** green; merge via protected process (`RELEASE_AUTOMATION_ENABLED=true` creates tag/Release); watch **Publish to PyPI** (tag/source validation, merged-tree-equals-candidate, source checks, separate-runner build, pre-OIDC approval recheck).

Recovery and configuration (chunk 03-github.md:245-285): behind-main candidate requires Release Please refresh plus fresh preparation/CI and new approval; missing-approval follows the local-review checklist with **Refresh Release Readiness** (5-minute wait); merge group must equal the reviewed candidate tree; never move/delete release tags; keep `release` environment restricted to `main` without admin bypass, `openai-sdks` App confined to Release Please + snapshot writer, `pypi` environment `v*` tag restriction with trusted-publisher binding, and `RELEASE_AUTOMATION_ENABLED=true` only after App/tag/checks/publisher verification. Standalone `$release-candidate-prep <version>` is emergency-only and requires pausing Release Please, `RELEASE_AUTOMATION_ENABLED=false`, five-file manual candidate, exact merged source/version verification, and annotated tag creation (chunk 03-github.md:289-300).

## Dependency policy (`dependabot.yml`)

Verbatim cooldown comment (chunk 03-github.md:307-317): ordinary updates wait seven days matching `uv`'s `exclude-newer`; security updates bypass cooldown/schedule but need the repo-settings switch; urgent `uv`-blocked fixes need a `CONTRIBUTING.md` package-specific exception with advisory, fixed version, owner, mitigation, approval, expiry.

| Ecosystem | Directory | Schedule | Cooldown | Limit | Notes (chunk 03-github.md:320-361) |
|---|---|---|---|---|---|
| `uv` | `/` | weekly | `default-days: 7` | 5 | `versioning-strategy: increase`, `labels: ["dependencies"]` |
| `pip` | `/examples/realtime/twilio`, `/examples/realtime/twilio_sip` | weekly | `default-days: 7` | 5 | Outside root lockfile; unpinned requirements have no locked transitive inventory |
| `github-actions` | `/` | monthly | `default-days: 7` | 5 | Groups `codeql` + `codeql-security` on `github/codeql-action*`; init and analyze must share a version |

## Automation scripts (`.github/scripts/`)

Truncated in chunk: `check_optional_truthiness.py` (6833 more chars at chunk 03-github.md:717), `release_automation.py` (4576 more chars at chunk 03-github.md:1143), `run_integration_tests.py` (17137 more chars at chunk 03-github.md:1703), `update_rclone_pin.py` (2502 more chars at chunk 03-github.md:2522). Claims below cover only the visible excerpts; cut portions are not described.

- `check_optional_truthiness.py` (chunk 03-github.md:364-717): AST lint reporting `Violation(path, line, column, expression)` formatted as `{path}:{line}:{column}: optional object uses truthiness: {expression}` (chunk 03-github.md:383-394), tracking `X | None` payloads referencing locally defined simple classes or `collections.abc`/`typing.Callable` with shadowing-aware scope bindings (`_reference_bindings_for_scope`, `_optional_payload`, `_is_direct_optional_reference`) (chunk 03-github.md:520-556, 03-github.md:558-628).
- `detect-changes.sh mode [base_sha [head_sha]]` (chunk 03-github.md:726-728): defaults `mode=code`, `base_sha=${BASE_SHA:-}`, `head_sha=${HEAD_SHA:-}`; requires `GITHUB_OUTPUT` (chunk 03-github.md:730-733); `unknown_changes()` emits `run=false` for `docs-only`/`docs-deploy` else `run=true` (chunk 03-github.md:736-744); `docs-deploy` forces `run=true` when `uv.lock` or `.github/workflows/docs.yml` changed, else falls back to `docs-only` (chunk 03-github.md:789-797); `code` regex covers `.github/release/`, `src/`, `tests/`, `integration_tests/`, `examples/`, `docs/scripts/`, four `.agents/skills/` suites, eight named workflows, release-please configs, `pyproject.toml`, `uv.lock`, `Makefile`, `pyrightconfig.json` (chunk 03-github.md:801); `docs` covers `docs/|mkdocs.yml|uv.lock|.github/workflows/docs.yml` (chunk 03-github.md:804); `docs-only` covers `^(docs/|mkdocs\.yml$)` (chunk 03-github.md:787, 03-github.md:807).
- `release_automation.py` (chunk 03-github.md:828-1143): `REPO = "openai/openai-agents-python"`, `BRANCH = "release-please--branches--main"`, `CONTRACT = "tests/fixtures/released_api_contract.json"`, `FILES` = contract + `pyproject.toml` + `uv.lock` + `src/agents/version.py` + `.release-please-manifest.json` + `CHANGELOG.md` (chunk 03-github.md:844-854); `discover()` accepts only one open bot PR (`openai-sdks[bot]`/`github-actions[bot]`) whose merge-base equals main and whose files stay inside `FILES` (chunk 03-github.md:952-994); `write_contract()` validates `snapshot["baseline"] == f"v{version}"` and commits via GraphQL `createCommitOnBranch` with `expectedHeadOid` and `chore: freeze release API contract` (chunk 03-github.md:997-1035); `approved_local_review()` accepts only a `User` `APPROVED` review on the exact `head` whose first line is `Approve local release review {sha}` with non-empty body ≤60000 chars and `write`/`admin` permission (chunk 03-github.md:1038-1063); `published_review()`, `authorize_refresh()`, `refresh_readiness()` (5-minute wait, rerun PR-triggered `release-readiness.yml`) visible in part (chunk 03-github.md:1066-1138).
- `repo-skill-tests.md` (chunk 03-github.md:1146-1168): `make tests-repo-skills` via `uv run --no-project --python 3.11` (no SDK deps, no `tests/` collection); `--list` prints inventory; 159 tests across five modules:

| Skill | Module | Tests (chunk 03-github.md:1157-1163) |
|---|---|---|
| implementation-final-review | test_review_protocol.py | 77 |
| implementation-final-review | test_review_state.py | 43 |
| implementation-kickoff | test_validate_handoff.py | 12 |
| release-candidate-prep | test_prepare.py | 17 |
| sensitive-logging-audit | test_inventory.py | 10 |

- `run-asyncio-teardown-stability.sh [repeat_count=5]` (chunk 03-github.md:1170-1190): runs `uv run pytest -q tests/test_asyncio_progress.py tests/test_run_step_execution.py -k "test_asyncio_progress or cancel or post_invoke"` N times (chunk 03-github.md:1176-1188).
- `run_examples.sh <start|stop|status|logs|tail>` (chunk 03-github.md:1352-1379): `DEFAULT_UV_EXTRAS="litellm any-llm sqlalchemy redis blaxel modal runloop temporal"` overridable via `EXAMPLES_UV_EXTRAS` (chunk 03-github.md:1201-1216); `start [--background]` runs `uv run examples/run_examples.py --auto-mode --main-log --logs-dir` with `EXAMPLES_INTERACTIVE_MODE=auto`, `APPLY_PATCH_AUTO_APPROVE=1`, `AUTO_APPROVE_MCP=1`, `EXAMPLES_INCLUDE_INTERACTIVE=1`, `EXAMPLES_INCLUDE_SERVER=0`, `EXAMPLES_INCLUDE_AUDIO=0`, `EXAMPLES_INCLUDE_EXTERNAL=0` (chunk 03-github.md:1242-1291); PID file `.tmp/examples-auto-run.pid`, logs `.tmp/examples-start-logs` (chunk 03-github.md:1199-1200).
- `run_integration_tests.py` (chunk 03-github.md:1382-1703): `ROOT`, `WORKSPACE = ROOT/.tmp/integration-tests`, `DIST`, `RESULTS`, `TESTS = ROOT/integration_tests`, `TESTCONTAINERS_REQUIREMENT = "testcontainers==4.12.0"`, `EXTRAS = "any-llm,litellm,realtime,voice"` (chunk 03-github.md:1397-1405); credential classes `local-only` vs `live` with `PROFILE_CREDENTIAL_CLASSES` mapping `packaging`/`prospective-contract`/`prospective-platform`/`containers`/`security`/`mcp-v1`/`extras` to local-only and `core`/`providers`/`realtime`/`voice`/`hosted`/`full`/`release` (+`nightly`/`manual`) to live (chunk 03-github.md:1418-1437); CLI `parse_args`: `--profile` (choices `PROFILES`, default `full`), `--external-providers`, `--all`, with external-provider flags rejected outside `PROVIDER_PROFILES` (chunk 03-github.md:1443-1459); `prepare_profile_environment()` requires `OPENAI_API_KEY_SOURCE=service-account` for live profiles and strips `OPENAI_API_KEY` for local-only (chunk 03-github.md:1462-1520).
- `run_repo_skill_tests.py` (chunk 03-github.md:1706-1778): `test_environment()` keeps only `PATH/SYSTEMROOT/WINDIR/TMPDIR/TEMP/TMP/LANG/LC_ALL` plus `GIT_CONFIG_GLOBAL=os.devnull`, `GIT_CONFIG_NOSYSTEM=1`, `GIT_ALLOW_PROTOCOL=file`, `GIT_TERMINAL_PROMPT=0`, `UV_DEFAULT_INDEX=https://pypi.org/simple` (chunk 03-github.md:1721-1737); discovers `.agents/skills/*/scripts/test_*.py` plus `.github/scripts/test_run_repo_skill_tests.py`, runs each via `python -m unittest discover -s . -p <name> -v` from its own directory (chunk 03-github.md:1747-1768).
- `run_serial_tests.py` (chunk 03-github.md:1780-1844): collects `tests/**/*.py` matching `test_*.py`/`*_test.py` containing `pytest.mark.serial`, then `execv`s `pytest <files> -m <serial [and not review_optional]>` with `--exclude-review-optional` flag (chunk 03-github.md:1793-1839).
- `select-release-milestone.py --version --required-bump --repo --token` (chunk 03-github.md:1986-1996): `parse_version` accepts `v?MAJOR.MINOR[.PATCH]` (chunk 03-github.md:1865-1874); `classify_bump` returns `major`/`minor`/`patch` on first differing component (chunk 03-github.md:1896-1909); `parse_milestone_title` accepts only `X.Y.x` (chunk 03-github.md:1912-1919); `select_milestone` maps patch→first entry of current major, minor→second entry, major→first entry of next major (chunk 03-github.md:1938-1983).
- `test_run_repo_skill_tests.py` (chunk 03-github.md:2035-2180): six fixture-driven cases — sorted `--list` without execution, sibling-import isolation excluding `tests/`, failure propagation with later modules still running, import-failure propagation, empty-inventory failure, and credential-stripping plus `GIT_ALLOW_PROTOCOL=file` transport restriction (chunk 03-github.md:2080-2175).
- `update_rclone_pin.py` (chunk 03-github.md:2182-2522): `_RCLONE_RELEASES_API = "https://api.github.com/repos/rclone/rclone/releases"`, `_DEFAULT_COOLDOWN_DAYS = 7`, runtime pin `src/agents/extensions/sandbox/_rclone.py`, Docker pin `examples/sandbox/docker/Dockerfile.mount`, `BEGIN/END RCLONE RELEASE PIN` markers, `_RCLONE_ARCHES = ("386","amd64","arm","arm-v6","arm-v7","arm64")`, `_DOCKER_ARCHES = ("amd64","arm64")` (chunk 03-github.md:2200-2210); `fetch_pin(version=None, cooldown_days=7, now=...)` selects latest stable past-cooldown release or validates a pinned version, checks `SHA256SUMS` against GitHub digests (chunk 03-github.md:2445-2486).
- `update_released_api_contract.py --version X [--check|--output PATH]` (chunk 03-github.md:2555-2570): `--check` and `--output` mutually exclusive; `--version` must be semver-like without leading `v` and must equal `pyproject.toml project.version`; `--output` must not overwrite the released contract/policy fixtures (chunk 03-github.md:2595-2616); builds via `build_released_api_contract(baseline=f"v{version}", baseline_commit=_head_commit(), release_policy=policy)` and renders sorted `indent=2` JSON (chunk 03-github.md:2618-2634).
- `verify_release.py --repo --tag --expected-sha` (chunk 03-github.md:2716-2734): `verify_release()` requires 40-hex SHA, `v`-prefixed tag, `HEAD==expected`, `tag==expected`, `expected` ancestor of `origin/main`, and `tag == f"v{pyproject project.version}"` (chunk 03-github.md:2694-2713).

## CI and release workflows (`.github/workflows/`)

Truncated in chunk: `tests.yml` (7515 more chars at chunk 03-github.md:3714); only the visible prefix through `packaged-contract (3.14)` setup is described.

| Workflow | Trigger | Jobs / behavior (chunk citations) |
|---|---|---|
| `codeql.yml` | `push`/`pull_request` on `main`, `merge_group`, weekly `23 6 * * 2` Tue (chunk 03-github.md:2746-2754) | `analyze` matrix `language: [python, actions]`, `build-mode: none`, pinned `checkout@v7.0.1` + `codeql-action v4.38.2` (chunk 03-github.md:2759-2788) |
| `docs.yml` | `push` to `main` touching `docs/**`, `mkdocs.yml`, `uv.lock`, `docs.yml` (chunk 03-github.md:2796-2804) | `build_docs` gates on `detect-changes.sh docs-deploy`, `make sync` + `make build-docs`, uploads `site/` artifact; `deploy_docs` rsyncs to `gh-pages` with `.nojekyll` (chunk 03-github.md:2814-2888) |
| `issues.yml` | daily `30 1 * * *` (chunk 03-github.md:2894-2897) | `actions/stale`: issues stale 7d/close +3d on `question,needs-more-info`; PRs stale 10d/close +7d; `skip-stale` exempt (chunk 03-github.md:2906-2921) |
| `publish.yml` | `release: [published]` (chunk 03-github.md:2929-2932) | `checks` (dual checkouts `control`+`release-source`, `verify_release.py`, `verify-publication`, `make sync tests` × 3.10–3.14 + `typecheck`), `build` (`uv build` + artifact), `publish` (`pypi` env, OIDC revalidation, `gh-action-pypi-publish`), `release-notes` (`publish-notes`) (chunk 03-github.md:2941-3103) |
| `release-candidate.yml` | `workflow_run: [Release Please, Tests]` completed (chunk 03-github.md:3118-3121) | `discover` (`release_automation.py discover` → `candidate.json`), `contract` (`make sync` + `update-released-api-contract` + both contract checks), `update` (`release` env, App token `contents:write`, `write-contract`) (chunk 03-github.md:3137-3230) |
| `release-please.yml` | `push` to `main`, `workflow_dispatch` (chunk 03-github.md:3238-3242) | `release-pr` with `create-github-app-token` (`contents/pull-requests/issues: write`) + `googleapis/release-please-action#v5.0.0`, `skip-github-release` unless `RELEASE_AUTOMATION_ENABLED == 'true'` (chunk 03-github.md:3251-3276) |
| `release-readiness-refresh.yml` | `pull_request_review: [submitted, edited, dismissed]` (chunk 03-github.md:3282-3285) | `authorize` (sender `write`/`admin` check via `authorize-refresh`) → `refresh` (`actions:write`, `refresh-readiness` reruns current PR readiness) (chunk 03-github.md:3288-3331) |
| `release-readiness.yml` | `pull_request` → `main`, `merge_group` (chunk 03-github.md:3337-3342) | `readiness` runs `release_automation.py gate` only for the release-please branch or merge groups (chunk 03-github.md:3348-3366) |
| `repo-skills.yml` | `push`/`pull_request` touching `.agents/**`, `*repo_skill_tests.py`, `repo-skill-tests.md`, workflow, `Makefile`, plus dispatch (chunk 03-github.md:3374-3391) | `repo-skills`: `setup-uv` 0.11.14 / Python 3.11, `make tests-repo-skills` (chunk 03-github.md:3397-3412) |
| `tests.yml` (prefix visible) | `push` to `main`, all `pull_request`, `merge_group` (chunk 03-github.md:3420-3427) | `lint` (`format-check`+`lint`), `typecheck`, `mypy-win32` (`--platform win32`), `tests` matrix 3.10–3.14 (`coverage` + Chromium realtime demo + `tests-asyncio-stability` on 3.14; `containers`, `native-macos-sandbox` (`-m requires_native_macos_sandbox`), `mcp-v1-compat`, `packaged-contract (3.10/3.14)`, all gated on `detect-changes.sh code` (chunk 03-github.md:3436-3713) |

**Covers:** `.github/CODEOWNERS`, `.github/ISSUE_TEMPLATE/`, `.github/PULL_REQUEST_TEMPLATE/`, `.github/RELEASING.md`, `.github/dependabot.yml`, `.github/scripts/`, `.github/workflows/`
