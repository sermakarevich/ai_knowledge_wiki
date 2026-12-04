[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Scripts
**In one sentence:** The `scripts/` directory holds dev- and CI-utility programs that check VCR cassettes, gather PR review context, narrow Pyright runs to changed files, audit test time budgets, and upload/verify provider test files.
## Key points
- `scripts/check_cassettes.py:160` defines `main()` which matches every cassette file to a test and returns a non-zero exit code when orphans exist, printing `Orphaned cassettes check: {matched} matched, {len(orphans)} orphaned`.
- `scripts/check_cassettes.py:126` defines `get_all_cassettes()` returning `{test_file_stem: set of cassette names (without .yaml)}` by scanning `Path('tests').rglob('cassettes')`, while `scripts/check_cassettes.py:145` defines `get_all_tests()` using AST parsing to find cassette-backed tests.
- `scripts/gather-pydantic-ai-review-context.sh:244` writes PR review context into `$GITHUB_WORKSPACE/.review-context/` (workspace root, not `/tmp` or `.github/`) and `scripts/gather-review-context.sh:538` writes the legacy douwebot variant into `.github/.review-context`.
- `scripts/typecheck_changed.py:1456` defines `main(run, clock)` which type-checks only files a change can reach plus transitive importers, falling back to every file (minus unchanged `tests/`) or to `make typecheck-pyright` under documented conditions.
- `scripts/typecheck_changed.py:1327` records last-passing state in checkpoint `pyright-checkpoint.json` under the git directory (`_NESTED_PROJECTS = ('.github/scripts',)` at `scripts/typecheck_changed.py:1334`), and `scripts/typecheck_changed.py:1492` stores it per-worktree, never committed.
- `scripts/list_over_budget_tests.py:893` defines `main()` printing each test over budget slowest-first from CI `--durations` logs, with `--budget` default `8.0` and `--jobs` default `3\.13 \(all-extras` (`scripts/list_over_budget_tests.py:897-900`).
- `scripts/upload_test_files.py:1675` defines `async main()` uploading `tests/assets` files (`kiwi.jpg`, `dummy.pdf`, `marcelo.mp3`, `small_video.mp4`) to OpenAI/Anthropic/xAI/Google/Vertex/S3, and `scripts/verify_bedrock_access.py:1715`, `scripts/verify_vertex_gcs.py:1864`, `scripts/verify_vertex_gcs_all_types.py:1948`, `scripts/verify_vertex_gcs_tool_result.py:1979` verify S3/Bedrock and Vertex `gs://` paths.
---
## Cassette check (`check_cassettes.py`)
Verifies every VCR cassette file has a corresponding test function; orphaned cassettes indicate dead code (`scripts/check_cassettes.py:9-14`).

Usage (`scripts/check_cassettes.py:20-21`):

```
python scripts/check_cassettes.py [--verbose]
```

Key helpers (verbatim names):

```
_FORBIDDEN_CHARS = r"""<>?%*:|"'/\\"""
_SANITIZE via _sanitize_cassette_name(name: str) -> str
_has_vcr_marker(decorator_list: list[ast.expr]) -> bool
_has_module_vcr_marker(tree: ast.Module) -> bool
_collect_vcr_tests_from_file(path: Path) -> set[str]
_collect_all_tests_from_file(path: Path) -> set[str]
get_all_cassettes() -> dict[str, set[str]]
get_all_tests() -> dict[str, set[str]]
main() -> int
```

Behavior details:
- Does not handle custom cassette names passed as args, e.g. `@pytest.mark.vcr('custom_cassette.yaml')`; all cassettes should follow the path setup in `conftest.py` (`scripts/check_cassettes.py:16-18`).
- Detects `@pytest.mark.vcr` with or without parens (`scripts/check_cassettes.py:41-49`), plus module-level `pytestmark = [..., pytest.mark.vcr, ...]` (`scripts/check_cassettes.py:52-61`).
- Only `test_`-prefixed functions/methods count; parametrized tests strip `[]` suffixes but cassettes use the base name (`scripts/check_cassettes.py:76-80`, `scripts/check_cassettes.py:184-187`).
- Realtime WebSocket cassettes under `tests/realtime/ws_cassettes.py` use one `test_<provider>_ws.py` file per provider keyed off `_WS_CASSETTE_SUFFIX = '_ws'` with no `vcr` marker, so every test function counts (`scripts/check_cassettes.py:95-99`); `_SECOND_CASSETTE_SUFFIXES = ('_sideband', '_and_http')` subdirectories are attributed back to the same `<module>.py` test (`scripts/check_cassettes.py:101-105`).
- Handles double extensions like `.xai.yaml` via `f.stem[:-4] if f.stem.endswith('.xai') else f.stem` (`scripts/check_cassettes.py:139`).

## PR review-context gatherers (`gather-pydantic-ai-review-context.sh`, `gather-review-context.sh`)
Both scripts collect PR title/body/author/labels, issue and inline review comments (GraphQL `reviewThreads`), related issues, merge-base function-context diffs, and line-annotated per-file diffs.

| Script | Output dir | Consumer | Entry |
|---|---|---|---|
| `gather-pydantic-ai-review-context.sh` | `${GITHUB_WORKSPACE:-$PWD}/.review-context` (`scripts/gather-pydantic-ai-review-context.sh:246`) | CI Review agent | `scripts/gather-pydantic-ai-review-context.sh <pr-number> [repo]` |
| `gather-review-context.sh` | `.github/.review-context` (`scripts/gather-review-context.sh:538`) | douwebot / legacy Claude-action via `bots.yml` | `scripts/gather-review-context.sh <pr-number> [repo]` |

Why the newer script lives at workspace root (verbatim, `scripts/gather-pydantic-ai-review-context.sh:226-234`):

> the agent's `Read` tool refuses any path outside the workspace, so a `/tmp` destination makes every instructed read fail (#6766 measured ~15 failed `Read` calls per run, in 80 of 80 sampled runs). But gh-aw's pre-agent flow also runs a "Save/Restore agent config folders from base branch" step that rewrites `.github/` (and `.agents`, `.claude`, `.codex`, …) from the BASE branch, so anything written inside those is liable to be wiped or shadowed.

Notable parameters and internals:
- `PR_NUMBER="${1:?Usage: $0 <pr-number> [repo]}"`, `REPO="${2:-$(gh repo view --json nameWithOwner --jq .nameWithOwner)}"` (`scripts/gather-pydantic-ai-review-context.sh:244-245`; same at `scripts/gather-review-context.sh:536-537`).
- `PR_HEAD_DIR="${PR_HEAD_DIR:-.}"` only in the legacy script: base ref stays at workspace root while only the diff may read the untrusted fork tree (`scripts/gather-review-context.sh:541-546`).
- `track_tmp` / `cleanup_tmp` with `trap cleanup_tmp EXIT` only in the newer script (`scripts/gather-pydantic-ai-review-context.sh:249-259`).
- Review-thread compaction rule: compact if `(resolved AND outdated) OR (all comments predate last douwebot review)`; truncate bodies with `gsub("[\\r\\n]+"; "  ") | if length > 200 then .[:200] + "..."` (`scripts/gather-pydantic-ai-review-context.sh:355-395`; same at `scripts/gather-review-context.sh:641-681`).
- Related-issue extraction: `grep -oiP '(?:closes|fixes|resolves|close|fix|resolve)\s*#\K\d+'` plus full-URL form (`scripts/gather-pydantic-ai-review-context.sh:402-403`; same at `scripts/gather-review-context.sh:688-690`).
- Merge base always fetched from `https://github.com/${REPO}.git` (not `origin`) to avoid stale fork base branches; falls back to `gh pr diff` when unavailable (`scripts/gather-pydantic-ai-review-context.sh:410-426`; same at `scripts/gather-review-context.sh:697-713`).
- Per-file diffs use `git diff -W --no-color` (function context) split by `awk` on `^diff --git`, skipping `uv.lock` and `/cassettes/` paths, sanitizing `/` to `__` (`scripts/gather-pydantic-ai-review-context.sh:431-459`; same at `scripts/gather-review-context.sh:718-746`).
- Diff lines annotated with `NL:<n>` / `OL:<n>` prefixes within `NEAR = 3` context lines so the bot can target inline comments (`scripts/gather-pydantic-ai-review-context.sh:463-466`; same at `scripts/gather-review-context.sh:748-753`).
- TODO to consolidate the fork once the Claude-action workflow migrates to the Pydantic AI gh-aw shim (`scripts/gather-pydantic-ai-review-context.sh:236-240`).

## Incremental typecheck (`typecheck_changed.py`, `test_typecheck_changed.py`)
`make typecheck` runs Pyright over every `[tool.pyright] include` file; `make typecheck-changed` runs `python scripts/typecheck_changed.py` to narrow to changed files plus transitive importers (`scripts/typecheck_changed.py:1269-1273`).

| Config / flag | Meaning |
|---|---|
| `PYRIGHT_TIME_BUDGET` | Fail a passing run slower than this many seconds (`scripts/typecheck_changed.py:1292-1293`); non-finite/positive values print `` `PYRIGHT_TIME_BUDGET` is `<setting>`, which is not a finite positive number of seconds. `` and return `2` (`scripts/typecheck_changed.py:1473-1475`) |
| `PYRIGHT_PYTHON` | Passed through as `--pythonversion` to Pyright (`scripts/typecheck_changed.py:1488-1489`, `scripts/typecheck_changed.py:1522`) |
| `CI` | When set, skip narrowing: `_check_everything(runner, 'CI is set')` (`scripts/typecheck_changed.py:1478-1480`) |
| `CHECKPOINT_NAME = 'pyright-checkpoint.json'` | Stored under `git rev-parse --absolute-git-dir` (`scripts/typecheck_changed.py:1327`, `scripts/typecheck_changed.py:1491`) |
| `_NESTED_PROJECTS = ('.github/scripts',)` | Dot-directory project checked whole via its own `pyrightconfig.json` when reached (`scripts/typecheck_changed.py:1289-1290`, `scripts/typecheck_changed.py:1334`) |
| `_CONFIGURATION_FILES` | `pyproject.toml`, `uv.lock`, `Makefile`, plus nested `pyrightconfig.json`; any change forces a broad run (`scripts/typecheck_changed.py:1339-1344`) |
| `_TESTS_PREFIX = 'tests/'` | Unchanged tests excluded locally; CI is the gate for source changes breaking test typing (`scripts/typecheck_changed.py:1352-1357`, `scripts/typecheck_changed.py:1498-1502`) |

Core flow in `main()` (`scripts/typecheck_changed.py:1456-1526`): parse budget, build `_BudgetedRunner(run, clock, budget)`, load project, hash tracked files, diff against checkpoint, compute `_parse_imports` / `_reached(changed, deleted, stored, imports)`, intersect with `checkable`, fall back to every checkable file when `_reason_to_check_everything(...)` fires or when `len(affected) * 2 > len(checkable)` (`scripts/typecheck_changed.py:1519-1520`); print `Nothing to type-check: no change since Pyright last passed reaches a file it reports on.` and return `0` when nothing is reached (`scripts/typecheck_changed.py:1517-1518`).

Supporting types and runners (verbatim): `Runner = Callable[[Sequence[str]], int]`, `Clock = Callable[[], float]`, `_FileState{hash, imports}`, `_Checkpoint{keys, files}`, `_Project{include, exclude, import_roots, environment_roots}`, `run_command()`, `_BudgetedRunner(run, clock, budget)` (`scripts/typecheck_changed.py:1320-1453`).

`scripts/test_typecheck_changed.py:916-1030` builds a fixture project (`pkg_src/pkg/{leaf,middle,top,aside,spare0-3}.py`, `tests/test_leaf.py`, `pyproject.toml`, `uv.lock`, `Makefile`) with helpers `_Recorder`, `_Clock`, `_write`, `_edit`, `_stage`, `_typecheck`, and asserts behaviors such as: first run checks every tracked file (`scripts/test_typecheck_changed.py:1067-1075`), unchanged run checks nothing (`scripts/test_typecheck_changed.py:1078-1084`), leaf edit checks `leaf/middle/top` (`scripts/test_typecheck_changed.py:1094-1098`), stub `.pyi` edit checks reader plus stub (`scripts/test_typecheck_changed.py:1170-1178`), dot-directory files are skipped (`scripts/test_typecheck_changed.py:1190-1199`).

## Test-budget audit (`list_over_budget_tests.py`)
Lists tests over the per-test time budget from `--durations` output of a CI run; `tests/cost_guards.py` fails tests whose setup+call exceed `PYRIGHT_TEST_BUDGET_SECONDS`-style budget (`PYTEST_TEST_BUDGET_SECONDS` in docstring, `scripts/list_over_budget_tests.py:842-851`).

Usage (verbatim, `scripts/list_over_budget_tests.py:848`):

```
uv run scripts/list_over_budget_tests.py <run-id> [--budget 8] [--jobs 'all-extras']
```

Internals: `ANSI_ESCAPE`, `DURATION = re.compile(r'\s(?P<seconds>\d+\.\d+)s (?P<phase>setup|call|teardown)\s+(?P<nodeid>\S+::\S+)')` (`scripts/list_over_budget_tests.py:863-864`); `job_log(job_id)` reads `repos/{owner}/{repo}/actions/jobs/{job_id}/logs` via `gh api` (`scripts/list_over_budget_tests.py:867-871`); `over_budget(log, budget)` sums setup+call per `nodeid` (`scripts/list_over_budget_tests.py:881-890`); caveats that setup of shared fixtures is counted here but not by the guard, and pytest only prints the slowest `--durations=N` phases (`scripts/list_over_budget_tests.py:850-852`).

## Test-file upload and access checks (`upload_test_files.py`, `verify_*.py`)
`ASSETS = Path(__file__).parent.parent / 'tests' / 'assets'` (`scripts/upload_test_files.py:1556`); `async main()` defaults to `['openai', 'anthropic', 'xai', 'google', 'google-vertex', 'bedrock']` or `sys.argv[1:]` providers (`scripts/upload_test_files.py:1676`).

| Function / script | What it uploads or checks |
|---|---|
| `upload_openai()` (`scripts/upload_test_files.py:1559-1574`) | `kiwi.jpg` + `dummy.pdf` with `purpose='assistants'` via `AsyncOpenAI` |
| `upload_anthropic()` (`scripts/upload_test_files.py:1577-1588`) | Same two files via `client.beta.files.upload` |
| `upload_xai()` (`scripts/upload_test_files.py:1591-1609`) | Same two files via `AsyncOpenAI(base_url='https://api.x.ai/v1')` |
| `upload_google()` (`scripts/upload_test_files.py:1612-1629`) | `kiwi.jpg`, `dummy.pdf`, `marcelo.mp3`, `small_video.mp4` with explicit MIME types via `client.files.upload` |
| `upload_google_vertex()` (`scripts/upload_test_files.py:1632-1649`) | Same four files to GCS bucket `pydantic-ai-test-files-vertex` under `test-files/` |
| `upload_bedrock_s3()` (`scripts/upload_test_files.py:1652-1672`) | `kiwi.jpg`, `dummy.pdf`, `small_video.mp4` to `BEDROCK_S3_BUCKET` (default `pydantic-ai-test-files`) |
| `verify_bedrock_access.py:1715` | Lists `s3://pydantic-ai-test-files/test-files/`, converses with `us.amazon.nova-2-lite-v1:0` and `us.anthropic.claude-sonnet-4-5-20250929-v1:0` in `us-east-1`, plus S3-image-in-`toolResult` case |
| `verify_vertex_gcs.py:1829-1869` | `generate_content(model='gemini-2.5-flash')` with `Part(file_data={'file_uri': gcs_uri, 'mime_type': ...})` for image/document/audio/video |
| `verify_vertex_gcs_all_types.py:1901-1954` | Same four types but as tool-result flow with `FunctionCall`/`FunctionResponse` + separate `file_data` part |
| `verify_vertex_gcs_tool_result.py:1979-2056` | Two variants: `gs://` inside `FunctionResponse.response['file']` vs. as a separate `file_data` part alongside `function_response` |

Truncated in chunk: `scripts/gather-pydantic-ai-review-context.sh` (shown 636 lines, cut mid-diff-annotation `awk`), `scripts/gather-review-context.sh` (shown 344 lines, cut at changed-files listing), `scripts/test_typecheck_changed.py` (shown 648 lines, cut mid execution-environment test), `scripts/typecheck_changed.py` (shown 572 lines, cut at `_NESTED_PROJECTS` constant block). Claims above use only the visible portions.

**Covers:** `scripts/check_cassettes.py`, `scripts/gather-pydantic-ai-review-context.sh`, `scripts/gather-review-context.sh`, `scripts/list_over_budget_tests.py`, `scripts/test_typecheck_changed.py`, `scripts/typecheck_changed.py`, `scripts/upload_test_files.py`, `scripts/verify_bedrock_access.py`, `scripts/verify_vertex_gcs.py`, `scripts/verify_vertex_gcs_all_types.py`, `scripts/verify_vertex_gcs_tool_result.py`
