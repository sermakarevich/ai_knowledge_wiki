> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# .claude
**In one sentence:** The `.claude` directory configures Claude Code permissions and three review/testing skills plus a cassette-inspection helper for the pydantic-ai repo.
## Key points
- Declares a `permissions.allow` list in `.claude/settings.json` granting read-only search/listing tools plus scoped `git`, `gh`, `uv`, and `make` commands (`.claude/settings.json:9-34`).
- Provides an `address-feedback` skill that finds and addresses all unresolved PR review comments for the current branch, then continues the canonical push/reply/reaction/resolution workflow (`.claude/skills/address-feedback/SKILL.md:41-49`).
- Requires review findings to be triaged as *fix*, *decline*, *escalate*, or *file*, with defects reproduced by a script/test/snippet before fixing and scope-expanding fixes escalated or filed separately (`.claude/skills/address-feedback/SKILL.md:53-59`).
- Provides a `pre-push-review` skill that runs a high-judgment local review before every push, as the local counterpart to `douwebot` and independent of automatic `CI Review` (`.claude/skills/pre-push-review/SKILL.md:93-100`).
- Directs the pre-push reviewer to use the `douwebot` review job `prompt:` in `.github/workflows/bots.yml` as the source of truth, plus root `AGENTS.md`, `agent_docs/index.md`, and governing directory `AGENTS.md` files (`.claude/skills/pre-push-review/SKILL.md:102-111`).
- Returns pre-push findings locally as text (`file:line`, problem, concrete fix) without posting comments, submitting reviews, or modifying the branch (`.claude/skills/pre-push-review/SKILL.md:139-144`).
- Provides a `testing-skill` for recording/rewriting and debugging VCR cassettes with a three-step record → verify-playback → review-snapshots workflow and a `parse_cassette.py` inspector for request/response bodies (`.claude/skills/testing-skill/SKILL.md:150-158`, `.claude/skills/testing-skill/SKILL.md:200-226`).
---
## settings.json — tool permissions
Pre-approved command prefixes for the agent (`chunk 03-claude.md:6-36`):

```json
{
  "permissions": {
    "allow": [
      "Bash(rg:*)",
      "Bash(ls:*)",
      "Bash(tree:*)",
      "Bash(grep:*)",
      "Bash(git log:*)",
      "Bash(git diff:*)",
      "Bash(git grep:*)",
      "Bash(git show:*)",
      "Bash(git status:*)",
      "Bash(gh pr view:*)",
      "Bash(gh pr checks:*)",
      "Bash(gh pr list:*)",
      "Bash(gh pr diff:*)",
      "Bash(gh issue view:*)",
      "Bash(gh issue list:*)",
      "Bash(gh run view:*)",
      "Bash(gh run list:*)",
      "Bash(uv run:*)",
      "Bash(uv run pyright *)",
      "Bash(PYRIGHT_PYTHON_IGNORE_WARNINGS=1 uv run pyright *)",
      "Bash(make:*)"
    ]
  }
}
```

| Group | Allowed prefixes |
|---|---|
| Search / list | `Bash(rg:*)`, `Bash(ls:*)`, `Bash(tree:*)`, `Bash(grep:*)` |
| git read-only | `Bash(git log:*)`, `Bash(git diff:*)`, `Bash(git grep:*)`, `Bash(git show:*)`, `Bash(git status:*)` |
| GitHub CLI read-only | `Bash(gh pr view:*)`, `Bash(gh pr checks:*)`, `Bash(gh pr list:*)`, `Bash(gh pr diff:*)`, `Bash(gh issue view:*)`, `Bash(gh issue list:*)`, `Bash(gh run view:*)`, `Bash(gh run list:*)` |
| Runner / checks | `Bash(uv run:*)`, `Bash(uv run pyright *)`, `Bash(PYRIGHT_PYTHON_IGNORE_WARNINGS=1 uv run pyright *)`, `Bash(make:*)` |

## skills/address-feedback — PR comment triage loop
Front matter verbatim (`chunk 03-claude.md:40-45`):

```yaml
---
name: address-feedback
description: Find and address unresolved PR review comments for the current branch, then continue
  the canonical push, reply, reaction, and resolution workflow.
---
```

Workflow (`chunk 03-claude.md:49-69`):

1. **Gather context**: use `gh` to find the PR number from the current branch, then fetch all unresolved review comments (both PR-level and inline via `gh api repos/{owner}/{repo}/pulls/{number}/comments`); skip already-resolved and outdated threads and read the full thread for each comment.
2. **Triage each comment** into *fix*, *decline*, *escalate*, or *file*; a review comment is evidence to weigh, never an acceptance criterion; acceptance criteria are the linked issue, repository instructions, and settled maintainer decisions.
3. **Fix the code** for each comment sent to *fix*.
4. **Continue the PR loop** per `pushing-commits-to-the-repo` from its `Before you push` section.
5. **Canonical close-out**: reply, react, explain each outcome, and resolve via GraphQL `resolveReviewThread`; leave threads open only when a decision or another person's response is pending.

Triage gates quoted verbatim (`chunk 03-claude.md:54-59`):

- `If the finding claims a defect, reproduce it before you write the fix.`
- `List the production files the fix would touch.` — a file outside the PR's changed set, especially shared core modules (`pydantic_ai/_agent_graph.py`, `pydantic_ai/_run_context.py`, `pydantic_ai/messages.py`, `pydantic_ai/tools.py`, a base class, a serialized dataclass), means the finding outgrew the PR scope unless the root `AGENTS.md` bar for the case at hand is met.
- `Name who else moves.` — if observable behavior changes for a wider set than the bug's users, re-scope or escalate per the `leave behavior unchanged` requirement.
- `TestModel values.` — `pydantic_ai_slim/pydantic_ai/models/AGENTS.md` exempts tool-call argument/text `TestModel` changes from both bars above on its conditions.
- Automated reviewers are never skipped — every finding gets a reply and reaction — but a bot cannot approve scope expansion and its severity label carries no authority; a non-reproducing `HIGH` gets 👎 and `CI Review`'s `REQUEST_CHANGES` clears only on a later clean re-run (`chunk 03-claude.md:68-69`).

## skills/pre-push-review — local review before push
Front matter verbatim (`chunk 03-claude.md:74-91`):

```yaml
---
description: Run a high-judgment local review of the current branch before pushing, both before a
  PR exists and between PR iterations
allowed-tools:
  - Read
  - Glob
  - Grep
  - Bash(gh issue view:*)
  - Bash(gh pr view:*)
  - Bash(git diff:*)
  - Bash(git log:*)
  - Bash(git merge-base:*)
  - Bash(git status:*)
  - Bash(git rev-parse:*)
  - WebSearch
  - WebFetch
---
```

Context gathering (`chunk 03-claude.md:113-137`):

- First run `gh pr view`; if a PR exists, review the entire branch diff against its base (not just the latest commit) plus title, body, base, linked issue, comments, and reviews; if none exists, use `main` as base.
- Collect local state verbatim:

```bash
git status --short
git merge-base <base> HEAD
git diff <base>...HEAD --stat
git diff <base>...HEAD -W
git diff HEAD
```

- Read large diffs in chunks, core implementation before tests; skip generated files (`uv.lock`, cassettes).

## skills/testing-skill — VCR cassette workflow
Front matter verbatim (`chunk 03-claude.md:149-154`):

```yaml
---
name: testing-skill
description: Record, rewrite, and debug VCR cassettes for HTTP recordings. Use when running tests with --record-mode, verifying cassette playback, or inspecting request/response bodies in YAML cassettes.
allowed-tools: Bash(uv run pytest *), Bash(uv run python .claude/skills/testing-skill/parse_cassette.py *), Bash(source .env && uv run pytest *), Bash(git diff *)
---
```

Prerequisite: verify `.env` with `test -f .env && echo 'ok' || echo 'missing'`; missing API keys cause clear runtime test errors (`chunk 03-claude.md:160-163`).

| Flag | Meaning |
|---|---|
| `--record-mode=rewrite` | Record cassettes (works for both new and existing) |
| `--lf` | Run only the last failed tests |
| `-vv` | Verbose output |
| `--tb=line` | Short traceback output |
| `-k=""` | Run tests matching the given substring expression |

Source: flag table at `chunk 03-claude.md:165-170`.

Record → verify → snapshot flow verbatim (`chunk 03-claude.md:174-198`):

```bash
source .env && uv run pytest path/to/test.py::test_function_name -v --tb=line --record-mode=rewrite
source .env && uv run pytest path/to/test.py::test_function_name -vv --tb=line
```

Step 3 notes that Step 2 auto-fills [`snapshot()`](https://github.com/15r10nk/inline-snapshot) assertions; the reviewer reviews generated snapshots but never hand-writes them (`chunk 03-claude.md:192-198`).

Full workflow tail (`chunk 03-claude.md:238-242`):

```bash
git diff tests/ -- ':!**/cassettes/**'
git diff --name-only tests/ -- '**/cassettes/**'
```

## skills/testing-skill/parse_cassette.py — cassette inspector
CLI verbatim (`chunk 03-claude.md:204-218`):

```bash
uv run python .claude/skills/testing-skill/parse_cassette.py <cassette_path> [--interaction N]
uv run python .claude/skills/testing-skill/parse_cassette.py tests/models/cassettes/test_foo/test_bar.yaml
uv run python .claude/skills/testing-skill/parse_cassette.py tests/models/cassettes/test_foo/test_bar.yaml --interaction 1
```

Behavior (`chunk 03-claude.md:220-226`, `chunk 03-claude.md:252-338`):

- Per interaction shows request method, URI, parsed body (truncated base64) and response status code, parsed body (truncated base64).
- `truncate_base64(obj, max_len=100)` recursively truncates base64-like strings (`^[A-Za-z0-9+/=]+$` on first 100 chars) to `{first 50}...[truncated {len} chars]...{last 20}`, and `data:` URIs to first 80 chars plus a length note.
- `_extract_body(body)`: `json` → `body.content` object; `text` → `json.loads(body.content)` falling back to raw string; `binary` → `'<{len} bytes of binary data>'`.
- `parse_cassette(path, interaction_idx=None)` opens `Cassette(path, record_mode=RecordMode.NONE)`, exits 1 with `Not an HTTP cassette cassetter can read: {exc}` on `CassetteLoadError`, prints `No HTTP interactions found in cassette` when empty, and prints `INTERACTION {i}` sections with `--- REQUEST ---` / `--- RESPONSE ---` headers.
- `main()` argparse parameters are exact names `cassette` (`type=Path`, `help='Path to cassette YAML file'`) and `--interaction` / `-i` (`type=int`, `help='Specific interaction index (0-based)'`), with `File not found: {cassette}` exit-1 handling (`chunk 03-claude.md:340-351`).

**Covers:** `.claude/settings.json`, `.claude/skills/address-feedback/SKILL.md`, `.claude/skills/pre-push-review/SKILL.md`, `.claude/skills/testing-skill/SKILL.md`, `.claude/skills/testing-skill/parse_cassette.py`
