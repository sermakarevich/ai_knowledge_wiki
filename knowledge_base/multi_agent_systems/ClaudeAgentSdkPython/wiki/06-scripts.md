> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# scripts
**In one sentence:** The `scripts/` directory automates version pinning, CLI download/bundling, wheel building, and repo maintenance for the Python SDK release pipeline.
## Key points
- Shared version grammar lives in `scripts/_cli_version_validation.py:38-43` as `VERSION_PATTERN` plus `DIST_TAGS = ("latest", "stable")`, with `validate_version(version, *, source, allow_dist_tag)` stripping whitespace and raising `ValueError` on mismatch (`scripts/_cli_version_validation.py:100-127`).
- Wheel builds refuse moving tags: `get_bundled_cli_version()` in `scripts/build_wheel.py:236-257` reads `__cli_version__` from `src/claude_agent_sdk/_cli_version.py` and calls validation with `allow_dist_tag=False`, exiting via `_fail_unpinned()` rather than falling back to `latest`.
- CLI downloads accept moving tags: `get_cli_version()` in `scripts/download_cli.py:680-693` reads `CLAUDE_CLI_VERSION` (default `"latest"`) and validates with `allow_dist_tag=True`, passing `latest` to the installer by passing no argument at all (`scripts/download_cli.py:906-916`).
- Both install paths download the installer to a temp file, check its body (`check_install_script`, `check_powershell_install_script`), then execute it, with `retry_install()` retrying up to `MAX_INSTALL_ATTEMPTS = 3` with backoff `2**attempt_num` plus jitter (`scripts/download_cli.py:798-830`, `scripts/download_cli.py:906-931`).
- Version writers are split: `update_cli_version(new_version, version_path=None)` pins `__cli_version__` via `json.dumps` plus a callable `re.sub` replacement (`scripts/update_cli_version.py:1423-1460`), while `update_version(new_version)` rewrites `pyproject.toml` and `src/claude_agent_sdk/_version.py` (`scripts/update_version.py:1486-1518`).
- Storage guard `scripts/check_pypi_quota.py:518-564` checks `claude-agent-sdk` against `50 GiB` project and `250 MiB` per-file limits with `--warn-threshold 0.80`, writing `alert/project_pct/file_pct/summary` to `GITHUB_OUTPUT` for Slack alerts (`scripts/check_pypi_quota.py:591-610`).
- Shell helpers are intentionally narrow: `scripts/gh.sh:1096-1103` allows only `issue view`, `issue list`, `search issues`, `label list` with flags `--comments/--state/--limit/--label`, while `scripts/edit-issue-labels.sh:991-1016` reads the issue number from `GITHUB_EVENT_PATH` and accepts only `--add-label/--remove-label`.
- Dev/test setup is scripted: `scripts/initial-setup.sh:1180-1183` installs `scripts/pre-push` into `.git/hooks/`, `scripts/pre-push:1208-1224` runs `ruff check` and `ruff format --check` over `src/ tests/ scripts/`, `scripts/test-docker.sh:1281-1300` builds `Dockerfile.test` and runs `unit|e2e|all`, and `scripts/trust_workspace.py:1376-1392` records `hasTrustDialogAccepted: true` in `$CLAUDE_CONFIG_DIR/.claude.json` or `~/.claude.json`.
---
## Version validation (`_cli_version_validation.py`)
Single rule shared by the writer (`update_cli_version.py`) and readers (`download_cli.py`, `build_wheel.py`) so pins cannot drift (`scripts/_cli_version_validation.py:9-13`):

```python
VERSION_PATTERN = re.compile(r"[0-9]+\.[0-9]+\.[0-9]+(?:-[0-9A-Za-z.+-]+)?")  # scripts/_cli_version_validation.py:38
DIST_TAGS = ("latest", "stable")  # scripts/_cli_version_validation.py:43
_DIST_TAG_SHAPED = re.compile(r"[A-Za-z][0-9A-Za-z-]*")  # scripts/_cli_version_validation.py:47
```

```python
def validate_version(version: str, *, source: str, allow_dist_tag: bool) -> str:  # scripts/_cli_version_validation.py:100-127
    candidate = version.strip()
    if candidate in DIST_TAGS and allow_dist_tag:
        return candidate
    if VERSION_PATTERN.fullmatch(candidate):
        return candidate
    raise ValueError(f"Invalid {source}: {_rejection(version, allow_dist_tag)}")
```

| Parameter | Meaning |
|---|---|
| `version` | Candidate string; surrounding whitespace/`\n`/`\r` stripped before use (`scripts/_cli_version_validation.py:103-105`) |
| `source` | Where the value came from, named in the error (e.g. `"CLAUDE_CLI_VERSION"`) (`scripts/_cli_version_validation.py:109-110`) |
| `allow_dist_tag` | `True` for a download (resolves at install time), `False` for a pin into `_cli_version.py` (`scripts/_cli_version_validation.py:111-113`) |

Rejection specificity in `_rejection()` (`scripts/_cli_version_validation.py:59-97`): moving tag when pinning names the build-record rule; wrong-case tag suggests lowercase (`Did you mean 'latest'?`); leading `v` suggests stripping it (`no leading 'v'`); other word-shaped values report `not a supported dist-tag`; remainder echoes raw `version!r` with expected pattern.

## Wheel build (`build_wheel.py`)
Orchestrates update → download → build → optional cleanup (`scripts/build_wheel.py:133-147`):

```python
CLI_VERSION_FILE = Path("src/claude_agent_sdk/_cli_version.py")  # scripts/build_wheel.py:216
CLI_VERSION_PATTERN = re.compile(r'__cli_version__ = "([^"]+)"')  # scripts/build_wheel.py:219
```

```python
def get_bundled_cli_version() -> str:  # scripts/build_wheel.py:236-257
    # ... validates match.group(1) with allow_dist_tag=False, else _fail_unpinned()

def download_cli(cli_version: str | None = None) -> None:  # scripts/build_wheel.py:260-275
    if cli_version is None:
        cli_version = get_bundled_cli_version()
    os.environ["CLAUDE_CLI_VERSION"] = cli_version
```

| Flag/option | Meaning |
|---|---|
| `--version 0.1.4` | Update package version before building (`scripts/build_wheel.py:142-144`) |
| `--clean` | Clean bundled CLI after build (`scripts/build_wheel.py:145`) |
| `--skip-download` | Reuse existing bundled CLI instead of downloading (`scripts/build_wheel.py:146`) |

Platform tagging in `get_platform_tag()` (`scripts/build_wheel.py:289-324`):

| Platform | Tag |
|---|---|
| macOS arm64 / x86_64 | `macosx_11_0_arm64` / `macosx_11_0_x86_64` |
| Linux x86_64 / aarch64 | `manylinux_2_17_x86_64` / `manylinux_2_17_aarch64` |
| Windows x86_64 / arm64 / other | `win_amd64` / `win_arm64` / `win32` |

Retagging uses `python -m wheel tags --platform-tag <tag> --remove <wheel>` and deletes the old file (`scripts/build_wheel.py:327-371`). Recompression supports `--recompress zopfli|zlib` with `RECOMPRESS_ENCODERS = ("zlib", "zopfli")` (`scripts/build_wheel.py:374`) and `ZOPFLI_OPTIONS = {"numiterations": 5, "blocksplittingmax": 120}` (`scripts/build_wheel.py:380`); `require_encoder()` fails unless `zopfli` from `scripts/requirements-recompress.txt` is installed (`scripts/build_wheel.py:394-405`).

> Note: this chunk truncates `scripts/build_wheel.py` after `_member_fields`/`_same_members`/`_write_recompressed` setup (cut at `if info.compress_type == zipfile.ZIP_DEFLATED: payload =`, `10058 more characters` not shown), so the remainder of the recompress writer and `main()` are not covered here.

## CLI download (`download_cli.py`)
Fetches the Claude Code CLI via the official installer for wheel bundling (`scripts/download_cli.py:633-637`):

```python
INSTALL_VERSION_ENV_VAR = "CLAUDE_CLI_INSTALL_VERSION"  # scripts/download_cli.py:669
INSTALL_SCRIPT_ENV_VAR = "CLAUDE_CLI_INSTALL_SCRIPT"  # scripts/download_cli.py:670
MAX_INSTALL_ATTEMPTS = 3  # scripts/download_cli.py:673
DEFAULT_VERSION = "latest"  # scripts/download_cli.py:677
```

```python
def get_cli_version() -> str:  # scripts/download_cli.py:680-693
    version = os.environ.get("CLAUDE_CLI_VERSION", DEFAULT_VERSION)
    return version_validation.validate_version(
        version, source="CLAUDE_CLI_VERSION", allow_dist_tag=True)
```

Install-plan split (`scripts/download_cli.py:838-903`): `_windows_plan()` downloads `https://claude.ai/install.ps1` via `Invoke-RestMethod -OutFile $env:CLAUDE_CLI_INSTALL_SCRIPT` and runs `powershell -ExecutionPolicy Bypass -Command`; `_unix_plan()` downloads `https://claude.ai/install.sh` via `curl -fsSL --retry 5 --retry-delay 2 --retry-all-errors -o <script>` and runs `["bash", script, version]`. `latest` passes no version argument since it is the installer's own default (`scripts/download_cli.py:864-866`, `scripts/download_cli.py:895-896`).

Safety/reliability:

- `run_command()` runs with no shell, `stdin=DEVNULL`, captured output (`scripts/download_cli.py:726-741`).
- `check_install_script()` rejects a download not starting with `#!` (HTML error page with HTTP 200) and fails fast without retry (`scripts/download_cli.py:755-765`).
- `check_powershell_install_script()` strips a UTF-8 BOM, rejects empty bodies and bodies starting with `<` unless `<#` (comment-based help), failing fast (`scripts/download_cli.py:768-786`).
- `retry_install()` jitters `random.uniform(0, 5)`, fails immediately on `OSError` (missing `curl`/`bash`/`powershell`), retries `CalledProcessError` with `delay = 2**attempt_num` (`scripts/download_cli.py:798-830`).
- `find_installed_cli()` checks `shutil.which("claude")` plus `~/.local/bin/claude`, `/usr/local/bin/claude`, `~/node_modules/.bin/claude` (or `%LOCALAPPDATA%/Claude/claude.exe` on Windows) (`scripts/download_cli.py:696-723`).
- `copy_cli_to_bundle()` copies the found binary to `src/claude_agent_sdk/_bundled/claude[.exe]`, `chmod 0o755` on Unix, and prints size in MB (`scripts/download_cli.py:934-969`).

> Note: this chunk truncates `scripts/download_cli.py` at `def main()` (`743 more characters` not shown), so CLI entrypoint flags after `copy_cli_to_bundle` are not covered here.

## Version writers (`update_cli_version.py`, `update_version.py`)
`update_cli_version(new_version, version_path=None)` validates with `allow_dist_tag=False`, then replaces the one `__cli_version__` assignment (`scripts/update_cli_version.py:1423-1460`):

```python
DEFAULT_VERSION_PATH = Path("src/claude_agent_sdk/_cli_version.py")  # scripts/update_cli_version.py:1417
ASSIGNMENT_PATTERN = re.compile(r'__cli_version__ = "[^"]+"')  # scripts/update_cli_version.py:1420
literal = f"__cli_version__ = {json.dumps(new_version)}"  # scripts/update_cli_version.py:1447
new_content, count = ASSIGNMENT_PATTERN.subn(lambda _match: literal, content, count=1)  # scripts/update_cli_version.py:1453-1455
```

`json.dumps` keeps the literal closed/escaped (never `repr` single quotes, which `build_wheel` would not match); a callable `subn` replacement avoids backslash-escape expansion; missing assignment raises `ValueError` leaving the file untouched (`scripts/update_cli_version.py:1443-1457`). CLI usage: `python scripts/update_cli_version.py <version>` (`scripts/update_cli_version.py:1463-1472`).

`update_version(new_version)` rewrites both `pyproject.toml` (`^version = "..."`) and `src/claude_agent_sdk/_version.py` (`^__version__ = "..."`) with `count=1, MULTILINE` (`scripts/update_version.py:1486-1518`). CLI usage: `python scripts/update_version.py <version>` (`scripts/update_version.py:1521-1526`).

## PyPI quota (`check_pypi_quota.py`)
Daily GitHub Actions check against `https://docs.pypi.org/project-management/storage-limits/` that sets outputs for Slack alerts (`scripts/check_pypi_quota.py:499-506`):

```python
PYPI_PROJECT_LIMIT_BYTES = 50 * 1024**3  # scripts/check_pypi_quota.py:518
PYPI_FILE_LIMIT_BYTES = 250 * 1024**2  # scripts/check_pypi_quota.py:519
```

| Flag | Default | Meaning |
|---|---|---|
| `--package` | `claude-agent-sdk` | PyPI project to query via Simple API JSON (`scripts/check_pypi_quota.py:546`, `scripts/check_pypi_quota.py:522-532`) |
| `--project-limit` | `50 GiB` | Total project size limit in bytes (`scripts/check_pypi_quota.py:547-552`) |
| `--file-limit` | `250 MiB` | Per-file size limit in bytes (`scripts/check_pypi_quota.py:553-558`) |
| `--warn-threshold` | `0.80` | Fraction of limit triggering warning (`scripts/check_pypi_quota.py:559-564`) |

On breach it prints `::warning::PyPI quota threshold exceeded: ...`, otherwise `All quotas below warning threshold` (`scripts/check_pypi_quota.py:612-620`).

## GitHub helpers (`gh.sh`, `edit-issue-labels.sh`)
`scripts/gh.sh:1071-1072` wraps `gh` scoped to `GH_REPO`/`GITHUB_REPOSITORY` (`owner/repo`) with `GH_HOST=github.com` (`scripts/gh.sh:1081-1088`). Only `issue view`, `issue list`, `search issues`, `label list` are allowed; only `--comments/--state/--limit/--label` pass through; `search` rejects `repo:`/`org:`/`user:` qualifiers; `issue view` needs exactly one numeric id; `issue list`/`label list` take no positionals (`scripts/gh.sh:1090-1163`).

`scripts/edit-issue-labels.sh:991-995` reads the issue number via `jq -r '.issue.number // empty' "${GITHUB_EVENT_PATH:?...}"`, accepts only `--add-label/--remove-label`, filters both lists against `gh label list`, and no-ops when nothing valid remains (`scripts/edit-issue-labels.sh:1001-1041`), then runs `gh issue edit $ISSUE [--add-label ...] [--remove-label ...]` (`scripts/edit-issue-labels.sh:1045-1055`).

## Setup, lint, Docker, trust (`initial-setup.sh`, `pre-push`, `test-docker.sh`, `trust_workspace.py`, `requirements-recompress.txt`)
- `scripts/initial-setup.sh:1175-1183` copies `scripts/pre-push` to `.git/hooks/pre-push` and `chmod +x`.
- `scripts/pre-push:1206-1228` runs `python -m ruff check src/ tests/ scripts/` then `python -m ruff format --check src/ tests/ scripts/` (same paths as CI lint; CI additionally runs `mypy src/ scripts/`).
- `scripts/test-docker.sh:1267-1319` usage `./scripts/test-docker.sh [unit|e2e|all]` (default `unit`): builds `docker build -f Dockerfile.test -t claude-sdk-test .`, then `pytest tests/ -v` and/or `pytest e2e-tests/ -v -m e2e` (latter requires `ANTHROPIC_API_KEY`).
- `scripts/trust_workspace.py:1361-1392` computes `workspace_key()` from the resolved git root (fallback cwd, folding `\` to `/` only on Windows) and sets `projects[<key>].hasTrustDialogAccepted = true` in the global `.claude.json`, preserving existing content and failing loudly on corrupt JSON rather than replacing it.
- `scripts/requirements-recompress.txt:1237-1241` pins `zopfli==0.4.3` with four `--hash=sha256:...` wheel hashes for the `--recompress zopfli` encoder.

**Covers:** `scripts/_cli_version_validation.py`, `scripts/build_wheel.py` (truncated in source chunk), `scripts/check_pypi_quota.py`, `scripts/download_cli.py` (truncated in source chunk), `scripts/edit-issue-labels.sh`, `scripts/gh.sh`, `scripts/initial-setup.sh`, `scripts/pre-push`, `scripts/requirements-recompress.txt`, `scripts/test-docker.sh`, `scripts/trust_workspace.py`, `scripts/update_cli_version.py`, `scripts/update_version.py`
