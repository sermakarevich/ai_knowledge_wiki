> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# .macroscope
**In one sentence:** The `.macroscope` directory configures Macroscope code-review behavior with a two-rule review discipline and a repository-wide ignore file for review and check-run agents.
## Key points
- `.macroscope` contains 2 source files: `correctness/review-discipline.md` and `ignore.md` (`.macroscope/correctness/review-discipline.md:1`, `.macroscope/ignore.md:1`).
- `review-discipline.md` states two rules that keep findings precise, applied to every finding (`.macroscope/correctness/review-discipline.md:1`).
- The first rule scopes findings to problems the PR's own added or changed lines create, excluding pre-existing defects the PR merely touches, moves, or sits next to (`.macroscope/correctness/review-discipline.md:3-17`).
- A `+` line counts as introduced only when the same text (ignoring leading whitespace) is not deleted anywhere in the PR's diff, including other hunks or files, under unchanged semantics; when in doubt, prefer not flagging (`.macroscope/correctness/review-discipline.md:19-25`).
- The second rule requires every finding to rest on a verified fact, not an inferred one, confirming mechanisms such as function/stdlib behavior, actual failure and commit, or relative link resolution before flagging (`.macroscope/correctness/review-discipline.md:27-36`).
- `ignore.md` is a repository-wide Macroscope ignore for code review plus any check-run agents, where a custom ignore file REPLACES built-in defaults, so it copies the default base patterns verbatim then adds repo-specific recorded/generated files (`.macroscope/ignore.md:5-11`).
- `ignore.md` sets `ignoreTests: false`, so test code is reviewed, while recorded cassettes and binary fixtures under `tests/` remain ignored by the patterns below (`.macroscope/ignore.md:2`, `.macroscope/ignore.md:13-14`).
---
## correctness/review-discipline.md
Applies two precision rules to every finding (`.macroscope/correctness/review-discipline.md:1`).

### Rule 1 — Flag what this PR introduces, not what it inherits
> Raise a finding only for a problem the PR's own added or changed lines create. A real bug that already existed in code this PR merely touches, moves, or sits next to is out of scope (` .macroscope/correctness/review-discipline.md:11-15`).

> A pre-existing defect worth surfacing belongs in its own issue, not in this PR's review output at any severity (`.macroscope/correctness/review-discipline.md:16-17`).

Introduced-line test (`.macroscope/correctness/review-discipline.md:19-25`):

> A line can show as added (`+`) without being new. When code is wrapped in a new block (a loop, `try`, `with`, `if`) or relocated, its indentation changes and git records the old line as a delete plus an add. Treat a `+` line as introduced only when the same text (ignoring leading whitespace) is not deleted anywhere in the PR's diff -- including another hunk or another file, since code moves across both -- under unchanged semantics. When in doubt whether the line, and the problem with it, is genuinely new, prefer not flagging.

### Rule 2 — Verify the claim before flagging
> A finding must rest on a verified fact, not an inferred one -- the repo's own "trust but verify" principle applies to review too (`.macroscope/correctness/review-discipline.md:29-30`).

Verification targets include what a function or stdlib call actually does, what actually failed and on which commit, and how a relative link or path actually resolves from the file it lives in, e.g. `overview.md` referenced from `docs/ui/ag-ui.md` resolves to `docs/ui/overview.md`, not one directory up (`.macroscope/correctness/review-discipline.md:30-34`).

> You have code-browsing and web tools; use them. A finding whose premise is wrong, or a suggested fix that would itself break the code, costs more trust than a missed nit, so when the mechanism is unverified, do not raise it (`.macroscope/correctness/review-discipline.md:34-37`).

## ignore.md
Repository-wide Macroscope ignore for code review and any check-run agents; a custom ignore file replaces built-in defaults, so the file preserves the default base patterns verbatim and adds repo-specific entries on top (`.macroscope/ignore.md:5-11`).

| Config / flag | Value | Effect |
|---|---|---|
| `ignoreTests` | `false` | Test code is reviewed (`.macroscope/ignore.md:2`, `.macroscope/ignore.md:13`) |
| Default base patterns | copied verbatim | Preserves Macroscope built-in ignores: caches (`**/__pycache__/**`, `**/.pytest_cache/**`, `**/.mypy_cache/**`, `**/.ruff_cache/**`), environments (`**/venv/**`, `**/.venv/**`, `**/site-packages/**`, `**/node_modules/**`), build output (`build/**`, `out/**`, `**/dist/**`, `**/target/**`), generated/minified sources (`**/*.min.js`, `**/*.gen.ts`, `**/*_pb2.py`, `**/*.d.ts`), lockfiles/manifests (`**/package-lock.json`, `**/pnpm-lock.yaml`, `**/yarn.lock`, `**/go.sum`), media/archives/binaries (`**/*.png`, `**/*.mp4`, `**/*.zip`, `**/*.pyc`, `**/*.wasm`) (`.macroscope/ignore.md:15-172`) |
| `**/cassettes/**` | repo addition | Ignores recorded VCR cassettes (LLM/HTTP recordings, ~1000 files / ~200 MB) under `tests/`, kept explicitly ignored now that test code is reviewed (`.macroscope/ignore.md:175-179`) |
| `.github/workflows/*.lock.yml` | repo addition | Ignores compiled gh-aw workflows generated from their `.md` sources (`.macroscope/ignore.md:181-182`) |

Verbatim header (`.macroscope/ignore.md:1-5`):
```
---
ignoreTests: false
---
```

No truncated files were noted in this chunk; both files are presented in full.

**Covers:** `.macroscope/correctness/review-discipline.md`, `.macroscope/ignore.md`
