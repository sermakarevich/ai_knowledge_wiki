[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# .github
**In one sentence:** The `.github` component defines all GitHub-side automation for google/adk-python — issue/PR templates, license-lint config, release-please versioning state, Node helper scripts, and scheduled/event-driven CI and release workflows.
## Key points
- Issue intake is standardized by two templates: `bug_report.md` requires Describe the Bug, Steps to Reproduce, Expected/Observed Behavior, Environment Details (`ADK Library Version`, Desktop OS, Python Version) and Model Information (`LiteLLM`, model name), while `feature_request.md` requires problem statement, desired solution, impact, and willingness to contribute (`.github/ISSUE_TEMPLATE/bug_report.md:11-41`, `.github/ISSUE_TEMPLATE/feature_request.md:21-38`).
- Pull requests must follow `pull_request_template.md`, which requires a linked issue (`Closes:`/`Related:`) or Problem/Solution description, a Testing Plan with unit-test and manual E2E checklists, and a self-review checklist including CONTRIBUTING.md, comments, tests, and downstream merges (`.github/pull_request_template.md:1-48`).
- Versioning state is split across two tracks: `release-please-config.json` + `.release-please-manifest.json` (`".": "2.11.0"`) for main/stable and `release-please-config-v1.json` + `.release-please-manifest-v1.json` (`".": "2.0.0-alpha.1"`) for v1 pre-releases, both with `release-type: python`, `package-name: google-adk`, `include-component-in-tag: false`, `skip-github-release: true` (`.github/release-please-config.json:3-9`, `.github/release-please-config-v1.json:3-12`, `.github/.release-please-manifest.json:1-3`, `.github/.release-please-manifest-v1.json:1-3`).
- License linting is configured by `header-checker-lint.yml`, which allows holders `Google LLC`, licenses `Apache-2.0`/`MIT`/`BSD-3`, checks extensions `ts, js, java, py, yaml, yml`, and ignores `src/google/adk/cli/browser/**` (`.github/header-checker-lint.yml:14-29`).
- `scripts/constant.js` centralizes automation constants (`GLOBALS.LABELS` with 16 labels such as `bug`, `core`, `tools`, `agent engine`; `GLOBALS.STATE.CLOSED`; `MODULE.CSAT` with `YES`/`NO`, Google Forms `BASE_URL`, `SATISFACTION_PARAM`, `ISSUEID_PARAM`, `MSG`), and `scripts/csat.js` posts the CSAT survey comment only on `completed` closures with a matching label, skipping `stale` and bot closures and skipping when the survey was already posted (`.github/scripts/constant.js:1-36`, `.github/scripts/csat.js:27-96`).
- `workflows/continuous-integration.yml` runs on `push`/`pull_request` to `main, v1, release/**` for `**.py`/`pyproject.toml`/tests changes with jobs `lint` (pre-commit), `type-check` (mypy baseline-vs-PR diff on Python 3.11–3.13), `unit-test` (pytest on 3.11–3.14) plus dual-version re-runs `unit-test-a2a-v0-3` and `unit-test-mcp-v2`; `workflows/block-merge.yml` fails every PR to `main` so maintainers land via Copybara, and `workflows/copybara-pr-handler.yml` closes imported PRs with a `merged` label on push to `main` (`.github/workflows/continuous-integration.yml:1-70`, `.github/workflows/block-merge.yml:1-21`, `.github/workflows/copybara-pr-handler.yml:1-20`).
- Community and release operations are agent-driven workflows gated on `github.repository == 'google/adk-python'`: `pr-triage.yml` (`pull_request_target: opened, reopened, ready_for_review`), `discussion_answering.yml` (Q&A discussions / `@adk-bot` mentions), `issue-maintenance.yml` (daily `0 6 * * *` spam sweep + stale audit), `csat.yml` (closed issues), `analyze-releases-for-adk-docs-updates.yml` (on release published), `upload-adk-docs-to-vertex-ai-search.yml` (daily `00 16 * * *`), and the five-stage release chain `release-cut.yml` → `release-artifact-check.yml` → `release-cherry-pick.yml` → `release-finalize.yml` → `release-publish.yml` plus `release-update-adk-web.yaml` (`.github/workflows/pr-triage.yml:1-14`, `.github/workflows/issue-maintenance.yml:12-28`, `.github/workflows/release-cut.yml:1-24`, `.github/workflows/release-publish.yml:1-18`).
---
## Issue and PR templates
Files: `.github/ISSUE_TEMPLATE/bug_report.md` (76 lines), `.github/ISSUE_TEMPLATE/feature_request.md` (49 lines), `.github/pull_request_template.md` (53 lines).

Bug report required section (verbatim headers):

```
## 🔴 Required Information
**Describe the Bug:**
**Steps to Reproduce:**
**Expected Behavior:**
**Observed Behavior:**
**Environment Details:**
 - ADK Library Version (pip show google-adk):
 - Desktop OS:** [e.g., macOS, Linux, Windows]
 - Python Version (python -V):
**Model Information:**
 - Are you using LiteLLM: Yes/No
 - Which model is being used: (e.g., gemini-3.1-pro-preview)
```

Bug report optional section:

```
## 🟡 Optional Information
**Regression:**
**Logs:**
**Screenshots / Video:**
**Additional Context:**
**Minimal Reproduction Code:**
**How often has this issue occurred?:**
 - Always (100%) / Often (50%+) / Intermittently (<50%) / Once / Rare
```

Feature request required fields:

| Field | Prompt |
|---|---|
| Problem | `Is your feature request related to a specific problem?` |
| Solution | `Describe the Solution You'd Like` (inputs/outputs for API changes) |
| Impact | `Impact on your work` + timeline if critical |
| Contribution | `Willingness to contribute` (Yes/No) |

Recommended fields: `Describe Alternatives You've Considered`, `Proposed API / Implementation` (pseudo-code), `Additional Context`. Header links the contribution guide at `https://adk.dev/community/contributing-guide/`.

PR template structure:

```
**Please ensure you have read the [contribution guide](...) before creating a pull request.**
### Link to Issue or Description of Change
- Closes: #_issue_number_ / Related: #_issue_number_
- Problem: / Solution:
### Testing Plan
**Unit Tests:** [ ] added/updated; [ ] pass locally (pytest summary)
**Manual End-to-End (E2E) Tests:** setup + logs/screenshots
### Checklist
- [ ] read CONTRIBUTING.md, self-review, comments, tests, local pass, manual E2E, downstream merges
### Additional context
```

## Release-please config and manifests
Files: `.github/release-please-config.json` (62 lines), `.github/release-please-config-v1.json` (65 lines), `.github/.release-please-manifest.json` (4 lines), `.github/.release-please-manifest-v1.json` (4 lines).

Manifests (verbatim):

```json
{ ".": "2.11.0" }
```

```json
{ ".": "2.0.0-alpha.1" }
```

Shared package config:

| Key | Stable (`release-please-config.json`) | v1 (`release-please-config-v1.json`) |
|---|---|---|
| `release-type` | `python` | `python` |
| `package-name` | `google-adk` | `google-adk` |
| `include-component-in-tag` | `false` | `false` |
| `skip-github-release` | `true` | `true` |
| `changelog-path` | `CHANGELOG.md` | `CHANGELOG-v2.md` |
| `versioning` / `prerelease` / `prerelease-type` | absent | `prerelease` / `true` / `alpha` |
| `last-release-sha` | `731ea30ecb63ea54ea1b51a81635b3016e9c8f55` | `4af7cbb5c8319208337e18b0a6bc55288b51b0b1` |

Changelog sections (both files, verbatim mapping):

| `type` | `section` | `hidden` |
|---|---|---|
| `feat` | `Features` | no |
| `fix` | `Bug Fixes` | no |
| `perf` | `Performance Improvements` | no |
| `refactor` | `Code Refactoring` | true |
| `docs` | `Documentation` | no |
| `test` | `Tests` | true |
| `build` | `Build System` | true |
| `ci` | `CI/CD` | true |
| `style` | `Styles` | true |
| `chore` | `Miscellaneous Chores` | true |

## License lint config
File: `.github/header-checker-lint.yml` (29 lines, verbatim):

```yaml
allowedCopyrightHolders:
  - 'Google LLC'
allowedLicenses:
  - 'Apache-2.0'
  - 'MIT'
  - 'BSD-3'
sourceFileExtensions:
  - 'ts'
  - 'js'
  - 'java'
  - 'py'
  - 'yaml'
  - 'yml'
ignoreFiles:
  - 'src/google/adk/cli/browser/**'
```

## Automation scripts
Files: `.github/scripts/constant.js` (53 lines), `.github/scripts/csat.js` (96 lines).

`constant.js` (verbatim core):

```js
let CONSTANT_VALUES = {
  GLOBALS: {
    LABELS: {
      BUG: 'bug', CORE: 'core', TOOLS: 'tools',
      SERVICES: 'services', MODELS: 'models', MCP: 'mcp',
      AUTH: 'auth', LIVE: 'live', DOCUMENTATION: 'documentation',
      GOOD_FIRST_ISSUE: 'good first issue', AGENT_ENGINE: 'agent engine',
      BQ: 'bq', EVAL: 'eval', TRACING: 'tracing',
      WEB: 'web', WORKFLOW: 'workflow'
    },
    STATE: { CLOSED: 'closed' }
  },
  MODULE: {
    CSAT: {
      YES: 'Yes', NO: 'No',
      BASE_URL: 'https://docs.google.com/forms/d/e/1FAIpQLScgyeKPxUlq4kgNuI7g9_iXkQKlzT6ZvGA656x5HpbUpYjOsg/viewform?usp=pp_url&',
      SATISFACTION_PARAM: 'entry.817493361=',
      ISSUEID_PARAM: '&entry.1977942008=',
      MSG: 'Are you satisfied with the resolution of your issue?',
    }
  }
};
module.exports = CONSTANT_VALUES;
```

`csat.js` behavior (`module.exports = async ({ github, context })`):
- Early return unless `issue.state_reason === 'completed'`.
- Skips `stale`-labeled issues and closures by `adk-bot` / `*[bot]`.
- Matches issue labels case-insensitively against all `GLOBALS.LABELS` values via substring `includes`.
- Deduplicates by paginating `github.rest.issues.listComments` (`per_page: 100`) and returning if any comment body includes `MSG`.
- Posts `MSG` plus Yes/No anchor links built as `BASE_URL + SATISFACTION_PARAM + YES|NO + ISSUEID_PARAM + encodeURIComponent(issue.html_url)` via `github.rest.issues.createComment`.

## Continuous integration and merge gating
Files: `.github/workflows/continuous-integration.yml` (346 lines; truncated in chunk), `.github/workflows/block-merge.yml` (35 lines), `.github/workflows/copybara-pr-handler.yml` (171 lines).

CI triggers:

```yaml
on:
  push:
    branches: [main, v1, 'release/**']
  pull_request:
    branches: [main, v1, 'release/**']
# path filter (both events): '**.py', '.pre-commit-config.yaml', 'pyproject.toml', 'tests/**'
```

| Job | Runner / matrix | What it does |
|---|---|---|
| `lint` | ubuntu-latest | `actions/checkout` with `fetch-depth: 0`, `astral-sh/setup-uv`, `pre-commit/action`; skips `check-new-py-prefix` hook on `push` (`SKIP: ${{ github.event_name == 'push' && 'check-new-py-prefix' \|\| '' }}`) |
| `type-check` | Python `['3.11','3.12','3.13']` | Generates mypy baseline on `github.base_ref \|\| github.ref_name`, re-runs on PR SHA, diffs with `comm -13 baseline_errors.txt pr_errors.txt`; fails on new errors |
| `unit-test` | Python `["3.11","3.12","3.13","3.14"]`, 10 min | `uv sync --extra test`, `uv run pytest tests/unittests -n auto`, annotates first 10 `FAILED`/`ERROR` lines |
| `unit-test-a2a-v0-3` | same matrix | Reinstalls `a2a-sdk>=0.3.4,<0.4`, runs `tests/unittests/a2a` + `test_agent_registry.py` |
| `unit-test-mcp-v2` | same matrix | Reinstalls `mcp` 2.x, re-runs MCP tests |

Shared env: `SKIP_PACKAGE_FLAGS: --no-install-package lancedb` with comment that `crewai[tools]` 0.38.0 shipped no Linux x86_64 wheel. Mypy/unit jobs set `UV_EXCLUDE_NEWER` to one hour ago to avoid mid-upload wheel resolution failures.

`block-merge.yml` (verbatim intent):

```yaml
name: Do Not Merge on GitHub
on:
  pull_request:
    branches: [main]
    types: [opened, reopened, synchronize]
jobs:
  block-merge:
    name: maintainers will submit via Copybara
    steps:
      - run: |
          echo "::error title=GitHub merge is disabled::Do NOT merge this pull request on GitHub. A maintainer will land the change internally, and Copybara will sync it back to this repository automatically."
          exit 1
```

`copybara-pr-handler.yml`: on `push` to `main` (plus manual `workflow_dispatch` with `pr_number`/`commit_sha`), detects Copybara commits (`Copybara-Service`, `genai-sdk-bot@google.com`, `GitOrigin-RevId:`/`PiperOrigin-RevId:`, or `Merges?: (https://github.com/google/adk-python/pull/|#)(\d+)`), then comments `Thank you @author ... imported and merged via Copybara in commit <sha>`, adds `merged` label, and closes the PR if still open (skips already-`merged`-labeled PRs).

## Triage, discussion, and maintenance agents
Files: `.github/workflows/pr-triage.yml` (82 lines), `.github/workflows/discussion_answering.yml` (76 lines), `.github/workflows/issue-maintenance.yml` (105 lines), `.github/workflows/csat.yml` (50 lines), `.github/workflows/analyze-releases-for-adk-docs-updates.yml` (111 lines), `.github/workflows/upload-adk-docs-to-vertex-ai-search.yml` (72 lines).

| Workflow | Trigger | Agent entrypoint |
|---|---|---|
| `pr-triage.yml` | `pull_request_target: [opened, reopened, ready_for_review]` + `workflow_dispatch(pr_number, pr_count='10')`; concurrency `pr-triage-<number\|run_id>` | `python -m adk_pr_triaging_agent.main` with `PULL_REQUEST_NUMBER`, `PR_COUNT_TO_PROCESS`, `INTERACTIVE: ${{ vars.PR_TRIAGE_INTERACTIVE }}` |
| `discussion_answering.yml` | `discussion: [created]`, `discussion_comment: [created]`; only Q&A category or `@adk-bot` mentions (not from `adk-bot`) | `python -m adk_answering_agent.main --discussion_number "$DISCUSSION_NUMBER"` with `LLM_MODEL_NAME: gemini-2.5-flash`, Vertex AI + discoveryengine datastore IDs |
| `issue-maintenance.yml` | cron `0 6 * * *` + `workflow_dispatch(run_spam_monitor=true, full_scan=false, run_stale_auditor=true)` | `python -m adk_issue_monitoring_agent.main` (`INITIAL_FULL_SCAN`) and `python -m adk_stale_agent.main`; `LLM_MODEL_NAME: gemini-3.5-flash`, `CONCURRENCY_LIMIT: 3` |
| `csat.yml` | `issues: [closed]`; guards: repo match, `state_reason == completed`, no `stale` label, sender not `adk-bot`/`[bot]`; concurrency per issue number | `require('./.github/scripts/csat.js')` via `actions/github-script` |
| `analyze-releases-for-adk-docs-updates.yml` | `release: [published]` + `workflow_dispatch(resume=false, start_tag, end_tag)` | `python -m adk_documentation.adk_release_analyzer.main [--resume] [--start-tag] [--end-tag]` with `DOC_OWNER/CODE_OWNER: google`, `DOC_REPO: adk-docs`, `CODE_REPO: adk-python`, session-DB cache |
| `upload-adk-docs-to-vertex-ai-search.yml` | cron `00 16 * * *` + `workflow_dispatch` | `python -m adk_answering_agent.upload_docs_to_vertex_ai_search` with `ADK_DOCS_ROOT_PATH: /tmp/adk-docs`, `ADK_PYTHON_ROOT_PATH: /tmp/adk-python` |

Security note in `discussion_answering.yml`: passes only the discussion number to the agent (fetches content via API), never raw event data. `pr-triage.yml` uses `pull_request_target` (not `pull_request`) for base-repo token on fork PRs and never checks out untrusted PR code.

## Release pipeline
Files: `.github/workflows/release-cut.yml` (227 lines), `.github/workflows/release-artifact-check.yml` (313 lines), `.github/workflows/release-cherry-pick.yml` (91 lines), `.github/workflows/release-finalize.yml` (134 lines), `.github/workflows/release-publish.yml` (111 lines), `.github/workflows/release-update-adk-web.yaml` (96 lines).

Order and inputs:

1. `Release: Cut` (`release-cut.yml`, `workflow_dispatch(action: cut|regenerate, branch: main|v1, commit_sha?)`): maps `main → release/candidate + release-please-config.json + .release-please-manifest.json`, `v1 → release/v1-candidate + release-please-config-v1.json + .release-please-manifest-v1.json`; `cut` refuses if candidate exists, pins state from last `v[0-9]*` tag via `merge-base`, runs `googleapis/release-please-action`, then curates Highlights via `scripts/curate_changelog.py --changelog CHANGELOG.md --section-out /tmp/pr_body.md` (main only, `continue-on-error: true`).
2. `Release: Artifact Check` (`release-artifact-check.yml`, on PR to `release/candidate|release/v1-candidate` and push to `release/candidate|release/v*`, plus `workflow_dispatch(baseline='auto')`): `artifact-check` builds with `uv build`, reads `__version__` from `src/google/adk/version.py`, runs `python scripts/verify_release_artifact.py --wheel 'dist/*.whl' --baseline "$BASELINE" --expected-version "$EXPECTED_VERSION" --allowlist scripts/release_import_allowlist.txt --report release-artifact-check.md`; `quickstart-smoke` installs the wheel fresh, runs `adk create smoke_agent`, `adk run smoke_agent` (greps `[root_agent]: `), `adk api_server` + `/list-apps` + `/run` check, and `adk eval` with `tool_trajectory_avg_score: 1.0, response_match_score: 0.0`.
3. `Release: Cherry-pick` (`release-cherry-pick.yml`, `workflow_dispatch(branch: main|v1, commit_sha)`): cherry-picks one SHA onto `release/candidate` or `release/v1-candidate`; does not auto-trigger release-please.
4. `Release: Finalize` (`release-finalize.yml`, on PR `closed` targeting `release/candidate|release/v1-candidate`): only for `autorelease: pending` PRs; records `last-release-sha` as `merge-base(origin/<base>, HEAD)`, renames branch to `release/v{version}` (`git push origin <candidate>:refs/heads/release/<v> :<candidate>`), relabels to `autorelease: tagged`.
5. `Release: Publish to PyPi` (`release-publish.yml`, `workflow_dispatch` from `release/v*`): validates `^release/v[0-9]+\.[0-9]+\.[0-9]+`, detects v1 by matching version in `.release-please-manifest-v1.json`, converts `-alpha./-beta./-rc.` to PEP 440 (`a`/`b`/`rc`) and rewrites `src/google/adk/version.py` for v1, then `uv build` + `uv publish` (`UV_PUBLISH_TOKEN: ${{ secrets.PYPI_TOKEN }}`) and opens a merge-back PR (`chore: merge release v<pep440> to <base>`).
6. `Release: Update ADk Web` (`release-update-adk-web.yaml`, `workflow_dispatch(adk_web_repo='google/adk-web', adk_web_tag='')`): downloads `adk-web-browser.zip` from the adk-web release (latest or tag), unzips into `src/google/adk/cli/browser/`, opens `chore: update compiled adk web assets` PR via `peter-evans/create-pull-request` on branch `update-frontend-assets`.

Truncation note: in the source chunk, `.github/workflows/continuous-integration.yml` is cut mid-file (marker `... (truncated, 1807 more characters)` after the `unit-test-mcp-v2` cutoff comment) and `.github/workflows/release-artifact-check.yml` is cut at the eval assertion (`grep -q 'Tests passed` + `... (truncated, 91 more characters)`); claims above cover only the visible portion and do not guess the cut remainder.

**Covers:** `.github/.release-please-manifest.json`, `.github/.release-please-manifest-v1.json`, `.github/ISSUE_TEMPLATE/bug_report.md`, `.github/ISSUE_TEMPLATE/feature_request.md`, `.github/header-checker-lint.yml`, `.github/pull_request_template.md`, `.github/release-please-config.json`, `.github/release-please-config-v1.json`, `.github/scripts/constant.js`, `.github/scripts/csat.js`, `.github/workflows/analyze-releases-for-adk-docs-updates.yml`, `.github/workflows/block-merge.yml`, `.github/workflows/continuous-integration.yml`, `.github/workflows/copybara-pr-handler.yml`, `.github/workflows/csat.yml`, `.github/workflows/discussion_answering.yml`, `.github/workflows/issue-maintenance.yml`, `.github/workflows/pr-triage.yml`, `.github/workflows/release-artifact-check.yml`, `.github/workflows/release-cherry-pick.yml`, `.github/workflows/release-cut.yml`, `.github/workflows/release-finalize.yml`, `.github/workflows/release-publish.yml`, `.github/workflows/release-update-adk-web.yaml`, `.github/workflows/upload-adk-docs-to-vertex-ai-search.yml`
