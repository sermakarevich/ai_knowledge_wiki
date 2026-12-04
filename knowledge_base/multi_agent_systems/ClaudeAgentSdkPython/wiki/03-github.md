[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# .github
**In one sentence:** `.github/` is the repo's CI/automation plane — OIDC auth for the Claude API, an egress-allowlist firewall, hardening/e2e helper scripts, and the test/build/publish/Claude-assistant workflows.
## Key points
- The composite action `setup-claude-auth` mints a GitHub OIDC token for audience `https://api.anthropic.com`, writes it to `$RUNNER_TEMP/claude-identity-token` with mode `0o600`, exports `ANTHROPIC_IDENTITY_TOKEN_FILE`, and spawns a detached refresher (`.github/actions/setup-claude-auth/action.yml:22-43`, chunk 03-github.md:19-44).
- `refresh-identity-token.js` re-fetches the OIDC token every `REFRESH_INTERVAL_MS = 4 * 60 * 1000` and rewrites it in place with `fs.writeFileSync(tokenFile, value, { mode: 0o600 })` so a Docker bind-mount keeps seeing updates (`.github/actions/setup-claude-auth/refresh-identity-token.js:56-79`, chunk 03-github.md:53-80).
- `egress-firewall.yaml` runs in `mode: enforce` with a full-hostname allow-list (no `*`) covering `api.anthropic.com`, `api.github.com`, `claude.ai`/`downloads.claude.ai`, npm/PyPI, Ubuntu/Debian archives, and Docker Hub hosts (`.github/egress-firewall.yaml:88-125`, chunk 03-github.md:82-125).
- `check_workflow_hardening.py` fails any Claude-calling job that does not use `runs-on: ubuntu-24.04-firewall`, bans `--dangerously-skip-permissions`, and requires `--permission-mode auto` on a model `>= claude-opus-4-6` (`.github/scripts/check_workflow_hardening.py:143-320`, chunk 03-github.md:130-320).
- Every Claude workflow authenticates via Workload Identity Federation (`anthropic_federation_rule_id`, `anthropic_organization_id`, `anthropic_service_account_id`, plus `anthropic_workspace_id`) and pins `claude_args` with `--model` + `--permission-mode auto` (`.github/workflows/claude.yml:1390-1411`, `.github/workflows/claude-code-review.yml:1260-1267`, `.github/workflows/claude-issue-triage.yml:1325-1332`, chunk 03-github.md:1260-1267,1337-1412).
- `test.yml` runs unit tests on a 3-OS matrix, then gated live-model jobs `test-e2e`, `test-e2e-docker`, and `test-examples` (with `ANTHROPIC_DEFAULT_MODEL: claude-opus-5`); macOS/Windows e2e run as a separate `claude-e2e` user behind OS firewalls (`.github/workflows/test.yml:1888-2140`, chunk 03-github.md:1877-2140).
- `build-and-publish.yml` (called by `auto-release.yml` on CLI-bump pushes and by manual `publish.yml`) builds 5 platform wheels, enforces a 250 MiB per-file / 50 GiB quota pre-flight, uploads sdist-first with `twine upload --skip-existing`, then generates the changelog in a credential-less job before tagging the GitHub release (`.github/workflows/build-and-publish.yml:812-1042`, `.github/workflows/auto-release.yml:744-791`, chunk 03-github.md:733-1042).
---
## Auth action
Auth lives in `.github/actions/setup-claude-auth/` (chunk 03-github.md:6-80).

`action.yml` requires `id-token: write` plus `ANTHROPIC_FEDERATION_RULE_ID` / `ANTHROPIC_ORGANIZATION_ID` / `ANTHROPIC_SERVICE_ACCOUNT_ID` on Claude-calling steps (chunk 03-github.md:9-17). Core step (chunk 03-github.md:22-43):

```
const token = await core.getIDToken("https://api.anthropic.com");
core.setSecret(token);
const tokenFile = path.join(process.env.RUNNER_TEMP, "claude-identity-token");
fs.writeFileSync(tokenFile, token, { mode: 0o600 });
core.exportVariable("ANTHROPIC_IDENTITY_TOKEN_FILE", tokenFile);
const refresher = path.join(process.env.GITHUB_ACTION_PATH, "refresh-identity-token.js");
spawn(process.execPath, [refresher, tokenFile], { detached: true, stdio: "ignore" }).unref();
```

`refresh-identity-token.js` constants and loop (chunk 03-github.md:53-80):

```
const AUDIENCE = "https://api.anthropic.com";
const REFRESH_INTERVAL_MS = 4 * 60 * 1000;
```

| Env / arg | Purpose (chunk 03-github.md:58-74) |
|---|---|
| `process.argv[2]` (`tokenFile`) | File rewritten in place (truncate, not rename-replace, for Docker bind mounts) |
| `ACTIONS_ID_TOKEN_REQUEST_URL` + `ACTIONS_ID_TOKEN_REQUEST_TOKEN` | OIDC token endpoint credentials |
| `Authorization: Bearer ${requestToken}` + `?audience=...` | Fetches `value` from token endpoint; transient failures keep the old token (`refresh().catch(() => {})`) |

## Egress firewall
`egress-firewall.yaml` header rule (chunk 03-github.md:85-89): `mode: enforce`; add a host only when a workflow step needs it, full hostname, no `*`, with a comment saying what uses it. Claude-calling jobs use `runs-on: ubuntu-24.04-firewall` (chunk 03-github.md:1238-1240,1300-1302,1359-1361,1440-1442,2069-2071).

| Host | Used by (chunk 03-github.md:89-125) |
|---|---|
| `api.anthropic.com` | Model requests, OIDC→API token exchange, Claude GitHub App token |
| `api.github.com` | Claude Code action, `gh` in `scripts/gh.sh`, `scripts/edit-issue-labels.sh` |
| `claude.ai`, `downloads.claude.ai` | Install script and Claude Code binary |
| `release-assets.githubusercontent.com` | Bun / Python releases |
| `registry.npmjs.org` | `bun install` for Claude Code action |
| `pypi.org`, `files.pythonhosted.org` | `pip install` in `claude.yml`, `test.yml`, `Dockerfile.test` |
| `azure.archive.ubuntu.com`, `archive.ubuntu.com`, `security.ubuntu.com` | `apt` bubblewrap/socat for non-write users |
| `registry-1.docker.io`, `auth.docker.io`, `production.cloudfront.docker.com`, `production.cloudflare.docker.com`, `docker-images-prod.6aa30f8b08e16409b46e0173d6de2f56.r2.cloudflarestorage.com` | `python:3.12-slim` pull + layer redirects |
| `deb.debian.org` | `apt-get` inside `Dockerfile.test` |

## Hardening and e2e helper scripts
`check_workflow_hardening.py` (364 lines; tail truncated in chunk, chunk 03-github.md:127-416):

- Detects a Claude-calling job via `SIGN_IN_MARKER = "anthropic_federation_rule_id"` or `CLAUDE_ACTIONS = ("anthropics/claude-code-action", "anthropics/claude-code-base-action")`, including local actions exposing a `claude_args` input (chunk 03-github.md:143-237).
- Enforces `FIREWALL_RUNNER = "ubuntu-24.04-firewall"` with one exemption table `EXEMPT_FROM_FIREWALL_RUNNER = {"test.yml:test-e2e": "...OS firewall..."}`; exempt Linux-matrix entries must still list only the firewall runner (chunk 03-github.md:143-161,362-406).
- `permission_mode_problem()` rejects `--dangerously-skip-permissions`, requires exactly `--permission-mode auto` (empty `EXEMPT_FROM_AUTO_MODE`), rejects `defaultMode` in settings JSON, and rejects models older than `AUTO_MODE_MIN_VERSION = (4, 6)` via `MODEL_VERSION` regex, treating bare `haiku` as old (chunk 03-github.md:240-341).
- `workflow-hardening.yml` runs this check on PR and `main` pushes with `timeout-minutes: 5` and `run: python3 .github/scripts/check_workflow_hardening.py` (chunk 03-github.md:2175-2201).

`e2e-failure-summary.sh` (15 lines, chunk 03-github.md:419-436):

```
log=$1
{
  grep -E '^(FAILED|ERROR) ' "$log" || true
  grep -E '^E ' "$log" | head -n 40 || true
  tail -n 5 "$log"
} | sed ':a;N;$!ba;s/%/%25/g;s/\r/%0D/g;s/\n/%0A/g'
```

`run-e2e-firewalled-macos.sh` (109 lines, chunk 03-github.md:438-549): creates user `claude-e2e`/`7001`, grants only search access to the checkout plus `640` on the identity-token file, installs a `pf` anchor `com.apple/claude-e2e` allowing only `API_V4=160.79.104.0/23` and `API_V6=2607:6bc0::/48` port 443, smoke-tests `https://example.com` blocked (curl 7/28) and `https://api.anthropic.com/` reachable, then runs `pytest` as that user and reposts failures via `e2e-failure-summary.sh`.

`run-e2e-firewalled-windows.ps1` (178 lines, chunk 03-github.md:551-731): creates standard user `claude-e2e` with a random password, denies writes (`WD,AD,WEA,WA,DE,DC,WDAC,WO`) on workspace/toolcache/runner dirs, adds an outbound Block rule over `$BlockedRanges` (complement of `160.79.104.0/23`, `2607:6bc0::/48`, loopback), executes the test body via a `Limited` scheduled task, streams `e2e.log`, kills leftover processes, and maps exit codes 97 (firewall), 98 (API unreachable), 99 (pytest never started).

## Claude assistant workflows
All use `anthropics/claude-code-action@v1` + federation vars + `--permission-mode auto` (chunk 03-github.md:1254-1513).

| Workflow | Trigger | `claude_args` / key inputs (chunk) |
|---|---|---|
| `claude-code-review.yml` (65 lines) | `pull_request: [opened, synchronize]`, same-repo only, `runs-on: ubuntu-24.04-firewall` (chunk 03-github.md:1219-1245) | `--model claude-opus-4-6 --permission-mode auto`; direct code-quality/bugs/perf/security/coverage prompt (chunk 03-github.md:1265-1278) |
| `claude-issue-triage.yml` (44 lines) | `issues: [opened]`, `timeout-minutes: 10`, `issues: write` (chunk 03-github.md:1289-1308) | `prompt: "/label-issue REPO: ... ISSUE_NUMBER: ..."`; `CLAUDE_CODE_SCRIPT_CAPS: '{"edit-issue-labels.sh":2}'`; `'--model claude-opus-5 --permission-mode auto --disallowedTools "WebFetch,WebSearch,Write,Edit,MultiEdit,NotebookEdit"'`; `allowed_non_write_users: "*"` (chunk 03-github.md:1316-1334) |
| `claude.yml` (72 lines) | `@claude` in issue/PR comments, reviews, issues (chunk 03-github.md:1337-1358) | multi-line `--model claude-opus-4-6 --permission-mode auto --allowed-tools "Bash(python -m ruff check:*),Bash(python -m ruff format:*),Bash(python -m mypy:*),Bash(python -m pytest:*)"` (chunk 03-github.md:1401-1411) |
| `generate-changelog.yml` (97 lines, `workflow_call`) | Called by `build-and-publish.yml` with `version` + `previous_tag` (chunk 03-github.md:1414-1437) | `prompt: "/generate-changelog new version: ..., old version: ..."`; `continue-on-error: true`; `--model claude-opus-4-6 --permission-mode auto --allowedTools 'Bash(git add:*),Bash(git commit:*),Edit'`; 1 MiB / no-NUL / no-credential-pattern gate before `upload-artifact: changelog` (chunk 03-github.md:1461-1512) |

## Test, build, and release workflows
`test.yml` (340 lines; tail after `python -m pip inst` truncated, chunk 03-github.md:1877-2173):

- `test` matrix `[ubuntu-latest, macos-latest, windows-latest]`, Python 3.13, asserts `mcp >= 2`, runs `pytest tests/ -v --cov=claude_agent_sdk` + Codecov (chunk 03-github.md:1888-1922).
- `test-mcp-v1-floor` pins `mcp==1.23.0`, runs `mypy src/ scripts/` and tests with `flags: mcp-v1-floor` (chunk 03-github.md:1923-1958).
- `test-e2e` (`needs: test`, `id-token: write`, `continue-on-error` on Windows) uses `ubuntu-24.04-firewall` for Linux and the OS-firewall scripts for macOS/Windows; installs `claude` via `https://claude.ai/install.sh|.ps1`, uses `./.github/actions/setup-claude-auth`, trusts the workspace via `scripts/trust_workspace.py`, runs `pytest e2e-tests/ -v -m e2e` (chunk 03-github.md:1960-2064).
- `test-e2e-docker` builds `Dockerfile.test` (passing the firewall `rootCA.pem` as a build secret) and bind-mounts `$ANTHROPIC_IDENTITY_TOKEN_FILE:/run/claude-identity-token:ro` so the host refresher keeps it fresh (chunk 03-github.md:2066-2122).
- `test-examples` (`needs: test-e2e`) pins `ANTHROPIC_DEFAULT_MODEL: claude-opus-5` (chunk 03-github.md:2124-2140).

`build-wheel-check.yml` (115 lines, chunk 03-github.md:1100-1217): PR dry-run on packaging paths; 5-OS matrix with `expected_tag` (`manylinux_2_17_x86_64/aarch64`, `macosx_11_0_arm64/x86_64`, `win_amd64`); builds with `python scripts/build_wheel.py --skip-sdist --clean --recompress zopfli`, checks filename tag, checks `_bundled/claude[.exe]` in the zip, smoke-installs and imports, plus a `verify-matrix-sync` job diffing its OS list against `build-and-publish.yml`.

`build-and-publish.yml` (322 lines; middle of the release-job changelog gate truncated, chunk 03-github.md:794-1098):

- `build-wheels` matrix `[ubuntu-latest, ubuntu-24.04-arm, macos-latest, macos-15-intel, windows-latest]` → `wheel-*` artifacts (chunk 03-github.md:812-839).
- `publish` (env `production`) verifies all 5 platform tags, builds the sdist, runs an inline PyPI quota probe (`QUOTA_BYTES = 50 GiB`, `THRESHOLD_BYTES = 49.9 GiB`, `FILE_LIMIT_BYTES = 250 MiB`; oversized wheels dropped with a warning, oversized sdist fails; fail-closed on PyPI fetch error), then `twine upload --skip-existing sdist/*.tar.gz` then `dist/*.whl` (chunk 03-github.md:841-1023).
- `changelog` (credential-less, `contents: read`) calls `generate-changelog.yml`; `release` commits version files (`chore: release v$VERSION` with `DEPLOY_KEY`), validates the `changelog` artifact (plain file, ≤1 MiB, no NUL, no credential regex) before committing it (chunk 03-github.md:1025-1096).

`auto-release.yml` (57 lines, chunk 03-github.md:733-792): on `workflow_run: Test/completed@main`, only when the head message starts `chore: bump bundled CLI version to` and `_cli_version.py` changed; computes `NEXT = major.minor.(patch+1)` from `src/claude_agent_sdk/_version.py` and calls `build-and-publish.yml` with `secrets: inherit`.

`publish.yml` (86 lines, chunk 03-github.md:1553-1641): manual `workflow_dispatch { version }`; gates on `test` (py 3.10-3.13) + `lint` + `get-previous-tag` (`git describe --tags --abbrev=0`), then calls `build-and-publish.yml`.

`lint.yml` (33 lines, chunk 03-github.md:1515-1551): PR + `main` push; Python 3.12; `ruff check`, `ruff format --check` on `src/ tests/ scripts/`, plus `mypy src/ scripts/`.

## Notifications and quota guards
`slack-issue-notification.yml` (70 lines, chunk 03-github.md:1803-1875): on `issues: [opened]` with `permissions: {}`; builds the payload in `jq` (bash never interpolates attacker text), self-tests `"<&>" → '&lt;&amp;&gt;'`, posts via pinned `slackapi/slack-github-action@91efab1... # v2.1.1` to channel `C09HY5E0K60`.

`release-alert.yml` (80 lines, chunk 03-github.md:1719-1801): on `workflow_run[Test, Auto Release on CLI Bump, Publish to PyPI]/completed@main` with `permissions: {}`; notifies only on `failure|timed_out|cancelled` (Test only for CLI-bump pushes); same `jq` mrkdwn escape + self-test, headline `Release blocked...` vs `Release failed...`.

`pypi-quota-check.yml` (72 lines, chunk 03-github.md:1643-1717): daily cron `23 13 * * *` + PR on the quota script + `workflow_dispatch { project_limit, file_limit }`; runs `python scripts/check_pypi_quota.py`, posts to Slack when `alert == 'true'` (non-PR), then `exit 1`.

## Truncated in source chunk
The chunk cuts three files mid-body, so this page does not describe their hidden tails: `check_workflow_hardening.py` after `if "defaultMode" in json.dumps(job):` (chunk 03-github.md:413-417, `... (truncated, 2934 more characters)`); `build-and-publish.yml` inside the release-job `CHANGELOG.md` credential-grep (chunk 03-github.md:1095-1098, `... (truncated, 1015 more characters)`); `test.yml` inside `test-examples` after `python -m pip inst` (chunk 03-github.md:2169-2173, `... (truncated, 1958 more characters)`).

**Covers:** `.github/actions/setup-claude-auth/action.yml`, `.github/actions/setup-claude-auth/refresh-identity-token.js`, `.github/egress-firewall.yaml`, `.github/scripts/check_workflow_hardening.py`, `.github/scripts/e2e-failure-summary.sh`, `.github/scripts/run-e2e-firewalled-macos.sh`, `.github/scripts/run-e2e-firewalled-windows.ps1`, `.github/workflows/auto-release.yml`, `.github/workflows/build-and-publish.yml`, `.github/workflows/build-wheel-check.yml`, `.github/workflows/claude-code-review.yml`, `.github/workflows/claude-issue-triage.yml`, `.github/workflows/claude.yml`, `.github/workflows/generate-changelog.yml`, `.github/workflows/lint.yml`, `.github/workflows/publish.yml`, `.github/workflows/pypi-quota-check.yml`, `.github/workflows/release-alert.yml`, `.github/workflows/slack-issue-notification.yml`, `.github/workflows/test.yml`, `.github/workflows/workflow-hardening.yml`
