> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# .agents
**In one sentence:** The `.agents` component provides interactive agent skills that drive human-in-the-loop Hex package releases and pull-request reviews.
## Key points
- The component consists of exactly 2 skill files under `.agents/skills/`: `hex-release/SKILL.md` and `pr-review/SKILL.md` (`.agents/skills/hex-release/SKILL.md:1`, `.agents/skills/pr-review/SKILL.md:1`).
- The `hex-release` skill declares frontmatter `name: hex-release` with a description covering automated (GitHub Actions `workflow_dispatch`) and manual release flows using `git_ops` (`.agents/skills/hex-release/SKILL.md:1-3`).
- The `hex-release` skill enforces 8 pre-flight checks — package identity from `mix.exs`, git/path dependency categorization, `git status --porcelain`, branch check for `main`, releasable-commit check, `mix test`, `mix quality`, and `mix hex.publish --dry-run` — each with explicit STOP conditions (`.agents/skills/hex-release/SKILL.md:28-94`).
- The automated release path (Path A) verifies `.github/workflows/release.yml` calls `agentjido/github-actions/.github/workflows/elixir-release.yml@main` and triggers it via `gh workflow run release.yml` with `dry_run`, `hex_dry_run`, and `skip_tests` flags (`.agents/skills/hex-release/SKILL.md:102-168`).
- The manual release path (Path B) previews the bump with `mix git_ops.release --dry-run`, executes with `mix git_ops.release --yes [--new-version X.Y.Z]`, then pushes, runs `mix hex.publish --dry-run` / `mix hex.publish --yes`, and creates a GitHub release from `@version` in `mix.exs` (`.agents/skills/hex-release/SKILL.md:192-266`).
- The `hex-release` skill defines three rollback tiers (before pushing, after pushing but before Hex publish, after Hex publish via `mix hex.retire`) and notes conventional-commit, `quality` alias, `MIX_ENV=dev`, `GITHUB_TOKEN`/`HEX_API_KEY`, and runtime-git-dep constraints (`.agents/skills/hex-release/SKILL.md:278-308`).
- The `pr-review` skill declares frontmatter `name: pr-review` and defines a 4-step workflow — add a git remote for the PR branch, analyze code and test quality, check merge conflicts with `main`, and report merge readiness — invoked as `Review this Pull Request: <url>` (`.agents/skills/pr-review/SKILL.md:1-28`).
---
## .agents/skills/hex-release/SKILL.md
Interactive Hex release workflow with manual verification at each step, supporting automated and manual paths (`.agents/skills/hex-release/SKILL.md:14-17`).

Verbatim frontmatter (`.agents/skills/hex-release/SKILL.md:1-3`):
```yaml
---
name: hex-release
description: "Guides interactive Hex package release for AgentJido repos. Supports automated (GitHub Actions workflow_dispatch) and manual release flows. Uses git_ops for version bumping and changelog generation. Triggers on: release, hex publish, bump version, new release, publish package."
---
```

Triggers — use when asked to (`.agents/skills/hex-release/SKILL.md:19-26`):
- Release a new version to Hex
- Bump the package version
- Prepare a release
- Create a release tag
- Trigger a release workflow

### Pre-flight checks (`.agents/skills/hex-release/SKILL.md:28-98`)
| # | Check | Exact command / source | Stop condition |
|---|---|---|---|
| 1 | Identify package | Read `mix.exs`: `:name`/`:app`, `@version`/`:version`, `git_ops` dependency presence | Missing `git_ops` blocks automated release |
| 2 | Git dependencies | `grep -E 'github:\|git:\|path:' mix.exs` | Runtime git/path deps STOP `mix hex.publish`; dev/test-only (`only: [:dev, :test]`) noted but continued |
| 3 | Git status | `git status --porcelain` | Dirty tree STOPs; commit or stash first |
| 4 | Branch | `git branch --show-current` | Warn if not on `main` |
| 5 | Releasable commits | `git log --oneline $(git describe --tags --abbrev=0 2>/dev/null \|\| echo "")..HEAD` | No commits since last tag STOPs; non-conventional commits ignored by `git_ops` |
| 6 | Tests | `mix test` | Failure STOPs |
| 7 | Quality | `mix quality` (fallback `mix format --check-formatted && mix compile --warnings-as-errors`) | Failure STOPs |
| 8 | Hex dry run | `mix hex.publish --dry-run` | Failure STOPs |

After checks the skill shows a summary and asks: `"All checks passed. Which release path: **automated** (GitHub Actions) or **manual** (local)?"` (`.agents/skills/hex-release/SKILL.md:96-98`).

### Path A: Automated Release (`.agents/skills/hex-release/SKILL.md:102-188`)
Verifies workflow exists and calls (`.agents/skills/hex-release/SKILL.md:106-111`):
```yaml
uses: agentjido/github-actions/.github/workflows/elixir-release.yml@main
```

Dispatch options (`.agents/skills/hex-release/SKILL.md:115-124`):
| Flag | Meaning |
|---|---|
| `dry_run: true` | Full dry run (no git push, no tag, no Hex publish) |
| `hex_dry_run: true` | Runs `git_ops` release + push, skips actual Hex publish |
| `skip_tests: true` | Skip test step (use if CI already passed) |

Exact trigger commands (`.agents/skills/hex-release/SKILL.md:128-168`):
```bash
gh workflow run release.yml -f dry_run=true
gh run list --workflow=release.yml --limit=1
gh run watch
gh run view --log-failed
gh workflow run release.yml
gh workflow run release.yml -f skip_tests=true
```
The workflow itself runs `git_ops.release` to bump version + CHANGELOG, pushes commit and tag, publishes to Hex.pm, and creates a GitHub Release (`.agents/skills/hex-release/SKILL.md:177-186`).

### Path B: Manual Release (`.agents/skills/hex-release/SKILL.md:192-274`)
Version-bump mapping shown by `mix git_ops.release --dry-run` (`.agents/skills/hex-release/SKILL.md:200-208`):
| Commit type | Bump |
|---|---|
| `feat:` | minor |
| `fix:` | patch |
| `BREAKING CHANGE:` | major |

Exact commands (`.agents/skills/hex-release/SKILL.md:201-266`):
```bash
mix git_ops.release --dry-run
mix git_ops.release --yes
mix git_ops.release --yes --new-version X.Y.Z
git log --oneline -3
git diff HEAD~1
git tag -l | tail -5
git push origin main
git push origin --tags
mix hex.publish --dry-run
mix hex.publish --yes
VERSION="v$(grep -m1 '@version "' mix.exs | sed 's/.*"\(.*\)".*/\1/')"
gh release create "$VERSION" --title "Release $VERSION" --notes "See [CHANGELOG.md](CHANGELOG.md) for details."
```
`mix git_ops.release` bumps `mix.exs`, updates `CHANGELOG.md` from conventional commits, and creates a release commit and tag (`.agents/skills/hex-release/SKILL.md:224-228`).

### Rollback (`.agents/skills/hex-release/SKILL.md:278-298`)
```bash
git reset --soft HEAD~1
git tag -d v{VERSION}
git checkout mix.exs CHANGELOG.md
git push origin :refs/tags/v{VERSION}
git revert HEAD
git push origin main
mix hex.retire {PACKAGE} {VERSION} invalid --message "Released in error"
```
Hex packages cannot be unpublished after 1 hour; retire instead (`.agents/skills/hex-release/SKILL.md:295-298`).

Notes: conventional commits required; `quality` alias varies per repo; `git_ops` is dev-only (`MIX_ENV=dev`); automated workflow uses `GITHUB_TOKEN` and `HEX_API_KEY`; repos with runtime git deps (e.g. `jido_runic`) skip Hex publish (`.agents/skills/hex-release/SKILL.md:302-308`).

## .agents/skills/pr-review/SKILL.md
PR review skill for code quality, tests, merge conflicts, and merge readiness (`.agents/skills/pr-review/SKILL.md:6-8`).

Verbatim frontmatter (`.agents/skills/pr-review/SKILL.md:1-3`):
```yaml
---
name: pr-review
description: Review a Pull Request for code quality, tests, merge conflicts, and readiness to merge.
---
```

Triggers — use when asked to review a pull request, check merge readiness, or analyze PR code quality (`.agents/skills/pr-review/SKILL.md:10-15`).

Workflow — exactly 4 steps (`.agents/skills/pr-review/SKILL.md:17-23`):
1. Add a git remote for the PR branch to enable pushing changes
2. Analyze the quality of the code and tests
3. Check for merge conflicts with `main` and advise on fixes if conflicts exist
4. Provide feedback on whether the PR is ready to merge

Usage (`.agents/skills/pr-review/SKILL.md:25-28`):
```
Review this Pull Request: <url>
```
**Covers:** `.agents/skills/hex-release/SKILL.md, .agents/skills/pr-review/SKILL.md`
