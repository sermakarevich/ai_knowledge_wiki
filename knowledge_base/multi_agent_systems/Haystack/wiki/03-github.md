> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# .github
**In one sentence:** The `.github` component is Haystack's CI, release, docs, and community automation layer — issue/PR templates, CODEOWNERS, Dependabot, labeler rules, Python/shell utils, and ~30 GitHub Actions workflows.
## Key points
- Sets `@deepset-ai/open-source-engineering` as default code owner for `*` and routes `*.md` to `@deepset-ai/documentation` plus open-source-engineering (`.github/CODEOWNERS:15-18`).
- Runs Dependabot daily with 1-day cooldown for `github-actions`, `pip`, `npm` (`/docs-website`), and `docker` (`/docker`, `/.clusterfuzzlite`), grouping `github/codeql-action/*` updates (`.github/dependabot.yml:102-146`).
- Auto-labels PRs by changed paths (`1.x`, `proposal`, `topic:tests`, `topic:docker`, `topic:CI`, `topic:DX`, `topic:build/distribution`, `topic:security`, `topic:core`) (`.github/labeler.yml:153-190`).
- Ships `utils/` helpers that validate imports (`validate_module_imports`), checksum docstrings, convert `pyproject.toml` to requirements, sync/search docs, and drive version parsing plus release waiting/notification (`.github/utils/check_imports.py:235`, `.github/utils/docstrings_checksum.py:591`, `.github/utils/pyproject_to_requirements.py:1036`, `.github/utils/parse_validate_version.sh:673`).
- Gates changes through the `Tests` workflow chain (`format` → `check-imports` → `unit-tests` → `mypy` + integration jobs) plus slow, e2e, CodeQL, ClusterFuzzLite PR fuzzing, license, and API-reference checks (`.github/workflows/tests.yml:4251-4553`, `.github/workflows/slow.yml:4093-4180`, `.github/workflows/cflite_pr.yml:1389-1417`).
- Implements a staged release pipeline (`authorize` → `parse-validate-version` → `branch-off` → `create-release-tag` → `check-artifacts` → `bump-platform-repos` → `notify`) that validates `vMAJOR.MINOR.PATCH[-rcN]`, waits for PyPI/GitHub/Docker artifacts, opens platform bump PRs, and posts a Slack payload (`.github/workflows/release.yml:3630-3854`, `.github/utils/parse_validate_version.sh:679-806`, `.github/utils/prepare_release_notification.sh:830-916`).
- Manages contributor flow with CLA draft-gating (`cla-pending`, 1-hour grace, 5/10/14-day escalation), first-time single-PR limit, flood/duplicate warnings, `handled internally` footer+guard, linked-issue reviewer sync, and `P0-P3` priority mirroring (`.github/workflows/cla_draft_gate.yml:1528-1556`, `.github/workflows/first_pr_limit.yml:2352-2365`, `.github/workflows/pr_flood_guard.yml:3113-3132`, `.github/workflows/linked_issue_review.yml:2861-2890`, `.github/workflows/priority_label_sync.yml:3241-3261`).
---
## Root governance and automation config
`CODEOWNERS` is 15 lines and sets the review routing (`.github/CODEOWNERS:6-23`):
```
*                       @deepset-ai/open-source-engineering
*.md                    @deepset-ai/documentation @deepset-ai/open-source-engineering
docs-website/reference/
docs-website/reference_versioned_docs/
```
The last two paths carry the comment `Auto-synced API reference (no human reviewers needed, auto-approved by GitHub bot)` (`.github/CODEOWNERS:20-21`).

Dependabot schedule table (`.github/dependabot.yml:100-148`):

| `package-ecosystem` | `directory` | `schedule.interval` | Notes |
|---|---|---|---|
| `github-actions` | `/` | `daily` | Groups `github/codeql-action/*` as `codeql` |
| `pip` | `/` | `daily` | Root Python dependencies |
| `npm` | `/docs-website` | `daily` | Website JS dependencies |
| `docker` | `/docker` | `daily` | Digest-pinned `COPY --from` (`ghcr.io/astral-sh/uv`); `ARG`-routed `FROM` images and workflow `docker run` strings are bumped by hand |
| `docker` | `/.clusterfuzzlite` | `daily` | Digest-pinned OSS-Fuzz base-builder |

All five entries set `cooldown: default-days: 1` (`.github/dependabot.yml:106-146`).

Path-to-label mapping for the Labeler action (`.github/labeler.yml:153-190`):

| Label | `any-glob-to-any-file` |
|---|---|
| `1.x` | `base-branch: 'v1.x'` |
| `proposal` | `proposals/text/*` |
| `topic:tests` | `test/**/*`, `test/*` |
| `topic:docker` | `docker/*` |
| `topic:CI` | `.github/*`, `.github/**/*` |
| `topic:DX` | `CONTRIBUTING.md`, `.pre-commit-config.yaml`, `.gitignore` |
| `topic:build/distribution` | `pyproject.toml` |
| `topic:security` | `SECURITY.md` |
| `topic:core` | `haystack/core/**/*` |

The `Labeler` workflow itself runs on `pull_request_target` with `actions/labeler@v7.0.0` and `repo-token: "${{ secrets.GITHUB_TOKEN }}"` (`.github/workflows/labeler.yml:2764-2782`).

PR template requires (`.github/pull_request_template.md:194-221`):
```
### Related Issues
- fixes #issue-number
### Proposed Changes:
### How did you test it?
### Notes for the reviewer
### Checklist
- I have read the [contributors guidelines](...) and the [code of conduct](...).
- I have updated the related issue with new insights and changes.
- I have added unit tests and updated the docstrings.
- I've used one of the [conventional commit types](...) for my PR title: `fix:`, `feat:`, `build:`, `chore:`, `ci:`, `docs:`, `style:`, `refactor:`, `perf:`, `test:` and added `!` in case the PR includes breaking changes.
- I have documented my code.
- I have added a release note file, following the [contributors guidelines](...#release-notes).
- I have run [pre-commit hooks](...#setting-up-your-development-environment) and fixed any issue.
```

## Issue templates
Bug report front matter and sections (`.github/ISSUE_TEMPLATE/bug_report.md:28-58`):
```
---
name: Bug report
about: Errors you encountered
title: ''
labels: ''
assignees: ''
type: Bug
---
**Describe the bug** / **Error message** / **Expected behavior** / **Additional context**
**To Reproduce** / **FAQ Check** (`- [ ] Have you had a look at [our new FAQ page](https://docs.haystack.deepset.ai/docs/faq)?`)
**System:** (`OS:`, `Haystack version:`)
```
Feature request front matter and sections (`.github/ISSUE_TEMPLATE/feature_request.md:74-94`):
```
---
name: Feature request
about: Suggest an idea for this project
title: ''
labels: ''
assignees: ''
type: Feature
---
**Is your feature request related to a problem? Please describe.**
**Describe the solution you'd like** / **Describe alternatives you've considered** / **Additional context**
```
`config.yml` keeps blank issues enabled (`blank_issues_enabled: true`) and adds one contact link named `Something unclear? Just ask :)` pointing at `https://github.com/deepset-ai/haystack/discussions/new` (`.github/ISSUE_TEMPLATE/config.yml:64-68`).

## Utilities (`utils/`)
`check_imports.py` — import smoke test (`.github/utils/check_imports.py:235-310`):
```python
def validate_module_imports(root_dir: str, exclude_subdirs: list[str] | None = None) -> tuple[list, list]:
def main() -> None:
    exclude_subdirs = ["testing"]
    imported, failed = validate_module_imports(root_dir="haystack", exclude_subdirs=exclude_subdirs)
```
It inserts `root_dir` into `sys.path`, walks for `*.py`, skips `__pycache__`, imports packages via `__init__.py` and files via dotted `module_path.module_name`, and exits `1` when nothing imported or any import failed; invoked in CI as `hatch run python .github/utils/check_imports.py` (`.github/utils/check_imports.py:245-306`, `.github/workflows/tests.yml:4324-4325`).

`docstrings_checksum.py` — docstring-change detector (`.github/utils/docstrings_checksum.py:591-630`):
```python
def docstrings_checksum(python_files: Iterator[Path]) -> str:
    parser.add_argument("--root", help="Haystack root folder", required=True, type=Path)
    haystack_files = root.glob("haystack/**/*.py")
```
It parses each file with `ast`, collects `ast.get_docstring` from `AsyncFunctionDef`/`FunctionDef`/`ClassDef`/`Module`, sorts, and returns `hashlib.md5(str(docstrings).encode("utf-8")).hexdigest()` (`.github/utils/docstrings_checksum.py:591-615`).

`pyproject_to_requirements.py` — dependency resolver (`.github/utils/pyproject_to_requirements.py:1021-1073`):
```python
matcher = re.compile(r"farm-haystack\[(.+)\]")
parser.add_argument("pyproject_path")
parser.add_argument("--extra", default="")
def resolve(target: str, extras: dict, results: set) -> None:
def main(pyproject_path: Path, extra: str = "") -> None:
```
It loads `content["project"]["dependencies"]`, optionally resolves one `--extra` through `optional-dependencies` (expanding `farm-haystack[a,b]`), and prints sorted requirements; the license workflow runs `python .github/utils/pyproject_to_requirements.py pyproject.toml > requirements_direct.txt` (`.github/utils/pyproject_to_requirements.py:1036-1065`, `.github/workflows/license_compliance.yml:2821-2825`).

`create_unstable_docs_docusaurus.py` — branch-off docs (`.github/utils/create_unstable_docs_docusaurus.py:316-451`): takes required `-v/--new-version` matching `^[0-9]+\.[0-9]+$`, derives `target_unstable` (`2.20-unstable`) and `next_unstable` (`2.21-unstable`), copies `docs-website/docs` → `versioned_docs/version-<target_unstable>` (ignoring `AGENTS.md`) and `reference` → `reference_versioned_docs/version-<target_unstable>`, extracts sidebars via `node docs-website/scripts/extract_sidebar.mjs`, prepends to `versions.json`/`reference_versions.json`, relabels `docusaurus.config.js` to `next_unstable`, and adds `vercel.json` redirects for stable versions outside `MAX_TOTAL_VERSIONS` (`.github/utils/create_unstable_docs_docusaurus.py:340-451`).

`promote_unstable_docs_docusaurus.py` — release docs promotion (`.github/utils/promote_unstable_docs_docusaurus.py:922-1015`): takes required `-v/--version`, aborts if the stable version exists or the `-unstable` source is missing, `shutil.move`s the four `version-<unstable>` docs/reference/sidebar entries to `version-<stable>`, swaps the name in both `versions.json` files, and replaces `lastVersion: '<previous_stable>'` with the target in `docusaurus.config.js` (`.github/utils/promote_unstable_docs_docusaurus.py:942-1015`).

`docs_search_sync.py` — search-index sync (`.github/utils/docs_search_sync.py:457-579`): `collect_docs_files(version: int)` reads built HTML under `docs-website/build/{docs,reference}`, skips versioned dirs matching `\d+\.\d+(-unstable)?|next`, names each file `{parent}.html` with `meta: {type, version}`; `delete_files` calls `DELETE .../workspaces/{workspace}/files`; `__main__` stamps `version = time.time_ns()`, uploads with `WriteMode.OVERWRITE`, then deletes `version lt '<version>'` files unless more than `MAX_DELETIONS_SAFETY_LIMIT = 20` are found (`.github/utils/docs_search_sync.py:483-579`).

| Shell util | Usage / inputs | Outputs |
|---|---|---|
| `parse_validate_version.sh` (`.github/utils/parse_validate_version.sh:637-806`) | `./parse_validate_version.sh <version>`; accepts `vMAJOR.MINOR.PATCH` or `vMAJOR.MINOR.PATCH-rcN`, rejects `rc0` releases, checks tag/branch/previous-RC existence and `VERSION.txt` | `version`, `major_minor`, `release_branch` (`vX.Y.x`), `is_rc`, `is_first_rc` to `$GITHUB_OUTPUT` |
| `prepare_release_notification.sh` (`.github/utils/prepare_release_notification.sh:812-916`) | Requires `VERSION, RUN_URL, HAS_FAILURE, GH_TOKEN, GITHUB_REPOSITORY`; optional `IS_RC, IS_FIRST_RC, MAJOR_MINOR, GITHUB_URL, PYPI_URL, DOCKER_URL`, platform PR URLs/results | `slack_payload.json` via `write_payload()` with mrkdwn `:red_circle:`/`:white_check_mark:` plus artifacts, Tests run, platform PRs, docs-promotion and website-notes hints |
| `wait_for_platform_pr.sh` (`.github/utils/wait_for_platform_pr.sh:1079-1124`) | `./wait_for_platform_pr.sh <repo> <version>`; requires `GH_TOKEN`; defaults `MAX_ATTEMPTS=30`, `SLEEP_SECONDS=10` (5 min); polls branch `bump/hs<version>` | `pr_url` to `$GITHUB_OUTPUT` |
| `wait_for_workflows.sh` (`.github/utils/wait_for_workflows.sh:1131-1211`) | `./wait_for_workflows.sh <tag> <workflow_name1> [...]`; requires `GH_TOKEN`, `GITHUB_REPOSITORY`; defaults `MAX_ATTEMPTS=40`, `SLEEP_SECONDS=30` (20 min) | Exits `0` only when each named run on the tag SHA reaches `status == completed` with `conclusion == success` |

## Workflows (`workflows/`) — quality gates
`tests.yml` (`Tests`) always reaches the `tests-completed`/`Mark tests as completed` job for branch protection; real work runs on `workflow_dispatch`, pushes to `main`/`v[0-9].*[0-9].x` (ignoring `docs-website/**`, `**/*.md`, `images/**`), or PRs touching `haystack/**/*.py`, `test/**/*.py`, `pyproject.toml`, `.github/utils/*.py`, `scripts/*.py` (`.github/workflows/tests.yml:4211-4277`). Job chain: `check-if-changed` (`dorny/paths-filter`) → `format` (`hatch run fmt-check`, hawkeye license-header check) → `check-imports` + `unit-tests` (matrix `ubuntu/windows/macos`, `hatch run test:unit`, coverage comment thresholds `MINIMUM_GREEN: 90`, `MINIMUM_ORANGE: 60`) → `mypy` (`3.12`, `hatch run test:types`) + three `integration-only-fast` OS jobs → `tests-completed` (`.github/workflows/tests.yml:4252-4553`).

| Workflow | Trigger / scope | What it does |
|---|---|---|
| `slow.yml` (`.github/workflows/slow.yml:4054-4180`) | `workflow_dispatch`, nightly, `v[0-9].*[0-9].x` pushes, PRs with `run-slow-tests` label or changes to `sas_evaluator.py`/`openai_image_generator.py` + tests | `hatch run test:integration-only-slow` on 3 OSes; always-run `slow-integration-tests-completed` satisfies branch protection |
| `e2e.yml` (`.github/workflows/e2e.yml:2298-2347`) | `workflow_dispatch`, nightly `0 0 * * *`, PRs touching `e2e/**/*.py` | `hatch run test:e2e` with `PYTHON_VERSION: "3.10"`, `HATCH_VERSION: "1.16.5"` |
| `codeql.yml` (`.github/workflows/codeql.yml:1775-1838`) | `push`/`pull_request` on `main` touching `**/*.py`, plus `workflow_dispatch`; `concurrency: codeql-${{ github.ref }}` | `github/codeql-action/init` + `analyze` for `language: python`, `build-mode: none` |
| `cflite_pr.yml` (`.github/workflows/cflite_pr.yml:1360-1417`) | PRs touching `core/pipeline/**`, `core/serialization.py`, `core/errors.py`, `marshal/**`, `dataclasses/**`, `utils/filters.py`, `test/fuzz/**`, `.clusterfuzzlite/**` | `build_fuzzers` + `run_fuzzers` (`language: python`, `sanitizer: address`, `fuzz-seconds: 120`, `mode: code-change`, `output-sarif: false`) |
| `scorecard.yml` (`.github/workflows/scorecard.yml:4003-4050`) | Weekly `32 6 * * 1` + `branch_protection_rule` | `ossf/scorecard-action@v2.4.4` with `publish_results: true`, uploads `results.sarif` |
| `license_compliance.yml` (`.github/workflows/license_compliance.yml:2788-2856`) | PRs touching `**/pyproject.toml`, plus daily cron | Converts to requirements, runs `pilosus/action-pip-license-checker` with `fail: "Copyleft,Other,Error"`, `exclude: "(?i)^(tqdm\|typing_extensions).*"`, forwards to FOSSA |
| `check_api_ref.yml` (`.github/workflows/check_api_ref.yml:1422-1521`) | PRs touching `haystack/**/*.py`, `pydoc/*.yml` | Compares `docstrings_checksum` base-vs-HEAD (worktree at `HEAD^1`); on change runs `hatch run docs` and `docusaurus-mdx-checker@3.0.0` with `NODE_OPTIONS="--conditions=require"` |
| `coverage_comment.yml` (`.github/workflows/coverage_comment.yml:1843-1867`) | `workflow_run: ["Tests"]` completed | Posts coverage via `py-cov-action/python-coverage-comment-action@v4.5` with `MINIMUM_GREEN: 90`, `MINIMUM_ORANGE: 60` |
| `workflows_linting.yml` (`.github/workflows/workflows_linting.yml:4672-4702`) | PRs touching `.github/workflows/**` | Installs `actionlint@v1.7.12` via Go `>=1.24.0`, runs `actionlint` with `SHELLCHECK_OPTS: --exclude=SC2102` |

## Workflows — docs
| Workflow | Trigger | Effect |
|---|---|---|
| `docusaurus_sync.yml` (`.github/workflows/docusaurus_sync.yml:2227-2293`) | `workflow_dispatch`, pushes to `main` touching `pydoc/**`, `haystack/**` | `hatch run docs`, `rsync -av --delete` `tmp_api_reference/` → `docs-website/reference/haystack-api`, opens `sync-docusaurus-api-reference` PR with `HAYSTACK_BOT_TOKEN` |
| `auto_approve_api_ref_sync.yml` (`.github/workflows/auto_approve_api_ref_sync.yml:1217-1251`) | PRs to `main` touching `docs-website/reference/**` | If author is `HaystackBot` from branch `sync-docusaurus-api-reference*` in-repo, `gh pr review --approve` + `gh pr merge --squash --auto` |
| `docstring_labeler.yml` + `docstring_labeler_apply.yml` (`.github/workflows/docstring_labeler.yml:2105-2175`, `.github/workflows/docstring_labeler_apply.yml:2180-2222`) | Untrusted `pull_request` on `haystack/**/*.py`, then `workflow_run` | Computes base/HEAD checksums into `result/{pr_number,should_label}` artifact, then privileged run adds `type:documentation`; split avoids pwn-requests |
| `docs_search_sync.yml` (`.github/workflows/docs_search_sync.yml:2040-2100`) | Nightly `0 1 * * *`, `workflow_dispatch`; `concurrency: docs-search-sync` | Builds Docusaurus (`node 22`, `python 3.12`), installs `deepset-cloud-sdk`, runs `python ./.github/utils/docs_search_sync.py` |
| `docs-website-test-docs-snippets.yml` (`.github/workflows/docs-website-test-docs-snippets.yml:1965-2035`) | Daily `17 3 * * *`, `workflow_dispatch` (`haystack_version`, default `main`) | `hatch run docs`, then `python docs-website/scripts/test_python_snippets.py --verbose tmp_api_reference/` |
| `update-platform-components.yml` (`.github/workflows/update-platform-components.yml:4558-4668`) | Daily `0 2 * * *`, `workflow_dispatch` | Regenerates `docs-website/docs/overview/platform-components.mdx` via `scripts/generate_platform_components_table.py --haystack-src --integrations-src --schema --output`, opens `chore/update-platform-components` PR labeled `documentation`, `ignore-for-release-notes` |
| `promote_unstable_docs.yml` (`.github/workflows/promote_unstable_docs.yml:3428-3494`) | Tags `v[0-9]+.[0-9]+.0` excluding `v1.*` | Derives `major.minor` from `VERSION.txt` (`MINOR-1`), runs `promote_unstable_docs_docusaurus.py --version`, opens `promote-unstable-docs-<X.Y>` PR |
| `push_release_notes_to_website.yml` (`.github/workflows/push_release_notes_to_website.yml:3498-3564`) | `workflow_dispatch` input `version` (`vX.Y.Z`) | Fetches `gh release view` body/date from `deepset-ai/haystack`, writes `content/release-notes/<X.Y.Z>.md` with front matter in `haystack-home`, opens PR |

## Workflows — releases
`release.yml` input is `version` (`e.g., v2.99.0-rc1 or v2.99.0`), single-flight via `concurrency: group: release` (`.github/workflows/release.yml:3611-3628`). Jobs: `authorize` (requires `admin|maintain` role via collaborators permission API) → `parse-validate-version` (`.github/utils/parse_validate_version.sh "$VERSION"`) → `branch-off` (reuses `branch_off.yml`, only when `is_first_rc == 'true'`) → `create-release-tag` (bumps `VERSION.txt`, commits `bump version to $VERSION`, tags `v$VERSION` with `HAYSTACK_BOT_TOKEN`) → `check-artifacts` (`.github/utils/wait_for_workflows.sh` for `Project release on PyPi`, `Project release on Github`, `Docker image release`, then curls GitHub/PyPI/DockerHub URLs) → `bump-platform-repos` (dispatches `update-haystack-version.yaml`/`update-package-version.yaml` in `dc-pipeline-templates`, `deepset-cloud-custom-nodes`, `haystack-runtime`, waits via `wait_for_platform_pr.sh`) → `notify` (`.github/utils/prepare_release_notification.sh` + `slackapi/slack-github-action`) (`.github/workflows/release.yml:3630-3854`).
`branch_off.yml` is a reusable `workflow_call` outputting `bump_version_pr_url`: cuts `v<current_major_minor>.x` from `main`, tags next `*-rc0`, bumps `VERSION.txt` to next `rc0`, runs `create_unstable_docs_docusaurus.py --new-version`, and opens `bump-version` PR adding `VERSION.txt` + `docs-website` labeled `ignore-for-release-notes` (`.github/workflows/branch_off.yml:1256-1355`).

| Release workflow | Tag filter | Artifact / notes |
|---|---|---|
| `pypi_release.yml` (`.github/workflows/pypi_release.yml:3568-3607`) | `v[0-9]+.[0-9]+.[0-9]+*` excluding `*-rc0` | `hatch build`, `pypa/gh-action-pypi-publish@v1.14.2` (`environment: pypi`, `id-token: write`) |
| `github_release.yml` (`.github/workflows/github_release.yml:2470-2574`) | Same filter, `workflow_dispatch` supported | Deletes next-minor `-rc0` tag locally, `reno report --earliest-version v<release>-rc1`, pandoc `rst→gfm`, appends `@contributors` for `.0` releases, `ncipollo/release-action@v1.21.0` with `prerelease` when suffix present |
| `docker_release.yml` (`.github/workflows/docker_release.yml:1872-1960`) | Same tag glob plus `main` pushes touching `docker/**`, `haystack/**`, `pyproject.toml`, `VERSION.txt` | `docker/bake-action` target `base` (`IMAGE_TAG_SUFFIX`/`HAYSTACK_VERSION`), then `docker run` checks `haystack.version.__version__` on `amd64`/`arm64` against `VERSION.txt` |
| `nightly_testpypi_release.yml` (`.github/workflows/nightly_testpypi_release.yml:3056-3108`) | Nightly `0 0 * * *` from `main` | Strips `-rcN` from `VERSION.txt`, appends `.devYYYYMMDDHHMMSS`, `hatch build`, publishes to PyPI |
| `release_notes.yml` / `release_notes_skipper.yml` (`.github/workflows/release_notes.yml:3858-3948`, `.github/workflows/release_notes_skipper.yml:3952-3979`) | PRs touching `**.py`/`pyproject.toml` vs. everything else | Requires `releasenotes/notes/*.yaml` (via `tj-actions/changed-files`) unless labeled `ignore-for-release-notes` or commits are only `ci:/docs:/test:`; lints with `reno lint` and rejects Markdown `` ``` ``/`` ` `` in favor of RST |

## Workflows — community and triage
`cla_draft_gate.yml` (500 lines; body truncated in chunk after the `restore()` preamble — chunk notes `... (truncated, 12755 more characters)` at `03-github.md:1769`, so escalation/close logic below that point is not covered here): scheduled `17,47 * * * *` plus `status` (`license/cla` → `success`) and `workflow_dispatch`; 1-hour grace (`GRACE_MS`), `cla-pending` label, `skip-cla-reminder` opt-out, hidden `<!-- cla-draft-gate ... -->` reviewer marker, `convertPullRequestToDraft`/`markPullRequestReadyForReview` via `HAYSTACK_BOT_TOKEN`, and linked-issue release back to `backlog`/`new` by `P0-P3` triage state (`.github/workflows/cla_draft_gate.yml:1528-1609`, `.github/workflows/cla_draft_gate.yml:1660-1768`).
`first_pr_limit.yml`: on `pull_request_target` `opened`/`reopened`, caps first-time contributors (no merged/approved PR, non-bot, non-team by permission, without `skip-pr-limit`) at `MAX_OPEN_PRS_FIRST_TIME = 1`, keeping the oldest open PR and closing the rest with `<!-- first-pr-limit -->` (`.github/workflows/first_pr_limit.yml:2352-2466`).
`pr_flood_guard.yml`: on `pull_request_target` `opened`, warns (never executes PR code) when the same issue is already addressed by another open PR or the author exceeds `MAX_OPEN_PRS = 2`, posting `<!-- pr-flood-guard -->` (`.github/workflows/pr_flood_guard.yml:3113-3236`).
`handled_internally_footer.yml` / `handled_internally_pr_guard.yml`: on `issues labeled/unlabeled` for `handled internally`, appends/removes a `<!-- handled-internally -->` footer (`isn't open for external contributions`); on `pull_request_target opened/reopened/edited`, closes non-team PRs whose `closingIssuesReferences` carry that label/footer (`.github/workflows/handled_internally_footer.yml:2578-2650`, `.github/workflows/handled_internally_pr_guard.yml:2655-2760`).
`linked_issue_review.yml`: on `pull_request_target opened/ready_for_review/review_requested` (skips drafts/bots), assigns requested reviewers to unassigned same-repo `closingIssuesReferences` and moves them to `:eyes: In review` in org project `deepset-ai/5` via `GH_PROJECT_PAT` (`.github/workflows/linked_issue_review.yml:2861-3051`).
`priority_label_sync.yml`: mirrors the highest linked-issue priority (`PRIORITIES = ["P0","P1","P2","P3"]`, `WORKFLOW_ACTOR = "github-actions"`) onto the PR across `pull_request_target`, `issues`, hourly/daily sweep (`0 5 * * *`), preserving hand-set labels (`.github/workflows/priority_label_sync.yml:3241-3400`).
`project.yml`: on `issues opened`, adds the issue to `https://github.com/orgs/deepset-ai/projects/5` via `actions/add-to-project@v2.0.0` + `GH_PROJECT_PAT` (`.github/workflows/project.yml:3404-3424`). `stale.yml` (`Stalebot`, daily `30 1 * * *`): marks `proposal,information-needed` issues stale after 30 days, closes after 10 (`.github/workflows/stale.yml:4184-4206`).

**Covers:** `.github/CODEOWNERS`, `.github/ISSUE_TEMPLATE/`, `.github/dependabot.yml`, `.github/labeler.yml`, `.github/pull_request_template.md`, `.github/utils/`, `.github/workflows/`
