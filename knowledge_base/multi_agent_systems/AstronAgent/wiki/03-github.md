[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# .github
**In one sentence:** The `.github` component defines all GitHub-side automation for astron-agent — issue forms, PR/review conduct, CI/build/release workflows, reward accounting scripts, and per-language quality standards.
## Key points
- Six issue forms under `.github/ISSUE_TEMPLATE/` structure intake: `bug_report.yml:10` (`name: "🐞 Bug Report"`), `feature_request.yml:130`, `general_issue.yml:200`, `her-hack-astron-challenge.md:290`, `reward-task.yml:470`, and `workflow_example.yml:534`, with `config.yml:118` setting `blank_issues_enabled: false`.
- `code_owners:721` assigns catch-all reviewers (`* @scguoi @wowo_zZ @shuanchengtang @hellovigoss`) plus path owners such as `/core/agent @dm57 @byliu` (`.github/code_owners:726`) and `/core/workflow @Kexinist @hygao1024` (`.github/code_owners:732`).
- `pull_request_template.md:738-768` requires `Summary`, `Type of Change`, `Related Issue`, `Changes`, `Testing`, `Screenshots (if applicable)`, and a `Checklist` including `Code follows project coding standards`.
- Ten workflows under `.github/workflows/` automate CI (`ci.yml:2851` `name: 🚀 CI Pipeline`), multi-arch image builds (`build-push.yml:2494`), semver releases (`release.yml:3555`), CodeQL (`codeql-security-analysis.yml:3353`), Pages docs (`deploy-pages.yml:3459`), examples lint (`examples-lint.yml:3524`), Claude review/assistant (`claude-review.yml:3223`, `claude.yml:3287`), and reward claim/statistics (`claim-issue-reward.yml:3171`, `statistic-member-reward.yml:3880`).
- `ci.yml:2877-2949` auto-detects projects (`console/backend/pom.xml`, `console/frontend/package.json`, `core/tenant/go.mod`, seven Python `pyproject.toml`/`requirements.txt` paths) into a `check`/`test` matrix with per-language toolchains pinned in `ci.yml:3065-3077` (e.g. `black==24.4.2`, `mypy==1.18.2`, `pylint==3.1.0`).
- Bilingual quality gates under `.github/quality-requirements/` pair `branch-commit-standards.md:968` with `branch-commit-standards-zh.md:774` and `code-requirements.md:1209` with `code-requirements-zh.md:1162`, plus eight per-language docs (`langs/go.md:1357`, `java.md:1571`, `python.md:1845`, `typescript.md:2136` and `-zh` twins).
- Deno reward scripts (`.github/scripts/share-reward.ts:2347`, `count-reward.ts:2264`, `type.ts:2481`) split an issue bounty evenly across non-bot PR author/assignees and persist it as annotated `reward-<issue>` / monthly `statistic-YYYY-MM` git tags plus GitHub releases.
---
## Issue templates
Covers `.github/ISSUE_TEMPLATE/bug_report.yml`, `config.yml`, `feature_request.yml`, `general_issue.yml`, `her-hack-astron-challenge.md`, `reward-task.yml`, `workflow_example.yml`.

| File | `name` / title prefix | Auto `labels` | Required inputs |
|---|---|---|---|
| `bug_report.yml:10-15` | `🐞 Bug Report` / `[BUG] ` | `bug` | `bug-description`, `steps-to-reproduce`, `expected-vs-actual`, `environment` (all `validations: required: true`) |
| `feature_request.yml:130-133` | `✨ Feature Request` / `[FEATURE] ` | `enhancement` | `feature-description` (`feature_request.yml:145`), `use-case` (`feature_request.yml:153`) |
| `general_issue.yml:200-205` | `💬 General Issue` / `[GENERAL] ` | `question` | `issue-type` (`general_issue.yml:227`), `description` (`general_issue.yml:245`), `environment` (`general_issue.yml:272`) |
| `her-hack-astron-challenge.md:290-294` | `🌸 HER Hack-Astron 出题` / `HER Hack-Astron #出题｜赛题名称` | `HER Hack-Astron` | Proposer replaces `{{...}}` placeholders; `@FenjuFu` must retitle to `HER Hack-Astron #期号｜赛题名称` before it becomes official (`her-hack-astron-challenge.md:302`) |
| `reward-task.yml:470-474` | `💰 Reward Task` / `[Reward] ` | `reward` | `description`, `currency`, `amount` (`reward-task.yml:485,513,520`); `payer` optional, `source` is an external URL |
| `workflow_example.yml:534-539` | `🧩 Submit a Workflow Example` / `[EXAMPLE] ` | `examples`, `documentation` | `title`, `description`, `category`, `features`, `dsl` (all `required: true`); checklist forces secret scrubbing and import test (`workflow_example.yml:622-627`) |

Verbatim excerpts:
```yml
blank_issues_enabled: false   # config.yml:118
contact_links:                # config.yml:119-122
  - name: 💬 Discussions
    url: https://github.com/iflytek/astron-agent/discussions
```
```yml
- type: dropdown              # bug_report.yml:29-38
  id: severity
  attributes:
    label: Severity Level
    options:
      - Critical - system crash, data loss, or security issue
      - High - major feature broken, significant impact
      - Medium - partial feature break, workaround exists
      - Low - minor or cosmetic issue
```
Reward currency options are fixed (`reward-task.yml:499-512`): `USD $`, `CAD C$`, `AUD A$`, `GBP £`, `EUR €`, `CNY ¥`, `HKD HK$`, `TWD NT$`, `SGD S$`, `KRW ₩`, `JPY ¥`, `INR ₹`, `UAH ₴`. Workflow-example `category` options are (`workflow_example.yml:573-579`): `productivity`, `creative`, `learning`, `entertainment`, `health`, `finance`, `other`.

HER challenge rules verbatim (`her-hack-astron-challenge.md:345-348`): `唯一硬性门槛：本 PR 代码改动记录中，女性贡献者占比 ≥ 50%，方为有效参与`, judged by commit / `Co-authored-by:` records with public `she/her` pronouns; submission layout is `examples/your-agent-name/{README.md, workflow.yml, preview.png}` (`her-hack-astron-challenge.md:384-389`).

## Governance: conduct, owners, PR template
Covers `.github/code_of_conduct.md`, `.github/code_owners`, `.github/pull_request_template.md`.

- Contributor Covenant v2.0 pledge/standards/scope verbatim (`code_of_conduct.md:637-667`); reports go to `ifly_opensource@iflytek.com` (`code_of_conduct.md:671`); four-step ladder `Correction → Warning → Temporary Ban → Permanent Ban` (`code_of_conduct.md:679-701`).
- Owners file verbatim (`code_owners:721-732`):
```
* @scguoi @wowo_zZ @shuanchengtang @hellovigoss
/console/backend @abelzha @vsxd @yun-zhi-ztl @cherrywooo @mingsuiyongheng @likes1234-bro @Omuigix @BillorBear @zyzy0116
/console/frontend @slqcode @wq457 @woicw @ah-wq @ssyamv @hant1 @lantianhemao @snoopyYang
/core/agent @dm57 @byliu
/core/common @dm57
/core/knowledge @zhubin4615
/core/memory @sharphu @hygao1024
/core/plugin @MacGe @Alex-Smith-1234 @Laevata1n
/core/tenant @chenjian01
/core/workflow @Kexinist @hygao1024
```
- PR template sections verbatim (`pull_request_template.md:738-768`): `## Summary`, `## Type of Change` (`Bug fix | New feature | Breaking change | Documentation update | Refactoring`), `## Related Issue`, `## Changes`, `## Testing` (`Existing tests pass | New tests added | Manual testing completed`), `## Screenshots (if applicable)`, `## Checklist` (standards, self-review, docs, breaking changes).

## CI, build, release, and security workflows
Covers `.github/workflows/ci.yml`, `build-push.yml`, `release.yml`, `codeql-security-analysis.yml`, `deploy-pages.yml`, `examples-lint.yml`.

- `ci.yml:2853-2858` triggers on `push`/`pull_request` to `main, master, 'feature/**'` plus `workflow_dispatch`; `concurrency: group: ci-${{ github.ref }}, cancel-in-progress: true` (`ci.yml:2860-2862`).
- `check` job (`ci.yml:2954-3078`) runs per-matrix-type: Java `mvn clean compile + spotless:check + checkstyle:check + spotbugs:check + pmd:check`; TypeScript `npm ci --legacy-peer-deps + prettier --list-different + tsc --noEmit + eslint --quiet`; Go `goimports -l + go vet + gocyclo -over 10 + staticcheck + golangci-lint run`; Python `flake8 --max-line-length 88 --ignore=E203,W503,E501 --max-complexity 10 + isort --check-only --profile black + black --check + mypy (disallow-untyped-defs et al.) + pylint --fail-under=8.0`. `test` job (`ci.yml:3080-3159`) adds JaCoCo (Java), `npm run test:unit`, `go test -coverprofile=coverage.out`, `pytest --cov`.
- `build-push.yml:2496-2513` triggers on `push` to `main, master, bugfix/superteam, feature/localization` plus `workflow_dispatch(push_images: boolean, default: true)`; `detect-and-prepare` maps refs to tags `latest`/`fix`/`localization` and `PLATFORMS="linux/amd64,linux/arm64"` (`build-push.yml:2543-2567`); per-service jobs build `core-tenant` (`build-push.yml:2617`), `core-database` (`build-push.yml:2663`), `core-rpa` (`build-push.yml:2709`), `core-link` (`build-push.yml:2755`), `core-aitools` (`build-push.yml:2801`) from `./core/<path>/Dockerfile` with `VERSION/GIT_COMMIT/BUILD_TIME` build-args and `no-cache: true`.
- `verify-compose-security-contract` (`build-push.yml:2577-2612`) runs `SkillSandboxDeploymentConfigurationTest`, `S3ClientUtilMinioPolicyCompatibilityIT`, `docker/astronAgent/scripts/verify_security_contract.py`, and `helm/astron-agent/tests/verify_tenant_bootstrap.py`.
- `release.yml:3557-3572` triggers on tags `v*.*.*` / `v*.*.*-*` plus `workflow_dispatch(tag: string, prerelease: boolean)`; `prepare-release` validates `^v[0-9]+\.[0-9]+\.[0-9]+` (`release.yml:3625`), detects 8 core Dockerfiles + `console/backend/hub` + `console/frontend` (`release.yml:3637-3676`), and generates a `What's Changed` changelog grouped `New Features / Fixes / Improvements` by `feat|feature` vs `fix|bugfix` title prefix (`release.yml:3737-3769`); build jobs push semver + raw version tags for `core-{tenant,database,rpa,link,aitools,agent,knowledge,workflow}` (`release.yml:3781-3789`) and `console-hub` (`release.yml:3834`).
- `codeql-security-analysis.yml:3353-3361` (`name: "CodeQL Advanced"`) runs on push/PR to `main, master, 'feature/**'` plus weekly `cron: '18 7 * * 3'`; matrix (`codeql-security-analysis.yml:3392-3402`) covers `actions(none)`, `go(autobuild)`, `java-kotlin(none)`, `javascript-typescript(none)`, `python(none)` via `github/codeql-action/init@v3` + `analyze@v3`.
- `deploy-pages.yml:3461-3469` deploys on `push` to `main/master` touching `docs/**` (env `DOCS_BASE: /astron-agent/`, `npm run docs:build`, artifact `./docs/.vitepress/dist`); `examples-lint.yml:3527-3549` runs `node examples/scripts/lint.mjs` on PRs/pushes touching `examples/**`.
- Truncated in source chunk: `build-push.yml` cuts off at chunk line 2844 (14425 chars omitted), `ci.yml` at chunk line 3164 (8151 chars omitted), `release.yml` at chunk line 3873 (4039 chars omitted); claims above cover only the visible portions.

## Claude automation workflows
Covers `.github/workflows/claude-review.yml`, `.github/workflows/claude.yml`.

- `claude-review.yml:3225-3227` triggers on `pull_request_target: [opened, synchronize]`; gate `author_association in [MEMBER, OWNER, COLLABORATOR]` (`claude-review.yml:3237-3238`); step uses `anthropics/claude-code-action@v1` with `model: claude-opus-4-6`, `ANTHROPIC_BASE_URL: https://subus.imds.ai/`, `track_progress: true`, Chinese-language review prompt, and `allowedTools "mcp__github_inline_comment__create_inline_comment,Bash(gh pr comment:*),Bash(gh pr diff:*),Bash(gh pr view:*)"` (`claude-review.yml:3257-3281`).
- `claude.yml:3289-3297` triggers on `issue_comment[created]`, `pull_request_review_comment[created]`, `issues[opened, assigned]`, `pull_request_review[submitted]`; fires only when a MEMBER/OWNER/COLLABORATOR writes `@claude` (`claude.yml:3301-3312`); same action/model/base-URL with wider `allowedTools` adding `Bash(gh issue:*),Bash(gh search:*),Bash(gh label:*)` (`claude.yml:3335-3336`).

## Reward automation scripts and workflows
Covers `.github/scripts/count-reward.ts`, `deno.json`, `share-reward.ts`, `type.ts`, `.github/workflows/claim-issue-reward.yml`, `statistic-member-reward.yml`.

- Record shape verbatim (`type.ts:2481-2488`):
```ts
export interface Reward {
  issue: string;
  payer: string;
  payee: string;
  currency: string;
  reward: number;
  source?: string;
}
```
- `share-reward.ts:2356-2364` reads argv `repositoryOwner, repositoryName, issueNumber, payer, currency, reward, source`; GraphQL query fetches `closedByPullRequestsReferences(first: 10){url merged mergeCommit{oid}}` (`share-reward.ts:2371-2387`), selects first `merged == true` via `gh api graphql ... --jq ... | head -n 1` (`share-reward.ts:2388-2393`); `isBotUser` drops `copilot`/`[bot]`/`github-actions[bot]` logins (`share-reward.ts:2411-2419`); per-user share is `(rewardNumber / users.length).toFixed(2)` (`share-reward.ts:2444`); writes annotated tag `reward-${issueNumber}` at `mergeCommitSha` and posts `## Reward data` YAML comment (`share-reward.ts:2458-2475`).
- `count-reward.ts:2271-2333` lists `git tag --list "reward-*"`, filters to last month via `makeDateRange(formatDate(changeMonth(Date.now(), -1)))`, concatenates `git tag -l --format="%(contents)"`, `YAML.parse` → `Object.groupBy(rewards, payee)` → per-currency sums, then tags `statistic-YYYY-MM` and creates a `gh release` with the YAML summary.
- `claim-issue-reward.yml:3172-3188` triggers on `issues[closed]` when label contains `reward`; parses the issue with `stefanbuck/github-issue-parser` against `reward-task.yml`, then runs `deno ... .github/scripts/share-reward.ts owner name number payer currency amount source` with `deno-version: v2.x`. `statistic-member-reward.yml:3882-3922` runs monthly (`cron: "0 0 1 * *"`), skips when `git log statistic-*..HEAD` is empty (`NEW_COMMITS` flag), else runs `count-reward.ts`. `deno.json:2339-2341` is `{"nodeModulesDir": "none"}`.

## Quality requirements (branch, commit, per-language)
Covers `.github/quality-requirements/branch-commit-standards.md`, `branch-commit-standards-zh.md`, `code-requirements.md`, `code-requirements-zh.md`, `langs/{go,java,python,typescript}{,-zh}.md`.

| Doc | Branch types (both languages) | Commit types |
|---|---|---|
| `branch-commit-standards.md:976-986` / `-zh.md:782-792` | `main`, `develop`, `feature/…`, `bugfix/…`, `hotfix/…`, `design/…`, `refactor/…`, `test/…`, `doc/…` | `feat, fix, docs, style, refactor, perf, test, build, ci, chore, revert` (`branch-commit-standards.md:1024-1036`) |

- Commit format verbatim (`branch-commit-standards.md:1040-1046`): `<type>(<scope>): <description>` + optional body/footer; title ≤50 chars, body ≤72/line, present tense; workflow `make dev-setup → make new-feature → make fmt && make check → make safe-push → PR → review → merge` with `🚫 No direct push to main/develop` (`branch-commit-standards.md:1107-1121`).
- Language index tables: `code-requirements.md:1215-1220` (EN) / `code-requirements-zh.md:1168-1173` (ZH) map Go → `make fmt-go/check-go` (`gofmt+goimports+gofumpt+golines+staticcheck+golangci-lint`), Java → `make fmt-java/check-java` (`spotless+checkstyle+spotbugs+pmd`), Python → `make fmt-python/check-python` (`black+isort+flake8+mypy+pylint`), TypeScript → `make fmt-typescript/check-typescript` (`prettier+eslint+tsc`); unified entry `make format` / `make check`.
- Per-language gates: Go line ≤120, `gocyclo ≤10`, `funlen lines: 50` (`langs/go.md:1396-1403`, `1433-1437`); Java Google Style, line ≤120, function ≤10 / class ≤40, method ≤50 lines, ≤7 params, class ≤500 lines (`langs/java.md:1607-1616`); Python `line-length = 88`, `mypy disallow_untyped_defs = true`, pylint `max-args = 7, max-locals = 15, max-returns = 6, max-branches = 12, max-statements = 50` (`langs/python.md:1881-1889`, `1921-1978`); TypeScript `.prettierrc printWidth: 80` + `complexity: ['error', 10]` + `strict/noImplicitAny/noUnusedLocals/noUnusedParameters` (`langs/typescript.md:2211-2250`).

**Covers:** `.github/ISSUE_TEMPLATE/`, `.github/code_of_conduct.md`, `.github/code_owners`, `.github/pull_request_template.md`, `.github/quality-requirements/`, `.github/scripts/`, `.github/workflows/`
