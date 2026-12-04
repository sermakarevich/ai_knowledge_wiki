[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# .dev and .github
**In one sentence:** `.dev/docker-compose.yaml` provisions local backing services (Postgres/pgvector, Qdrant, Redis, Pub/Sub emulator) while `.github/` encodes ownership, issue/PR intake, reusable actions, agent prompts, CI guard scripts, and the full GitHub Actions workflow fleet.
## Key points
- `.dev/docker-compose.yaml:12` pins `pgvector/pgvector:0.8.4-pg16` (pgvector 0.8.0+ required for halfvec support) and exposes it on `5432:5432` with `POSTGRES_USER/PASSWORD/DB` defaults (`.dev/docker-compose.yaml:14-21`).
- `.dev/docker-compose.yaml:23-43` adds three more local services: `qdrant` (`qdrant/qdrant:latest` on `6333:6333`), `redis` (`redis` on `6379:6379`), and `pubsub-emulator` (`gcloud beta emulators pubsub start --host-port=0.0.0.0:8085` on `8085:8085`).
- `.github/CODEOWNERS:64` sets the default fallback `* @abhiaiyer91 @wardpeet` with “last matching pattern wins”, then assigns per-area owners (e.g. `/packages/core/src/agent/ @TylerBarnes @CalebBarnes @abhiaiyer91` at `.github/CODEOWNERS:74`, `/stores/ @NikAiyer @abhiaiyer91` at `.github/CODEOWNERS:201`, `/docs/ @LekoArts @PaulieScanlon @bookercodes` at `.github/CODEOWNERS:255`).
- Issue intake disables blank issues (`.github/ISSUE_TEMPLATE/config.yml:1`) and routes to four typed forms — `bug_report.yml`, `documentation.yml`, `feature_request.yml`, `integration_request.yml` — each requiring maintainer approval before PRs and (for bugs) a mandatory minimal reproduction link (`.github/ISSUE_TEMPLATE/bug_report.yml:317-324`).
- `PULL_REQUEST_TEMPLATE.md:52` requires a linked issue (“PRs without linked issues will be closed”), a type-of-change checklist, and confirmations for docs, tests, and Coderabbit comments (`.github/PULL_REQUEST_TEMPLATE.md:554-569`).
- Three composite actions standardize CI setup: `app-auth` mints a GitHub App token plus `.netrc`/git config (`.github/actions/app-auth/action.yaml:575-676`), `setup-pnpm-node` pins Node/pnpm with store-corruption recovery (`.github/actions/setup-pnpm-node/action.yaml:709-797`), and `turbo-changed` compares Turborepo task hashes HEAD vs `origin/main` including transitive deps (`.github/actions/turbo-changed/action.yaml:809-962`).
- `.github/scripts/` are executable CI gates (changeset-package validity, deleted-docs redirects, package README/docs-link rules, workspace/experiment/studio routing, Discord release, template sync, `package.json`/examples/redirect/AGENTS.md validation), each paired with `node:test`/`vitest` contract tests; `.github/workflows/` (30+ files) fans out to prebuild, lint/QA, test matrices, E2E tiers, releases, and automation (see tables below).
---
## .dev — local backing services
Verbatim (` .dev/docker-compose.yaml:9-48`):
```yaml
services:
  db:
    # pgvector 0.8.0+ required for halfvec support (Issue #10999)
    image: pgvector/pgvector:0.8.4-pg16
    container_name: 'pg-vector-db'
    ports:
      - '5432:5432'
    environment:
      POSTGRES_USER: ${POSTGRES_USER:-postgres}
      POSTGRES_PASSWORD: ${POSTGRES_PASSWORD:-postgres}
      POSTGRES_DB: ${POSTGRES_DB:-mastra}
    volumes:
      - pgdata:/var/lib/postgresql/data
  qdrant:
    image: qdrant/qdrant:latest
    container_name: 'qdrant-db'
    ports:
      - '6333:6333'
    volumes:
      - qdrant_data:/qdrant/storage
  redis:
    image: redis
    ports:
      - 6379:6379
    volumes:
      - redis_data:/data
  pubsub-emulator:
    image: gcr.io/google.com/cloudsdktool/google-cloud-cli:emulators
    container_name: 'pubsub-emulator'
    command: gcloud beta emulators pubsub start --host-port=0.0.0.0:8085
    ports:
      - '8085:8085'
volumes:
  pgdata:
  qdrant_data:
  redis_data:
```

| Service | Image | Ports | Notes |
|---|---|---|---|
| `db` | `pgvector/pgvector:0.8.4-pg16` | `5432:5432` | `POSTGRES_*` default to `postgres/postgres/mastra`; persists `pgdata` |
| `qdrant` | `qdrant/qdrant:latest` | `6333:6333` | Persists `qdrant_data:/qdrant/storage` |
| `redis` | `redis` | `6379:6379` | Persists `redis_data:/data` |
| `pubsub-emulator` | `gcr.io/google.com/cloudsdktool/google-cloud-cli:emulators` | `8085:8085` | Runs `gcloud beta emulators pubsub start --host-port=0.0.0.0:8085` |

## .github — ownership and intake
Ownership (` .github/CODEOWNERS:57-64`): `# Mastra Monorepo CODEOWNERS`, `# Last matching pattern wins. General patterns first, specific overrides last.`, fallback `* @abhiaiyer91 @wardpeet`. Selected overrides:

| Path pattern | Owners |
|---|---|
| `/packages/core/` | `@abhiaiyer91 @wardpeet` |
| `/packages/core/src/agent/` etc. | `@TylerBarnes @CalebBarnes @abhiaiyer91` (durable/background/workflow slices: `@taofeeq-deru @rase-`) |
| `/packages/cli/`, `/packages/deployer/`, `/deployers/` | `@wardpeet @TheIsrael1 @LekoArts` |
| `/packages/playground/, /packages/playground-ui/` | `@mfrachet @damien-schneider` |
| `/stores/` | `@NikAiyer @abhiaiyer91` |
| `/observability/` | `@epinzur @intojhanurag @DanielSLew` |
| `/docs/` | `@LekoArts @PaulieScanlon @bookercodes` |
| `/e2e-tests/, /scripts/, /templates/, /examples/` | `@wardpeet @abhiaiyer91 @TylerBarnes` |

Issue forms:

| File | `name` / `title` / `labels` | Required fields |
|---|---|---|
| `ISSUE_TEMPLATE/bug_report.yml:286-289` | `Bug Report` / `'[BUG] '` / `['bug']` | Describe the Bug; Steps To Reproduce; Link to Minimal Reproducible Example (required); Expected Behavior; Environment Information (`npx envinfo …` + LLM Provider/Browser); duplicate-search + sufficient-info checkboxes |
| `ISSUE_TEMPLATE/documentation.yml:374-377` | `Documentation Improvement` / `'[DOCS] '` / `['documentation']` | Describe the Improvement Needed; Documentation Type dropdown (`Missing Information`, `Incorrect Information`, `Unclear Explanation`, `Code Example Issue`, `Typo/Grammar`, `Formatting/Structure`, `Other`, `multiple: true`) |
| `ISSUE_TEMPLATE/feature_request.yml:413-416` | `Feature Request` / `'[FEATURE] '` / `['enhancement']` | Problem Statement; Proposed Solution; Component dropdown (`Agents`, `Tools`, `Workflows`, `Studio`, `Memory`, `Workspaces`, `Observability`, `Deployment`, `CLI`, `Server`, `Other`); Example Use Case; verification checkboxes |
| `ISSUE_TEMPLATE/integration_request.yml:503-506` | `Integration Request` / `'[INTEGRATION] '` / `['integration', 'enhancement']` | Service Information (name/website/API docs); Use Case; duplicate-search + public-API checkboxes |
| `ISSUE_TEMPLATE/config.yml:361-368` | — | `blank_issues_enabled: false`; contact links to `https://mastra.ai/docs/` and `https://discord.gg/mastra-ai` |
| `labeler.yml:970-973` | — | `Documentation: [{changed-files: [{any-glob-to-any-file: docs/**}]}]` |

PR template (` .github/PULL_REQUEST_TEMPLATE.md:546-569`):
```md
## Description
## Related issue(s)
<!-- Required: Link to the issue(s) this PR addresses, e.g. with: Fixes #123. PRs without linked issues will be closed. ... -->
## Type of change
- [ ] Bug fix ... / New feature / Breaking change / Documentation update / Code refactoring / Performance improvement / Test update
## Checklist
- [ ] I have linked the related issue(s) in the description above
- [ ] I have made corresponding changes to the documentation (if applicable)
- [ ] I have added tests that prove my fix is effective or that my feature works
- [ ] I have addressed all Coderabbit comments on this PR
```

## .github/actions — reusable composite actions
| Action | Contract |
|---|---|
| `actions/app-auth/action.yaml:575-628` (`'Dane App Auth'`) | Inputs `client-id`, `private-key` (required), `owner`, `repositories`, `skip-token-revoke` (default `'false'`), `permission-contents/issues/pull-requests/checks/statuses/members/administration/organization-administration`; outputs `token`, `app-slug`, `user-id`; wraps `actions/create-github-app-token@bcd2ba4`, resolves bot id via `gh api "/users/<slug>[bot]" --jq .id`, writes `$HOME/.netrc`, sets `user.name '<slug>[bot]'` |
| `actions/setup-pnpm-node/action.yaml:681-725` | Inputs `install-dependencies` (default `'true'`), `package-manager-cache` (default `'true'`), `package-json-file`, `cache-dependency-path`, `version`; steps: `actions/setup-node@04be95c` with `node-version: 24.18.0` (step named `Setup Node.js 22.x`), `pnpm/action-setup@0ebf471`, corrupt-store recovery (delete only `index.db*`/`index-v*.json*`/`index`, `--force` refetch on `ERR_PNPM_MODIFIED_DEPENDENCY`), then `pnpm install --frozen-lockfile [--force]` |
| `actions/turbo-changed/action.yaml:803-828` | Inputs `packages` (required, comma-separated, transitive deps auto-included), `tasks` (default `'build,test'`), `base-ref` (default `'origin/main'`); output `changed`; logic builds `--filter=` args, runs `turbo <task> --dry-run=json`, parses `tasks[] | "<package>#<task>=<hash>"` with `jq`, checks out base ref, diffs hashes, emits `changed=$CHANGED` |
| `workflows/shared-actions/set-pr-status/action.yml:8668-8694` | `name: Set PR Status`; required inputs `status`, `context`, `description`, `sha`, `github_token`; optional `target_url` |

## .github/prompts — agent playbooks
| Prompt | Job |
|---|---|
| `prompts/changeset.prompt.md:987-1008` | `pnpm changeset -s -m "msg" (--major \| --minor \| --patch) pkg-name`; `-s/--skipPrompt` non-interactive, explicit bump per package, `--minor @mastra/core --minor mastra` repeat pattern; `patch/minor/major` semantics; outcome-focused messages, code example required for breaking/feature, one changeset per logical group |
| `prompts/commit.prompt.md:1040-1044` | Conventional commits, concise message + body, ask when unsure, push when done |
| `prompts/gh-bulk-issues.prompt.md:1052-1140` | `$ARGUMENTS` = space-separated issue numbers; per-issue worktree `git worktree add ../$(basename $PWD)-issue-<NUMBER> -b fix/issue-<NUMBER>`, max 2 concurrent `pnpm i && pnpm build`, `mc` headless `pnpx tsx <mastracode>/src/main.ts --timeout 1800 --prompt "/gh-debug-issue <NUMBER>"`, 3-minute poll, `reports/issue-<NUMBER>.md`, restart timed-out workers with diff context, `/gh-new-pr` + `Closes #<NUMBER>`, `/gh-pr-comments`, `gh pr checks` + `/gh-fix-ci` |
| `prompts/gh-debug-issue.prompt.md:1150-1200` | `GH_PAGER=cat gh issue view ${input:issue} --json title,body,comments,labels,assignees,milestone` (+ optional Discord thread fetch); persist `ISSUE_SUMMARY${input:issue}.md`; stages Analyze → Reproduce (user-approved failing test first) → Fix; commits reference `#${input:issue}` |
| `prompts/gh-fix-ci.prompt.md:1213-1235` | `gh pr status` / `gh pr checks`; classify flaky vs bug vs env; fix, run tests locally, commit, push, monitor |
| `prompts/gh-new-pr.prompt.md:1246-1254` | `gh` web-open PR, conventional-commit title (`fix: …`), casual concise description, before/after examples, no lists/headings |
| `prompts/gh-pr-comments.prompt.md:1267-1281` | `GH_PAGER=cat gh pr view --comments`; answer `@coderabbitai` inline (prefix `Vscode says: ` + sign-off), todo-list + user approval for human comments, one commit per fix, push |
| `prompts/make-moves.prompt.md:1292-1313` | `gh issue view $ISSUE --json …`; Analyze → Research → Prove it (reproduction + failing test) |
| `prompts/pr.prompt.md:1326-1380` | changeset CLI (same flags as above) + `gh` web-open PR with conventional title |
| `prompts/ralph-plan.prompt.md:1391-1549` | Interactive `<background>/<setup>/<tasks>/<testing>` ralph-command builder ending with `Output <promise>COMPLETE</promise>`; no `"`/backtick in output |

## .github/scripts — CI guards and automation
| Script | What it enforces |
|---|---|
| `scripts/check-changeset-packages.mjs:1555-1589` | Via `@changesets/cli`/`@manypkg/get-packages` parsers: every `changeset.releases[].name` must be a known workspace package and not in `config.ignore`; else `.changeset/<id>.md: unknown workspace package …` / `… is ignored by Changesets …`; covered by `check-changeset-packages.test.mjs:1605-1669` (accept empty/valid, reject unknown `@internal/core`, ignored-only `@internal/auth`, malformed frontmatter) |
| `scripts/check-clean-worktree.bash:1675-1694` | Fails when `git status --short --untracked-files=all` is non-empty after build (`git diff --stat --exit-code`) |
| `scripts/check-deleted-pages.js:1711-1869` | `getDeletedMdxFiles()` diffs `git diff --name-status <BASE_REF>...HEAD -- docs/src/content` for `D *.mdx`; `filePathToUrlPath()` strips `docs/src/content/en/` + `.mdx` and trailing `/index`; `hasRedirect()` matches `docs/vercel.json` sources after stripping `/:param(ja)?` locale prefix and compiling `:param/*/+/?` to regex; writes `/tmp/missing-redirects.json`, exits 1 when redirects are missing |
| `scripts/check-package-readmes.mjs:1882-2216` | `IGNORE_LIST = ['@internal', '@mastra/memory-integration-tests', '@mastra/longmemeval', '@mastra/mcp-configuration', 'mastra-docs', '@mastra/core', '@mastra/codemod']`, `ALLOW_LIST = ['mastra', 'create-mastra', '@mastra', 'create-factory']`, `REQUIRED_SECTIONS = ['Installation', 'Usage', 'Documentation', 'Changelog', 'Support']`, `REQUIRED_PACKAGE_DOCS = [README.md, CHANGELOG.md]`; `validateReadme()` demands one H1, exact H2 order, non-empty sections, `npm install <name>` or `npx <name>` install command, functional (non-introspection) Usage example, `https://github.com/mastra-ai/mastra/blob/main/<dir>/CHANGELOG.md` link, verbatim `SUPPORT_TEXT` Discord paragraph, resolvable `mastra.ai` docs links and `packages:` frontmatter coverage |
| `scripts/ci-routing.cjs:2570-2778` | `discoverWorkspacePackages()` (all `workspaces/*` minus `_test-utils`); `selectWorkspacePackages()` returns `{all, packages, reason}` with reasons `affected-packages/no-workspace-impact/shared-workspace-input/full-suite/invalid-input/unknown-workspace-package` and reverse-dependent expansion; `qualityAssuranceInputs()` derives `hasAgentsInputs/hasPeerdepsInputs/hasReadmeInputs` + reasons from `AGENTS.md`, `package.json`/`pnpm-*`/changesets/server paths, and eligible READMEs; `validateWorkspacePackages()` rejects duplicates/unknown/non-strings |
| `scripts/discord-release.mjs:3095-3236` | `DISCORD_LIMITS = {description: 4096, title: 256}`, `MASTRA_GREEN = 0x72ff70`; `createPayload({name, tag, url, notes, repository, timestamp, isTest})` builds `Mastra Releases` embed (`New release: <tag> — <name>`, `[Read the full release notes](url)` truncation, `allowed_mentions: {parse: []}`); `sendPayload()` POSTs JSON with 3 attempts, exponential `500 * 2^(attempt-1)` backoff, `429` `retry_after` honor; `main()` reads `RELEASE_*` env, supports `RELEASE_PREVIEW` + `$GITHUB_STEP_SUMMARY`; tested by `discord-release.test.mjs:3248-3356` |
| `scripts/experiment-worker-routing.cjs:3362-3419` | Prefixes `e2e-tests/experiment-worker/`, `e2e-tests/_local-registry-setup/`, `packages/cli/src/commands/experiment/`, `packages/deployer/src/build/` + files `packages/deployer/src/services/deps.ts`, `e2e-tests.yml`, `e2e-experiment-worker.yml`, `prebuild.yml`, `pnpm-lock.yaml` route to experiment E2E; CLI entry files only count when diff matches `/experiment/i`; `scenarioOwners` maps `remote-sandbox/object-store/real-model/hosted-proxy/workspace-browser` to gated/browser jobs; `scheduledJobEnabled`/`dispatchedJobEnabled({tier, scenario, job})` gate `pr/full/gated` tiers |
| `scripts/install-deps.bash:3507-3548` | `BASE_SHA=$1` (required); `git diff --name-only $BASE_SHA HEAD` for `(examples\|e2e-tests\|integration-tests)/.*package.json` (excluding `e2e-tests/*/templates?/`), `pnpm install --no-frozen-lockfile` per dir with its own lockfile; fails if `pnpm-workspace.yaml` mutated, commits `pnpm-lock.yaml` updates |
| `scripts/publish-alpha-tags.js:3557-3597` | `pnpm list -r --json --depth=0` (streamed via `spawn`), then `npm dist-tag add <name>@<version> <tag||alpha>` for every non-private package |
| `scripts/studio-e2e-routing.cjs:3603-3611` | `studioSourcePaths = ['packages/playground/src/', 'packages/playground-ui/src/']`; `studioE2eChanged()` is a pure prefix match (tested strictly, including `playground-e2e`/`playgroundui` non-matches, in `studio-e2e-routing.test.ts:3622-3677`) |
| `scripts/sync-templates.js:3692-3903` | Requires `ORGANIZATION/GITHUB_TOKEN/USERNAME/EMAIL`; per `templates/*` dir reads `package.json.description`, `octokit.repos.get/createInOrg/update`, wipes a `.temp/<repo>` clone except `.git`, `copySync(templatePath, tempDir)`, `git add/commit "Update template from monorepo (main)"/push origin main` |
| `scripts/validate-agents-md.mjs:3909-3936` | `globby(['**/AGENTS.md', '!**/node_modules/**'])`, `estimateTokenCount(content)` via `tokenx`, `TOKEN_LIMIT = 500`, exit 1 over limit |
| `scripts/validate-examples.js:3948-4030` | Globs `examples/**/package.json` (minus `examples/dane/**`); rejects `workspace:` deps, requires `pnpm.overrides` for every `@mastra/*`/`mastra` dep (except `mastra-ai-sdk-v5-use-chat-example`), requires sibling `pnpm-lock.yaml` |
| `scripts/validate-pkg-json.mjs:4039-4187` | Same allow/ignore shape (`IGNORE_LIST` + `['@mastra/server-adapters-test-suite']`, `ALLOW_LIST = ['mastra', 'create-mastra', '@mastra']`); demands `files ⊇ ['dist']`, `repository = {type: 'git', url: 'git+https://github.com/mastra-ai/mastra.git', directory: <relDir>}`, `homepage = 'https://mastra.ai'`, `bugs.url = 'https://github.com/mastra-ai/mastra/issues'`, `engines.node` |
| `scripts/validate-redirects.js:4201-4326` | `MASTRA_DEPLOYMENT_URL || 'https://mastra.ai'`; maps each `docs/vercel.json` redirect `destination` to local `docs/src/content/en/**.mdx` candidates (strips `#anchor` and `/vN[.M]/`), reports `OK/SKIPPED (:path* or /llms.txt)/BROKEN/DUPLICATE SOURCE`, exits 1 on broken/duplicates |
| `scripts/vitest.config.ts:4332-4340` | `root = import.meta.url '.'`, `test.include = ['**/*.test.ts']` |

Truncated in the chunk (contents cut, not guessed): `check-package-readmes.mjs` tail past `getMastraDocsRou…`, all of `check-package-readmes.test.mjs` past the changelog-URL test, `ci-routing.test.ts` tail past the readme-routing block, `workflows/data/first-time-contributor-pr-test.json` body past `base.repo`, `e2e-experiment-worker.yml` tail, `e2e-tests.yml` body, `lint.yml` tail, `npm-publish.yml` body, `prebuild.yml` body, and `secrets.test-workspaces.yml` tail.

## .github/workflows — pipelines
Every workflow below gates on `github.repository == 'mastra-ai/mastra'` unless noted; runners are `starsling-ubuntu-24.04(-2)`.

| Workflow | Trigger → jobs |
|---|---|
| `2027dev-evals.yml:4346-4560` | `deployment_status` (Vercel `Preview – mastra-docs-1.x` success) → `resolve-pr` (HTTPS `*.vercel.app` check, exactly one open non-fork PR at deployment SHA) → `detect` (validates trusted `.github/workflows/data/2027dev-evals.json:5054-5062` entries `{title, promptId, paths}` and maps changed `docs/` paths to eval matrix) → `eval` (`team2027/evals-action@07eec41`, `prompt-id` + `url-map: {"mastra.ai": TARGET_URL}`) |
| `workflows/README.md:4565-4588` | Policy note: add `if: github.repository == 'mastra-ai/mastra'` (combined with existing conditions) to stop fork runs |
| `backport-auto.yml:4593-4647` | `pull_request_target closed→main` + `cherry` label + merged → `backport` via `app-auth` (`permission-contents/issues/pull-requests: write`) + `pnpm dlx tsx packages/_changeset-cli/src/git/backport.ts <PR#>` |
| `changed-test-gate-labeler.yml:4652-4711` | `workflow_run Changed Test Gate completed` → sparse-checkout `.github/actions` + `scripts/pr-test-gate`, `pnpm install --ignore-workspace`, `npx tsx index.ts` with `PHASE=label`, `PR_NUMBER`, `TEST_RESULT` |
| `changed-test-gate.yml:4716-4938` | `pull_request` (non-draft) → diff `merge-base → FETCH_HEAD` (blobless), enforce `packages/deployer/` ⇒ `e2e-tests/monorepo/` coverage (changeset-release PR exempt), restore changed `*(test|spec).*` files, `turbo build` (minus examples/docs/explorations/mcp-docs-server), run each changed test per nearest `vitest.config.*` with `--silent=true`, and fail when changed tests pass on base (they must fail pre-fix) |
| `cron-alpha-publish.yml:4943-5049` | `schedule 0 4,16 * * *` + dispatch on `main` → assert/enter `.changeset/pre.json` alpha pre mode, `pnpm changeset-cli version`, commit `chore: version packages`, bump `packages/mcp-docs-server` prerelease alpha |
| `discord-release.yml:5322-5398` | `release published` (non-prerelease) + dispatch → sparse-checkout `discord-release.mjs`; preview (`RELEASE_PREVIEW=true`) or send (`DISCORD_RELEASE_WEBHOOK_URL`, `RELEASE_*` env) |
| `e2e-docs.yml:5403-5461` | `pull_request` on `docs/**` → Playwright chromium install, `pnpm build`, `test:smoke`, `test:og`, `test:navigation`, upload `docs/playwright-report/` (14d) |
| `e2e-experiment-worker.yml:5466-5582` | `dispatch {tier: pr/full/gated, scenario?}` + Tue `0 7 * * *` → publish immutable Verdaccio registry (`registry-snapshot.tar` + `registry-artifact-digest.cjs` + `handoff-digest.txt`), then tier jobs (`pr` tier shown: verify digest, `pnpm test:experiment`, upload reports) |
| `e2e-experiments.test.ts:5722-5800` | Contract test: `e2e-tests.yml` must expose `workflow_call` input `experiment_worker_e2e_changed: boolean` gating job `e2e-experiments`, and both E2E workflows must produce/verify the immutable `registry-snapshot.tar` handoff |
| `flag-spam-comments.yml:6148-6173` | `issue_comment created` → `actions/github-script` spam check with `SLACK_BOT_TOKEN` DM to `U086EV0DN8H` |
| `issue-pending-release.yml:6360-6386` | `pull_request_target closed` (merged to `main`) → sparse-checkout `scripts/release-issue-notification`, label linked issues pending-release |
| `issue-triage.yml:6423-6449` | `issues opened/reopened` → `app-auth` (`DANE_CLIENT_ID`, `DANE_APP_PRIVATE_KEY`) then triage automation |
| `labeler.yml:6480-6501` | `pull_request_target` → `actions/labeler@v6` (driven by `.github/labeler.yml` above) |
| `lint-docs.yml:6507-6532` | `pull_request` → `changes` (detect `docs/**`) → docs lint gates (redirect/deleted-page/readme checks) |
| `lint.yml:6808-6833` | `Quality assurance`, `pull_request → [main, 0.x]` → `changes` outputs `has_code/has_examples/has_agents_inputs/has_peerdeps_inputs/has_readme_inputs` (via `ci-routing.cjs`), then fans out to agents/peerdeps/readme/example lint jobs |
| `major-version-check.yml:7136-7162` | `pull_request` + `issue_comment` → exact-match `!allow-major` approval (`comment.body === '!allow-major'`, `changes.body.from`), concurrency keyed by PR number with approval-command isolation |
| `mastracode-e2e.yml:7359-7385` | `workflow_call {head_sha, TURBO_TOKEN/TEAM}` → `mastracode-e2e` (20 min, `TURBO_CACHE` local vs remote) |
| `npm-publish.yml:7486-7512` | `Publish to npm`, dispatch `publish_type: [prerelease, stable, enter-prerelease, snapshot, playground-snapshot]` (+ `tag`, `dry_run`) → version/publish matrix (body truncated in chunk) |
| `prebuild.yml:7842-7868` | `pull_request → [main, 0.x]` → `changes` (`has_code` via `GH_TOKEN`) → build + `workspacesChanged = workspaceSelection.packages.length > 0` routing into called test suites (body truncated in chunk) |
| `regenerate-provider-registry.yml:8119-8145` | `schedule 0 */6 * * *` + dispatch → `regenerate` (`HUSKY: 0`, main-repo only, 30 min) |
| `renovate.yml:8259-8284` | `schedule 0 */6 * * *` + dispatch (`repoCache: enabled/disabled/reset`, `logLevel: INFO/DEBUG`) → self-hosted Renovate |
| `secrets.test-workspaces.yml:8381-8407` | `workflow_run Prebuild completed` → `check-changes` (`workspaces-changed`, `packages` via `actions: read`) → cloud workspace matrix (tail truncated in chunk) |
| `sync-softwarefactory-template.yml:8727-8753` | `push→main` on `mastracode/web/**`, `mastracode/mastra-factory/scripts/sync-template.mjs`, `mastracode/mastra-factory/template/**` → one-way overwrite push to external template repo (generated scaffold, CLI-bundled Factory UI) |
| `sync-templates.yml:8838-8864` | `push→main` on `templates/**` → same one-way overwrite via `sync-templates.js` + `app-auth` |
| `sync_renovate-changesets.yml:8898-8924` | `pull_request` on `pnpm-lock.yaml`/`examples/**/package.json`/`e2e-tests/**/package.json`/`packages/**/integration-tests/package.json` when `head_ref` starts `renovate/` → append Renovate changeset with `RENOVATE_PAT` |
| `test-combined-stores.yml:8964-8987` | `workflow_call {head_sha, TURBO_TOKEN/TEAM, PINECONE_API_KEY, ASTRA_DB_ENDPOINT/TOKEN, ABHI_CLOUDFLARE_*}` → vector+storage matrix |
| `test-suite.yml:9081-9107` | `Prebuild Tests`, `workflow_call {head_sha, base_ref, has_code, unit_test_files, e2e_test_files, run_full='true'}` → unit/E2E sharding |
| `test-workspaces.yml:9355-9380` | `Workspace Tests`, `workflow_call {head_sha, workspace_packages, workspace_docker_packages}` → `test-unit` skipped when `workspace_packages == '[]'` |
| `trigger-cloud-tests.yml:9443-9467` | `dispatch` + `push→[main, 0.x]` → `peter-evans/repository-dispatch@v4` to `mastra-ai/mastra-cloud` (`event-type: test-mastra-branch`, `{branch, sha}`) with `MASTRA_CLOUD_PAT` |
| `upload-studio-r2.yml:9473-9499` | dispatch `version` (e.g. `1.3.14`) → build + upload Studio to R2 (`TURBO_CACHE: remote:r`) |
| `version-packages.yml:9540-9566` | `push→main` → `version` via `app-auth` (changesets version/PR flow) |
| `vitest-all.yml:9620-9645` | dispatch → `UNIT Test (Shard 1-4)` (`strategy.fail-fast: false`, `matrix.shard: [1,2,3,4]`, 30 min, `TURBO_CACHE: remote:r`, `permissions: {}`) |

Workflow test-data fixtures: `workflows/data/2027dev-evals.json:5054-5062` (`{evals: [{title: "chatbot w/ tools", promptId: "6404c098-…", paths: ["docs/src/content/en/docs/index.mdx"]}]}`), `workflows/data/stable-release-test.json:5313-5316` (`{action: "workflow_dispatch", inputs: {}}`), and `workflows/data/first-time-contributor-pr-test.json:5068-5306` (PR #1435 `opened` payload snapshot; body truncated in chunk).

**Covers:** `.dev/docker-compose.yaml`; `.github/CODEOWNERS`, `.github/ISSUE_TEMPLATE/`, `.github/PULL_REQUEST_TEMPLATE.md`, `.github/labeler.yml`, `.github/actions/`, `.github/prompts/`, `.github/scripts/`, `.github/workflows/`
