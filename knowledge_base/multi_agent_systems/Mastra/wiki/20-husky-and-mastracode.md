> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]

# .husky and .mastracode

**In one sentence:** The `.husky` pre-commit hook enforces staged-file formatting via lint-staged, while `.mastracode` provides the repo's agent operating procedures — slash commands, triage/review skills, and critical-path ownership data for GitHub work.

## Key points

- `.husky/pre-commit` checks for pnpm via corepack and runs `corepack pnpm lint-staged --quiet` to format staged files (`.husky/pre-commit:9`, `.husky/pre-commit:15`).
- `.mastracode/commands/changeset.md` and `pr.md` define the non-interactive changeset CLI `pnpm changeset -s -m "message" (--major | --minor | --patch) pkg-name` with `-s/--skipPrompt`, `-m/--message`, `--major/--minor/--patch` flags (`.mastracode/commands/changeset.md:32`, `.mastracode/commands/changeset.md:40`).
- `gh-triage.md` runs a three-phase Triage → Review → Approve lifecycle that always ends Triage with a Maintainer's Triage Note or issue/PR comment and creates no local files (`.mastracode/commands/gh-triage.md:321`, `.mastracode/commands/gh-triage.md:329`).
- Deprecated commands `critique-pr` and `gh-debug-issue` are thin redirects to the `understand-pr` and `understand-issue` skills respectively (`.mastracode/commands/critique-pr.md:91`, `.mastracode/commands/gh-debug-issue.md:152`).
- `CRITICAL_PATHS.md` maps brittle monorepo paths (e.g. `packages/core/src/loop/loop.ts`, `packages/deployer/**`) to owner handles and requires auto-closing external-contributor PRs touching `loop.ts` or `packages/deployer/**` (`.mastracode/resources/CRITICAL_PATHS.md:816`, `.mastracode/resources/CRITICAL_PATHS.md:825`).
- The `understand-pr` / `understand-issue` skills require writing an independent pre-diff/own model before reading the diff or thread theories, keeping the record in `.mastracode/scratch/reviews/` or `.mastracode/scratch/issues/` (`.mastracode/skills/understand-pr/SKILL.md:2486`, `.mastracode/skills/understand-issue/SKILL.md:2146`).
- The `gh-review` skill mandates unhedged review voice — every item is a required change, reviews land as request-changes or approve (never bare comment), with a default show-and-wait post gate (`.mastracode/skills/gh-review/SKILL.md:1189`, `.mastracode/skills/gh-review/SKILL.md:1236`).

---

## .husky — pre-commit hook

Single 9-line hook (`.husky/pre-commit:6`):

```sh
corepack pnpm --version || {
  echo "Pre-commit requires pnpm (via corepack)"
  exit 0
}

# Formatting on staged files
corepack pnpm lint-staged --quiet
```

Behavior: if pnpm-via-corepack is missing it prints a warning and exits 0 (non-blocking) (`.husky/pre-commit:9`); otherwise it formats staged files with `lint-staged --quiet` (`.husky/pre-commit:15`).

## .mastracode/commands — slash commands

15 command files (`.mastracode/commands/changeset.md:21` through `.mastracode/commands/selfreview.md:763`):

| Command file | Job |
|---|---|
| `changeset.md` | Non-interactive changeset creation + message guidelines (`.mastracode/commands/changeset.md:26`) |
| `commit.md` | Conventional-commit commit + push (`.mastracode/commands/commit.md:78`) |
| `critique-pr.md` | Deprecated redirect to `understand-pr` skill (`.mastracode/commands/critique-pr.md:91`) |
| `document.md` | Analyze → Research → Document flow for `$ISSUE` via `gh issue view $ISSUE --json title,body,comments,labels,assignees,milestone` (`.mastracode/commands/document.md:109`) |
| `gh-bulk-issues.md` | Activates `gh-bulk-issues` skill with `$ARGUMENTS` (`.mastracode/commands/gh-bulk-issues.md:139`) |
| `gh-debug-issue.md` | Deprecated redirect to `understand-issue` skill (`.mastracode/commands/gh-debug-issue.md:152`) |
| `gh-fix-ci.md` | Diagnose/fix CI via `gh pr status` + `gh pr checks`, fix, push, monitor (`.mastracode/commands/gh-fix-ci.md:169`) |
| `gh-fix-lint.md` | 7-step PR lint fix: view PR JSON, check `git status --porcelain`, fetch/checkout, run `pnpm oxfmt:format` + `pnpm format`, `git add -u`, commit `chore: fix lint and formatting issues`, push to fork, return to `main` (`.mastracode/commands/gh-fix-lint.md:207`, `.mastracode/commands/gh-fix-lint.md:239`, `.mastracode/commands/gh-fix-lint.md:255`) |
| `gh-new-pr.md` | Open PR in browser (`web` option), conventional-commit title, casual/pointed description with before/after examples, no lists/headings (`.mastracode/commands/gh-new-pr.md:277`) |
| `gh-pr-comments.md` | Handle review comments via `gh pr view --comments`; coderabbit replies tag `@coderabbitai`, prefix `AI says: `, todo-list first, one commit per fix (`.mastracode/commands/gh-pr-comments.md:293`, `.mastracode/commands/gh-pr-comments.md:297`) |
| `gh-triage.md` | 337-line OSS maintainer triage/review/approval lifecycle (`.mastracode/commands/gh-triage.md:308`) |
| `make-moves.md` | Analyze → Research → Prove-it (reproduction + failing test) for issue `$1` (`.mastracode/commands/make-moves.md:519`, `.mastracode/commands/make-moves.md:534`) |
| `pr.md` | Changeset creation plus `gh` PR opening (`.mastracode/commands/pr.md:544`, `.mastracode/commands/pr.md:588`) |
| `ralph-plan.md` | Interactive Ralph loop-command builder emitting `<background>/<setup>/<tasks>/<testing>` plus `Output <promise>COMPLETE</promise>`, avoiding `"` and backticks in output (`.mastracode/commands/ralph-plan.md:614`, `.mastracode/commands/ralph-plan.md:736`) |
| `selfreview.md` | Full-branch-diff self-review producing Must fix / Risks-questions / Suggested-improvements plus grouped TLDR (`.mastracode/commands/selfreview.md:768`, `.mastracode/commands/selfreview.md:790`) |

Changeset flags (identical in `changeset.md` and `pr.md`) (`.mastracode/commands/changeset.md:40`, `.mastracode/commands/pr.md:554`):

| Flag | Meaning |
|---|---|
| `-s`, `--skipPrompt` | Non-interactive; requires one of `--major/--minor/--patch` |
| `-m "message"`, `--message "message"` | Changeset message (required) |
| `--major pkg-name` | Major bump for named package |
| `--minor pkg-name` | Minor bump for named package |
| `--patch pkg-name` | Patch bump for named package |

Bump types: `patch` = backward-compatible bugfixes; `minor` = backward-compatible features; `major` = breaking (`.mastracode/commands/changeset.md:53`). Multi-package changes MUST use multiple changeset runs/files, never one giant frontmatter file (`.mastracode/commands/changeset.md:68`, `.mastracode/commands/changeset.md:70`).

`gh-triage` rules verbatim (`.mastracode/commands/gh-triage.md:329`):

> - Triage creates no local files. Review creates none either: the skill keeps its own ignored record at `.mastracode/scratch/reviews/<owner>-<repo>-<pr>.md` (PR) or `.mastracode/scratch/issues/<owner>-<repo>-<n>.md` (issue).
> - Triage must always end with one GitHub-visible output: either a Maintainer's Triage Note or an issue/PR comment.

Maintainer's Triage Note shape (`.mastracode/commands/gh-triage.md:344`): heading uses only the severity symbol (`🔴/🟠/🟡/🟢`), sections `**Current Phase:**`, `**Next Step:**`, `**Triage:**` (Type/Maintainer read/Route/Severity), `**Review:**` (Status/Findings/Confidence/Follow-up), `**Approve:**` (Status/Final approver/Notes). Confidence values are exactly `Pending Review|1/5|2/5|3/5|4/5|5/5` (`.mastracode/commands/gh-triage.md:370`).

## .mastracode/resources — critical paths

`CRITICAL_PATHS.md` (280 lines) lists brittle paths each with `path`, `owners`, `reason` (`.mastracode/resources/CRITICAL_PATHS.md:808`). Triage procedure: match changed files (with `**` = whole subtree), auto-close external (non-`mastra-ai`-org) PRs touching `packages/core/src/loop/loop.ts` or `packages/deployer/**` with a polite redirect to an issue, otherwise add listed owners as reviewers and cite matched path + reason (`.mastracode/resources/CRITICAL_PATHS.md:814`, `.mastracode/resources/CRITICAL_PATHS.md:816`).

Sample entries (`.mastracode/resources/CRITICAL_PATHS.md:825`):

```yaml
- path: packages/core/src/loop/loop.ts
  owners: ['@TylerBarnes', '@CalebBarnes', '@abhiaiyer91']
  reason: Core agent execution loop; ordering, streaming, tool calls, and resume behavior all converge here.
```

Other covered areas include loop network/workflows, agent + message-list, durable runs, workflows engine/evented/scheduler, mastra hub, model/loop/router/gateways, streams, processors, memory, deployer/bundler, storage, server handlers, auth EE, license, signals, request-context, observability/telemetry, client SDK, schema-compat, vendored AI SDK, background tasks (`.mastracode/resources/CRITICAL_PATHS.md:829`–`.mastracode/resources/CRITICAL_PATHS.md:1055`).

## .mastracode/skills — agent skills

30 files across 10 skills: 8 single-file skills plus `understand-issue` (SKILL + 2 references) and `understand-pr` (SKILL + `archaeology.md` + `templates.md` + `categories/README.md` + 15 category pages) (`.mastracode/skills/gh-bulk-issues/SKILL.md:1061`–`.mastracode/skills/understand-pr/references/templates.md:3486`).

| Skill | Job |
|---|---|
| `gh-bulk-issues` | Supervise parallel `mc` headless instances, one worktree per issue (`git worktree add ../$(basename $PWD)-issue-<NUMBER> -b fix/issue-<NUMBER>`), max 2 concurrent builds, poll every 3 min, track in `reports/issue-<NUMBER>.md` (`.mastracode/skills/gh-bulk-issues/SKILL.md:1073`, `.mastracode/skills/gh-bulk-issues/SKILL.md:1093`, `.mastracode/skills/gh-bulk-issues/SKILL.md:1155`) |
| `gh-review` | Review voice + posting rules; records posting account via `gh auth status`; `REQUEST_CHANGES` vs `APPROVE` via `gh pr review <n> --request-changes/--approve --body-file`; self-review falls back to `gh pr comment` (`.mastracode/skills/gh-review/SKILL.md:1177`, `.mastracode/skills/gh-review/SKILL.md:1250`, `.mastracode/skills/gh-review/SKILL.md:1263`) |
| `herdr-kit-workflows` | Herdr Kit setup/scope/sync/worktree lifecycle; requires `HERDR_ENV=1`, explicit `herdr` subcommands only, capability negotiation (`protocol_version == 1`), `manager query` as authority (`.mastracode/skills/herdr-kit-workflows/SKILL.md:1293`, `.mastracode/skills/herdr-kit-workflows/SKILL.md:1342`) |
| `herdr-manager-query` | Read-only manager inventory query + recommendation ranking + confirmed remote-only Review materialization via `$manager_cli review materialize --request` (`.mastracode/skills/herdr-manager-query/SKILL.md:1504`, `.mastracode/skills/herdr-manager-query/SKILL.md:1620`) |
| `label-core-bugs` | Add `@mastra/core` label only when (1) broken existing behavior and (2) primary fix in `packages/core`; verifies via `gh label list`, `gh issue view`, `gh issue edit --add-label`; never removes labels (`.mastracode/skills/label-core-bugs/SKILL.md:1665`, `.mastracode/skills/label-core-bugs/SKILL.md:1706`, `.mastracode/skills/label-core-bugs/SKILL.md:1710`) |
| `playground-snapshot-release` | Dispatch `npm-publish.yml` with `publish_type=playground-snapshot`, resolve version from run logs (not `npm view`), bump `@mastra/playground-ui` + workspace deps in `mastra-ai/platform` frontend PR (`.mastracode/skills/playground-snapshot-release/SKILL.md:1727`, `.mastracode/skills/playground-snapshot-release/SKILL.md:1815`, `.mastracode/skills/playground-snapshot-release/SKILL.md:1838`) |
| `pr-snapshot-release` | Snapshot from PR/branch via `publish_type=snapshot` + custom tag; SHA-pinned run matching, explicit pre-dispatch confirmation, `pnpm add <pkg>@<tag>` install line (`.mastracode/skills/pr-snapshot-release/SKILL.md:1886`, `.mastracode/skills/pr-snapshot-release/SKILL.md:1936`, `.mastracode/skills/pr-snapshot-release/SKILL.md:1988`) |
| `triage-issue` | First-contact issue intake: posts/updates one `Thanks for opening this.` comment with Triage/Route/Severity/Confidence/Next-step, adds `status: auto-triaged`, conditionally `status: needs approval`, removes `status: needs triage` (`.mastracode/skills/triage-issue/SKILL.md:2025`, `.mastracode/skills/triage-issue/SKILL.md:2110`) |
| `understand-issue` (+`references/recipes.md`, `references/templates.md`) | Maintainer-style issue investigation ending in verdict `bug / regression of <sha or #pr> / working as designed / configuration or usage / docs gap / duplicate of #N / cannot determine — needs <info>` (`.mastracode/skills/understand-issue/SKILL.md:2224`); shell recipes use `gh` + `git grep/blame/log -S`, never `rg`, `gh --jq`/`NO_COLOR=1` for ANSI (`.mastracode/skills/understand-issue/references/recipes.md:2283`) |
| `understand-pr` (+`references/archaeology.md`, `references/templates.md`, 15 `references/categories/*.md`) | Maintainer-style PR review with pre-diff model, category pages (mechanical, bug-fix, behavior-change, internal-capability, public-api, refactor, schema-storage, performance, infra-tooling, security, docs, tests-only, revert, large-cross-cutting, experimental-flagged), test-on-base and scratch-project verification (`.mastracode/skills/understand-pr/SKILL.md:2470`, `.mastracode/skills/understand-pr/references/categories/README.md:2846`, `.mastracode/skills/understand-pr/references/archaeology.md:2741`) |

`triage-issue` label policy verbatim (`.mastracode/skills/triage-issue/SKILL.md:2010`): only `status: auto-triaged` (every success) and `status: needs approval` (needs maintainer approval/prep); remove `status: needs triage` when present.

## Truncated in source chunk — not guessed

The chunk cuts these files mid-content, so contents past the cut are not covered here: `.mastracode/commands/gh-triage.md` (cut at chunk line 506), `.mastracode/resources/CRITICAL_PATHS.md` (cut at chunk line 1057), `.mastracode/skills/herdr-kit-workflows/SKILL.md` (cut at chunk line 1484), `.mastracode/skills/understand-issue/SKILL.md` (cut at chunk line 2272), `.mastracode/skills/understand-pr/SKILL.md` (cut at chunk line 2584).

**Covers:** `.husky/pre-commit`; `.mastracode/commands/` (15 files: changeset, commit, critique-pr, document, gh-bulk-issues, gh-debug-issue, gh-fix-ci, gh-fix-lint, gh-new-pr, gh-pr-comments, gh-triage, make-moves, pr, ralph-plan, selfreview); `.mastracode/resources/CRITICAL_PATHS.md`; `.mastracode/skills/` (gh-bulk-issues, gh-review, herdr-kit-workflows, herdr-manager-query, label-core-bugs, playground-snapshot-release, pr-snapshot-release, triage-issue, understand-issue + references, understand-pr + references)
