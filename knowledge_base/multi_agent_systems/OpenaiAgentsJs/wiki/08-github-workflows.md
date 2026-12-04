[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# .github
**In one sentence:** The `.github` component owns repo automation — issue/PR templates, code ownership, Dependabot policy, Codex prompts/schemas, and the CI/CD workflows for test, docs, CodeQL, changesets, releases, and stale-issue cleanup.
## Key points
- Assigns all paths to `@openai/sdks-team` via a single `CODEOWNERS` rule `.github/CODEOWNERS:1`.
- Provides four issue templates — `bug_report.md`, `feature_request.md`, `model_provider.md`, `question.md` — that gate reports on docs search and collect SDK/runtime/OS/model debug fields `.github/ISSUE_TEMPLATE/bug_report.md:1`, `.github/ISSUE_TEMPLATE/model_provider.md:1`.
- Enforces a PR checklist in `pull_request_template.md` requiring `pnpm test`, `pnpm test:examples`, conditional `pnpm test:integration`, `run.sh` verification, `/review`, and `pnpm changeset` `.github/PULL_REQUEST_TEMPLATE/pull_request_template.md:12`.
- Pins toolchain automation via `.github/codex/prompts/pnpm-upgrade.md:1` and validates changesets against the JSON schema requiring `ok`, `errors`, `warnings`, `required_bump` with `patch|minor|major|none` `.github/codex/schemas/changeset-validation.json:3`.
- Groups monthly npm and GitHub Actions updates with a 7-day ordinary-update cooldown in `dependabot.yml` `.github/dependabot.yml:1`.
- Runs fork-safe changeset validation plus package/documentation/project label sync on `pull_request_target` in `changeset.yml` `.github/workflows/changeset.yml:1`.
- Gates merges on zero CodeQL findings for `actions` and `javascript-typescript` with SARIF rejected as errors in `codeql.yml` `.github/workflows/codeql.yml:41`.
- Chains release automation from CI-gated `release.yml` to version-bump tag creation from `packages/agents/package.json` in `release-tag.yml` `.github/workflows/release.yml:1`, `.github/workflows/release-tag.yml:44`.
---
## Ownership
Single owner for the whole tree:

```text
* @openai/sdks-team
```
`.github/CODEOWNERS:1`

**Covers:** `.github/CODEOWNERS`
## Issue templates
Four templates in `.github/ISSUE_TEMPLATE/`:

| File | `name` / `about` | Distinguishing fields |
|---|---|---|
| `bug_report.md` | `Bug report` / `Report a bug` | SDK version, related packages (`openai`, `zod`, `@openai/agents-extensions`), runtime, OS, model/provider, latest-release repro, consistency, stack trace, minimal `Agent`/`run` repro `.github/ISSUE_TEMPLATE/bug_report.md:12` |
| `feature_request.md` | `Feature request` / `Suggest an idea`, label `enhancement` | Docs link + `Describe the feature` prompt only `.github/ISSUE_TEMPLATE/feature_request.md:72` |
| `model_provider.md` | `Custom model providers` / non-OpenAI models | Adds `Integration method (e.g. OpenAI-compatible endpoint, AI SDK adapter, custom ModelProvider, or direct Model implementation)` plus AI-SDK package fields `.github/ISSUE_TEMPLATE/model_provider.md:93` |
| `question.md` | `Question` / `Questions about the SDK`, label `question` | Docs link + `Question` prompt only `.github/ISSUE_TEMPLATE/question.md:154` |

Verbatim frontmatter (bug report):

```markdown
---
name: Bug report
about: Report a bug
title: ''
labels: ''
assignees: ''
---
```
`.github/ISSUE_TEMPLATE/bug_report.md:15`

Verbatim repro skeleton required by bug/model-provider templates:

```typescript
import { Agent, run } from '@openai/agents';

const agent = new Agent({
  name: 'Example agent',
  instructions: '...',
  // Add the model and any other settings needed to reproduce the bug.
});

const result = await run(agent, '...');
console.log(result.finalOutput);
```
`.github/ISSUE_TEMPLATE/bug_report.md:54`

**Covers:** `.github/ISSUE_TEMPLATE/bug_report.md`, `.github/ISSUE_TEMPLATE/feature_request.md`, `.github/ISSUE_TEMPLATE/model_provider.md`, `.github/ISSUE_TEMPLATE/question.md`
## Pull request template
Requires `Summary`, `Test plan`, `Issue number (e.g. "Closes #1234")`, and this checklist verbatim `.github/PULL_REQUEST_TEMPLATE/pull_request_template.md:175`:

```markdown
### Checks

- [ ] I've added new tests (if relevant)
- [ ] I've added/updated the relevant documentation
- [ ] I've run `pnpm test` and `pnpm test:examples`
  - [ ] (If you made a major change) I've run `pnpm test:integration` [(see details)](https://github.com/openai/openai-agents-js/tree/main/integration-tests)
- [ ] I've run `.agents/skills/code-change-verification/scripts/run.sh`
- [ ] I've confirmed all verification steps pass
- [ ] If using Codex, I've run `/review` before submitting this PR
- [ ] I've added a changeset using `pnpm changeset` to indicate my changes
```

**Covers:** `.github/PULL_REQUEST_TEMPLATE/pull_request_template.md`
## Codex prompt and changeset schema
Scheduled pnpm-refresh prompt (10 lines), verbatim core `.github/codex/prompts/pnpm-upgrade.md:202`:

```markdown
You are running in CI for the scheduled pnpm toolchain refresh.

Follow the `$pnpm-upgrade` skill instructions from the repo root. Key points:

- Update pnpm via `pnpm self-update` (or `corepack prepare pnpm@latest --activate`), record PNPM_VERSION.
- Update `package.json` packageManager to match.
- Fetch the latest `pnpm/action-setup` tag via GitHub API; use it when editing workflows.
- Manually edit each workflow that uses pnpm/action-setup to set the tag and pnpm version (no blanket regex replacements).
- Do not commit or push; leave changes unstaged. Keep output brief; tests are not required.
```

Changeset-validation output schema (27 lines), verbatim shape `.github/codex/schemas/changeset-validation.json:217`:

```json
{
  "type": "object",
  "required": ["ok", "errors", "warnings", "required_bump"],
  "properties": {
    "ok": { "type": "boolean" },
    "errors": { "type": "array", "items": { "type": "string" } },
    "warnings": { "type": "array", "items": { "type": "string" } },
    "required_bump": { "type": "string", "enum": ["patch", "minor", "major", "none"] }
  },
  "additionalProperties": false
}
```

**Covers:** `.github/codex/prompts/pnpm-upgrade.md`, `.github/codex/schemas/changeset-validation.json`
## Dependabot
`version: 2` with two `monthly` 09:00 UTC groups at `/`, each with a 7-day cooldown `.github/dependabot.yml:247`:

| `package-ecosystem` | Group | `patterns` / `update-types` |
|---|---|---|
| `npm` | `npm-minor-patch` (`applies-to: version-updates`) | `*`, `minor` + `patch` |
| `github-actions` | `github-actions` | `*` (all updates) |

Verbatim cooldown comment: `# Match the seven-day ordinary-update policy in pnpm-workspace.yaml.` and `# Dependabot cooldowns do not apply to security updates` `.github/dependabot.yml:259`.

**Covers:** `.github/dependabot.yml`
## Workflows: changeset validation and labeling
`.github/workflows/changeset.yml` (247 lines): `name: Changeset`, `on: pull_request_target` for `main` on opened/reopened/synchronize/edited/labeled/unlabeled, repo-guarded by `github.repository == 'openai/openai-agents-js'` `.github/workflows/changeset.yml:287`.

| Step | What it does |
|---|---|
| `Resolve PR context` (`actions/github-script`) | Captures `pr_number`, `base_sha`, `head_sha`, `head_repo`, `is_fork` without running fork code `.github/workflows/changeset.yml:308` |
| `Checkout base` + `Fetch PR head` | Checks out `base_sha` with `persist-credentials: false`, then `git fetch` of head SHA only `.github/workflows/changeset.yml:327` |
| `Install pnpm` / `Setup Node` (22) | Toolchain for the lite check `.github/workflows/changeset.yml:343` |
| `Run lightweight changeset check` | `pnpm changeset:validate-lite -- --base <base_sha> --head <head_sha>` `.github/workflows/changeset.yml:352` |
| `Sync package labels` | Diffs `.changeset/*.md` frontmatter against `packageToLabel` map (`@openai/agents-core`, `@openai/agents-openai`, `@openai/agents-realtime`, `@openai/agents-extensions`), adds `documentation` for `docs/`, `project` for `eslint.config.mjs`, `pnpm-workspace.yaml`, `tsc-multi.json`, `tsconfig*.json`, `vitest*.ts`, `.agents/`, `.github/`, `scripts/`, preserves non-managed labels `.github/workflows/changeset.yml:358` |

**Covers:** `.github/workflows/changeset.yml`
## Workflows: CodeQL, docs, stale issues
- `codeql.yml` (99 lines): `CodeQL merge protection` on `pull_request` to `main` (opened/synchronize/reopened/ready_for_review) plus `merge_group/checks_requested`, matrix `actions` + `javascript-typescript`, `build-mode: none`, `upload: never`, fails the job with `::error file=...,line=...` annotations when any SARIF `results` array is non-empty `.github/workflows/codeql.yml:538`.
- `docs.yml` (63 lines): `Deploy Docs to GitHub Pages` on `push` to `main` touching `docs/**`, on `pull_request` touching `docs/**`, and `workflow_dispatch`; `build` runs `pnpm build:ci`, `pnpm docs:scripts:check`, `pnpm -F docs-code build-check`, `pnpm docs:build`, uploads `docs/dist/`; `deploy` only on `push` to `refs/heads/main` via `actions/deploy-pages` with `pages: write` + `id-token: write` `.github/workflows/docs.yml:641`.
- `issues.yml` (29 lines): daily `30 1 * * *` stale cleanup via `actions/stale`; issues stale after 7d / closed after 3d for labels `question,needs-more-info`; PRs stale after 10d / closed after 7d; exemptions `skip-stale` `.github/workflows/issues.yml:708`.

| Parameter | Issues | PRs |
|---|---|---|
| `days-before-stale` | 7 (`days-before-issue-stale`) | 10 (`days-before-pr-stale`) |
| `days-before-close` | 3 (`days-before-issue-close`) | 7 (`days-before-pr-close`) |
| `stale-label` / messages | `stale` / 7-day notice | `stale` / 10-day notice |

**Covers:** `.github/workflows/codeql.yml`, `.github/workflows/docs.yml`, `.github/workflows/issues.yml`
## Workflows: release, repo skills, CI
- `release-tag.yml` (53 lines): on `push` to `main`, tags `v<version from packages/agents/package.json>` only when the head commit message starts `chore: update versions` by `github-actions[bot]`, skipping existing tags `.github/workflows/release-tag.yml:741`.
- `release.yml` (64 lines): `Changesets Release` on successful `CI` `workflow_run` for `main` with SHA match; `version` job runs `pnpm install`, `pnpm build:ci`, then `changesets/action` with `commit-message: 'chore: update versions'`, `version-script: pnpm bump-version`, `publish-script: pnpm ci:publish` plus npm provenance `.github/workflows/release.yml:798`.
- `repo-skills.yml` (52 lines): `Repository skill tests` on `push`/`pull_request` touching skill paths (`.agents/skills/implementation-kickoff`, `implementation-final-review`, `sensitive-logging-audit`, `changeset-validation`, `CONTRIBUTING.md`, `package.json`, `pnpm-lock.yaml`, `pnpm-workspace.yaml`, `.npmrc`, `scripts/run-repo-skill-tests.mjs`); installs with `pnpm install --frozen-lockfile --ignore-scripts` (Node 22, Python 3.12) and runs `pnpm test:repo-skills` `.github/workflows/repo-skills.yml:866`.
- `test.yml` (315 lines, truncated in source — see note): `name: CI` on `push` to `main` and all `pull_request`s; `changes` job skips CI for docs/meta-only diffs via `IGNORED_PREFIXES` (`docs/`, `.agents/`, `.github/ISSUE_TEMPLATE/`, `.github/PULL_REQUEST_TEMPLATE/`, `.github/codex/`, `.husky/`) with `CI_RELEVANT_PREFIXES` (`.agents/skills/code-change-verification/`, `docs/src/scripts/`) and root `*.md`; `test` matrix `node-version: ['22', '24.3.x']` runs `pnpm api-contract:source`, `pnpm build:ci`, `pnpm -r -F "@openai/*" dist:check`, `pnpm api-contract:dist`, `pnpm lint`, `pnpm docs:scripts:check`, `pnpm -r build-check`, memory Prisma tests, `pnpm test`, and a local-verdaccio API-contract check; `windows-sandbox-paths` validates sandbox path suites; `coverage` enforces `lines/statements/functions ≥ 85`, `branches ≥ 80` from `coverage/coverage-summary.json` `.github/workflows/test.yml:922`.

Truncation note: the chunk cuts `test.yml` mid-coverage-threshold script at chunk line 1226 (`... (truncated, 393 more characters)`); the thresholds table above uses the visible `thresholds` object, and any post-truncation steps are not described.

**Covers:** `.github/workflows/release-tag.yml`, `.github/workflows/release.yml`, `.github/workflows/repo-skills.yml`, `.github/workflows/test.yml`

**Covers:** `.github/CODEOWNERS`, `.github/ISSUE_TEMPLATE/`, `.github/PULL_REQUEST_TEMPLATE/`, `.github/codex/`, `.github/dependabot.yml`, `.github/workflows/`
