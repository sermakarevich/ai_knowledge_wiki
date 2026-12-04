[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# .github
**In one sentence:** `.github/` is the repository-automation plane for microsoft/agent-framework — issue/PR templates, code owners, composite actions, scripts, tests, skills, and CI/devflow workflows that gate contributions and validate .NET and Python changes.
## Key points
- `.github/` owns contribution intake: four issue forms (`.NET`/`Python` bug, feature, general) plus `config.yml` that disables blank issues and routes docs/discussions/security links (`.github/ISSUE_TEMPLATE/config.yml:1`, `.github/ISSUE_TEMPLATE/dotnet-issue.yml:1`, `.github/ISSUE_TEMPLATE/python-issue.yml:1`).
- Ownership and labeling are path-driven: `CODEOWNERS` assigns default reviewers and `/python/` vs `/dotnet/` owners (`.github/CODEOWNERS:9`), while `labeler.yml` maps `python/**`, `dotnet/**`, `docs/**`, workflow paths, and `python/packages/lab/**` to labels (`.github/labeler.yml:2`).
- The PR contract requires motivation, description, linked issue, AI-assistance disclosure, and a breaking-change acknowledgement, and the `pull-requests` skill enforces that template verbatim (`.github/pull_request_template.md:1`, `.github/skills/pull-requests/SKILL.md:18`).
- Least-privilege GitHub App auth is centralized in `actions/github-app-token` with `mode`, permission inputs (`contents`, `actions`, `issues`, `pull-requests`), `fallback-token`, and `token`/`source`/`authorization` outputs, implemented by `create-token.js` via Azure Key Vault-signed JWTs (`.github/actions/github-app-token/action.yml:5`, `.github/actions/github-app-token/create-token.js:848`).
- Reusable CI setup lives in composite actions: `free-runner-disk-space` reclaims ~25–30 GB and relocates `NUGET_PACKAGES` to `/mnt`, `python-setup` sets up `uv` with `python-version`/`os`/`exclude-packages`, and `sample-validation-setup`/`save-playbooks` split cache restore/save so failing jobs still persist playbooks (`.github/actions/free-runner-disk-space/action.yml:1`, `.github/actions/python-setup/action.yml:5`, `.github/actions/sample-validation-setup/action.yml:1`).
- Policy scripts enforce API compatibility (`check_python_api_compatibility.py` with `--base-sha`/`--repo`/`--current-source`/`--acknowledge-breaking-changes`), lifecycle-based coverage (`python_check_coverage.py` with `<coverage-xml-path> <threshold>`), stale `waiting-for-author` pings, title-prefix sync, team-membership checks, and integration-target resolution requiring two fresh write-capable approvals (`.github/scripts/check_python_api_compatibility.py:1811`, `.github/scripts/python_check_coverage.py:2168`, `.github/scripts/resolve_integration_test_target.js:2334`).
- Workflows gate merges on two stacks: language CI (`dotnet-build-and-test.yml`, `python-tests.yml`, `python-test-coverage.yml` with `COVERAGE_THRESHOLD: 85`, `python-api-compatibility.yml`, `codeql-analysis.yml`, `markdown-link-check.yml`) and agentic/automation flows (`devflow-fix-ci.yml` for `/fix-ci`, `devflow-pr-review.yml` for `/review`, `issue-plan.md`/`.lock.yml`, `issue-triage.yml`, `label-*.yml`, `merge-gatekeeper.yml`, `stale-issue-pr-ping.yml`) (`.github/workflows/python-test-coverage.yml:19`, `.github/workflows/devflow-fix-ci.yml:1`, `.github/workflows/devflow-pr-review.yml:1`).
- Dependabot, link checking, and upgrade prompts are codified: `dependabot.yml` schedules nuget/pip/uv/npm/github-actions updates with groups and cooldowns, `.linkspector.yml` sets `baseUrl` and `aliveStatusCodes`, and `upgrades/prompts/SemanticKernelToAgentFramework.md` defines the SK-to-AF migration procedure (`.github/dependabot.yml:1328`, `.github/.linkspector.yml:31`, `.github/upgrades/prompts/SemanticKernelToAgentFramework.md:1`).
---
## Repo metadata and contribution guardrails
Verbatim ownership (`CODEOWNERS`):

```
*        @eavanvalkenburg @SergeyMenshykh @rogerbarreto @westey-m @moonbox3 @jpalvarezl @sophia-ramsey @TaoChenOSU @giles17 @baywet @peibekwe (.github/CODEOWNERS:9)
```

```
# Python owners (.github/CODEOWNERS:12)
/python/ @eavanvalkenburg @SergeyMenshykh @rogerbarreto @westey-m @moonbox3 @jpalvarezl @sophia-ramsey @TaoChenOSU @giles17
```

```
# .NET owners (.github/CODEOWNERS:15)
/dotnet/ @eavanvalkenburg @SergeyMenshykh @rogerbarreto @westey-m @moonbox3 @baywet @peibekwe
```

Link-check config (`.github/.linkspector.yml:1`):

```
dirs:
  - . (.github/.linkspector.yml:1)
baseUrl: https://github.com/microsoft/agent-framework/ (.github/.linkspector.yml:31)
aliveStatusCodes: (.github/.linkspector.yml:40)
  - 200
  - 206
  - 429
  - 500
  - 503
useGitIgnore: true (.github/.linkspector.yml:46)
```

`excludedFiles` includes `./python/CHANGELOG.md` and `**/SKILL.md` (`.github/.linkspector.yml:12`); `ignorePatterns` covers `/github/`, `./actions`, `./blob`, `./issues`, `./discussions`, `./pull`, localhost variants, and `https://dotnet.microsoft.com` (`.github/.linkspector.yml:15`).

Label routing (`.github/labeler.yml:1`):

| Label | Glob |
|---|---|
| `python` | `python/**` (`.github/labeler.yml:2`) |
| `.NET` | `dotnet/**` (`.github/labeler.yml:7`) |
| `documentation` | `docs/**`, `**/*.md` (`.github/labeler.yml:12`) |
| `workflows` | `dotnet/src/Microsoft.Agents.AI.Workflows/**`, `dotnet/samples/03-workflows/**`, `python/packages/main/agent_framework/_workflow/**` and related (`.github/labeler.yml:22`) |
| `lab` | `python/packages/lab/**` (`.github/labeler.yml:31`) |

PR template sections verbatim — `### Motivation & Context`, `### Description & Review Guide`, `### Related Issue` (`Fixes #`), `### AI Assistance`, `### Contribution Checklist` (`.github/pull_request_template.md:1`) — with the breaking-change rule:

> "This is not a breaking change. If it _is_ a breaking change, add the `breaking change` label (or add "[BREAKING]" to the title prefix...)" (`.github/pull_request_template.md:36`)

and the AI checkbox:

```
- [ ] No material AI assistance was used. (.github/pull_request_template.md:21)
- [ ] This is an AI-assisted contribution. I reviewed, understood, and verified all submitted content and accept responsibility for it. (.github/pull_request_template.md:22)
```

`copilot-instructions.md` declares the repo as "a multi-language framework for building, orchestrating, and deploying AI agents" with `python/` → `python/AGENTS.md`, `dotnet/` → `dotnet/AGENTS.md`, `docs/` design docs, and ADR templates `adr-template.md` / `adr-short-template.md` (`.github/copilot-instructions.md:3`).

## Issue forms
`config.yml` sets `blank_issues_enabled: false` with `contact_links` for Documentation (`https://aka.ms/agent-framework`), Discussions, and Security Vulnerability policy (`.github/ISSUE_TEMPLATE/config.yml:1`).

Bug forms (`.github/ISSUE_TEMPLATE/dotnet-issue.yml:1`, `.github/ISSUE_TEMPLATE/python-issue.yml:1`):

```
name: .NET Bug Report (.github/ISSUE_TEMPLATE/dotnet-issue.yml:1)
title: ".NET: [Bug]: " (.github/ISSUE_TEMPLATE/dotnet-issue.yml:3)
labels: [".NET"] (.github/ISSUE_TEMPLATE/dotnet-issue.yml:4)
```

```
name: Python Bug Report (.github/ISSUE_TEMPLATE/python-issue.yml:1)
title: "Python: [Bug]: " (.github/ISSUE_TEMPLATE/python-issue.yml:3)
labels: ["Python"] (.github/ISSUE_TEMPLATE/python-issue.yml:4)
```

Both require `observed-behavior`, `expected-behavior`, `reproduction-steps`, `minimal-reproduction` (C# fence vs ` ```python` fence), package versions (`Microsoft.Agents.*` vs `agent-framework-*`), runtime version (`.NET Version` vs `Python Version`), `operating-system` (Windows/macOS/Linux/Other), `regression` (Yes/No/Unknown), plus non-trivial-change acknowledgements (`.github/ISSUE_TEMPLATE/dotnet-issue.yml:14`, `.github/ISSUE_TEMPLATE/python-issue.yml:14`).

`feature-request.yml` requires `problem`, `use-case`, `desired-outcome`, `alternatives`, optional `proposed-direction`/`scope`, `language` (Both/.NET/Python/Other), and `contribution-intent` (`.github/ISSUE_TEMPLATE/feature-request.yml:1`). `general-issue.yml` requires `category` (Documentation/Build or CI/Repository maintenance/Contribution process/Other), `problem`, `evidence`, `desired-outcome` (`.github/ISSUE_TEMPLATE/general-issue.yml:15`).

## Composite actions
`github-app-token` inputs/outputs (`.github/actions/github-app-token/action.yml:4`):

| Input | Default |
|---|---|
| `mode` (`app`/`app-with-fallback`/`pat`) | `app-with-fallback` (`.github/actions/github-app-token/action.yml:5`) |
| `contents-permission` (`read`/`write`) | `read` (`.github/actions/github-app-token/action.yml:33`) |
| `actions-permission` (`none`/`read`) | `none` (`.github/actions/github-app-token/action.yml:37`) |
| `issues-permission` / `pull-requests-permission` (`read`/`write`) | `write` (`.github/actions/github-app-token/action.yml:41`) |
| `fallback-token`, Azure Key Vault fields, `github-app-client-id`, `github-app-installation-id`, `repository` | empty (`.github/actions/github-app-token/action.yml:9`) |

Outputs: `token`, `source` (`app`/`pat-fallback`/`pat-forced`), `authorization` (grants JSON, empty for PATs) (`.github/actions/github-app-token/action.yml:53`). Implementation: `createJwtSigningInput(clientId, nowSeconds)` emits `iat: now-60`, `exp: now+540`, `iss: clientId` with `{ alg: 'RS256', typ: 'JWT' }` (`.github/actions/github-app-token/create-token.js:778`); `signJwt` shells to `az keyvault key sign --algorithm RS256` (`.github/actions/github-app-token/create-token.js:788`); `requestedPermissions` defaults `contents: read`, `actions: none`, `issues: write`, `pull_requests: write`, always adding `members: read` (`.github/actions/github-app-token/create-token.js:813`); `createInstallationToken` POSTs to `https://api.github.com/app/installations/${installationId}/access_tokens` with `repositories: [repository]` (`.github/actions/github-app-token/create-token.js:848`).

Other actions with exact parameter names:

- `free-runner-disk-space`: no inputs; "No-op on non-Linux runners", removes Android/GHC/CodeQL/PyPy/Ruby/go/boost/powershell/chromium/vcpkg/heroku paths, prunes Docker images, `swapoff`, sets `NUGET_PACKAGES=/mnt/nuget` (`.github/actions/free-runner-disk-space/action.yml:1`).
- `python-setup`: inputs `python-version` (required), `os` (required), `exclude-packages` (default `''`); pins `astral-sh/setup-uv` and runs `cd python && uv sync --all-packages --all-extras --all-groups --prerelease=if-necessary` (`.github/actions/python-setup/action.yml:5`).
- `sample-validation-setup`: inputs `azure-client-id`, `azure-tenant-id`, `azure-subscription-id` (required), `python-version` (default `"3.12"`), `os` (default `"Linux"`); installs Copilot CLI (`npm install -g @github/copilot`), restores `python/samples/sample_validation/playbooks/` via `actions/cache/restore` (`.github/actions/sample-validation-setup/action.yml:1`).
- `sample-validation-save-playbooks`: split save via `actions/cache/save` with `path: python/samples/sample_validation/playbooks/`, `key: sample-playbooks-${{ github.job }}-${{ github.run_id }}`, invoked with `if: not-cancelled` (`.github/actions/sample-validation-save-playbooks/action.yml:1`).
- `setup-local-mcp-server`: inputs `fallback_url` (default `''`), `host` (default `'127.0.0.1'`), `port` (default `'8011'`), `mount_path` (default `'/mcp'`); outputs `effective_url`, `local_url`, `started`, `pid`; validates `http://${host}:${port}/healthz` then invokes `MCPStreamableHTTPTool(name="local_ci_mcp", approval_mode="never_require")` (`.github/actions/setup-local-mcp-server/action.yml:1`).

## Automation scripts
Signatures verbatim:

- `check_python_api_compatibility.py`: `parser.add_argument("--base-sha", required=True)`, `--repo` (default `Path.cwd()`), `--current-source`, `--acknowledge-breaking-changes` (`.github/scripts/check_python_api_compatibility.py:1811`); compares released import packages via Griffe `load` + `find_breaking_changes`, skips `lab`, skips non-`released` states from `python/PACKAGE_STATUS.md`, ignores `@experimental`/`@release_candidate` owners and instance-attribute value changes, writes `## Python public API compatibility` to `GITHUB_STEP_SUMMARY` (`.github/scripts/check_python_api_compatibility.py:1721`).
- `python_check_coverage.py`: usage `<coverage-xml-path> <threshold>` (`.github/scripts/python_check_coverage.py:2168`); `ENFORCED_DEVELOPMENT_STATUS = 4`, `EXEMPT_PACKAGES = {"devui", "lab"}` (`.github/scripts/python_check_coverage.py:1999`); policy labels `ENFORCED` / `REPORT ONLY` / `EXEMPT`, fails enforced packages below threshold or missing from Cobertura XML (`.github/scripts/python_check_coverage.py:2118`).
- `check_team_membership.js`: `checkTeamMembership({ github, context, core, teamSlug, issueNumber, username })` resolves author from `context.payload.issue/pull_request` or API, requires `state === 'active'`, treats 404 as non-member (`.github/scripts/check_team_membership.js:1916`).
- `resolve_integration_test_target.js`: `resolveIntegrationTestTarget({ github, context, core, prNumber, branch, requiredApprovals = 2 })`; PRs must be open with fresh approvals on the exact head SHA from unique write-capable maintainers excluding the author; branches pinned via `getBranch` to immutable SHAs (`.github/scripts/resolve_integration_test_target.js:2334`).
- `review_command.js`: `isReviewCommand(body)` returns true only when `body.trim() === '/review'` (`.github/scripts/review_command.js:2378`).
- `set_missing_issue_type.js`: regex `/^\s*(?:(?:Python|\.NET):\s*)?\[(Bug|Feature)\]:/i` maps to `Bug`/`Feature` when native `issue.type` is null (`.github/scripts/set_missing_issue_type.js:2396`).
- `stale_issue_pr_ping.py`: constants `TRIGGER_LABEL = "waiting-for-author"`, `PINGED_LABEL = "requested-info"`, `PING_COMMENT = "@{author}, friendly reminder ..."`; env `GITHUB_TOKEN`, `GITHUB_REPOSITORY`, `TEAM_SLUG`, `DAYS_THRESHOLD` (default `"4"`), `DRY_RUN`; `should_ping` requires trigger label, non-team author, no prior ping, team comment older than threshold with no author reply; `ping` retries 3x with `2s, 4s` backoff (`.github/scripts/stale_issue_pr_ping.py:2445`).
- `title_prefix.js`: `DEFAULT_PREFIX_LABELS = { python: 'Python', '.NET': '.NET' }`, `BREAKING_PREFIX = '[BREAKING]'`; exports `addTitlePrefix`, `addBracketPrefix`, `hasBracketPrefix`, `syncBreakingChangeLabelFromTitle`, `updateTitleForAddedLabel` (`.github/scripts/title_prefix.js:2649`).

## Tests for automation
Each script has a paired test run via `node --test .github/tests/*.js` or Python (`.github/workflows/github-automation-tests.yml:50`):

- `test_check_team_membership.js` (250 lines), `test_create_github_app_token.js` (228 lines covering JWT `iat: 940, exp: 1540`, base64url `-_8`, repository-scoped token body, opt-in `write`/`read` grants), `test_devflow_fix_ci_workflow.js` (90 lines asserting gateway snapshot, App grants, exact-diff gate), `test_issue_plan_workflow.js` (149 lines for `/plan` acceptance, read-only agent permissions, credit guard), `test_python_api_compatibility.py` (329 lines), `test_python_check_coverage.py` (135 lines: Alpha exempt, Beta enforced, `devui`/`lab` exempt), `test_resolve_integration_test_target.js` (213 lines: two-approval rule, stale/self/read-only rejection), `test_review_command.js` (38 lines: exact `/review` only), `test_set_missing_issue_type.js` (98 lines), `test_stale_issue_pr_ping.py` (298 lines) (`.github/tests/test_check_team_membership.js:3055`, `.github/tests/test_stale_issue_pr_ping.py:4602`).

## Skills and upgrade prompts
`skills/pull-requests/SKILL.md` (`name: pull-requests`) mandates keeping the PR template's exact structure, opening PRs as drafts (`gh pr create ... --draft`), the `ready-for-implementation` agreement rule, `[BREAKING]`/label sync via `label-title-prefix.yml`/`label-pr.yml`, and a review-comment protocol: read comments → plan → wait for user approval → implement → reply to all → resolve threads (`.github/skills/pull-requests/SKILL.md:2902`).

`upgrades/prompts/SemanticKernelToAgentFramework.md` maps `ChatCompletionAgent → ChatClientAgent`, `OpenAIAssistantAgent → assistantsClient.CreateAIAgent()`, `AzureAIAgent → persistentAgentsClient.CreateAIAgent()`, `OpenAIResponseAgent → responsesClient.CreateAIAgent()`, `A2AAgent → AIAgent`, `BedrockAgent → custom implementation`; method `InvokeAsync → RunAsync`, `InvokeStreamingAsync → RunStreamingAsync`, `KernelPlugin → AIFunction`, `AgentInvokeOptions → AgentRunOptions/ChatClientAgentRunOptions`, `InnerContent → RawRepresentation`; validation requires `dotnet build` with zero errors (`.github/upgrades/prompts/SemanticKernelToAgentFramework.md:4926`). Note: this file's chunk body was truncated (47,334 more characters not shown), so only the planning/execution head is grounded here.

## CI and automation workflows
Language CI (triggers verbatim):

- `dotnet-build-and-test.yml` (713 lines): on `pull_request`/`merge_group`/`push` for `main`/`feature*` plus daily `0 0 * * *`; `paths-filter` outputs `dotnetChanges`/`cosmosDbChanges`/`azureStorageChanges`/`foundryHostingChanges`/`coreChanged`; matrices include `net10.0`/`net9.0`/`net8.0`/`net472`; `COVERAGE_THRESHOLD: 80`, `COVERAGE_FRAMEWORK: net10.0` (`.github/workflows/dotnet-build-and-test.yml:1`). Chunk body truncated (20,544 more characters).
- `dotnet-format.yml` (103 lines), `dotnet-integration-tests.yml` (114 lines), `dotnet-verify-samples.yml` (138 lines): format/integration/sample gates (`.github/workflows/dotnet-format.yml:1`).
- `python-tests.yml` (143 lines): matrix `3.10–3.15` × `ubuntu-latest`/`windows-latest`, `uv run poe test -A --junitxml=pytest.xml` (`.github/workflows/python-tests.yml:1`).
- `python-test-coverage.yml` (85 lines): `COVERAGE_THRESHOLD: 85`, runs `uv run poe test -A -C --cov-report=xml:python-coverage.xml -q` then `python_check_coverage.py python-coverage.xml ${{ env.COVERAGE_THRESHOLD }}` (`.github/workflows/python-test-coverage.yml:19`).
- `python-api-compatibility.yml` (132 lines): `pull_request_target` on `python/**`, advisory (`continue-on-error: true`), honors `breaking change` label via `BREAKING_CHANGE_ACKNOWLEDGED` (`.github/workflows/python-api-compatibility.yml:1`).
- `python-code-quality.yml` (144 lines), `python-docs.yml` (40 lines), `python-lab-tests.yml` (99 lines), `python-openai-dependency-bounds.yml` (65 lines), `python-release.yml` (132 lines): quality/docs/lab/bounds/release lanes.
- `codeql-analysis.yml` (70 lines): `push` to `main`/`experimental*`/`*-development` plus weekly `17 11 * * 2`, matrix `["csharp", "python"]` (`.github/workflows/codeql-analysis.yml:5076`).
- `markdown-link-check.yml` (42 lines): on `**.md` PRs + daily, runs `umbrelladocs/action-linkspector` with `config_file: ".github/.linkspector.yml"` (`.github/workflows/markdown-link-check.yml:1`).

Agentic and triage automation:

- `devflow-fix-ci.yml` (496 lines): `issue_comment` `created` containing `/fix`; `snapshot` → `authorize` (App token `contents: read`, `issues: write`, `pull-requests: write`, team check, pinned controller) → `repair` → `publish` with exact-diff gate (`patch_sha256`, `environment: devflow-pr-repair-publish`) (`.github/workflows/devflow-fix-ci.yml:5146`). Chunk body truncated (12,178 more characters).
- `devflow-pr-review.yml` (273 lines): `pull_request_target` (opened/reopened/ready_for_review) + `/review` comments + `workflow_dispatch(pr_number)`; two-lane concurrency `review` vs `gate`; safe base-only checkout plus private DevFlow checkout running `scripts/trigger_pr_review.py --review-compare --no-require-comment-selection` (`.github/workflows/devflow-pr-review.yml:5407`).
- `issue-plan.md` (163 lines) + `issue-plan.lock.yml` (1924 lines): `/plan` on issue comments, read-only agent (`contents/issues/pull-requests: read`, `copilot-requests: write`), single `add_comment` safe output, daily credit guard, no failure-issues (`.github/workflows/issue-plan.md:1`). Lock-file body truncated (116,738 more characters).
- `issue-triage.yml` (283 lines), `label-issues.yml` (142 lines, `issues: opened/reopened`), `label-pr.yml` (60 lines, `pull_request_target` + `actions/labeler`), `label-title-prefix.yml` (32 lines calling `updateTitleForAddedLabel`), `merge-gatekeeper.yml` (119 lines waiting on required checks with `IGNORED_NAMES` including advisory `Public API Compatibility`), `stale-issue-pr-ping.yml` (67 lines: daily cron, inputs `days_threshold` default `'4'` / `dry_run`, runs `stale_issue_pr_ping.py`), `integration-tests-manual.yml` (136 lines: `pr-number`/`branch` dispatch resolving to immutable SHAs), `github-automation-tests.yml` (85 lines), `promote-shipped-apis.yml` (126 lines), `python-dependency-maintenance.yml` (439 lines, truncated), `python-integration-tests.yml` (770 lines, truncated), `python-merge-tests.yml` (1010 lines, truncated), `python-sample-validation.yml` (946 lines, truncated).

Dependabot schedule (`.github/dependabot.yml:1325`):

| Ecosystem | Directory | Interval |
|---|---|---|
| `nuget` (excludes `samples/**`) | `dotnet/` | cron `0 8 * * 4,0` (Thu+Sun) (`.github/dependabot.yml:1328`) |
| `pip` / `uv` | `python/`, `python/packages/lab/` | weekly Thursday (`.github/dependabot.yml:1382`) |
| `npm` | DevUI + 3 sample frontends | weekly Thursday (`.github/dependabot.yml:1479`) |
| `github-actions` | `/`, `/.github/actions/*` | weekly Sunday (`.github/dependabot.yml:1494`) |

Groups include `agent-memory`, `aspire`, `azure-ai-agentserver`, `agui`, `opentelemetry`, `pytest`, `python-type-checkers`, `codeql-actions`, `artifact-actions`; `cooldown: default-days: 7` (`.github/dependabot.yml:1339`).

Truncated files in this chunk (contents beyond the shown head are not claimed): `.github/tests/test_python_api_compatibility.py` (+740 chars), `.github/upgrades/prompts/SemanticKernelToAgentFramework.md` (+47,334 chars), `.github/workflows/devflow-fix-ci.yml` (+12,178 chars), `.github/workflows/dotnet-build-and-test.yml` (+20,544 chars), `.github/workflows/issue-plan.lock.yml` (+116,738 chars), `.github/workflows/python-dependency-maintenance.yml` (+7,001 chars), `.github/workflows/python-integration-tests.yml` (+15,992 chars), `.github/workflows/python-merge-tests.yml` (+26,767 chars), `.github/workflows/python-sample-validation.yml` (+26,179 chars).

**Covers:** `.github/.linkspector.yml`, `.github/CODEOWNERS`, `.github/ISSUE_TEMPLATE/` (config, dotnet-issue, feature-request, general-issue, python-issue), `.github/actions/` (free-runner-disk-space, github-app-token + create-token.js, python-setup, sample-validation-save-playbooks, sample-validation-setup, setup-local-mcp-server), `.github/aw/actions-lock.json`, `.github/copilot-instructions.md`, `.github/dependabot.yml`, `.github/labeler.yml`, `.github/pull_request_template.md`, `.github/scripts/` (check_python_api_compatibility, check_team_membership, python_check_coverage, resolve_integration_test_target, review_command, set_missing_issue_type, stale_issue_pr_ping, title_prefix), `.github/skills/pull-requests/SKILL.md`, `.github/tests/`, `.github/upgrades/prompts/SemanticKernelToAgentFramework.md`, `.github/workflows/` (30 workflow files listed above)
