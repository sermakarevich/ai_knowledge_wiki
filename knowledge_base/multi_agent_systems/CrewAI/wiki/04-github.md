[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# .github
**In one sentence:** The `.github` component defines contributor rules, issue/PR templates, security policy, and GitHub Actions automation for CI gates, releases, and repo hygiene.
## Key points
- `.github/CONTRIBUTING.md` requires AI/LLM-authored PRs and issues to carry the `llm-generated` label or face closure without review (`.github/CONTRIBUTING.md:5-7`).
- First-time contributors must link an existing open issue in the PR title or body, enforced by `.github/CONTRIBUTING.md`, the PR template, and the `ftc-require-issue` workflow which comments, labels `needs-issue`, and closes violators (`.github/CONTRIBUTING.md:109`, `.github/pull_request_template.md:4-8`, `.github/workflows/ftc-require-issue.yml:100-113`).
- Issue creation is restricted to two structured forms — bug report and feature request — with `blank_issues_enabled: false` (`.github/ISSUE_TEMPLATE/config.yml:1`, `.github/ISSUE_TEMPLATE/bug_report.yml:1-4`, `.github/ISSUE_TEMPLATE/feature_request.yml:1-4`).
- The `linter`, `tests`, `type-checker`, and `vulnerability-scan` workflows share a `dorny/paths-filter` gate with `predicate-quantifier: every` so docs/markdown/`.github`-only PRs skip code checks and report a passing summary job for branch protection (`.github/workflows/linter.yml:19-33`, `.github/workflows/tests.yml:9-29`, `.github/workflows/type-checker.yml:9-29`, `.github/workflows/vulnerability-scan.yml:9-29`).
- PR hygiene is automated: `pr-title` enforces conventional-commit titles, `pr-size` applies `size/XS`–`size/XL` labels with `fail_if_xl: false`, and PRs over 500 lines get `size/XL` (`.github/workflows/pr-title.yml:19-24`, `.github/workflows/pr-size.yml:15-27`, `.github/CONTRIBUTING.md:106`).
- Releases ship via manual `publish.yml` (build with `uv build --all-packages`, skip `crewai_devtools`, publish with `uv publish`, notify Slack) and a scheduled `nightly.yml` canary that stamps `${BASE}.dev${DATE}` across five `__init__.py` files and cross-package pins (`.github/workflows/publish.yml:40-42`, `.github/workflows/publish.yml:83-96`, `.github/workflows/nightly.yml:53-82`).
- Security handling is private-only (GitHub advisory for repo code, `security@crewai.com` otherwise) with 2-day acknowledgment, 10-day substantive response, 14-day updates, 90-day default coordinated disclosure, no paid bounty, and a good-faith safe harbor (`.github/security.md:9-20`, `.github/security.md:51-58`, `.github/security.md:69-87`).
- Dependency and code scanning run on a schedule: `dependabot.yml` does weekly Monday `uv` patch/minor updates (major ignored, limit 10), `vulnerability-scan.yml` runs `pip-audit` with a pinned `--ignore-vuln` list, and `codeql.yml` analyzes `actions` plus `python` with `build-mode: none` per `codeql-config.yml` scope (`.github/dependabot.yml:4-12`, `.github/workflows/vulnerability-scan.yml:37-61`, `.github/workflows/codeql.yml:42-50`, `.github/codeql/codeql-config.yml:16-32`).
---
## Contributing and PR contract
Contributor setup and workflow rules (`.github/CONTRIBUTING.md:21-36`):

```bash
git clone https://github.com/crewAIInc/crewAI.git
cd crewAI

uv sync --all-groups --all-extras

uv run pre-commit install
```

| Rule | Value (`.github/CONTRIBUTING.md`) |
|---|---|
| Python range / dev target (`.github/CONTRIBUTING.md:23`) | `3.10–3.14`, targets `3.12` |
| Branch format (`.github/CONTRIBUTING.md:57-63`) | `<type>/<short-description>`; types `feat`, `fix`, `docs`, `style`, `refactor`, `perf`, `test`, `chore`, `ci` |
| Commit format (`.github/CONTRIBUTING.md:94-101`) | `<type>(<optional scope>): <lowercase description>`, imperative, < 72 chars, no `--no-verify` |
| PR rules (`.github/CONTRIBUTING.md:112-117`) | one logical change, focused, `size/XL` over 500 lines, conventional title, link issue, first-timers need open issue |
| Quality commands (`.github/CONTRIBUTING.md:71-79`) | `uv run ruff check lib/`, `uv run ruff format lib/`, `uv run mypy lib/`, `uv run pytest lib/crewai/tests/ -x -q` |
| Style (`.github/CONTRIBUTING.md:83-88`) | built-in generics `list[str]`/`dict[str, int]`, full annotations, Google-style docstrings, `collections.abc`, `isinstance`/`TypeIs`/`TypeGuard`, no bare `dict`/`list` |
| Docs (`.github/CONTRIBUTING.md:152-159`) | Mintlify in `docs/` via `docs/docs.json`; edit `docs/en/` first, sync `ar`/`ko`/`pt-BR`, keep MDX/JSX/code/URLs, update nav |

PR template body (`.github/pull_request_template.md:1-25`):

```markdown
## Related issue

Fixes #

## Summary

<!-- Explain the solution and why. -->

## Verification

<!-- List the automated and manual checks used to verify the change. -->

- [ ] Tests added or updated for the changed behavior
- [ ] Relevant tests and quality checks pass locally
```

**Covers:** `.github/CONTRIBUTING.md`, `.github/pull_request_template.md`

## Issue templates
Only templated issues are allowed (`.github/ISSUE_TEMPLATE/config.yml:1`):

```yaml
blank_issues_enabled: false
```

| Template | Header fields |
|---|---|
| Bug report (`.github/ISSUE_TEMPLATE/bug_report.yml:1-4`) | `name: Bug report`, `title: "[BUG]"`, `labels: ["bug"]` |
| Feature request (`.github/ISSUE_TEMPLATE/feature_request.yml:1-4`) | `name: Feature request`, `title: "[FEATURE]"`, `labels: ["feature-request"]` |

Bug report required inputs, all `required: true` except where noted (`.github/ISSUE_TEMPLATE/bug_report.yml:7-116`): `Description`, `Steps to Reproduce`, `Expected behavior`, `Screenshots/Code snippets`, `Operating System` dropdown (`Ubuntu 20.04`, `Ubuntu 22.04`, `Ubuntu 24.04`, `macOS Catalina`, `macOS Big Sur`, `macOS Monterey`, `macOS Ventura`, `macOS Sonoma`, `Windows 10`, `Windows 11`, `Other (specify in additional context)`), `Python Version` dropdown (`3.10`, `3.11`, `3.12`), `crewAI Version`, `crewAI Tools Version`, `Virtual Environment` dropdown (`Venv`, `Conda`, `Poetry`), `Evidence`, `Possible Solution`, `Additional context`.

Feature request inputs (`.github/ISSUE_TEMPLATE/feature_request.yml:12-66`): `Feature Area` dropdown (`Core functionality`, `Agent capabilities`, `Task management`, `Integration with external tools`, `Performance optimization`, `Documentation`, `Other (please specify in additional context)`, required), `Is your feature request related to a an existing bug?` (required), `Describe the solution you'd like` (required), `Describe alternatives you've considered` (optional), `Additional context` (optional), `Willingness to Contribute` dropdown (`Yes, I'd be happy to submit a pull request`, `I could provide more detailed specifications`, `I can test the feature once it's implemented`, `No, I'm just suggesting the idea`, required).

**Covers:** `.github/ISSUE_TEMPLATE/bug_report.yml`, `.github/ISSUE_TEMPLATE/config.yml`, `.github/ISSUE_TEMPLATE/feature_request.yml`

## Security policy and CodeQL scope
Report routing (`.github/security.md:9-20`): repo-code vulnerabilities go to `https://github.com/crewAIInc/crewAI/security/advisories/new`; platform/Factory/tools/other/unsure go to `security@crewai.com`; never use public issues, PRs, discussions, or social media. Include product/version/commit/URL, location, repro/PoC (plain text, no executables), impact, and credit preference (`.github/security.md:22-30`). Scope covers this repo, `crewAI-tools`, `app.crewai.com` AMP, and Factory releases; out of scope are third-party sites, volumetric/DoS testing, social engineering/physical attacks, scanner output without impact, generic LLM jailbreaks, and Vanta-operated `trust.crewai.com` content (`.github/security.md:32-49`).

Response commitments (`.github/security.md:51-58`): acknowledgment within 2 business days, substantive response within 10, updates every 14 days, coordinated disclosure by default within 90 days, CVE via GitHub CNA for confirmed public-product flaws, reporter credit on request. No paid bounty (`.github/security.md:60-63`). Safe harbor requires testing only your own account/instance/copy, no non-owned data retention, no service degradation, no social engineering, private reporting first (`.github/security.md:69-87`).

CodeQL analysis matrix (`.github/workflows/codeql.yml:42-50`):

```yaml
matrix:
  include:
  - language: actions
    build-mode: none
  - language: python
    build-mode: none
```

Scan scope (`.github/codeql/codeql-config.yml:16-32`): includes `.github/workflows/**`, `.github/actions/**`, `lib/cli/src/**`, `lib/crewai/src/**`, `lib/crewai-core/src/**`, `lib/crewai-tools/src/**`, `lib/crewai-files/src/**`, `lib/devtools/src/**`, plus all six `lib/*/tests/**` trees. Ignores CLI templates, both `tests/cassettes/**` fixture trees, `.cache/**`, `docs/.cache/**`, and `lib/crewai/src/crewai/experimental/a2a/**` (`.github/codeql/codeql-config.yml:3-14`).

**Covers:** `.github/security.md`, `.github/codeql/codeql-config.yml`, `.github/workflows/codeql.yml`

## CI gates: lint, tests, types, vulnerabilities
All four PR gates start with the same change filter (`.github/workflows/linter.yml:19-33`):

```yaml
predicate-quantifier: every
filters: |
  code:
    - '**'
    - '!docs/**'
    - '!**/*.md'
    - '!.github/**'
```

| Workflow | Trigger / matrix | What it runs |
|---|---|---|
| `linter.yml` (`.github/workflows/linter.yml:1-3`, `.github/workflows/linter.yml:50-64`) | `on: [pull_request]`, Python `3.11` | `uv sync --all-groups --all-extras --no-install-project`, `uv run ruff check lib/`, `uv run ruff format --check lib/` |
| `tests.yml` (`.github/workflows/tests.yml:1-3`, `.github/workflows/tests.yml:36-40`) | `on: [pull_request]`, matrix `python-version: ['3.10', '3.11', '3.12', '3.13']` × `group: [1..8]` | `uv run pytest --splits 8 --group N --durations=10 --maxfail=3` in `lib/crewai` and `lib/crewai-tools`; duration cache currently disabled (`DURATIONS_ARG=""`) (`.github/workflows/tests.yml:76-112`) |
| `type-checker.yml` (`.github/workflows/type-checker.yml:1-3`, `.github/workflows/type-checker.yml:32-40`) | `on: [pull_request]`, matrix `3.10`–`3.13` | `uv sync --all-groups --all-extras`, `uv run mypy lib/` (`.github/workflows/type-checker.yml:60-64`) |
| `vulnerability-scan.yml` (`.github/workflows/vulnerability-scan.yml:1-8`) | `pull_request`, `push` to `main`, weekly Monday `9:00 UTC` cron | `uv pip install pip-audit`, `uv run pip-audit --desc --aliases --skip-editable --format json --output pip-audit-report.json` plus `--ignore-vuln` list, fail when any dependency has vulns (`.github/workflows/vulnerability-scan.yml:37-61`) |

Shared conventions: `uv` version `0.11.3` via `astral-sh/setup-uv`, uv cache save/restore on `~/.cache/uv`, `~/.local/share/uv`, `.venv` keyed by `uv-main-py<ver>-${{ hashFiles('uv.lock') }}` (`.github/workflows/linter.yml:55-64`, `.github/workflows/tests.yml:47-57`, `.github/workflows/type-checker.yml:41-51`), plus a summary job (`lint`, `tests`, `type-checker`) that passes non-code changes and satisfies branch protection (`.github/workflows/linter.yml:83-101`, `.github/workflows/tests.yml:139-157`, `.github/workflows/type-checker.yml:91-111`).

`pip-audit` ignore list with exact IDs (`.github/workflows/vulnerability-scan.yml:43-73`): `GHSA-f4j7-r4q5-qw2c`, `GHSA-2wm9-hf6c-p5cr`, `GHSA-36p7-vc44-83pf`, `GHSA-xph7-9rjv-w5fr` (all chromadb HTTP-server/RBAC issues, embedded `PersistentClient` only), `GHSA-8mgp-746c-j5xp` (nltk ≤3.10.3 path traversal via `crewai-tools[xml]` → unstructured), `GHSA-4j2p-28q2-5m79` (accelerate ≤1.14.0 checkpoint traversal via docling extras).

**Covers:** `.github/workflows/linter.yml`, `.github/workflows/tests.yml`, `.github/workflows/type-checker.yml`, `.github/workflows/vulnerability-scan.yml`

## Releases: publish, nightly, cache
Manual release entry point (`.github/workflows/publish.yml:4-10`): `workflow_dispatch` with optional string input `release_tag` (`Release tag to publish`, `required: false`). Build job checks out `inputs.release_tag || github.ref`, sets up Python `3.12`, runs `uv build --all-packages`, removes `dist/.gitignore`, uploads `dist/` (`.github/workflows/publish.yml:14-48`). Publish job loops `dist/*`, skips `*crewai_devtools*`, and runs `uv publish "$package"` under `UV_PUBLISH_TOKEN: ${{ secrets.PYPI_API_TOKEN }}` (`.github/workflows/publish.yml:77-96`); on success it builds Slack blocks (`crewai v{version} published to PyPI`, PyPI/release links, `uv add "crewai[tools]=={version}"`) and posts via `slackapi/slack-github-action` webhook (`.github/workflows/publish.yml:98-166`).

Nightly canary (`.github/workflows/nightly.yml:1-11`): daily `0 6 * * *` cron plus `workflow_dispatch`, guarded by a `check` job that sets `has_changes` from `git log --since="25 hours ago"` (`.github/workflows/nightly.yml:12-33`). The stamp step derives `NIGHTLY="${BASE}.dev${DATE}"` from `lib/crewai/src/crewai/__init__.py` and rewrites five `__init__.py` files plus cross-package pins `crewai`, `crewai-core`, `crewai-cli`, `crewai-tools`, `crewai-files` (`.github/workflows/nightly.yml:53-82`):

```bash
DATE=$(date +%Y%m%d)
BASE=$(python -c "import re; print(re.search(r'__version__\s*=\s*\"(.*?)\"', open('lib/crewai/src/crewai/__init__.py').read()).group(1))")
NIGHTLY="${BASE}.dev${DATE}"
sed -i "s/__version__ = .*/__version__ = \"${NIGHTLY}\"/" "$init_file"
```

Nightly publish uses `uv publish --check-url https://pypi.org/simple/` so same-day reruns are idempotent, still skipping `crewai_devtools` (`.github/workflows/nightly.yml:117-137`).

Cache builder (`.github/workflows/build-uv-cache.yml:1-17`): triggers on `push` to `main` touching `uv.lock`/`pyproject.toml`, every 5 days (`0 0 */5 * *`), or dispatch; matrix Python `3.10`–`3.13`; runs `uv sync --all-groups --all-extras --no-install-project` and saves `~/.cache/uv`, `~/.local/share/uv`, `.venv` under `uv-main-py<ver>-${{ hashFiles('uv.lock') }}` (`.github/workflows/build-uv-cache.yml:18-48`).

**Covers:** `.github/workflows/publish.yml`, `.github/workflows/nightly.yml`, `.github/workflows/build-uv-cache.yml`

## Repo hygiene and docs automation
| Workflow | Trigger and key config |
|---|---|
| `dependabot.yml` (`.github/dependabot.yml:4-12`) | `package-ecosystem: uv`, `directory: "/"`, weekly Monday, `open-pull-requests-limit: 10`; groups `security-updates` (`*`) and `patch-minor-updates` (`patch`, `minor`); ignores `version-update:semver-major` |
| `pr-size.yml` (`.github/workflows/pr-size.yml:1-7`, `.github/workflows/pr-size.yml:15-27`) | `pull_request: [opened, synchronize, reopened]`; `codelytv/pr-size-labeler@v1` with `xs_max_size: 25`, `s: 100`, `m: 250`, `l: 500`, `xl_label: size/XL`, `fail_if_xl: false`; ignores `uv.lock`, `*.lock`, `lib/crewai/src/crewai/cli/templates/**`, `**/*.json`, `**/test_durations/**`, `**/cassettes/**` |
| `pr-title.yml` (`.github/workflows/pr-title.yml:1-10`, `.github/workflows/pr-title.yml:15-24`) | `pull_request: [opened, edited, synchronize, reopened]`; `amannn/action-semantic-pull-request@v5` types `feat|fix|refactor|perf|test|docs|chore|ci|style|revert`, `requireScope: false`, `subjectPattern: ^[a-z].+[^.]$` |
| `stale.yml` (`.github/workflows/stale.yml:1-17`) | daily `10 12 * * *` cron; issues stale after 30d (`no-issue-activity`), closed after 5d; PRs stale after 45d (`no-pr-activity`), never auto-closed (`days-before-pr-close: -1`); `operations-per-run: 1200` |
| `ftc-require-issue.yml` (`.github/workflows/ftc-require-issue.yml:1-24`) | `pull_request_target: [opened, edited, reopened]`; skips bots and `MEMBER`/`OWNER`/`COLLABORATOR`/`CONTRIBUTOR` associations; matches `#123`, `owner/repo#123`, and `https://github.com/owner/repo/issues/123`, verifies open non-PR issue via `gh api`, else comments + `needs-issue` + closes |
| `first-contributor-welcome.yml` (`.github/workflows/first-contributor-welcome.yml:1-22`) | `pull_request_target: [closed]`, only merged non-bot non-member PRs; posts `<!-- crewai-first-merged-pr-welcome -->` comment once with optional X/LinkedIn share links tagging `@crewAIInc` |
| `docs-broken-links.yml` (`.github/workflows/docs-broken-links.yml:1-17`, `.github/workflows/docs-broken-links.yml:32-65`) | PRs touching `docs/**`, pushes to `main` touching `docs/**`, dispatch; Node `22`, `npm i -g mint@4.2.741`; prunes frozen `docs/v*` snapshots keeping `edge` + default version, then `mint broken-links` in `./docs` |
| `generate-tool-specs.yml` (`.github/workflows/generate-tool-specs.yml:1-17`, `.github/workflows/generate-tool-specs.yml:53-65`) | PRs to `main` touching `lib/crewai-tools/src/crewai_tools/**` or dispatch (same-repo only); mints GitHub App token (`CREWAI_TOOL_SPECS_APP_ID`), runs `uv run python src/crewai_tools/generate_tool_specs.py` in `lib/crewai-tools`, commits `lib/crewai-tools/tool.specs.json` as `github-actions[bot]` with `chore: update tool specifications` |
| `update-test-durations.yml` (`.github/workflows/update-test-durations.yml:1-11`, `.github/workflows/update-test-durations.yml:32-46`) | `push` to `main` touching `tests/**/*.py` or dispatch; matrix `3.10`–`3.13` with `OPENAI_API_KEY: fake-api-key`; runs `uv run pytest --store-durations --durations-path=.test_durations_py<ver> -n auto` (`continue-on-error: true`) and caches `.test_durations_py*` |

**Covers:** `.github/dependabot.yml`, `.github/workflows/pr-size.yml`, `.github/workflows/pr-title.yml`, `.github/workflows/stale.yml`, `.github/workflows/ftc-require-issue.yml`, `.github/workflows/first-contributor-welcome.yml`, `.github/workflows/docs-broken-links.yml`, `.github/workflows/generate-tool-specs.yml`, `.github/workflows/update-test-durations.yml`

**Covers:** `.github/CONTRIBUTING.md`, `.github/ISSUE_TEMPLATE/`, `.github/codeql/`, `.github/dependabot.yml`, `.github/pull_request_template.md`, `.github/security.md`, `.github/workflows/`
