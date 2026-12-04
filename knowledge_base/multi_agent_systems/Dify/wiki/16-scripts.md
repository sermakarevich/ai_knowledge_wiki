> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# scripts
**In one sentence:** The `scripts/` component provides baseline-aware ast-grep CI guards, a web unused-code check, and a Locust SSE stress-test harness for local workflow benchmarking.
## Key points
- Shared guard helper `scripts/ast_grep_guard.py` diffs only changed hunks (`--staged` vs `--base-rev..HEAD`) and reports only net-new ast-grep matches via surplus counting (`scripts/ast_grep_guard.py:80`, `scripts/ast_grep_guard.py:115`, `scripts/ast_grep_guard.py:280`).
- Controller SQLAlchemy guard blocks net-new `db.session.*` / `session.*` / `select|insert|update|delete|text` calls under `api/controllers`, while allowing `commit()`/`flush()` transaction borders and Flask `session.get('...')` (`scripts/check_no_new_controller_sqlalchemy.py:696`, `scripts/check_no_new_controller_sqlalchemy.py:698`, `scripts/check_no_new_controller_sqlalchemy.py:716`).
- Getattr, session-mock, and spec-mock gates enforce narrower bans: all-Python `getattr()` (`scripts/ast_grep_rules/no_new_getattr.yml:419`), `session|db_session|mock_session|read_session|write_session = Mock|MagicMock` in `api/tests/unit_tests` (`scripts/ast_grep_rules/no_new_session_mock.yml:437`, `scripts/check_no_new_session_mock.py:801`), and repo-wide `spec=`/`spec_set=` mock constructors including aliases (`scripts/check_no_spec_mock.py:853`, `scripts/ast_grep_rules/no_spec_mock.yml:453`).
- Suppressions require a reasoned same-line comment `# guard-ignore: <rule-id> -- <reason>` checked by `has_reasoned_guard_ignore()` (`scripts/ast_grep_guard.py:256`).
- Full-inventory companion `scripts/lint_controller_sqlalchemy.py` scans the current tree (default `api/controllers`) and classifies each match as `reportable|allowed|suppressed|ignored` with category breakdowns and `--json` / `--fail-on-findings` modes (`scripts/lint_controller_sqlalchemy.py:979`, `scripts/lint_controller_sqlalchemy.py:963`, `scripts/lint_controller_sqlalchemy.py:1075`).
- Node check `scripts/check-web-production-unused-after-knip-fix.mjs` requires a clean worktree, runs `knip --workspace web --production --fix`, then runs an isolated bundled Oxlint unused check and restores the checkout in `finally` (`scripts/check-web-production-unused-after-knip-fix.mjs:580`, `scripts/check-web-production-unused-after-knip-fix.mjs:624`, `scripts/check-web-production-unused-after-knip-fix.mjs:595`).
- Stress suite under `scripts/stress-test/` provisions a local benchmark app (mock OpenAI on `:5004`, Gunicorn API on `:5001`, `workflow_llm.yml` Start→LLM→End graph) and load-tests `POST /v1/workflows/run` with Locust, tracking TTFE, stream duration, and inter-event latency (`scripts/stress-test/README.md:1114`, `scripts/stress-test/setup/dsl/workflow_llm.yml:2437`, `scripts/stress-test/sse_benchmark.py:3800`).
- State for the harness lives in `scripts/stress-test/setup/config/stress_test_state.json` via `ConfigHelper` sections `admin|auth|app|api_key`, and `cleanup.py` deletes only that config dir plus `reports/` (`scripts/stress-test/common/config_helper.py:1359`, `scripts/stress-test/cleanup.py:1230`).
---
## Guard framework
Shared baseline engine in `scripts/ast_grep_guard.py` (344 lines):

```python
REPO_ROOT = Path(__file__).resolve().parents[1]
SCAN_ROOT = Path.cwd()
RULES_ROOT = REPO_ROOT / "scripts" / "ast_grep_rules"
```

```python
def parse_args(description: str | None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=description)
    diff_source_group = parser.add_mutually_exclusive_group(required=True)
    diff_source_group.add_argument("--staged", action="store_true",
        help="Inspect staged changes against HEAD, for pre-commit style usage.")
    diff_source_group.add_argument("--base-rev",
        help="Inspect changes between the provided git revision and HEAD.")
```

| Flag | Meaning (`scripts/ast_grep_guard.py:77`) |
|---|---|
| `--staged` | `git diff --cached --unified=0 --diff-filter=AM --no-ext-diff` (`scripts/ast_grep_guard.py:117`) |
| `--base-rev <rev>` | `git diff --unified=0 --diff-filter=AM --no-ext-diff <rev>..HEAD` (`scripts/ast_grep_guard.py:118`) |

Core flow (`scripts/ast_grep_guard.py:325`, `scripts/ast_grep_guard.py:290`):

```python
def run_guard(*, description, rule: Path, is_scanned_path: PathPredicate,
              is_reportable_match: MatchPredicate, violation_message: str) -> int:
def find_net_new_violations(changed_hunks, args, *, rule, is_scanned_path,
                            is_reportable_match, violation_message) -> list[Violation]:
def collect_hunk_violations(path, old_matches, new_matches, hunk: Hunk, *,
                            is_reportable_match, violation_message) -> list[Violation]:
    surplus = len(new_in_hunk) - len(old_in_hunk)
```

`run_ast_grep(source, *, rule: Path)` writes the old/new file version to a temp `.py` file and runs `ast-grep scan --rule <rule> --json=compact` (falling back from `ast-grep` to `uvx --from ast-grep-cli ast-grep`) (`scripts/ast_grep_guard.py:92`, `scripts/ast_grep_guard.py:180`). `load_file_versions()` uses `git show HEAD:<path>` / `git show :<path>` for `--staged`, or `<base>:<path>` / `HEAD:<path>` otherwise (`scripts/ast_grep_guard.py:167`). Exit codes: `1` violations, `2` runtime error, `0` clean (`scripts/ast_grep_guard.py:344`).

Reasoned ignore (`scripts/ast_grep_guard.py:256`):

```python
pattern = re.compile(rf"# guard-ignore: {re.escape(rule_id)} -- (?P<reason>\S.*)\s*$")
```

## Rule checks
Four thin wrappers around `run_guard`:

| Script | Scope (`is_scanned_path`) | Rule file |
|---|---|---|
| `scripts/check_no_new_controller_sqlalchemy.py:702` | suffix `.py\|.pyi` + under `api/controllers` (`CONTROLLER_ROOT = Path("api/controllers")`) | `scripts/ast_grep_rules/no_new_controller_sqlalchemy.yml` (`RULE_PATH`) |
| `scripts/check_no_new_getattr.py:762` | `is_python_source_path` (suffix `.py\|.pyi`) (`scripts/ast_grep_guard.py:163`) | `scripts/ast_grep_rules/no_new_getattr.yml` |
| `scripts/check_no_new_session_mock.py:805` | `.py\|.pyi` + under `api/tests/unit_tests` (`TEST_ROOT`) | `scripts/ast_grep_rules/no_new_session_mock.yml` |
| `scripts/check_no_spec_mock.py:851` | CLI `paths` args, default `[REPO_ROOT / "api"]`; scans whole tree, not diff | `scripts/ast_grep_rules/no_spec_mock.yml` via `ast-grep scan --report-style short` |

Rule details:

- `no-new-controller-sqlalchemy` (`scripts/ast_grep_rules/no_new_controller_sqlalchemy.yml:357`): `db.session.add|add_all|begin|commit|delete|execute|flush|get|merge|refresh|rollback|scalar|scalars`, same for bare `session.*`, plus `Session()`, `sessionmaker()`, bare and `sa.|sqlalchemy.|db.`-qualified `select|insert|update|delete|text`. Message: `net-new direct SQLAlchemy call in controller code`.
- Exemptions in `scripts/check_no_new_controller_sqlalchemy.py:707`: `ALLOWED_SESSION_METHODS = frozenset({"commit", "flush"})` with prefix check on `db.session.commit(|flush(` / `session.commit(|flush(`; Flask cookie-session `FLASK_SESSION_GET_PATTERN = re.compile(r"^session\.get\(\s*['\"]")` (`scripts/check_no_new_controller_sqlalchemy.py:697`); plus `has_reasoned_guard_ignore(match.source_line, "no-new-controller-sqlalchemy")`.
- `no-new-getattr` (`scripts/ast_grep_rules/no_new_getattr.yml:419`): `getattr($OBJ, $NAME[, $$$REST])`, `builtins.getattr(...)`, `__builtins__.getattr(...)`.
- `no-new-session-mock` (`scripts/ast_grep_rules/no_new_session_mock.yml:437`): `$SESSION = MagicMock($$$ARGS)` / `Mock($$$ARGS)` with `SESSION` regex `^(session|db_session|mock_session|read_session|write_session)$`.
- `no-spec-mock` (`scripts/ast_grep_rules/no_spec_mock.yml:449`): message `Use a real instance or a concrete test fake instead of a spec-based mock.`; matches `$CALLEE($$$ARGS)` where direct args contain `spec|spec_set` keyword, `**{"spec": ...}` dict-splat, or positional spec, and callee is `Mock|MagicMock|AsyncMock|NonCallableMock|NonCallableMagicMock` (qualified, `from unittest.mock import X as Y`, or `$CALLEE = $ORIGINAL` alias).

## Inventory scanner
`scripts/lint_controller_sqlalchemy.py` (224 lines) reuses the controller guard predicates for off-CI audits:

```python
DEFAULT_CONTROLLER_DIR = REPO_ROOT / "api" / "controllers"
SESSION_METHOD_PATTERN = re.compile(r"^(?:db\.session|session)\.(?P<method>[A-Za-z_][A-Za-z0-9_]*)\(")
```

| Flag | Effect (`scripts/lint_controller_sqlalchemy.py:922`) |
|---|---|
| `paths` (positional) | Files/dirs to scan; default `api/controllers` |
| `--include-allowed` | Print allowed `flush()/commit()` findings |
| `--include-suppressed` | Print reasoned suppressions |
| `--summary-only` | Counts without per-finding details |
| `--json` | `{"summary": {...}, "findings": [...]}` via `jsonable_findings()` |
| `--fail-on-findings` | Exit 1 when any `reportable` exists; otherwise report-only |

`category_for_match()` yields `scoped-session.<method> | explicit-session.<method> | session-factory | sql-expression-qualified | sql-expression` (`scripts/lint_controller_sqlalchemy.py:963`); `classification_for_match()` yields `allowed | suppressed | ignored | reportable` (`scripts/lint_controller_sqlalchemy.py:979`). Text report prints `Controller SQLAlchemy scan: N reportable, N allowed, N suppressed, N ignored` plus `REPORTABLE BY CATEGORY/FILE` (`scripts/lint_controller_sqlalchemy.py:1017`).

## Web unused check
`scripts/check-web-production-unused-after-knip-fix.mjs` (158 lines) resolves the bundled Oxlint binary via `vite-plus` (`vitePlusRequire.resolve('oxlint/package.json')`) to avoid unrelated project lint rules (`scripts/check-web-production-unused-after-knip-fix.mjs:530`). Steps: `ensureCleanWorktree()` aborts on `git status --porcelain=v1` output; run `knip --workspace web --production --fix`; run `node <oxlint> --config web/oxlint.unused.config.json --format json .`; map `diagnostics[].labels[0]` to `path:line:column code message`; exit 1 if any remain; always `git restore --staged --worktree .` + `git clean -fd -- web` (`scripts/check-web-production-unused-after-knip-fix.mjs:595`).

## Stress-test harness
`scripts/stress-test/README.md` (99 lines): Locust suite for streaming `POST /v1/workflows/run` measuring connections, event throughput, TTFE, stream duration, inter-event latency, failures. Serve API with `uv run --project api gunicorn --chdir api --bind 0.0.0.0:5001 --workers 4 --worker-class gevent --timeout 120 --keep-alive 5 app:app`, start `python scripts/stress-test/setup/mock_openai_server.py` (`:5004`), provision with `setup_all.py`, run `./scripts/stress-test/run_locust_stress_test.sh` (`scripts/stress-test/README.md:1122`).

Workload env (`scripts/stress-test/README.md:1174`, `scripts/stress-test/sse_benchmark.py:3832`):

| Variable | Default | Purpose |
|---|---|---|
| `WORKFLOW_PATH` | `/v1/workflows/run` | Request path |
| `CONNECT_TIMEOUT` | `10` | Connection timeout (s) |
| `READ_TIMEOUT` | `60` | Stream read timeout (s) |
| `TERMINAL_EVENTS` | `workflow_finished,error` | Terminal event names |
| `QUESTIONS_FILE` | empty | One question/line; else built-ins |
| `WAIT_TIME` | `0` | `0` = next request immediately, else random 1–3 s wait |

`locust.conf` defaults (`scripts/stress-test/locust.conf:1863`): `host = http://localhost:5001`, `users = 10`, `spawn-rate = 2`, `run-time = 1m`, `locustfile = scripts/stress-test/sse_benchmark.py`, `headless = true`, `print-stats = true`. `run_locust_stress_test.sh` (235 lines) health-checks `:5001/health` and `:5004/v1/models`, warns on Flask debug (`werkzeug`), reads token from `setup/config/stress_test_state.json`, offers headless vs Web UI `:8089`, writes timestamped `reports/YYYYMMDD_HHMMSS/` (`locust_summary.txt`, `locust_report.html`, `locust_stats*.csv`, `sse_metrics_*.json`) (`scripts/stress-test/run_locust_stress_test.sh:1944`).

Setup chain (`scripts/stress-test/setup_all.py:3722`): `setup_admin.py → login_admin.py → install_openai_plugin.py → configure_openai_plugin.py → import_workflow_app.py → create_api_key.py → publish_workflow.py`, plus standalone `run_workflow.py` smoke test. Admin creds from `STRESS_TEST_ADMIN_EMAIL` (default `test@dify.ai`), `STRESS_TEST_ADMIN_USERNAME` (default `dify`), `STRESS_TEST_ADMIN_PASSWORD` (default `password123`) (`scripts/stress-test/setup/setup_admin.py:3500`). `login_admin.py` base64-encodes the password like the web client (`encode_sensitive_field()`) and saves `access_token|refresh_token|csrf_token` from response cookies (`scripts/stress-test/setup/login_admin.py:2892`, `scripts/stress-test/setup/login_admin.py:2943`). Plugin id `langgenius/openai:0.2.5@373362a028986aae53a7baf73a7f11991ba3c22c69eaf97d6cde048cfd4a9f98` configured with `openai_api_base: http://host.docker.internal:5004` (`scripts/stress-test/setup/install_openai_plugin.py:2737`, `scripts/stress-test/setup/configure_openai_plugin.py:2172`). DSL fixture `workflow_llm.yml` (177 lines, `version: 0.4.0`, model `gpt-4o` provider `langgenius/openai/openai`) wires Start(`question` text-input) → LLM(`{{#1757611990947.question#}}`) → End(`answer`) (`scripts/stress-test/setup/dsl/workflow_llm.yml:2493`).

Common helpers: `common/config_helper.py` (314 lines) unifies state file `stress_test_state.json` with sections `admin|auth|app|api_key` (`StressTestState`), legacy map `admin_config→admin, token_config→auth, app_config→app, api_key_config→api_key`, and accessors `get_token()|get_csrf_token()|get_app_id()|get_api_key()|console_auth_headers()|console_auth_cookies()` (`scripts/stress-test/common/config_helper.py:1368`, `scripts/stress-test/common/config_helper.py:1609`). `common/logger_helper.py` (219 lines) provides `Logger` (`debug|info|success|warning|error|step|progress|separator|header|box|list_item|key_value|spinner_*`) and `ProgressLogger(total_steps)` with elapsed-time progress bar (`scripts/stress-test/common/logger_helper.py:1656`, `scripts/stress-test/common/logger_helper.py:1776`). `cleanup.py` (89 lines) removes `setup/config/` and `reports/` only — not Dify resources — prompting `[yes/no]` when interactive (`scripts/stress-test/cleanup.py:1230`). `test_setup_scripts.py` (119 lines) unit-tests state getters, base64 password encoding, env credential builders, `confirm()` default-yes, missing-`app_id` key creation failure, and import/install predicates (`is_non_blocking_install_response`, `is_successful_import_response`) (`scripts/stress-test/test_setup_scripts.py:4188`).

Mock server `setup/mock_openai_server.py` (205 lines, Flask on `0.0.0.0:5004`): `GET /v1/models`, `POST /v1/chat/completions` (streaming SSE word-by-word with `0.05` s delay ending `data: [DONE]`, or blocking JSON), `POST /v1/completions`, `POST /v1/embeddings` (1536-dim `[0.1]*1536`), `GET /v1/models/<model_id>`, `GET /health` (`scripts/stress-test/setup/mock_openai_server.py:3024`, `scripts/stress-test/setup/mock_openai_server.py:3044`, `scripts/stress-test/setup/mock_openai_server.py:3150`).

`sse_benchmark.py` (751 lines) defines Locust `HttpUser` streaming `POST {WORKFLOW_PATH}` with `inputs.question`, W3C `SSEParser`, thread-safe `MetricsTracker` (capped `max_samples = 10000` deques, 10 s sliding-window rates, TTFE/stream-duration/inter-event p50/p95 via `statistics.quantiles(..., n=20)`) and 5 s live updates plus JSON report (`scripts/stress-test/sse_benchmark.py:3953`, `scripts/stress-test/sse_benchmark.py:4115`). Note: the chunk truncates this file at `self.event_type` (`scripts/stress-test/sse_benchmark.py:4151`, `... (truncated, 17266 more characters)`); details beyond the parser preamble are not covered here.

**Covers:** `scripts/ast_grep_guard.py`; `scripts/ast_grep_rules/no_new_controller_sqlalchemy.yml`, `no_new_getattr.yml`, `no_new_session_mock.yml`, `no_spec_mock.yml`; `scripts/check_no_new_controller_sqlalchemy.py`, `scripts/check_no_new_getattr.py`, `scripts/check_no_new_session_mock.py`, `scripts/check_no_spec_mock.py`; `scripts/lint_controller_sqlalchemy.py`; `scripts/check-web-production-unused-after-knip-fix.mjs`; `scripts/stress-test/README.md`, `cleanup.py`, `common/__init__.py`, `common/config_helper.py`, `common/logger_helper.py`, `locust.conf`, `run_locust_stress_test.sh`, `setup_all.py`, `sse_benchmark.py` (truncated in chunk), `test_setup_scripts.py`, `setup/configure_openai_plugin.py`, `setup/create_api_key.py`, `setup/dsl/workflow_llm.yml`, `setup/import_workflow_app.py`, `setup/install_openai_plugin.py`, `setup/login_admin.py`, `setup/mock_openai_server.py`, `setup/publish_workflow.py`, `setup/run_workflow.py`
