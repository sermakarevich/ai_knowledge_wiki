[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Scripts
**In one sentence:** The `scripts/` component automates Apache release builds, verification, licensing, and repository maintenance for Burr.
## Key points
- Defines source-vs-distribution policy with a per-artifact inclusion table covering build scripts, library source, tests, READMEs, documentation, deployment templates, built UI artifacts, and demo/other examples (07-scripts.md:40-50).
- Provides `scripts/apache_release.py` as the main release script to build git archive, sdist, and wheel artifacts with GPG signing, SHA512 checksums, `twine check`, SVN upload, promotion, verification, and vote/result/announce email generation (07-scripts.md:84-117).
- Provides `scripts/verify_apache_artifacts.py` to validate signatures, checksums, archive readability, LICENSE/NOTICE/DISCLAIMER presence, Apache RAT license results, reproducible rebuilds, and artifact contents inspection (07-scripts.md:239-271) (07-scripts.md:1833-1853).
- Provides `scripts/ci_smoke_server.py` as a CI end-to-end wheel smoke test that installs the wheel in a fresh venv, starts the `burr` server, runs a tracked app, and verifies UI serving plus project visibility over the HTTP API (07-scripts.md:820-835) (07-scripts.md:1002-1097).
- Provides `scripts/generate_wheel_license.py` to derive the third-party section of `LICENSE-wheel` from the UI vite sourcemap's `node_modules` sources, with `--check` for CI and `--sourcemap` for reuse, and `scripts/check_asf_headers.py` to enforce ASF headers on `.py`/`.yml`/`.yaml`/`.sh` files via `.rat-excludes` (07-scripts.md:1146-1173) (07-scripts.md:681-698).
- Provides `scripts/milestone_management_preview.py` plus `scripts/setup_keys.sh` and `scripts/templates/*.j2` for milestone-assignment preview (`--base-branch`, `--open-milestones`), GPG/KEYS onboarding, and vote/result/announce email rendering (07-scripts.md:284-295) (07-scripts.md:1441-1453) (07-scripts.md:1571-1644) (07-scripts.md:1650-1810).
---
## Source-vs-distribution policy and release process
Verbatim policy scope (07-scripts.md:33-38): the project clarifies "What counts as source code, and should thus be included in the `sdist`" and "What should be included in the build?"

| | source tar.gz | sdist | whl | Reasoning (07-scripts.md:40-50) |
|---|---|---|---|---|
| Build Scripts | ✓ | ✓ | ✗ | Needed to reproduce build, developer-only |
| Library Source code | ✓ | ✓ | ✓ | Core library in all three |
| Tests (integration and unit) | ✓ | ✓ | ✗ | Users/PMC build from source and validate |
| READMEs | ✓ | ✓ | ✓ | `README.md`, `LICENSE`, `NOTICE`, `DISCLAIMER` in all three |
| Documentation | ✓ | ✗ | ✗ | For voters only, not needed to build/use |
| Deployment templates | ✓ | ✓ | ✓ | Referred to by utility deploy commands |
| Built artifacts (UI, etc...) | ✗ | ✗ | ✓ | Built npm packages only in whl |
| Examples required for demo server | ✓ | ✓ | ✓ | Four examples per `pyproject.toml` for single-command demo |
| Other examples | ✓ | ✗ | ✗ | Documentation-like, voters only |

Environment prerequisites (07-scripts.md:62-68): `Python 3.9+`, `flit`, `twine`, GPG key, `Node.js + npm`, Apache RAT jar (optional). Setup excerpt (07-scripts.md:70-80):
```bash
pip install flit
pip install -e ".[cli]"
gpg --list-secret-keys
cd telemetry/ui && npm install && npm run build && cd ../..
```

## `scripts/apache_release.py`
Main release script declaration (07-scripts.md:86): `Main release script: scripts/apache_release.py`. Build summary (07-scripts.md:84): "Creates the three required distributions: git archive (voting artifact), sdist (source distribution), and wheel (binary distribution). All artifacts are automatically signed with GPG and checksummed with SHA512."

Verbatim commands (07-scripts.md:89-117):
```bash
python scripts/apache_release.py all 0.41.0 0 your_apache_id
python scripts/apache_release.py archive 0.41.0 0
python scripts/apache_release.py sdist 0.41.0 0
python scripts/apache_release.py wheel 0.41.0 0
python scripts/apache_release.py upload 0.41.0 0 your_apache_id
python scripts/apache_release.py upload 0.41.0 0 your_apache_id --dry-run
python scripts/apache_release.py promote 0.41.0-RC0 your_apache_id
python scripts/apache_release.py promote 0.41.0-RC0 your_apache_id --dry-run
python scripts/apache_release.py verify 0.41.0 0
python scripts/apache_release.py all 0.41.0 0 your_apache_id --no-upload
python scripts/apache_release.py vote-email --version 0.41.0 --rc 0
python scripts/apache_release.py result-email --version 0.41.0 --rc 0 --binding-yes 3 --non-binding-yes 2 --binding-no 0 --non-binding-no 1
python scripts/apache_release.py announce-email --version 0.41.0
```
Positional-arg note (07-scripts.md:91): "`version`, `rc_num`, and `apache_id` are POSITIONAL arguments." Output (07-scripts.md:119): "`dist/` directory with tar.gz (archive + sdist), whl, plus .asc and .sha512 files. The wheel is validated with `twine check`."

Configuration excerpts (07-scripts.md:347-360):
```python
PROJECT_SHORT_NAME = "burr"
VERSION_FILE = "pyproject.toml"
VERSION_PATTERN = r'version\s*=\s*"(\d+\.\d+\.\d+)"'
TEMPLATES_DIR = Path(__file__).resolve().parent / "templates"
PROJECT_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_DEV_SVN_ROOT = f"https://dist.apache.org/repos/dist/dev/incubator/{PROJECT_SHORT_NAME}"
DEFAULT_RELEASE_SVN_ROOT = f"https://dist.apache.org/repos/dist/release/incubator/{PROJECT_SHORT_NAME}"
```
Required wheel examples (07-scripts.md:363-370): `__init__.py`, `email-assistant`, `multi-modal-chatbot`, `streaming-fastapi`, `deep-researcher`, `hello-world-counter`.

Promotion behavior (07-scripts.md:130-137): checks out RC from `dist/dev` to validate source archive, sdist, wheel plus `.asc`/`.sha512`; refuses if target release directory exists; copies voted RC server-side via single atomic `svn cp` (e.g. `dist/release/incubator/burr/0.41.0`); leaves existing directories and shared `KEYS` untouched; prints final PyPI upload command. Voter manual wheel rebuild without signing (07-scripts.md:204-231): build UI with `npm install`/`npm run build`, `cp -a telemetry/ui/build/. burr/tracking/server/build/`, replace `burr/examples` symlink with `__init__.py` plus the four demo example dirs, `flit build --format wheel`, then restore symlink.

## `scripts/verify_apache_artifacts.py`
Purpose (07-scripts.md:1833-1838): "Comprehensive verification tool for Apache release artifacts. Checks signatures, checksums, archive integrity, license metadata, reproducible rebuilds, and Apache RAT results."

Verbatim commands (07-scripts.md:259-270):
```bash
python scripts/verify_apache_artifacts.py signatures
python scripts/verify_apache_artifacts.py licenses --rat-jar apache-rat-0.15.jar
python scripts/verify_apache_artifacts.py all --rat-jar apache-rat-0.15.jar
python scripts/verify_apache_artifacts.py list-contents dist/apache-burr-0.41.0-incubating-src.tar.gz
python scripts/verify_apache_artifacts.py list-contents dist/apache_burr-0.41.0-py3-none-any.whl
```
Full CLI forms documented in-script (07-scripts.md:1841-1852): `signatures`, `artifacts`, `licenses --rat-jar`, `reproducible`, `all --rat-jar ... --vote-email`. RAT prerequisite (07-scripts.md:250-254): `curl -O https://repo1.maven.org/maven2/org/apache/rat/apache-rat/0.15/apache-rat-0.15.jar`.

Exact constants (07-scripts.md:1875-1881):
```python
PROJECT_SHORT_NAME = "burr"
REQUIRED_TEXT_FILES = ("LICENSE", "NOTICE", "DISCLAIMER")
WHEEL_LICENSE_FILES = ("LICENSE-wheel",)
WHEEL_REQUIRED_TEXT_FILES = ("NOTICE", "DISCLAIMER") + WHEEL_LICENSE_FILES
```

## `scripts/ci_smoke_server.py`
Purpose (07-scripts.md:820-827): "Installs the wheel into a fresh venv (outside the source tree), starts the `burr` tracking server, runs a simple tracked application, and verifies the server observes it via the HTTP API."

Usage (07-scripts.md:830): `python scripts/ci_smoke_server.py --wheel dist/apache_burr-0.42.0-py3-none-any.whl`.

| Flag | Meaning (07-scripts.md:927-957) |
|---|---|
| `--wheel` (required) | Path to the wheel to smoke-test |
| `--python` (default `sys.executable`) | Python interpreter for the venv |
| `--port` (default `0`) | Server port, `0` = auto-pick free port |
| `--timeout` (default `45`) | Seconds to wait for server readiness |
| `--cleanup` (`BooleanOptionalAction`, default `None`) | Remove work dir; defaults True locally, False in `GITHUB_ACTIONS` so CI can upload workspace |

Behavior sequence (07-scripts.md:986-1097): create venv; `pip install {wheel}[learn]`; `import burr.tracking.server.run` to catch missing-example regressions; start `burr --port ... --no-open` with `burr_path` and `PYTHONUNBUFFERED=1` in a new process group; poll `/ready`; assert `GET /` returns 200 (catches missing frontend build); run tracked `inc` app with `LocalTrackingClient(project="ci-smoke-test")`; poll `/api/v0/projects` for `ci-smoke-test`; teardown via `SIGTERM` to process group with workspace cleanup/preservation per `_should_cleanup` (07-scripts.md:915-924).

## License, header, and milestone tooling
`scripts/generate_wheel_license.py` scope (07-scripts.md:1146-1162): generates the third-party section of `LICENSE-wheel` for `burr/tracking/server/build/assets/index-*.js` by running a vite sourcemap build, reading `sources` for `node_modules` files, resolving owning packages, and emitting per-package license plus copyright; content above the marker is hand-maintained, content from marker to EOF is regenerated.

```bash
python scripts/generate_wheel_license.py
python scripts/generate_wheel_license.py --check
python scripts/generate_wheel_license.py --sourcemap path/to/index-XXXX.js.map
```
Marker constants (07-scripts.md:1193-1195): `MARKER = "THIRD-PARTY COMPONENTS BUNDLED IN THIS BINARY DISTRIBUTION"`, `RULE = "=" * 70`, `SEPARATOR = "-" * 70`.

`scripts/check_asf_headers.py` (07-scripts.md:681-689): "Check that Python, YAML, and shell files carry the ASF license header. Called by pre-commit with the list of staged files. Reads `.rat-excludes` at runtime." Exact constants (07-scripts.md:698-707): `CHECKED_EXTENSIONS = {".py", ".yml", ".yaml", ".sh"}`, `HEADER_SEARCH_LINES = 30`, `ASF_HEADER_MARKER = "Licensed to the Apache Software Foundation (ASF)"`.

`scripts/milestone_management_preview.py` examples (07-scripts.md:1444-1446):
```bash
python scripts/milestone_management_preview.py --base-branch main --open-milestones 0.43.0 0.43.1
python scripts/milestone_management_preview.py --base-branch release-0.43.1 --open-milestones 0.43.0 0.43.1
python scripts/milestone_management_preview.py --base-branch v0.43-test --open-milestones 0.43.0
```
Rule mirror (07-scripts.md:286-295): milestone titles use `X.Y.Z` (e.g. `0.43.0`); `main` gets earliest open `X.Y.Z`; release/test branches use branch-implied milestone (`release-X.Y.Z`, `apache-burr-X.Y.Z-release`, `vX.Y-test`/`vX.Y.Z-test`). Branch regexes handled in `milestone_title_for_branch` (07-scripts.md:1465-1485) with minor `X.Y` normalized to `X.Y.0`.

## Keys and email templates
`scripts/setup_keys.sh` flow (07-scripts.md:1571-1646): guides `gpg --full-gen-key` (RSA and RSA, 4096, `@apache.org` email), `gpg --list-keys`, prompts for `KEY_ID`, exports `gpg --armor --export "$KEY_ID" > "$KEY_ID.asc"`, checks out `https://dist.apache.org/repos/dist`, and appends to `dist/release/incubator/burr/KEYS` with `svn commit -m "Adds new key $KEY_ID ..."`.

Templates (07-scripts.md:1650-1810): `scripts/templates/vote_email.j2` (`[VOTE] Release Apache {{ project_display_name }} (Incubating) {{ version }} RC{{ rc_num }}` with `svn_url`, `pypi_url`, `git_tag`, `keys_url`, `changelog_summary`, `vote_deadline`, voter checklist); `scripts/templates/result_email.j2` (`[RESULT][VOTE] ...` with `binding_yes`/`non_binding_yes`/`abstain`/`binding_no`/`non_binding_no`, `vote_thread_url`, `result_outcome`); `scripts/templates/announce_email.j2` (`[ANNOUNCE] Apache {{ project_display_name }} (Incubating) release {{ version }}` with `downloads_url`, `pypi_url`, `changelog_summary`). Local wheel shortcut (07-scripts.md:277-282): `python scripts/build_artifacts.py build-ui` and `python scripts/build_artifacts.py wheel` for unsigned local builds.

Truncated sources in this chunk (contents beyond the cut are not claimed): `scripts/README.md` cuts mid-sentence at the milestone-workflow line (07-scripts.md:295-296); `scripts/apache_release.py` is cut after the announcement-context builder start (07-scripts.md:656-657); `scripts/ci_smoke_server.py` is cut at the `__main__` guard tail (07-scripts.md:1122-1123); `scripts/generate_wheel_license.py` continues past the render/splice/main tail shown (07-scripts.md:1386-1418); `scripts/verify_apache_artifacts.py` is cut mid-archive-readability check (07-scripts.md:2150-2153).

**Covers:** `scripts/README.md` policy/release/voter/local/milestone docs (07-scripts.md:6-296); `scripts/apache_release.py` (07-scripts.md:299-657); `scripts/check_asf_headers.py` (07-scripts.md:660-797); `scripts/ci_smoke_server.py` (07-scripts.md:799-1123); `scripts/generate_wheel_license.py` (07-scripts.md:1126-1419); `scripts/milestone_management_preview.py` (07-scripts.md:1421-1548); `scripts/setup_keys.sh` (07-scripts.md:1550-1648); `scripts/templates/announce_email.j2`, `result_email.j2`, `vote_email.j2` (07-scripts.md:1650-1810); `scripts/verify_apache_artifacts.py` (07-scripts.md:1812-2153)
